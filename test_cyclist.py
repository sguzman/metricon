import unittest
from PIL import Image, ImageDraw
from environments import cyclist, Morning


class CyclistTests(unittest.TestCase):
    def test_bounds_and_visible_rider(self):
        image=Image.new("RGB",(60,40))
        cyclist(ImageDraw.Draw(image),10,30,0)
        self.assertEqual(image.getbbox(),(11,11,31,31))
        self.assertNotEqual(image.getpixel((20,12)),(0,0,0))

    def test_pedals_animate_deterministically(self):
        def draw(t):
            image=Image.new("RGB",(60,40))
            cyclist(ImageDraw.Draw(image),10,30,t)
            return image.tobytes()
        self.assertEqual(draw(0),draw(0))
        self.assertNotEqual(draw(0),draw(.25))

    def test_morning_stays_fixed(self):
        a,b=Morning().draw(2),Morning().draw(3)
        self.assertEqual(a.crop((0,65,320,80)).tobytes(),
                         b.crop((0,65,320,80)).tobytes())


if __name__ == "__main__":
    unittest.main()
