from pathlib import Path
from types import SimpleNamespace
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_response as response


class DummySource:
    weight = SimpleNamespace(radius=.4)

    def stress(self, z, x, y):
        return np.diag([1., 2., 3.]), 0.


def test_invariant_measure_raises_both_indices(monkeypatch):
    sources = np.array([[.5, 0., 0.], [2., 1., 0.]])
    volumes = np.array([3., 7.])
    monkeypatch.setattr(response, 'exterior_nodes', lambda *a, **k: (sources, volumes))
    def kernel(point, nodes, tensors):
        np.testing.assert_array_equal(nodes, sources)
        np.testing.assert_array_equal(tensors, [np.diag([1., 2., 3.])]*2)
        return tensors
    monkeypatch.setattr(response, 'contract', kernel)
    result = response.integrate_exterior(DummySource(), (1., 0., 0.))
    expected = 16*np.pi*np.sum(volumes*sources[:, 0]**4)*np.diag([1., 2., 3.])
    np.testing.assert_allclose(result['hTT_over_G'], expected)
    assert result['tensor_absolute_integral'] == pytest.approx(np.linalg.norm(expected))
    assert result['nodes'] == 2


def test_complete_kernel_annihilates_pure_metric_source():
    class MetricSource(DummySource):
        def stress(self, z, x, y):
            return np.eye(3)/z**2, 0.
    result = response.integrate_exterior(MetricSource(), (1., .1, -.2),
                                        distance=.2, radial_order=2,
                                        angular_order=2, azimuth=4)
    assert np.linalg.norm(result['hTT_over_G']) < 1e-10


@pytest.mark.parametrize('kwargs', [dict(distance=float('nan')), dict(distance=0),
                                   dict(radial_order=0), dict(azimuth=2.5)])
def test_invalid_quadrature_rejected(kwargs):
    with pytest.raises(ValueError):
        response.integrate_exterior(DummySource(), (1., 0., 0.), **kwargs)


def test_bad_stress_rejected(monkeypatch):
    class InvalidSource(DummySource):
        def stress(self, *args):
            return np.full((3, 3), np.nan), 0.
    monkeypatch.setattr(response, 'exterior_nodes',
                        lambda *a, **k: (np.array([[.5, 0., 0.]]), np.array([1.])))
    with pytest.raises(ValueError, match='stress'):
        response.integrate_exterior(InvalidSource(), (1., 0., 0.))


def test_invalid_radius_and_point():
    source = DummySource()
    with pytest.raises(ValueError, match='observation'):
        response.integrate_exterior(source, (1., np.nan, 0.))
    source.weight = SimpleNamespace(radius=np.nan)
    with pytest.raises(ValueError, match='radius'):
        response.integrate_exterior(source, (1., 0., 0.))
