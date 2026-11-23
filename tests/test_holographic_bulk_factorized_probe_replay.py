from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_factorized_probe_replay import check_coverage


def schedule():
    qualified = [(f'joint6-s{s}-{o}-00-00', q, 'qualification-cold')
                 for s in (48, 64) for q in (24, 32) for o in (0, 1)]
    timed = [(r, mode, 'joint6-s64-1-00-00', 32) for r in range(3)
             for mode in ('dense', 'factorized-cold', 'factorized-warm')]
    return qualified, timed


def test_complete_schedule_in_any_order():
    qualified, timed = schedule()
    check_coverage(qualified[::-1], timed[::-1])


@pytest.mark.parametrize('change', ['missing', 'duplicate', 'wrong_observer', 'wrong_order'])
def test_incomplete_or_changed_schedule_rejected(change):
    qualified, timed = schedule()
    if change == 'missing':
        timed.pop()
    elif change == 'duplicate':
        timed[-1] = timed[0]
    elif change == 'wrong_observer':
        qualified[0] = ('joint6-s48-2-00-00', 24, 'qualification-cold')
    else:
        timed[0] = (0, 'dense', 'joint6-s64-1-00-00', 24)
    with pytest.raises(ValueError, match='coverage'):
        check_coverage(qualified, timed)
