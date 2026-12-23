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

search=res/'layout/feature_ordering_search_fragment.xml'
s=search.read_text()
s=s.replace('android:paddingEnd="30.0dip"','android:paddingEnd="40dip"').replace('android:layout_height="36.0dip"','android:layout_height="44dip"')
s=s.replace('android:layout_height="50.0dip"','android:layout_height="54dip"')
s=s.replace('android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="4.0dip"','android:layout_width="40dip" android:layout_height="44dip" android:scaleType="center" android:contentDescription="Очистить поиск" android:paddingStart="6dip"')
s=s.replace('android:textColor="@color/white" android:id="@id/btnCancel"','android:textColor="@color/text_primary" android:id="@id/btnCancel"').replace('android:layout_marginHorizontal="10.0dip" android:paddingHorizontal="10.0dip"','android:layout_marginHorizontal="3dip" android:paddingHorizontal="6dip"')
search.write_text(s)
product=res/'layout/feature_ordering_catalog_item_product.xml'
s=re.sub(r'<TextView (?=[^>]*android:id="@id/tvPrice(?:Small|Large)")','<ru.local.mcd.MenuPrice ',product.read_text())
assert s.count('<ru.local.mcd.MenuPrice ')==2
product.write_text(s)

# The original fragment, view IDs, child views, layout constraints and handlers stay in place.
for layout,ids,widget,kind in [
 ('cart_fragment',['mopLayoutProceed','deliveryProceedLayout'],'LinearLayout','Proceed'),
 ('ordering_checkout_fragment',['btnProceed'],'Button','Payment'),
 ('ordering_payment_retry_fragment',['btnPay'],'Button','Payment')]:
 path=res/f'layout/feature_{layout}.xml'
 s=path.read_text()
 cls='ru.local.mcd.PriceMode$'+kind
 for field in ids:
  if re.search(r'<view class="'+re.escape(cls)+r'" [^>]*android:id="@id/'+field+'"',s):continue
  start=re.search(r'<'+widget+r' (?=[^>]*android:id="@id/'+field+'")',s)
  assert start,field
  if widget=='LinearLayout':
   end=s.index('</LinearLayout>',start.end())
   assert '<LinearLayout' not in s[start.end():end]
   s=s[:end]+'</view>'+s[end+len('</LinearLayout>'):]
  s=s[:start.start()]+f'<view class="{cls}" '+s[start.end():]
 path.write_text(s)

for layout,fields in {
 'cart_fragment':'tvMopTotalPrice tvDeliveryTotalPrice tvMopTotalInfo tvDeliveryTotalInfo',
 'cart_item_total':'tvTotalAmount tvTotalTitle',
 'cart_item_totals':'tvSubTotal tvSubTotalName',
 'cart_item_product':'tvAmount tvOldAmount',
 'cart_item_product_test':'tvAmount',
 'cart_catalog_item_product':'tvPriceSmall tvPriceLarge',
 'cart_recommended_item':'tvPriceLarge',
 'cart_product_item_choice_card':'tvAdditionalPrice',
 'catalog_item_product':'tvPrice',
 'catalog_item_product_header':'tvPrice',
 'ordering_product_item_size_button':'tvPrice',
 'ordering_product_item_addition':'tvAdditionalPrice',
 'ordering_product_item_choice_card':'tvAdditionalPrice',
 'pick_product_item_product':'tvAdditionalPrice',
 'ordering_product_fragment':'tvTotalPrice',
}.items():
 path=res/f'layout/feature_{layout}.xml'
 s=path.read_text()
 for field in fields.split():
  suffix=r'(?=[^>]*android:id="@id/'+field+'")'
  s=re.sub('<TextView '+suffix,'<ru.local.mcd.MenuPrice ',s)
  assert re.search('<ru.local.mcd.MenuPrice '+suffix,s),(layout,field)
 path.write_text(s)
path=res/'layout/feature_ordering_catalog_fragment.xml'
s=re.sub(r'<ImageView (android:id="@id/ivLogo(?:Bw)?" [^>]*?)app:srcCompat=',r'<ru.local.mcd.MenuMark \1android:src=',path.read_text())
assert s.count('ru.local.mcd.MenuMark')==2
path.write_text(s)
