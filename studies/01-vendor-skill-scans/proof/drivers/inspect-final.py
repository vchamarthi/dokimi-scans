import json,subprocess,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
d=Path('/tmp/evidence/inspect');d.mkdir()
def run(row):
 slug=row['repository'].replace('/','__');root=Path('/tmp/task5')/slug
 subprocess.run(['git','-C',str(root),'reset','--hard','HEAD'],check=True,stdout=subprocess.DEVNULL)
 assert subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()==row['sha']
 cmd=['python','cli.py','repo','inspect',str(root),'--json'];start=time.monotonic()
 with (d/(slug+'.json')).open('wb') as f,(d/(slug+'.stderr')).open('wb') as e:subprocess.run(cmd,stdout=f,stderr=e,check=True)
 return {'repository':row['repository'],'source':row['sha'],'argv':cmd,'exit':0,'seconds':round(time.monotonic()-start,3)}
with ThreadPoolExecutor(max_workers=3) as pool: rows=list(pool.map(run,json.loads(Path('../vscan_stage/pins.json').read_text())))
(d/'commands.json').write_text(json.dumps({'dokimi':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'cwd':str(Path.cwd()),'commands':rows},indent=2))
