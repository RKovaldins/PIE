"""Bind actual research sources to manuscript claims before preparation."""
import hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def bind(p):return {'path':str(Path(p).resolve()),'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()}
def write(n,v):(HERE/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def main():
    s=read(HERE/'SOURCE_BINDINGS.json');claims=[]
    def c(cid,kind,statement,sids,boundary,assumptions=None):
        claims.append({'id':cid,'kind':kind,'statement':statement,'assumptions':assumptions or [],'boundary':boundary,'evidence':[{'source':s[k]['snapshot'],'role':'project_source_or_actual_execution' if kind=='observation' else 'formal_derivation_or_declared_law'} for k in sids]})
    c('local_distinction','hypothesis','Description is locally organized by a distinction between a subject and a reference under an aperture. This need not restrict the world to two states.',['thesis'],'User-selected organizing thesis, not an empirical theorem about all language.')
    c('project_holonomy','observation','Earlier PIE sources define a world-fixed action/information return and extend it to selectable invariant seats.',['holonomy','gauge','grammar'],'Reports what the sources specify; qualitative zero/bounded/divergent interpretations are not general holonomy theorems.')
    c('conjugate_rank','formal_result','P B5 P=B6, with spectra {61,0}, while the documented cyclic and DAG lanes retain different mechanisms.',['conjugate','formal_model'],'Exact two-by-two matrices. Matrix similarity alone does not establish conjugacy of whole lanes.')
    c('path_invariant','formal_result','An invariant preserved by each edge is preserved by the closed path, even when the path operator is not identity.',['formal_model'],'Under the edgewise invariant hypotheses in Proposition 1.')
    c('loop_conjugacy','formal_result','Edgewise invertible intertwining induces conjugate closed-path operators.',['formal_model'],'Under the invertibility and commuting-square hypotheses in Proposition 2.')
    c('pure_gauge','formal_result','A loop consisting only of globally consistent coordinate changes telescopes to identity.',['formal_model'],'For a single-valued family of chart identifications and the specified edge maps.')
    c('loss_obstruction','formal_result','If a visible map identifies states with different target readouts, the target cannot be recovered by a function of that visible map alone.',['formal_model'],'Proposition 4; additional retained channels may change the situation.')
    c('doodle_pullback','observation','The archive records 11/(4 alpha)=Omega 2pi/beta, with the intended Omega closure distinct from dimensional exports.',['omega','pullback','factorization'],'Internal construct comparison and source genealogy, not empirical proof of the physical candidate.')
    c('discovery_execution','observation','An actual four-component ResearchDiscovery return seats coupled_K_phys in the supplied finite formal face and retains deletion witnesses.',['discovery_witness','discovery_report'],'The finite admission rule is supplied; automatic extraction of physical laws from prose is not claimed.')
    c('producer_selection','observation','The documented constructed producer families shrink 4 -> 2 -> 1 -> 0 under explicit branch, orientation and domain restrictions.',['selection_report','action'],'Historical execution reports, with the full variational-action pullback still open.')
    c('producer_geometry','observation','The exercised clean producer yields metric diag(121/32,121/32,121/16) and longitudinal/transverse ratio 2.',['observer_report','producer_report'],'Declared spatial chart and clean branch; not a solved general action or measured spacetime.')
    c('null_recovery','observation','Actual erased and retained native signature transports have ranks 3 and 4; determinant signs distinguish the two clean variants.',['null_erased','null_retained','null_report'],'The declared four-coordinate signature, not recovery of arbitrary response matrices.')
    c('shell_recovery','observation','The native shell transport retains a difference between (10,10) and (13,7) in its odd channel while the even outputs agree.',['shell_witness'],'Explicit two-sector linear model.')
    c('research_return','design_commitment','Treat typed unresolved distinctions as construction inputs; preserve an actual transport and witness before comparison.',['proof','grammar'],'Operational design principle; unresolved work is not silently executed.')
    c('cross_realization','hypothesis','Cognitive construction, physical constructions and automation may share a generative structure.',['thesis','parent_pile'],'Motivating viewpoint; universal identity is not established by the finite executions.')
    for n in ['commutator','conjugate','pure_gauge']:
        p=HERE/(n+'_WITNESS.json');assert p.exists(),p
        claims.append({'id':'native_'+n,'kind':'observation','statement':'Installed ReadoutTransport executed the synthetic '+n+' four-edge case.','assumptions':['The explicitly declared exact matrices.'],'boundary':'Finite synthetic algebra control, not physical data.','evidence':[{'source':bind(p),'role':'actual_native_execution'}]})
    claims.append({'id':'prior_work','kind':'observation','statement':'Primary literature supplies holonomy, geometric phase, lattice loop and dynamical conjugacy antecedents.','assumptions':[],'boundary':'Selective literature search with access limits recorded; no priority claim.','evidence':[{'source':bind(HERE/'LITERATURE.json'),'role':'verified_bibliographic_and_reading_record'}]})
    case={'schema':'pie-manuscript-case-v0.1','target':'The Dichotomy of a Multifaceted Holonomy: a research manuscript on local descriptive distinction, recoverable transport and conjugate construction, documenting the existing PIE discovery pile.','law_sources':[s['proof']['snapshot'],s['orx']['snapshot'],s['holonomy']['snapshot'],s['gauge']['snapshot']],'claims':claims,'residue':['The cognitive/physical/automated cross-realization remains a research hypothesis.','The full functional action selecting the response producer is not solved by the clean finite family.','Dedicated generator-fixed realization and seat-free project holonomy remain open in the internal source.','The numerical force-hierarchy candidate remains recorded rather than empirically certified.','No exhaustive literature or novelty claim is made.']}
    write('MANUSCRIPT_CASE.json',case)
    write('CLAIM_INDEX.json',{'claims':[{'id':c['id'],'kind':c['kind'],'statement':c['statement']} for c in claims],'count':len(claims)})
    print(json.dumps({'claims':len(claims),'roles':sorted(set(c['kind'] for c in claims))}))
if __name__=='__main__':main()
