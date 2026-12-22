from pathlib import Path
import re
r=Path('work/res')
arches=Path('latest-mcd-global/res/drawable/im_mcd_golden_arches.xml').read_text()
arches=arches.replace('140.0dip','39.0dip').replace('123.0dip','34.25dip')
for name in ('common_ic_appbar_logo','common_ic_appbar_logo_new','feature_ordering_search_bar_logo'):
 (r/f'drawable/{name}.xml').write_text(arches)
p=r/'drawable/appbar_background.xml'
p.write_text(p.read_text().replace('?colorPrimary','#ffffffff'))
p=r/'values/styles.xml'
s=p.read_text()
for name in ('colorPrimary','colorPrimaryDark'):
 s=s.replace(f'name="{name}">@color/bg_accent',f'name="{name}">@color/white')
p.write_text(s)
for p in (r/'layout').glob('*.xml'):
 s=p.read_text()
 if 'common_ic_appbar_logo' not in s:continue
 def header(m):
  t=m[0].replace('app:tint="@color/white"','app:tint="@color/text_primary"')
  if 'common_ic_appbar_logo' in t and 'android:scaleType=' not in t:t=t.replace('<ImageView ','<ImageView android:scaleType="centerInside" ')
  return t
 p.write_text(re.sub('<ImageView [^>]+>',header,s))
p=r/'layout/activity_main.xml'
t=p.read_text()
if 'ru.local.mcd.StatusIcons' not in t:
 p.write_text(t.replace('</androidx.coordinatorlayout.widget.CoordinatorLayout>', '<ru.local.mcd.StatusIcons android:layout_width="0dip" android:layout_height="0dip" android:importantForAccessibility="no" /></androidx.coordinatorlayout.widget.CoordinatorLayout>'))
for p in (r/'layout').glob('*.xml'):
 t=p.read_text()
 if '@drawable/appbar_background' not in t:continue
 def dark(m):
  s=m[0]
  if '@drawable/appbar_background' in s:
   s=s.replace('@drawable/common_ic_arrow_left"', '@drawable/ic_arrow_back_black_24"')
   s=re.sub(r'app:titleTextColor="[^"]+"','app:titleTextColor="@color/text_primary"',s)
   if 'app:titleTextColor' not in s:s=s.replace('<androidx.appcompat.widget.Toolbar ','<androidx.appcompat.widget.Toolbar app:titleTextColor="@color/text_primary" ')
   s=s.replace('android:textColor="@color/white"','android:textColor="@color/text_primary"').replace('android:textColor="?android:textColorPrimaryInverse"','android:textColor="@color/text_primary"')
  return s
 p.write_text(re.sub(r'<androidx.appcompat.widget.Toolbar\b[^>]*(?:/>|>.*?</androidx.appcompat.widget.Toolbar>)',dark,t,flags=re.S))
