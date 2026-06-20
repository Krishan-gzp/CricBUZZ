import json, pathlib
path = pathlib.Path('notebooks/data_fetching.ipynb')
nb = json.loads(path.read_text(encoding='utf-8'))
print('CELLS', len(nb['cells']))
for i, cell in enumerate(nb['cells']):
    src = ''.join(cell['source'])
    print('CELL', i, cell['cell_type'])
    print(src[:1000])
    print('---')
