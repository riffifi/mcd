from pathlib import Path
import re
root=Path('work')
res=root/'res'
def replace(path,old,new):
 s=path.read_text()
 if new in s:return
 assert s.count(old)==1,path
 path.write_text(s.replace(old,new))
replace(res/'layout/feature_ordering_search_fragment.xml','</com.google.android.material.appbar.AppBarLayout>','<ru.local.mcd.SearchBar android:layout_width="match_parent" android:layout_height="48dip" /></com.google.android.material.appbar.AppBarLayout>')
replace(res/'layout/item_advent_calendar_header.xml','<ImageView ','<ru.local.mcd.CalendarHeader ')
replace(res/'values/styles.xml','<style name="AppTheme" parent="@style/AppTheme.V27" />','<style name="AppTheme" parent="@style/AppTheme.V27"><item name="android:forceDarkAllowed">true</item></style>')
manifest=root/'AndroidManifest.xml'
s=manifest.read_text()
target='com.apegroup.mcdonaldsrussia.activities.main.MainActivity'
if 'LauncherClassic' not in s:
 start=s.index('android:name="'+target+'"')
 end=s.index('</activity>',start)+len('</activity>')
 block=s[start:end]
 intent=re.search(r'<intent-filter>\s*<action android:name="android.intent.action.MAIN"/>\s*<category android:name="android.intent.category.LAUNCHER"/>\s*</intent-filter>',block)[0]
 block=block.replace(intent,'')
 for variant,icon in [('Classic','ic_launcher_mcdapp'),('Night','mod_night'),('Cream','mod_cream')]:
  enabled=str(variant=='Classic').lower()
  block+=f'\n        <activity-alias android:name=".Launcher{variant}" android:enabled="{enabled}" android:exported="true" android:icon="@mipmap/{icon}" android:roundIcon="@mipmap/{icon}" android:targetActivity="{target}">{intent}</activity-alias>'
 manifest.write_text(s[:start]+block+s[end:])
for variant,color in [('night','#ff202124'),('cream','#fffff1cf')]:
 (res/f'drawable/mod_{variant}_bg.xml').write_text(f'<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="{color}"/></shape>')
 icon=(res/'mipmap-anydpi/ic_launcher_mcdapp.xml').read_text().replace('@color/ic_launcher_background_mcdapp',f'@drawable/mod_{variant}_bg')
 if variant=='cream':
  src=(res/'drawable/ic_launcher_foreground_ny_mcdapp.xml').read_text()
  (res/'drawable/mod_red.xml').write_text(src.replace('#ffffbc0d','#ffdb0007'))
  icon=icon.replace('ic_launcher_foreground_ny_mcdapp','mod_red')
 (res/f'mipmap-anydpi/mod_{variant}.xml').write_text(icon)
colors=res/'values/colors.xml'
replace(colors,'name="ic_launcher_background_mcdapp">#ffdb0007','name="ic_launcher_background_mcdapp">#ffffffff')
# Use the same adaptive artwork for every supported launcher density.
for stem in ('ic_launcher_mcdapp','ic_launcher_round_mcdapp'):
 for bitmap in res.glob(f'mipmap-*/{stem}.png'):
  bitmap.with_suffix('.xml').write_bytes((res/f'mipmap-anydpi/{stem}.xml').read_bytes())
  bitmap.unlink()
