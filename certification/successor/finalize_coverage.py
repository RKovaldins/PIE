"""Reconcile source claims with actual proof faces, without promoting gaps."""
import hashlib
import json
from pathlib import Path
from collections import Counter

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/'whole_manuscript_frozen_certification_v0_1'
ROOT=HERE.parents[2]

def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}

PROOFS={
 'T3':('StochasticModes.lean',['stochastic_covariance_convergence','stationary_covariance_law','diagonal_stationary_modes','estimator_covariance'],
        'Finite second moments, state/noise independence, fixed noise covariance and the original complex spectral-radius stability condition. General probability spaces; full Lyapunov series and limit, diagonal mode and estimator formulas.'),
 'T5':('RecoverySemantics.lean',['participation_iff_route','refined_fibre','recover_class_from_evidence'],
        'Indexed direct/joint/intervention read family, exact fibre criterion and conditional quotient decoder. Existence of an informative physical intervention is not assumed.'),
 'T6':('RecoverySemantics.lean',['faithful_recovery_compile'],
        'Recovery and compiler fidelity remain quantified premises. Concrete rational output certificates are separately bound; universal implementation refinement remains open.'),
 'T8':('RecoverySemantics.lean',['lineage_pair_distinguishes','lineage_projection_erases'],
        'Operative class and lineage are separate coordinates; distinct lineage coordinates distinguish occurrences with the same operative class.'),
 'T9':('RecoverySemantics.lean',['fixed_class_future'],
        'An explicit full-state equivalence compatible with the actual next-state map; fixed equivalence class persists at every finite iteration.'),
 'T11':('RecoverySemantics.lean',['UniverseOn','universe_future_closed'],
        'Stipulated closed descendant type with a compatible update and fixed class. Physical existence/identification is an external binding, not a theorem supplied by this record.'),
 'C25':('NeuralJets.lean',['timedDifferential0','timedDifferential1','timedDifferential2','timedDifferential3',
        'frozenDifferential0','frozenDifferential1','frozenDifferential2','frozenDifferential3',
        'timedJacobianIsDerivative','frozenJacobianIsDerivative','fieldMatchesFrozenSource','timedDeterminant','timedRank','frozenRank'],
        'Exact real-arithmetic denotation of frozen Field.rates at the declared parameters/point; successive Fréchet/Lie derivatives, known oscillator, timed rank five, frozen rank four. IEEE rounding is outside the original differential model.')}

AUDIT={
 'C02':('S06,S07a,S07b','General presentation/pure-coordinate identities and the actual finite noncommuting loop are proved.',[]),
 'C03':('S03','The stated nonempty-fibre factorization criterion is proved on arbitrary carriers.',[]),
 'C04':('blocks,commutator','Full algebraic projector decomposition and double commutator are proved.',[]),
 'C06':('rankfaces,sharedfactor','The named finite conjugacy and selected scalar identities are proved.',
        ['The complete numerical closure cascade and its physical transport are not selected by the formal target.']),
 'T1':('S08','Deterministic necessary-trace theorem is proved.',
       ['Universal correspondence of the existing internal composition/decoder with the formal semantics remains to be proved.']),
 'T2':('S09','Complete-metric contraction, uniqueness and geometric bound are proved.',
       []),
 'T4':('S03,S08,downstream;RecoveryAndProbeFace','The fibre, trace, joint-read and downstream-loss implications are proved.',
       ['The full blinded ancestral-recovery pack includes domain-specific replay, causal intervention, decoy and leakage bindings; these are not established by the generic clauses.']),
 'T7':('S13','Finite hereditary equivalence is proved under its generation premise.',
       ['Actual per-generation packet/compiler fidelity is a separate implementation binding.']),
 'T10':('S14;RecoveryAndProbeFace','The earlier target proves sound inference and generic recovery; the additional law-trace and composition semantics have their own Comparator targets.',
        ['Bind the full conditional law-trace and explicit role/order composition proofs to their original-kernel returns.']),
 'T12':('downstream;ResolutionReference;BoundaryCountermodels','Downstream indistinguishability is proved. The successor binds every aperture null to the image of one fixed upstream reference, derives zero transport from compatibility, and proves null-fibre inclusion. For additive carriers it constructs the centered coarsening and proves that all evidence fibres are preserved. The original unbound-zero countermodel and frozen source remain historical evidence.',
        []),
 'C07':('S12a,S12b,S12c,S12d;ActualProgramFace','Least closed frame, stabilization, induced maps and operative kernel are proved; eight actual output frames now have checked minimality witnesses.',
        ['Universal correctness of the Python/SymPy row-reduction implementation is not inferred from output certificates.']),
 'C09':('polynomial,S17','The stated finite polynomial quotient/derivative example and its ranks are proved.',[]),
 'C11':('shear,moving,normalization','The stated shared linear faces and their moving-extraction/normalization differences are proved within their declared comparison conditions.',[]),
 'C23':('polynomial,S17','All printed degree-four family readouts and rank progressions are proved under the original single-task-query protocol.',[]),
 'C34':('doors,S03;RecoveryAndProbeFace','The earlier target proves parity and useful-probe existence; the additional finite-schedule and four-policy proofs have their own Comparator target.',
        ['Bind the finite separating schedule, sequential response-fibre semantics and exact four-policy example to their original-kernel return.']),
 'C35':('actionexpansion,strict_frame_exposes_direction','Action-family inclusion and strict-inclusion old-hidden/new-visible direction are proved on the common finite-dimensional carrier.',[])}

def main():
    coverage=load(HERE/'CLAIM_COVERAGE.json')
    records=[]
    checker=HERE/'SUCCESSOR_CHECKER_RESULT.json'
    accepted=checker.exists() and all(v['accepted'] for v in load(checker)['results'].values())
    for c in coverage['claims']:
        if c['id'] in PROOFS:
            file,names,scope=PROOFS[c['id']]
            c['successor_formalization']={'source':bind(HERE/'formal'/file),'theorems':names,
                  'scope':scope,'original_comparator_accepted':accepted}
            c['coverage_note']=scope
            c['formalization_status']='SUCCESSOR_CONDITIONAL_FORMAL_TARGET' if accepted else 'SUCCESSOR_TARGET_PENDING'
        if c['id'] in AUDIT:
            ids,explanation,gaps=AUDIT[c['id']]
            c['remaining_bindings']=gaps
            c['coverage_note']=explanation
            records.append({'claim_id':c['id'],'original_scope':
                next(v['coverage_note']for v in load(PARENT/'CLAIM_COVERAGE.json')['claims']if v['id']==c['id']),
                'actual_proof_faces':ids,'assessment':explanation,'remaining_bindings':gaps,
                'whole_source_claim_certified':not gaps and accepted and c['id']!='T12'})
        # Definitions/hypotheses/observations/design commitments keep their kind.
        c['entire_claim_certified']=False
    binding=HERE/'THEOREM_12_REFERENCE_BINDING.json'
    if binding.exists():
        t12=next(c for c in coverage['claims']if c['id']=='T12')
        t12['reference_binding']={'status':load(binding)['status'],'source':bind(binding)}
    open_source_bindings=[{'claim_id':r['claim_id'],'detail':g}for r in records for g in r['remaining_bindings']]
    verdict='NEEDS_BINDINGS' if open_source_bindings or not accepted else 'SOURCE_FACE_COVERED_IMPLEMENTATION_REQUIRES_SEPARATE_BINDING'
    coverage.update(schema='successor-claim-coverage-audited-v0.1',formalization_complete=accepted and not open_source_bindings,
                    whole_manuscript_certified=False,whole_manuscript_certificate=verdict,
                    open_source_bindings=open_source_bindings)
    # A frozen source keeps its byte identity when its live original is edited.
    # Resolve stale historical locators to the already preserved snapshot.
    objects={p.name.split('.')[0]:p for p in (PARENT/'frozen/objects').iterdir() if p.is_file()}
    relocated=[]
    def resolve(value):
        if isinstance(value,dict):
            if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):
                p=Path(value['path']);wanted=value['sha256']
                if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=wanted:
                    frozen=objects.get(wanted)
                    if frozen is not None:
                        relocated.append({'historical_path':value['path'],'snapshot':bind(frozen)})
                        value['historical_path']=value['path'];value['path']=str(frozen)
            for v in value.values():resolve(v)
        elif isinstance(value,list):
            for v in value:resolve(v)
    resolve(coverage)
    coverage['frozen_source_relocations']=relocated
    save(HERE/'CLAIM_COVERAGE.json',coverage)
    save(HERE/'SCOPED_COVERAGE_AUDIT.json',{'records':records,
        'audit_status':'AUDITED_WITH_EXPLICIT_OPEN_BINDINGS','record_count':len(records),
        'original_claims_rewritten':False,'premises_added_to_frozen_claims':False,
        'countermodel':bind(HERE/'formal/BoundaryCountermodels.lean')})
    implementation={
      'schema':'successor-implementation-binding-v0.1',
      'actual_programs':bind(HERE/'ACTUAL_PROGRAM_BINDINGS.json'),
        'actual_minimality':bind(HERE/'ACTUAL_MINIMALITY_BINDINGS.json'),
      'formal_semantics':[bind(HERE/'formal'/f)for f in
          ['ConstructorSemantics.lean','ProgramMinimality.lean','InquirySemantics.lean']],
      'supported':['Every finite operation-word trace for all sources satisfying each actual observation packet.',
          'Minimal sufficient frame ranks for eight actual emitted outputs.',
          'Generic informative-probe existence and exact incorporation/fibre preservation under explicit premises.'],
      'remaining_bindings':['Universal refinement of the frozen constructor\'s row reduction, probe-selection and emission implementation.'],
      'trusted_boundaries':['External Python AST-to-Lean adapter and Python/Fraction interpreter semantics.'],
      'candidate_repairs':False,'verdict':'NEEDS_BINDINGS'}
    save(HERE/'IMPLEMENTATION_BINDINGS.json',implementation)
    # An accepted stronger target supplies the canonical, deduplicated ledger.
    # Earlier raw audit entries remain in binding_closure_v0_1/prior_ledger.
    if (HERE/'BINDING_CHECKER_RESULT.json').exists():
        from binding_closure_v0_1.reconcile_ledger import reconcile
        reconcile()
        if (HERE/'FINAL_CHECKER_RESULT.json').exists():
            from final_bindings_v0_1.reconcile_final import reconcile as reconcile_final
            reconcile_final()
        return
    print(json.dumps({'audited_records':len(records),'formal_target_accepted':accepted,
                      'whole_manuscript_verdict':verdict,'open_source_bindings':len(open_source_bindings)}))

if __name__=='__main__':main()
