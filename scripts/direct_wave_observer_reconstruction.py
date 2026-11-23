"""Equatorial single-mode curvature reconstruction and weighted error checks."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson

from direct_wave_negative_split import digest


def inverse(omega, weights, z, factor, time):
    return np.einsum('i,ij,ik->jk', weights*factor, z,
                     np.exp(-1j*omega[:, None]*time), optimize=True)


def main():
    from direct_wave_angular_gate import solve
    out = Path('data/derived/direct-wave-observer-reconstruction-v1')
    out.mkdir(exist_ok=False)
    root = Path('data/derived')
    hashes, reports, verified = {}, {}, set()

    def select(name, **filters):
        path = root/f'direct-wave-{name}-v1/report.json'
        if name not in reports:
            report = json.loads(path.read_text())
            assert report['batch_terminal']
            reports[name] = report
            hashes[str(path)] = digest(path)
        rows = [r for r in reports[name]['rows']
                if all(r.get(k) == v for k, v in filters.items())]
        assert rows and all(r['status'] == 'complete' for r in rows)
        rows.sort(key=lambda r: r['omega'])
        s0 = []
        for row in rows:
            folder = Path(row['rows'][0]['arrays']).parent
            angular = folder/f"angular_{row['order']}_{row['index']}.json"
            assert digest(angular) == row['angular_sha256']
            verified.add(str(angular))
            s0.append(json.loads(angular.read_text())['values']['s0'])
            for run in row['rows']:
                path = Path(run['arrays'])
                if str(path) not in verified:
                    assert digest(path) == run['arrays_sha256']
                    verified.add(str(path))
        return dict(omega=np.array([r['omega'] for r in rows]),
            weights=np.array([r['weight'] for r in rows]), s0=np.array(s0),
            z=np.array([[complex(*v) for v in r['rows'][1]['totals']] for r in rows]),
            zlow=np.array([[complex(*v) for v in r['rows'][0]['totals']] for r in rows]),
            failures=sum(max(r['sampling_relative']) > 1e-8 for r in rows))

    bands = {}
    for panel in range(2):
        bands[f'negative_mid_{panel}'] = (
            select('negative-split-refinement', order=96, panel=panel),
            select('negative-split', order=64, panel=panel))
    for name in ('negative_outer', 'negative_inner', 'positive_outer'):
        bands[name] = tuple(select('finite-band-completion', order=order, band_name=name)
                            for order in (64, 32))
    for name, orders in (('lower', (32, 16)), ('upper', (64, 32))):
        bands[f'positive_{name}'] = tuple(select('outer-bands', order=order, band_name=name)
                                         for order in orders)
    bands['negative_low'] = tuple(select('negative-band', order=order) for order in (64, 32))
    bands['positive_high'] = tuple(select('high-band', order=order) for order in (64, 32))
    for sign in (-1, 1):
        bands[f'central_{sign}'] = tuple(select('central-gap', exclusion=0., sign=sign, order=order)
                                        for order in (16, 8))

    uniform_path = root/'direct-wave-band-intervals-l4/spectrum.npz'
    uniform_report = uniform_path.with_name('report.json')
    assert digest(uniform_path) == json.loads(uniform_report.read_text())['spectrum_sha256']
    hashes[str(uniform_path)], hashes[str(uniform_report)] = digest(uniform_path), digest(uniform_report)
    with np.load(uniform_path) as data:
        w, z = data['omega'], data['raw_coefficients']
    angular_rows = []
    for omega in w:
        low, high = solve(.7*omega, 18), solve(.7*omega, 24)
        error = max(abs(low[k]-high[k]) for k in ('A', 'lam', 's0', 's1'))
        assert error < 1e-11
        angular_rows.append(dict(omega=float(omega), s0=high['s0'], cutoff_error=error))
    weights = np.ones(len(w)); weights[1:-1:2] = 4; weights[2:-1:2] = 2
    assert np.allclose(np.diff(w), w[1]-w[0], rtol=0, atol=1e-14)
    weights *= (w[1]-w[0])/3
    uniform = dict(omega=w, weights=weights, z=z,
                   s0=np.array([r['s0'] for r in angular_rows]))
    bands['positive_main'] = select('offgrid-time-refinement', order=128), uniform
    angular_path = out/'uniform_angular.json'
    angular_path.write_text(json.dumps(angular_rows, indent=2)+'\n')
    hashes[str(angular_path)] = digest(angular_path)
    time = np.linspace(0, 400, 1601)
    modes = ('raw', 'equatorial', 'equatorial_gaussian')
    arrays, summaries, spectra = dict(time=time), [], {}
    fine_w = np.concatenate([fine['omega'] for fine, _ in bands.values()])
    fine_weights = np.concatenate([fine['weights'] for fine, _ in bands.values()])
    assert np.all(fine_weights > 0) and abs(sum(fine_weights)-4) < 1e-12
    assert np.all(fine_w != 0) and len(np.unique(fine_w)) == len(fine_w)
    for name, (fine, _) in bands.items():
        for key in ('omega', 'weights', 's0', 'z', 'zlow'):
            spectra[f'{name}_{key}'] = fine[key]
    for mode in modes:
        estimates = {}
        for name, (fine, alternate) in bands.items():
            def factor(data):
                result = np.ones(len(data['omega']))
                if mode != 'raw':
                    result *= data['s0']/np.sqrt(2*np.pi)
                if mode == 'equatorial_gaussian':
                    result *= np.exp(-(data['omega']/2)**2)
                return result
            def transform(data):
                return inverse(data['omega'], data['weights'], data['z'], factor(data), time)
            high, low = transform(fine), transform(alternate)
            env = np.sum(abs(fine['weights']*factor(fine))[:, None]
                         * abs(fine['z']-fine['zlow']), axis=0)
            estimates[name] = high, low, env
        total = sum(value[0] for value in estimates.values())
        arrays[mode] = total
        intervals = []
        for left, right in ((100, 200), (240, 280), (280, 320), (320, 400), (0, 400)):
            mask = (time >= left) & (time <= right)
            def norm(value):
                return np.sqrt(simpson(abs(value[:, mask])**2, x=time[mask], axis=1))
            denominator = norm(total)
            details, aggregate = {}, np.zeros(3)
            for name, (high, low, env) in estimates.items():
                freq = norm(high-low)/denominator
                src = np.sqrt(right-left)*env/denominator
                aggregate += freq+src
                details[name] = dict(frequency_change=freq.tolist(), source_change_envelope=src.tolist())
            intervals.append(dict(interval=[left, right], bands=details,
                summed_resolution_change=aggregate.tolist(), impact_gate_pass=bool(np.all(aggregate < .001)),
                startup_difference_over_baseline=[float(norm(total-total[1:2])[j]/denominator[1])
                                                   for j in (0, 2)]))
        summaries.append(dict(mode=mode, intervals=intervals,
                              sampled_peak_times=time[np.argmax(abs(total), axis=1)].tolist()))
    parent = root/'direct-wave-finite-band-completion-v1'
    reference = parent/'responses.npz'
    assert digest(reference) == json.loads((parent/'summary.json').read_text())['arrays_sha256']
    hashes[str(reference)] = digest(reference)
    with np.load(reference) as data:
        assert np.array_equal(time, data['time'])
        raw_error = float(np.max(abs(arrays['raw']-data['total']))/np.max(abs(data['total'])))
    assert raw_error < 1e-12
    np.savez(out/'responses.npz', **arrays)
    np.savez(out/'spectra.npz', **spectra)
    for path in (Path(__file__), Path('scripts/direct_wave_angular_gate.py'),
                 Path('scripts/direct_wave_negative_split.py'), out/'responses.npz', out/'spectra.npz'):
        hashes[str(path)] = digest(path)
    report = dict(modes=summaries, hashes=hashes, verified_input_files=len(verified),
        fine_frequency_count=len(fine_w), fine_strict_source_failures=sum(f['failures'] for f, _ in bands.values()),
        raw_reconstruction_max_relative_error=raw_error, impact_threshold=.001,
        observer=dict(theta='pi/2', phi=0, angular_factor='s0/sqrt(2*pi)', l=2, m=2),
        scope='Single spheroidal mode curvature contribution on finite [-2,2]; '
              'not strain, all-mode waveform, true-error bound or independent physical validation.')
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('modes', 'hashes')}))
    for mode in summaries:
        print(json.dumps(dict(mode=mode['mode'], peak=mode['sampled_peak_times'],
            intervals=[{k:v for k,v in row.items() if k != 'bands'} for row in mode['intervals']])))


if __name__ == '__main__':
    main()
