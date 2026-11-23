import importlib.util
from pathlib import Path
import tempfile
import unittest
import numpy as np
from scripts.sparc_ddo154_posterior import select_starts,diagnose


class PosteriorPilotTests(unittest.TestCase):
    def test_starts_keep_best_and_move_uniform_boundaries_inward(self):
        rows = [dict(success=True,log_posterior=-i,
                     parameters=[8+i,0.,-.3,-4.,3.]) for i in range(4)]
        starts = select_starts(rows,True)
        self.assertEqual(starts.shape,(4,5))
        self.assertAlmostEqual(starts[0,0],8.0006)
        self.assertTrue(np.all(starts[:,1]>0))
        self.assertTrue(np.all(starts[:,3]>-4))
        self.assertTrue(np.all(starts[:,4]<3))
        np.testing.assert_array_equal(starts[:,2],np.full(4,-.3))

    @unittest.skipUnless(importlib.util.find_spec('arviz'),'Requires isolated posterior environment')
    def test_divergence_withholds_summary(self):
        rng = np.random.default_rng(9810)
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            arrays = dict(x=rng.normal(size=(4,2000)),chi2=rng.chisquare(9,size=(4,2000)),
                extra_energy=rng.normal(size=(4,2000)),extra_num_steps=np.full((4,2000),7),
                extra_diverging=np.zeros((4,2000),dtype=bool))
            np.savez(out/'control.npz',**arrays)
            result = diagnose(dict(name='control',completed=True,parameters=['x']),out)
            self.assertTrue(result['qualified'])
            arrays['extra_diverging'][0,0] = True
            np.savez(out/'control.npz',**arrays)
            result = diagnose(dict(name='control',completed=True,parameters=['x']),out)
            self.assertFalse(result['qualified'])
            self.assertNotIn('posterior_quantiles_16_50_84',result)
