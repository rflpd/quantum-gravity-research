import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_geodesic import exterior_nodes


def test_complete_small_ball_volume_and_radial_invariant():
    p = np.array([.8, .3, .4])
    distance = .5
    nodes, weights = exterior_nodes(p, distance=distance, radial_order=12)
    exact = np.pi*np.sinh(2*distance)-2*np.pi*distance
    np.testing.assert_allclose(weights.sum(), exact, rtol=1e-12)
    cosine = 1+np.sum((nodes-p)**2, axis=1)/(2*p[0]*nodes[:, 0])
    assert np.all(cosine > 1) and np.all(cosine < np.cosh(distance))
    expected = 4*np.pi*np.sinh(distance)**3/3
    np.testing.assert_allclose(np.sum(weights*cosine), expected, rtol=1e-12)


def test_exterior_clipped_ball_volume():
    z, radius, distance = .8, .4, 3.
    nodes, weights = exterior_nodes((z, .3, .4), radius=radius, distance=distance, radial_order=24)
    crossing = np.log(z/radius)
    integrand = lambda r: 2*np.pi*np.sinh(r)**2*(1-max(-1., (np.cosh(r)-z/radius)/np.sinh(r)))
    expected = quad(integrand, 0., distance, points=[crossing], epsabs=1e-10)[0]
    np.testing.assert_allclose(weights.sum(), expected, rtol=1e-12)
    assert np.min(nodes[:, 0]) > radius
