"""Prepare the local Russian catalog for the separate global APK build."""
import json
from pathlib import Path
from xml.etree import ElementTree as ET

def build():
    source=Path('work/res/raw')
    data={name:json.loads((source/(name+'.json')).read_text()) for name in ('products','restaurants','catalog','cities')}
    live=lambda name: [item for item in data[name]['items'] if not item.get('deleted')]
    products={p['id']:{k:p.get(k) for k in ('name','description','weight','energyKcal','allergens')} for p in live('products')}
    groups={g['id']:g for g in live('catalog')}
    categories=[dict(id=k,title=g.get('title'),main=bool(g.get('inMain')),
                     products=[p for p in g.get('products',[]) if p in products],
                     children=[p for p in g.get('subcategories',[]) if p in groups])
                for k,g in groups.items()]
    cities={c['id']:c['name'] for c in live('cities')}
    stores=[]
    for r in live('restaurants'):
        loc=r.get('location') or {}
        if not r.get('address') or not (-90<=loc.get('lat',999)<=90 and -180<=loc.get('lon',999)<=180):
            continue
        stores.append({k:r.get(k) for k in ('id','address','location','temporarilyClosed','openingSoon','breakfast','mccafe','delivery','tableService')})
        stores[-1]['city']=cities.get(r.get('city'),'')
    stores.sort(key=lambda r:r['city'])
    assert stores and any(g['products'] for g in categories)
    assert any(p['name']=='Биг Мак' for p in products.values())
    result=dict(region='RU',language='ru',currency='RUB',prices={'Пирожок Вишневый':97,'Орешки со сгущенным молоком':149,'Капкейк Солёная карамель':219,'Творожник':85},priceSource='Пример из меню одного ресторана · 22.12.2026',products=products,
                categories=categories,restaurants=stores,updated={k:v['lastUpdated'] for k,v in data.items()})
    out=Path('.global-region/ru.json')
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result,ensure_ascii=False,separators=(',',':')))
    print(len(products),'product records,',len(stores),'locations,',len(categories),'catalog groups')
    print(len(ET.parse('latest-mcd-global/res/values-ru-rRU/strings.xml').findall('string')),'Russian regional strings')
if __name__=='__main__':
    build()
