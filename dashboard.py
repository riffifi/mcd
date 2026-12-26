from pathlib import Path
import shutil,sys,subprocess,re
root=Path(sys.argv[1]).resolve()
work=Path('.global-shell-v2')
res=work/'res'
src=root/'latest-mcd-global/res/drawable'
def patch(name,fn):
 p=res/name
 p.write_text(fn(p.read_text()))
for name,icon in [('bag','im_sq_m_bag_celebration_confetti'),('deal','im_sq_m_deals'),('place','im_sq_m_front_counter_singles')]:
 shutil.copyfile(src/(icon+'.xml'),res/f'drawable/shell_{name}.xml')
for name,icon in [('burger','food'),('offer','deals'),('loyalty','fries'),('awards','gift_card')]:
 for state,style in [('selected','color_filled'),('unselected','default')]:
  shutil.copyfile(src/f'ic_{icon}_{style}_32.xml',res/f'drawable/feature_ordering_menu_items_{name}_{state}.xml')
def home(s):
 if 'prototype.Dashboard' in s:return s
 s=s.replace('android:layout_height="@dimen/spay_44dp" app:elevation','android:layout_height="wrap_content" app:elevation')
 s=s.replace('<FrameLayout android:id="@id/flAppBar"','<FrameLayout app:layout_scrollFlags="scroll|enterAlways" android:id="@id/flAppBar"')
 s=s.replace('</com.google.android.material.appbar.AppBarLayout>','<prototype.Dashboard android:layout_width="match_parent" android:layout_height="wrap_content" app:layout_scrollFlags="scroll|enterAlways" /></com.google.android.material.appbar.AppBarLayout>')
 return s.replace('android:layout_marginTop="-16.0dip"','android:layout_marginTop="0dip"')
patch('layout/feature_start_fragment_start2.xml',home)
patch('layout/activity_main.xml',lambda s:s if 'prototype.NavSkin' in s else s.replace('</FrameLayout>','<prototype.NavSkin android:layout_width="0dip" android:layout_height="0dip" android:importantForAccessibility="no" /></FrameLayout>'))
patch('layout/feature_ordering_catalog_view_sections.xml',lambda s:s.replace('android:textSize="10.0dip"','android:textSize="12sp" android:fontFamily="@font/shell_bold"'))
patch('layout/feature_ordering_catalog_item_category_top.xml',lambda s:s.replace('android:textAppearance="?textHeading2"','android:textColor="#ff242424" android:fontFamily="@font/shell_bold" android:textSize="26sp"'))
patch('drawable/feature_ordering_item_category_selected.xml',lambda s:s.replace('@color/text_tertiary','#ff292929').replace('@dimen/corner_30','10dip'))
patch('drawable/feature_ordering_item_category_unselected.xml',lambda s:s.replace('@dimen/corner_30','10dip'))
patch('values/colors.xml',lambda s:re.sub(r'(<color name="(?:text_tertiary|colorPrimary)">)[^<]*',r'\1#ff292929',s))
shutil.copyfile(src/'ic_launcher_foreground.xml',res/'drawable/ic_launcher_foreground_ny_mcdapp.xml')
patch('values/colors.xml',lambda s:s.replace('name="ic_launcher_background_mcdapp">#ff264f36','name="ic_launcher_background_mcdapp">#ffffffff').replace('name="text_accent">#ff264f36','name="text_accent">#ff242424').replace('name="bg_tertiary">#ff264f36','name="bg_tertiary">#ff242424'))
patch('drawable/feature_ordering_add_yellow_back_white_cross.xml',lambda s:s.replace('#ff292929','#ffffbc0d'))
patch('drawable/feature_ordering_ic_plus_active.xml',lambda s:s.replace('#ffffffff','#ff242424'))
patch('layout/feature_ordering_catalog_item_product.xml',lambda s:s.replace('android:gravity="center" android:id="@id/tvTitle"','android:gravity="start" android:id="@id/tvTitle"').replace('android:background="#ffffffff"','android:background="#fff7f7f7"').replace('android:layout_marginHorizontal="@dimen/offset_16"','android:layout_marginHorizontal="@dimen/offset_12"'))
patch('values/strings.xml',lambda s:s.replace('name="common_ui_start">Начало','name="common_ui_start">Главная'))
import product_shell
product_shell.apply(res,src)
sdk=Path.home()/'Android/Sdk'
jar=sdk/'platforms/android-36/android.jar'
out=Path('.dashboard')
out.mkdir(exist_ok=True)
for name in ['Dashboard','NavSkin','CalendarHeader','SavedPlaces','PlaceLabel']:
 source=Path('src/prototype')/(name+'.java')
 assert 'class '+name+' ' in source.read_text(),source
for compiled in out.glob('prototype/*.class'):
 compiled.unlink()
subprocess.run(['javac','--release','8','-cp',jar,'-d',out,*Path('src/prototype').glob('*.java')],check=True)
subprocess.run([sdk/'build-tools/36.0.0/d8','--min-api','28','--lib',jar,'--output',out,*out.glob('prototype/*.class')],check=True)
shutil.copyfile(out/'classes.dex',work/'classes5.dex')
subprocess.run(['java','-jar',root/'apktool.jar','b',work,'-o','global-unsigned.apk'],check=True)
