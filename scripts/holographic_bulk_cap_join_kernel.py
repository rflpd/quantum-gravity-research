"""Actual cap source samples of the scalar time-join quadratic kernel."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_leg
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-join-kernel-v1/report.json'


def integrate(config):
    source,order = config
    ell = .16
    kappa,k = np.array([.7,1.3]),np.array([.4,.9])
    energy = np.hypot(kappa,k)
    bx,eta,weights = source_grid(source,2*source)
    legs = np.stack([2*kap*np.exp(1j*mom*bx-.5*ell**2*mom*mom)*
                     cap_leg(-np.abs(eta),ell,E,order)
                     for kap,mom,E in zip(kappa,k,energy)],axis=1)
    Q = legs.conj().T@(weights[:,None]*legs)
    C = np.diag(1/(2*energy))
    delta = -2*np.sqrt(2)*C@Q@C
    return dict(config=list(config),Q_real=Q.real.tolist(),Q_imag=Q.imag.tolist(),
                delta_C_real=delta.real.tolist(),eigenvalues=np.linalg.eigvalsh(Q).tolist(),
                hermiticity=float(np.linalg.norm(Q-Q.conj().T)))


def make_report():
    with ProcessPoolExecutor(max_workers=4) as pool:
        runs = list(pool.map(integrate,[(48,64),(64,64),(96,64),(64,96)]))
    arrays = [np.array(r['Q_real'])+1j*np.array(r['Q_imag']) for r in runs]
    norm = np.linalg.norm(arrays[1])
    changes = [float(np.linalg.norm(v-arrays[1])/norm) for v in arrays]
    gates = dict(refinements=max(changes)<1e-6,
                 hermiticity=max(r['hermiticity'] for r in runs)/norm<1e-12,
                 positive=min(min(r['eigenvalues']) for r in runs)>=-1e-12*norm)
    gates = {name:bool(value) for name,value in gates.items()}
    paths = ['scripts/holographic_bulk_cap_join_kernel.py',
             'docs/holographic_bulk_cap_join_kernel_protocol_20261014.md',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py']
    return dict(runs=runs,relative_changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full actual join-kernel replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
