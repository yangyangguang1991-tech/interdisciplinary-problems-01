from pathlib import Path
import json,subprocess,tempfile,shutil,sys
base=Path(__file__).resolve().parent
for name in sys.argv[1:] or ['list']:
    jobs=json.loads((base/'jobs.json').read_text('utf8'))
    if name=='list':
        for key,j in jobs.items():
            print(key,j['script'],j['result'])
        continue
    for key in jobs if name=='all' else [name]:
        j=jobs[key]
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)/'run'
            shutil.copytree(base/key,d)
            cmd=[sys.executable,'-X','utf8','-B']if j['script'].endswith('.py')else['node']
            cmd.extend([j['script']]+j['args'])
            data=(d/j['stdin']).read_bytes()if j['stdin']else b''
            out=subprocess.run(cmd,input=data,cwd=d,stdout=subprocess.PIPE,check=True).stdout
            t=out.decode('utf-8-sig').replace('\r\n','\n').strip()
            print(key,t[:500])
            prior=d/'observed.txt'
            if prior.is_file():
                old=prior.read_text('utf-8-sig').strip()
                if old!=t:print('Output differs. Inspect ordering, timings, versions and numerical values.')
                else:print('Output matches.')
