set -euo pipefail
umask 077
b=$HOME/Android/Sdk/build-tools/36.0.0
if [ ! -e shell.jks ]; then
 openssl rand -hex 24 >shell.pass
 keytool -genkeypair -keystore shell.jks -storepass:file shell.pass -keypass:file shell.pass -alias prototype -keyalg RSA -keysize 3072 -validity 3650 -dname "CN=Unofficial RU UI prototype"
fi
"$b/zipalign" -f -P 16 4 global-unsigned.apk shell-aligned.apk
"$b/apksigner" sign --ks shell.jks --ks-pass file:shell.pass --out Global-RU-prototype.apk shell-aligned.apk
"$b/apksigner" verify --verbose Global-RU-prototype.apk
