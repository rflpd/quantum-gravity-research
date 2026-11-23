from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_modular_moment as moment
import audit_modular_moment_replay as replay


class ModularMomentTests(unittest.TestCase):
    def test_numpy_json_replay_failure_preserved(self):
        raw={'normalization':np.float64(1.)}
        with self.assertRaises(AssertionError):
            moment.compare({'normalization':1.},raw)
        moment.compare({'normalization':1.},replay.canonical(raw))
        self.assertEqual(replay.numpy_paths(raw),['/normalization'])

    def test_canonical_replay_rejects_bad_value(self):
        with self.assertRaises(AssertionError):
            moment.compare({'D':1.},replay.canonical({'D':np.float64(2.)}))

    def test_pairing_structure(self):
        pairings=moment.admissible()
        self.assertEqual(len(pairings),60)
        for pairs in pairings:
            self.assertEqual(sorted(i for pair in pairs for i in pair),list(range(8)))
            self.assertTrue(all(i//2!=j//2 for i,j in pairs))

    def test_zero_angle_topology(self):
        self.assertAlmostEqual(moment.wick_sum(lambda tau,e:moment.contraction(tau,e,0.,0.)),1796,places=9)

    def test_kms_symmetry(self):
        for e in (-2,0,2):
            self.assertAlmostEqual(moment.contraction(.25,e,.1,.15),moment.contraction(.75,-e,.1,.15))

    def test_strip_rejected(self):
        with self.assertRaises(ValueError):
            moment.contraction(.25,2,1.,1.)

    def test_internal_normalization(self):
        a=(np.sin(.1)*np.sin(.15))**.75
        self.assertAlmostEqual(a*a*moment.contraction(0.,-2,.1,.15),1.)

    def test_replay_rejects_drift(self):
        moment.compare({'D':1.},{'D':1.+1e-12})
        with self.assertRaises(AssertionError):
            moment.compare({'D':1.},{'D':1.001})
        with self.assertRaises(AssertionError):
            moment.compare({'passed':True},{'passed':False})


if __name__=='__main__':
    unittest.main()
