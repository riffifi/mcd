from pathlib import Path
import re
r=Path('work/res')
p=r/'values/colors.xml'
s=p.read_text()
for name,color in {'bg_accent':'ffbc0d','bg_tertiary':'ffbc0d','text_accent':'292929','text_tertiary':'292929','colorPrimary':'ffbc0d','primary_yellow_dark':'c08b00','text_success':'264f36','app_core_splash_bg':'292929','splash_background':'292929','border_tertiary':'ffbc0d'}.items():
 s=re.sub(f'name="{name}">[^<]+',f'name="{name}">#ff{color}',s)
p.write_text(s)
for p in r.glob('values*/styles.xml'):
 def style(m):
  t=m[0]
  if 'btn_primary_bg_color_selector' in t:
   t=re.sub('name="(android:textColor|iconTint)">[^<]+',r'name="\1">#ff292929',t)
  if 'name="colorPrimary">@color/text_accent' in t or 'name="android:statusBarColor">?colorPrimary' in t:
   t=re.sub('name="colorPrimary(Dark)?">@color/text_accent',r'name="colorPrimary\1">@color/bg_accent',t)
   t=t.replace('name="colorAccent">@color/text_tertiary','name="colorAccent">@color/bg_accent')
   if 'android:windowLightStatusBar' in t:t=t.replace('name="android:windowLightStatusBar">false','name="android:windowLightStatusBar">true')
   else:t=t.replace('</style>','<item name="android:windowLightStatusBar">true</item></style>')
  return t
 s=p.read_text();t=re.sub(r'<style [^>]+(?<!/)>(.*?)</style>',style,s,flags=re.S)
 if t!=s:p.write_text(t)
for p in (r/'drawable').glob('common_ic_appbar_logo*.xml'):
 p.write_text(p.read_text().replace('#ffffffff','#ff292929').replace('#ffffbc0d','#ff292929'))
p=r/'drawable/feature_ordering_search_bar_logo.xml'
p.write_text(p.read_text().replace('#ffffffff','#ff292929'))
p=r/'color/bottom_nav_item_tint.xml'
p.write_text(p.read_text().replace('?colorPrimary','@color/bg_accent'))
