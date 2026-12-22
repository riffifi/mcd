#!/bin/bash
set -euo pipefail
sha256sum -c input.sha256
for src in latest-mcd-rus latest-mcd-global old-mcd-rus; do
 if [ ! -d "$src" ]; then java -jar apktool.jar d -s "$src.apk" -o "$src"; fi
done
if [ ! -d work ]; then cp -a latest-mcd-rus work; fi
mkdir -p inspection
bash regenerate.sh
