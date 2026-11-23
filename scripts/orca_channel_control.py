"""Channel-level normalization-only diagnostic, explicitly not best-fit replay."""
import hashlib
import json
from pathlib import Path

import numpy as np
import uproot
from orca_rate_control import HondaFlux
from orca_fold_controls import load_grid


def main():
    out = Path('data/derived/orca-channel-control-v1')
    out.mkdir(exist_ok=False)
    folder = Path('data/derived/orca-oscillated-control-v3')
    grid = folder/'probabilities_400_16.csv'
    assert hashlib.sha256(grid.read_bytes()).hexdigest() == json.loads((folder/'report.json').read_text())['grids']['400_16']['probability_sha256']
    p = load_grid(np.loadtxt(grid,delimiter=','))
    root = Path('data/raw/orca-release-v1/ORCA6_433kt-y_opendata_v0.5.root')
    assert hashlib.sha256(root.read_bytes()).hexdigest() == '79453657367c8b8582f6ec384837e6d0ac3ce62fc45378984d4d6d33c58441c3'
    with uproot.open(root) as f:
        a = f['binned_nu_response'].arrays(library='np')
        mu = f['binned_muon'].arrays(library='np')
    fluxpath = Path('data/raw/orca-flux-mirror-v1/frj-nu-20-01-000.d')
    assert hashlib.sha256(fluxpath.read_bytes()).hexdigest() == 'e9397af19d58514600e646b14c6449ac2bdea972476dda6d288db375b52131fa'
    flux = HondaFlux(fluxpath.read_text())
    probabilities = p[(a['Pdg']<0).astype(int),a['E_true_bin']-1,a['Ct_true_bin']-1]
    final = np.abs(a['Pdg'])//2-6
    weights = np.zeros(len(final))
    for sign in [1,-1]:
        mask = np.sign(a['Pdg']) == sign
        for initial,pdg in enumerate([12,14]):
            phi = flux.flux(pdg*sign,a['E_true_bin_center'],a['Ct_true_bin_center'])
            prob = probabilities[np.arange(len(final)),initial,final]
            weights[mask] += (phi*np.where(a['IsCC'],prob,1))[mask]
    weights *= a['W']
    class_scale = np.where(a['AnaClass']==3,1.,.92)
    scale = 1.11*class_scale*np.where(~a['IsCC'],.86,1.)*np.where(a['IsCC'] & (np.abs(a['Pdg'])==16),.92,1.)
    high = np.where(a['IsCC'],a['E_true_bin_center']>500,a['E_true_bin_center']>100)
    scale *= np.where(high,1.59,1.)
    selected = (a['Ct_reco_bin']<=10) & ((a['E_reco_bin']<15) | (a['AnaClass']==2))
    # Published Table 1 values reordered HPT, showers, LPT; no inferred extra digits.
    targets = {
        'mu_cc_nu':[1166.2,670.2,1187.1], 'mu_cc_anti':[612.4,236.,600.8],
        'e_cc_nu':[36.9,434.5,62.1], 'e_cc_anti':[14.,172.5,22.9],
        'tau_cc_nu':[14.,95.3,13.], 'tau_cc_anti':[6.4,37.3,5.7],
        'nc_nu':[9.6,224.3,16.9], 'nc_anti':[3.,66.7,5.1],
        'muon':[7.1,22.2,87.5]}
    rows = {}
    for channel, pdg in [('mu',14),('e',12),('tau',16),('nc',0)]:
        for sign,label in [(1,'nu'),(-1,'anti')]:
            name = f'{channel}_cc_{label}' if pdg else f'nc_{label}'
            mask = selected & (np.sign(a['Pdg'])==sign)
            mask &= (a['IsCC'] & (np.abs(a['Pdg'])==pdg)) if pdg else ~a['IsCC']
            nominal = [float(weights[mask & (a['AnaClass']==c)].sum()) for c in [1,2,3]]
            scaled = [float((weights*scale)[mask & (a['AnaClass']==c)].sum()) for c in [1,2,3]]
            rows[name] = dict(nominal=nominal,normalization_only=scaled,published_best_fit=targets[name],
                              difference_from_published=(np.array(scaled)-targets[name]).tolist())
    msel = (mu['Ct_reco_bin']<=10) & ((mu['E_reco_bin']<15)|(mu['AnaClass']==2))
    mnom = np.array([mu['W'][msel & (mu['AnaClass']==c)].sum() for c in [1,2,3]])
    mscaled = mnom*1.11*.51
    np.testing.assert_array_equal(np.round(mscaled,1),targets['muon'])
    rows['muon'] = dict(nominal=mnom.tolist(),normalization_only=mscaled.tolist(),published_best_fit=targets['muon'])
    nominal = np.sum([v['nominal'] for v in rows.values()],axis=0)
    np.testing.assert_allclose(nominal,json.loads((folder/'report.json').read_text())['grids']['400_16']['totals'],rtol=1e-12)
    scaled = np.sum([v['normalization_only'] for v in rows.values()],axis=0)
    report = dict(scope='Normalization-only diagnostic, not best-fit reproduction or anomaly',
        omitted=['Flux spectral/angular shapes and flavor ratios','Energy-scale response shift'],
        normalizations=dict(all=1.11,HPT=.92,showers=.92,HE=1.59,muon=.51,tauCC=.92,NC=.86),
        rows=rows,nominal_totals=nominal.tolist(),normalization_only_totals=scaled.tolist(),
        published_best_fit_totals=[1869.6,1959.,2001.1],
        published_source='arxiv:2408.07015v2 Tables 1 and 5; rounded values',
        grid_sha256=hashlib.sha256(grid.read_bytes()).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(nominal=nominal.tolist(),normalization_only=scaled.tolist(),published=[1869.6,1959.,2001.1]),indent=2))


if __name__ == '__main__':
    main()
