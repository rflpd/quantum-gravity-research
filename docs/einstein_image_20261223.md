# Project Einstein E11–E13, 23 December 2026

## What changed

The same integer spectrum can pass 122 thermal, angular and ST
equations and 60 low-spin inequalities. It still fails one of the
equations from which the inequalities were derived. Keeping the 167
original rational levels and allowing *arbitrary real multiplicities*
cannot fix the 45 exact projection equations together with the 122
old ones. The unique solution requires three negative multiplicities.
A separate two-temperature example has all positive weights.

This isolates a limitation of replacing the transformed primary
signal by an error bound. It decides neither existence nor exclusion
on the full domain. The integer example has slightly displaced levels.
The real reweighting obstruction concerns the exact rational support
only. The two supports differ, so this is not a comparison changing
only temperature count. No conclusion about a complete CFT, a dual
gravity theory, or nature follows.

## E11. Shared inequalities

Use [E9 conventions and assumptions](einstein_feedback_20261223.md).
Write p=2π, a=21/4, g=11/4, t=Δ−a, s=b²+x² and y=b/s. Let P_j
denote the parity average for j=1,2 and the scalar trace for j=0.
A unit of total pair multiplicity contributes exp(−pbt)/2 to its
corresponding signed spin. The scalar contribution has no factor 1/2.
Every test here is even in spin. The constructed counts are even for
each positive absolute spin, with equal counts for the two signs.

Let m_j be the transformed vacuum Fourier integral minus the direct
vacuum coefficient as in E9. With L=b+1/(4b) and M from E9 set

    u(x) = M exp[−pg(y−1/L)] / √s
    E = ∫ u(x) dx
    F = ∫ 2[1+cos(px)]² u(x) dx.

All integrals run from −1/2 to 1/2. The same remainder function
bounded by u enters every projection. Since 3+4cos(px)+cos(2px)
equals 2[1+cos(px)]², the errors r_j=P_j−m_j obey

    |r_j| ≤ E for each j
    |3r_0 + 4r_1 + r_2| ≤ F.

The separate bounds would give 8E for the last combination. At b=3/4
and 4/5 the factors 8E/F are respectively 69.0735 and 41.3331 to the
shown precision. These gains apply to this linear combination only.

The two sets of k=40b are {30,32} and {17,…,30,32}. Keep the 122
[E2 equations](einstein_threshold_20261223.md) and add three *proposal*
equations per temperature fixing P_j to rounded 43-digit centers.
The centers are sufficient only if all actual bands are checked. No
exclusion could follow from failure to attain them. On a proposal
grid Δ=i/12 with integer absolute spins, solve for w=N exp(−pΔ)
where N is the total count. Retain only atom coordinates and recompute
all real weights with explicit Laguerre coefficients in Arb. Then
round counts to positive integers per sign and vary the dimensions.
The verifier uses the full Jacobian on boxes of radius 10⁻³⁰⁰ and
checks all bands on the entire box. See [the contraction method](../scripts/modular_integer_verify.py).

| Temperatures | Levels | Bands | Contraction upper bound | Largest fraction of allowed error |
|---|---:|---:|---:|---:|
| 2 | 128 | 8 | 3.15 × 10⁻²²⁴ | <2.45 × 10⁻³⁸ |
| 15 | 167 | 60 | 1.06 × 10⁻²²² | <2.29 × 10⁻²¹ |

Small fractions are expected because the proposal targets lie near
the centers. They are not evidence that the omitted signal is small.
A fresh internal referee independently certified the 167 equations
with a recurrence and 650-digit ball arithmetic. First verdict pass,
root displacement <5 × 10⁻⁴³⁴. That review took the decimal targets
as given. It did not derive the bands.

**Failures and fixes.** At 400 digits the initial 4,039-atom search
and 7,315-atom refinement returned unknown status. Alternative LP
methods and a stopped phase-I trial gave no reliable answer. The
first normalized matrix had a smallest singular value about 4 × 10⁻²³.
In exact whitening the columns are orthonormal before normalizing
each row of length at most one, so the final minimum must be at
least one. At 680 digits the minima exceeded 2.78. Reject a search
matrix below 0.99. The long real validation at 980 digits and count
initialization at 850 digits gave inconclusive enclosures. Raising
precision to 1450 and 1580 respectively resolved them. The files
shared-short.json and shared-dense.json preserve the two early failures.
Search can vary across numerical environments.

## Withheld scalar test

The larger integer packet was frozen in ee1c7bf. For an atom define

    K_m(b,Δ,J) = ∫ exp(−pty) cos(pJx/s) cos(pmx) dx / √s.

The full projected condition is P_m−m_m = Σ N K_m for primaries.
For m=0 and b=3/4 the image sum is about −7.889190053 × 10¹².
The direct side minus this image is positive, between 7.88 × 10¹²
and 7.90 × 10¹². This is 1.85% of E and about 2.3114 parts per
million of the scalar trace itself. The mismatch holds throughout
the integer box. It is a deterministic residual, not observational
significance. This test is now exposed.

## E12. Can the same rational levels be reweighted?

For each of the two original supports, write B for the square system
with the first 122 tests followed by the direct Fourier rows. Let w
solve the rounded system, D=diag(w), U insert a vector in the last
rows and c denote the decimal targets. If the corrected weights are
Dz, the projected image contribution is Hz, where

    H[(k,m),i] = w_i exp(pΔ_i) K_m(k/40,Δ_i,J_i).

For the vacuum vector m and response R=D⁻¹ B⁻¹ U the exact system is

    (I−RH) z = 1 + R(m−c).

This follows by subtracting the direct system and solving for the
change in weights. No expansion assuming small image size is used.
The lead enclosed B solves at 1450 digits, integrated each image
using Arb complex quadrature, and bounded the inverse of A=I−RH.
For fixed approximate inverse Q, δ=‖I−QA‖∞<1 proves regularity.
For trial z₀ and right side v the error is at most
‖Q(v−Az₀)‖∞/(1−δ). Take the maximum of the *upper endpoints*
of absolute errors. An initial implementation took a maximum of
overlapping balls. That could understate the bound. The corrected
rerun below supersedes it and retains the signs.

| Support | δ upper bound | Maximum absolute error in z | Negative entries |
|---|---:|---:|---:|
| 128 levels, two temperatures | 5.03 × 10⁻⁵⁰ | 1.37 × 10⁻³⁹ | 0 |
| 167 levels, 15 temperatures | 6.82 × 10⁻⁴⁶ | 4.03 × 10⁻³⁶ | 3 |

All short weight ratios lie in (0.953,1.075) with less than 2.27%
of each band's allowance used. This solution has real counts. On the
larger support the negative entries are (Δ,|J|)=(178/12,9),
(189/12,4), (338/12,21). The first normalized weight lies between
−7.36 × 10⁻⁶ and −7.35 × 10⁻⁶. Since all rows are even under spin
reflection, different allocations between the two signs cannot repair
a negative total on these levels. Other dimensions or additional
levels could change the result. No continuous-support separating
functional has been certified.

An independent internal referee took just the rational nodes and the
equations. First verdict infeasible, with the same three negative
entries. The referee used a full uneliminated matrix, 350-digit Arb,
896-point Gauss–Legendre integration with a Chebyshev tail bound and
a verified inverse defect below 1.801 × 10⁻²²¹. The independent signs
also agreed at 768 nodes. The two codes share an arithmetic library.
Neither is external peer review.

## E13. Three replacements remove the sign obstruction

Keep all 167 exact equations. Form the 294 additional levels obtained
by changing an existing numerator i by ±1 at its original spin, keeping
the gaps and removing duplicates. A floating point search in the old
basis proposed no single exchange. A linear program minimizing the sum
of rescaled added coefficients proposed the following replacement.
There is no proof of minimality. Entries are (12Δ,|J|). New levels
are neighbors of retained or original nodes, without a prescribed
pairing to the removed nodes.

| Removed set | Added set |
|---|---|
| (189,4), (234,0), (338,21) | (163,3), (176,4), (289,17) |

The [new support](../data/derived/einstein/exchange.json) gives
**167 strictly positive real multiplicities**. In particular, the
previously negative (178,9) becomes positive. Multiplicities depend on
all the levels simultaneously. Two verification paths agree.

* The lead reused the E12 referee quadrature with 896 nodes and
  verified a full inverse defect below 3.08 × 10⁻²²¹. Total real
  multiplicities N exceed 1.40 × 10²⁰ at each level.
* Separately the lead recomputed all image integrals by complex
  quadrature and the reduced system. Here the preliminary diagonal D
  can be signed. Check the *product* Dz. Every final normalized weight
  exceeds 2.67 × 10⁻⁸⁹. The inverse defect is below 6.66 × 10⁻⁴⁷.
  All 60 bounds hold with less than 27.3% of each allowance used.

These are separate numerical methods applied by the lead to E13.
The blind referee verdicts concern E11 and E12. Independent review of
the replacement itself remains open. With strict positivity, invertible
matrix, strict gaps and strict bands, the positive real solution persists
for sufficiently small dimension changes by continuity. Integrals are
continuous in dimension on these compact x intervals. No explicit
perturbation radius is claimed. The support ranges from Δ=97/12
to 69 with maximum |J|=40 and minimum twist 70/12. It lacks the E7
high-spin tower. It cannot be a full solution.

**Decision.** Any linear exclusion using only these equations, these
bands, the specified support restrictions and nonnegative real weights
would contradict this example. Do not fit more isolated temperatures
as evidence of gravitational physics. The integer spectrum passed the
bounds but failed an image equation. The corrected real spectrum passes
the 167 equations but has no integrality certificate. Neither example
implements full modular invariance.

## Replay

Use the same Python 3.14 environment and python-flint 0.9.0 as E10.
Run with assertions and follow AGENTS.md throughout. NumPy and SciPy
are needed only for the proposal searches. The repository stores all
necessary inputs. An unknown or low allowance stops further calculations.

```sh
python scripts/research_quota_guard.py
python scripts/einstein_shared_verify.py
python scripts/einstein_shared_check.py data/derived/einstein/shared-integer-15.json
python scripts/einstein_shared_referee.py
python scripts/einstein_shared_probe.py
python scripts/einstein_image.py 2 15 exchange
python scripts/einstein_image_referee.py
python scripts/einstein_exchange.py
python tests/test_einstein_shared.py -v
```

Optional proposal reproduction, writing only to a new directory.
Integer refinement below starts from the frozen rational support.

```sh
work=$(mktemp -d)
python scripts/einstein_correlated.py short "$work/shared-2.json"
python scripts/einstein_correlated.py long "$work/shared-15.json"
python scripts/einstein_shared_integer.py 15 "$work/integer.json"
python scripts/einstein_shared_check.py "$work/integer.json"
python scripts/einstein_exchange.py "$work/exchange.json"
```

The final seven shared-spectrum tests and 30 earlier related tests
passed. The local batch stayed within 1800 cumulative solver seconds,
including failed searches, replays and referee computations. Replay
the earlier tests with the same environment.

```sh
python -m unittest tests/test_{einstein_feedback,einstein_joint,einstein,modular_integer,modular_gap,modular_spin_pilot}.py
```
