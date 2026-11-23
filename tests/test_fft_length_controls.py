import unittest

import numpy as np


class FFTLengthControls(unittest.TestCase):
    def test_even_default_reconstructs_original(self):
        x = np.random.default_rng(14).normal(size=1024)
        np.testing.assert_allclose(np.fft.irfft(np.fft.rfft(x)), x, atol=2e-15)

    def test_odd_default_loses_one_sample(self):
        x = np.random.default_rng(14).normal(size=1025)
        self.assertEqual(len(np.fft.irfft(np.fft.rfft(x))), len(x)-1)

    def test_odd_explicit_length_reconstructs_original(self):
        x = np.random.default_rng(14).normal(size=1025)
        np.testing.assert_allclose(np.fft.irfft(np.fft.rfft(x), n=len(x)), x, atol=2e-15)

    def test_odd_default_matches_predicted_time_warp_not_truncation(self):
        n, k = 1025, 17
        m = n-1
        x = np.cos(2*np.pi*k*np.arange(n)/n)
        shortened = np.fft.irfft(np.fft.rfft(x))
        predicted = n/m*np.cos(2*np.pi*k*np.arange(m)/m)
        np.testing.assert_allclose(shortened, predicted, atol=4e-14)
        self.assertGreater(np.max(np.abs(shortened-x[:-1])), .09)
        # Keeping old timestamps after Fourier resampling advances the midpoint.
        j = m//2
        self.assertEqual(j*n/m-j, .5)


if __name__ == "__main__":
    unittest.main()
