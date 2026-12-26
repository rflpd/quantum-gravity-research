# A growing repair budget on every proportional spin band

26 December 2026 · E97 · [Project Einstein](project_einstein.md)

**Conditional theorem.** In every fixed band AX<j≤BX, 0<A<B,
the root mean square number of individual copy edits needed
to turn the [E95 baseline](einstein_joint_20261226.md) into
a full spectrum must go to infinity as X→∞. Even a subsequence
of bands with bounded budget is impossible. A stronger statement
uses thermal samples and allows vanishing errors, signed changes,
varying energies and a different repair on each band.

The requirement concerns a budget per spin in quadratic mean.
It does not require a large change at every spin. It counts
multiplicities. Moving a million copies together costs up to
two million in the total variation convention. The theorem
does not exclude such changes or establish that any solution
exists. It says more than a comparison of two mutually singular
measures. The baseline itself is discrete, and we only test
finite lists of thermal responses.

## Observable and explicit bound

Use the [E94](einstein_horocycle_20261226.md) even discrepancy
b_j(y), including √y, under the full c=64 milestone. Work with
positive j and put d_j(y)=b_j(y)/√y. For a vector indexed by
AX<j≤BX let ‖u‖_X²=X⁻¹ Σ |u_j|². On (1,2] this is ordinary
mean square up to a factor tending to one. Everywhere p=2π.

On (1,2] use v_k=exp(−k/1000)/100 for k=0,…,1100N.
For each fixed positive integer N,

    liminf_{X→∞} ‖ Σ_{k=0}^{1100N−1}
                  |d_j(v_k/X)−d_j(v_{k+1}/X)| ‖_X ≥ 3×10⁻¹⁵ N.   (1)

The absolute value precedes summation. The constant is
conservative. The proof uses a specific compulsory projection
from [E75](einstein_window_20261226.md). On other fixed bands
there is a positive band-dependent slope with a sufficiently
small initial v. No growth rate in X is proved. In particular
do not insert N=log X without a new uniform error estimate.

## Extracting one frequency

Let w be the Haar-centered B as in E95, and let m_r>0 be the
squared probability L² norm of its projection to one cusp
eigenvalue 1/4+r². For any finite real coefficients c_l and
fixed v_l>0,

    liminf ‖Σ_l c_l d_j(v_l/X)‖_X²
       ≥ m_r 4 cosh(πr)/π ∫_A^B |Σ_l c_l K_{ir}(p v_l ξ)|² dξ.   (2)

To see this, at base height y=1/X take the right translates
of w by a(v_l), with coefficients c_l/√v_l. The horizontal
Fourier powers on the horocycle at that base height are
X⁻¹ |Σ_l c_l d_j(v_l/X)|² for j≠0. Repeat E94 for this
linear combination. Products of translated functions still
admit equidistribution, by expanding the constant and the
terms vanishing at the cusp. Remove the instantaneous zero
mode. Its centered coefficient tends to zero. The limiting
kernel is the sum over the spectral components of w of
spherical kernels between z=s+iv_l and z'=iv_m. This uses
the distance argument in E95 with relative heights and the
circular mean on the base. One cusp projection and its
orthogonal complement give positive semidefinite kernels
separately. Cross terms vanish since circular averages
preserve the Laplacian eigenspaces. Apply the open-interval
lower bound for weak convergence and retain only this frequency.

For normalization, a unit spherical kernel is the inner product
on the real boundary of the waves

    F_z(q)=π^(−1/2) [ Im z / |q−z|² ]^(1/2+ir).

The Jacobian cancels under a simultaneous real modular isometry.
The pairing is a radial eigenfunction normalized to one at
coincidence. With the negative-sign Fourier transform in q,

    F̂_{iv}(ξ) = 2 √v (π|ξ|)^(ir) K_{ir}(2πv|ξ|)/Γ(1/2+ir).

Use Gaussian integration first with real part of the power
above 1/2 and then L² continuity. Plancherel and gamma reflection
give the factor in (2), **without doubling** for positive spins.
See the [isolated normalization check](einstein_density_referee_20261226.txt).
The spectral measure uses the norm squared of a whole projection,
so no simplicity or nondegeneracy assumption enters.

## A projection with definite weight

The E75 window at y=7, cutoff 99, gives
|(PC)_1(7)|/√7 ≥ 2.53×10¹² K₀(14π). Here C is the cusp
function (T₂−U_log 2)B and P retains the cusp modes through
r=99. The Hecke norm and the wave multiplier imply
‖PC‖≤5‖PB‖. The [E73 review](einstein_wave_referee_20261226.txt)
bounds r from below by 3 using the horizontal Poincaré inequality.

Here is a deliberately coarse dimension bound. Use hyperbolic
area in this paragraph. For u in the range of P the Euclidean
Dirichlet integral E over the fundamental domain is at most
(99²+1/4)‖u‖². On the strip |x|≤1/2, y≥√3/2 the energy is at
most twice this because inversion maps its part inside the unit
circle injectively into the domain. Partition the strip below
100 into 1000 by 100000 rectangles. If all Euclidean cell means
vanish, Neumann Poincaré on each cell and periodic Poincaré above
100 give

    ‖u‖² ≤ [ 2·10⁻⁶/(0.75π²) + 1/(200π)² ] E < 0.028 ‖u‖²

for any nonzero u. Thus the dimension is at most 10⁸.

For f(s)=(PC)_1(exp s) exp(−s/2) on s≥0 one has
‖f‖₂≤‖PC‖ and ‖f′+f/2‖₂≤√(99²+1/4)‖PC‖ by Parseval.
Integrating the derivative of |f|² towards infinity yields
|f(log 7)|²≤200 ‖PC‖². Divide by area π/3 to return to
probability Haar. Some r in [3,99] therefore has

    m_r ≥ (2.53×10¹² K₀(14π))² / [200·25·(π/3)·10⁸] > 4×10⁻²⁸.

The [isolated projection check](einstein_projection_referee_20261226.txt)
uses an elementary lower bound on K₀. The [Arb replay](../scripts/einstein_two_heights.py)
gives 2.72×10⁻²⁷ before weakening. The quoted E75 window is
a shared input, not a new independent evaluation here.

## Turning oscillation into variation

Use the [modified Bessel series](https://dlmf.nist.gov/10.25#E2)
and [connection formula](https://dlmf.nist.gov/10.27#E4) to write

    K_{ir}(p v ξ) = Re[ Γ(ir)(πvξ)^(−ir) (1+ε) ],
    |ε| ≤ exp((πvξ)²)−1.

Indeed the kth series denominator is k! times the product of
h−ir for 1≤h≤k, of modulus at least (k!)². For each l=0,…,N
select k_l nearest to 1000 lπ/r. These indices increase strictly
and lie inside the stated grid. On 1≤ξ≤2 put
H(ξ)=Re[Γ(ir)(πξ/100)^(−ir)]. The phase rounding costs at most
99/2000 and the series at most exp((π/50)²)−1, in units of
|Γ(ir)|. Thus K at k_l differs from (−1)^l H by at most
0.055 |Γ(ir)|. Also

    ‖H‖₂² ≥ |Γ(ir)|² (1−3/√(1+4r²))/2,

by integrating the double phase ξ^(−2ir) explicitly. Apply
(2) to the linear combination

    Σ_{l=0}^{N−1} (−1)^l [d_j(v_{k_l}/X)−d_j(v_{k_{l+1}}/X)].

The corresponding Bessel combination has norm greater than
0.88 N |Γ(ir)|. Each individual absolute linear combination
is bounded by the full grid variation by the triangle inequality.
Since |Γ(ir)|²=π/(r sinh πr), the resulting slope exceeds
0.88 √(4·(4×10⁻²⁸)/99)>3×10⁻¹⁵. This proves (1) without
needing to know which frequency participates. The selector
inside the proof depends on r. The observed grid does not.

On any fixed [A,B] of positive length away from zero one
may instead use exact half-period spacing v_l=s exp(−πl/r).
The L² norm of cos(θ−r log ξ) on this interval has positive
minimum over θ by continuity, compactness and r>0. Choose s
small enough that the series error stays below half this
minimum in norm after dividing by |Γ(ir)|. The same alternating
sum then has a positive linear slope. A full-period spacing
may miss the signal entirely, as the
[isolated variation referee](einstein_variation_referee_20261226.txt)
demonstrates on a single Bessel component. The uniform fine
grid and rounded constants are additional lead steps.

## Which repairs fail

Suppose for all fixed grid parameters v under consideration

    d_j(v/X) = ∫_{t≥j} exp(−pvt/X) dμ_{j,X}(t) + ε_{j,X}(v),
    ‖ε(v)‖_X → 0.

One common finite signed measure per spin must serve the whole
list of temperatures. Its variation budget is T_{j,X}=‖μ_{j,X}‖_TV.
For each t the exponential increases monotonically along the
ordered sample list and varies by at most one. Thus the variation
of the modeled response is at most T_{j,X}. For each fixed N
the error in the variation norm is bounded by twice the sum
of the finitely many error norms. They vanish. Hence

    liminf ‖T‖_X ≥ 3×10⁻¹⁵ N

on (1,2] if the model fits that fixed grid asymptotically.
If the same family works at every fixed v then ‖T‖_X→∞, even
on an arbitrary subsequence of blocks. For general [A,B] use
the half-period test. The initial fixed-grid assertion also
allows measures chosen specifically for one N.

For the E95 baseline, the normalized error is small because
‖ε(v)‖_X ≤ ‖b_baseline(v/X)‖_{ℓ²}/√v on the high band.
Any discrete edits to this baseline give the indicated measure
after averaging signs. No finite total variation assumption is
made on the continuum itself. [E94](einstein_horocycle_20261226.md)
also permits a common energy cutoff t≤K X²/min(v)², K>21,
for a fixed finite list in the true and reference traces.
The omitted errors vanish in the same norm. This says nothing
about truncating positive and negative terms at unrelated scales.

## Interpretation and next test

Growth of the response is forced by at least one discrete
oscillation in the modular remainder. The corresponding
classical integral K_{ir}(p v j/X) has signed density
cos(r u) du at t=j cosh u. Its total variation over a long
rapidity interval grows linearly in that interval. This supplies
a mathematical control with the right behavior. It does not
have integer weights or guarantee positivity.

A next test is whether correlated **integer** changes of
growing total variation can reproduce a chosen oscillatory
component across temperatures while retaining positive node
counts. Check the true spin dependence of the chosen Maass
mode, not just a mode of the same frequency. Distinguish
approximating one required response from constructing a spectrum.

Run under AGENTS.md in the bootstrap environment

    python scripts/einstein_two_heights.py
    python -m unittest tests/test_einstein_{two_heights,horocycle,window,cusp}.py
