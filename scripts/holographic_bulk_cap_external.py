"""Interval source mass and conservative external metric-tail budget."""
import argparse
import json
import math

from mpmath import iv
import numpy as np
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-external-v1/report.json'


def outward(value,upper):
    endpoint = value.b if upper else value.a
    return float(np.nextafter(float(endpoint),np.inf if upper else -np.inf))


def mass_enclosure(count):
    iv.dps = 35
    total_low,total_high = iv.mpf(0),iv.mpf(0)
    def angular(s):
        r = iv.exp(-s-iv.mpf('.5'))
        return 16*r**3*(1+4*r*r+r**4)/(1-r*r)**5
    for i in range(count):
        lo,hi = iv.mpf(2*i)/count,iv.mpf(2*(i+1))/count
        upper = iv.exp(-lo-1/hi-1/(2-lo))
        total_high += (hi-lo)*angular(lo)*upper
        if i and i+1<count:
            lower = iv.exp(-hi-1/lo-1/(2-hi))
            total_low += (hi-lo)*angular(hi)*lower
    return [outward(total_low,False),outward(total_high,True)]


def moment(n,a,cutoff):
    return math.exp(-a*cutoff)*sum(math.factorial(n)/math.factorial(k)*cutoff**k/a**(n-k+1) for k in range(n+1))


def metric_tail_upper(mass,w,z,cutoff):
    iv.dps = 35
    M,W,Z,L = [iv.mpf(str(v)) for v in (mass,w,z,cutoff)]
    a = W/2
    def mom(n):
        return iv.exp(-a*L)*sum(iv.mpf(math.factorial(n))/math.factorial(k)*L**k/a**(n-k+1) for k in range(n+1))
    A = 3*(Z*Z+W*W)
    B = 2*(3+iv.sqrt(2))*(1+W/Z)
    value = M/(iv.sqrt(2)*W*Z*Z)*(A*mom(3)+B*mom(1))
    return outward(value,True)


def make_report():
    enclosures = [mass_enclosure(n) for n in (1024,2048)]
    estimates = [float(2*sum(source_grid(n,2*n)[2])) for n in (64,96)]
    rows = []
    for z in (.2,.6):
        cutoff = 1
        while metric_tail_upper(enclosures[-1][1],.08,z,cutoff)>1e-6:
            cutoff += 1
        rows.append(dict(z=z,cutoff=cutoff,metric_tail_upper=metric_tail_upper(enclosures[-1][1],.08,z,cutoff)))
    checks = []
    for n in (1,3):
        for cutoff in (64.,256.):
            reference = math.exp(-.04*cutoff)*quad(lambda t:(t+cutoff)**n*math.exp(-.04*t),0,np.inf,epsabs=1e-7,epsrel=1e-12)[0]
            exact = moment(n,.04,cutoff)
            checks.append(dict(n=n,cutoff=cutoff,relative_error=abs(exact-reference)/abs(exact)))
    gates = dict(mass_contains=all(lo<x<hi for lo,hi in enclosures for x in estimates),
                 mass_refines=enclosures[1][1]-enclosures[1][0]<enclosures[0][1]-enclosures[0][0],
                 tail_budget=all(r['metric_tail_upper']<1e-6 for r in rows),
                 integral_checks=max(r['relative_error'] for r in checks)<1e-10)
    paths = ['scripts/holographic_bulk_cap_external.py','scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_cap_external_protocol_20261013.md','tests/test_holographic_bulk_cap_external.py']
    return dict(mass_enclosures=enclosures,mass_estimates=estimates,cutoffs=rows,checks=checks,
                gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full external-tail replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
