"""Source-pullback consistency test, not a direct metric Ward identity."""
import json
import numpy as np
from scipy.fft import fft, ifft, fftfreq
from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_source_density import ket_density


def source_variation(step):
    n,L = 257,10.
    d=L/n
    z=np.arange(n)*d-L/2
    q=2*np.pi*fftfreq(n,d)
    p=np.hypot(q[:,None],q[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    effective=np.exp(-.16**2*q*q)@C/L
    bx,by,w=source_grid(12,24)
    phases=np.exp(-1j*(by[:,None]+L/2)*q)
    G=ifft(phases*np.exp(-.16**2*q*q/2),axis=1).real/d
    v=lambda y:y*np.exp(-y*y/(2*.5**2))
    baseJ=ket_density(bx,by)[0]
    def evaluate(amplitude):
        f=cap_filter(z+amplitude*v(z))*G
        cf=ifft(effective*fft(f,axis=1),axis=1).real
        ratio=ket_density(bx,by+amplitude*v(by))[0]/baseJ
        return float(-2*d*np.sum(w[:,None]*ratio[:,None]*f*cf)/np.sqrt(2))
    return (evaluate(step)-evaluate(-step))/(2*step)


if __name__=='__main__':
    folder=ROOT/'data/derived/holographic-bulk-source-ward-pairing-v1'
    folder.mkdir(parents=True,exist_ok=True)
    saved=ROOT/'data/derived/holographic-bulk-source-functional-v1/fields.npz'
    with np.load(saved,allow_pickle=False) as data:
        z=data['coordinates']
        v=z*np.exp(-z*z/(2*.5**2))
        predicted=float(2*(10/257)**2*np.sum(data['force_y']*v[None,:]))
    measured=[source_variation(s) for s in (1e-5,2e-5)]
    discrepancies=[abs(x/predicted-1) for x in measured]
    paths=['scripts/holographic_bulk_source_ward_pairing.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
           'scripts/holographic_bulk_source_density.py']
    report=dict(predicted=predicted,measured=measured,relative_discrepancies=discrepancies,
                consistency_gate=bool(max(discrepancies)<1e-3),
                field_sha256=sha(saved),provenance={p:sha(ROOT/p) for p in paths},
                scope='Joint scalar-source/mask pullback at fixed metric; not a direct metric covariance test')
    with (folder/'report.json').open('x') as handle:
        json.dump(report,handle,indent=2)
        handle.write('\n')
    print(json.dumps(report,indent=2))
    if not report['consistency_gate']:
        raise SystemExit('Source pairing discrepancy retained; no tensor promotion')
