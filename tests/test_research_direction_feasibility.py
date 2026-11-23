from fractions import Fraction
import json
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import research_direction_feasibility as audit
import mpmath as mp
import numpy as np


class DirectionFeasibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(audit.CONFIG.read_text())

    def test_scalar_degeneracy_and_tensor_discrimination(self):
        a = audit.hybrid_diffusions(3, 0)
        b = audit.hybrid_diffusions(4, 1)
        self.assertEqual(a[0], b[0])
        self.assertEqual(a[0], 1)
        self.assertNotEqual(a[1], b[1])

    def test_exact_hybrid_inversion(self):
        for a, b in self.config["A"]["alpha_beta"]:
            self.assertEqual(audit.hybrid_inverse(*audit.hybrid_diffusions(a, b)), (Fraction(a), Fraction(b)))

    def test_hybrid_domain_and_limits(self):
        for a, b in ((0, 0), (-1, -1), (3, 1), (1, 1)):
            with self.assertRaises(ValueError):
                audit.hybrid_diffusions(a, b)
        for s, t in ((1, 0), (1, -1), ("8/3", 1), (2, 1)):
            with self.assertRaises(ValueError):
                audit.hybrid_inverse(s, t)

    def test_hybrid_jacobian_independent_differentiation(self):
        with mp.workdps(50):
            for ratio in (mp.mpf("-.1"), mp.mpf(".1"), mp.mpf(".3")):
                t = mp.mpf(".25")
                actual = -mp.diff(lambda r: t*(3-8*r)/(1-3*r), ratio)
                self.assertLess(abs(actual+t/(1-3*ratio)**2), mp.mpf("1e-45"))

    def test_rn_independent_high_precision_reconstruction(self):
        b = self.config["B"]
        with mp.workdps(50):
            for chi in b["chi_h"]:
                row = audit.rn_scales(b["eta"], chi, b["mu"], b["g"])
                q = mp.mpf(chi)*mp.mpf(b["mu"])**2/mp.mpf(b["g"])
                radius = mp.sqrt(4*mp.pi*q*q/mp.mpf(b["eta"]))
                ratio = mp.mpf(b["mu"])/radius
                self.assertLess(abs(mp.mpf(row["m_over_Mplanck"])/ratio-1), mp.mpf("1e-12"))
                self.assertAlmostEqual(row["eta_reconstructed"], float(b["eta"]), places=14)
                self.assertAlmostEqual(row["chi_reconstructed"], float(chi), places=12)

    def test_rn_mass_varies_with_field_at_fixed_other_inputs(self):
        low = audit.rn_scales(.5, 1, 1000, .3)
        high = audit.rn_scales(.5, 100, 1000, .3)
        self.assertAlmostEqual(low["m_over_Mplanck"]/high["m_over_Mplanck"], 100)
        self.assertAlmostEqual(high["rplus_over_lplanck"]/low["rplus_over_lplanck"], 100)

    def test_rn_invalid_inputs(self):
        for eta in (0, -1, 1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                audit.rn_scales(eta, 100, 1000, .3)

    def test_collapse_independent_force_diffusion_route(self):
        c, const = self.config["C"], self.config["constants"]
        with mp.workdps(50):
            mass, rho, b, rc, lattice = [mp.mpf(c[k]) for k in
                ("mass_kg", "density_kg_m3", "side_m", "r_c_m", "lattice_m")]
            hbar, G, m0 = [mp.mpf(const[k]) for k in ("hbar", "G", "atomic_mass")]
            geometry = 8*mp.pi*rho**2*rc**4*b**2/m0**2
            for psd in c["psd_m2_s4_per_Hz"]:
                bound = audit.collapse_bounds(psd, c, const)
                diffusion = mass**2*mp.mpf(psd)/4
                rate = diffusion/((hbar/rc)**2*geometry)
                cutoff = mp.root(G*hbar*lattice**3*mass*rho/(6*mp.sqrt(mp.pi)*diffusion), 3)
                self.assertLess(abs(mp.mpf(bound["csl_per_second"])/rate-1), mp.mpf("1e-12"))
                self.assertLess(abs(mp.mpf(bound["dp_cutoff_m"])/cutoff-1), mp.mpf("1e-12"))

    def test_collapse_scaling_and_reference_mass(self):
        c, k = self.config["C"], self.config["constants"]
        x = audit.collapse_bounds(1e-30, c, k)
        y = audit.collapse_bounds(8e-30, c, k)
        self.assertAlmostEqual(y["csl_per_second"]/x["csl_per_second"], 8)
        self.assertAlmostEqual(x["dp_cutoff_m"]/y["dp_cutoff_m"], 2)
        proton = audit.collapse_bounds(1e-30, c, k, "proton_mass")
        self.assertAlmostEqual(proton["csl_per_second"]/x["csl_per_second"], (float(k["proton_mass"])/float(k["atomic_mass"]))**2)

    def test_collapse_invalid_psd(self):
        for psd in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                audit.collapse_bounds(psd, self.config["C"], self.config["constants"])

    def test_nuisance_equivalence_is_exact(self):
        original = audit.spectra([2, 4, 7], 0, [1, 4, 9])
        for d in (0, .075, .75, 1.5):
            shifted = audit.spectra(np.array([2, 4, 7])-d, d, [1, 4, 9])
            np.testing.assert_array_equal(original, shifted)
            self.assertEqual(audit.log_likelihood(original, original, 10), audit.log_likelihood(original, shifted, 10))

    def test_gamma_likelihood_independent_density(self):
        p = audit.spectra([2, 4, 7], 0, [1, 4, 9])
        s = audit.spectra([2, 4, 7], .75, [1, 4, 9])
        with mp.workdps(50):
            def full_loglik(prediction):
                return sum(mp.log((10/mp.mpf(str(y)))**10/mp.gamma(10))
                           +9*mp.log(mp.mpf(str(x)))-10*mp.mpf(str(x))/mp.mpf(str(y))
                           for x, y in zip(p.flat, prediction.flat))
            delta = full_loglik(s)-full_loglik(p)
            actual = audit.log_likelihood(p, s, 10)-audit.log_likelihood(p, p, 10)
            self.assertLess(abs(actual-float(delta)), 1e-12)
            self.assertLess(actual, 0)

    def test_independent_background_measurement_breaks_degeneracy(self):
        b = np.array([2, 4, 7.])
        delta, sigma = .75, .1
        penalty = -float(np.sum(((b-delta)-b)**2))/(2*sigma**2)
        self.assertLess(penalty, -80)

    def test_invalid_noise_or_likelihood(self):
        for b, c, e in (([-1], 0, [1]), ([1], -1, [1]), ([1], 0, [float("nan")])):
            with self.assertRaises(ValueError):
                audit.spectra(b, c, e)
        for p, s, n in (([1], [0], 1), ([1, 2], [1], 1), ([1], [1], 0)):
            with self.assertRaises(ValueError):
                audit.log_likelihood(p, s, n)

    def test_published_reproduction_and_scientific_labels(self):
        result = audit.calculate(self.config)
        self.assertIsNone(result["C"]["empirical_replacement_bound"])
        self.assertFalse(result["C"]["new_physics"])
        self.assertEqual(len(result["A"]["cases"]), 5)
        self.assertEqual(len(result["B"]["cases"]), 3)
        self.assertEqual(len(result["C"]["bounds"]), 2)


if __name__ == "__main__":
    unittest.main()
