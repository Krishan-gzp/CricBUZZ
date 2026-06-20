import json, pathlib
path = pathlib.Path('notebooks/data_fetching.ipynb')
nb = json.loads(path.read_text(encoding='utf-8'))
for i, cell in enumerate(nb['cells']):
    src = ''.join(cell['source']).strip()
    if not src:
        continue
    lines = src.splitlines()
    print('CELL', i, cell['cell_type'], len(lines), 'lines')
    for line in lines[:5]:
        print(line)
    print('---')

