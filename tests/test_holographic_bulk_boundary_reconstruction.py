import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_boundary_reconstruction import metric_split, reconstruct, source_transform


def test_generic_metric_and_response_recovery():
    rng = np.random.default_rng(141026)
    for _ in range(100):
        q = rng.normal(size=2)
        a = rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2))
        h = (a+a.T)/2
        sigma, v = metric_split(h, q)
        np.testing.assert_allclose(2*sigma*np.eye(2)+1j*(np.outer(q, v)+np.outer(v, q)), h, atol=1e-13)
        f = 1j*q@h
        np.testing.assert_allclose(reconstruct(np.trace(h), f, q), h, atol=1e-13)


def test_fourier_reality_and_missing_zero_mode():
    q = np.array([.7, -.4])
    trace, f = .8+.3j, np.array([.2-.1j, -.6+.2j])
    np.testing.assert_allclose(reconstruct(trace.conjugate(), f.conjugate(), -q),
                               reconstruct(trace, f, q).conjugate())
    with pytest.raises(ValueError):
        reconstruct(1, [0, 0], [0, 0])


def test_trace_alone_leaves_longitudinal_freedom():
    q = np.array([0., 1.])
    first = reconstruct(1., [0., 0.], q)
    second = reconstruct(1., [1j, 2j], q)
    assert np.trace(first) == pytest.approx(np.trace(second))
    assert not np.allclose(first, second)


def test_actual_source_phase_and_refinement():
    mass = source_transform(48, [0., 0.])
    for q in ([.5, 0.], [1., .7], [2., 1.], [4., 2.]):
        actual = source_transform(48, q)
        assert abs(actual) <= mass.real
        assert abs(actual-source_transform(32, q)) < 1e-3*mass.real
        np.testing.assert_allclose(source_transform(48, -np.array(q)), actual.conjugate(), atol=1e-15)
    assert abs(source_transform(48, [4., 0.])-mass) > .01*mass.real
