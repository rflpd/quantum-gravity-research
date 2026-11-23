import unittest
from scripts.td_sphere_kernel import shell_kernel,volume_kernel,total_phase


class SphereTests(unittest.TestCase):
    def test_independent_volume(self):
        for a,b in ((0,.2),(.5,.2),(1.5,.2),(2,.05),(1.5,2.)):
            self.assertAlmostEqual(shell_kernel(a,b),volume_kernel(a,b),places=9)

    def test_newtonian(self):
        for a,expected in ((0,1.5),(.5,1.375),(1.5,2/3),(2,.5)):
            self.assertAlmostEqual(shell_kernel(a,1e-5),expected,places=8)

    def test_phase_and_invalid(self):
        self.assertAlmostEqual(total_phase(),total_phase('volume'),places=9)
        for a,b in ((-1,1),(1,0),(1,float('nan'))):
            with self.assertRaises(ValueError):
                shell_kernel(a,b)
