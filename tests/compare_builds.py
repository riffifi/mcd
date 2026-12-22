"""Compare a clean build with a release, allowing independent test signatures."""
import argparse
from collections import Counter
from io import BytesIO
from zipfile import ZipFile
from fontTools.ttLib import TTFont
from PIL import Image

def equivalent(path, left, right):
    if left == right:
        return 'identical'
    if path.endswith('.webp'):
        a, b = (Image.open(BytesIO(content)) for content in (left, right))
        if a.n_frames == b.n_frames == 1 and a.size == b.size and a.convert('RGBA').tobytes() == b.convert('RGBA').tobytes():
            return 'same WebP pixels'
    if path.startswith('res/font/tasty_gothic_') and path.endswith('.otf'):
        a, b = (TTFont(BytesIO(content), recalcTimestamp=False) for content in (left, right))
        if set(a.reader.keys()) != set(b.reader.keys()):
            return 'different'
        for tag in a.reader.keys():
            x,y = a.reader[tag], b.reader[tag]
            if tag == 'head':
                # Exclude checkSumAdjustment and the font modification timestamp.
                x,y = (data[:8]+data[12:28]+data[36:] for data in (x,y))
            if x != y:
                return 'different'
        return 'same font except timestamp and checksum'
    return 'different'

def compare(first,second):
    signatures = {'META-INF/LOCAL.SF','META-INF/LOCAL.RSA','META-INF/MANIFEST.MF'}
    with ZipFile(first) as a, ZipFile(second) as b:
        for apk in (a,b):
            if len(set(apk.namelist())) != len(apk.namelist()):
                raise SystemExit('Duplicate ZIP entry')
        results = Counter()
        for name in sorted((set(a.namelist()) | set(b.namelist())) - signatures):
            kind = 'different' if name not in a.NameToInfo or name not in b.NameToInfo else equivalent(name,a.read(name),b.read(name))
            if kind == 'different':
                print('Mismatch',name)
            results[kind] += 1
        print(dict(results))
        if results['different']:
            raise SystemExit(1)

if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('release')
    args.add_argument('rebuild')
    opts = args.parse_args()
    compare(opts.release,opts.rebuild)
