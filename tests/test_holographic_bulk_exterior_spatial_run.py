import copy
import json
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_spatial_run import atomic_json, verify_row, read_checkpoint, schedule, compact_compare, digest, sha256
from holographic_bulk_exterior_spatial_preflight import make_jobs
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid
from holographic_bulk_local_blas_audit import strict_difference
import holographic_bulk_exterior_spatial_run as runner


def fixture(tmp_path, spot=False):
    binary = tmp_path/'fake-library'
    binary.write_text('test binary identity, not native code')
    binaries = {str(binary): sha256(binary)}
    job = dict(key='fixture', source=2, nodes=[[.5, 0., 0.], [.5, .1, .1]])
    value = dict(tensor=np.zeros((2, 3, 3)).tolist(), square=[0., 0.], terms=np.zeros((2, 3, 3)).tolist(),
                 radial_normalization=CollarWeight(.04, .4, 36).normalization,
                 source_mass=float(2*np.sum(source_grid(2, 4)[2])))
    row = dict(job=job, input_digest='token', results={o: copy.deepcopy(value) for o in ('24', '32')},
               binary_before=binaries, binary_after_digest=digest(binaries), reference_checks={}, reference_results={})
    if spot:
        for order in ('24', '32'):
            row['reference_results'][order] = {k: value[k] for k in ('tensor', 'square')}
            row['reference_checks'][order] = {k: strict_difference(value[k], value[k], shape)
                                               for k, shape in dict(tensor=(2, 3, 3), square=(2,)).items()}
    return row, job, binaries


def test_atomic_publication_is_immutable(tmp_path):
    path = tmp_path/'checkpoint.json'
    checksum = atomic_json(path, {'a': 1})
    assert checksum == sha256(path)
    with pytest.raises(FileExistsError):
        atomic_json(path, {'a': 2})
    assert json.loads(path.read_text()) == {'a': 1}
    assert list(tmp_path.iterdir()) == [path]


@pytest.mark.parametrize('spot', [False, True])
def test_checkpoint_roundtrip(tmp_path, spot):
    row, job, binaries = fixture(tmp_path, spot)
    path = tmp_path/'checkpoint.json'
    atomic_json(path, dict(payload=row, payload_sha256=digest(row)))
    assert read_checkpoint(path, job, 'token', binaries, spot) == row
    with pytest.raises(ValueError, match='identity'):
        read_checkpoint(path, job, 'wrong-token', binaries, spot)


@pytest.mark.parametrize('change', ['shape', 'nan', 'binary', 'normalization', 'spot', 'reference'])
def test_reject_corrupt_row(tmp_path, change):
    row, job, binaries = fixture(tmp_path, spot=True)
    if change == 'shape':
        row['results']['24']['tensor'] = np.zeros((3, 3)).tolist()
    elif change == 'nan':
        row['results']['24']['square'][0] = float('nan')
    elif change == 'binary':
        row['binary_after_digest'] = 'changed'
    elif change == 'normalization':
        row['results']['24']['source_mass'] *= 2
    elif change == 'spot':
        row['reference_checks'] = {}
    else:
        row['reference_results']['24']['square'] = [1., 1.]
    with pytest.raises(ValueError):
        verify_row(row, job, 'token', binaries, True)


def test_interleaved_schedule_covers_all_crosses():
    jobs = make_jobs()
    ordered = schedule(jobs)
    assert len(ordered) == 2688
    assert {j['key'] for j in jobs} == {j['key'] for j in ordered}
    assert len({(j['case'], j['source'], j['point_index']) for j in ordered[:12]}) == 12
    assert schedule(list(reversed(jobs))) == ordered


def test_cancellation_aware_diagnostic():
    terms = np.zeros((2, 3, 3))
    terms[:, 0, 0] = [10., -9.]
    value = dict(nodes=np.ones((2, 3)), volumes=np.ones(2), point=[.8, .3, .4], arrays={'32': {'terms': terms}})
    lower = copy.deepcopy(value)
    lower['arrays']['32']['terms'][:, 0, 0] += [1., -1.]
    result = compact_compare(lower, value)
    assert result['integrated']['relative'] == 0.
    assert result['absolute_node_change_over_total'] == 2.


def synthetic_aggregate(monkeypatch):
    values = {}
    for case in ('baseline',)+runner.CASES:
        values[case] = {}
        for source in (48, 64):
            for observer in (0, 1):
                values[case][source, observer] = dict(nodes=np.ones((2, 3)), volumes=np.ones(2),
                    point=[.8, .3, .4], arrays={o: {'terms': np.stack([np.eye(3)/2]*2)} for o in ('24', '32')})
    monkeypatch.setattr(runner, 'assemble', lambda rows, jobs: (values[jobs[0]['case']], {}))
    monkeypatch.setattr(runner, 'validate_geometry', lambda *args: None)
    monkeypatch.setattr(runner, 'match_baseline', lambda *args: None)
    jobs = [{'case': c} for c in runner.CASES]
    return values, jobs


def test_aggregate_mixed_and_interaction_denominators(monkeypatch):
    values, jobs = synthetic_aggregate(monkeypatch)
    assert all(runner.aggregate([], jobs, values['baseline'])['gates'].values())
    values['joint6'][64, 0]['arrays']['32']['terms'] *= 1.01
    values['joint6'][48, 0]['arrays']['32']['terms'] *= 1.008
    result = runner.aggregate([], jobs, values['baseline'])
    item = next(v for v in result['interaction'] if v['source'] == 64 and v['observer'] == 0)
    assert item['change']['relative'] == pytest.approx(.01/1.01)
    mixed = next(v for v in result['mixed'] if v['low'] == 'baseline' and v['high'] == 'joint6' and v['observer'] == 0)
    assert mixed['change']['relative'] == pytest.approx(.002/1.01)
    assert not result['gates']['spatial']
    assert not result['gates']['mixed']
    assert not result['gates']['radial_polar_interaction']


def test_aggregate_retains_cancellation_failures(monkeypatch):
    values, jobs = synthetic_aggregate(monkeypatch)
    values['radial6'][48, 0]['arrays']['32']['terms'][:, 0, 0] += [1., -1.]
    result = runner.aggregate([], jobs, values['baseline'])
    assert result['gates']['radial6_source']
    assert result['gates']['radial6_momentum']
    assert not result['gates']['radial6_source_absolute_node']
    assert not result['gates']['radial6_momentum_absolute_node']
