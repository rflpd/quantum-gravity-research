from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_geodesic import exterior_nodes
from holographic_bulk_exterior_shells import exterior_shell_nodes


def test_old_ball_geometry_preserved():
    point = (1., .3, .4)
    old = exterior_nodes(point, distance=3., radial_order=4, angular_order=6, azimuth=12)
    new = exterior_shell_nodes(point, (0., 3.), radial_order=4, angular_order=6, azimuth=12)
    for a, b in zip(old, new):
        np.testing.assert_allclose(a, b, rtol=1e-14, atol=1e-14)


def test_shell_additivity_preserves_interior_nodes():
    point = (1., .3, .4)
    edges = (0., .3, .6, 1., 2., 3.)
    full = exterior_shell_nodes(point, edges)
    interior = exterior_shell_nodes(point, edges[:4])
    shell = exterior_shell_nodes(point, edges[3:])
    for all_values, left, right in zip(full, interior, shell):
        np.testing.assert_array_equal(all_values, np.concatenate((left, right)))


def test_full_sphere_shell_volume_and_distance():
    point = (2., .3, .4)
    low, high = .2, .7
    nodes, weights = exterior_shell_nodes(point, (low, high), radial_order=16)
    expected = np.pi*(np.sinh(2*high)-2*high-np.sinh(2*low)+2*low)
    assert np.sum(weights) == pytest.approx(expected, rel=1e-13)
    z, x, y = point
    cosh = 1+((z-nodes[:, 0])**2+(x-nodes[:, 1])**2+(y-nodes[:, 2])**2)/(2*z*nodes[:, 0])
    assert np.all((cosh > np.cosh(low)) & (cosh < np.cosh(high)))


@pytest.mark.parametrize('edges', [(0., 0.), (1., 0.), (-1., 1.), (0., np.inf)])
def test_invalid_shell_rejected(edges):
    with pytest.raises(ValueError):
        exterior_shell_nodes((1., 0., 0.), edges)
