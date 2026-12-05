from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys,os,json,time,subprocess
stage=Path('../vscan_stage').resolve()
pins=json.loads((stage/'pins.json').read_text())
out=Path('/tmp/evidence');base=Path('/tmp/task5')
def run(row):
 name=row['repository'].replace('/','__');p=base/name;d=out/name;d.mkdir()
 subprocess.run(['git','-C',p,'reset','--hard','HEAD'],check=True,stdout=subprocess.DEVNULL)
 assert subprocess.check_output(['git','-C',p,'rev-parse','HEAD'],text=True).strip()==row['sha']
 assert not subprocess.check_output(['git','-C',p,'status','--porcelain','--untracked-files=all'])
 commands={'scan':['repo','scan',str(p),'--json'],'inspect':['repo','inspect',str(p),'--json'],'budget':['repo','budget',str(p),'--json'],'formats':['catalog','formats','--root',str(p),'--json'],'check':['catalog','check','--root',str(p),'--kind','skills','--strict','--json'],'eval':['catalog','eval',str(p),'--tier','static','--out-dir',str(d/'evaluation'),'--json']}
 rows=[]
 for key,args in commands.items():
  cmd=['python','cli.py',*args];t=time.monotonic()
  with (d/(key+'.json')).open('wb') as f,(d/(key+'.stderr')).open('wb') as e:ret=subprocess.run(cmd,stdout=f,stderr=e).returncode
  rows.append(dict(check=key,argv=cmd,exit=ret,seconds=round(time.monotonic()-t,3)))
  (d/'commands.json').write_text(json.dumps(dict(source=row['sha'],dokimi=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),cwd=str(Path.cwd()),commands=rows),indent=2))
  print(name,key,ret,flush=True)
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,pins))
