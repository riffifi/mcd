#!/usr/bin/env bash
set -euo pipefail
sdk=${ANDROID_HOME:-$HOME/Android/Sdk}
android=$sdk/platforms/android-36/android.jar
mkdir -p .ui/classes .ui/dex
find .ui/classes -type f -name "*.class" -delete
python3 catalog.py
mkdir -p .ui/tests
javac --release 8 -encoding UTF-8 -d .ui/tests .ui/CatalogNames.java src/ru/local/mcd/Referral.java tests/CatalogTest.java
PYTHONPATH=. python3 tests/catalog_cases.py | java -cp .ui/tests CatalogTest
javac --release 8 -encoding UTF-8 -d .ui/tests src/ru/local/mcd/ProductCopy.java tests/ProductCopyTest.java
python3 tests/product_cases.py | java -cp .ui/tests ProductCopyTest
javac --release 8 -encoding UTF-8 -cp "$android" -d .ui/classes src/ru/local/mcd/*.java .ui/CatalogNames.java
"$sdk/build-tools/36.0.0/d8" --min-api 28 --lib "$android" --output .ui/dex .ui/classes/ru/local/mcd/*.class
cp .ui/dex/classes.dex work/classes5.dex
python3 - <<'PY'
from pathlib import Path
p=Path('work/res/layout/feature_start_fragment_start2.xml')
s=p.read_text()
if 'ru.local.mcd.Greeting' not in s:
 p.write_text(s.replace('</androidx.coordinatorlayout.widget.CoordinatorLayout>', '<ru.local.mcd.Greeting android:layout_width="0dip" android:layout_height="0dip" android:importantForAccessibility="no" /></androidx.coordinatorlayout.widget.CoordinatorLayout>'))
PY
if [ ! -d .ui/referral/smali ];then
 cp latest-mcd-rus/classes3.dex .ui/classes.dex; (cd .ui; zip -q -j single.apk classes.dex)
 java -jar apktool.jar d -f -r .ui/single.apk -o .ui/referral
fi
python3 - <<'PY'
from pathlib import Path
p=Path('.ui/referral/smali/gne.smali')
s=p.read_text()
assert 'ReferralPromocodeViewModel.kt' in s and 'ReferralPromoCodeScreenState' in s
for reg,field,method in [('p2','b','reward'),('p3','c','download')]:
 old=f'    iput-object {reg}, p0, Lgne;->{field}:Ljava/lang/String;'
 assert s.count(old)==1
 if 'Lru/local/mcd/Referral;->'+method not in s:
  s=s.replace(old,'    invoke-static {'+reg+'}, Lru/local/mcd/Referral;->'+method+'(Ljava/lang/String;)Ljava/lang/String;\n    move-result-object '+reg+'\n'+old)
p.write_text(s)
PY
python3 location_ui.py
python3 search_ui.py
java -jar apktool.jar b .ui/referral -o .ui/referral-ui.apk
unzip -p .ui/referral-ui.apk classes.dex >.ui/referral.dex
test -s .ui/referral.dex
cp .ui/referral.dex work/classes3.dex
javac -encoding UTF-8 -cp .ui/classes -d .ui/tests tests/ReferralTest.java
java -cp .ui/classes:.ui/tests ReferralTest
javac --release 8 -cp ".ui/classes:$android" -d .ui/tests tests/SearchTest.java
java -cp ".ui/classes:.ui/tests:$android" SearchTest
javac --release 8 -cp .ui/classes -d .ui/tests tests/TrialCartTest.java
java -cp .ui/classes:.ui/tests ru.local.mcd.TrialCartTest
