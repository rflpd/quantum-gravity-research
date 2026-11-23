import unittest

import numpy as np

from scripts.direct_wave_nr_prediction import fit_model
from scripts.direct_wave_template_compare import trajectory


class PredictionTests(unittest.TestCase):
    def test_recovers_injected_shift_and_amplitude(self):
        evaluate = trajectory(.6920851868180025, 'DOP853', 1e-11)
        time = np.linspace(-7,5,241)
        for index in (1,2):
            amplitude = .7+.3j
            target = amplitude*evaluate(time+15)[index]
            shift, recovered, error, boundary = fit_model(time,target,evaluate,index)
            self.assertFalse(boundary)
            self.assertLess(abs(shift-15),1e-5)
            self.assertLess(abs(recovered-amplitude),1e-5)
            self.assertLess(error,1e-7)


if __name__ == '__main__':
    unittest.main()
