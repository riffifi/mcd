from pathlib import Path
import json,re
from menu_rules import rules
titles={'catalog_item_tab':None,'catalog_item_category_top':'tvNameTop',
        'catalog_item_product':'tvTitle','product_item_header':'tvProductName',
        'loyalty_product_item':'tvTitle','catalog_offer_card_item_product':'tvProductTitle'}

titles={'ordering_'+k:v for k,v in titles.items()}
titles.update({
    'start_item_catalog_category':None,
    'start_item_story_preview':'tvTitle',
    'ordering_catalog_item_offers':'tvTitle',
    'ordering_catalog_awards_item_header':'tvTitle',
    'offers_item_detail_product':'tvProductTitle',
    'offers_item_detail_title':'tvTitle',
    'offers_item_offer':'tvTitle',
    'offers_item_section':'tvTitle',
    'offers_item_section_chapter':'tvTitle',
    'offers_item_section_header':'tvTitle',
    'offers_item_threshold_offers':'tvTitle',
    'offers_item_threshold_simple_header':'tvTitle',
})

if __name__=='__main__':
    # Generate a single precompiled matcher with the same precedence as the bundled menu.
    pairs=[(r'Вкусный календарь','МакКалендарь')]+[(k,v) for k,v in rules.items() if k!='Вкусный']
    def literal(s):return json.dumps(s,ensure_ascii=False)
    regex=r'(?iu)(?<![\p{L}\p{N}_])(?:'+'|'.join('('+k.replace(' ',r'[\s\p{Z}]+')+')' for k,v in pairs)+r')(?![\p{L}\p{N}_])'
    src='package ru.local.mcd;\nimport java.util.regex.*;\npublic final class CatalogNames {\n'
    src+=' private static final Pattern P=Pattern.compile('+literal(regex)+');\n'
    src+=' private static final String[] VALUES={'+','.join(literal(v) for k,v in pairs)+'};\n'
    src+='''
 public static String display(String name) {
    if(name==null || name.isEmpty() || name.contains("://")) return name;
    Matcher m=P.matcher(Referral.reward(name));
    StringBuffer result=new StringBuffer();
    while(m.find()){
        int i=1;
        while(m.start(i)<0) i++;
        m.appendReplacement(result,Matcher.quoteReplacement(VALUES[i-1]));
    }
    return m.appendTail(result).toString();
 }
}
'''
    Path('.ui/CatalogNames.java').write_text(src)
    for layout,field in titles.items():
        p=Path('work/res/layout/feature_'+layout+'.xml')
        s=p.read_text()
        if field is None:
            s=s.replace('<TextView ','<ru.local.mcd.CatalogTitle ')
        else:
            s=re.sub(r'<TextView(?= [^>]*android:id="@id/'+field+'")','<ru.local.mcd.CatalogTitle',s)
        assert s.count('<ru.local.mcd.CatalogTitle ')==1 and '</TextView>' not in s,layout
        p.write_text(s)
    p=Path('work/res/layout/feature_offers_item_offer.xml')
    text=p.read_text().replace('<ImageView android:id="@id/ivImage"', '<ru.local.mcd.CoffeeOffer android:id="@id/ivImage"')
    assert text.count('<ru.local.mcd.CoffeeOffer ')==1
    p.write_text(text)
    p=Path('work/res/layout/feature_ordering_product_item_description.xml')
    text=p.read_text().replace('<TextView android:id="@id/tvDescription"', '<ru.local.mcd.ProductDescription android:id="@id/tvDescription"')
    assert text.count('<ru.local.mcd.ProductDescription ')==1
    p.write_text(text)
    for layout,field in [('common_product_image','ivImage'),('feature_ordering_product_item_choice_card','ivSelectedProduct')]:
        p=Path('work/res/layout/'+layout+'.xml')
        original='<ImageView android:id="@id/'+field+'"'
        text=p.read_text().replace(original,original.replace('ImageView','ru.local.mcd.CartonImage'))
        assert text.count('<ru.local.mcd.CartonImage ')==1
        p.write_text(text)
