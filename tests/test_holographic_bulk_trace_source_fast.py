import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_trace_source_fast import TraceSource


def test_separable_trace_source_matches_full_tensor():
    calc = TraceSource(source=3, size=33, length=8., radial_order=24)
    for z in (.03, .16, .28):
        tensor, scalar = calc.preparation_tensor(z, order=12)
        fast_scalar, fast_preparation = calc.traces(z, order=12)
        np.testing.assert_allclose(fast_scalar, scalar, atol=2e-14, rtol=1e-11)
        np.testing.assert_allclose(fast_preparation, z*z*tensor[0], atol=2e-14, rtol=1e-11)
