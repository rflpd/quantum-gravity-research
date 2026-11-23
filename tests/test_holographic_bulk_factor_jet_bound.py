from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_factor_jet_bound import row_norms, positive_sum, propagate, stress_error, coefficient_norms
from holographic_bulk_spectral_factor_safe import finite_certificate
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing


def test_norms_and_sum_against_rationals():
    matrix = np.array([[.3, -.7, 1.2], [0., np.nextafter(0., 1.), 0.]])
    bounds = row_norms(matrix)
    for row, upper in zip(matrix, bounds, strict=True):
        assert sum(Fraction(float(x))**2 for x in row) <= Fraction(float(upper))**2
    values = np.array([0., .1, .2, 1e-100])
    assert sum(Fraction(float(x)) for x in values) <= Fraction(positive_sum(values))


def test_exact_bilinear_jet_and_stress_error():
    with mp.workdps(90):
        p = np.array([[1., .2], [-.3, .7]])
        pz = np.array([[-.8, .1], [.4, -.5]])
        a, b = np.array([[1.], [-.3]]), np.array([[1., .2]])
        az, bz = np.array([[-.8], [.4]]), np.array([[1., -.1]])
        vectors = [np.array([.7, -.2]), np.array([-.4, .8]), np.array([.3, .5]), np.array([-.9, .2])]
        norms = np.array([[row_norms(v[None])[0] for v in vectors]])
        cp, cz = finite_certificate(p, a, b), finite_certificate(pz, az, bz)
        result = propagate(.8, norms, np.array([.25]), cp['target_frobenius_upper'], cz['target_frobenius_upper'],
                           cp['residual_frobenius_upper'], cz['residual_frobenius_upper'])
        def mat(x):
            return mp.matrix([[mp.mpf(float(v)) for v in row] for row in x])
        c0, c1, d0, d1 = [mat(v[None]) for v in vectors]
        z = mp.mpf(.8)
        def jets(matrix, derivative):
            psi = (c0*matrix*d0.T)[0]
            field = mp.sqrt(z)*psi
            grad = mp.sqrt(z)*mp.matrix([(c0*derivative*d0.T)[0]+psi/(2*z), (c1*matrix*d0.T)[0], (c0*matrix*d1.T)[0]])
            return field, grad
        f, g = jets(mat(p), mat(pz))
        ff, gg = jets(mat(a)*mat(b), mat(az)*mat(bz))
        assert abs(f-ff) <= result['field_error_max']
        assert mp.norm(g-gg) <= result['gradient_error_max']
        def stress(field, grad):
            return -mp.sqrt(2)*(grad*grad.T-mp.eye(3)*((grad.T*grad)[0]-mp.mpf(3)*field**2/(4*z*z))/2)
        difference = mp.mpf(.25)*mp.norm(stress(f, g)-stress(ff, gg))
        assert difference <= result['weighted_tensor_frobenius_upper']
        assert mp.sqrt(2)*mp.mpf(.25)*abs(f*f-ff*ff) <= result['weighted_square_absolute_upper']


def test_weighted_bounds_do_not_cancel_and_keep_zero_weights():
    norms = np.ones((2, 4))
    args = (2., 3., .001, .002)
    one = propagate(.8, norms[:1], np.array([.25]), *args)
    two = propagate(.8, norms, np.array([.25, .25]), *args)
    assert two['weighted_tensor_frobenius_upper'] >= 2*one['weighted_tensor_frobenius_upper']
    propagate(.8, norms, np.array([0., .25]), *args)
    with pytest.raises(ValueError, match='nonnegative'):
        propagate(.8, norms, np.array([-.25, .25]), *args)
    with pytest.raises(ValueError, match='depth'):
        stress_error(.4, 1., 1., .1, .1)


def test_actual_coefficient_batch_invariance():
    calc = ExteriorFourierRing(source=2, order=8, cutoff=64., radial_order=12)
    a = coefficient_norms(calc, (.3, .4), batch=1)
    b = coefficient_norms(calc, (.3, .4), batch=7)
    np.testing.assert_array_equal(a, b)
    assert a.shape == (len(calc.weights), 4)
