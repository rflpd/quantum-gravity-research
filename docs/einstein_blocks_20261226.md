# A sufficient density condition for integer primary counts

Project Einstein · 26 December 2026 · E137–139

**Conditional reduction.** We can reduce a sufficient route to milestone
one to finding a positive, partly continuous modular input. We have no
such input. This leaves the existence problem open. There is no claim
about a full CFT, a gravity dual, nature or priority.

Use the notation and continued-kernel, arithmetic and lift hypotheses
of [E135–136](einstein_quantile_20261226.md), including the literature
comparison there. At cL=cR=64 take an even, exactly S,T invariant
reduced trace of finite absolute thermal mass for each y>0, with the
unit Virasoro vacuum and no extra currents. Write t=Δ−21/4, j=|J|
for signed integer spin J and p=2π. Require primary support
t≥max(j,11/4), no threshold atom at scalar zero and only finitely many
atoms with positive integer weights through t=3. Above 3 require only
density f_J relative to dω_J=dt/√(t²−J²), with the following lower
bounds almost everywhere on the open rays.

    f_J ≥ 10^9                         for 3<t<37
    f_J ≥ 0.005 H(t)                   for t≥37
    H(t) = exp(p√(10.5t))/(701+21√t)^(5/2)

Then there exists an exactly modular trace with the same protected
data through 3 and a locally finite positive integer spectrum everywhere.
This condition is sufficient only. E108 fails it by a scalar mass
below −9·10²² on (3,3.05]. E119 also fails positivity by E121.

## E137. Continuous selection inside one block

On [-1,1] suppose the atomless input has fixed integer mass N and
dominates 10^6 dx. Select N labelled interior points of unit weight
matching moments through degree 35 with total transport cost below 3.
Use n=35, m=64, d=10^-6, r=10^-5. At each Chebyshev root
c_i=cos((2i−1)π/(2n)) reserve m uniform unit pieces of width 2d,
centered at c_i+(2l−m−1)d for l=1,...,m. They have disjoint interiors
and use density 500000. The remainder splits by quantiles into unit
pieces of width ≤2d and sum of squared widths ≤4d.

Initially replace all pieces by their means. Let F_k be a primitive
of the first-kind Chebyshev polynomial T_k for 0≤k≤34. The input
integral minus the initial sum has absolute value

    |e_k| ≤ k²(4d+nm(2d)²)/8

by Taylor's formula, the variance bound and |T'_k|≤k². Move the m
reserved sites at each root together by u_i. Write G_k(u) for the
resulting change to the sum. For A_ki=m T_k(c_i), discrete cosine
orthogonality gives inverse entries bounded by 2/(mn). For max |u_i|≤r,

    |(DG−A)_ki| ≤ m(k²r + k⁴(md)²/2).

Indeed the symmetric offsets cancel the first-order term before the
common displacement, and applying Markov's inequality twice bounds
the second derivative. All shifted reserves stay interior. The map
u ↦ u + A⁻¹(e−G(u)) has Lipschitz bound
2Σ(k²r+k⁴(md)²/2)<0.314 and maps the ball into itself by the
error bound. Its fixed point matches all F_k, hence all requested
moments including the already fixed mass. The total cost is at most
2+nm(2d+r)<3, independent of N.

Weak convergence to an admissible measure gives uniform convergence
of remainder primitives by atomlessness. Their common lower slope
gives uniform convergence of inverses, hence continuity of all means.
The uniform contraction preserves continuity. The same argument
works after affine normalization of moving blocks. Every remainder
mean is strictly interior. Coincidences give multiplicities.

Our initial sup norm estimate failed with one reserve per root.
The [independent cell review](einstein_blocks_cell_referee_20261226.txt)
recovers that case using total variation and Euclidean norms.
The two estimates are checked separately.

## E138. Closing the modular images simultaneously

Use the closed unit ball of even continuous trial images D in the
sup norm of the quotient by

    w(t)=5·10^-39 t² + 10^-7 (t/39)^36,

with continuous extension of the quotient at scalar zero. The E136
lift σ(D) depends only on the restriction through 3. It cancels the
band image with zero threshold change, and has variation V bounded by
3.1·10^32 sup_low |D|/t² < 2·10^-6. On t>3 add to the original
density D, the induced image Rσ, and the direct seed σ to form ρ.
The induced term costs ≤6000√t V by E109. The direct term on this
region is solely the scalar anchor polynomial on [6,9] in x=√t
of degree ≤448. For maximum absolute value M on length L=3−√6,
Markov bounds the slope by 2·448² M/L. On an interval of length
L/(4·448²) the magnitude is at least M/2. Since dω=2 dx/x,
M≤12·448² V/L.

Through 39 the total density perturbation costs <10. For t≥37
the ratios of t^36, t² and √t to H decrease by logarithmic
differentiation. The trial therefore retains ≥0.004 H there.
These estimates give a common thermally integrable upper measure.

For j≤37 start at max(3,j) and use nominal steps of 0.1 through
38. Fix the integer labels once by rounding the original cumulative
mass above the start at each step, resolving ties upward. They
strictly increase. Use the corresponding quantiles of ρ for actual
boundaries. Each row has ω length <5 through 39 by log(13) or
acosh(39). Thus cumulative errors are <50 plus rounding. A movement
of 0.000005 in either direction at a nominal step sweeps over 128
units since ρ dω/dt ≥ (10^9−10)/39. The actual widths are in
[0.09999,0.10001] and the last cut exceeds 37. Affine normalization
gives density above 1.28·10^6 even on rows starting at a spin edge.

Use E137 in all 14350 signed blocks, identically on opposite spins.
Use E135 unit barycenters above the last actual boundary, or from
j for j≥38. For each block form the signed measure of selected sites
minus trial measure. Apply the E135 grouped Poincaré completion to
each difference, including both signs. With input energy u and spin
k, the product kernel is

    Φ_q=cos(p√((t+J)(u+k))/q) cos(p√((t−J)(u−k))/q).

The E109 derivative estimate at n=36 gives
|∂_u^n Φ_q| ≤ n!(4p²t/q²)^n/(2n)!. On the normalized block subtract
the Taylor polynomial of degree 35 at its midpoint. The remainder
has Lipschitz bound sup |∂_x^36 Φ_q|/35!. Transport therefore
bounds its integral with no factor of N. With the E135 factor
2|S|/q≤2, the total compact image is bounded by

    2ζ(72)·14350·3·36 (2p²·0.1001·t)^36/72!
       < 2.016·10^-8 (t/39)^36                 (t>0).

The E136 tail bound uses only the common lower floor and starts
≥37. It contributes ≤4.026·10^-39 t². Thus the map from D to the
combined image I preserves the ball. The finite compact blocks
have finite total variation and zero mass and first moment per
difference. E135 applies to the grouped sums. Both bounds are
thermally summable, and Jensen bounds the tail atoms.

For compactness, truncate q uniformly by the q^-72 and q^-4 bounds.
Tail cells starting above an energy cutoff contribute uniformly
vanishing norm by E135. Retain fixed finite label prefixes covering
all possible starts below that cutoff using the common upper measure.
Retained supports are uniformly bounded since tail widths are ≤1.
Trial primitives converge locally uniformly under norm convergence
of D by the lift estimates, so endpoints and labelled selections
are continuous. On compact output sets the quotient kernel at zero
extends continuously after removal of constant and linear terms in
u by the scalar cosine series. Weak compactness of bounded measures
on the retained input intervals then gives precompact outputs there.
For large output t divide the bounded finite-label integrals by w.
This also controls large spins. The map is a uniform limit of
continuous compact maps.

Schauder now gives a fixed point. Add the lift and the completed
differences to the original trace. Above 3 the surviving density is
f+I+Rσ+σ−ρ=0. The protected band and threshold are unchanged.
Only positive unit atoms remain above 3, locally finite by the
label bounds. No rate or uniqueness follows for the combined map.
The [internal feedback review](einstein_blocks_feedback_referee_20261226.txt)
checks an alternative ball and estimates conditional on a selector.

## E139. Necessary tests still separate the control

Use the floor itself, with 1.66·10^20 scalar primaries at g=11/4.
Normalize the two E15 tests to +1 and −1 at g including the factor
exp(−p(t−g)). The required moments are approximately 2.381·10^20
and −1.435·10^20 respectively. The floor costs below 10^9 and
2·10^9. On [k,k+1] expand each polynomial about the midpoint
with radius 1/2, use ≤2k+3 signed rows and ω length ≤1 per row
by log or acosh. Above 200 use the tangent bound for √t, split
the exponential damping equally between monomial maxima and a
geometric sum weighted by the row count.

Add uniform scalar packets against dt of radius 10^-12 about
3.005 and 4. An interval linear solve enclosing their averages
and all floor charge uncertainties gives positive masses near
6.720·10^20 and 2.213·10^26. This meets both tests simultaneously
and hence their E121 combination. It fails [E132](einstein_above_20261226.md).
At J=13 even the whole floor from t=13 to 15 contributes only
10^9 acosh(15/13)<10^9, where the required subinterval alone needs
over 1.70·10^35. The scalar packets cannot change that row.
This rejects this control, leaving open positive inputs with extra
spinning weight.

## Replay

Use the guarded project bootstrap environment with assertions enabled.
The scripts check constants and interval bounds. They do not enumerate
an infinite spectrum. Both reviews were internal. All 27 targeted tests passed.

```bash
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_blocks.py
python scripts/einstein_blocks_budget.py
python -m unittest tests/test_einstein_{blocks,quantile,edge_floor,occupation,occupation_spin,above}.py
```
