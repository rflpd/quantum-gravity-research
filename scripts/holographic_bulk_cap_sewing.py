"""Conditional Gaussian sewing, including mean-response cross terms."""
import argparse
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-sewing-v1/report.json'


def oscillator(energy):
    times = np.array([-.9,-.4,.35,.8])
    G = np.exp(-energy*np.abs(times[:,None]-times))/(2*energy)
    K = np.exp(-energy*np.abs(times))[:,None]
    C = np.array([[1/(2*energy)]])
    M = K@C@K.T
    D = G-M
    expected = np.where(times[:,None]*times>0,
                        (np.exp(-energy*np.abs(times[:,None]-times))-
                         np.exp(-energy*(np.abs(times[:,None])+np.abs(times))))/(2*energy),0.)
    S = np.array([[.7,.12,0.,0.],[.12,.4,0.,0.],[0.,0.,.6,-.08],[0.,0.,-.08,.9]])
    dD = -np.sqrt(2)*D@S@D
    dK = -np.sqrt(2)*D@S@K
    dC = -np.sqrt(2)*C@K.T@S@K@C
    sewn = dD+dK@C@K.T+K@C@dK.T+K@dC@K.T
    full = -np.sqrt(2)*G@S@G
    inverse = np.linalg.inv(G)
    step = 1e-5
    measured = (np.linalg.inv(inverse+np.sqrt(2)*step*S)-np.linalg.inv(inverse-np.sqrt(2)*step*S))/(2*step)
    missing_mean = dD+K@dC@K.T
    scale = np.linalg.norm(full)
    return dict(energy=energy,sewing_error=float(np.linalg.norm(D-expected)),
                tangent_error=float(np.linalg.norm(sewn-full)/scale),
                inverse_difference_error=float(np.linalg.norm(measured-full)/scale),
                omitted_mean_error=float(np.linalg.norm(missing_mean-full)/scale),
                minimum_G_eigenvalue=float(np.min(np.linalg.eigvalsh(G))))


def make_report():
    rows = [oscillator(e) for e in (.7,1.3)]
    gates = dict(sewing=max(r['sewing_error'] for r in rows)<1e-12,
                 tangent=max(r['tangent_error'] for r in rows)<1e-12,
                 direct_inverse=max(r['inverse_difference_error'] for r in rows)<1e-7,
                 omitted_mean_rejected=min(r['omitted_mean_error'] for r in rows)>1e-3,
                 positive_covariance=min(r['minimum_G_eigenvalue'] for r in rows)>0)
    paths = ['scripts/holographic_bulk_cap_sewing.py','tests/test_holographic_bulk_cap_sewing.py',
             'docs/holographic_bulk_cap_sewing_protocol_20261014.md',
             'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py']
    return dict(rows=rows,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Gaussian sewing normalization, not a gravitational state or entropy result.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full time-sewing replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
