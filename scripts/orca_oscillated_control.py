"""Run pinned Julia grids and fold nominal response; no nuisance fit."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
import uproot
from orca_rate_control import HondaFlux


def main():
    refine = '--refine' in sys.argv
    configs = [(200,8),(200,16),(400,16)] if refine else [(100,4),(100,8),(200,8)]
    out = Path('data/derived/orca-oscillated-control-v3' if refine else 'data/derived/orca-oscillated-control-v2')
    out.mkdir(exist_ok=False)
    raw = Path('data/raw/orca-release-v1')
    for row in json.loads((raw / 'receipts.json').read_text())['sources']:
        assert hashlib.sha256((raw / row['name']).read_bytes()).hexdigest() == row['sha256']
    source = Path('data/raw/orca-propagation-sources-v1')
    for row in json.loads((source / 'receipts.json').read_text())['sources']:
        assert hashlib.sha256((source / row['path']).read_bytes()).hexdigest() == row['sha256']
    with uproot.open(raw / 'ORCA6_433kt-y_opendata_v0.5.root') as f:
        energy_edges = f['E_true_axis'].edges()
        ct = f['Ct_true_axis'].edges()
        a = f['binned_nu_response'].arrays(library='np')
        mu = f['binned_muon'].arrays(library='np')
    np.savetxt(out / 'energy_edges.csv', energy_edges, delimiter=',')
    np.savetxt(out / 'cosines.csv', (ct[:-1]+ct[1:])/2, delimiter=',')
    env = dict(os.environ, JULIA_DEPOT_PATH=str(Path('.local-tools/orca-depot-v1').resolve()),
               JULIA_NUM_THREADS='32', OPENBLAS_NUM_THREADS='1')
    command = ['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia', '--startup-file=no',
               '--project=.local-tools/orca-env-v1', 'scripts/orca_probability_grid.jl', str(out)]
    if refine:
        command.append('refine')
    with (out / 'run.log').open('w') as log:
        result = subprocess.run(command, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=900)
    assert result.returncode == 0, 'See preserved run.log'
    fluxpath = Path('data/raw/orca-flux-mirror-v1/frj-nu-20-01-000.d')
    assert hashlib.sha256(fluxpath.read_bytes()).hexdigest() == 'e9397af19d58514600e646b14c6449ac2bdea972476dda6d288db375b52131fa'
    flux = HondaFlux(fluxpath.read_text())
    spectra = {}
    report = dict(scope='Nominal oscillated spectra; no fitted nuisance values or discovery claim',
        command=command, grids={}, comparisons={}, runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    selected = np.load('data/derived/orca-rate-control-v1/bins.npz')['selection']
    for samples, order in configs:
        key = f'{samples}_{order}'
        path = out / f'probabilities_{key}.csv'
        table = np.loadtxt(path, delimiter=',')
        assert table.shape == (6400,12)
        p = np.zeros((2,40,80,3,3))
        indices = (table[:,0]<0).astype(int),table[:,1].astype(int)-1,table[:,2].astype(int)-1
        assert len(np.unique(table[:,:3],axis=0)) == 6400
        p[indices] = table[:,3:].reshape(-1,3,3)
        signindex = (a['Pdg']<0).astype(int)
        final = np.abs(a['Pdg'])//2-6
        eventp = p[signindex,a['E_true_bin']-1,a['Ct_true_bin']-1]
        weight = np.zeros(len(a['W']))
        for sign in [1,-1]:
            mask = np.sign(a['Pdg']) == sign
            for initial,pdg in enumerate([12,14]):
                phi = flux.flux(pdg*sign,a['E_true_bin_center'],a['Ct_true_bin_center'])
                probability = eventp[np.arange(len(final)),initial,final]
                weight[mask] += (phi*np.where(a['IsCC'],probability,1))[mask]
        spectrum = np.zeros((3,15,20))
        np.add.at(spectrum,(a['AnaClass']-1,a['E_reco_bin']-1,a['Ct_reco_bin']-1),a['W']*weight)
        np.add.at(spectrum,(mu['AnaClass']-1,mu['E_reco_bin']-1,mu['Ct_reco_bin']-1),mu['W'])
        assert np.all(np.isfinite(spectrum)) and np.all(spectrum>=0)
        spectra[key] = spectrum
        report['grids'][key] = dict(probability_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            totals=[float(spectrum[i][selected[i]].sum()) for i in range(3)])
    keys = [f'{samples}_{order}' for samples,order in configs]
    for old,new in zip(keys[:-1],keys[1:]):
        delta = (spectra[new]-spectra[old])[selected]
        reference = spectra[new][selected]
        report['comparisons'][old+'__'+new] = dict(max_bin_absolute_difference=float(np.max(np.abs(delta))),
            sum_absolute_difference=float(np.sum(np.abs(delta))),
            fractional_l1=float(np.sum(np.abs(delta))/reference.sum()),
            poisson_scaled_squared_difference=float(np.sum(delta**2/np.maximum(reference,1e-12))))
    np.savez_compressed(out / 'spectra.npz', **spectra)
    (out / 'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
