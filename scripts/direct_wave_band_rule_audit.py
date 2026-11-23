"""Compare frequency quadrature rules on a hash-verified matched spectrum."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson, trapezoid


def main(level):
    source = Path(f'data/derived/direct-wave-band-intervals-l{level}')
    provenance = source/'report.json'
    meta = json.loads(provenance.read_text())
    spectrum = source/'spectrum.npz'
    assert hashlib.sha256(spectrum.read_bytes()).hexdigest()==meta['spectrum_sha256']
    with np.load(spectrum) as data:
        w,z = data['omega'],data['raw_coefficients']
    rows = []
    for stride in (8,4,2,1):
        x,v = w[::stride],z[::stride]
        for name,rule in (('simpson',simpson),('trapezoid',trapezoid)):
            base = np.sqrt(rule(abs(v[:,1])**2,x=x))
            differences = [np.sqrt(rule(abs(v[:,j]-v[:,1])**2,x=x)) for j in (0,2)]
            rows.append(dict(stride=stride,step=float(x[1]-x[0]),rule=name,
                baseline=float(base),difference_norms=list(map(float,differences)),
                ratios=[float(d/base) for d in differences]))
    finest = [r for r in rows if r['stride']==1]
    a,b = [np.array([r['baseline'],*r['ratios']]) for r in finest]
    out = Path(f'data/derived/direct-wave-band-rule-audit-l{level}')
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,finest_rule_relative_difference=(abs(a-b)/abs(a)).tolist(),
        scope='Different quadratures of same samples, not independent physical evidence or rigorous bounds',
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),provenance,spectrum]})
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--level',type=int,required=True)
    main(parser.parse_args().level)
