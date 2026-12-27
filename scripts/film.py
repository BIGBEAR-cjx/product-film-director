"""Checked Remotion render for opaque SDR compositions with an optional finished mix."""
import argparse
import json
import shutil
import subprocess as sp
from pathlib import Path
from PIL import Image, UnidentifiedImageError
from audit import audit, probe


def valid(path, size):
    try:
        with Image.open(path) as im:
            if im.format != 'PNG' or im.size != size or im.mode not in ('RGB', 'RGBA'):
                return False
            im.load()
            return im.mode == 'RGB' or im.getchannel('A').getextrema() == (255, 255)
    except (OSError, ValueError, UnidentifiedImageError):
        return False


def reconcile(a, b, size, redraw, attempts=4):
    """Only accept two matching, independent complete renders of this exact frame."""
    candidates = []
    for i in range(2 + attempts):
        path = (a, b)[i] if i < 2 else redraw(i - 1)
        if not valid(path, size):
            continue
        data = path.read_bytes()
        if data in candidates:
            return path, max(0, i - 1)
        candidates.append(data)
    raise RuntimeError(f'No two valid renders match for {a.name}. Encoding blocked.')


def build(args):
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    base = ['node', str(Path(__file__).with_name('render.cjs').resolve()), args.entry, args.id]

    def render(folder, mode, *extra):
        sp.run([*base, str(folder), str(args.scale), mode, *extra], check=True)
        return json.loads((folder/'spec.json').read_text())

    spec = render(out/'A', 'A')
    size = spec['width'], spec['height']
    if any(n % 2 for n in size):
        raise ValueError('H.264 output needs even dimensions')
    if render(out/'B', 'B') != spec:
        raise RuntimeError('Composition changed between passes')
    count, fps = spec['count'], spec['fps']
    digits = len(str(count - 1))
    checked = out/'checked'
    checked.mkdir()
    report = dict(spec, redraws={})
    for n in range(count):
        name = f'element-{n:0{digits}d}.png'

        def retry(k):
            folder = out/'redraw'/str(k)
            if render(folder, 'still', str(n)) != spec:
                raise RuntimeError('Composition changed during redraw')
            return folder/f'{n}.png'

        chosen, retries = reconcile(out/'A'/name, out/'B'/name, size, retry)
        if retries:
            report['redraws'][n] = retries
        shutil.copyfile(chosen, checked/name)
    (out/'frames.json').write_text(json.dumps(report, indent=2))
    print('Matched', count, 'frames. Redraws:', report['redraws'], flush=True)
    file = out/'candidate.mp4'
    cmd = ['ffmpeg','-v','error','-n','-framerate',str(fps),'-start_number','0',
           '-i',str(checked/f'element-%0{digits}d.png')]
    if args.audio:
        track = next(t for t in probe(args.audio) if t['codec_type']=='audio')
        if abs(float(track['duration'])-count/fps) > max(.05, 1/fps):
            raise ValueError('Audio length differs from timeline. Recheck mix.')
        cmd += ['-i',args.audio,'-map','0:v:0','-map','1:a:0','-c:a']
        cmd += ['copy'] if track['codec_name']=='aac' else ['aac','-b:a','256k']
    sp.run(cmd+['-vf','scale=iw:ih:out_color_matrix=bt709:out_range=tv,format=yuv420p',
                '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
                '-c:v','libx264','-preset','veryfast','-crf','13','-movflags','+faststart',
                str(file)],check=True)
    audit(file, spec, checked, out/'qa.json', args.reference, bool(args.audio))
    file.rename(out/'film.mp4')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('entry')
    p.add_argument('id')
    p.add_argument('out',type=Path)
    p.add_argument('--scale',type=int,default=1,choices=[1,2])
    p.add_argument('--audio',help='Full-length mix, or approved MP4 with AAC audio')
    p.add_argument('--reference',help='Approved movie with identical timeline')
    build(p.parse_args())
