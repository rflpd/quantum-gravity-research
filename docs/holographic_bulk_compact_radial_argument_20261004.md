# Source-Centered Radial Face: Derivation and Bounded Evidence

October 4, 2026. The protocol was frozen before numerical qualification.
This argument concerns one finite outer face and the same exact advanced
compact external scalar as the earlier pair/collapse/polar experiments.
It does not supply the parent's scalar endpoint bounds.

## Coordinate Map and Exact Domain

Write plane coordinates as (t,z,x), Rindler coordinates as (T,R,Y), and
source coordinates as (s,b). The advanced root is
`s=t+sigma`, `sigma=sqrt(z^2+(x-b)^2)`. With z>0,
`z=sigma*sin(theta), x=b+sigma*cos(theta)`, where 0<theta<pi.
The fixed radial surface obeys `R^2*z^2=x^2+z^2-t^2`.
Substitution gives exactly

```text
A sigma^2 - 2 B sigma - C = 0,
A=R^2 sin(theta)^2, B=b cos(theta)+s, C=b^2-s^2.
```

On the whole source support b>s>0, so C>0, A>0, and there is one
positive root. For B>=0 use `(B+sqrt(B^2+A*C))/A`; for B<0 use the
algebraically identical `C/(sqrt(B^2+A*C)-B)`. The latter protects the
negative-B branch against subtractive cancellation.

The condition t>=0 is sigma<=s. Since the quadratic has only one positive
root, this is equivalent to its value at sigma=s being nonnegative.
At sigma=s, x=b+s*cos(theta)>0, so that condition becomes

```text
sqrt(R^2-1)*sin(theta)-cos(theta) >= b/s,
sin(theta-alpha) >= b/(s*R), alpha=asin(1/R).
```

For R>2.3/0.7, the right side is <1 across the full source support. Thus
the interval is exactly `[alpha+beta, pi+alpha-beta]`,
`beta=asin(b/(s*R))`. Both endpoints have t=0. Within the interval,
t>=0, x>t, and `T=atanh(t/x), Y=log(R*z)` uniquely recover the original
Rindler point. In particular,
`b*t-s*x=-sigma*(b+s*cos(theta))<0`, so `T<atanh(s/b)<1.05`.
The causal cone also gives `b-s <= R*z <= b+s`, hence
`log(.4) <= Y <= log(3.6)`, strictly inside the prior transverse bounds
(-1,1.4). Consequently this coordinate change covers the supported part
of the same ordinary radial face, with no extra temporal or spatial cut.

## Independently Checked Jacobian

At fixed R and b, the inverse coordinate relations are
`s=t+sqrt(z^2+(x-b)^2)` and `theta=atan2(z,x-b)`.
Rindler differentiation gives

```text
t_T=x, x_T=t, z_T=0;  t_Y=t, x_Y=x, z_Y=z,
s_T=(s*x-b*t)/sigma,
s_Y=(s*t+R^2*z^2-b*x)/sigma,
theta_T=-z*t/sigma^2, theta_Y=-b*z/sigma^2.
```

Taking the determinant and using the null relation gives
`det(d(s,theta)/d(T,Y))=-z*(b*x-s*t)/sigma^2`.
Since b>s and x>t>=0, b*x-s*t>0. Therefore

```text
abs(det(d(T,Y)/d(s,theta)))=sigma^2/[z*(b*x-s*t)].
```

The outer radial face has positive orientation. Its directed measure
is `+R*dT*dY`, so the final measure is positive
`R*sigma^2/[z*(b*x-s*t)] db ds dtheta`. The negative coordinate
determinant is NOT a negative face orientation: the substitution uses
the absolute determinant. No normalization was inferred from agreement
with the target. In the Rindler metric the induced density is
`R*sqrt(R^2-1)` and the outward unit normal covector has component
`n_R=1/sqrt(R^2-1)`, independently giving the factor +R. Holding b fixed
in the two-dimensional Jacobian is sufficient: the full transformation
retains b as its third coordinate and has a block triangular Jacobian.

## Exact Per-Source Derivative and TT Contraction

Let `j_n(s)` denote the nth ordinary derivative of the unchanged temporal
bump. Before multiplying by the spatial bump, the per-source scalar is

```text
q_b=-pi*z^3*L/8,
L=j_2(s)/sigma^3-3*j_1(s)/sigma^4+3*j_0(s)/sigma^5,
L_t=j_3(s)/sigma^3-3*j_2(s)/sigma^4+3*j_1(s)/sigma^5,
L_sigma=j_3(s)/sigma^3-6*j_2(s)/sigma^4
        +15*j_1(s)/sigma^5-15*j_0(s)/sigma^6.
```

Here L_sigma differentiates both the explicit sigma factors and
s=t+sigma. The ordinary plane gradient is exactly

```text
q_t=-pi*z^3*L_t/8,
q_z=-pi*(3*z^2*L+z^4*L_sigma/sigma)/8,
q_x=-pi*z^3*L_sigma*(x-b)/(8*sigma).
```

These are derivatives at fixed plane coordinates, not derivatives along
the radial/source-coordinate surface. Only after taking them do we use
the unchanged plane_coordinates Jacobian to obtain the Rindler covector.
The code forms the symmetric face tensor with axis r=1, raises its two
source indices using ward.metric, and contracts every one of the six
observation components with the complete raw Wightman TT bitensor.
The spatial bump appears once in the b weights. The cap observation is
fixed at `(tau,r,Y)=(.7,2.4,.35)` with the original analytic continuation;
the cap source has not been integrated and no cap-width limit is taken.

At each fixed finite R the transformed source domain is compact,
sigma and z are bounded away from zero, and the positive cap width keeps
the continued kernel smooth there. Thus the finite source/face integral
interchange used here does not require an infinite-radius endpoint
estimate. The comparison target is evaluated independently as
`-collapse.boundary_hessian(pair.CAP_POINTS[0],96)`; the order-64 value
provides its separate refinement check.

## Independent Controls

Eight focused tests cover both initial endpoints and nearby excluded
angles at radii 8/16/32/64, null and radial equations, coordinate inversion,
positive measure, source support, both quadratic-root branches, numerical
coordinate differentiation, an independently differentiated inverse
Jacobian, and source-gradient integration against the prior plane jet.
The gradient is also checked at nonzero plane time by 45-digit mpmath
differentiation of the delta-root integral
`-pi*z^3*d_u^2[j(t+sqrt(u+(x-b)^2))/(2*sqrt(u+(x-b)^2))]` at u=z^2.
Serialization controls reject NumPy booleans, nonfinite values, and
non-native tuple metadata. Replay accepts only the existing diagnostic
roundoff policy and rejects changes to raw arrays, provenance, and
substantive diagnostic values.

## Bounded Numerical Results

The predetermined 21-row dry-run passes all six gates. At each radius
the final row has source order 192 and angular order 256. The following
source and angular values are the maximum tensor-norm differences over
the two corresponding edges of the refinement rectangle. The component
column is the maximum of all six relative component differences over
all four edges.

| R | Source refinement | Angular refinement | Largest component change | Difference from unfitted target |
|---|---:|---:|---:|---:|
| 8 | 6.06914e-10 | 5.36831e-14 | 1.02696e-9 | 0.2666293034 |
| 16 | 1.30373e-10 | 3.95780e-13 | 2.22489e-10 | 0.05583245614 |
| 32 | 1.85215e-11 | 4.90867e-12 | 3.32792e-11 | 0.03910580587 |
| 64 | 3.31214e-11 | 2.16549e-11 | 5.53503e-11 | 0.02074370908 |

The order-64 to order-96 target refinement is 1.88948e-12. The unfitted
target tt component is `-0.019540670256122095-0.09352364602244305i`.
The r32 final tt component is
`-0.024014293434677994-0.09399708477962793i`; r64 gives
`-0.021919122769164252-0.0937851100894062i`. These are intermediate
components in the original analytic observation basis, without a
canonical G multiplier; they are not observables or entropy values.

Adjacent finite-cutoff changes are 0.2589561283 (8 to 16),
0.01867110530 (16 to 32), and 0.01831494866 (32 to 64). Their sizes
preclude identifying a qualified finite-radius answer with the target.
No asymptotic tail or convergence rate is fitted.

The new coarse source24/angular32 and source32/angular32 rows fail the
1e-4 comparison to the final r32 result by 0.01858352721 and
0.0003831998433, respectively; they are retained. Subsequent coarse
differences are 9.40532e-5, 1.74960e-6, and 1.66452e-9.
The old ordinary r32 order128-to192 refinement remains
0.0017011951811148833. Its order-192 result differs from the repaired
finite-r32 answer by 0.0002630376356, which itself still exceeds 1e-4.
All relevant prior rows are embedded unchanged with same-cutoff
comparisons, and their original frozen report remains untouched.

The native-JSON dry-run serialized completely, passed a strict roundtrip,
and then wrote its exclusive artifact. All recorded source, protocol,
test, and frozen-input hashes matched before and after that computation.
The eight new tests and the full 29-test compact group passed.

## Final Freeze and Replay Receipt

Both report computations exited 0. The second independently recomputed
all 21 rows, passed JSON serialization and its native-type roundtrip,
then passed the unchanged holographic_report_replay.verify comparison
BEFORE opening report.json exclusively. All six final gates pass. A
subsequent comparison of the saved artifacts with that same helper also
passes. All 17 provenance receipts still match their current files; the
three prior report hashes and review hash match the receipts already
published in the frozen compact-pair results document. All task process
sessions are terminal, and no radial worker remains.

An additional, stricter byte-equality check FAILED and is explicitly
retained as a diagnostic fact. Between the dry-run and fresh computation,
33 raw scalar entries changed by at most 1.35309e-16, and 49 diagnostic
entries changed by at most 9.29702e-16. Metadata and provenance did not
change. Raw arrays passed the existing relative-2e-10/absolute-1e-18
comparison without any relaxed floor; only the existing named diagnostics
use the helper's 1e-14 floor. No comparison policy or qualification gate
was changed to obtain this result. Both original artifacts are preserved,
with distinct byte-level SHA-256 receipts:

```text
dry-run.json 878f7b6fffeac5f52a8cfc8323bcef050eb867df9209896ee42b33c917f3e978
report.json  e56690ebc304c324b05debfcd8d0dfcd6e191eb06a4e4a9b5136b80ac7e3b884
protocol     368e737b7405613795fdbb114a931dead43b201f1a5add7c9c94d8c7ac24bcaa
```

## Reproduction

Run from `/home/rfl/jwst` with the existing system python3. The original
creation commands are exclusive and will refuse to overwrite artifacts:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_radial.py --dry-run data/derived/holographic-bulk-compact-radial-v1/dry-run.json --workers 4
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_radial.py --freeze data/derived/holographic-bulk-compact-radial-v1/dry-run.json --workers 4
```

The second command independently recomputes every row, validates native
JSON serialization, and replays against the dry-run before exclusively
writing the final report. For subsequent read-only reproduction use:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_compact_radial.py --verify data/derived/holographic-bulk-compact-radial-v1/report.json --workers 4
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_compact*py'
```

The default four workers each use one BLAS/OpenMP thread, leaving eight
workers available to the parent. The CLI permits at most twelve workers.
Only the new radial script, its test, protocol, argument, and radial-v1
artifact directory are written by this task.

## Scope

Numerical qualification at these finite radii, even if successful, is
not a proof of infinite-radius convergence or full compact collapse.
Finite-cutoff differences from the target are distinct from quadrature
refinements and are not fitted error bars. No claim is made about cap-eta
removal, full modular integration, entropy, unification, the completed
selected graviton diagram, the full order-G answer, or new physics.
