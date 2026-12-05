"""Independent exact consequences of the manuscript's quotient undertaking."""
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path
import unittest
import sympy as sp
from generated_quotient import evaluate

HERE=Path(__file__).resolve().parent
z=sp.Symbol('z')
m=z**2*(z-1)


class RecoveryRoundtrip(unittest.TestCase):
    def test_published_source_binding(self):
        binding=json.loads((HERE/'BINDINGS.json').read_text(encoding='utf-8'))
        source=HERE.parents[1]/binding['repository_path']
        text=source.read_text(encoding='utf-8-sig')
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(),binding['source_text_sha256'])
        self.assertIn('q(f):=r(2)=4c_0-3a_0-2b_0.',text)

    def test_generated_operation_against_independent_polynomial_division(self):
        for coefficients in itertools.product([-1,0,1],repeat=5):
            f=sum(a*z**i for i,a in enumerate(coefficients))
            y0=int(f.subs(z,0));d0=int(sp.diff(f,z).subs(z,0));y1=int(f.subs(z,1))
            reference=sp.rem(f,m,z).subs(z,2)
            self.assertEqual(evaluate(d0,y0,y1),Fraction(str(reference)))

    def test_unresolved_source_coordinates_remain_consequential(self):
        baseline=3+2*z+5*z**2
        for a,b in [(1,0),(0,1),(2,-3)]:
            f=baseline+(a+b*z)*m
            jets=(int(f.subs(z,0)),int(sp.diff(f,z).subs(z,0)),int(f.subs(z,1)))
            self.assertEqual(jets,(3,2,10))
            self.assertEqual(evaluate(jets[1],jets[0],jets[2]),27)
            self.assertNotEqual(int(f.subs(z,2)),27)

    def test_differentiation_exposes_the_erased_direction(self):
        self.assertEqual(m.subs(z,0),0)
        self.assertEqual(sp.diff(m,z).subs(z,0),0)
        self.assertEqual(m.subs(z,1),0)
        self.assertNotEqual(sp.diff(m,z).subs(z,1),0)

    def test_exact_input_domain_is_preserved(self):
        with self.assertRaises(TypeError):evaluate(2.0,3,10)

    def test_independent_scorer_retains_rejected_mutations(self):
        report=json.loads((HERE/'SCORER.json').read_text(encoding='utf-8'))
        statuses={r['id']:r['status'] for r in report['diagnostics']}
        self.assertEqual(statuses['changed_consequence_refusal'],'PASS')
        self.assertEqual(statuses['unbound_effect_refusal'],'PASS')


if __name__=='__main__':unittest.main()
