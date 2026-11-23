#!/usr/bin/env python3
"""Exact algebraic checks of published constraints; not a bootstrap reproduction."""
import hashlib
import json
from pathlib import Path
import sympy as s

root=Path(__file__).resolve().parents[1]
out=root/'data/derived/quantum-gravity-string-benchmark-20261024'
out.mkdir(exist_ok=False)
n,p=s.symbols('n p')
# Read from Aprile-Paul-Santagata v2 equation 4.14; no coefficients fitted.
r1=s.factor((-2+n/3)**2/8-(4+n)/8)
r2=s.factor((5*n*n-56*n+200)/200-(200+49*n)/200)
roots=s.solve([r1,r2],[n])
mass=s.factor(p*(p-2)+s.Rational(3,4))
mass_roots=s.solve(mass,p)
wrong_factor=s.factor((-2+n/3)**2/4-(4+n)/8)
checks={
 'first_residual':s.expand(r1-n*(n-21)/72)==0,
 'second_residual':s.expand(r2-n*(n-21)/40)==0,
 'n21_satisfies_both':r1.subs(n,21)==0 and r2.subs(n,21)==0,
 'n5_fails_both':r1.subs(n,5)!=0 and r2.subs(n,5)!=0,
 'missing_half_detected':wrong_factor.subs(n,21)!=0,
 'no_integer_p_mass_match':all(not v.is_integer for v in mass_roots),
}
names=['scripts/quantum_gravity_string_benchmark.py',
       'data/raw/quantum-gravity-strategy-string-20261024/2602.11254v2.html',
       'data/raw/quantum-gravity-strategy-string-20261024/manifest.json']
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
report={'source':'https://arxiv.org/html/2602.11254v2#S4.E14',
 'inputs':{f:sha(root/f) for f in names},
 'constraint_residuals':[str(r1),str(r2)],'algebraic_roots':str(roots),
 'physical_domain':'n positive integer tensor-multiplet count; n=0 is a degenerate external-field case',
 'n5_residuals':[str(v.subs(n,5)) for v in (r1,r2)],
 'wrong_factor_at_n21':str(wrong_factor.subs(n,21)),
 'scalar_mass_polynomial':str(mass),'scalar_mass_roots':[str(v) for v in mass_roots],
 'scope':'Checks the published reduced algebra and the listed scalar-superprimary mass match only; no independent derivation of its bootstrap ansatz or OPE data.',
 'qualifications':['n=21 is conditional on the paper strong-bootstrap ansatz and field content.',
                   'An n-dependent remainder is explicitly allowed in the same paper.',
                   'No claim that all string states lack Delta=3/2; only the listed integer-p scalar superprimaries are excluded.',
                   'The minimal real scalar and this supersymmetric model are not identified.'],
 'checks':checks,'all_pass':all(checks.values())}
with (out/'report.json').open('x') as f:json.dump(report,f,indent=2);f.write('\n')
(out/'script.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
