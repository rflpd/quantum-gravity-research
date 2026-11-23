import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import j0

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_exterior import ContinuumExterior, cap_quadrature
from holographic_bulk_heat_preparation import cap_filter, GAP
from holographic_bulk_heat_realspace import unsmoothed_jet
from holographic_bulk_regulated_quantum_ward import NORMAL, cross_kernel
from holographic_bulk_collar_smear_transport import CollarWeight


def test_cap_quadrature_against_adaptive_integral():
    by = np.array([-GAP, -1., GAP])
    signs = np.array([-1, -1, 1])
    _, measure = cap_quadrature(by, signs, order=32)
    for i, (b, sign) in enumerate(zip(by, signs)):
        edges = sorted(set([-10., 10.]+[float(np.clip((sign*g-b)/.16, -10, 10)) for g in (GAP/2, GAP)]))
        expected = sum(quad(lambda u: np.exp(-u*u/2)/np.sqrt(2*np.pi)*cap_filter(b+.16*u, int(sign)), lo, hi,
                            epsabs=1e-12)[0] for lo, hi in zip(edges[:-1], edges[1:]))
        np.testing.assert_allclose(np.sum(measure[i]), expected, atol=1e-8, rtol=1e-8)
    _, uncut_mass = cap_quadrature(np.array([-4.]), np.array([-1]), order=16)
    np.testing.assert_allclose(np.sum(uncut_mass), 1., atol=1e-12, rtol=0)


def test_exterior_image_kernel_matches_continuous_fourier_transform():
    weight = CollarWeight(.04, .4, 32)
    z, rho = .9, .3
    rw = weight.measure*weight.base(weight.z)[0]
    def momentum(p):
        return NORMAL*np.sum(rw*(np.exp(-p*(z-weight.z))+np.exp(-p*(z+weight.z)))/2)
    for p in (0., .7, 3., 20.):
        np.testing.assert_allclose(momentum(p), cross_kernel(z, np.array([p]), weight)[0][0], rtol=1e-12)
    fourier = quad(lambda p: p*j0(p*rho)*momentum(p)/(2*np.pi), 0, 120, epsabs=1e-11)[0]*np.sqrt(z)
    position = sum(w*(unsmoothed_jet(z, rho, 0., r)[0]+unsmoothed_jet(z, rho, 0., -r)[0])/2
                   for r, w in zip(weight.z, rw))
    np.testing.assert_allclose(position, fourier, rtol=1e-9, atol=1e-11)


def test_observation_derivatives_of_actual_legs():
    calc = ContinuumExterior(source=2, xorder=6, yorder=12, radial_order=8)
    point = np.array([.9, .2, .3])
    _, gradient = calc.legs(*point)
    step = 1e-5
    for a in range(3):
        delta = np.eye(3)[a]*step
        measured = (calc.legs(*(point+delta))[0]-calc.legs(*(point-delta))[0])/(2*step)
        np.testing.assert_allclose(measured, gradient[a], rtol=2e-6, atol=1e-10)
