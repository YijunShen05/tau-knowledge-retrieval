"""Small matched Task 101 supplement. Read-only access to the frozen experiment."""
import os,sys,json,hashlib,subprocess,fcntl
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
OUT=Path(__file__).resolve().parents[2]/"local-runs"/"flash-gpt52-combo-101-4x"
OUT.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(OUT.parents[1]/'ds4x'))
import run_wiki_clarify_4x as combo
r=combo.runner
r.logger.remove()
r.OUT=OUT
GPT='openrouter/openai/gpt-5.2'
old=combo.RUNS/combo.OUTPUTS['bm25'].name
lock=(OUT/'run.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
cfg,addon,plan=combo.prepare('bm25')
orig=combo.load(old/'design.json')
assert all(orig[x]==plan[x] for x in plan)
assert subprocess.check_output(['git','-C',str(r.REPO),'rev-parse','HEAD'],text=True).strip()==r.PIN
assert not subprocess.check_output(['git','-C',str(r.REPO),'status','--porcelain','--','src/tau2','data/tau2/domains/banking_knowledge'])
task=next(t for t in combo.environment.get_tasks() if t.id=='task_101')
hist=combo.load(combo.RUNS/'ds1017-native-4x/task_101/bm25/results.json')
assert hist['info']['user_info']['llm']==GPT
assert hist['tasks'][0]['user_scenario']==task.model_dump(mode='json')['user_scenario']
cfg=cfg.model_copy(update={'llm_user':GPT,'llm_args_user':hist['info']['user_info']['llm_args']})
assert cfg.llm_args_user=={'reasoning_effort':'low'}
assert list(task.evaluation_criteria.reward_basis)==['DB']
assert r.SEEDS==[54907,280679,91421,806309]
digest=hashlib.sha256()
for p in sorted([r.DATA/'db.json',r.DATA/'tasks.json',*r.DATA.glob('tasks/*.json'),*r.DATA.glob('documents/*.json')]):
 digest.update(str(p.relative_to(r.DATA)).encode()+b'\0'+hashlib.sha256(p.read_bytes()).digest())
assert digest.hexdigest()==orig['dataset_sha256']
plan.update(task_ids=[task.id],episodes=4,workers=4,request_deadline=120,config=cfg.model_dump(mode='json'),scoring=['official DB','v1.0.1 offline DB'],nl_judge=None,nl_judge_args=None)
sha=hashlib.sha256(json.dumps(plan,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
if (OUT/'preflight.json').exists():assert combo.load(OUT/'preflight.json')['plan_sha256']==sha
r.save(OUT/'preflight.json',dict(plan,plan_sha256=sha))
print('Verified',sha,'seeds',r.SEEDS,flush=True)
if '--run' not in sys.argv:sys.exit()
approval=combo.load(OUT/'batch-confirmation.json')
assert approval['plan_sha256']==sha and approval['user_reply'].strip()
r.save(OUT/'design.json',dict(plan,preflight_sha256=sha))
for name in ("DEEPSEEK_API_KEY","OPENROUTER_API_KEY"):
 if not os.environ.get(name): raise RuntimeError("Set " + name)
timeout=r.httpx.Timeout(60,connect=12)
r.native_deepseek.install(r.llm_utils,client=r.OpenAI(api_key=os.environ['DEEPSEEK_API_KEY'],base_url=r.native_deepseek.ENDPOINT,http_client=r.httpx.Client(transport=r.DeadlineTransport(120),timeout=timeout),timeout=timeout,max_retries=1))
complete=r.llm_utils.completion
def record(*args,model,**kwargs):
 assert r.trial_task.get()==task.id and model in (r.native_deepseek.MODEL,GPT)
 if r.blocked.is_set():raise RuntimeError('provider stop')
 try:
  if model==GPT:kwargs.setdefault('timeout',120)
  res=complete(*args,model=model,**kwargs)
 except Exception as exc:
  status=getattr(exc,'status_code',None)
  if status in (401,402,403):r.blocked.set()
  print('provider error',model,type(exc).__name__,status,flush=True)
  raise
 raw=res.to_dict()
 with r.receipt.get().open('a') as f:
  f.write(json.dumps(dict(requested_model=model,**{k:raw.get(k) for k in ('id','model','usage','created')}))+'\n')
 return res
r.llm_utils.completion=record
r.ATTEMPTS=1
with ThreadPoolExecutor(max_workers=4) as pool:
 print(list(pool.map(lambda i:r.run_trial(task,i,cfg),range(4))))
for i,s in enumerate(r.SEEDS):
 p=r.trial_path(task.id,i)
 assert p.exists()
 raw=combo.load(p)
 assert raw['policy'].endswith(orig['assistant_addition'])
 assert {rec['requested_model'] for rec in r.read_receipts(p.parent/'receipts.jsonl')}=={GPT,r.native_deepseek.MODEL}
print('Verified four matched policies and receipts.')
