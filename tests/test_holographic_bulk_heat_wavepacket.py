import sys
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_bulk_heat_wavepacket as subject


class HeatWavepacketTests(unittest.TestCase):
    def test_spectral_kernel_at_spatial_separation(self):
        # Integrate energy analytically after k=E*sin(theta).
        for tau, x in ((.7, .4), (1.3, -.8), (.7, 1.4)):
            integrand = lambda theta: (
                2 * np.cos(theta)**2 / np.pi
                * np.real((tau - 1j*x*np.sin(theta))**-3))
            value, error = quad(integrand, -np.pi/2, np.pi/2,
                                epsabs=1e-12, epsrel=1e-12)
            expected = (tau*tau + x*x)**-1.5
            self.assertLess(error, 1e-10)
            self.assertAlmostEqual(value / expected, 1., places=11)

    def test_wavepacket_norm_and_energy(self):
        nodes, weights = np.polynomial.legendre.leggauss(8)
        energies = 1 + (nodes+1)/2
        norm = np.sum(weights/2) * np.sum(.1*weights) * 5
        energy = np.dot(weights/2, energies) * np.sum(.1*weights) * 5
        self.assertAlmostEqual(norm, 1., places=14)
        self.assertAlmostEqual(energy, 1.5, places=14)

    def test_witness_against_adaptive_single_source(self):
        ell, b, x, source_weight = .16, -.3, .2, .01
        legs = []
        for sign in (-1, 1):
            def energy_integrand(energy):
                spatial = quad(lambda k: np.sqrt(5/np.pi)
                               * (energy*energy-k*k)**.25
                               * np.exp(-ell*ell*k*k/2)*np.cos(k*x),
                               -.1, .1, epsabs=1e-12)[0]
                low, high = (-np.inf, 0) if sign == -1 else (0, np.inf)
                temporal = quad(lambda u: np.exp(-(u-b)**2/(2*ell*ell)
                                - energy*abs(u))/(np.sqrt(2*np.pi)*ell),
                                low, high, epsabs=1e-12)[0]
                return spatial*temporal
            legs.append(quad(energy_integrand, 1., 2., epsabs=1e-12)[0])
        expected = 2*source_weight*legs[0]*legs[1]
        grid = (np.array([x]), np.array([b]), np.array([source_weight]))
        with patch.object(subject.preparation.prepared, 'source_grid', return_value=grid):
            result = subject.witness(ell, 1, 1, 24)
        self.assertAlmostEqual(result['cross']/expected, 1., places=10)
        self.assertAlmostEqual(result['projected_tangent']/expected,
                               -np.sqrt(2), places=10)


if __name__ == '__main__':
    unittest.main()
