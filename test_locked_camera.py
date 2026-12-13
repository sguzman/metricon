"""Regression checks for a locked viewpoint and independent ambient motion."""
import inspect
import unittest
import numpy as np
from city import City
from environments import Coast,Morning
from metricon import fixture,analyze
from editorial import generate
from living import Renderer as Pulse, data_for as pulse_data, BEATS
from living_more import Renderer, data_for, FORMATS

class LockedCameraTests(unittest.TestCase):
    def test_no_camera_transform(self):
        for cls in (City,Coast,Morning):
            source="\n".join(line for line in inspect.getsource(cls.draw).splitlines()
                             if not line.strip().startswith("#"))
            for token in ("drift","self.camera(","parallax","translate(","transform("):
                self.assertNotIn(token,source)
    def test_stationary_anchor_pixels(self):
        # Secondary image-level regression; moving subjects may occlude fixed geometry.
        for cls in (City,Coast,Morning):
            c=cls()
            frames=[np.asarray(c.draw(t)) for t in (0,4,12,24,36,47)]
            initial=frames[0][65:110]
            stable=np.logical_and.reduce([np.all(f[65:110]==initial,axis=2) for f in frames[1:]])
            self.assertGreater(float(stable.mean()),.50,cls.__name__)
    def test_ambient_motion_still_passes(self):
        obs=fixture();report=analyze(obs,"2026-01-04T00:00:00Z")
        p=Pulse(pulse_data(obs,report,generate(obs,report,"pulse")))
        cases=[("pulse",p,BEATS,(800,155,1280,640))]
        for s,spec in FORMATS.items():
            r=Renderer(data_for(obs,report,generate(obs,report,s)))
            cases.append((s,r,spec["beats"],r.motion_crop()))
        for s,r,beats,crop in cases:
            for a,b,_ in beats:
                t=(a+b)/2
                x=np.asarray(r.frame(t).crop(crop),dtype=np.int16)
                y=np.asarray(r.frame(t+.5).crop(crop),dtype=np.int16)
                f=float(np.mean(np.max(np.abs(x-y),axis=2)>8))
                self.assertGreater(f,.005,f"{s} {a}-{b}: {f}")
if __name__=="__main__":unittest.main()
