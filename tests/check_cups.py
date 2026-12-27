"""Offline regression for the known cup prints, including negative controls."""
from pathlib import Path
import subprocess
import sys
import tempfile

from PIL import Image


root = Path(__file__).resolve().parents[1]
photos = Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent / 'mcd/inspection/cups'
expected = {101: {19, 20, 21, 24, 25, 26, 39},
            102: {5, 6, 7, 8, 9, 10, 16, 22, 23, 27, 37, 38},
            103: {30, 31, 32, 33, 35, 36}}
cases = []
data = bytearray()


def add(index, label, image, result):
    cases.append((index, label, result))
    data.append(index)
    data.extend(Image.merge('RGBA', [image.getchannel(c) for c in 'ARGB']).tobytes())


for index in range(40):
    photo = Image.open(photos / f'{index}.png').convert('RGBA')
    result = next((key for key, values in expected.items() if index in values), -1)
    for size in (632, 390, 210, 140):
        sample = photo.resize((size, size)).resize((160, 160), Image.Resampling.BILINEAR)
        add(index, size, sample, result)
    if result >= 0:
        y = {101: 82, 102: 91, 103: 100}[result]
        for name, color in [('label', 'white'), ('paper', '#ee7711'), ('transparent', '#ffffff00')]:
            altered = sample.copy()
            altered.paste(color, (76, y-5, 88, y+6))
            add(index, name, altered, -1)
        add(index, 'mirrored', sample.transpose(Image.Transpose.FLIP_LEFT_RIGHT), -1)

# Optional product-only crop of the fourth size from the rendered basket.
if len(sys.argv) > 2:
    short = Image.open(sys.argv[2]).convert('RGBA')
    for size in (632, 390, 270, 210, 160, 140):
        sample = short.resize((size, size)).resize((160, 160), Image.Resampling.BILINEAR)
        add(40, size, sample, 104)
        add(40, 'mirrored', sample.transpose(Image.Transpose.FLIP_LEFT_RIGHT), -1)
        altered = sample.copy()
        altered.paste('#ee7711', (72, 107, 86, 117))
        add(40, 'unprinted', altered, -1)

with tempfile.TemporaryDirectory() as out:
    subprocess.run(['javac', '-d', out, 'src/ru/local/mcd/CartonPatterns.java',
                    'tests/CheckCarton.java'], cwd=root, check=True)
    results = subprocess.run(['java', '-cp', out, 'CheckCarton'], check=True,
                             input=data, stdout=subprocess.PIPE).stdout.splitlines()
errors = []
for (index, label, result), line in zip(cases, results, strict=True):
    if list(map(int, line.split())) != [index, result]:
        errors.append((index, label, result, line))
print(len(cases), 'cases,', len(errors), 'mismatches')
if errors:
    sys.exit(str(errors))
