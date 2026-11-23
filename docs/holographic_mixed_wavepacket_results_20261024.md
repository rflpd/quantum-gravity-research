# Finite-source mixed entropy results

2026-10-24. The previous goal turn made progress on normalized mixed-state
preparation and contour placement. This turn evaluates the actual smooth
source's leading quadratic relative-entropy coefficient. The full
gravitational reconstruction goal remains active and incomplete.

## What is new, and what was already known

The proposed primary-state formula from the last turn is exactly the
October1 four-point interface. The
[independent reconciliation](holographic_mixed_primary_review_20261024.md)
checks its coordinates, two real-scalar Wick pairings, normalization and
the archived OPE coefficient. We explicitly reuse that existing result;
we do not count this rediscovery as a new physical advance.

The new [weighted-source derivation](holographic_mixed_wavepacket_argument_20261024.md)
supplies the position-dependent conformal factors for the smooth finite-T
preparation, reduces its generalized-free four-point function to two
pairwise integrals, and gives a uniform modular-norm bound controlling
its primary limit. The new calculations evaluate that finite-source
coefficient, rather than substituting a primary for the wavepacket.

The observable is Q_T in `D(rho+p d||rho)=p^2 Q_T+o(p^2)`, at G0 for the
fixed real scalar Delta1.5 and interval half-angle pi/4. It is not the full
entropy at finite p, the interacting correction, or the original quench.

## Numerical outcome

| Euclidean source gap T | Finest computed Q_T | Difference from known primary Q |
|---|---:|---:|
| 1 | 0.3587542816760448 | 0.1520856080084438 |
| 2 | 0.2210033467680017 | 0.0143346731004007 |
| 3 | 0.2085299529202924 | 0.0018612792526914 |
| 4 | 0.2069191898474923 | 0.0002505161798913 |
| Primary limit | 0.2066686736676010 | 0 |

The primary value is the previously established formula evaluated at this
angle: `3pi/8-34/35`. The table gives numerical estimates, not certified
floating-point enclosures. It demonstrates why state fidelity alone was
not an entropy-error bound: the T1 state has approximately99.70% primary
fidelity, yet its Q differs by approximately73.6%. At T4 the Q difference
has fallen to approximately0.121%. No rate is fitted and no gravitational
coefficient is inferred from these differences.

All18 prospective grid cases passed all11 gates. The32-worker calculation
completed its row computations in76.21 seconds, with BLAS/OpenMP thread
counts set1. The largest norm-route discrepancy was2.878e-15 against the
independent global-mode norm. The limiting source-refinement changes were
2.668e-9 for the T1 temporal refinement and2.627e-8 for the other joint
source refinements. Modular64->96 changes were below8.0e-16. Those changes
are convergence evidence, not exact error estimates.

The wrong non-conjugated Wick product has a complex discrepancy up to93.1%;
even taking its real part to restore the symmetric real-s integral leaves
up to75.8% discrepancy. The raw wrong half-line value can be non-real and
is not a physical Q. Thus the conjugation control is informative.
Same-side imaginary contamination is
below8.95e-18 scaled. The signed-flow conjugacy check passes.

A saved-array replay recomputes all18 final sums with scalar fsum and both
two-leg contractions at s0 and s+.7 on each of the four coarse source grids.
It passes, with final-sum discrepancy at most1.548e-16 and maximum scalar
contraction discrepancy2.216e-15. This does not independently recompute
every source point on every finest grid. All saved input/array hashes match.

## Analytic control and scope

For T>=1, the conformally weighted source has a uniform total-mass bound,
and the earlier positive-gap argument bounds every zero-time Euclidean
propagator. In the stipulated positive generalized-free modular
representation these give a uniform norm bound for the modular vector.
The bound is conservative: B0 approximately1.86561376434e11,
giving an omitted real-modular-time tail beyond |s|12 no larger than
approximately3.356e-22. The numerical y quadrature covers the full modular
line; this analytic tail bound does not certify that quadrature's error.

At each fixed modular time, the normalized source weights and locations
converge to the primary pair. The integrable uniform majorant supplies
dominated convergence of Q_T under the stated free-field representation
assumptions. This supplies the missing justification that trace-distance
convergence alone did not give. It is not a useful quantitative T-error
bound, an arbitrary interacting-CFT theorem, or an interchange of the
primary limit with the gravitational expansion.

The [completed weighted-kernel/domain model review](holographic_mixed_wavepacket_review_20261024.md)
finds no algebraic error and supplies two substantive proof supplements.
First, a direct all-real-s propagator inequality proves scalar domination
without assuming the modular vector exists. Second, uniformly separated
half-circle products in the common reflection-positive thermal GFF
representation construct that vector through mixed-inner-product
convergence; its L1 embedding identifies the physical reduced functional.
A finite positive C(0) number or unrelated cutoff matrices would not
establish that identification. This completes the argument under the
stated standard GFF reconstruction, not for an unspecified quantum gravity
model. The review also fixes which lower-flowed leg each printed complex
propagator represents; causal continuations must retain those labels.

The review derives the one-sided bound
`D(p)<=2Q[p+(1-p)log(1-p)]`, for0<=p<1, using the existing common-algebra
restriction construction and inverse-BKM monotonicity. Together with
restriction monotonicity this justifies the stated quadratic little-o
expansion. This bound is not an evaluation of the full finite-p entropy
and does not give the earlier tight cubic remainder. No external peer
review or originality assessment is claimed.
The strict L4 probability-remainder certificate from the old work does
not cover alpha=pi/4; the quadratic BKM coefficient here is nevertheless
finite. Do not extend this result to a controlled full entropy at p1.

## Receipts and next work

The [prospective protocol](holographic_mixed_wavepacket_protocol_20261024.md),
[implementation](../scripts/holographic_mixed_wavepacket.py), source arrays
and per-node contractions are retained. All commands refuse overwrites.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 \
 python3 scripts/holographic_mixed_wavepacket.py --workers 32 --out FRESH_DIRECTORY
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_mixed_wavepacket.py --out FRESH_DIRECTORY --replay
```

| Artifact | SHA256 |
|---|---|
| data/derived/holographic-mixed-wavepacket-v1/report.json | ebc323539b6f1a0fa125e5a3bbb49d5f9b1ba836430296c0763be35cfaca50b5 |
| data/derived/holographic-mixed-wavepacket-v1/replay.json | 9c4a9b57374e58ec0d8bba85d091b3cc68f325877f65398242d870137871efea |
| Primary reconciliation review | 609a6c7973a4ab1b0f78c8a4ff4ef8f9f5a92f88255a1b55a8c2f11af4882731 |
| Weighted-kernel/domain review | ebe7d6ae79f44f13128e2d1967d11d9abf2be138e0363377278ea1e237cc30fa |

All owned numerical sessions are terminal and the reviewer is closed.
The new output occupies458748bytes. No dense production ran; its
progress-0672 and manifest hashes are unchanged. This is a metadata
preservation check, not a repeated audit of all dense binary fields.

The new [order-G accounting and decision](holographic_mixed_wavepacket_orderG_20261024.md)
states precisely what remains: interacting four-point/norm response,
fixed-bare-mass versus fixed-physical-dimension conversion, mixed bulk
surface variation, all exchange/matter/surface terms, regulator and gauge.
The free Wick factorization does not survive a general connected exchange.
The same note corrects an overstatement in the frozen argument: the goal
does not mandate fixed bare mass universally. The old static-frequency
benchmark and fixed-physical-dimension correlator branch retain their own
prescriptions; conversion is needed only when comparing those branches.
This correction changes no G0 formula, run or frozen input.
The complete boundary-correlator route and independent termwise bulk
reconstruction must not be added together and double counted.

Next address those interacting/state/surface requirements. Do not spend
another batch repeating this leading coefficient merely for more digits.
The separate published pure-source volume/surface reproduction and full
unfitted replica comparison remain required. No new physics or unified
theory has been established.
