import json, pathlib
path = pathlib.Path('notebooks/data_fetching.ipynb')
nb = json.loads(path.read_text(encoding='utf-8'))
cell = nb['cells'][0]
for i,line in enumerate(cell['source']):
    print(i, repr(line))

