import copy
import unittest
from scripts.sparc_ddo154_nested_refinement import compare


class RefinementTests(unittest.TestCase):
    def case(self):
        return dict(seed=1,quantiles_16_50_84=[[0,1,2]]*5,logz=0.,logz_error=.1,
                    upper_length_mass=.01,run_gate=True)

    def test_full_quantiles_catch_endpoint_not_median(self):
        a,b = self.case(),copy.deepcopy(self.case())
        b['quantiles_16_50_84'][0] = [-1,1,2]
        self.assertFalse(compare(a,b)['quantile_gate'])

    def test_relative_tail_and_failed_run_not_hidden(self):
        a,b = self.case(),self.case()
        b['upper_length_mass'] = .03
        self.assertFalse(compare(a,b)['upper_tail_gate'])
        b = self.case()
        b['run_gate'] = False
        self.assertFalse(compare(a,b)['passed'])
