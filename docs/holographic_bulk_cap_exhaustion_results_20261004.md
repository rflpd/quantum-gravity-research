# Actual-Source Cap Spatial Exhaustion Results

October 4, 2026. Goal ACTIVE. See the [protocol](holographic_bulk_cap_exhaustion_protocol_20261004.md),
[numerical argument](holographic_bulk_cap_exhaustion_argument_20261004.md),
[independent analytic review](holographic_bulk_cap_exhaustion_review_20261004.md),
and [report](../data/derived/holographic-bulk-cap-exhaustion-v1/report.json).

## Analytic Progress

For the actual smooth continuum prepared source, the complete corrected
kernel on its physical mixed sheet, the declared leading-primary bulk-only
scheme, and fixed admissible positive cap width, the review establishes

```text
A_eta(X)=H_L[F](X)+J_eta(X).
```

The outer radial face gives H[F]; the small Euclidean horizon tube and
transverse faces vanish; the exact complex-endpoint join J_eta remains.
The cap volume is absolutely convergent. Bounds are uniform over compact
interior observation sets and closed positive eta intervals below the
source gap. They control overlapping spatial corners, allowing any order
or simultaneous exhaustion of the three SPATIAL cutoffs:

```text
|A_(eta,delta,R,L)-H[F]-J_eta|
 <= C_eta [sqrt(delta)+(1+log R)/R+(1+L)exp(-5L)].
```

The constant is not a numerical error certificate. It can grow when eta
goes to zero. In particular, no post-boundary-arrival eta-removal or full
Lorentzian/modular fold is proved by this result. The inherited inverse,
source scheme and normalization remain explicit assumptions, not new
independent conclusions of the sidecar.

## Actual Source Support

The unchanged source maps into |Y|<=1.11270981588. Its bra cap angles lie
in[1.06797495239,2.93938718443] and the ket in the reflected interval
[3.34379812274,5.21521035479]. The analytic disk-image construction proves
these enclosing bounds. Numerical map, disk and independent conformal
derivative controls check their implementation. Thus eta=.35 excludes
none of the actual prepared source.

## Numerical Evidence

At observation(.6,2.4,.35), finite cap width .35 and |Y|<=3, the outer
radial face approaches the unfitted H[F] target:

| Radius | Relative tensor difference |
| --- | --- |
| 4 | .27311625 |
| 8 | .13152843 |
| 16 | .07410932 |
| 32, qualified refinement | .03765085 |

These are cutoff differences, not integration errors or extrapolated
coefficients. At radius32, quadrature72 to96 changes the flux by2.20e-7
relative; source256 to512 changes it by1.94e-8. A coarse source128 rule
fails the original1e-4 refinement criterion and remains in the report.

At inner radii1.04,1.01,1.0025, radial-flux norms are1.1392e-4,
3.0128e-5,5.6075e-6. These horizon faces are compared with ZERO, not the
outer-face H[F] target. Their finest independent refinement is7.0e-15.
The two transverse faces together have norms9.3581e-7,2.3983e-9,
6.5471e-12 at L=2,3,4, with fixed inner/outer radii. Time/transverse
quadrature and source checks agree to6.4e-15 or better for those fixed
cutoffs. Numerical smallness is separate from the analytic tail bounds.

The join is demonstrably retained and nonzero. At inner radius1.01,
outer32,L3, its tt component is approximately-.000694241496. At
inner1.000625,outer64,L4 it is approximately-.000703777137. These are
finite-cutoff J_eta values, not a fitted infinite-domain J and not the
removed-regulator J of the older global batch. Every component and
each complex time face is stored separately.

Complete local flux comparisons against50-digit independently differentiated
geometry, scalar coefficient and source gradient have maximum relative
error3.07e-11. Integrated trace diagnostics stay below1.03e-11. These
checks do not certify all displayed digits.

## Source Discretization and Speed

The proof uses a smooth CONTINUUM source. A fixed quadrature instead
represents a finite collection of source rings (or points before angular
integration), so its smooth-source bounds cannot simply be presumed
uniform as the radial cutoff is removed. Refine the source at each finite
cutoff before invoking continuum exhaustion. The radius32 failure makes
this a tested practical issue, not just a disclaimer.

Factoring the source gradient through integer powers and its unchanged
principal square root gives about2.07x local speedup in the recorded
benchmark, agreeing with the frozen helper to4.30e-19 relative. The old
helper is unchanged. This is not a claim of2x total project speedup.

## Verification and Scope

All15 report gates and complete saved-report replay pass. Nine new focused
tests and eight adjacent finite-fold regression tests pass. The earlier
548-test checkpoint remains recorded; the entire broad suite was not
rerun for this new standalone module. All parent calculation/test sessions
are terminal. The independent reviewer is finalized and closed.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_cap_exhaustion.py --verify --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_cap_exhaustion.py'
```

Report SHA256:
`1b052ebe2114ca5d5af0e8561e916035d4ee541272e23ae4bbb5a61586b3d5a9`.

Frozen review SHA256:
`1715e4f6ce224e56838ae5889bd3e3210dbbb9b76ddfff2f20359023d25482f9`.

The numerical report hashes nine inputs and four primary-source receipts.
The analytic sidecar was finalized separately and is not one of those
report inputs. Its hash above freezes that later evidence. The report and
all fourteen current input/source/review hashes were checked.

No full selected diagram, surface match, complete interacting ledger,
state transplantation, full orderG, novelty, empirical evidence or
unification is established. Next investigate the common-regulator compact
two-vertex fold, with the possibility of collapsing the Lorentzian vertex
first and qualifying the resulting joint cap/initial-face bounds. Do not
silently interchange those limits or replace the original modular domain.
