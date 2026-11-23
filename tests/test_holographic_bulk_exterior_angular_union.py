import copy
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_angular_union import combine, evaluate


def ring(count, offset):
    phi = 2*np.pi*(np.arange(count)+offset)/count
    nodes = np.column_stack((np.full(count, .5), .3+2*np.cos(phi), .4+2*np.sin(phi)))
    volumes = np.full(count, 2*np.pi/count)
    field = np.cos(16*phi)
    tensor = field[:, None, None]*np.eye(3)
    return dict(point=[1., .3, .4], nodes=nodes, volumes=volumes,
                arrays={str(o): dict(tensor=tensor, square=field, terms=volumes[:, None, None]*tensor) for o in (24, 32)})


def test_interleaved_counts_weights_and_harmonic():
    a, b, c = ring(8, .5), ring(8, 1.), ring(16, .5)
    before = copy.deepcopy(a)
    coarse = combine([a, b], [.5, .5], 16)
    fine = combine([a, b, c], [.25, .25, .5], 32)
    assert len(fine['nodes']) == 32
    assert np.sum(fine['volumes']) == pytest.approx(2*np.pi)
    assert coarse['arrays']['32']['terms'].sum(axis=0)[0, 0] == pytest.approx(2*np.pi)
    assert fine['arrays']['32']['terms'].sum(axis=0)[0, 0] == pytest.approx(0., abs=1e-13)
    assert np.array_equal(a['arrays']['32']['tensor'], before['arrays']['32']['tensor'])
    assert np.array_equal(fine['arrays']['32']['tensor'][:8], a['arrays']['32']['tensor'])


@pytest.mark.parametrize('kind', ['duplicate', 'wrong_weight', 'wrong_phase', 'observer'])
def test_bad_union_rejected(kind):
    a, b, c = ring(8, .5), ring(8, 1.), ring(16, .5)
    if kind == 'duplicate': b = a
    elif kind == 'wrong_weight': b['volumes'][0] *= 2
    elif kind == 'wrong_phase': c['nodes'][0][1] += .1
    else: b['point'] = [1., 0., 0.]
    with pytest.raises(ValueError): combine([a, b, c], [.25, .25, .5], 32)


def constant_rules():
    rules = []
    for count, offset in ((8, .5), (8, 1.), (16, .5)):
        values = {}
        for source in (48, 64):
            for observer in (0, 1):
                v = ring(count, offset)
                for a in v['arrays'].values():
                    a['tensor'] = np.tile(np.eye(3), (count, 1, 1))
                    a['terms'] = v['volumes'][:, None, None]*a['tensor']
                    a['square'] = np.ones(count)
                values[source, observer] = v
        rules.append(values)
    return rules


def test_union_report_gates_and_formula():
    a, b, c = constant_rules()
    result = evaluate(a, b, c)
    assert all(result['gates'].values())
    assert np.allclose(result['totals']['64-0']['aligned32'], 2*np.pi*np.eye(3))


@pytest.mark.parametrize('which', ['source', 'momentum'])
def test_union_cancellation_reaches_gate(which):
    a, b, c = constant_rules()
    for observer in (0, 1):
        for order in (('24', '32') if which == 'source' else ('24',)):
            a[64, observer]['arrays'][order]['terms'][0, 0, 0] += 1
            a[64, observer]['arrays'][order]['terms'][1, 0, 0] -= 1
    result = evaluate(a, b, c)
    assert result['gates'][which+'_integrated']
    assert not result['gates'][which+'_absolute_node_sum']
