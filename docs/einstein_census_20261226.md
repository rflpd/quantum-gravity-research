# A finite middle interval determines five exact low counts

26 December 2026 · [Project Einstein](project_einstein.md) · E84–85

**Conditional theorem.** For any solution of milestone 1, its
primary data in **8.25 ≤ Δ < 125.25** determine the number of
primary copies separately at each signed spin −2, −1, 0, 1, 2 in
**8 ≤ Δ < 8.25**. In fact 234 complex trace differences of the
middle data and known vacuum suffice, with absolute input error
at most 10⁻²¹ in each component. No data at Δ≥125.25 are needed.
Different solutions with identical middle data have identical
counts in the low interval. This does not locate their individual
dimensions or even determine the number of distinct dimensions.

This is an inverse result. We lack the middle data of an actual
solution. Neither a proof of existence nor a numerical value for
the spin-two population follows. [E68](einstein_reconstruct_20261226.md)
used an infinite high-spin sector to recover the whole trace.
Here we ask for much less output and need only a finite input.
No assumption pairing opposite spins is needed.

## Conventions

Take cL=cR=64, Virasoro only, one vacuum, no other currents,
integer J, positive integer multiplicities N for nonvacuum
primaries and t=Δ−a≥max(11/4,|J|), a=21/4. Assume local finiteness,
convergence at every y>0 and full S and T invariance. Set p=2π.
For z=x+iy the reduced invariant is

    F(z) = √y Σ N exp(−pyt + ipJx).

Include the four vacuum terms with t=l+r−a, J=l−r, signed
weight (−1)^(l+r), l,r∈{0,1}. For E85 decompose F=L+K+H.
L contains nonvacuum t<3. K contains the vacuum and 3≤t<120.
H contains t≥120. The cut at 3 here is open on the low side.
The [E81 ceiling](einstein_two_20261226.md) includes t=3.

## E84 · Direct limit and a finite control

First consider a general cutoff T and suppose the **entire**
complement of the unknown low band is supplied, including any
vacuum. Denote it by A. Let |J|≤k cover the low band and m=2k+1.
Choose n a positive multiple of m². At each b=0,…,m−1 use

    x_n = n/(1+n²),   y_n = 1/(1+n²),
    z_{b,±n} = b/m ± x_n + i y_n.

All four points for ±n, ±2n at fixed b have identical F. Indeed
reduce b/m=h/q. Take a matrix with top left h, bottom row (q,d)
and determinant one. Its action is h/q−1/[q(qz+d)].
Preimages of the four points are (∓n+i)/q²−d/q and the analogous
pair for 2n. They differ by integers since q divides m.

Average A over ± at each b and take the 2n average minus the n
average. Its discrete Fourier coefficient at J (negative phase,
normalization 1/m) is real and equals the sum over low copies
of that signed spin of

    f_n(t,J)−f_{2n}(t,J),   f_n=√y_n exp(−py_n t) cos(pJx_n).

There are no aliases among the low spins. If the interval enclosure
of the kernel is positive, division encloses the integer count.
Multiplication by 2n gives the exact count in the limit, by uniform
convergence of the rescaled kernel to one on the compact band.
All phase signs refer to the displayed convention.

The [control](../scripts/einstein_census.py) uses the modular square
lattice with t=(a²+b²)/2, J=ab for integers a,b, unrelated to our
central charge. Its invariance follows from two-dimensional Gaussian
Poisson summation as in E68. Give the estimator just t≥2, with
the origin among the unknown low states. Sum in r=a+b,s=a−b of
equal parity. Then t=(r²+s²)/4, J=(r²−s²)/4. The two-coordinate
tail beyond absolute cutoff D is bounded before multiplying by √y by

    4 exp(−c d²)/(1−exp(−c(2d+1))) · (1+√(2/y)),
    c=πy/2, d=D+1.

This uses a geometric tail on either coordinate and a Gaussian
integral on the other. At n=36 the recovered counts for −1,0,1
are 2,5,2 with radii below 0.020,0.082,0.020. Direct enumeration
of a²+b²<4 agrees. Halving the high multiplicities preserves
integrality by pairing (a,b) with (−a,−b). It forces the scalar
count strictly between two and three. No integer low completion
can fix it under these assumptions. At c=64 and small y_n the
absolute trace bounds can grow exponentially in n², motivating E85.

A separate exact criterion avoids confusing the counts with a
sufficient test. For any given tail A let Pz=z/(1−z)=STS z
as a projective action. If a modular completion exists then

    lim_{n→∞} A(P^n z) = F(z).

The omitted finite band is O(√Im(P^n z)), tending to zero.
Conversely, if this limit exists everywhere and its difference
from A is an admissible finite low trace, the resulting trace is
P-invariant by shifting n and T-invariant by integer spins.
Since TPT acts as S this suffices for full modularity. The five
counts alone do not verify that limit or its admissibility.

## E85 · Finite inverse at ordinary heights

In row order i=0,…,25 outermost and k=0,…,8 innermost use

    x=k/16,  y=1/2+3i/100,  (u,v)=(−x,y)/(x²+y²).
    D=K(u+iv)−K(x+iy)=L(x+iy)−L(u+iv)+H(x+iy)−H(u+iv).

All heights are between 1/2 and 2. For v use x≤1/2 and
1/2≤y≤5/4. Multiply the first three [weight columns](../data/derived/einstein/census-weights.json)
by Re D and the last two by Im D and sum over rows. The targets
in order are

    N₀, N₁+N₋₁, N₂+N₋₂, N₁−N₋₁, N₂−N₋₂.

Round each to the nearest integer, check positivity or zero and
the required parity, then combine sums and differences. Equivalently
enclose each signed population and intersect with nonnegative
integers. The stated input error is on the differences including
the vacuum. Ordinary machine precision does not suffice.

### Discovery and proof

For discovery only, approximate the low kernels as polynomials
in height times √y exp(−py·23/8). For each angular harmonic,
form the direct-minus-image feature matrix A using the first
23 Chebyshev polynomials at (4y−5)/3. A column of weights w
should reproduce evaluation of the polynomial factor at height
zero for the selected spin and zero for the others. The numerical
proposal uses A(AᵀA)⁻¹ on this target. At orders 20 and 21 the
conservative low errors exceeded one count. At 22 they were about
0.20. Higher orders traded low error for larger input amplification.
Use 23 and take the printed decimals literally. No rank or optimality
claim for the floating proposal enters the proof.

1. **Low spectrum.** Set t=(23+z)/8, |z|≤1. At each height y
   expand exp(−pyz/8) through degree 59. Sum the weighted coefficients
   of the two sides first for each spin. Subtract the integer
   target from the constant. The sum of absolute coefficients
   bounds the polynomial error. Add for each point the absolute
   weight times √y exp(−py·11/4)(py/8)^60/60!. This covers every
   energy, including both boundary limits. Cosine is even, sine
   is odd. Multiply the largest per-copy error by the total low
   population ceiling U(1) exp(6π)<6.472×10²² from the
   [self-dual derivative](einstein_rank_20261226.md). Here U
   bounds the unnormalized phase-free primary sum. The lead
   checker gets less than 0.008 of a copy in all five outputs.
2. **All higher levels.** At b=0.21 bound the primary trace
   by U(b) using S, the known vacuum, the gap and U(1). For
   either height y the t≥120 trace has modulus at most
   √2 exp(−p(1/2−b)120) U(b). Charge twice this bound times
   each column's absolute sum. This costs below 0.000003.
3. **Input.** Each absolute column sum is below 8×10¹⁹, so
   adversarial errors cost less than 0.08. The combined error
   is below 0.09, leaving substantial room before 1/2.
   The code uses ball arithmetic for additional numerical error.

The [isolated internal review](einstein_middle_referee_20261226.txt)
received the assumptions, row definitions, raw weights and input
tolerance. Its independent 320-bit implementation uses 50 terms,
all signed spins directly, a tighter population bound from the
derivative and separate tail costs at each height. Upper bounds
on total errors in the five columns were 0.078481, 0.048536,
0.029896, 0.029702 and 0.036273. This checks the mathematical
inverse. It does not validate any particular middle spectrum.

## Adverse cases and the size of the required change

Use only the middle of each example, with the known vacuum.
A negative output below the certified error allowance excludes
**every** modular completion keeping this middle. The estimates
below are contradictions under a proposed completion. They are
not populations of actual negative states.

* [E58](einstein_strip_20261226.md) gives a scalar output below
  −2.41×10⁴⁵, enclosing all supplied 10⁻²²⁰ energy boxes.
* [E82–83](einstein_graft_20261226.md) give a scalar output
  below −6.4×10⁴⁴ **uniformly**. The checker includes all 139
  middle anchors. It bounds counts from the rounded weight at
  the unshifted energy and then encloses the trace over the
  10⁻¹⁶ displacement boxes. Varying contributions independently
  enlarges the admissible set. Arbitrary changes below 3 and at
  or above 120 cannot suffice, even allowing unpaired replacements.

For the latter family, compare the scalar output to that of a
hypothetical solution. Their exact weighted estimates must differ
by more than 6.4×10⁴⁴, using the upper endpoint including error
for the example and the nonnegative count for the solution.
The column norm is below 8×10¹⁹. Consequently some real middle
difference input must change by more than 8×10²⁴. A single
copy at t≥3 changes it by at most 2√2 exp(−3π), so the total
variation of the difference of the two middle counting measures
would exceed 3×10²⁸. This counts moving one copy between distinct
levels as a removal plus an addition. It is not a spacing bound.
The main conclusion is the need to alter the middle spectrum,
irrespective of how the two ends are chosen.

## Verification

Follow AGENTS.md in the bootstrap environment. From the project
root with assertions enabled and OPENBLAS_NUM_THREADS=1 run

    python scripts/einstein_census.py
    python scripts/einstein_middle.py
    python scripts/einstein_middle_referee.py
    python scripts/einstein_middle_graft.py
    python -m unittest tests/test_einstein_{census,graft,two,strip,window,local_wave,joint}.py

The standalone referee path replaces the temporary one in the
verdict. The middle-family check reconstructs high-degree rows
from scratch, about 124 seconds on this host. To regenerate the
literal weight table use the generator with a new output filename,
then compare it to data/derived/einstein/census-weights.json.
The proof uses only the saved decimal table. Regressions include
a modified coefficient, the half-lattice counterexample, E58
and an asymmetric synthetic low band with errors on both inputs.
The synthetic case tests the inversion without supplying a CFT.
