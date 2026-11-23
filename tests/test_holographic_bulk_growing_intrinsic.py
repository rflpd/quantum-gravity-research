import unittest

import sympy as sp


class GrowingIntrinsicTests(unittest.TestCase):
    def test_induced_only_divergences(self):
        a0,p,w,ell,mu = sp.symbols('a0 p w ell mu',positive=True)
        variation = (2*a0/(8*sp.sqrt(sp.pi)*ell**3)
                     +2*p*p*a0/(64*sp.sqrt(sp.pi)*ell)
                     -w*2*p*p*a0/(32*sp.pi*ell**2)
                     -w*2*p**4*a0*sp.log(1/(mu*ell))/(256*sp.pi))
        target = a0*(1/(4*sp.sqrt(sp.pi)*ell**3)-w*p*p/(16*sp.pi*ell**2)
                     +p*p/(32*sp.sqrt(sp.pi)*ell)
                     -w*p**4*sp.log(1/(mu*ell))/(128*sp.pi))
        self.assertEqual(sp.simplify(variation-target),0)

    def test_extrinsic_extension_changes_probe(self):
        a1,p,w,ell,mu = sp.symbols('a1 p w ell mu',positive=True)
        dk = -2*w*a1
        extrinsic = -dk/(16*sp.pi*w*ell**2)-p*p*dk*sp.log(1/(mu*ell))/(128*sp.pi*w)
        self.assertNotEqual(sp.simplify(sp.diff(extrinsic,a1)),0)


if __name__ == '__main__':
    unittest.main()
