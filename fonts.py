"""Keep Speedee's glyphs and extend its coverage from the two supplied RU fonts."""
from pathlib import Path
import re

from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import DecomposingRecordingPen


def extend(root, res):
    for weight, slot in [('regular', 'book'), ('bold', 'demi')]:
        font = TTFont(root / f'latest-mcd-global/res/font/speedeeapp_{weight}.ttf',
                      recalcTimestamp=False)
        old = TTFont(root / f'old-mcd-rus/res/font/aktivgrotesk_{weight}.otf')
        original = TTFont(root / f'latest-mcd-rus/res/font/tasty_gothic_{slot}.otf')
        initial = set(font.getBestCmap())
        for source in [old, original]:
            scale = font['OS/2'].sCapHeight / source['OS/2'].sCapHeight
            glyphs = source.getGlyphSet()
            for cp, name in source.getBestCmap().items():
                if cp in font.getBestCmap() or not 32 <= cp <= 65534:
                    continue
                target = f'fallback{cp:04X}'
                pen = TTGlyphPen(None)
                record = DecomposingRecordingPen(glyphs)
                glyphs[name].draw(record)
                record.replay(TransformPen(Cu2QuPen(pen, 1, reverse_direction=True),
                                           (scale, 0, 0, scale, 0, 0)))
                font['glyf'][target] = pen.glyph()
                font['hmtx'][target] = tuple(round(x * scale) for x in source['hmtx'][name])
                for table in font['cmap'].tables:
                    if table.isUnicode() and table.format in (4, 12):
                        table.cmap[cp] = target
        path = res / f'font/tasty_gothic_{slot}.otf'
        font.save(path)
        cmap = TTFont(path).getBestCmap()
        assert initial.issubset(cmap) and set(original.getBestCmap()).issubset(cmap)
        print(weight, len(initial), len(cmap), cmap[ord('₽')])
    family = (root / 'old-mcd-rus/res/font/mcdonalds.xml').read_text()
    (res / 'font/tasty_gothic.xml').write_text(
        family.replace('aktivgrotesk_regular', 'tasty_gothic_book')
              .replace('aktivgrotesk_bold', 'tasty_gothic_demi'))


if __name__ == '__main__':
    # Retained for the separate Russian mod's existing rebuild script.
    res = Path('work/res')
    extend(Path('.'), res)
    for path in (res / 'layout').glob('*.xml'):
        s = path.read_text()
        if 'appbar_background' not in s:
            continue
        t = re.sub('<ImageView [^>]*?actionBarItemBackground[^>]*>',
                   lambda m: m[0].replace('tint="@color/white"', 'tint="@color/text_primary"'), s)
        if s != t:
            path.write_text(t)
