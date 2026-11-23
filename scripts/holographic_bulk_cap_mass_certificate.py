"""Interval source-mass enclosure and combined q-tail feasibility."""
import argparse
import json
import math
from mpmath import iv

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-mass-certificate-v1/report.json'


def outward(value):
    return [math.nextafter(float(value.a),-math.inf),
            math.nextafter(float(value.b),math.inf)]


def angular_average(r):
    return 8*r**3*(1+4*r**2+r**4)/(1-r**2)**5


def mass_enclosure(cells):
    if cells<=0 or cells%2:
        raise ValueError('Positive even cell count required')
    old=iv.dps
    iv.dps=30
    try:
        points=[iv.mpf(2)*i/cells for i in range(cells+1)]
        aa=[angular_average(iv.exp(-s-iv.mpf('.5')))*iv.exp(-s) for s in points]
        bb=[iv.mpf(0) if i in (0,cells) else iv.exp(-1/s-1/(2-s))
            for i,s in enumerate(points)]
        lower,upper=iv.mpf(0),iv.mpf(0)
        for i in range(cells):
            # The grid includes the exact maximum s=1, so no cell straddles it.
            blo,bhi=(bb[i],bb[i+1]) if i<cells//2 else (bb[i+1],bb[i])
            lower+=aa[i+1]*blo
            upper+=aa[i]*bhi
        step=iv.mpf(2)/cells
        ket=[outward(lower*step)[0],outward(upper*step)[1]]
        both=[outward(2*lower*step)[0],outward(2*upper*step)[1]]
        return dict(cells=cells,ket=ket,both=both,
                    relative_width=(both[1]-both[0])/both[0])
    finally:
        iv.dps=old


def combined_tail(cutoff,mass_upper):
    if cutoff<=0 or mass_upper<0:
        raise ValueError('Positive cutoff and nonnegative mass required')
    old=iv.dps
    iv.dps=30
    try:
        ell=iv.mpf('.16')
        ee=iv.exp(1)
        gap=(iv.exp(iv.mpf('.5'))-1)/(iv.exp(iv.mpf('.5'))+1)
        d2=ee/iv.mpf('.6')**2*(2*(2/ee)**2+8*(3/ee)**3+4*(4/ee)**4)
        ratio=(16/gap+1/(iv.sqrt(2)*ell))/cutoff
        factor=ratio if outward(ratio)[1]<1 else iv.mpf(1)
        reduced=iv.mpf(mass_upper)/ell**2*(iv.mpf(24)/cutoff**5+
                 2*(2+1/(2*ell**2)+d2/4)/cutoff**3)
        return dict(cutoff=cutoff,reduced_upper=outward(reduced)[1],
                    high_frequency_factor_upper=outward(factor)[1],
                    combined_upper=outward(reduced*factor)[1])
    finally:
        iv.dps=old


def make_report():
    runs=[mass_enclosure(n) for n in (1024,4096,8192)]
    for run in runs:
        print(json.dumps(run),flush=True)
    upper=runs[-1]['both'][1]
    tails=[combined_tail(q,upper) for q in (48,96,192,384,768,1024,1536,3072)]
    target=3e-8
    for tail in tails:
        tail['meets_tail_target']=tail['combined_upper']<target
    gates=dict(nested_enclosures=all(a['both'][0]<=b['both'][0]<=b['both'][1]<=a['both'][1]
               for a,b in zip(runs,runs[1:])),mass_width=runs[-1]['relative_width']<.01,
               current_Q48_certificate=tails[0]['meets_tail_target'])
    paths=['scripts/holographic_bulk_cap_mass_certificate.py',
           'tests/test_holographic_bulk_cap_mass_certificate.py',
           'docs/holographic_bulk_cap_mass_certificate_protocol_20261014.md',
           'scripts/holographic_bulk_metric.py',
           'docs/holographic_bulk_cap_join_dn_reduced_results_20261014.md',
           'docs/holographic_bulk_cap_join_dn_plane_control_results_20261014.md']
    return dict(mass_enclosures=runs,tail_bounds=tails,absolute_tail_target=target,
                gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Interval mass and tail-only future-cutoff feasibility, not a new response or entropy.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['tail_bounds'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Current-cutoff failure retained')
