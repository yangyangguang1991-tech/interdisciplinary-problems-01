"""Validate the local distribution using only the standard library."""
from pathlib import Path
import hashlib, json, subprocess, sys
base=Path(__file__).resolve().parent
def require(x,msg):
    if not x:
        raise ValueError(msg)
records={}
for kind in ('entries','objects','families','articles'):
    for f in sorted((base/kind).glob('*/*.json')):
        if f.name not in ('ENTRY.json','OBJECT.json','FAMILY.json','ARTICLE.json'):
            continue
        row=json.loads(f.read_text('utf8'))
        rid=row['id']
        require(rid==f.parent.name and rid not in records,rid)
        records[rid]=row
        for key in ('path','pdf','tex','proof','code','references_path','article'):
            if key in row:
                p=(f.parent/row[key]).resolve()
                require(p.is_relative_to(base) and p.is_file(),str(p))
for r in records.values():
    for field in ('entry_ids','object_ids','family_ids','article_ids'):
        for val in r.get(field,[]):
            require(val in records,val)
    for item in r.get('contributions',[]):
        require(item['entry_id'] in records,item['entry_id'])
require(len(records)==520,'Expected 520 records across four types')
from concurrent.futures import ThreadPoolExecutor
def check_file(line):
    expected,p=line.split('  ',1)
    f=(base/p).resolve()
    require(f.is_relative_to(base),p)
    require(hashlib.sha256(f.read_bytes()).hexdigest()==expected,p)
    return 1
with ThreadPoolExecutor(max_workers=8) as pool:
    count=sum(pool.map(check_file,(base/'SHA256SUMS').read_text('ascii').splitlines()))
print('Verified',count,'files and',len(records),'records.')
if '--math' in sys.argv:
    for p in sorted((base/'articles').glob('*/verify.py')):
        print(p.parent.name,flush=True)
        subprocess.run([sys.executable,'-B','-X','utf8',str(p)],cwd=p.parent,check=True)
