"""New split-panel positive spectrum, compared after observer weighting."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import roots_legendre

from direct_wave_negative_split import digest
from direct_wave_observer_reconstruction import inverse
from direct_wave_offgrid_band import case


def main():
    parent = Path('data/derived/direct-wave-observer-reconstruction-v1')
    previous = json.loads((parent/'report.json').read_text())
    for path, value in previous['hashes'].items():
        assert digest(Path(path)) == value
    with np.load(parent/'responses.npz') as data:
        old_arrays = {key: data[key] for key in data.files}
    with np.load(parent/'spectra.npz') as data:
        old = {key: data[f'positive_main_{key}'] for key in ('omega','weights','z','zlow','s0')}
    uniform_path = Path('data/derived/direct-wave-band-intervals-l4/spectrum.npz')
    with np.load(uniform_path) as data:
        uw, uz = data['omega'], data['raw_coefficients']
    angular = json.loads((parent/'uniform_angular.json').read_text())
    assert np.array_equal(uw, [r['omega'] for r in angular])
    weights = np.ones(len(uw)); weights[1:-1:2] = 4; weights[2:-1:2] = 2
    weights *= (uw[1]-uw[0])/3
    uniform = dict(omega=uw, weights=weights, z=uz, s0=np.array([r['s0'] for r in angular]))
    out = Path('data/derived/direct-wave-positive-observer-refinement-v1')
    out.mkdir(exist_ok=False)
    paths = list(Path('scripts').glob('direct_wave_*.py'))
    paths += [parent/'report.json', parent/'responses.npz', parent/'spectra.npz',
              parent/'uniform_angular.json', uniform_path,
              Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')]
    hashes = {str(path): digest(path) for path in paths}
    jobs, rows = [], []
    panels = [(.1, .5), (.5, .9)]
    nodes, ws = roots_legendre(96)
    for panel, (left, right) in enumerate(panels):
        folder = out/f'panel_{panel}'
        folder.mkdir()
        jobs.extend((panel, folder, 96, index, float((left+right)/2+(right-left)*x/2),
                     float((right-left)*w/2)) for index, (x,w) in enumerate(zip(nodes,ws)))
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures = {pool.submit(case, folder, order, index, omega, weight): panel
                   for panel,folder,order,index,omega,weight in jobs}
        for future in as_completed(futures):
            row = {**future.result(), 'panel': futures[future]}
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=rows, hashes=hashes,
                batch_terminal=len(rows)==192, workers=16, panels=panels), indent=2)+'\n')
            if len(rows)%16 == 0 or row['status'] != 'complete':
                print(json.dumps(dict(completed=len(rows), total=192, status=row['status'])), flush=True)
    assert len(rows)==192 and all(r['status']=='complete' for r in rows)
    rows.sort(key=lambda r:r['omega'])
    s0 = []
    for row in rows:
        path = out/f"panel_{row['panel']}"/f"angular_96_{row['index']}.json"
        assert digest(path)==row['angular_sha256']
        s0.append(json.loads(path.read_text())['values']['s0'])
        for run in row['rows']:
            assert digest(Path(run['arrays']))==run['arrays_sha256']
    fine = dict(omega=np.array([r['omega'] for r in rows]),
        weights=np.array([r['weight'] for r in rows]), s0=np.array(s0),
        z=np.array([[complex(*v) for v in r['rows'][1]['totals']] for r in rows]),
        zlow=np.array([[complex(*v) for v in r['rows'][0]['totals']] for r in rows]))
    assert abs(sum(fine['weights'])-.8)<1e-12
    time = old_arrays['time']
    arrays, modes = dict(time=time), []
    for previous_mode in previous['modes']:
        mode = previous_mode['mode']
        def factor(data):
            f = np.ones(len(data['omega']))
            if mode != 'raw':
                f *= data['s0']/np.sqrt(2*np.pi)
            if mode == 'equatorial_gaussian':
                f *= np.exp(-(data['omega']/2)**2)
            return f
        def response(data):
            return inverse(data['omega'],data['weights'],data['z'],factor(data),time)
        new_band, old_band, uniform_band = map(response, (fine,old,uniform))
        total = old_arrays[mode]-old_band+new_band
        arrays[mode] = total
        arrays[mode+'_new_band'] = new_band
        arrays[mode+'_global128_band'] = old_band
        arrays[mode+'_uniform_band'] = uniform_band
        env = np.sum(abs(fine['weights']*factor(fine))[:,None]*abs(fine['z']-fine['zlow']),axis=0)
        intervals = []
        for old_interval in previous_mode['intervals']:
            left,right = old_interval['interval']
            mask = (time>=left)&(time<=right)
            def norm(value):
                return np.sqrt(simpson(abs(value[:,mask])**2,x=time[mask],axis=1))
            denom = norm(total)
            cross = norm(new_band-old_band)/denom
            uniform_difference = norm(new_band-uniform_band)/denom
            src = np.sqrt(right-left)*env/denom
            remaining = sum(np.array(v['frequency_change'])+np.array(v['source_change_envelope'])
                            for k,v in old_interval['bands'].items() if k!='positive_main')
            remaining *= norm(old_arrays[mode])/denom
            aggregate = remaining+cross+src
            conservative = remaining+np.maximum(cross,uniform_difference)+src
            intervals.append(dict(interval=[left,right], split96_vs_global128=cross.tolist(),
                split96_vs_uniform=uniform_difference.tolist(), source_change_envelope=src.tolist(),
                remaining_band_budget=remaining.tolist(), updated_total_budget=aggregate.tolist(),
                retaining_uniform_comparison_budget=conservative.tolist(),
                impact_gate_pass=bool(np.all(aggregate<.001)),
                including_uniform_gate_pass=bool(np.all(conservative<.001))))
        modes.append(dict(mode=mode, intervals=intervals))
    np.savez(out/'responses.npz',**arrays)
    np.savez(out/'spectrum.npz',**fine)
    summary = dict(modes=modes, verified_source_arrays=384, verified_angular_inputs=192,
        strict_source_failures=sum(max(r['sampling_relative'])>1e-8 for r in rows),
        max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        impact_threshold=.001, execution_complete=True,
        arrays_sha256=digest(out/'responses.npz'), spectrum_sha256=digest(out/'spectrum.npz'),
        scope='Alternative frequency grids with shared physical implementation. '
              'Uniform discrepancy retained; no true-error bound or independent physical validation.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
