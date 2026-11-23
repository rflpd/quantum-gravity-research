# Q1024 Component Refinements and Ledger Placement

The Q1024 base response is3.543529803829997e-5. Independent component
changes all pass the preregistered relative1e-4 threshold:

| Refinement | Relative response change |
| --- | ---: |
| source64 to80 | 7.17871e-13 |
| transition128 to256 | 1.99841e-15 |
| eta quadrature doubled | 3.16192e-13 |
| low-radial192 to256 | 4.55192e-15 |
| jointly finer q and k bands | 1.05050e-8 |

The joint-momentum response is3.543529841054756e-5. Recomputed baseline
matches the earlier pilot. Two configuration-design tests pass; they
verify independent parameter changes, not the entire physics pipeline.
No full-suite claim. Report contains53 provenance entries.
Production and full replay exit0; all values and provenance match.
All owned jobs are terminal. The independent physics-scope review is
recorded below rather than represented as a numerical error certificate.

The omitted q tail is bounded by2.5014710721151294e-8 and propagated
exact-arithmetic radial-series truncation by7.646e-12. These are distinct
from the empirical differences above. certified_total_error is explicitly
null in the report: no theorem bounds all source/quadrature/floating
errors jointly. Do not sum refinement changes and call that a certificate.

## Reproduction

```
env OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 python3 scripts/holographic_bulk_cap_banded_refinement.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_banded_refinement.py
```

Three worker processes use the launch environment's four BLAS threads
each. The script does not enforce that external setting.

Report: data/derived/holographic-bulk-cap-banded-refinement-v1/report.json
SHA256: 8089ebfc06cac519444cd5bc4872924ea4b797a4acf4e67cb90adac0c5bca402

## Actual Ledger Meaning

Independent Bernoulli review rechecked the source-functional convention
and original physical eligibility audit. For
qxx=epsilon*z^2 exp(-z^2)*eta(y), let
W1=partial_lambda log Zrel_fp at lambda=0. Then

    delta_epsilon W1
      =-Tr[(delta S)C_fp+S delta C_fp]/sqrt(2)+delta r/sqrt(2).

The declared probe fixes g0, boundary heat preparation, observation and
reference, giving delta S=delta r=0 in THIS prescription. Thus the
computed R contributes -R/sqrt(2)=-2.505653953624827e-5 to the
lambda*epsilon coefficient of log Zrel_fp. Both caps are already counted.
It is not W1's absolute value or an entropy coefficient.

Normal boundary jets do change: v_zz(0,y)=2eta(y). Fixed g0 alone does
not exclude arbitrary finite normal-jet functionals or establish global
renormalization uniqueness. The prescription and contact treatment remain
part of the statement. The metric variation is prescribed and off shell;
it is not an Einstein solution, time-join canonical momentum, selected
interacting state, or modular surface/QES/matter contribution.

Next construct the source-linear coupled cap wavefunctional for arbitrary
induced time-join metric and scalar data, retaining conditional covariance,
reference scalar and Q, including measures, normals, lapse and shift.
Derive canonical momenta and contour matching from that same action.
The even-probe continuum conditional/join split is one falsifiable
intermediate sewing check, not a substitute for that functional task.
Do not keep refining this scalar number as though doing so selected the
gravitational state. Full goal remains ACTIVE.
