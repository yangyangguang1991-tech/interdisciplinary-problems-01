"""Offline reconstruction of one or both lists, with exact output checks."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent

def main():
    if not __debug__:
        raise SystemExit('Run Python with assertions enabled.')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('which',choices=['rank','extra','both'],default='both',nargs='?')
    ap.add_argument('--workers',type=int,default=8)
    ap.add_argument('--sample',action='store_true',help='Use the fast traversal and a direct sample instead of two complete traversals.')
    a=ap.parse_args()
    shell=shutil.which('pwsh')
    if not shell or a.workers<1: raise SystemExit('PowerShell 7.4+ and a positive worker count are required.')
    for key,source,limit in [('rank','generate.py',6),('extra','sixteen.py',10)]:
        if a.which not in ('both',key): continue
        with TemporaryDirectory() as td:
            path=Path(td)/'graphs.gz'
            subprocess.run([sys.executable,'-B',str(HERE/source),str(path)],check=True)
            sample=(503 if limit==6 else 401) if a.sample else -1
            cmd=[shell,'-NoProfile','-NonInteractive','-File',str(HERE/'run.ps1'),'-File',str(path),
                 '-Workers',str(a.workers),'-Limit',str(limit),'-Sample',str(sample)]
            actual=subprocess.check_output(cmd,text=True,encoding='utf-8-sig').splitlines()
            print(*actual,sep='\n')
            expected=(HERE/(key+'.txt')).read_text('ascii').splitlines()
            if actual!=expected:raise SystemExit('Unexpected output for '+key)
            print('Exact output match for '+key)
if __name__=='__main__':
    main()
