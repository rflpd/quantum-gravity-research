import unittest
import numpy as np
from scripts.sparc_ddo154_partition import conditional_transform, combine_arrays, combine_results


class DDO154PartitionTests(unittest.TestCase):
    def test_conditional_transform(self):
        for region, ranges in enumerate([(-4,0,-2,1),(-4,0,1,3),(0,5,-2,1),(0,5,1,3)]):
            u = np.full(5, .5)
            p = conditional_transform(u, region)
            np.testing.assert_allclose(p[3:], [(ranges[0]+ranges[1])/2,(ranges[2]+ranges[3])/2])
            self.assertAlmostEqual(p[2], -.3)
            np.testing.assert_array_equal(u, np.full(5,.5))

    def test_combined_weights_include_region_mass(self):
        arrays = [dict(samples=np.full((2,5), i), logwt=np.log([1.,3.])) for i in range(4)]
        probabilities = [.1,.2,.3,.4]
        samples, logwt = combine_arrays(arrays, probabilities)
        for i,p in enumerate(probabilities):
            self.assertAlmostEqual(np.exp(logwt[samples[:,0]==i]).sum(), p)

    def test_failed_or_missing_region_never_renormalized(self):
        rows = [dict(name='iso_literal',base_seed=1,region=i,run_gate=i!=2) for i in range(4)]
        result = combine_results(rows, 'not-used')
        self.assertEqual(result['status'],'withheld_region_failure')
        self.assertNotIn('logz',result)
        with self.assertRaises(ValueError):
            combine_results(rows[:3], 'not-used')
