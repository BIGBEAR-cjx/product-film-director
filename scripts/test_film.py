"""Offline regression fixtures. Run from anywhere with Python, Pillow, NumPy and FFmpeg."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import subprocess as sp
import json
from PIL import Image, ImageDraw
from film import reconcile
from audit import audit


class FrameTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.size = (320, 180)

    def picture(self, name, missing=False, hole=False):
        path = self.root/name
        im = Image.new('RGBA', self.size, 'white')
        if not missing:
            ImageDraw.Draw(im).rectangle((30,30,110,110), fill='navy')
        if hole:
            im.putpixel((42,42),(0,0,0,0))
        im.save(path)
        return path

    def test_bad_pass(self):
        a = self.picture('a.png')
        bad = self.root/'damaged.png'
        bad.write_bytes(b'bad')
        for b in [self.root/'absent',bad,self.picture('hole.png',hole=True),
                  self.picture('missing-layer.png',missing=True)]:
            chosen,n = reconcile(a,b,self.size,lambda _: self.picture('fresh.png'))
            self.assertEqual(chosen.read_bytes(),a.read_bytes())
            self.assertEqual(n,1)

    def test_no_consensus(self):
        a = self.picture('a.png')
        b = self.picture('b.png',missing=True)
        with self.assertRaises(RuntimeError):
            reconcile(a,b,self.size,lambda i: self.picture(f'bad{i}.png',hole=True))

    def test_same_error_in_both_passes(self):
        # Encode from the same wrong sequence: only temporal QA can see this.
        for n in range(7):
            self.picture(f'element-{n}.png', missing=n==3)
        movie = self.root/'sample.mp4'
        sp.run(['ffmpeg','-v','error','-framerate','30','-i',str(self.root/'element-%d.png'),
                '-pix_fmt','yuv420p','-c:v','libx264',str(movie)],check=True)
        report = self.root/'qa.json'
        with self.assertRaises(RuntimeError):
            audit(movie,dict(width=320,height=180,count=7,fps=30),self.root,report)
        self.assertEqual(json.loads(report.read_text())['flags']['reversal'],[3])


if __name__ == '__main__':
    unittest.main()
