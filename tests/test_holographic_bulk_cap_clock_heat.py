"""Special pullback heat invariance, not generic heat locality."""
import unittest
import sympy as s


class ClockHeatTests(unittest.TestCase):
    def test_same_cap_heat_translation(self):
        u,b,c = s.symbols('u b c',real=True)
        ell = s.symbols('ell',positive=True)
        base = s.exp(-(u-b)**2/(2*ell**2))
        for sign in (-1,1):
            transformed = s.exp(-((u+sign*c)-(b+sign*c))**2/(2*ell**2))
            self.assertEqual(s.simplify(transformed-base),0)
            self.assertEqual(s.diff(transformed,c),0)

    def test_opposite_cap_control_changes(self):
        u,b,c = s.symbols('u b c',real=True)
        ell = s.symbols('ell',positive=True)
        transformed = s.exp(-((u+c)-(b-c))**2/(2*ell**2))
        self.assertNotEqual(s.simplify(s.diff(transformed,c).subs(c,0)),0)


if __name__ == '__main__':
    unittest.main()
