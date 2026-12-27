#!/usr/bin/env bash
set -euo pipefail
umask 077
sdk="${ANDROID_SDK_ROOT:-${ANDROID_HOME:-$HOME/Android/Sdk}}"
b="$sdk/build-tools/36.0.0"
out=${1:-.}
if [ ! -e shell.jks ] && [ ! -e shell.pass ]; then
  openssl rand -hex 24 >shell.pass
  keytool -genkeypair -keystore shell.jks -storepass:file shell.pass -keypass:file shell.pass \
    -alias prototype -keyalg RSA -keysize 3072 -validity 3650 -dname "CN=Unofficial RU UI prototype"
fi
if [ ! -s shell.jks ] || [ ! -s shell.pass ]; then
  echo 'Incomplete local signing credentials. Restore both local files to sign an update.' >&2
  exit 1
fi
apk="$out/Global-RU-prototype.apk"
"$b/zipalign" -f -P 16 4 "$out/global-unsigned.apk" "$out/shell-aligned.apk"
"$b/apksigner" sign --ks shell.jks --ks-pass file:shell.pass --out "$apk" "$out/shell-aligned.apk"
"$b/zipalign" -c -P 16 4 "$apk"
"$b/apksigner" verify --verbose "$apk"
