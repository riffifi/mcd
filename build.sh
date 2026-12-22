set -euo pipefail
B=$HOME/Android/Sdk/build-tools/36.0.0
java -jar apktool.jar b work -o unsigned.apk
"$B/zipalign" -f -P 16 4 unsigned.apk aligned.apk
if [ ! -e local.jks ];then
umask 077
openssl rand -hex 24 > local.pass
keytool -genkeypair -keystore local.jks -storepass:file local.pass -alias local -keyalg RSA -keysize 3072 -validity 3650 -dname 'CN=Unofficial local test build'
umask 022
fi
out=McDonalds-RU-15.2.0-test.apk
"$B/apksigner" sign --ks local.jks --ks-pass file:local.pass --out "$out" aligned.apk
"$B/apksigner" verify --verbose "$out"
"$B/zipalign" -c -P 16 4 "$out"
"$B/aapt" dump badging "$out"|grep -E '^package:|^application:|^launchable-activity:'
sha256sum "$out"
