"""Create bounded source snapshots, exact controls and the authoring ledger."""
import hashlib, json, shutil
from pathlib import Path
import sympy as sp

HERE=Path(__file__).resolve().parent
V2=HERE.parents[3]
V1=V2.parent
def read(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def write(n,v):
    p=HERE/n;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def binding(p):return {'path':str(Path(p).resolve()),'sha256':sha(p)}

SOURCES={
 'parent_pile':V2/'piles/research_process_discovery_update_v0_1/expansions/em_gravity_collision_v0_3/PILE_SPEC_v0_3.json',
 'holonomy':V2/'Fin/spec/FIN_MULTI_FACETED_HOLONOMY_v0_1.md',
 'gauge':V2/'architecture/GAUGE_OF_THE_INVARIANT_SEAT_v0_1.md',
 'grammar':V2/'architecture/RATIO_CONSTRUENDI_CONSTRAINT_PILE_GRAMMAR_v0_1.md',
 'conjugate':V1/'candidates/conjugate_operational_lanes_core_update_package_v0_1/conjugate_operational_lanes_core_update_package_v0_1.json',
 'proof':V2/'Fin/spec/manuscript/PROOF_CLOSURE_THEOREM.md',
 'orx':V2/'Fin/spec/manuscript/ORX_PAPER.md',
 'action':V2/'Fin/spec/response_selection/ACTION_AND_CONSTRAINTS.json',
 'discovery_report':V2/'piles/research_process_discovery_update_v0_1/updates/research_discovery_v0_1/REPORT.md',
 'discovery_witness':V2/'piles/research_process_discovery_update_v0_1/updates/research_discovery_v0_1/NATIVE_EXECUTION_WITNESS.json',
 'producer_report':V2/'piles/research_process_discovery_update_v0_1/updates/response_producer_v0_1/REPORT.md',
 'selection_report':V2/'piles/research_process_discovery_update_v0_1/updates/response_selection_v0_1/REPORT.md',
 'observer_report':V2/'piles/research_process_discovery_update_v0_1/updates/observer_mechanisms_v0_1/REPORT.md',
 'null_report':V2/'piles/research_process_discovery_update_v0_1/updates/null_discovery_skill_v0_1/REPORT.md',
 'null_erased':V2/'Fin/spec/manuscript/NULL_ERASED.json',
 'null_retained':V2/'Fin/spec/manuscript/NULL_RETAINED.json',
 'shell_witness':V2/'piles/research_process_discovery_update_v0_1/updates/observer_mechanisms_v0_1/CODEX_SHELL_LOSSLESS_WITNESS.json',
 'factorization':V2/'natural_constants/registry/backward_factorization_v0_1.json',
 'omega':V1/'EPOCH 6/runs/epoch_6_omega_residue_seat_v0_1/epoch_6_omega_residue_seat_v0_1.json',
 'pullback':V1/'EPOCH 6/runs/epoch_6_finestructure_doodle_pullback_v0_1/EPOCH_6_FINESTRUCTURE_DOODLE_PULLBACK_v0_1.md',
 'thesis':HERE/'USER_THESIS.md',
 'formal_model':HERE/'FORMAL_MODEL.md',
}

def main():
    records={}
    for sid,p in SOURCES.items():
        assert p.is_file(),(sid,str(p))
        dest=HERE/'sources'/(sid+p.suffix)
        dest.parent.mkdir(exist_ok=True)
        shutil.copyfile(p,dest)
        records[sid]={'original':binding(p),'snapshot':binding(dest)}
    write('SOURCE_BINDINGS.json',records)
    I=sp.eye(3)
    A=sp.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
    B=sp.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
    C=sp.Matrix([[1,1,0],[0,1,0],[0,0,2]])
    edges=[A,B,A.inv(),B.inv()]
    def product(es):
        h=I
        for e in es:h=e*h
        return h
    H=product(edges);primed=[C*e*C.inv() for e in edges];Hp=product(primed)
    gauges=[I,A,B*A,B,I]
    pure=[gauges[i+1]*gauges[i].inv() for i in range(4)]
    B5=sp.Matrix([[25,30],[30,36]]);B6=sp.Matrix([[36,30],[30,25]]);P=sp.Matrix([[0,1],[1,0]])
    x=sp.Matrix([1,2,3]);y=H*x
    metric=C.inv().T*C.inv()
    checks={
      'nontrivial_loop':H!=I,
      'invariant_norm':H.T*H==I,
      'conjugate_loop':Hp==C*H*C.inv(),
      'conjugate_state':Hp*(C*x)==C*y,
      'conjugate_characteristic_polynomial':Hp.charpoly().as_expr()==H.charpoly().as_expr(),
      'transported_metric':Hp.T*metric*Hp==metric,
      'pure_gauge_is_identity':product(pure)==I,
      'edge_order_matters':A*B!=B*A,
      'rank_exchange':P*B5*P==B6,
      'rank_spectrum':B5.eigenvals()==B6.eigenvals()=={sp.Integer(61):1,sp.Integer(0):1},
      'split_conservation':25+60+36==121,
      'norm_does_not_force_identity':(y.dot(y)==x.dot(x)) and y!=x,
    }
    f=lambda m:[[str(v) for v in m.row(i)] for i in range(m.rows)]
    write('EXACT_CONTROLS.json',{'scope':'SYNTHETIC_FINITE_ALGEBRA_NOT_PHYSICAL_MEASUREMENT','checks':checks,'passed':all(checks.values()),'A':f(A),'B':f(B),'C':f(C),'H':f(H),'H_conjugate':f(Hp),'state':[str(v) for v in x],'returned_state':[str(v) for v in y],'pure_gauge_return':f(product(pure)),'characteristic_polynomial':str(H.charpoly().as_expr()),'conjugate_metric':f(metric)})
    for name,es,states in [('commutator',edges,[x,sp.Matrix([3,1,-2])]),('conjugate',primed,[C*x,C*sp.Matrix([3,1,-2])]),('pure_gauge',pure,[x,sp.Matrix([3,1,-2])])]:
        axes=lambda i:['base.'+a if i in (0,4) else 'chart'+str(i)+'.'+a for a in ['x','y','z']]
        case={'schema':'pie-readout-transport-case-v0.1','scope':{'domain':'synthetic_closed_four_edge_graph','basis':name,'units':'dimensionless exact coordinates'},'sources':[binding(HERE/'FORMAL_MODEL.md')],'input_axes':axes(0),'stages':[{'id':'edge_'+str(i+1),'input_axes':axes(i),'output_axes':axes(i+1),'matrix':f(e)} for i,e in enumerate(es)],'visible_rows':[0,1,2],'residue_rows':[],'states':[{'id':'state_'+str(i),'values':[str(v) for v in s]} for i,s in enumerate(states)]}
        write('cases/'+name+'.json',case)
    print(json.dumps({'sources':len(records),'checks':checks,'H':f(H),'H_conjugate':f(Hp),'state_return':list(map(str,y))}))

if __name__=='__main__':main()
