from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_factorized_semantics import check_row


def sample():
    row = dict(order=24, mode='factorized-cold', source_mass=.7, radial_normalization=.9,
               rank=64, factors='example.npz', certificates=[{}, {}])
    arrays = {}
    for name in ('P', 'Pz'):
        arrays[name] = np.zeros((336, 432))
        arrays[name+'_left'] = np.zeros((336, 64))
        arrays[name+'_right'] = np.zeros((64, 432))
    return row, dict(source_mass=.7, radial_normalization=.9), arrays


def test_valid_factor_and_dense_metadata():
    row, reference, arrays = sample()
    check_row(row, reference, arrays)
    row.update(mode='dense', rank=None, factors=None, certificates=[])
    check_row(row, reference, None)


@pytest.mark.parametrize('change', ['mass', 'normalization', 'rank', 'order', 'inner', 'dense', 'missing', 'nan'])
def test_semantically_inconsistent_rows_rejected(change):
    row, reference, arrays = sample()
    if change == 'mass':
        row['source_mass'] += .1
    elif change == 'normalization':
        row['radial_normalization'] += .1
    elif change == 'rank':
        row['rank'] = 63
    elif change == 'order':
        row['order'] = 32
    elif change == 'inner':
        arrays['P_left'] = arrays['P_left'][:, :63]
    elif change == 'dense':
        row['mode'] = 'dense'
    elif change == 'missing':
        del arrays['Pz']
    else:
        arrays['P'][0, 0] = np.nan
    with pytest.raises(ValueError):
        check_row(row, reference, arrays)
