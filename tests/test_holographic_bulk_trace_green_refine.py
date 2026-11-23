import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_trace_green_refine import aligned_length, relative_change


def test_enlarged_boxes_retain_identical_interior_nodes():
    reference = np.arange(257)*10/257-5
    for n in (515, 771):
        length = aligned_length(n)
        extended = np.arange(n)*length/n-length/2
        offset = (n-257)//2
        np.testing.assert_allclose(extended[offset:offset+257], reference, atol=4e-15, rtol=0)


def test_component_refinement_does_not_hide_cancellation():
    first = dict(scalar=[1.], preparation=[-1.], total=[0.])
    second = dict(scalar=[2.], preparation=[-2.], total=[0.])
    assert relative_change(first, second) == .5
