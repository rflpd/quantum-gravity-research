"""Check vectorized design jets against the high-precision factored evaluator."""
import json
import hashlib
from pathlib import Path
import mpmath as mp
import numpy as np
from sgb_factored_basis import basis_jets
from sgb_factored_infinity import size,jets

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-factored-basis-audit-v1/report.json'
rows = []
for n,L in ((6,6),(22,30),(26,30),(30,30)):
    rng = np.random.default_rng(826)
    v = rng.normal(size=size(n,L))
    errors = []
    with mp.workdps(80):
        p = 1+np.sqrt(1-.85**2)
        for x,u in ((0,1),(.0003,.997),(.37,-.41),(.9993,.9346353082573287),(1,-1)):
            actual = basis_jets(x,u,n,L,p)@v
            ref = np.array(list(map(float,jets(v,n,L,mp.mpf(x),mp.mpf(u),mp.mpf(p)))))
            errors.append(float(np.max(abs(actual-ref)/(1+abs(ref)))))
    assert max(errors)<1e-9
    rows.append(dict(n=n,lmax=L,max_relative_jet_error=max(errors)))
paths = [Path(__file__)]+[ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_spectral_precision_audit')]
report = dict(rows=rows,hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
if OUT.exists():
    assert json.loads(OUT.read_text())==report
else:
    OUT.parent.mkdir(parents=True,exist_ok=False)
    OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
