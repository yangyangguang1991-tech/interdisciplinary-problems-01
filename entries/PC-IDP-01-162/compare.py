"""Recompute both elimination trees, then compare their rational exceptions."""
from pathlib import Path
import json
import subprocess
import sys

here = Path(__file__).resolve().parent
union = json.loads((here / 'slopes.json').read_text('ascii'))
traces = []
for cmd in ([sys.executable, '-B', 'coordinate.py'], ['node', 'partners.js']):
    data = subprocess.check_output([*cmd, 'slopes.json', '--trace'], cwd=here, text=True)
    body, record = data.rstrip().rsplit('\n', 1)
    print(body)
    traces.append(json.loads(record))
py, js = traces
if not (union.keys() == py.keys() == js.keys() and len(union) == 216):
    raise ValueError('Different linear cases')
for key in union:
    if sorted(set(py[key]) | set(js[key])) != union[key]:
        raise ValueError(key)
common = sum(len(set(py[k]) & set(js[k])) for k in union)
different = sum(py[k] != js[k] for k in union)
if (sum(map(len, union.values())), common, different) != (484, 465, 7):
    raise ValueError('Trace mismatch')
print('PASS: 216 case-residue pairs, 465 shared restarts, 484 in the union.')
