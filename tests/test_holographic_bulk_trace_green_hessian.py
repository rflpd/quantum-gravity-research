import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_trace_green_hessian import hessian_minus_metric
from holographic_bulk_trace_green import green_times_four_pi


def test_hessian_matches_coordinate_finite_differences():
    point = np.array([.6, .3, .4])
    s, bx, by = .2, .1, -.5
    h = 1e-4
    def kernel(p):
        return green_times_four_pi(*p, s, bx, by)
    value = kernel(point)
    gradient = np.zeros(3)
    raw = np.zeros((3, 3))
    basis = np.eye(3)*h
    for a in range(3):
        gradient[a] = (kernel(point+basis[a])-kernel(point-basis[a]))/(2*h)
        raw[a, a] = (kernel(point+basis[a])-2*value+kernel(point-basis[a]))/h**2
        for b in range(a):
            raw[a, b] = raw[b, a] = (kernel(point+basis[a]+basis[b])-kernel(point+basis[a]-basis[b])-
                                    kernel(point-basis[a]+basis[b])+kernel(point-basis[a]-basis[b]))/(4*h*h)
    for a in range(3):
        for b in range(3):
            for c in range(3):
                gamma = -((c == a)*(b == 0)+(c == b)*(a == 0)-(a == b)*(c == 0))/point[0]
                raw[a, b] -= gamma*gradient[c]
        raw[a, a] -= value/point[0]**2
    actual = hessian_minus_metric(*point, s, bx, by)
    np.testing.assert_allclose(actual, raw, rtol=2e-6, atol=2e-8)
    assert abs(np.trace(actual)*point[0]**2) < 1e-13
