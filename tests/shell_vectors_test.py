"""Ensure a single source can supply normal and tinted states at the same size."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import xml.etree.ElementTree as ET

from PIL import Image

from shell_theme import attr
from shell_vectors import raster, vector


ICON = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:pathData="M2,2h8v8H2Z" android:fillColor="#ff0000"/>
    <path android:pathData="M14,2h8v8h-8Z" android:fillColor="#ffffff00"/>
    <path android:pathData="M3.25,14.25h16v7h-16Z"
        android:fillColor="#80ff0000" android:fillAlpha="0.5"
        android:strokeColor="#40ffff00" android:strokeAlpha="0.75" android:strokeWidth="2"/>
</vector>"""

STATES = {
    '': ('ff0000', 'ffff00'),
    'muted': ('6f6f6f', '6f6f6f'),
    'disabled': ('959595', 'c4c4c4'),
    'white': ('ffffff', 'ffffff'),
    'ink': ('292929', '292929'),
}


class IconStateTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name) / 'icon.xml'
        self.source.write_text(ICON)

    def test_vector_tints_preserve_fill_and_stroke_alpha(self):
        target = self.source.with_name('out.xml')
        for mode, (red, yellow) in STATES.items():
            with self.subTest(mode=mode):
                vector(self.source, target, mode)
                a, b, translucent = ET.parse(target).getroot()
                self.assertEqual(a.get(attr('fillColor')), '#' + red)
                self.assertEqual(b.get(attr('fillColor')), '#ff' + yellow)
                self.assertEqual(translucent.get(attr('fillColor')), '#80' + red)
                self.assertEqual(translucent.get(attr('strokeColor')), '#40' + yellow)
                self.assertEqual(translucent.get(attr('fillAlpha')), '0.5')
                self.assertEqual(translucent.get(attr('strokeAlpha')), '0.75')

    def test_raster_tints_preserve_every_alpha_byte(self):
        for suffix in ('.png', '.webp'):
            slot = self.source.with_suffix(suffix)
            Image.new('RGBA', (24, 24)).save(slot)
            for mode, (red, yellow) in STATES.items():
                with self.subTest(suffix=suffix, mode=mode):
                    raster(self.source, slot, mode)
                    with Image.open(slot) as image:
                        self.assertEqual(image.getpixel((6, 6)), tuple(bytes.fromhex(red)) + (255,))
                        self.assertEqual(image.getpixel((18, 6)), tuple(bytes.fromhex(yellow)) + (255,))
                        self.assertEqual(image.getpixel((8, 18))[3], 64)
                        alpha = image.getchannel('A').tobytes()
                        if mode == '':
                            original = alpha
                        else:
                            self.assertEqual(alpha, original)


if __name__ == '__main__':
    unittest.main()
