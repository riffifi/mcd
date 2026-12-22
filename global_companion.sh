#!/bin/bash
set -euo pipefail
sdk=${ANDROID_HOME:-$HOME/Android/Sdk}
b=$sdk/build-tools/36.0.0
d=.global-region/companion
android=$sdk/platforms/android-36/android.jar
mkdir -p $d/{res/drawable,res/values,src,assets,classes,dex}
python3 global_region_data.py
cp .global-region/ru.json $d/assets/ru.json
for name in im_mcd_golden_arches im_wide_welcome_market_ru ic_{location,single_item_hamburger,fries,mccafe,food}_color_filled_32;do
 cp latest-mcd-global/res/drawable/$name.xml $d/res/drawable/
done
echo '<resources>' >$d/res/values/strings.xml
grep 'name="apphome_select_country_label"' latest-mcd-global/res/values-ru-rRU/strings.xml >>$d/res/values/strings.xml
echo '</resources>' >>$d/res/values/strings.xml
cat >$d/AndroidManifest.xml <<'XML'
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="ru.local.globaltest" android:versionCode="82633" android:versionName="0.1">
 <uses-sdk android:minSdkVersion="29" android:targetSdkVersion="36"/>
 <queries><package android:name="com.mcdonalds.mobileapp"/></queries>
 <application android:allowBackup="false" android:label="McD RU · Справочник" android:icon="@drawable/im_mcd_golden_arches" android:theme="@android:style/Theme.Material.Light.NoActionBar">
 <activity android:name=".Region" android:exported="true">
 <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
 </activity></application>
</manifest>
XML
"$b/aapt2" compile --dir "$d/res" -o "$d/compiled.zip"
"$b/aapt2" link -I "$android" -A "$d/assets" --manifest "$d/AndroidManifest.xml" --java "$d/src" -o "$d/app.apk" "$d/compiled.zip"
javac --release 8 -encoding UTF-8 -cp "$android" -d "$d/classes" "$d/src/ru/local/globaltest/R.java" src/ru/local/globaltest/Region.java
"$b/d8" --min-api 29 --lib "$android" --output "$d/dex" "$d"/classes/ru/local/globaltest/*.class
zip -q -0 -j "$d/app.apk" "$d/dex/classes.dex"
"$b/zipalign" -f -P 16 4 "$d/app.apk" "$d/aligned.apk"
out=McD-RU-Companion.apk
"$b/apksigner" sign --ks local.jks --ks-pass file:local.pass --out "$out" "$d/aligned.apk"
"$b/apksigner" verify "$out"
sha256sum "$out"
