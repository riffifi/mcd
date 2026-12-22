import json
from pathlib import Path
for item in json.loads(Path('work/res/raw/products.json').read_text())['items']:
    for field in ('description','snippetDescription'):
        s=item.get(field) or ''
        if 'vkusnoitochka.ru' in s and 'http' not in s:
            print(s.replace('\r',' ').replace('\n',' '))
