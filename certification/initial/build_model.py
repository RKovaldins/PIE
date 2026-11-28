"""Recover the manuscript model, preserving claim roles and dependency identities."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT=Path(__file__).resolve().parents[3]
A=Path(__file__).resolve().parent
M=ROOT/'PIE_v2.0/piles/research_process_discovery_update_v0_1/manuscripts'
P=M/'dichotomy_of_a_multifaceted_holonomy_v0_13_working_files'
OBJECTS=A/'objects';OBJECTS.mkdir(exist_ok=True)
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def digest(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as stream:
        for b in iter(lambda:stream.read(4*1024*1024),b''):h.update(b)
    return h.hexdigest()
def bind(p):return {'path':str(p),'sha256':digest(p)}
def save(name,obj):(A/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

case=read(P/'MANUSCRIPT_CASE.json')
models=read(P/'MODEL_INVENTORY.json')
theorems=read(P/'THEOREM_DEPENDENCIES.json')
manifest=read(P/'SOURCE_MANIFEST.json')
nodes={};edges=[];missing=[]
def reference(ref,role,selector=None):
    name=ref.get('path');expected=ref.get('sha256')
    if not isinstance(name,str) or not isinstance(expected,str):return
    key=(name,expected)
    if key not in nodes:
        path=Path(name)
        node={'original_path':name,'sha256':expected,'role':role,'status':'UNRESOLVED_SOURCE'}
        if path.is_file():
            actual=digest(path)
            if actual==expected:
                target=OBJECTS/(expected+path.suffix)
                if not target.exists():shutil.copy2(path,target)
                node.update(status='CURRENT_BYTES_MATCH',snapshot=str(target),bytes=path.stat().st_size)
            else:node.update(status='HISTORICAL_BYTES_DIFFER',current_sha256=actual)
        nodes[key]=node
        if node['status']!='CURRENT_BYTES_MATCH':missing.append(node)
    edges.append({'target_sha256':expected,'target_path':name,'role':role,'selector':selector or ref.get('pointer')})
def walk(value,role):
    if isinstance(value,dict):
        reference(value,role)
        for key,child in value.items():walk(child,role+'/'+key)
    elif isinstance(value,list):
        for i,child in enumerate(value):walk(child,role+'/'+str(i))

for name in ['MANUSCRIPT_CASE.json','CLAIM_LEDGER.json','MODEL_INVENTORY.json','THEOREM_DEPENDENCIES.json','SOURCE_MANIFEST.json','CURRENT_AUTHORING.json','dichotomy_of_a_multifaceted_holonomy.tex']:
    path=P/name;reference(bind(path),'model_root/'+name)
walk(case,'claim_and_authoring_dependencies')
walk(models,'model_dependencies')
walk(theorems,'theorem_dependencies')
walk(manifest,'research_record_dependencies')
reference(bind(M/'dichotomy_of_a_multifaceted_holonomy_v0_13/dichotomy_of_a_multifaceted_holonomy_v0_13.pdf'),'manuscript')

record=ROOT/'PIE_v2.0/piles/PIE_development_v0_1/builds/cluster_theory_zoo_collision_v0_1/LIVE_CLUSTER.json'
snapshot=read(record)['snapshots']['cluster_expand']
program=P/'generated_quotient_original.py'
reference(bind(record),'executed_model_parent')
reference(bind(program),'generated_program')
model={'schema':'pie-manuscript-research-model-v0.1','identity':'dichotomy_holonomy_cognition_candidate_v0_1','label_proposed_for_experiment':'proof of cognition','parent':bind(P/'MANUSCRIPT_CASE.json'),'claims':case['claims'],'model_groups':models['models'],'theorem_dependencies':theorems['theorems'],'dependency_graph':{'nodes':list(nodes.values()),'edges':edges,'unresolved':missing,'boundary':'All bound references declared in the manuscript case, model inventory, theorem collection and research manifest. A referenced file is an atomic dependency; this inventory does not treat every reference appearing in a tool registry as a dependency of the theorem.'},'executable_instance':{'carrier':'four rational source coordinates','retained_state':'three recovered rational coordinates','contract':snapshot['contract'],'solution':snapshot['solution'],'source_evidence':bind(record),'program':bind(program)},'formal_challenge':{'source':'formal/Definitions.lean','selected_property':'Projection transports every finite iteration of the declared source operation to its reduced operation; distinct source states may have the same transported state.','coverage':'Selected executable continuation construction. The remaining manuscript statements retain their declared proof/evidence roles and require separate formalization if included in the certification target.'},'interpreted_claim':{'label':'cognition','domain':None,'identity_criterion':None,'interpretation_bridge':None,'scope_of_equivalence':None,'unique_human_model_claim':None,'status':'TO_BE_INTERROGATED'},'residue':case['residue']}
save('MODEL.json',model)
save('MODEL_DEPENDENCIES.json',model['dependency_graph'])
save('BUILD_RECEIPT.json',{'schema':'pie-domain-model-build-v0.1','model':bind(A/'MODEL.json'),'declared_claims':len(case['claims']),'model_groups':len(models['models']),'theorem_documents':len(theorems['theorems']),'dependency_nodes':len(nodes),'dependency_edges':len(edges),'current_bound_nodes':len(nodes)-len(missing),'unresolved_nodes':missing,'scope':'Source-bound research model and formal-challenge input; no cognition certification asserted.'})
print(json.dumps({'claims':len(case['claims']),'models':len(models['models']),'theorems':len(theorems['theorems']),'dependency_nodes':len(nodes),'unresolved_nodes':len(missing),'model':bind(A/'MODEL.json')}))
