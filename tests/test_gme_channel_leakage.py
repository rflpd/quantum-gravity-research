import unittest
import numpy as np
from scripts.gme_channel_leakage import assess, controls


class LeakageTests(unittest.TestCase):
    def test_controls(self):
        u = np.diag([1., 1., 1., -1.])
        for name, k in controls(u):
            with self.subTest(name=name):
                r = assess(k, u)
                self.assertTrue(r['passed'])
                if name == 'depolarized':
                    self.assertFalse(r['certifies'])
                    self.assertAlmostEqual(r['ppt_min'], .25)
                if name == 'damping_1.0':
                    self.assertFalse(r['certifies'])
                    self.assertAlmostEqual(r['ppt_min'], 0)

    def test_random_complex_isometries(self):
        rng = np.random.default_rng(10521)
        u = np.diag(np.exp(1j*np.array([0., .2, .5, 1.])))
        for _ in range(12):
            a = rng.normal(size=(12, 4))+1j*rng.normal(size=(12, 4))
            q, _ = np.linalg.qr(a)
            self.assertTrue(assess(q.reshape(3, 4, 4), u)['passed'])

    def test_invalid_and_exact(self):
        u = np.diag([1., 1., 1., -1.])
        self.assertTrue(assess([u], u)['certifies'])
        self.assertEqual(assess([u], u)['delta'], 0)
        for k in ([u*2], [np.full((4, 4), np.nan)], [np.eye(2)]):
            with self.assertRaises(ValueError):
                assess(k, u)
        with self.assertRaises(ValueError):
            assess([u], u*2)
