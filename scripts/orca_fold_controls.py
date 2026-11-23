"""Independent sparse response contraction and identity/NC controls."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
import uproot
from orca_rate_control import HondaFlux


def load_grid(table):
    assert table.shape == (6400, 12) and np.all(np.isfinite(table))
    labels = table[:, :3]
    np.testing.assert_array_equal(labels, np.rint(labels))
    assert set(labels[:, 0]) == {-1, 1}
    assert np.all((labels[:, 1] >= 1) & (labels[:, 1] <= 40))
    assert np.all((labels[:, 2] >= 1) & (labels[:, 2] <= 80))
    assert len(np.unique(labels, axis=0)) == 6400
    p = np.empty((2, 40, 80, 3, 3))
    for row in table:
        sign, e, c = map(int, row[:3])
        p[int(sign < 0), e-1, c-1] = row[3:].reshape(3, 3)
    np.testing.assert_allclose(p.sum(axis=-1), 1, atol=1e-9, rtol=0)
    np.testing.assert_allclose(p.sum(axis=-2), 1, atol=1e-9, rtol=0)
    return p


def main():
    raw = Path('data/raw/orca-release-v1')
    sources = {}
    for row in json.loads((raw / 'receipts.json').read_text())['sources']:
        path = raw / row['name']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256']
        sources[str(path)] = row['sha256']
    folder = Path('data/derived/orca-oscillated-control-v2')
    prior = json.loads((folder / 'report.json').read_text())
    grid = folder / 'probabilities_200_8.csv'
    assert hashlib.sha256(grid.read_bytes()).hexdigest() == prior['grids']['200_8']['probability_sha256']
    sources[str(grid)] = hashlib.sha256(grid.read_bytes()).hexdigest()
    table = np.loadtxt(grid, delimiter=',')
    p = load_grid(table)
    shuffled = table[np.random.default_rng(20260925).permutation(len(table))]
    np.testing.assert_array_equal(load_grid(shuffled), p)
    with uproot.open(raw / 'ORCA6_433kt-y_opendata_v0.5.root') as f:
        a = f['binned_nu_response'].arrays(library='np')
        mu = f['binned_muon'].arrays(library='np')
        edges = f['E_true_axis'].edges()
        cos_edges = f['Ct_true_axis'].edges()
    fluxpath = Path('data/raw/orca-flux-mirror-v1/frj-nu-20-01-000.d')
    assert hashlib.sha256(fluxpath.read_bytes()).hexdigest() == 'e9397af19d58514600e646b14c6449ac2bdea972476dda6d288db375b52131fa'
    sources[str(fluxpath)] = hashlib.sha256(fluxpath.read_bytes()).hexdigest()
    flux = HondaFlux(fluxpath.read_text())
    e, c = np.meshgrid(np.sqrt(edges[:-1]*edges[1:]), (cos_edges[:-1]+cos_edges[1:])/2, indexing='ij')
    phi = np.array([[flux.flux(pdg*sign,e,c) for pdg in [12,14,]] for sign in [1,-1]])
    phi = np.moveaxis(phi,1,-1)
    phi = np.concatenate([phi, np.zeros((2,40,80,1))],axis=-1)
    reco = (a['AnaClass']-1)*300+(a['E_reco_bin']-1)*20+a['Ct_reco_bin']-1
    true = (a['E_true_bin']-1)*80+a['Ct_true_bin']-1
    background = np.bincount((mu['AnaClass']-1)*300+(mu['E_reco_bin']-1)*20+mu['Ct_reco_bin']-1,
                             weights=mu['W'],minlength=900)
    operators = {}
    for s,sign in enumerate([1,-1]):
        for final,pdg in enumerate([12,14,16]):
            for cc in [False,True]:
                mask = (a['Pdg']==pdg*sign) & (a['IsCC']==cc)
                operators[s,final,cc] = coo_matrix((a['W'][mask],(reco[mask],true[mask])),shape=(900,3200)).tocsr()

    def fold(probabilities):
        final_flux = np.einsum('secf,secfg->secg',phi,probabilities)
        nc = np.zeros(900)
        cc = np.zeros(900)
        for (s,final,iscc),matrix in operators.items():
            if iscc:
                cc += matrix @ final_flux[s,:,:,final].ravel()
            else:
                nc += matrix @ final_flux[s].sum(axis=-1).ravel()
        return (cc+nc+background).reshape(3,15,20),nc

    identity = np.broadcast_to(np.eye(3),p.shape)
    ident,nc_ident = fold(identity)
    actual,nc_actual = fold(p)
    democratic,nc_democratic = fold(np.full(p.shape,1/3))
    old_identity = np.load('data/derived/orca-rate-control-v1/bins.npz')['prediction']
    old_actual = np.load(folder/'spectra.npz')['200_8']
    np.testing.assert_allclose(ident,old_identity,rtol=1e-11,atol=1e-10)
    np.testing.assert_allclose(actual,old_actual,rtol=1e-11,atol=1e-10)
    np.testing.assert_allclose(nc_actual,nc_ident,rtol=1e-10,atol=1e-10)
    np.testing.assert_allclose(nc_democratic,nc_ident,rtol=1e-11,atol=1e-10)
    report = dict(passed=True, scope='Independent contraction, shared flux/propagation inputs; not independent physical model',
        input_hashes=sources, runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        identity_max_bin_difference=float(np.max(np.abs(ident-old_identity))),
        oscillated_max_bin_difference=float(np.max(np.abs(actual-old_actual))),
        neutral_current_max_bin_difference=float(np.max(np.abs(nc_actual-nc_ident))),
        shuffled_row_grid_identical=True, democratic_neutral_current_conserved=True)
    out = Path('data/derived/orca-fold-controls-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='input_hashes'},indent=2))


if __name__ == '__main__':
    main()
