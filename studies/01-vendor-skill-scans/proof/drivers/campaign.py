from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys,os,json,subprocess,time,traceback
stage=Path('../vscan_stage').resolve()
engines={'baseline':Path('/tmp/task5-engine/dokimi'),'after':Path.cwd()}
base='cdec9bd9edf489ca551340282cd6041053cdb859'
subprocess.run(['git','worktree','add','--quiet','--detach','/tmp/task5-engine',base],check=True)
root=Path('/tmp/task5')
output=Path('/tmp/evidence')
pins={r['repository'].replace('/','__'):r['sha'] for r in json.loads((stage/'pins.json').read_text())}
groups={'gpu':['huggingface__skills','amd__skills','NVIDIA__skills'],'agents':['anthropics__skills','google-gemini__gemini-skills','cursor__plugins','openai__skills','openai__plugins']}
groups['cloud']=[n for n in pins if not any(n in g for g in groups.values())]
def git(*args,cwd):
 return subprocess.check_output(['git',*args],cwd=cwd,text=True).strip()
def run(name):
 try:
  p=root/name
  git('reset','--hard','HEAD',cwd=p)
  assert git('rev-parse','HEAD',cwd=p)==pins[name]
  assert not git('status','--porcelain','--untracked-files=all',cwd=p)
  for key,cwd in engines.items():
   dest=output/key/name; dest.mkdir(parents=True,exist_ok=True)
   commands={'scan':['repo','scan',str(p),'--json'],'inspect':['repo','inspect',str(p),'--json'],'budget':['repo','budget',str(p),'--json'],'formats':['catalog','formats','--root',str(p),'--json'],'check':['catalog','check','--root',str(p),'--kind','skills','--strict','--json'],'eval':['catalog','eval',str(p),'--tier','static','--out-dir',str(dest/'evaluation'),'--json']}
   rows=[]; sha=git('rev-parse','HEAD',cwd=cwd)
   for check,args in commands.items():
    cmd=['python','cli.py',*args];start=time.monotonic()
    with (dest/(check+'.json')).open('wb') as f,(dest/(check+'.stderr')).open('wb') as err: ret=subprocess.run(cmd,cwd=cwd,stdout=f,stderr=err).returncode
    rows.append(dict(check=check,argv=cmd,exit=ret,seconds=round(time.monotonic()-start,3)))
    (dest/'commands.json').write_text(json.dumps(dict(source=pins[name],dokimi=sha,cwd=str(cwd),commands=rows),indent=2))
    print(key,name,check,ret,flush=True)
  return True
 except Exception:
  (output/(name+'-error.txt')).write_text(traceback.format_exc());return False
with ThreadPoolExecutor(max_workers=3) as pool: success=all(list(pool.map(run,groups[sys.argv[1]])))
if sys.argv[1]=='agents':
 refs=['NVIDIA__skills','cloudflare__skills','vercel-labs__agent-skills','stripe__ai','openai__skills']
 for name in refs:
  git('reset','--hard','HEAD',cwd=root/name)
  assert git('rev-parse','HEAD',cwd=root/name)==pins[name]
 dest=output/'after/openai__plugins'
 cmd=['python','cli.py','catalog','provenance','--root',str(root/'openai__plugins')]+[arg for n in refs for arg in ('--upstream',str(root/n))]+['--format','json']
 start=time.monotonic()
 with (dest/'provenance.json').open('wb') as f,(dest/'provenance.stderr').open('wb') as err:ret=subprocess.run(cmd,cwd=engines['after'],stdout=f,stderr=err).returncode
 path=dest/'commands.json';receipt=json.loads(path.read_text());receipt['commands'].append(dict(check='provenance',argv=cmd,exit=ret,seconds=round(time.monotonic()-start,3)));path.write_text(json.dumps(receipt,indent=2))
if sys.argv[1]=='cloud':
 tests=['tests/test_repo_compare_interval.py::test_the_row_p_places_zero_where_large_deltas_round_p_at_zero_apart','tests/test_cli_fault_contract.py::test_a_bad_path_is_refused_as_the_quickstart_says[agent run]']
 with (output/'upstream-comparison.txt').open('w') as f:subprocess.run(['python','-m','pytest','-q','--tb=short',*tests],cwd=engines['baseline'],stdout=f,stderr=subprocess.STDOUT)
sys.exit(0 if success else 2)
