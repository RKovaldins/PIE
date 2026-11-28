"""Account for the complete frozen mixed-claim manuscript without relabeling it.

This coverage record is not a substitute proof. Partial translations and
unformalized claims stay explicit; no conjecture or authorial commitment is
quietly converted to an established theorem.
"""
import hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent

def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}

def main():
 manifest=json.loads((HERE/'frozen/MANIFEST.json').read_text(encoding='utf-8'))
 row=next(r for r in manifest['files'] if r['original_path'].endswith('cognition_claim_certification_v0_1\\MODEL.json'))
 model=json.loads(Path(row['snapshot']).read_text(encoding='utf-8'))
 bindings={
  'C02':(['S06','S07a','S07b'],'General path/presentation and finite loop clauses translated.'),
  'C03':(['S03'],'General nonempty-fibre criterion translated.'),
  'C04':(['blocks','commutator'],'Both full block decomposition and double commutator translated.'),
  'C05':([], 'Signed metric/determinant example is frozen; no full kernel translation of its real parameter assumptions.'),
  'C06':(['rankfaces'],'Finite conjugacy and selected scalar identities translated; the complete numerical/physical cascade is not certified by that face.'),
  'T1':(['S08'],'Necessary trace condition translated. Internal availability of composition machinery needs its execution semantics.'),
  'T2':(['S09'],'Complete-metric contraction, uniqueness and geometric bound translated. Identification with an intended source retains its separate hypotheses.'),
  'T3':([], 'Stable stochastic covariance and estimating-equation models remain unformalized in Lean.'),
  'T4':(['S03','S08','downstream'],'Fibre, necessary-trace and downstream loss clauses translated. Older theorem ancestry is preserved without claiming its whole source proved.'),
  'T5':([], 'Cross-aperture witness is a typed definition. Existence and adequacy of a particular joint/intervention route remain domain-dependent.'),
  'T6':([], 'Faithful recovery/compiler realization is conditional in the text; its complete implementation semantics are not kernel-bound.'),
  'T7':(['S13'],'Finite hereditary equivalence induction translated under the stated generation premise.'),
  'T8':([], 'Operative class and historical lineage are separate declared coordinates; provenance semantics are retained as source data.'),
  'T9':([], 'Full-state fixed-point equivalence and its future dynamics remain unformalized.'),
  'T10':(['S14'],'Sound well-founded inference translated. Full sorting/recovery/compiler and generative-law transports remain separate open bindings.'),
  'T11':([], 'The stipulated Universe type and physical identification are not equated. No whole-universe theorem is synthesized.'),
  'T12':(['downstream'],'General downstream-information obstruction translated; the source theorem remains separately retained.'),
  'T13':(['S16'],'Full arbitrary-dimensional torus counting statement typed; proof translation retains an explicit untrusted hole.'),
  'T14':(['S15'],'Compact progressive separation translated. Finite exact isolation still requires the source extra condition.'),
  'C07':(['S12a','S12b','S12c','S12d'],'Least closed space, finite stabilization, unique induced maps and operative kernel clauses translated.'),
  'C08':([], 'Actual changed-law counterexamples are retained and replayed. This observation is not replaced by a fabricated universal theorem.'),
  'C09':(['polynomial','S17'],'Exact polynomial family, quotient/derivative readouts and staged ranks translated; full general analytic lifting is outside this finite face.'),
  'C10':([], 'Full nonlinear Hessian chain rule and its precise differentiability/domain conditions have not been translated to Lean.'),
  'C11':(['shear','moving','normalization'],'Selected algebraic transport, moving-extraction and normalization clauses translated. Full attention/cognition dynamics remain distinct.'),
  'C23':(['polynomial','S17'],'Exact degree-four family and printed rank progressions translated, preserving the single-task-query protocol.'),
  'C24':([], 'Full directed/symmetric-cycle spectral and maximum-observation-rank comparison remains unformalized.'),
  'C25':([], 'The complete timed/frozen Lie-output-jet derivation remains unformalized in Lean; its source and exact computation records are frozen.'),
  'C34':(['doors','S03'],'Binary objective parity and fibre criterion translated. Full sequential probe semantics and policy-identification conditions retain their source scope.'),
  'C35':(['actionexpansion'],'Action-word span monotonicity translated. The full strict-inclusion separating-direction clause remains unformalized.'),
 }
 records=[]
 for claim in model['claims']:
  ident=claim['id'];kind=claim['kind'];mapped,note=bindings.get(ident,([],''))
  if kind=='observation':
   status='SOURCE_RECORDED_OBSERVATION'
   note='Preserve the bound receipt/source report and its actual scope. Hash identity is not substituted for a proof of an empirical phenomenon.'
  elif kind=='hypothesis':
   status='HYPOTHESIS_RETAINED'
   note='Retained as the manuscript\'s hypothesis; not promoted into a true premise to make certification pass.'
  elif kind=='design_commitment':
   status='AUTHORIAL_COMMITMENT_RETAINED'
   note='Normative position or intended design retained as authored; not treated as a mathematically proved fact.'
  elif ident=='T13':status='TYPED_STATEMENT_PROOF_UNDISCHARGED'
  elif mapped:status='TRANSLATED_CLAUSES_WITH_EXPLICIT_SCOPE'
  else:status='UNFORMALIZED_MATHEMATICAL_CLAIM'
  records.append({**claim,'formalization_status':status,'kernel_clause_ids':mapped,
                  'coverage_note':note,'entire_claim_certified':False})
 result={'schema':'whole-frozen-manuscript-claim-coverage-v0.1','frozen_model_source':row,
         'manuscript_statement_inventory':bind(HERE/'STATEMENT_INVENTORY.json'),
         'kernel_target_manifest':bind(HERE/'KERNEL_TARGETS.json'),
         'claims':records,'model_groups':model['model_groups'],
         'claim_kind_counts':{k:sum(c['kind']==k for c in records) for k in sorted({c['kind'] for c in records})},
         'formalization_complete':False,
         'whole_manuscript_certificate':'NOT_ESTABLISHED',
         'experimental_cognition_heading':{
           'requested_label':'proof of cognition','paper_replaced_with_transport_theorem':False,
           'new_definition_or_unique_human_cognition_assumed':False,
           'status':'NO_FAITHFUL_CLOSED_WHOLE_PROPOSITION_BOUND',
           'reason':'The frozen text retains conditional results, hypotheses, observations, design commitments and explicit open model joins. The label does not supply the extra target predicate or its evidential scope.'},
         'stopping_policy':'Preserve the gaps and actual verdict. Do not repair the frozen candidate or weaken any claim.'}
 (HERE/'CLAIM_COVERAGE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('Whole claim records',len(records),'model groups',len(model['model_groups']),'formalization complete',False)

if __name__=='__main__':main()
