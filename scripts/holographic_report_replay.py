"""Strict report replay with a roundoff floor only for cancellation diagnostics."""

import math


DIAGNOSTICS = frozenset(('relative_error', 'component_relative_errors', 'normalized_trace',
                         'source_refinement', 'reflection_error', 'refinements',
                         'target_refinement', 'relative_cutoff_difference',
                         'omit_initial_relative_error'))


def verify(old, new, path=()):
    if isinstance(old, float) and isinstance(new, float):
        floor = 1e-14 if any(key in DIAGNOSTICS for key in path) else 1e-18
        if not math.isclose(old, new, rel_tol=2e-10, abs_tol=floor):
            raise AssertionError(f'Numeric report change at {path}: {old!r} != {new!r}')
        return
    if type(old) is not type(new):
        raise AssertionError(f'Report type change at {path}')
    if isinstance(old, dict):
        if old.keys() != new.keys():
            raise AssertionError(f'Report key change at {path}')
        for key in old:
            verify(old[key], new[key], path+(key,))
    elif isinstance(old, list):
        if len(old) != len(new):
            raise AssertionError(f'Report length change at {path}')
        for index, (a, b) in enumerate(zip(old, new)):
            verify(a, b, path+(index,))
    elif old != new:
        raise AssertionError(f'Report metadata change at {path}')
