import json
from pathlib import Path
from menu_rules import rename
def cases(value):
    if isinstance(value,list):
        for item in value: cases(item)
    elif isinstance(value,dict):
        for k,v in value.items():
            if k in ('name','title','heading','info_name') and isinstance(v,str):
                s=' '.join(v.split())
                print(s,rename(s) if '://' not in s else s,sep='\n')
            else: cases(v)
for f in ('products','catalog','monopoly'):
    cases(json.loads(Path('latest-mcd-rus/res/raw/'+f+'.json').read_text()))
for s,t in [('Биг Хит + Комбо','Биг Мак + МакКомбо'),('Вкусно — и точка','Макдоналдс'),
            ('https://example.org/Комбо','https://example.org/Комбо'),('БИГ ХИТ 99 ₽','Биг Мак 99 ₽')]:
    print(s,t,sep='\n')
