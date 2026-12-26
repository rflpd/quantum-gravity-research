# Spin content of the forced window · E123–130

## What is forced

Assume the [milestone](project_einstein.md) with cL=cR=64, just
Virasoro characters, a unit vacuum, locally finite positive integer
primary multiplicities, thermal convergence, and S,T invariance.
Write a=21/4, t=Δ−a, p=2π and q=exp(−p). Nonvacuum support has
integer J and t≥max(11/4,|J|). In the **open** window
3.76<t<4.74, equivalently 9.01<Δ<9.99, let N_j count primary copies
of absolute spin j, including both signs when j>0. No parity pairing
is assumed for the bounds.

| Spin union | Necessary count | Evidence |
|---|---:|---|
| 0 through 4 | 386,092,497,315,645,051,420,888 | [E122](einstein_occupation_20261226.md) |
| 0 through 2 | 168,700,662,701,762,454,607,558 | E126 |
| 0 or 1 | 113,097,655,770,591,786,585,633 | E126 |

These lower bounds overlap. They cannot be added, divided to infer
fractions, or subtracted to force spin two. The counts allow repeated
dimensions. No individual spin is proved mandatory here. The result
does not establish existence, a CFT, a dual, or evidence for nature.
Under the classical dictionary in [the threshold study](einstein_threshold_20261223.md),
Δ−|J|>7.01 for the first three spins here, above the classical 16/3
threshold. This alone cannot identify the states as black holes.

## Proof and challenge

For each even spin test polynomial P use the crossing equation
V + Σ n q^Δ P(t,J) = 0, where
V=P(−a,0)−2qP(1−a,1)+q²P(2−a,0). If V>0 and the polynomial
is nonnegative off the target, V ≤ Σ M_j N_j, with M_j an upper
bound on the maximum of −q^Δ P over the closed window for spin j.
Use the largest cap, then round up for integer multiplicities. Check
both endpoints in the complement. Thermal convergence justifies the
finite polynomial derivatives. All stored decimal inputs denote
exact numbers. Replays use outward interval arithmetic.

**E123.** The 134 modes are t^m T_m(J/t) L_n^(2m)(4πt) for even m
from 0 to 18, with odd n through 119,59,25,17,13,9,7,5,3,1
respectively. Their Fourier sign is (−1)^(m+n). The
[internal referee](../scripts/review/e123/FIRST_VERDICT.md) derives
this directly from the two Gaussian coordinates and gives an
independent polynomial recurrence. The lead verifies polynomial
positivity by subdivision for each allowed spin below t=78. Above
78, every shifted radial coefficient of the m=0 block dominates
the sum of absolute coefficients of the other blocks including t^m,
using |T_m|≤1. Bound the loss by a mean value enclosure on each
of 512 boxes. The referee used a different join and extrema check
and obtains N_0+N_1+N_2 ≥ 51324620826264809550557.

**E126.** Use the 24 [E54](einstein_spinning_20261226.md) rows
from basis(3), with maximum degree 201. The angular factor is
t^m T_(m/2)(1−2J²/t²) for m=0,2,4. This flips the m=2 sign
relative to E123. All radial terms share D=∏(t−z_i)² over the
last 46 nodes of roots(100). For each of the two weight vectors,
remove D only for the complement sign. Cover all allowed integer
spins below t=12. For t≥12 check each shifted coefficient of
the quotient as a quadratic on the full angular interval [−1,1].
Multiplication by D permits zeros. Use the full polynomial for V
and the loss. The [second checker](../scripts/review/e126/FIRST_VERDICT.md)
shares the E54 row generator. It changes the join to 10, tests
the exact quadratic minima and encloses the extrema of the loss by
derivative signs and residual boxes. It brackets V/max M_j strictly
between each stated integer minus one and that integer. Both reviews
are internal. No external replication or priority claim.

## How finite tests mislead

**E124–125.** Each of spins 0,1,2 can separately carry the entire
window in positive integer examples for the 134 rows and again with
12 extra real S comparisons. Use the difference of
√y cos(2πxJ) exp(−p(yt+a)) at τ=x+iy and −1/τ, with 8x=1,2,3,4
and 8y=4,5,6. Split nonzero spins equally between signs. Search
preconditioned columns with HiGHS, round multiplicities respecting
pairing, then Newton-refine the dimensions. Stored centers and
integer counts suffice to verify existence. In each radius 10^−180
box the approximate inverse C gives L=||I−CJ||∞<5·10^−138 for
the interval Jacobian J and η=||CF(center)||∞<5·10^−254.
Thus η+Lr<r gives a contraction. Check the support on whole boxes.

Hold the part below Δ=cut fixed. For the unscaled S comparison
the two omitted channels together have magnitude bounded by the sum
of √y U(b) exp(−p(y−b)(cut−a)) over the two heights. Here b=1/2,
U(b)=vacuum(1/b,1/b)/(b−exp(−p(1/b−b)11/4)) comes from diagonal S
and the gap as in einstein_tail.mass. This allows any admissible
positive tail. All six examples fail.

| Rows | cut | Reserved (x,y) | Absolute residual exceeds | Tail below |
|---|---:|---|---:|---:|
| 134 | 24 | (1/4,3/4) | 6.51·10^16 | 1.258·10^16 |
| 146 | 32 | (5/16,11/16) | 3.16·10^18 | 1.532·10^15 |

**E127–129.** The 24 rows alone admit positive real examples with
only 0 or only 1 in the window. Combining all 170 rows on 4,215
sample points suggested an exclusion even without spin restrictions.
The first witness fails at t≈18.84208, J=18. Adding the common
roots repairs that point. Both witnesses fail at t=10.25, J=8.
The far tail cannot explain this. For t≥120 set b=√(a/120).
Bound each shifted term of degree k by its absolute coefficient
times (k/(ep(1−b)))^k, with the k=0 factor one. Multiply by
U(b) exp(−p(a+(1−b)120)). The angular evaluations cost at most
4 U(b) exp(−p(a+(1/2−b)120)) times the sum of absolute angular
weights. Total absolute cost is below 2.18·10^−35 in each case.

At t=79.525, J=14 the second witness has a negative contribution.
For d=√(a/(t+|J|)), r=√(a/(t−|J|)), use two-temperature S.
Bound the dual primary sum by the diagonal at 1/r since d≤r,
and discard the subtracted vacuum. Multiply the resulting bound by
exp(π(d(t+|J|)+r(t−|J|))) to bound one signed multiplicity.
This reduces the loss estimate from about 0.0078 to 0.00284,
still above the vacuum near 0.000054. Neither estimate says that
such a population can be realized.

**E130.** Restore missing intermediate spins 5 through 23 at
half-step t values from 34.5 through 99.5, and (10.25,8), for
6,678 sampled columns including the original grid. Use a scaled
HiGHS interior point search to choose supports only. In the saved
JSON each pair is (100t,|J|), and keys specify allowed spins inside
the window. Rebuild all 170 rows without the search preconditioner.
Arb solves the square systems for the masses n exp(−pΔ) at 640
decimal digits and certifies strict positivity. These are real
weights with no integer guarantee. The spin-zero-only search ended
with solver status 4, inconclusive.

| Allowed spins | Window weight in primary units | Residual at (5/16,11/16) |
|---|---:|---:|
| unrestricted | 2.82104·10^24 | 2.88584·10^18 |
| 0,1 | 2.17157·10^24 | 4.89939·10^18 |
| 1 | 2.38747·10^24 | 6.37561·10^18 |

The spin-one example has just t=4 in the open window. A linear
combination of the 170 rows therefore cannot force a scalar there
by positivity alone. All three fixed prefixes below Δ=32.001 fail
the extra S comparison even with arbitrary admissible tails
(cost <1.53·10^15). This row was already used to challenge E125
and was omitted from the 170. Rejection concerns the specific
prefixes only. A fresh challenge must reserve a different row.

## Replay

From the project root under the AGENTS.md guard and watcher, in
the pinned bootstrap environment, assertions enabled, run in Bash

```bash
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_occupation_spin.py
python scripts/review/e123/review.py
python scripts/einstein_occupation_controls.py
python scripts/einstein_occupation_controls.py --extended
python scripts/einstein_occupation_common.py
python scripts/review/e126/review.py
python scripts/einstein_occupation_failed.py
python scripts/einstein_occupation_joint.py
python -m unittest tests/test_einstein_{occupation_spin,occupation,rotation,first,population,angular}.py
```

The 26 targeted tests passed on the host. The saved packets verify
the conclusions without rerunning the exploratory optimizers.
