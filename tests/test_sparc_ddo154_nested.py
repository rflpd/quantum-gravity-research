import importlib.util
import unittest
import numpy as np
from scipy.stats import norm
from scripts.sparc_ddo154_nested import prior_transform


class NestedPilotTests(unittest.TestCase):
    def test_prior_transform(self):
        for q in (.01,.5,.99):
            p = prior_transform(np.full(5,q))
            np.testing.assert_allclose(p[[0,1,3,4]],np.array([8,0,-4,-2])+q*np.array([6,3,9,5]))
            self.assertAlmostEqual(norm.cdf(p[2],-.3,.2),q,places=12)

    @unittest.skipUnless(importlib.util.find_spec('dynesty'),'Requires isolated sampler environment')
    def test_quantile_output_serializable(self):
        import json
        from dynesty.utils import quantile
        result = np.asarray(quantile(np.arange(4.),[.16,.5,.84],weights=np.ones(4)/4)).tolist()
        self.assertEqual(len(json.loads(json.dumps(result))),3)
