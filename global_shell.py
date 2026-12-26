"""Build from original decoded resources only. Run in the experimental worktree."""
from pathlib import Path
import re,sys,shutil,subprocess,zipfile
root=Path(sys.argv[1]).resolve()
base=root/'latest-mcd-rus'
global_res=root/'latest-mcd-global/res'
work=Path('.global-shell-v2')
if work.exists(): raise SystemExit('Use a fresh build directory')
shutil.copytree(base,work,ignore=shutil.ignore_patterns('build','dist'))
res=work/'res'
def change(name,fn):
 p=res/name
 s=p.read_text()
 out=fn(s)
 assert s!=out,name
 p.write_text(out)
def attr(s,key,value):
 s=re.sub(r' '+key+'="[^"]*"','',s)
 return s.replace(' ',f' {key}="{value}" ',1)
def edit(s,field,attrs):
 def apply(m):
  result=m[0]
  for k,v in attrs.items():result=attr(result,k,v)
  return result
 out,n=re.subn(r'<[\w.$]+ [^>]*android:id="@id/'+field+r'"[^>]*>',apply,s)
 assert n==1,field
 return out
change('values/strings.xml',lambda s:re.sub(r'(<string name="app_name">)[^<]*',r'\1Global RU · Неофициальная',s))
for name,icon in zip(['start','offers','menu','map','more'],['discover','deals','food','location','more']):
 for state in ['default','color_filled']:
  src=global_res/f'drawable/ic_{icon}_{state}_32.xml'
  shutil.copyfile(src,res/f'drawable/shell_{name}_{state}.xml')
 (res/f'drawable/ic_{name}_selector.xml').write_text(f"""<selector xmlns:android="http://schemas.android.com/apk/res/android">
 <item android:state_checked="true" android:drawable="@drawable/shell_{name}_color_filled"/>
 <item android:state_selected="true" android:drawable="@drawable/shell_{name}_color_filled"/>
 <item android:drawable="@drawable/shell_{name}_default"/>
</selector>""")
change('layout/activity_main.xml',lambda s:edit(s,'bottomNavView',{'app:itemIconSize':'32dip','app:itemIconTint':'@null','app:itemTextColor':'#ff292929','android:elevation':'8dip'}))
for name in ['common_ic_appbar_logo','common_ic_appbar_logo_new','feature_ordering_search_bar_logo']:
 src=(global_res/'drawable/im_mcd_golden_arches.xml').read_text()
 (res/f'drawable/{name}.xml').write_text(src.replace('140.0dip','37dip').replace('123.0dip','32.5dip'))
(res/'drawable/shell_header.xml').write_text((res/'drawable/appbar_background.xml').read_text().replace('?colorPrimary','#ffffffff'))
for layout in ['feature_ordering_catalog_fragment','feature_start_fragment_start2']:
 change('layout/'+layout+'.xml',lambda s:s.replace('@drawable/appbar_background"','@drawable/shell_header"').replace('app:tint="@color/white"','app:tint="#ff292929"'))
for weight in ['bold','regular']:
 shutil.copyfile(root/'work/res/font'/('tasty_gothic_'+('book' if weight=='regular' else 'demi')+'.otf'),res/f'font/shell_{weight}.ttf')
def card(s):
 for field,bold in [('tvTitle',True),('tvPriceSmall',False),('tvPriceLarge',True)]:
  s=edit(s,field,{'android:fontFamily':'@font/shell_'+('bold' if bold else 'regular'),'android:textColor':'#ff292929','android:textSize':'14sp' if bold else '12sp','android:letterSpacing':'0.01' if bold else '-0.01'})
 return s.replace('@color/bg_secondary','#ffffffff')
change('layout/feature_ordering_catalog_item_product.xml',card)
change('drawable/feature_ordering_add_yellow_back_white_cross.xml',lambda s:s.replace('@color/text_tertiary','#ff292929').replace('@dimen/corner_8','20dip'))
subprocess.run(['java','-jar',str(root/'apktool.jar'),'b',str(work),'-o','global-unsigned.apk'],check=True)
