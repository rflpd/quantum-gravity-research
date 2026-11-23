# Mixed-state preparation results and next decision

2026-10-24. The preceding user-facing turn explained the app goal controls;
it did not advance the science. This continuation makes concrete progress
on the old active objective's state-dictionary/alternative-preparation
requirement, consistent with the approved broader reassessment. The full
bulk reconstruction is still incomplete.

## What changed

After rejecting an exact compact/gapped PURE-source identification, we
constructed the explicit positive MIXED ensemble
`(P0+lambda |v><v|)/(1+lambda Z)`. It is exactly the affine vacuum/excited
mixture in probability `p=lambda Z/(1+lambda Z)`, including after restriction
to a subsystem. The specified smooth Euclidean insertion produces a
one-particle wavepacket; a controlled long-time limit approaches the global
primary. At finite time the wavepacket is not silently replaced by the
primary, nor is the static benchmark substituted for the original quench.

We also derived the normalized modular four-insertion kernel for the mixed
tangent, and mapped the ACTUAL source support into its thermal-circle
coordinates. This supplies an explicit contour and a support condition to
check before doing a new bulk calculation. It does not reproduce the
published pure-source graviton volume or surface contribution.

## State preparation and independent normalization

All36 prospective mode/time-grid cases were saved. Two independent routes
to the wavepacket norm, the global-mode expansion and a direct cylinder
two-point integration, agree to maximum relative2.606e-15 on the finest
grids. The final time-quadrature change is5.211e-15. These are numerical
agreement/convergence results; they are not certified integration bounds.

| Euclidean gap T, in AdS units | Estimated primary fidelity | Estimated global pure-state trace distance | Rescaling to unit primary amplitude |
|---|---:|---:|---:|
| 0.5 | 0.977756910619 | 0.149141173 | 137.296 |
| 1 | 0.996997884984 | 0.054791560 | 290.656 |
| 2 | 0.999945036257 | 0.007413754 | 1302.628 |
| 3 | 0.999998993311 | 0.001003339 | 5837.975 |

These are finite-sum/quadrature estimates. With exact time integrals and
truncated norm Z_N, the rigorous mode-tail bracket is
`1/(Z_N+tail_N)<=F_primary<=1/Z_N`; the table's finite-sum fidelity
slightly overestimates the full fidelity, while its distance underestimates
the full distance. The quadrature uncertainty is not interval-certified.
For the mixed density at probability p, multiply the displayed trace
distance by p; restriction cannot increase it. This controls bounded
measurements. It does NOT provide an error bar for an unbounded modular
Hamiltonian or its entropy Hessian. The increasing source rescaling is
explicitly retained rather than claiming a cost-free primary limit.

There is an analytic exponential bound on the omitted mode norm. Its
largest N64 value is1.065375e-54. A representation caveat is preserved:
the original binary64 report stores zero for T3,N64. The actual bound is
positive,4.69797553865312e-337. The supplement recomputes all36 bounds at
80 decimal digits and stores their decimal strings and logarithms. No
frozen original result or gate was overwritten. The main all-gates-pass
result must not be read as certifying an exactly zero tail.

## Entropy paths and numerical controls

Eight finite Schmidt controls retain their exact finite norms, including
visible cutoff effects. The normalized ensemble and orthogonal-flag
purification identities agree within3.444e-16. The exact cross-cut Hessian
formula needs a normalization subtraction of1/2; omitting it produces the
expected0.5 discrepancy.

The affine mixture, the normalized linear-insertion path in lambda, and
the explicitly Wick-ordered cross-cut exponential have different ordinary
entropy curvatures. The two mixed paths expressed in p have the same
relative-entropy Hessian but different acceleration contributions to
ordinary entropy. Their difference ranges from2.8815 to6.1084 in these
finite controls. The largest finest-step scaled curvature discrepancy is
2.083e-6; the density-acceleration discrepancy is6.259e-8. All11 predeclared
pilot gates pass; execution exit0. A scalar-fsum saved-array replay of
all8 partial traces and36 coefficient norms passes, worst4.343e-16.

The Wick-ordered example is not asserted to equal an unrenormalized
ordinary boundary bilocal exponential. Same-half contractions change its
second-order density. The exact polynomial ensemble avoids that ambiguity
by specifying the density operator directly. Its formal logarithm would
require higher source vertices to cancel unwanted exponential terms.

## Modular kernel and actual source support

The supplement derives a finite-regulator identity using weight
`pi/(2 cosh^2(pi s))` and `M=rho^(-1/2) R rho^(-1/2)`, with the proper
normalization subtraction. It gives an explicit ordered four-insertion
trace, not a source-label substitution into the published local pure
double-trace formula. Eight finite-matrix cases verify that trace identity
within8.142e-16 and its integrated BKM metric within6.468e-16. All5
supplemental gates pass, exit0. These finite controls include negative
thermal powers; their success does not justify such powers in continuum QFT.

For the actual interval `R=tan(pi/8)`, a sufficient uniform positive-gap
source condition is `T>2 atanh(R)=0.8813735870195429...`. Therefore the
T1,2,3 preparations pass this condition. T0.5 has an open set of source
points that fails it; this is not itself a proof of a divergent Hessian.
An analytic geometric inequality provides the uniform statement. A
separate96-time/256-angle sample supports the algebra and replays exactly.
No pointwise sampling is substituted for the analytic support argument.

## Evidence, review and reproducibility

- [Frozen preparation argument](holographic_mixed_preparation_argument_20261024.md)
  and [prospective protocol](holographic_mixed_preparation_protocol_20261024.md).
- [Modular-kernel derivation and supplemental protocol](holographic_mixed_modular_kernel_20261024.md).
- [Actual source-support derivation](holographic_mixed_source_contour_20261024.md).
- [Completed separate model contour review](holographic_mixed_preparation_contour_review_20261024.md).
  It found no fatal algebraic issue, verified the continuum mode-tail
  argument and support inequality, and identified the limits of transfer
  from the published pure-source calculation. This is model scrutiny,
  not external peer review or an originality assessment.

The review and parent examination of the archived paper identify a further
surface limitation: its eqs(2.22)-(2.24) use the fact that the averaged null
energy operator annihilates the vacuum in a differentiable pure-state
interference term. The mixed tangent instead contains a matrix element
between excited states, which need not vanish. Its surface displacement
therefore needs its own derivation; no contradiction with the first law
or a proved different displacement is inferred. Equation(4.68) also keeps
a bulk stress term whose matter-diagram cancellation the paper leaves
uncomputed. These are explicit obligations for the old full goal.

The frozen modular supplement has one wording correction, documented in
the review: the FULL UNCENTERED kernel is pointwise nonnegative because
M>=0. The centered kernel and individual blocks/diagrams need not be.
At a regulator, C(s)<=C(0) gives a useful exponential real-time tail bound;
the continuum next step must prove C(0)/Z^2 is uniformly finite. The source
proof also applies to independently integrated bra/ket points, as the
review explains; it does not require every pair to be its own reflection.

| Artifact | SHA256 |
|---|---|
| mixed-preparation-v1/report.json | f4f02ddf0adc3efb68b7ad4b49a89b7bd6664de3c3f688c1b1526d44ff11ec01 |
| mixed-preparation-v1/replay.json | 4cf2d53886dd7a67407810a2f37db9e2b4e868632b8b0d95920b055c663ed981 |
| mixed-modular-kernel-v1/report.json | 098a2a4cbf7fe8ff1d2fee0e947060369fca89e11448d27c5b8464cc11678161 |
| source-support-audit.json | 6e4566f9a7c5f79cb0e2cdff5fceee85dd26d53c00362c7b372f83d5b1269871 |
| source-support-replay.json | b7b5b782a846c94f3e57b02734d59239fa3661379737c6b3be5588c03aa1dc64 |

Output directories are under data/derived/holographic- with the respective
suffixes above. All scripts refuse overwriting their outputs:

```
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_mixed_preparation.py --out FRESH_DIRECTORY
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_mixed_preparation.py --out FRESH_DIRECTORY --replay
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_mixed_modular_kernel.py --out ANOTHER_FRESH_DIRECTORY
python3 scripts/holographic_mixed_source_support.py --out FRESH_REPLAY_JSON
```

The latter two scripts use the preserved parent results as explicit inputs;
the support script replays the saved post-derivation geometry audit. Their
receipts bind those inputs. All numerical sessions are terminal and the
reviewer is closed. No dense field production ran in this turn. Its saved
progress-0672 and manifest hashes remain unchanged; this is not a new full
binary-field audit. The two new output directories total about234KiB.

## Decision and exact next task

GO for a leading G=0 mixed modular calculation at T1,2,3 in the fixed
interval. First derive its conformal source weights and full generalized-
free four-point integrand, with a real-modular-time tail/domain estimate.
Then evaluate it without fitting the old replica coefficient; test the
primary limit only with a separate uniform entropy-control argument.
This is an explicitly labeled static benchmark, not proof that the original
quench target has been reconstructed.

An [exploratory primary-limit kernel candidate](holographic_mixed_primary_kernel_candidate_20261024.md)
now supplies a specific equation for the next independent challenge.
SymPy integrated that proposed expression, but its physical dictionary
and Wick/contour derivation have NOT yet received independent scrutiny.
It is not included among this batch's validated results. Check it before
using it as a primary-limit or order-G normalization target.

At order G, the normalized tangent still needs interacting Rg, reference r,
and norm derivative Zg. The term `2 Z0 Zg Qp0` is required when translating
the lambda coefficient to fixed probability. None of those physical
coefficients was computed here. The actual-state published graviton
volume AND surface reproduction, full metric/shape/matter/counterterm/
gravitational-entropy ledger and unfitted replica comparison remain open.
The approved strategy also retains its string/relational comparison.

The active goal has not been completed, paused or blocked. This is a
state-preparation and contour advance, not a discovery of new physics.
