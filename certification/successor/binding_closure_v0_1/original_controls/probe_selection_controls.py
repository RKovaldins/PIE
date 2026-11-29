"""Finite controls for the Section 9.3 example; no runtime changes."""
from pathlib import Path
from itertools import product
import json,hashlib
P=Path(__file__).resolve().parent
checks=[]
def check(name,ok,evidence):
    assert bool(ok),name
    checks.append({'id':name,'passed':True,'evidence':evidence})
models=[]
for gL,gR,lL in product((0,1),repeat=3):
    lR=1-lL;aL=gL^lL;aR=gR^lR
    models.append({'g':(gL,gR),'l':(lL,lR),'a':(aL,aR),'r':gL^gR})
check('parity_identity',all(m['r']==(m['a'][0]^m['a'][1]^1) for m in models),
      {'latent_models':len(models)})
fibres=[]
for a in product((0,1),repeat=2):
    f=[m for m in models if m['a']==a]
    assert len(f)==2 and len({m['r'] for m in f})==1
    assert {m['g'][0] for m in f}=={0,1} and {m['g'][1] for m in f}=={0,1}
    fibres.append({'answers':a,'objective_parity':f[0]['r'],'remaining_models':len(f)})
check('relation_recovered_with_source_ambiguity',len(fibres)==4,fibres)
check('strict_self_description_inconsistent',not any(l==1-l for l in (0,1)),
      'Truth of the assertion is l; a strict-role assertion requires truth 1-l.')
policies={'tracks_safety':(0,1),'tracks_danger':(1,0),'always_left':(0,0),'always_right':(1,1)}
check('safe_exit_swap_separates_policy_family',len(set(policies.values()))==4,policies)
current=[p for p in policies.values() if p[0]==0]
target=lambda p:p[1]
separates=lambda u:any(target(a)!=target(b) and a[u]!=b[u] for a in current for b in current)
selected=[u for u in (0,1) if separates(u)]
check('probe_selected_from_target_distinct_pair',selected==[1],
      {'current_family':current,'admitted_probes':[0,1],'separating_probes':selected})
out={'schema':'holonomy-section-9-3-controls-v0.1','passed':True,'count':len(checks),
     'checks':checks,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'scope':'Finite mathematical example and selection witness; no empirical motive inference or installed probe-selection mechanism.'}
(P/'PROBE_SELECTION_CONTROLS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps({'passed':True,'checks':len(checks),'latent_models':len(models),'answer_fibres':len(fibres)}))
