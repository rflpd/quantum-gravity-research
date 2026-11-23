# Moving quench interaction results

Date: 2026-10-01. Goal ACTIVE. Previous goal batch classified as progress:
it changed the static calculation, error budget and review record.
This batch passes the original-quench mapping gate and evaluates the
complete tree-exchange contribution to the moving mixture Hessian.
It is a coefficient-level calculation inside the stated holographic EFT,
not a new theory or observational result.

## What was derived and checked

The [protocol](holographic_moving_fourpoint_protocol_20261001.md) was
recorded before the interacting moving calculation. It retains the actual
normalized primary local-quench endpoint and interval vacuum, physical
Delta=3/2, unit external two-point normalization, real minimally coupled
scalar, standard reflecting boundary and no independent finite phi^4.

The interval uniformization and separate chiral modular continuations give

```text
z_plus=sin(s_plus)^2 (1-x^2), z_minus=sin(s_minus)^2 (1-x^2),
s_plus/minus=atan[2 alpha R/((c+/-t)^2+alpha^2-R^2)],
Q1=(1/2) integral_0^1 F1(z_plus,z_minus) dx.
```

The full F1 includes three exchange pairings and the explicit pole and
regular terms. This is not a substitution of the stress block alone.
Relative entropy has contribution `G epsilon^2 Q1`; the entropy
contribution is its negative. Fixed physical dimension removes an
external dimension drift, not the connected interaction. The combined
observable already includes its holographic gravitational response;
appending separate area/QES terms would double count it. A direct
term-by-term bulk reconstruction is still not supplied.

Before interaction evaluation, the compact free integral and an Appell
function expression reproduced the old bulk frequency calculation on all
nine original settings. Maximum relative discrepancy: 2.5291e-13.
The omitted-tilt control fails as required, while reflections, overall
length rescaling and the static limit pass.

The [independent review](holographic_moving_map_review_20261001.md) derives
the actual insertion locations, normalized scalar slope, moving spatial
majorant and endpoint integrability. It includes an explicit endpoint-tail
inequality for future numerical use. It does not independently rerun the
interacting integral or certify floating arithmetic.

## Unfitted prediction and numerical outcome

Before interacting evaluation, the protected stress normalization fixed
the leading R^4 term. The separately established scalar dimension shift
K=-9/2 fixed the coefficient of `(z_plus z_minus)^(3/2) log(z_plus z_minus)`.
For `W=sin(s_plus)^2 sin(s_minus)^2`, define

```text
Y=[Q1-Q1_stress]/W^(3/2), L=log W.
[Y(R)-Y(R/2)]/[L(R)-L(R/2)] -> -36/35 = -1.02857142857...
```

The unknown leading regular scalar coefficient cancels in this difference;
no coefficient was fitted. The actual finite-radius results are:

| t | center | R pair | Observed slope | Covered Mellin contribution to slope error |
| ---: | ---: | --- | ---: | ---: |
| 0.5 | 0.7 | 0.08, 0.04 | -1.00301917 | 3.715e-6 |
| 0.5 | 0.7 | 0.04, 0.02 | -1.01894079 | 5.930e-5 |
| 1.5 | 0.7 | 0.08, 0.04 | -1.01454713 | 5.273e-5 |
| 1.5 | 0.7 | 0.04, 0.02 | -1.02380668 | 8.492e-4 |

Spatial reflection to center=-0.7 gives the same first two slopes.
The trend is consistent with the frozen prediction; four finite-radius
values do not prove an asymptotic limit. The displayed covered errors
exclude final quadrature, stress-quadrature, angle and floating errors.
They are NOT total slope intervals. Error amplification by W^(-3/2)
explains why the conservative bounds worsen as radius decreases.

For example, at t=0.5, center=0.7, alpha=1:

| R | Q1 estimate | Covered integrated Mellin error |
| ---: | ---: | ---: |
| 0.08 | 0.000122017518534 | 6.178e-13 |
| 0.04 | 0.00000737728624061 | 1.544e-13 |
| 0.02 | 0.000000455062180976 | 3.873e-14 |

The largest 32-to-64-node change over all nine rows was 2.63e-17;
the largest default-to-refined Mellin-grid change was 9.33e-17.
Crossing and contour checks on three unequal-argument correlators differ
by less than 3.75e-16. These are diagnostics, not error certificates.

## Error coverage and retained failures

The moving spatial majorant reduces exactly to the static one at equal
angles. With the previous contour/Gamma constants it bounds pole count,
frequency mesh and frequency window errors in exact arithmetic. The
final x quadrature is only refinement-tested. The static analytic series
bound is NOT reused for unequal angles. The explicit pole is evaluated
at 50-digit working precision to reduce cancellation, but its input was
already rounded and no floating error enclosure is claimed.

Three review findings were fixed and tested:

1. Reversing the antiholomorphic flow leaves the reduced cross-ratio
   unchanged. New position-level checks reject that wrong continuation.
2. The initial builder recorded the static residual without enforcing it.
   It now raises on a failed static regression; a doubled-reference mutant
   confirms rejection.
3. Arbitrary D/H settings could have changed the Mellin kernel while
   retaining fixed-D crossing factors. The interaction helper now accepts
   only the four numerical grid parameters. D/H overrides are rejected.

An earlier replay also rejected NumPy floating scalars versus their JSON
Python-float equivalents solely on exact type identity. Its corrected
numeric branch accepts those equivalent types while retaining value checks.
The original mapping v1 report is preserved, as is v2 before the
position/static enforcement changes. Mapping v3 is authoritative.
Interaction v1 is preserved; v2 references mapping v3 and the restricted
API. A structured diff confirms all interaction rows, slopes and correlator
checks are identical between v1 and v2. No numeric result was changed to
make a test pass. Tiny-bound doubling is rejected by relative-only checks.

## Verification and research decision

261 targeted tests pass: 184 holographic, 67 entropy and 10 citation.
Both current reports replay numerically. Commands:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_moving_fourpoint.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_moving_interaction.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
python3 scripts/holographic_moving_interaction_sources.py
```

Current report SHA-256 values:

```text
data/derived/holographic-moving-fourpoint-v3/report.json
81015e1b3eed79630d67a837f863c2b0f7ae1aecc52cbdfbb6474665b725e9e8
data/derived/holographic-moving-interaction-v2/report.json
b8574ba91580113e1ca002969e124965ae530b1f774de01fa87303e737018fad
```

The [new prior-art supplement](holographic_moving_interaction_prior_art_20261001.md)
compares selected current moving-quench work, including an August 2026
paper, and archives two primary sources with verified receipts. Different
states and approximation orders prevent direct identification with our
result; they do not establish novelty by exclusion. The existing
[review question](holographic_static_entropy_review_packet_20261001.md)
remains a technical review candidate, not a paper-error announcement.

The state map, feasibility gate, moving coefficient, unfitted constraint
and independent challenge have now advanced. The original requirement
to positively qualify a precise community-open target remains partial.
No finite-G or finite-epsilon interacting remainder, empirical evidence,
many-worlds result or final theory is claimed. Goal remains ACTIVE.

Next bounded work should close the moving integration-error gap using
the reviewed endpoint majorant plus controlled interior integration, or
an independently bounded two-variable series. In parallel, deepen the
finite-spin matching comparison sufficiently to settle what the external
review question actually tests. Do not substitute more small-radius
digits or a larger grid scan for that scientific decision. The reviewer
is closed and all batch command sessions are terminal.
