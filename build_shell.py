#!/usr/bin/env python3
"""One command builds the fork exclusively from the supplied APKs and apktool."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import dashboard
import global_shell
import journey
import order_ui
import product_shell
from shell_inputs import prepare

FINAL = 'Global-RU-prototype.apk'
SDK = Path(os.environ.get('ANDROID_SDK_ROOT', os.environ.get('ANDROID_HOME',
                                                          Path.home() / 'Android/Sdk')))


def code(work, out):
    jar = SDK / 'platforms/android-36/android.jar'
    out.mkdir(exist_ok=True)
    classes = out / 'classes'
    classes.mkdir()
    sources = sorted(Path('src/prototype').glob('*.java'))
    # Explicitly reuse just the vetted packaging views from the earlier mod.
    # No developer menu, account, pricing, referral or checkout patches.
    sources += [Path('src/ru/local/mcd') / (name + '.java')
                for name in ('CartonImage', 'CartonPatterns', 'CoffeeOffer')]
    subprocess.run(['javac', '--release', '8', '-encoding', 'UTF-8', '-Xlint:-options',
                    '-cp', jar, '-d', classes, *sources], check=True)
    subprocess.run([SDK / 'build-tools/36.0.0/d8', '--min-api', '28', '--lib', jar,
                    '--output', out, *sorted(classes.rglob('*.class'))], check=True)
    shutil.copyfile(out / 'classes.dex', work / 'classes5.dex')


def render(root, work):
    shutil.copytree(root / 'latest-mcd-rus', work, ignore=shutil.ignore_patterns('build', 'dist'))
    ui = global_shell.apply(root, work)
    src = root / 'latest-mcd-global/res/drawable'
    dashboard.apply(ui, src)
    product_shell.apply(ui, src)
    journey.apply(ui)
    order_ui.apply(ui)
    for layout, field in [('common_product_image', 'ivImage'),
                          ('feature_cart_item_product', 'ivImage'),
                          ('feature_cart_item_product_test', 'ivImage'),
                          ('feature_ordering_product_item_choice_card', 'ivSelectedProduct')]:
        ui.find(layout, field).tag = 'ru.local.mcd.CartonImage'
    ui.find('feature_offers_item_offer', 'ivImage').tag = 'ru.local.mcd.CoffeeOffer'
    ui.save()


def build(root, folder):
    work = folder / 'ru'
    out = folder / 'output'
    out.mkdir()
    render(root, work)
    code(work, folder / 'overlay')
    subprocess.run(['java', '-jar', root / 'apktool.jar', 'b', work,
                    '-o', out / 'global-unsigned.apk'], check=True)
    subprocess.run(['bash', 'sign_shell.sh', out], check=True)
    apk = out / FINAL
    subprocess.run([sys.executable, 'check_shell.py', root, apk, work], check=True)
    # Publish to the local workspace only after all checks pass.
    for suffix in ['', '.idsig']:
        file = out / (FINAL + suffix)
        if file.exists():
            file.replace(Path(FINAL + suffix))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path, help='folder containing the four files in input.sha256')
    parser.add_argument('--keep', action='store_true', help='also keep the generated resources for inspection')
    opts = parser.parse_args()
    inputs = opts.inputs.resolve()
    os.chdir(Path(__file__).resolve().parent)
    os.umask(0o077)
    root = prepare(inputs)
    if opts.keep:
        folder = Path(tempfile.mkdtemp(dir='.', prefix='.shell-build-'))
        print(f'Resources for inspection in {folder}', flush=True)
        build(root, folder)
    else:
        with tempfile.TemporaryDirectory(dir='.', prefix='.shell-build-') as scratch:
            build(root, Path(scratch))
