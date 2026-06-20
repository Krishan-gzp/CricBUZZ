import json, pathlib
path = pathlib.Path('notebooks/data_fetching.ipynb')
nb = json.loads(path.read_text(encoding='utf-8'))
for i, cell in enumerate(nb['cells']):
    src = ''.join(cell['source'])
    if cell['cell_type'] != 'code':
        continue
    lines = [line.strip() for line in src.splitlines() if line.strip()]
    if not lines:
        continue
    header = lines[0]
    url_line = next((line for line in lines if line.startswith('url')), None)
    print(i, header, url_line)

