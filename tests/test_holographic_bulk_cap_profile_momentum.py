"""Supplemental join momentum controls; frozen profile report is unchanged."""
import json
import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_profile_stress as profile


class ProfileMomentumTests(unittest.TestCase):
    def test_poisson_adjoint_sign(self):
        z, x = .4, .2
        sx, sy = np.array([-.3, .1, .7]), np.array([-.2, -.8, -1.4])
        # Time Poisson kernel = (-y)/(2*pi*r^3); differentiate at source z'=0
        # its spatial Dirichlet image difference, then multiply by sqrt(2*pi).
        def poisson(source_z):
            first = ((z-source_z)**2+(x-sx)**2+sy**2)**-1.5
            image = ((z+source_z)**2+(x-sx)**2+sy**2)**-1.5
            return -sy*(first-image)/(2*np.pi)
        step = 1e-5
        adjoint = np.sqrt(2*np.pi)*(poisson(step)-poisson(-step))/(2*step)
        _, gradient = profile.conditional_leg((z, x, 0.), sx, sy)
        np.testing.assert_allclose(adjoint, -gradient[:, 2]/np.sqrt(z), rtol=1e-8)
        self.assertTrue(np.all(adjoint>0))

    def test_actual_scalar_momentum_matches_mixed_stress(self):
        point = (.4, .2, 0.)
        bx, eta, weights = profile.source_grid(32, 64)
        pairing = 0.
        for start in range(0, len(bx), 32):
            stop = min(start+32, len(bx))
            _, derivative, mean = profile.smeared(point, bx[start:stop],
                                                  -np.abs(eta[start:stop]), .16, 48)
            pairing += np.dot(weights[start:stop], mean*derivative[:, 2])
        pi_phi = -np.sqrt(2)*pairing/point[0]
        _, gradient = profile.profile(point)
        report = json.loads(profile.OUT.read_text())
        fine = np.array(report['rows'][1]['runs'][-1]['total'])
        np.testing.assert_allclose(fine[2, :2]/point[0], pi_phi*gradient[:2], rtol=1e-7)
        self.assertGreater(pi_phi, 0.)
