"""Replay the existing fixed Epoch-5 application with isolated recovery inputs.

The old seeded audit is preserved. Its actual recovered payload, replay law,
finite decoy family, alpha-renaming transport and null/ghost aperture are bound
before the independent Python processes commit their results.
"""
import ast,copy,hashlib,importlib.util,inspect,json,os,subprocess,sys,types
from pathlib import Path

SOURCE_HERE=Path(__file__).resolve().parent
SUCC=SOURCE_HERE.parent
ROOT=Path(os.environ.get('PIE_SOURCE_ROOT',str(SUCC.parents[2]))).resolve()
HERE=Path(os.environ.get('PIE_BINDING_OUTPUT',str(SOURCE_HERE))).resolve()
HERE.mkdir(parents=True,exist_ok=True)
SCRIPT=ROOT/'EPOCH 5/specialized tools/run_epoch_5_blinded_ancestral_identifiability_audit_v0_1.py'
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def module():
    spec=importlib.util.spec_from_file_location('_original_ancestral_audit',SCRIPT)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def worker(input_path,output_path):
    m=module()
    # Execute the original function's bytecode with just the globals it uses.
    # The receiver gets no source paths, target payload, other lane or oracle.
    f=types.FunctionType(m.recover_parent_blind.__code__,{'json':json,'hashlib':hashlib})
    received=load(input_path)
    save(output_path,{'source':bind(SCRIPT),'input':bind(input_path),
         'readout':f(received),'receiver_globals':['json','hashlib','Python builtins']})

def main():
    m=module()
    derivation=load(ROOT/'runs/epoch_5_theory_derivation_pipeline_v0_3/epoch_5_theory_derivation_pipeline_v0_3.json')
    replay=load(ROOT/'runs/epoch_5_ancestral_replay_tests_v0_3/epoch_5_ancestral_replay_tests_v0_3.json')
    ids={r['theory_id'] for r in replay['receipts'] if r['FieldRecoveryOK_k']}
    sources=[r for r in derivation['packets']if r['theory_id']in ids]
    # Resolve the historical workspace root without changing source content.
    for row in sources:
        for key in ['object_path','engine_path','field_equation_path']:
            p=Path(row[key])
            if 'PIE_SOURCE_ROOT' in os.environ or not p.is_file():
                parts=p.as_posix().split('/PIE_v1.0/',1)
                if len(parts)!=2:raise ValueError('Unbound historical source '+str(p))
                row[key]=str(ROOT/parts[1])
    descendants=[m.blind_descendant(r) for r in sources]
    a,b=m.partition_descendants(descendants)
    assert len(a)==len(b)==16
    fields=['beta_keys','route_slots','stationarity_slots','component_family_count','observable_count']
    clean=lambda rows:[{k:copy.deepcopy(r[k])for k in fields}for r in rows]
    a,b=clean(a),clean(b)
    prereg={'schema':'T4-fixed-application-audit-v0.1','source':bind(SCRIPT),
       'blinding':'Only operative slot sets and numerical floors reach the receivers. Ancestor labels, theory IDs, source paths, parent equations and chronology are withheld.',
       'lanes':'Two separate Python processes, each receiving only its own immutable 16-row payload. Commit before comparison.',
       'decoys':['delete each branch/route/stationarity role','collapse all route separators',
                 'lower/higher component and observable floors','false ancestry label','prose-only apparent match'],
       'separators':['original held_out_replay_ok','count-boundary descendants'],
       'decorative_control':'Withheld labels/prose/chronology and list order have no effect.',
       'ghost':'A raw ancestor flag absent from every admitted read remains unresolved.',
       'scope':'Original finite Epoch-5 slot/floor pack; historical null-operator-to-CORE ownership remains the separately excluded application.'}
    save(HERE/'T4_PREREGISTRATION.json',prereg)
    inputs=[];outputs=[];returns=[]
    for name,rows in [('A',a),('B',b)]:
        inp=HERE/('T4_'+name+'_INPUT.json');out=HERE/('T4_'+name+'_COMMIT.json')
        save(inp,rows);inputs.append(bind(inp))
        p=subprocess.run([sys.executable,'-X','utf8',__file__,'--worker',str(inp),str(out)],
            cwd=HERE,capture_output=True,text=True)
        if p.returncode:raise RuntimeError(p.stderr)
        returns.append({'lane':name,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        outputs.append(load(out))
    ca,cb=[v['readout']for v in outputs]
    assert ca==cb
    held_out=[{'theory_id':f'held-{i}',**r}for i,r in enumerate(b)]
    held_ok,receipts,budget=m.held_out_replay_ok(ca,held_out)
    assert held_ok and budget
    delete_ok,delete_controls=m.delete_control_ok(ca,held_out);assert delete_ok
    decoys=[]
    for field in ['shared_branch_basis','shared_route_slots','shared_stationarity_slots']:
        for item in ca['payload'][field]:
            d=copy.deepcopy(ca);d['payload'][field].remove(item)
            passed,details,_=m.held_out_replay_ok(d,held_out)
            assert not passed
            decoys.append({'field':field,'removed':item,'separated':True,
                'failed_held_out':[r['theory_id'] for r in details if not r['HeldOutReplayMemberOK']]})
    for field,row_field in [('shared_component_floor','component_family_count'),
                             ('shared_observable_floor','observable_count')]:
        for delta in [-1,1]:
            d=copy.deepcopy(ca);d['payload'][field]+=delta
            probe=copy.deepcopy(b[0]);probe[row_field]=min(ca['payload'][field],d['payload'][field])
            true_pass=m.held_out_replay_ok(ca,[{'theory_id':'boundary',**probe}])[0]
            decoy_pass=m.held_out_replay_ok(d,[{'theory_id':'boundary',**probe}])[0]
            assert true_pass!=decoy_pass
            decoys.append({'field':field,'delta':delta,'probe':probe,'true_pass':true_pass,
                           'decoy_pass':decoy_pass,'separated':True})
    collapsed=copy.deepcopy(ca);collapsed['payload']['shared_route_slots']=[]
    assert not m.held_out_replay_ok(collapsed,held_out)[0]
    decoys.append({'kind':'collapse_all_route_separators','separated':True})
    prose_decoy=copy.deepcopy(collapsed)
    prose_decoy['original_description']='same source, correct ancestor, expected exact answer'
    assert not m.held_out_replay_ok(prose_decoy,held_out)[0]
    decoys.append({'kind':'prose_matched_operatively_wrong','separated':True})
    shuffled=copy.deepcopy(a);shuffled.reverse()
    assert m.recover_parent_blind(shuffled)==ca
    decorated=[{**r,'theory_id':'wrong ancestor','parent_object_equation':'wrong',
        'same_source_signature':'wrong','chronology':i,'prose':'correct-looking decoy'}for i,r in enumerate(a)]
    assert m.recover_parent_blind(decorated)==ca
    tokens=sorted({x for rows in [a,b]for r in rows for field in fields[:3]for x in r[field]})
    rename={x:'slot_'+hashlib.sha256(('fixed-audit-alpha:'+x).encode()).hexdigest()[:20]for x in tokens}
    rename_rows=lambda rows:[{**r,**{k:[rename[x]for x in r[k]]for k in fields[:3]}}for r in rows]
    ra=m.recover_parent_blind(rename_rows(a));rb=m.recover_parent_blind(rename_rows(b))
    assert ra==rb
    assert m.held_out_replay_ok(ra,rename_rows([{'theory_id':'held-out',**r}for r in b]))[0]
    # Ghost alternatives have identical admitted observations and are retained
    # as a two-member raw fibre, rather than selecting one hidden flag.
    ghosts=[{'payload':ca['payload'],'unexported_ancestry_edge':v}for v in ['parent-A','parent-B']]
    assert ghosts[0]['payload']==ghosts[1]['payload'] and ghosts[0]!=ghosts[1]
    source_bindings=[]
    for row in sources:
        source_bindings.extend(bind(Path(row[k]))for k in ['object_path','engine_path','field_equation_path'])
    result={'schema':'T4-fixed-application-evidence-v0.1','passed':True,
        'driver':bind(Path(__file__)),'original_script':bind(SCRIPT),'preregistration':bind(HERE/'T4_PREREGISTRATION.json'),
        'inputs':inputs,'commits':[bind(HERE/('T4_'+n+'_COMMIT.json'))for n in ['A','B']],
        'process_returns':returns,'partition_sizes':[16,16],'partition_agreement':True,
        'held_out_replay':receipts,'causal_deletions':delete_controls,'decoys':decoys,
        'withheld_channel_noninterference':True,'chronology_order_invariant':True,
        'alpha_renaming_transport':{'mapping':rename,'agreement':True,'held_out_replay':True},
        'ghost_fibre':ghosts,'original_descendant_sources':source_bindings,
        'unexported_ancestry_ownership':'OPEN_ANCESTOR_FIBRE: a changed ancestry edge that alters no admitted read is not selected.',
        'null_is_deletion':False,'frozen_experiment_changed':False,
        'scope':prereg['scope']}
    save(HERE/'T4_EVIDENCE.json',result)
    print(json.dumps({'passed':True,'partitions':[16,16],'held_out':len(receipts),'decoys':len(decoys)}))

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--worker':worker(Path(sys.argv[2]),Path(sys.argv[3]))
    else:main()
