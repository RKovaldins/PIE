"""Canonical obligations, premises and trusted boundaries have different roles."""
import hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
SUCC=HERE.parent

def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}

def reconcile():
    check=load(SUCC/'BINDING_CHECKER_RESULT.json')
    if not all(r['accepted'] and len(r['kernel_acceptance_lines'])==3 for r in check['results'].values()):
        raise ValueError('The stronger target must pass the original three kernels')
    composition_check=load(SUCC/'COMPOSITION_CHECKER_RESULT.json')
    if not all(r['accepted'] and len(r['kernel_acceptance_lines'])==3 for r in composition_check['results'].values()):
        raise ValueError('The explicit composition semantics must pass the original three kernels')
    evidence=load(HERE/'EVIDENCE.json')
    if not evidence['passed']:raise ValueError('Actual evidence is required')
    prior=load(HERE/'prior_ledger/RESULT.json')
    obligations=[
      {'id':'B01','claims':['C06'],'category':'FORMALIZATION',
       'required':'Translate the complete claimed numerical closure cascade, beyond the selected scalar and conjugacy identities.',
       'existing_support':'Selected finite identities are proved. Physical transport remains an application premise when asserted.',
       'construction_missing_demonstrated':False},
      {'id':'B02','claims':['T4'],'category':'APPLICATION_EVIDENCE',
       'required':'Bind the particular blinded ancestral-recovery application to replay, intervention, decoy and leakage witnesses.',
       'existing_support':'Generic fibre, necessary-trace, joint-read and downstream-loss implications are proved.',
       'construction_missing_demonstrated':False},
      {'id':'B03','claims':['T1','T6','T7','C07'],'category':'UNIVERSAL_IMPLEMENTATION_REFINEMENT',
       'required':'Prove the declared constructor implementation refines its formal frame, observation, compilation and succession semantics for every admitted input.',
       'existing_support':'The machinery exists; eight emitted outputs have all-word trace/minimality certificates; original trials and independent fixtures ran. Six further selector/incorporation/emission fixtures passed.',
       'construction_missing_demonstrated':False,
       'subobligations':['Row reduction and least-frame construction','Availability of the internal decoder/composition',
                         'Per-generation packet/compiler fidelity','Probe incorporation and emitted program correspondence'],
       'collapsed_prior_entries':['T1','T7','C07','IMPLEMENTATION:universal refinement']}
    ]
    conditions=[
      {'id':'A01','claims':['T2'],'category':'APPLICATION_PREMISE',
       'condition':'Adequate evidence and fidelity identify the contraction fixed class with the intended source.',
       'status':'EXPLICIT_PREMISE_WITH_COUNTERMODEL_WHEN_OMITTED',
       'unfinished_theorem_proof':False},
      {'id':'A02','claims':['T10'],'category':'APPLICATION_PREMISE',
       'condition':'Role traces, their composition, ordered provenance and residue links are sufficient for the admitted law histories; sorting preserves those faces.',
       'status':'FORMAL_CONDITIONAL_RECOVERY_PROVED',
       'unfinished_theorem_proof':False},
      {'id':'A03','claims':['C34'],'category':'APPLICATION_PREMISE',
       'condition':'A finite compatible family; target-separating admitted probes; a held-fixed mechanism, reset copies or faithful state transport.',
       'status':'FORMAL_FINITE_ISOLATION_PROVED',
       'unfinished_theorem_proof':False}
    ]
    trust=[{'id':'TCB01','components':['Python/Fraction execution','Python AST-to-Lean translation adapter'],
            'role':'EXPLICIT_TRUSTED_EXECUTION_AND_TRANSLATION_BOUNDARY',
            'counted_as_unfinished_proof':False,
            'stronger_claim_condition':'A certificate claiming verification through these interpreter/adapter layers would require a separate refinement argument.'}]
    closed=[
      {'claim_id':'T10','status':'CONDITIONAL_FORMALIZATION_CLOSED',
       'assessment':'The full trace keeps roles, composition, ordered provenance and residue as distinct coordinates. Sorting preserving those coordinates and sufficient composition imply a quotient decoder for the admitted complete law histories. For typed executable laws, recovered individual role operations and recovered program order are proved to imply equal histories at every finite step; history equality is derived rather than assumed. Essential changes require observable traces; the same role inventory can still carry different operations. Open law fibres retain all indistinguishable alternatives.',
       'formal_source':bind(SUCC/'formal/LawRecovery.lean'),
       'composition_source':bind(SUCC/'formal/LawExecution.lean'),
       'composition_theorems':['equal_roles_and_order_equal_step',
           'equal_roles_and_order_equal_histories','recovered_components_recover_histories',
           'component_decoder_recovers_law_class'],
       'theorems':['sorted_trace_separates','recover_law_class','essential_role_requires_trace',
                   'fibre_retains_all','inventory_is_insufficient','residue_descent'],
       'evidence':bind(HERE/'EVIDENCE.json'),
       'removed_requirement':'A universal executable implementation was not a premise or conclusion of this conditional theorem.'},
      {'claim_id':'C34','status':'STATED_FINITE_CLAIM_FORMALIZATION_CLOSED',
       'assessment':'Finite target-distinct pairs admit a finite separating schedule even for an infinite admitted probe type. Executing the schedule preserves exactly the candidates compatible with all actual responses and isolates the target. The exact four-policy table, joint-read injectivity and four execution outcomes are proved.',
       'formal_source':bind(SUCC/'formal/FiniteProbe.lean'),
       'theorems':['finite_separating_schedule','finite_target_isolation','mem_run','truth_survives',
                   'four_policy_table','policy_joint_read_injective','policy_execution'],
       'evidence':bind(HERE/'EVIDENCE.json'),
       'removed_requirement':'Universal terminating policy selection over arbitrary domains was expressly excluded by the original C34 boundary.'}
    ]
    ledger={'schema':'canonical-certification-bindings-v0.2',
      'prior_entries':len(prior['open_bindings']),'open_obligations':obligations,
      'open_obligation_count':len(obligations),'application_conditions':conditions,
      'trusted_boundaries':trust,'closed_claim_bindings':closed,
      'scope_notes':[{'claim_id':'T12','status':'UNLOCATED_BUCKET_REMOVED_FROM_GAP_COUNT',
        'detail':'The reference/null-fibre gap is proved separately. The prior generic phrase about typed burden, orientation, provenance and resolution shells names no additional failed inference or absent mechanism. It cannot certify all T12 applications and is not counted as an identified defect.'}],
      'prior_entry_disposition':[
        {'prior':'C06','current':'B01'},{'prior':'T1','current':'B03'},
        {'prior':'T2','current':'A01'},{'prior':'T4','current':'B02'},
        {'prior':'T7','current':'B03'},{'prior':'T10','current':'CLOSED_CONDITIONAL_FORMALIZATION; A02'},
        {'prior':'T12','current':'UNLOCATED_SCOPE_NOTE'},
        {'prior':'C07','current':'B03'},{'prior':'C34','current':'CLOSED_STATED_FINITE_CLAIM; A03'},
        {'prior':'IMPLEMENTATION universal refinement','current':'B03'},
        {'prior':'IMPLEMENTATION interpreter/adapter','current':'TCB01'}],
      'kernel_returns':bind(SUCC/'BINDING_CHECKER_RESULT.json'),
      'composition_kernel_returns':bind(SUCC/'COMPOSITION_CHECKER_RESULT.json'),
      'existing_machinery':bind(HERE/'MACHINERY_MAP.json'),
      'claim_statements_changed':False,'frozen_experiment_changed':False,
      'construction_gaps_demonstrated':[],
      'verdict':'NEEDS_BINDINGS'}
    save(SUCC/'BINDING_LEDGER.json',ledger)
    coverage=load(SUCC/'CLAIM_COVERAGE.json')
    audit=load(SUCC/'SCOPED_COVERAGE_AUDIT.json')
    for c in coverage['claims']:
        c['binding_ids']=[b['id'] for b in obligations if c['id'] in b['claims']]
        c['application_condition_ids']=[b['id'] for b in conditions if c['id'] in b['claims']]
        # IDs refer to one canonical record; do not repeat the same defect text.
        c['remaining_bindings']=[{'binding_id':v} for v in c['binding_ids']]
        closure=next((v for v in closed if v['claim_id']==c['id']),None)
        if closure:
            c['formalization_status']=closure['status']
            c['entire_claim_certified']=c['id']=='C34'
            c['coverage_note']=closure['assessment']
            c['successor_formalization']={'source':closure['formal_source'],
              'theorems':closure['theorems'],'original_comparator_accepted':True,
              'scope':closure['status']}
            if c['id']=='T10':
                c['successor_formalization']['composition_source']=closure['composition_source']
                c['successor_formalization']['composition_theorems']=closure['composition_theorems']
    for r in audit['records']:
        r['binding_ids']=[b['id'] for b in obligations if r['claim_id'] in b['claims']]
        r['application_condition_ids']=[b['id'] for b in conditions if r['claim_id'] in b['claims']]
        r['remaining_bindings']=[{'binding_id':v} for v in r['binding_ids']]
        closure=next((v for v in closed if v['claim_id']==r['claim_id']),None)
        if closure:
            r['assessment']=closure['assessment'];r['actual_proof_faces']=closure['theorems']
            # T10's general conditional theorem is covered. Applying it to the
            # particular ten-theorem genealogy still uses A02's source binding.
            r['whole_source_claim_certified']=r['claim_id']=='C34'
            r['certification_scope']=closure['status']
        elif r['claim_id']=='T12':
            r['assessment']=ledger['scope_notes'][0]['detail']
            r['whole_source_claim_certified']=False
    coverage.update(open_source_bindings=[b for b in obligations if b['category']!='UNIVERSAL_IMPLEMENTATION_REFINEMENT'],
       canonical_bindings=bind(SUCC/'BINDING_LEDGER.json'),whole_manuscript_certified=False,
       whole_manuscript_certificate='NEEDS_BINDINGS',formalization_complete=False)
    audit.update(audit_status='CANONICAL_OBLIGATIONS_AND_CONDITIONS',canonical_bindings=bind(SUCC/'BINDING_LEDGER.json'))
    implementation=load(SUCC/'IMPLEMENTATION_BINDINGS.json')
    implementation.update(schema='successor-implementation-binding-v0.2',binding_ids=['B03'],remaining_bindings=[{'binding_id':'B03'}],
       trusted_boundaries=trust,canonical_bindings=bind(SUCC/'BINDING_LEDGER.json'))
    implementation['supported'] += [c['assessment'] for c in closed if c['assessment'] not in implementation['supported']]
    save(SUCC/'CLAIM_COVERAGE.json',coverage);save(SUCC/'SCOPED_COVERAGE_AUDIT.json',audit)
    save(SUCC/'IMPLEMENTATION_BINDINGS.json',implementation)
    print(json.dumps({'prior_raw_entries':len(prior['open_bindings']),'unique_open_obligations':len(obligations),
        'T10':closed[0]['status'],'C34':closed[1]['status']}))
    return ledger

if __name__=='__main__':reconcile()
