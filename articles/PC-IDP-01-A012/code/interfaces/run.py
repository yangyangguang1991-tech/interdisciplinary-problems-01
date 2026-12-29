"""Run inside the unpacked archive. Python 3.10+, PowerShell 7 on .NET 8+."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import json,re,sys,subprocess,tempfile,shutil
p=Path(__file__).resolve().parent
def check(x):
    if not x:raise ValueError("verification failed")
def read(f):return (p/f).read_text('utf-8-sig').strip()
def digest(b):return sha256(b).hexdigest()
def tests(folder,mode):
    folder=Path(folder)
    for name in ['spec39.py','polar39.py','cross39.py','attenuation39.py','Inside39.cs','Five39.cs','Boxes39.cs','Bound39.cs']:
        shutil.copyfile(p/name,folder/name)
    def run(cmd):
        return subprocess.check_output(cmd,cwd=folder).decode('utf8').strip().splitlines()
    def py(name,*xs):return run([sys.executable,'-B','-X','utf8',name]+list(xs))
    def cs(name):
        script="""$ErrorActionPreference='Stop'
Add-Type -Path (Resolve-Path './WHO.cs') -CompilerOptions '/optimize','/checked'
"""
        if name in ['Inside39','Five39']:
            stem='in39' if name=='Inside39' else 'five39'
            for k in (3,4):script+="[WHO]::Run(%d,'%s-%d.bin')\n"%(k,stem,k)
        else:
            for k in (3,4):
                for side in ['lower','upper']:
                    script+="[WHO]::Run('.',%d,'%s')\n"%(k,side)
        return run(['pwsh','-NoProfile','-NonInteractive','-Command',script.replace('WHO',name)])
    def compare(name,rows):
        check(rows==read(name+'.log').splitlines())
        print(name,rows[-1],flush=True)
    compare('attenuation39',py('attenuation39.py'))
    if mode=='quick':
        check(py('cross39.py','--quick')[:4]==read('cross39.log').splitlines()[:4])
        print("PASS independent identities only. No internal tables rebuilt.")
        return
    compare('polar39',py('polar39.py'))
    for f in ('Inside39','Boxes39','Five39'):compare(f,cs(f))
    compare('cross39',py('cross39.py'))
    if mode=='full':compare('Bound39',cs('Bound39'))
    else:print('Skipping only the final five-interior sign traversal.')

if __name__=='__main__':
    mode='full' if '--full' in sys.argv else 'quick'
    with tempfile.TemporaryDirectory() as folder:
        tests(folder,mode)
    print('PASS',mode)
