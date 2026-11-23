# Physical Pilot Horizon Boundary Checks

Previous goal turn: progress, completing physical-field recovery and48-point
equation diagnostics with full replays. This batch completes the fixed pilot's
true-horizon boundary tests. No physical metric qualification or new physics.

## Frozen Evaluation

Protocol `docs/sgb_physical_boundary_protocol.json` was created before running
the new evaluator. Six angles u=-1,-.731,0,.119,.9917,1, exact binary64 a=.85,
true R=1+sqrt(1-a^2), production p unchanged. All four physical fits retained.
100/120-digit working precision, signed80-digit saved values, no zero clipping.
Cross-precision normalized difference gate1e-70. Corrected null and preservation
of each field's own raw equatorial kappa/omega reference use absolute1e-70.
Contracted profile references are checked against direct field-jet evaluation.
These are structural/arithmetic gates, not physical accuracy thresholds.

`scripts/sgb_physical_boundary.py` checks recovery/input hashes and uses six
workers for six angle tasks. Build21700 and full replay51927 both exited0.
All six records pass; both repetition pairs exactly equal. Older hashed
research scripts and protocols were not modified. Reserved24 remain unused.

## Results

| Quantity | Raw fit | Corrected fit |
| --- | --- | --- |
| c | -1.11873773058205 | -1.11873771473628 |
| Own equatorial kappa reference | 0.203027691669879 | 0.203027692194938 |
| Own equatorial omega reference | -0.398912410171615 | -0.398912416771998 |
| Maximum absolute null functional | 5.73094e-14 | 2.42037e-121 |
| Angular kappa range | 1.30431e-12 | 0 at saved80digits |
| Angular omega range | 6.59175e-14 | 0 at saved80digits |

The tiny corrected null is algebraic cancellation at working precision, not
120-digit accuracy of a physical solution. Angular constancy is enforced by
the correction construction and therefore cannot serve as an independent
estimate of physical error. The remaining equation residual is nonzero, as
recorded in [field checks](sgb_physical_field_checks_20260927.md).

## Interpretation Audit

Re-read local `docs/sgb_asymptotic_charge_audit_20260926.md` and current
`scripts/sgb_factored_infinity.py`; do not repeat that old derivation as new
research. The audited spherical-leading relations are
delta M_lapse=(t+c)/2, delta M_spatial=(d+c)/2, delta J=a*(b+c/2).
The current finite-polynomial layout has angle-independent leading
t=d=e=-c and b=-c/2. Substitution makes these leading coefficient shifts
zero. This is an inference within the audited asymptotic assumptions, not
an independent global ADM-charge computation. c is not electric charge or
a directly measured black-hole mass. Do not force c=0.

Also re-read the archived primary paper2510.05208v2, sectionsVII.1--VII.2,
from local HTML using BeautifulSoup. Equation70 states, at M=1,

```text
Omega_H = Omega_Kerr + zeta*Omega_1 + higher order
Omega_Kerr = a/(2R)
Omega_1 = Omega_Kerr*(H2-H4)|R
```

Thus the stored omega functional H2-H4 is fractional, not Omega_1 itself.
At this spin Omega_Kerr=0.2783631249160959024195974800780339712294;
the corrected fit would give Omega_1=-0.1110425069004854493832244917794679369825
under that normalization. This is conditional model output with unbounded
physical fit error, not an observed angular velocity or independent benchmark.
The coupling zeta and physical mass/time conversion remain necessary for
an actual prediction. No observational application is authorized by this test.

The archived paper supplies formulas and plots, not independently evaluated
metric coefficients in this workspace. Earlier archive work already records
that the advertised supplementary notebook was absent from the acquired source
archive. Do not silently infer numerical agreement from matching signs or plots.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_physical_boundary.py --verify
```

Initial run omitted `--verify`; output directory is create-only.
SHA256:

```text
boundary script 4c0f76ac026d7da189b5c1d35e17eeae007de1f519a97d97bc6f62bf7f559da9
boundary protocol d5723d0b056a721d2d0f0ab03548c87a81f43a12b584351ffd3b758e23dce022
boundary report 868322e47978788f49f9b8dbe76793d3966df9d807e26db75e852c31120a58fd
archived primary HTML 68a98198fca7ea7520c1a1c4bd9955140b6c2e63269ff7309f772c3eeafe47d4
earlier asymptotic report eb0ff4395bf9e340e30c96c95f7cee04bf9397b74017e7c5f1f16daf38b46542
```

## Next Decision

The fixed physical baseline pilot is now complete as a set of numerical tests,
not as a physically qualified solution. Before exporting observables, audit
the geometric normalization of both horizon functionals directly from the
metric and horizon generator, including a known Kerr/static control. The
angular-velocity factor above is a concrete convention issue to preserve.
Then freeze a targeted test of the remaining residual/error amplification,
informed by retained rounding/refinement failures, rather than another
unstructured resolution sweep. Independent comparison and a trustworthy
error estimate remain missing. Heavy-field closure is not reopened.
