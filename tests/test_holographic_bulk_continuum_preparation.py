import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_preparation import ContinuumPreparation


def test_exact_source_gradient_and_gap():
    calc = ContinuumPreparation(source=2)
    for x, y in ((.3, .18), (.3, -.18), (.3, 0.)):
        f, grad = calc.source(x, y)
        h = 1e-6
        dx = (calc.source(x+h, y)[0]-calc.source(x-h, y)[0])/(2*h)
        dy = (calc.source(x, y+h)[0]-calc.source(x, y-h)[0])/(2*h)
        np.testing.assert_allclose(grad, np.stack((dx, dy)), atol=1e-8, rtol=1e-6)
        if y == 0:
            assert np.all(f == 0) and np.all(grad == 0)


def test_preparation_outside_support_and_reflection():
    calc = ContinuumPreparation(source=2, cutoff=256.)
    a, ca = calc.preparation(.16, .3, .4)
    b, cb = calc.preparation(.16, .3, -.4)
    reflection = np.diag([1., 1., -1.])
    np.testing.assert_allclose(b, reflection@a@reflection, atol=1e-12, rtol=1e-10)
    np.testing.assert_allclose(cb, ca, rtol=1e-10)
    gap, cg = calc.preparation(.16, .3, 0.)
    assert np.all(gap == 0) and cg == 0
    endpoint, ce = calc.preparation(.4, .3, .4)
    assert np.all(endpoint == 0) and ce == 0
