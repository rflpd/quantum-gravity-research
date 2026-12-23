# A finite requirement near the shifted black-hole threshold

23 December 2026. Internal result for [Project Einstein](project_einstein.md).
The full existence question remains open. The strongest conclusion concerns
every putative spectrum satisfying the hypotheses, irrespective of the
levels chosen in the finite search.

## Conditional bound

At cL=cR=64 assume a modular invariant torus partition function with
one vacuum, no extra chiral currents, ordinary Virasoro characters,
local finiteness and absolute convergence at every positive temperature.
Non-vacuum primary states have integer spin J=h−hbar, dimension Δ=h+hbar,
positive integer multiplicities and

    Δ ≥ 8,      τ = Δ−|J| ≥ 21/4.

Here τ denotes twist. For **each sign of spin** more than 5 × 10^120
primary states counting multiplicities must have

    8 ≤ Δ < 1024,     21/4 ≤ τ < 16/3,     3 ≤ |J| ≤ 1018.

This is an aggregate bound. It does not say that every spin occurs,
that the levels are distinct, or that any theory realizes the premises.

**Gravity dictionary.** With the usual classical AdS3 identification
Mℓ=Δ−c/12 and angular momentum J, the horizon condition Mℓ≥|J|
gives τ≥16/3. Removing Virasoro descendants shifts the primary energy
origin to (c−1)/12=21/4. The latter is a different support hypothesis
motivated by the quantum calculation. See [Chang, Liu and Ma §2.1](https://arxiv.org/pdf/2609.39930#page=7).
The interval between the thresholds is compulsory under the assumptions.
Applying the classical horizon inequality to every primary would fail.
That is not a violation of gravitational censorship in nature. A bulk
interpretation requires additional dynamical information.

## Proof and numerical certificate

Use p=2π, a=21/4, u=h−a/2 and v=hbar−a/2. Thus u,v≥0,
t=u+v=Δ−a≥11/4, J=u−v. Write

    P(l,r) = Σ n exp[−p(lu+rv)]  over non-vacuum primaries
    V(l,r) = exp[p a(l+r)/2] (1−exp(−pl))(1−exp(−pr))
    Z = V+P,        Z(l,r) = Z(1/l,1/r)/√(lr).

The last identity follows by stripping the two eta functions and
using modular S. Independent l,r>0 follow by analytic continuation.
The series is holomorphic on the product of right half-planes, locally
dominated by the diagonal trace at a smaller positive real temperature.
The physical slice r=conjugate(l) determines the two-variable Taylor
coefficients by independent real derivatives. The square roots use
the branch positive on the positive axis. No parity symmetry is needed.

For 0<b≤1/2 let q=b⁻¹ exp[−p(1/b−b)11/4]<1 by log(1/b)<1/b−b.
Then P(1/b,1/b)/b≤q P(b,b). The vacuum is positive, so

    P(b,b) ≤ B(b) = V(1/b,1/b) / [b(1−q)].

For r≥2, 0<l≤r, positivity of u,v gives
P(1/l,1/r)≤P(1/r,1/r). In particular

    P(l,r) ≤ U(l,r) = [V(1/l,1/r)+B(1/r)] / √(lr).

Take d=1/17, e=1/18, R=16 and m=8. Positivity in the dual channel
gives P(d,R)≥L=V(1/d,1/R)/√(dR)−V(d,R). Remove two sets with
a union bound. Overlap can only weaken the conclusion.

1. For v≥1/24, comparing with P(d,m) gives an upper contribution
   A=exp[−p(R−m)/24] U(d,m).
2. For Δ≥1024, (d−e)u+(R−m)v≥(d−e)(1024−a), since R−m≥d−e>0.
   Comparing with P(e,m) gives C=exp[−p(d−e)(1024−a)] U(e,m).
   This handles the entire infinite tail, including equality.

The [Arb checker](../scripts/einstein_tail.py) encloses L>5.5336 × 10^121,
A/L<0.818 and C/L<0.082. Direct subtraction gives
L−A−C>5.54 × 10^120. Each remaining primary contributes at most
one per copy. Here J=t−2v>11/4−1/12=8/3, so J≥3, and
J≤t<1018.75. Thus τ=a+2v<16/3. Interchanging l,r and u,v gives
the opposite sign without identifying its multiplicities with the
first. The proof uses only the original full S equation and positive
terms. No sampled optimizer enters this bound.

## Finite experiments and a failed extrapolation

The [old integer solution](integer_pilot_20261223.md) has 37 of 122
entries below 21/4 and minimum twist close to 4/3. The spin theorem
therefore remains conditional. All nine earlier real controls also
contain forbidden entries. The new search imposed the threshold at
every grid point, including equality. At fixed dimension the old S rows
are affine in J², and the ST rows are affine within spin parity.
Use 0 and floor(t) for S and both parity endpoints for ST. A grid
failure alone would carry no exclusion force.

| Thermal order | Validated S atoms | With b=3/4 and two ST rows | First dimension of latter |
|---|---:|---:|---:|
| 20 | 29 | 32 | 17/2 |
| 40 | 59 | 62 | 49/6 |
| 80 | 119 | 122 | 97/12 |

Each real control was checked with a positive square solve. The P=80
support had enough slack to test the [integer construction](integer_pilot_20261223.md).
As an additional example constraint, round nonzero-spin totals to
even numbers and split equally between opposite spins. Do not require
pairing for the general result. Move dimensions by Newton iteration,
then check a contraction on the entire closed radius 10⁻³³⁰ box.
The [packet](../data/derived/einstein/paired.json) SHA256 is
`0e83f5c6273c002e838405a9320f3d8bcc6f0b270ad906a7576ee37cbbc56bd3`.
The lead found center displacement <5 × 10⁻⁴³⁹ and Lipschitz bound
<5 × 10⁻²⁵⁴. The box has minimum twist >6.49 and gap >8.0833.

A fresh referee received only the packet and conventions. First verdict
was a unique simultaneous solution in the box. Their independent
[replay](../scripts/einstein_referee.py) found displacement <5 × 10⁻⁴³⁹,
Lipschitz bound <1.53 × 10⁻²⁵⁴, and a **failure** of H(i/2)=H(2i).
The difference lies between −221960248 and −221960247 in the invariant
normalization below. Both implementations use Arb. The referee also
replayed the exposed b=2/3 check. The finite solution cannot be a full
spectrum. All entries miss the required low-twist strip. The bound
also excludes every other full proposal missing that strip.

## Independent challenges and related work

A separate theory referee received the proposed bound and temperature
choices without the lead's calculation or verdict. First verdict was
pass. They reconstructed the proof and obtained >5.5489 × 10^120
using rational enclosures. The lead separately implemented that method
in [einstein_rational.py](../scripts/einstein_rational.py). It uses
Machin's identity, alternating arctangents, integer square roots and
the exponential series at x between zero and one after division by 512.
The first omitted term times 42/41 bounds the remaining positive tail.
Nine outward-rounded squarings restore the scale. The same stricter
lower bound passed. This is internal challenge, not peer review.

[Pal, Qiao and Rychkov, Theorem 3.1](https://arxiv.org/pdf/2212.04893#page=22)
already forces accumulation at the shifted threshold in the relevant
regime. [Pal, Qiao and van Rees, Corollary 4.6](https://arxiv.org/pdf/2505.02897#page=23)
gives much more detailed asymptotic information at sufficiently large
spin. Our check makes a finite dimension cutoff and aggregate count
explicit for these parameters. It gives no spin-by-spin asymptotic.
The bounded prior-art review found no matching explicit bound and
cannot establish priority. The [previous literature objections](gap_consistency_20261223.md#priority-and-limitations)
still apply. We did not verify a stronger exclusion of the premises.

## A route from finite witnesses to infinite spectra

Write z=x+iy and H(z) as √y times the sum of the vacuum
exp(2πay)|1−exp(2πiz)|² and primary terms
n exp(−2πyt+2πixJ). Fix one enumeration of all points with rational
x and rational positive y, for example by increasing sum of absolute
reduced numerators and denominators then lexicographic order.

**Criterion.** Full torus consistency under the above support and count
conditions is equivalent to the following statement. For every integer
N≥1 there is a finite spectrum obeying the same support, integrality
and unit vacuum constraints with |H(z)−H(−1/z)|≤1/N at the first N
enumerated points and i2^(−k) for 1≤k≤N. Spectra need not be nested.

* Necessity follows by truncation. If all test and image heights lie
  in [η,Y], use b=min(η/2,1/2). Omitting t>K costs at most
  2√Y B(b) exp[−2π(η−b)K] per difference. Choose K so this is
  below 1/N. The function cutoff in einstein_tail.py returns a
  sufficient integer K. For example N=10 with heights in [1/2,2]
  would need only K=89 by this estimate. That illustrative range
  does not cover the full N=10 dyadic list.
* Conversely, at fixed b=2^(−k) every witness from N≥k satisfies
  P(b,b)≤B(b)+1/[√b(1−q)] by the same positive diagonal estimate.
  The finite earlier exceptions have finite mass too. Thus for each
  fixed b there is a uniform bound C(b). Below t≤K total multiplicity
  is at most C(b) exp(2πbK), with finitely many possible spins.
* Sort atoms by energy with repetitions, padding by infinity. Pass
  diagonally to a subsequence on the one-point compactification of
  the closed support space. Finite limits retain integer spins and
  both inequalities. Collisions add multiplicities. The bound on
  every larger compact interval rules out infinite local accumulation.
  Fatou gives the same exponential bound for the limit.
* On a compact set together with its S image choose a dyadic b below
  the minimum height. The same exponential tail bound with C(b)
  applies uniformly, since the angular phases have modulus one.
  Cut at continuity points of the limiting counting measure. Bounded
  contributions converge and the tail vanishes as K grows. Thus the
  traces converge locally uniformly. The limit obeys S by density
  and T by integer spins. The vacuum persists exactly.

A fresh reviewer independently verified the equivalence, including
collisions at the allowed boundary and escape of unweighted mass.
The explicit cutoff above is an additional sufficient truncation rule
for the forward direction. **We have not furnished witnesses for every
N.** The 122 derivative system is not such a sequence.

## Concrete construction attempt and alternatives

For [Chang, Liu and Ma](https://arxiv.org/pdf/2609.39930#page=12)
try a single scalar first level at shifted energy 11/4 and clearing
cutoff B=3. Their [Table 1 and Eq. 4.18](https://arxiv.org/pdf/2609.39930#page=28)
set T=15, U=3072, initial degree floor(√(aU))=126 and repair cutoff
6148. The [Appendix D estimates](https://arxiv.org/pdf/2609.39930#page=76)
need U+2≤a, whereas 3074>5.25. Even the minimum fixed-cutoff choice
U≥2048 violates it. Stop this transfer of their sufficient estimates.
The seed and parameter substitution do not construct the remaining
spectrum. A reviewer also suggested a possible obstruction involving
a scalar density integral and a specific atom selection rule. Neither
that integral nor the conditional argument was verified. Do not rely
on it as an exclusion.

* The [string-inspired proposal](https://arxiv.org/pdf/2308.01787#page=1)
  has a special seed at Δ=(c−1)/12. Even its formal dimension 5.25
  fails our dimension floor. This tests one model only.
* The [second Rényi calculation](https://arxiv.org/pdf/1006.0047#page=21)
  relates entanglement to the torus partition function. Reusing the same
  trace does not supply independent evidence for our gap. New constraints
  would require additional observables.
* [Relational observables](https://arxiv.org/abs/gr-qc/0110035)
  require an explicit map to boundary charges before they predict
  either cutoff. Keep this interpretive question separate.

## Reproduction

Use the [pinned environment](../requirements-spin-pilot.txt) and the
live AGENTS.md allowance protocol. Only the rational check needs no
third-party packages.

```sh
python scripts/research_quota_guard.py
python scripts/einstein_rational.py
python scripts/einstein_tail.py
python scripts/einstein_threshold.py audit
python scripts/einstein_threshold.py paired --verify
python scripts/einstein_referee.py
for suite in tests/test_{einstein,modular_integer,modular_gap,modular_spin_pilot}.py; do
  python "$suite" -v || exit 1
done
```

For an optional search replay preserve the original examples.

```sh
export OPENBLAS_NUM_THREADS=1
work=$(mktemp -d)
for p in 20 40 80; do
  python scripts/einstein_threshold.py S "$p" --output "$work"
  python scripts/einstein_threshold.py ST "$p" --output "$work"
done
python scripts/einstein_threshold.py paired --output "$work"
```

All 20 tests passed. Independent orders ran in parallel, each with
one BLAS thread. Cumulative solver and verification time stayed under
five minutes of the 30-minute allocation. No paid or outside compute,
outside communication or public release occurred.
