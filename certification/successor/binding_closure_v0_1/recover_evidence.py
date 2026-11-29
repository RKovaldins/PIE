"""Exercise existing machinery without editing it or the frozen experiment."""
import copy, hashlib, json, shutil, subprocess, sys
from pathlib import Path
from fractions import Fraction

HERE=Path(__file__).resolve().parent
SUCC=HERE.parent
ROOT=SUCC.parents[2]
sys.path.insert(0,str(ROOT/'PIE_v2.0/Fin'))
from pie_runtime.thought_gremlin import quotient_domain as domain

def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(name,v):(HERE/name).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def main():
    original=ROOT/'PIE_v2.0/piles/research_process_discovery_update_v0_1/manuscripts/dichotomy_of_a_multifaceted_holonomy_v0_10_working_files/probe_selection_controls.py'
    isolated=HERE/'original_controls';isolated.mkdir(exist_ok=True)
    script=isolated/original.name
    if script.exists() and script.read_bytes()!=original.read_bytes():raise ValueError('Changed control source')
    shutil.copy2(original,script)
    result=subprocess.run([sys.executable,'-X','utf8',str(script)],capture_output=True,text=True,check=True)
    assert hashlib.sha256(script.read_bytes()).hexdigest()==bind(original)['sha256']
    controls=json.loads((isolated/'PROBE_SELECTION_CONTROLS.json').read_text())
    assert controls['passed'] and controls['count']==5
    cases=[]
    for n in range(1,7):
        action=[[int(j==i)+int(j==i+1) for j in range(n)] for i in range(n)]
        contract={'dimension':n,'queries':{'q':[1]+[0]*(n-1)},'actions':{'advance':action}}
        hidden=[Fraction((i+1)*(i+2),i+3) for i in range(n)]
        task={'status':'running','epoch':'binding-closure','contract':contract,
              'observations':[],'artifacts':{}}
        steps=[]
        for k in range(n+1):
            frame=domain.frame(task)
            recovered=domain.kernel.recover_coordinates(frame,task['observations'])
            available=domain.candidates(task)
            if recovered['admitted']:
                assert all(a['kind']!='probe' for a in available)
                break
            assert available and all(a['kind']=='probe' for a in available)
            probe=available[0]
            old_rank=domain.kernel.sp.Matrix([o['row'] for o in task['observations']]).rank() if task['observations'] else 0
            value=sum(Fraction(v)*x for v,x in zip(probe['row'],hidden))
            actual={'exit':0,'job_id':f'isolated-rational-fixture-{n}-{k}',
                    'value':{'epoch':task['epoch'],'row':probe['row'],'value':str(value)}}
            assert domain.absorb(task,probe,actual)=='actual_separating_observation'
            new_rank=domain.kernel.sp.Matrix([o['row'] for o in task['observations']]).rank()
            assert new_rank==old_rank+1
            steps.append({'selected':probe,'actual_return':actual,'rank_before':old_rank,'rank_after':new_rank})
        else:raise AssertionError('Existing selector failed to terminate in frame dimension')
        h=domain.hypothesis(task);assert h is not None
        namespace={};exec(compile(h['source'],'<actual-emitted-program>','exec'),namespace)
        source=hidden.copy()
        for _ in range(n+2):
            assert namespace['read']('q')==source[0]
            namespace['apply']('advance')
            source=[sum(Fraction(v)*x for v,x in zip(row,source)) for row in action]
        cases.append({'dimension':n,'scope':'rational fixture, not a human or remote source trial',
            'steps':steps,'frame_rank':h['frame']['rank'],'source_fibre':h['source_fibre'],
            'emitted_sha256':h['id'],'passed':True})
    witness=ROOT/'PIE_v2.0/Fin/runs/pie_development_assistant_certification_v0_1/forcing-returns/5302430e4e496ef16b72226c7cad50bcd9617da67b81a633d37c48aff39fee47.json'
    shutil.copy2(witness,HERE/'NATIVE_LAW_WITNESS.json')
    publication=ROOT/'publication/dichotomy_of_a_multifaceted_holonomy_v0_14/source/workspace'
    source_transport=[]
    for role,p in [('existing_implementation',Path(domain.__file__)),('kernel',Path(domain.kernel.__file__))]:
        published=publication/p.relative_to(ROOT)
        identical=published.is_file() and bind(published)['sha256']==bind(p)['sha256']
        source_transport.append({'role':role,'source':bind(p),
            'publication_source_exists':published.exists(),'identical':identical})
        if published.exists() and not identical:raise ValueError('Unbound published source transport')
    save('EVIDENCE.json',{'schema':'T10-C34-existing-machinery-evidence-v0.1','passed':True,
        'driver_source':bind(Path(__file__)),'argv':[sys.executable,*sys.argv],
        'original_controls':{'source':bind(original),'executed_copy':bind(script),'exit':result.returncode,
            'stdout':result.stdout,'result':bind(isolated/'PROBE_SELECTION_CONTROLS.json')},
        'existing_implementation':bind(Path(domain.__file__)),
        'kernel':bind(Path(domain.kernel.__file__)),
        'probe_cases':cases,'native_fibre_witness':bind(HERE/'NATIVE_LAW_WITNESS.json'),
        'existing_source_transport':source_transport,
        'native_readout_interpretation':'Same role inventory; composition/provenance/history separate the laws. The historical lawful_identity flag is retained as its native convention, not read as equality of the laws.',
        'implementation_changed':False,'frozen_candidate_repaired':False,
        'scope':'Finite source-bound witnesses; universal refinement remains a separate obligation.'})
    print(json.dumps({'original_controls':5,'existing_selector_cases':len(cases),'passed':True}))

if __name__=='__main__':main()
