"""Decode the delivery, compare it with checked PNGs and detect one-frame reversals."""
import argparse
from contextlib import ExitStack, contextmanager
from fractions import Fraction
import json
from pathlib import Path
import subprocess as sp
import numpy as np


def probe(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams',
                                      '-of','json',str(path)]))['streams']


@contextmanager
def decode(path, w, h):
    proc = sp.Popen(['ffmpeg','-v','error','-xerror','-threads','3','-i',str(path),
                     '-map','0:v:0','-vf',f'scale={w}:{h}:flags=area','-fps_mode','passthrough',
                     '-pix_fmt','gray','-f','rawvideo','-'], stdout=sp.PIPE)
    try:
        def take():
            raw = proc.stdout.read(w*h)
            if len(raw) != w*h:
                raise RuntimeError(f'Missing frame in {path}')
            return np.frombuffer(raw,'u1').astype('i2')
        yield take
        if proc.stdout.read(1) or proc.wait():
            raise RuntimeError(f'Unexpected frames or decoder failure in {path}')
    finally:
        if proc.poll() is None:
            proc.kill()
        proc.stdout.close()
        proc.wait()


def audit(movie, spec, checked, report, reference=None, require_audio=False):
    width, height, fps, count = [spec[k] for k in ('width','height','fps','count')]
    streams = probe(movie)
    video = next(t for t in streams if t['codec_type']=='video')
    audio = next((t for t in streams if t['codec_type']=='audio'),None)
    if (video['width'],video['height']) != (width,height):
        raise ValueError('Wrong export size')
    for track in [video]+([next(t for t in probe(reference) if t['codec_type']=='video')] if reference else []):
        if abs(float(Fraction(track['avg_frame_rate']))-fps) > .001 or abs(float(track['duration'])-count/fps) > .5/fps:
            raise ValueError('Video timebase or duration mismatch')
    if require_audio and not audio:
        raise ValueError('Missing audio')
    if audio and abs(float(audio['duration'])-count/fps) > max(.05,1/fps):
        raise ValueError('Audio length mismatch')
    scale = min(960/max(width,height),1)
    w,h = max(1,round(width*scale)),max(1,round(height*scale))
    threshold = max(8,round(w*h*100/518400))
    flags = {'reversal':[], 'encode':[], 'reference':[]}
    digits = len(str(count-1))
    with ExitStack() as stack:
        take = lambda path: stack.enter_context(decode(path,w,h))
        output = take(movie)
        source = take(checked/f'element-%0{digits}d.png')
        baseline = take(reference) if reference else None
        last = prev = None
        for n in range(count):
            frame = output()
            if np.count_nonzero(abs(frame-source())>55) > 2*threshold:
                flags['encode'].append(n)
            if baseline and np.count_nonzero(abs(frame-baseline())>55) > w*h*.01:
                flags['reference'].append(n)
            if last is not None:
                a,b,c = abs(last-prev),abs(prev-frame),abs(last-frame)
                if (a.mean()+b.mean()+.01)>3*(c.mean()+.01) and np.count_nonzero(
                        (a>35)&(b>35)&(c<15)) > threshold:
                    flags['reversal'].append(n-1)
            last,prev = prev,frame
    result = dict(spec, analysis_size=[w,h], windows=max(0,count-2), flags=flags)
    report.write_text(json.dumps(result,indent=2))
    print(report, flags)
    if any(flags.values()):
        raise RuntimeError('Review flagged frames and neighbours before delivery')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('movie')
    p.add_argument('spec',type=Path)
    p.add_argument('checked',type=Path)
    p.add_argument('report',type=Path)
    p.add_argument('--reference')
    p.add_argument('--require-audio',action='store_true')
    a = p.parse_args()
    audit(a.movie,json.loads(a.spec.read_text()),a.checked,a.report,a.reference,a.require_audio)
