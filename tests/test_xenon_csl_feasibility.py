"""Algebra and units controls, not independent validation of atomic modeling."""
import sys
from pathlib import Path
import unittest

import numpy as np
from scipy import constants as sc

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from xenon_csl_feasibility import OCC, RADII, atomic_factor, rate


class CSLControls(unittest.TestCase):
    def test_charge_limits(self):
        self.assertEqual(int(OCC.sum()), 54)
        self.assertAlmostEqual(atomic_factor(0), 0)
        self.assertAlmostEqual(atomic_factor(1e12), 2970, places=4)

    def test_ordered_orbital_sum(self):
        for energy in (1., 3., 10.):
            k = energy*1000*sc.e/(sc.hbar*sc.c)
            s = lambda r: np.sinc(k*r/np.pi)
            electrons = sum(OCC[i]*OCC[j]*s(1.04*abs(RADII[i]-RADII[j]))
                            for i in range(11) for j in range(11) if i != j)
            electrons += sum(OCC[i]*(OCC[i]-1)*s(1.25*RADII[i]) for i in range(11))
            expected = 2970+electrons-108*sum(OCC[i]*s(RADII[i]) for i in range(11))
            self.assertAlmostEqual(atomic_factor(energy), expected, places=9)

    def test_prefactor_and_scaling(self):
        for energy in (1., 5., 10.):
            # Same SI prefactor expressed using alpha and the Compton length.
            alternative = sc.alpha/np.pi*(sc.hbar/(sc.proton_mass*sc.c))**2
            expected = alternative*.0037*atomic_factor(energy)/energy*sc.Avogadro/.131293*86400
            self.assertAlmostEqual(rate(energy, .0037)/expected, 1., places=8)
            self.assertAlmostEqual(rate(energy, .0074)/rate(energy, .0037), 2.)


if __name__ == '__main__':
    unittest.main()
