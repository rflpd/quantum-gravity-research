"""Refine three remaining observer-budget contributors, preserving old failures."""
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
    observer = Path('data/derived/direct-wave-observer-reconstruction-v1')
    parent = Path('data/derived/direct-wave-positive-observer-refinement-v1')
    original = json.loads((observer/'report.json').read_text())
    prior = json.loads((parent/'summary.json').read_text())
    for path,value in original['hashes'].items():
        assert digest(Path(path)) == value
    assert digest(parent/'responses.npz') == prior['arrays_sha256']
    with np.load(observer/'responses.npz') as data:
        original_arrays = {key:data[key] for key in data.files}
    with np.load(parent/'responses.npz') as data:
        previous_arrays = {key:data[key] for key in data.files}
    with np.load(observer/'spectra.npz') as data:
        old_spectra = {key:data[key] for key in data.files}
    out = Path('data/derived/direct-wave-observer-budget-refinement-v1')
    out.mkdir(exist_ok=False)
    paths = list(Path('scripts').glob('direct_wave_*.py'))
    paths += [observer/'report.json',observer/'responses.npz',observer/'spectra.npz',
              parent/'summary.json',parent/'responses.npz',
              Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')]
    hashes = {str(path):digest(path) for path in paths}
    bands = dict(positive_high=(.9,1.3),negative_outer=(-2.,-1.65),negative_inner=(-1.65,-1.3))
    jobs, rows = [], []
    nodes,weights = roots_legendre(96)
    for name,(left,right) in bands.items():
        folder = out/name
        folder.mkdir()
        jobs.extend((name,folder,96,index,float((left+right)/2+(right-left)*x/2),
                     float((right-left)*w/2)) for index,(x,w) in enumerate(zip(nodes,weights)))
    with ThreadPoolExecutor(max_workers=16) as pool:
        pending = {pool.submit(case,folder,order,index,omega,weight):name
                   for name,folder,order,index,omega,weight in jobs}
        for future in as_completed(pending):
            row = {**future.result(),'band_name':pending[future]}
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=rows,hashes=hashes,
                batch_terminal=len(rows)==288,workers=16,bands=bands),indent=2)+'\n')
            if len(rows)%16==0 or row['status']!='complete':
                print(json.dumps(dict(completed=len(rows),total=288,status=row['status'])),flush=True)
    assert len(rows)==288 and all(r['status']=='complete' for r in rows)
    spectra = {}
    for name in bands:
        group = sorted([r for r in rows if r['band_name']==name],key=lambda r:r['omega'])
        s0 = []
        for row in group:
            path = out/name/f"angular_96_{row['index']}.json"
            assert digest(path)==row['angular_sha256']
            s0.append(json.loads(path.read_text())['values']['s0'])
            for run in row['rows']:
                assert digest(Path(run['arrays']))==run['arrays_sha256']
        spectra[name] = dict(omega=np.array([r['omega'] for r in group]),
            weights=np.array([r['weight'] for r in group]),s0=np.array(s0),
            z=np.array([[complex(*v) for v in r['rows'][1]['totals']] for r in group]),
            zlow=np.array([[complex(*v) for v in r['rows'][0]['totals']] for r in group]))
    time = previous_arrays['time']
    arrays, modes = dict(time=time), []
    for mode_index,mode_prior in enumerate(prior['modes']):
        mode = mode_prior['mode']
        assert original['modes'][mode_index]['mode']==mode
        def factor(data):
            result = np.ones(len(data['omega']))
            if mode!='raw':
                result *= data['s0']/np.sqrt(2*np.pi)
            if mode=='equatorial_gaussian':
                result *= np.exp(-(data['omega']/2)**2)
            return result
        def response(data):
            return inverse(data['omega'],data['weights'],data['z'],factor(data),time)
        estimates = {}
        total = previous_arrays[mode].copy()
        for name,fine in spectra.items():
            old = {key:old_spectra[f'{name}_{key}'] for key in ('omega','weights','z','s0')}
            high,low = response(fine),response(old)
            total += high-low
            env = np.sum(abs(fine['weights']*factor(fine))[:,None]*abs(fine['z']-fine['zlow']),axis=0)
            estimates[name] = high,low,env
            arrays[f'{mode}_{name}_96'],arrays[f'{mode}_{name}_64'] = high,low
        arrays[mode] = total
        intervals = []
        for index,old_interval in enumerate(mode_prior['intervals']):
            left,right = old_interval['interval']
            original_interval = original['modes'][mode_index]['intervals'][index]
            assert original_interval['interval']==[left,right]
            mask = (time>=left)&(time<=right)
            def norm(value):
                return np.sqrt(simpson(abs(value[:,mask])**2,x=time[mask],axis=1))
            denominator = norm(total)
            # Carry unchanged bands in absolute units before renormalizing.
            unchanged = sum(np.array(v['frequency_change'])+np.array(v['source_change_envelope'])
                            for name,v in original_interval['bands'].items()
                            if name not in bands and name!='positive_main')
            unchanged *= norm(original_arrays[mode])/denominator
            scale = norm(previous_arrays[mode])/denominator
            main = (np.array(old_interval['split96_vs_global128'])+
                    np.array(old_interval['source_change_envelope']))*scale
            uniform_main = (np.maximum(old_interval['split96_vs_global128'],old_interval['split96_vs_uniform'])+
                            np.array(old_interval['source_change_envelope']))*scale
            refinement,details = np.zeros(3),{}
            for name,(high,low,env) in estimates.items():
                freq = norm(high-low)/denominator
                src = np.sqrt(right-left)*env/denominator
                refinement += freq+src
                details[name] = dict(frequency_change=freq.tolist(),source_change_envelope=src.tolist())
            updated,conservative = unchanged+main+refinement,unchanged+uniform_main+refinement
            intervals.append(dict(interval=[left,right],refined_bands=details,
                updated_total_budget=updated.tolist(),retaining_uniform_budget=conservative.tolist(),
                impact_gate_pass=bool(np.all(updated<.001)),
                including_uniform_gate_pass=bool(np.all(conservative<.001)),
                total_waveform_change=(norm(total-previous_arrays[mode])/denominator).tolist()))
        modes.append(dict(mode=mode,intervals=intervals))
    np.savez(out/'responses.npz',**arrays)
    np.savez(out/'spectra.npz',**{f'{name}_{key}':value for name,data in spectra.items() for key,value in data.items()})
    summary = dict(modes=modes,verified_source_arrays=576,verified_angular_inputs=288,
        strict_source_failures=sum(max(r['sampling_relative'])>1e-8 for r in rows),
        max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        impact_threshold=.001,execution_complete=True,
        arrays_sha256=digest(out/'responses.npz'),spectra_sha256=digest(out/'spectra.npz'),
        scope='Finite-band numerical resolution indicators, not true-error bounds or independent physics validation; '
              'prior coarse-grid failures and strict relative source failures remain recorded.')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
