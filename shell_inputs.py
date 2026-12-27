"""Verify the four private inputs and decode resources without disassembling code."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def digest(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def prepare(directory):
    source = Path(directory).resolve()
    manifest = Path('input.sha256')
    inputs = {line.split()[1]: line.split()[0] for line in manifest.read_text().splitlines()}
    for name, expected in sorted(inputs.items()):
        if digest(source / name) != expected:
            raise SystemExit(f'Wrong SHA-256 for {name}. See input.sha256.')
    cache = Path('.shell-inputs') / digest(manifest)[:16]
    cache.mkdir(parents=True, exist_ok=True)
    for name, expected in sorted(inputs.items()):
        target = cache / name
        if not target.is_file() or digest(target) != expected:
            if target.is_symlink():
                raise SystemExit(f'Unexpected symlink at {target}')
            shutil.copyfile(source / name, target)
        if target.suffix != '.apk':
            continue
        destination = cache / target.stem
        if destination.is_dir():
            continue
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            generated = Path(tmp) / target.stem
            subprocess.run(['java', '-jar', cache / 'apktool.jar', 'd', '-s', target,
                            '-o', generated], check=True)
            generated.replace(destination)
    return cache.resolve()


if __name__ == '__main__':
    print(prepare(sys.argv[1]))
