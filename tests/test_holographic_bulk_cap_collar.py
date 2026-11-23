import sys
from pathlib import Path
import unittest
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_collar import action_probe,actual_modes


class CapCollarTests(unittest.TestCase):
    def test_action_derivative(self):
        self.assertLess(max(p['relative'] for p in action_probe(.02,64)['probes']),1e-7)

    def test_actual_source_relation(self):
        self.assertLess(max(actual_modes()),1e-10)

    def test_boundary_solution(self):
        z,e,w,a,b = s.symbols('z e w a b',positive=True)
        R = s.Function('R')
        B = (b-a-R(w)+R(e))/(w*w-e*e)
        q = a+R(z)-R(e)+(z*z-e*e)*B
        self.assertEqual(s.simplify(q.subs(z,e)-a),0)
        self.assertEqual(s.simplify(q.subs(z,w)-b),0)
        self.assertEqual(s.simplify(s.diff(q,z,2)-s.diff(q,z)/z-s.diff(R(z),z,2)+s.diff(R(z),z)/z),0)


if __name__ == '__main__':
    unittest.main()
