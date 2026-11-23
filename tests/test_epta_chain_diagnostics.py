import unittest
import numpy as np
from scripts.epta_chain_diagnostics import describe


class DiagnosticTests(unittest.TestCase):
    def test_named_quantiles(self):
        samples = np.column_stack((np.arange(101), -np.arange(101)))
        result = describe(samples, ['slope', 'amplitude'])
        self.assertEqual(result['slope'], [5., 50., 95.])
        self.assertEqual(result['amplitude'], [-95., -50., -5.])
