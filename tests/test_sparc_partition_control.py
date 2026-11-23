import unittest
import contextlib
import importlib.util
import io
import tempfile
import numpy as np
from scripts.sparc_partition_control import StrictLikelihood, BudgetExhausted, FULL, REGIONS, exact_integral, prior_mass, recombine, run


class PartitionControlTests(unittest.TestCase):
    @unittest.skipUnless(importlib.util.find_spec('dynesty'), 'dynesty required')
    def test_budget_during_initialization(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            result = run(('init-stop', 10400, FULL, folder, 1, 16, .001))
        self.assertEqual(result['calls'], 1)
        self.assertEqual(result['status'], 'budget_exhausted')
        self.assertFalse(result['partial_state_saved'])
        self.assertNotIn('logz', result)

    def test_exact_partition_identity_and_wrong_unweighted_sum(self):
        masses = np.array([prior_mass(b) for b in REGIONS])
        integrals = np.array([exact_integral(b) for b in REGIONS])
        self.assertAlmostEqual(integrals.sum(), exact_integral(FULL), places=14)
        logz, weights = recombine(np.log(integrals/masses), masses)
        self.assertAlmostEqual(np.exp(logz), exact_integral(FULL), places=14)
        np.testing.assert_allclose(weights, integrals/integrals.sum(), atol=1e-14)
        self.assertGreater(abs(np.sum(integrals/masses)-exact_integral(FULL)), 1.)

    def test_strict_cap_never_evaluates_extra(self):
        seen = []
        limited = StrictLikelihood(lambda p:seen.append(p) or 0., 2)
        limited(1)
        limited(2)
        for _ in range(3):
            with self.assertRaises(BudgetExhausted):
                limited(3)
        self.assertEqual(seen, [1, 2])
        self.assertEqual(limited.calls, 2)

    def test_cap_and_recombination_validation(self):
        for cap in (0, -1, 1.2):
            with self.assertRaises(ValueError):
                StrictLikelihood(lambda p:0, cap)
        for masses in ([.2, .2], [-1, 2], [np.nan, 1]):
            with self.assertRaises(ValueError):
                recombine([0., 0.], masses)
