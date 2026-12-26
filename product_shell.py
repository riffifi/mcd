"""Keep the Russian binding IDs and class types while changing layout constraints."""
import re, shutil

def apply(res,src):
 def field(layout,id,**options):
  p=res/'layout'/('feature_'+('' if layout.startswith(('advent_','last_order','offers_','profile_','restaurants_','cart_','start_','loyalty_')) else 'ordering_')+layout+'.xml')
  def transform(m):
   tag=m[0]
   for key,value in options.items():
    name=('app:' if key.startswith('layout_constraint') or key in ('drawableStartCompat','backgroundTint','cornerRadius','iconTint') else 'android:')+key
    tag=re.sub(' '+name+'="[^"]*"','',tag)
    if value!=None:tag=tag.replace(' ',f' {name}="{value}" ',1)
   return tag
  out,n=re.subn(r'<[\w.$]+ [^>]*android:id="@id/'+id+'"(?: [^>]*)?/?>',transform,p.read_text())
  assert n==1,(layout,id)
  p.write_text(out)
 def shape(name,color,radius,ripple=False):
  ns='xmlns:android="http://schemas.android.com/apk/res/android"'
  xml=f'<shape {ns}><solid android:color="{color}"/><corners android:radius="{radius}dip"/></shape>'
  if ripple:xml=f'<ripple {ns} android:color="#26000000"><item>{xml}</item></ripple>'
  (res/f'drawable/shell_{name}.xml').write_text(xml)
 shape('action','#ffffbc0d',10,True)
 shape('field','#fff4f4f4',14)
 shape('touch','#00000000',14,True)
 shutil.copyfile(src/'ic_search_black_24.xml',res/'drawable/shell_search.xml')
 bold='@font/shell_bold'
 normal='@font/shell_regular'
 ink='#ff242424'
 head='product_item_header'
 field(head,'productImage',layout_width='0dip',layout_height='216dip',layout_constraintEnd_toEndOf='parent')
 field(head,'tvProductName',layout_constraintTop_toTopOf=None,layout_constraintTop_toBottomOf='@id/productImage',
       layout_constraintStart_toEndOf=None,layout_constraintStart_toStartOf='parent',layout_marginStart='16dip',
       layout_marginEnd='16dip',layout_marginTop='14dip',fontFamily=bold,textSize='26sp',textColor=ink)
 for id in ['tvWeightAndEnergy','tvSettings']:
  field(head,id,fontFamily=normal,textSize='14sp',layout_marginEnd='16dip',layout_marginTop='10dip')
 field('product_item_description','tvDescription',fontFamily=normal,textSize='16sp',lineSpacingExtra='4dip',textColor='#ff474747')
 field('product_fragment','btAddToCart',background='@drawable/shell_action',layout_height='48dip',layout_marginStart='8dip',paddingHorizontal='10dip')
 for id in ['tvPriceText','tvTotalPrice','tvQuantity']:
  field('product_fragment',id,textColor=ink,fontFamily=bold,textSize='16sp')
 for id in ['ivButtonMinus','ivButtonPlus']:
  field('product_fragment',id,background='@drawable/shell_touch',layout_height='48dip',layout_width='48dip')
 field('search_fragment','appBarLayout',background='#ffffffff',paddingBottom='6dip')
 field('search_fragment','etSearch',background='@drawable/shell_field',layout_height='48dip',paddingStart='12dip',
       paddingEnd='46dip',textSize='16sp',textColor=ink,textColorHint='#ff636363',drawableStartCompat='@drawable/shell_search',
       drawablePadding='8dip',fontFamily=normal)
 field('search_fragment','ivClear',layout_width='44dip',layout_height='48dip',scaleType='center',layout_marginEnd='0dip',
       background='@drawable/shell_touch',contentDescription='Очистить поиск')
 field('search_fragment','btnCancel',layout_marginHorizontal='3dip',paddingHorizontal='6dip',minWidth='0dip',
       layout_height='48dip',background='@drawable/shell_touch',textColor=ink,textSize='14sp',textAllCaps='false',fontFamily=bold)
 field('search_fragment','notFoundText',fontFamily=bold,textSize='19sp',textColor=ink)
 for target,asset in [('mop_image','im_sq_m_pod_table_service_current'),('dff_image','im_sq_m_delivery_scooter_current')]:
  shutil.copyfile(src/(asset+'.xml'),res/f'drawable/{target}.xml')
 modal='last_order_address_modal_default'
 field(modal,'tv_title',text='Как получить заказ?',textColor=ink,fontFamily=bold,
       textSize='23sp',layout_constraintEnd_toEndOf='parent')
 for name,label in [('btn_mop','В ресторане'),('btn_dff','Доставка')]:
  field(modal,name,text=label,textColor=ink,fontFamily=bold,textSize='14sp',textAllCaps='false',
        background='@drawable/shell_action',backgroundTint='#ffffbc0d',layout_marginHorizontal='10dip',minHeight='48dip')
 for name in ['iv_ordering','iv_dff']:
  field(modal,name,layout_height='122dip',layout_marginTop='8dip',scaleType='fitCenter')
 for layout,id,size in [('offers_item_section_header','tvTitle',23),('offers_item_offer','tvTitle',17),('offers_item_detail_header','tvHeader',24)]:
  field(layout,id,fontFamily=bold,textSize=str(size)+'sp',textColor=ink)
 for id in ['tvSubtitle','tvDate']:
  field('offers_item_offer',id,fontFamily=normal,textColor='#ff575757')
 field('offers_item_section_header','btnOther',fontFamily=bold,textColor=ink)
 shape('shortcut','#fff6f6f6',14,True)
 for action,icon,id in [('EnterPromoCode','gift_card','icEnterPromoCode'),('FavouriteProduct','favorite','icFavouriteProduct'),('MyOrders','food','icMyOrders')]:
  shutil.copyfile(src/f'ic_{icon}_color_filled_32.xml',res/f'drawable/shell_profile_{icon}.xml')
  field('profile_more_fragment',id,src='@drawable/shell_profile_'+icon,layout_width='32dip',layout_height='32dip')
  field('profile_more_fragment','btn'+action,background='@drawable/shell_shortcut')
 import journey
 journey.apply(res,src,field,shape)
