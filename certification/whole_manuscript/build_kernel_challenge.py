"""Build a challenge retaining every explicitly stated mathematical result.

Open proof obligations remain visibly untrusted. They are never supplied as
permitted axioms and never presented as a proof of the entire manuscript.
"""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
F=HERE/'formal'
clauses=[
 ('S03','S03_FibreCriterion','fibreCriterion'),
 ('S06','S06_NoncommutingLoop','noncommutingLoop'),
 ('S07a','S07_PresentationTransport','presentationTransport'),
 ('S07b','S07_PureCoordinateControl','pureCoordinateControl'),
 ('S08','S08_NecessaryTrace','necessaryTrace'),
 ('S09','S09_ConditionalFixedPoint','conditionalFixedPoint'),
 ('S11','S11_QuotientContinuation','quotientContinuation'),
 ('S12a','S12_LeastFrame','leastFrame'),
 ('S12b','S12_FiniteStabilization','finiteStabilization'),
 ('S12c','UniqueInducedMapsClaim','uniqueInducedMaps'),
 ('S12d','S12_OperativeKernel','operativeKernel'),
 ('S13','S13_HereditaryRealization','hereditaryRealization'),
 ('S14','S14_SoundDerivation','soundDerivation'),
 ('S15','S15_CompactProgressiveRecovery','compactProgressiveRecovery'),
 ('S16','S16_TorusInterfaces',None),
 ('S17','S17_RankProgressions','rankProgressions'),
 ('polynomial','PolynomialClaims','polynomialClaims'),
 ('doors','DoorParityClaim','doorParity'),
 ('galois','GaloisClaim','galoisClaim'),
 ('blocks','ProjectorBlocksClaim','projectorBlocks'),
 ('commutator','DoubleCommutatorClaim','doubleCommutator'),
 ('downstream','NoDownstreamRecoveryClaim','noDownstreamRecovery'),
 ('channel','ConditionalChannelClaim','conditionalChannel'),
 ('rankfaces','RankFaceClaim','rankFaces'),
 ('normalization','SharedFactorClaim','sharedFactor'),
 ('shear','ShearClaim','shear'),
 ('moving','MovingExtractionClaim','movingExtraction'),
 ('history','LinearHistoryClaim','linearHistory'),
 ('monotone','GaloisMonotonicityClaim','galoisMonotonicity'),
 ('actionexpansion','ActionExpansionClaim','actionExpansion'),
 ('vacuity','ZeroQuotientInsufficiencyClaim','zeroQuotientInsufficiency')]
imports='import Intertwining\nimport FinishRanks\n\nnamespace FrozenManuscript\n'
complete=[r for r in clauses if r[2]]
defs=imports+'\ndef CompletedFormalFace : Prop :=\n  '+' ∧\n  '.join(r[1] for r in complete)+'\n\ndef DeclaredMathematicalBody : Prop :=\n  '+' ∧\n  '.join(r[1] for r in clauses)+'\n\nend FrozenManuscript\n'
(F/'WholeDefs.lean').write_text(defs,encoding='utf-8')
solution='''import WholeDefs
namespace FrozenManuscript

-- UNDISCHARGED TRANSLATION, not a permitted axiom. The general counting
-- bijections in the frozen S16 proof have not been supplied in kernel form.
-- Keeping this hole preserves the full quantified statement. The original
-- Comparator must reject it; no theorem validity is inferred from this hole.
theorem unresolvedTorusProof : S16_TorusInterfaces := by
  sorry

theorem completedFormalFace : CompletedFormalFace := by
  exact ⟨'''+','.join(r[2] for r in complete)+'''⟩

theorem declaredMathematicalBody : DeclaredMathematicalBody := by
  exact ⟨'''+','.join(r[2] or 'unresolvedTorusProof' for r in clauses)+'''⟩

#print axioms completedFormalFace
#print axioms declaredMathematicalBody
end FrozenManuscript
'''
(F/'WholeMain.lean').write_text(solution,encoding='utf-8')
(F/'WholeChallenge.lean').write_text('''import WholeDefs
namespace FrozenManuscript
theorem completedFormalFace : CompletedFormalFace := by sorry
theorem declaredMathematicalBody : DeclaredMathematicalBody := by sorry
end FrozenManuscript
''',encoding='utf-8')
(HERE/'KERNEL_TARGETS.json').write_text(json.dumps({'clauses':[{'source_id':i,'statement':p,'proof':t,'status':'PROOF_TRANSLATED' if t else 'UNDISCHARGED_PROOF_TRANSLATION'} for i,p,t in clauses],
 'positive_target':'FrozenManuscript.completedFormalFace','whole_named_mathematical_target':'FrozenManuscript.declaredMathematicalBody',
 'scope':'All explicitly numbered mathematical results plus the listed unboxed algebraic results. The remainder of the manuscript remains in the whole-claim coverage ledger; this is not substituted for the entire manuscript.',
 'untrusted_proof_holes_are_permitted':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Declared clauses',len(clauses),'completed proof translations',len(complete),'open',len(clauses)-len(complete))
