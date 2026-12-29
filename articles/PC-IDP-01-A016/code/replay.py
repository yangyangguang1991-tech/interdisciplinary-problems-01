"""Re-run the numbered jobs starting from a new copy of each input set."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from hashlib import sha256
import argparse,csv,json,os,shutil,subprocess,sys,tempfile
_output_lock = Lock()


def report(action, identifier):
    with _output_lock:
        print(action, identifier, flush=True)


def digest(raw):return sha256(raw).hexdigest()
def normalized(raw):
    return raw.decode('utf-8-sig').replace('\r\n','\n').strip()
def inputs(base):
    stream=bytearray()
    for p in sorted(base.rglob('*'),key=lambda s:s.relative_to(base).as_posix()):
        if not p.is_file() or p.name == 'observed.txt' or '__pycache__' in p.parts:continue
        stream.extend((digest(p.read_bytes())+'  '+p.relative_to(base).as_posix()+'\n').encode('ascii'))
    return digest(stream)
def run_job(job):
    directory=(base/job['Directory']).resolve()
    if not directory.is_relative_to(base):raise ValueError(job)
    q=json.loads((directory.parent/'jobs.json').read_text('utf8'))[directory.name]
    expected=(directory/'observed.txt').read_bytes()
    if inputs(directory)!=job['Input manifest SHA-256'] or digest(expected)!=job['Reference SHA-256']:
        raise ValueError('Changed inputs or reference for '+job['Job'])
    if q['args']!=json.loads(job['Arguments']) or (q['stdin'] or '')!=job['Standard input'] or q['script']!=job['Program']:
        raise ValueError('Changed job specification for '+job['Job'])
    if catalog_only:
        report('Verified', job['Job'])
        return 1
    with tempfile.TemporaryDirectory()as tmp:
        target=Path(tmp)/'task'
        shutil.copytree(directory,target,ignore=shutil.ignore_patterns('observed.txt','__pycache__'))
        cmd=[sys.executable,'-X','utf8','-B','-u']if q['script'].endswith('.py')else['node']
        env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
        data=(target/q['stdin']).read_bytes()if q['stdin']else b''
        proc=subprocess.run(cmd+[q['script']]+q['args'],input=data,capture_output=True,cwd=target,env=env)
        if proc.returncode:raise RuntimeError(job['Job']+' exited with '+str(proc.returncode)+'\n'+proc.stderr.decode(errors='replace')[-1000:])
        result=proc.stdout
    if normalized(result)!=normalized(expected):raise ValueError('Output mismatch for '+job['Job'])
    report('Matched', job['Job'])
    return 1
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jobs',nargs='*',help='Job identifiers such as 002-09. Omit to select every numbered job.')
    parser.add_argument('--workers',default=1,type=int)
    parser.add_argument('--records-only',action='store_true',help='Check recorded artifacts without executing the mathematical programs.')
    args=parser.parse_args()
    if args.workers<1 or not __debug__:parser.error('Use at least one worker and keep Python assertions enabled.')
    catalog_only=args.records_only
    base=Path(__file__).resolve().parent
    manifest=base/'indexes'/'Replay.csv' if (base/'indexes').exists()else base/'Replay.csv'
    with manifest.open(encoding='utf-8-sig',newline='')as f:
        rows=list(csv.DictReader(f))
    index={row['Job']:row for row in rows}
    if len(index)!=len(rows) or not rows:raise ValueError('Empty or duplicate job register')
    requested=set(args.jobs)if args.jobs else set(index)
    if requested-index.keys():parser.error('Unknown job identifier')
    order=['008-06','002-09','012-03','006-07','008-02']
    selected=sorted((index[k]for k in requested),key=lambda row:(order.index(row['Job'])if row['Job'] in order else 99,row['Job']))
    with ThreadPoolExecutor(max_workers=args.workers)as ex:
        total=sum(ex.map(run_job,selected))
    print('Verified inputs and references' if catalog_only else 'Fresh jobs matched',total)
