import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_trace_green import green_times_four_pi


def test_green_mass_normalization_and_homogeneous_equation():
    # Integral of G3 over H3 is 1/3; the 1/(4pi r) singularity fixes delta normalization.
    value = quad(lambda r: (np.exp(-r)-np.exp(-3*r))/2, 0, np.inf)[0]
    np.testing.assert_allclose(value, 1/3, rtol=1e-12)
    h = 1e-4
    for r in (.4, 1., 2.):
        g = lambda t: np.exp(-2*t)/np.sinh(t)
        residual = (g(r+h)-2*g(r)+g(r-h))/h**2 + 2/np.tanh(r)*(g(r+h)-g(r-h))/(2*h)-3*g(r)
        assert abs(residual)/g(r) < 2e-6
        # Points on a common vertical geodesic have distance |log(z/s)|.
        np.testing.assert_allclose(green_times_four_pi(np.exp(r), 0., 0., 1., 0., 0.), g(r), rtol=1e-13)
    assert abs(1e-6*green_times_four_pi(np.exp(1e-6), 0., 0., 1., 0., 0.)-1) < 1e-3
