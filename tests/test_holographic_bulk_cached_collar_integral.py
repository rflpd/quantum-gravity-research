import copy
import json
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cached_collar_integral as driver
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_moment_snapshot import CachedMomentPlane, write_snapshot
from holographic_bulk_source_partition_build import build_partition


def prerequisite_tree(tmp_path):
    dependency = tmp_path/'input.py'
    dependency.write_text('frozen input')
    for _, (name, gates) in driver.PREREQUISITES.items():
        path = tmp_path/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(dict(gates=dict.fromkeys(gates, True) | {'historical_failure': False},
                                        sha256={'input.py': driver.sha256(dependency)})))
    return dependency


def test_prerequisites_preserve_failures_and_validate_hashes(tmp_path):
    dependency = prerequisite_tree(tmp_path)
    evidence, hashes = driver.preflight(tmp_path)
    assert all(not row['gates']['historical_failure'] for row in evidence.values())
    assert hashes['input.py'] == driver.sha256(dependency)
    dependency.write_text('changed input')
    with pytest.raises(ValueError, match='hash mismatch'):
        driver.preflight(tmp_path)


@pytest.mark.parametrize('mode', ['missing_report', 'failed_gate', 'missing_gate', 'missing_hashes'])
def test_prerequisites_fail_closed(tmp_path, mode):
    prerequisite_tree(tmp_path)
    path = tmp_path/driver.PREREQUISITES['momentum'][0]
    if mode == 'missing_report':
        path.unlink()
    else:
        report = json.loads(path.read_text())
        if mode == 'failed_gate':
            report['gates']['order16_to_order24'] = False
        elif mode == 'missing_gate':
            del report['gates']['order24_to_cutoff512']
        else:
            del report['sha256']
        path.write_text(json.dumps(report))
    with pytest.raises((ValueError, FileNotFoundError)):
        driver.preflight(tmp_path)


def test_schedule_and_aggregation():
    jobs = driver.make_jobs()
    assert len(jobs) == 512
    assert len({j['s'] for j in jobs}) == 40
    assert len({j['s'] for j in jobs if j['case'] == 'baseline'}) == 16
    assert len({j['s'] for j in jobs if j['case'] == 'radial'}) == 24
    rows = []
    for job in jobs:
        # Large opposite partition responses expose absolute-value cancellation.
        factor = (10 if job['partition_index'] % 2 else -8)*job['ds']/8
        if job['case'] == 'spatial':
            factor *= 1.01
        values = [dict(hTT_over_G=(np.eye(3)*factor).tolist(), psi_extra_over_G=factor,
                       partition_tensor_absolute_integral=np.sqrt(3)*abs(factor),
                       partition_trace_absolute_integral=abs(factor)) for _ in driver.POINTS]
        rows.append(dict(job=job, partition=dict(index=job['partition_index'], count=8, source_weight=.125), values=values))
    report = driver.aggregate(rows[::-1], jobs, 1.)
    assert report['gates'] == dict(radial=True, spatial=False, partition_mass=True)
    assert report['changes']['spatial']['tensor'] == pytest.approx(.01/1.01)
    value = report['totals']['baseline'][0]
    np.testing.assert_allclose(value['hTT_over_G'], .4*np.eye(3), atol=1e-14)
    assert value['psi_extra_over_G'] == pytest.approx(.4)
    assert value['tensor_absolute_integral_upper_bound'] == pytest.approx(3.6*np.sqrt(3))
    assert 'tensor_absolute_integral' not in value
    with pytest.raises(ValueError, match='duplicate'):
        driver.aggregate(rows+[rows[0]], jobs, 1.)
    with pytest.raises(ValueError, match='Missing'):
        driver.aggregate(rows[1:], jobs, 1.)
    bad = copy.deepcopy(rows)
    bad[0]['partition']['source_weight'] *= 2
    assert not driver.aggregate(bad, jobs, 1.)['gates']['partition_mass']


def test_cached_fresh_small_partition_and_radial_factor(tmp_path):
    config = dict(order=4, cutoff=32., radial_order=12, transition=24)
    s, moment_order = .16, 8
    original = BlasContinuumPlane(source=2, **config)
    snapshot = tmp_path/'moments.npz'
    write_snapshot(snapshot, original, s, moment_order)
    base, _ = build_partition(2, 0, 2, **config)
    cached = CachedMomentPlane(base, snapshot, s, moment_order)
    coords = (np.array([-.2, .3]), np.array([.2, .4]),
              np.array([-.18, .4]), np.array([.3, .5]))
    job = dict(s=s, ds=.07)
    fresh = driver.integrate_plane(base, job, coords, moment_order)
    reused = driver.integrate_plane(cached, job, coords, moment_order)
    assert fresh == reused
    doubled = driver.integrate_plane(cached, dict(s=s, ds=.14), coords, moment_order)
    for a, b in zip(reused, doubled):
        for field in ('hTT_over_G', 'psi_extra_over_G', 'partition_tensor_absolute_integral',
                      'partition_trace_absolute_integral'):
            np.testing.assert_allclose(b[field], 2*np.asarray(a[field]), rtol=1e-15)


def test_external_threads_and_exclusive_checkpoint(tmp_path, monkeypatch):
    for name in driver.THREAD_VARS:
        monkeypatch.setenv(name, '1')
    driver.require_single_threads()
    monkeypatch.setenv('OMP_NUM_THREADS', '2')
    with pytest.raises(ValueError, match='externally'):
        driver.require_single_threads()
    path = tmp_path/'checkpoint.json'
    checksum = driver.write_json(path, {'value': 1})
    driver.validate_hashes(tmp_path, {'checkpoint.json': checksum})
    with pytest.raises(FileExistsError):
        driver.write_json(path, {'value': 2})
    path.write_text('{}')
    with pytest.raises(ValueError, match='hash mismatch'):
        driver.validate_hashes(tmp_path, {'checkpoint.json': checksum})


def test_contraction_normalization(monkeypatch):
    class ConstantPlane:
        def plane(self, s, x, y, moment_order):
            shape = (len(x), len(y))
            return np.ones((3, 3, *shape)), np.zeros(shape), np.full(shape, 3.)

    monkeypatch.setattr(driver, 'contract', lambda point, sources, tensors: tensors*2)
    monkeypatch.setattr(driver, 'green_times_four_pi', lambda *args: 5.)
    coords = (np.array([0.]), np.array([.2]), np.array([0.]), np.array([.3]))
    values = driver.integrate_plane(ConstantPlane(), dict(s=.16, ds=.07), coords)
    for value in values:
        np.testing.assert_allclose(value['hTT_over_G'], np.full((3, 3), 16*np.pi*.16*.07*2*.2*.3))
        assert value['psi_extra_over_G'] == pytest.approx(-5*3*.2*.3*.07/.16**3)
    assert driver.relative_change(0., 0.) is None
    assert driver.relative_change(1., 0.) is None


def test_missing_prerequisite_creates_no_output(tmp_path, monkeypatch):
    def missing():
        raise FileNotFoundError('momentum report pending')
    monkeypatch.setattr(driver, 'preflight', missing)
    out = tmp_path/'output'
    with pytest.raises(FileNotFoundError):
        driver.main(['--output', str(out)])
    assert not out.exists()


def test_dependency_change_after_preflight_is_not_overwritten(tmp_path, monkeypatch):
    monkeypatch.setattr(driver, 'preflight', lambda: ({}, {'scripts/input.py': 'old'}))
    monkeypatch.setattr(driver, 'dependency_hashes', lambda: {'scripts/input.py': 'new'})
    monkeypatch.setattr(driver, 'require_single_threads', lambda: None)
    out = tmp_path/'output'
    with pytest.raises(ValueError, match='changed after preflight'):
        driver.main(['--output', str(out)])
    assert not out.exists()
