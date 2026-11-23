import unittest
import numpy as np
from scripts.sparc_ddo154_bin_diagnostic import summarize, EDGES, run_settings


class BinDiagnosticTests(unittest.TestCase):
    def test_legacy_settings_are_explicit(self):
        self.assertEqual(run_settings('sparc-ddo154-nested-v2', {})['nlive'], 400)
        self.assertEqual(run_settings('new', {'settings': {'nlive': 800}})['nlive'], 800)
        with self.assertRaises(ValueError):
            run_settings('unknown', {})

    def test_edges_partition_once(self):
        x = np.zeros((len(EDGES), 5))
        x[:, 4] = EDGES
        bins = summarize(x, np.zeros(len(x)))
        self.assertEqual([b['count'] for b in bins], [1, 1, 1, 1, 1, 2])
        self.assertAlmostEqual(sum(b['mass'] for b in bins), 1.)

    def test_weights_quantiles_and_empty(self):
        x = np.zeros((2, 5))
        x[:, 0] = [10, 20]
        bins = summarize(x, np.log([.1, .9])-10000)
        b = bins[1]
        self.assertEqual(b['quantiles']['log_mh'], [20., 20., 20.])
        self.assertAlmostEqual(b['weight_ess'], 1/.82)
        self.assertAlmostEqual(b['max_conditional_weight'], .9)
        self.assertIsNone(bins[0]['quantiles'])
        self.assertIsNone(bins[0]['weight_ess'])

    def test_reject_invalid(self):
        x = np.zeros((1, 5))
        for value in (-2.01, 3.01, np.nan):
            x[0, 4] = value
            with self.assertRaises(ValueError):
                summarize(x, [0.])
