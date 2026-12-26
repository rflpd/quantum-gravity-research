# Full modular symmetry and both gaps with signed continuous weights

E104–106 · 26 December 2026 · [Project Einstein](project_einstein.md)

**Result under the stated modular inputs.** There is a real even
weight-zero modular invariant with the cL=cR=64 unit Virasoro
vacuum, integer spins, no extra threshold atom and a locally
finite signed measure on the entire required support

    Δ≥8,    Δ−|J|≥21/4.

Its total variation converges thermally at every positive height.
The construction uses [E100–103](einstein_theta_tail_20261226.md)
and a sum of genuine Maass eigenfunctions. It is an infinite
existence argument, without a computed list of coefficients.

**The first milestone remains open.** This measure has negative
density at every sufficiently large odd spin near the twist
threshold. It also retains a scalar continuum. It fails positivity
and discreteness and gives no physical state counts. In particular
it does not supply a full CFT, a gravitational dual or a prediction
about nature. It separates the support and symmetry requirements
from the outstanding constraints on the weights.

## E104 · Suitable frequencies with a nonvanishing Hecke factor

Write H for the nonnegative modular Laplacian, h=log 2 and
T₂f(z)=[f(2z)+f(z/2)+f((z+1)/2)]/√2. For every fixed δ>0
and all sufficiently large real T there is a real even simultaneous
Hecke cusp eigenfunction with eigenvalue 1/4+r² and

    |r−T|≤δ,      |λ(2)−2cos(hr)|≥1/2.                            (1)

We need a multiplier bound as well as a frequency. The starting
point is [Lindenstrauss and Venkatesh, §2, (2.5)–(2.8)](https://arxiv.org/pdf/math/0503724#page=4).
Their argument separates Hecke and wave actions on functions high
in the cusp. We use a packet concentrated in a frequency interval.
As in [E73](einstein_radius_20261226.md), T₂ commutes with H, has
norm at most 3/√2 and acts as 2cos(hr) on the continuous spectrum.
Use the standard discrete simultaneous Hecke decomposition on the
cuspidal subspace. The horizontal Poincaré estimate in E73 excludes
exceptional cusp parameters.

On the embedded cusp, put u=log y, b=log 10, l=(log T)/4−b.
Use the test extended by zero

    f(x+iy)=√y exp(iTu) χ((u−b)/l) cos(2πx),   χ(w)=sin²(πw)
    on 0≤w≤1, with χ zero outside.

It has mean zero, is even in x and belongs to the Laplace domain
since both the value and first derivative match at the ends.
Normalize it in L². Applying H−1/4−T² and dividing its norm by T
costs at most

    ε_T=4π/(√3 l)+4π²/(√3 l² T)+4π²/√T.

Indeed the vertical operator on the normalized profile is
−∂ᵤ², the horizontal potential is 4π² exp(2u)≤4π²√T,
and the first two derivative norm ratios of χ are
2π/√3 and 4π²/√3. The spectral theorem puts norm ≤ε_T/δ
outside |r−T|≤δ since |r²−T²|≥δT there for real r≥0.
There is no constant component.

At y>2 the two half-height contributions to T₂f cancel.
The surviving f(2z)/√2 is spin two and supported at y≥5.
Its norm on y>2 alone equals the full input norm by substitution
in area measure and periodicity. It is orthogonal there to f.
Consequently ‖(T₂−2cos(hT))f‖≥1. On a window with no mode
satisfying (1), the norm of this operator is at most
1/2+2hδ, including the continuous part. An upper bound on
the norm on our packet is then

    1/2+2hδ+(3/√2+2) ε_T/δ.

For δ=0.1 and log T≥10000 this is below 0.759 by the
[checker](../scripts/einstein_signed_gap.py). For a smaller
fixed δ the contradiction holds eventually, and larger windows
contain the 0.1 window. This proves (1). The [independent packet
proof](einstein_packet_window_referee_20261226.txt) gives a
stronger asymptotic statement using the wave operator itself.
The conservative onset here is far beyond direct computation.

## E105 · Repair the entire spin-two interval

Let m_j(v)dv denote M's continuum per signed spin at
t=Δ−21/4=j cosh v, v≥0. The functions extend evenly to real v.
They are smooth on compact intervals by the subtracted cosh
series and the [E69](einstein_cusp_20261226.md) normal bounds.
Set V=arcosh(11/8)<0.85. We need the real even function

    D(v) = m₁(h+v)+m₁(h−v)−m₂(v)        on [−V,V].

For each sufficiently large positive n choose one mode from (1)
at T=πn, δ=0.1. The windows are disjoint. Put r_{−n}=−r_n.
We claim there are real numbers b_n for n positive in this tail
such that

    Σ b_n cos(r_n v) = D(v) on [−V,V],       Σ n² |b_n| < ∞.       (2)

Here are details to control the discarded finite frequencies.
Use synthesis with exp(i r_n v) on [−1,1], filling the missing
indices with r_n=πn. By the operator series in E102 the
perturbation of the normalized unitary synthesis has norm
≤exp(0.1)−1<1. Delete all the filler columns again. On the
shorter interval the restricted synthesis S has closed range
of finite codimension by the quotient argument there. Append
the three moment rows Σ d_n/(i r_n)^k for k=1,2,3. This
operator still has closed range by splitting off ker S.

An annihilator would give an entire function

    E(w)=w³ ∫_{−V}^V g(v) exp(wv) dv + P₂(w)

vanishing at i r_n for all retained indices, where g is in L²
and P₂ has degree ≤2. The E102 Jensen argument now compares
2R/π−O(log R) with 2VR/π+O(log R). Since V<1 this forces
E=0. The first three Taylor coefficients give P₂=0. Fourier
uniqueness gives g=0. Thus the augmented operator is onto.

Take outputs D‴ in L² and D″(0), D′(0), D(0) respectively.
Then Σ d_n exp(i r_n v)/(i r_n)³ equals D on the interval
by three integrations anchored at zero. Cauchy–Schwarz controls
the first two differentiated series absolutely and uniformly
on the whole real line, since Σ |d_n|/|r_n|<∞. The third
derivative is only needed on the interval in L². Take the real
even part and group paired indices to obtain (2).

Normalize the selected forms ψ_n so that the signed j≠0
Fourier coefficient is

    √y λ_n(|j|) K_{i r_n}(2π|j|y),      λ_n(1)=1.

For this normalization see [Benjamin et al., Appendix A,
(A.14)–(A.16)](https://arxiv.org/pdf/2107.10744#page=39).
The first coefficient cannot vanish for a simultaneous Hecke
eigenfunction, and the signed rather than cosine convention
only changes the overall factor. The Hecke norm bound
|λ_n(j)|≤σ₁(j)/√j follows by viewing the normalized sum as
σ₁(j)/√j times a probability average preserving area, then
applying Jensen. It applies to every positive integer j.

Set q_n=λ_n(2)−2cos(hr_n) and form

    W = Σ_{n>0} (b_n/q_n) ψ_n,
    A_j(v) = Σ_{n>0} (b_n/q_n) λ_n(j) cos(r_n v).

The notation omits the finitely many unused indices.
Equation (1) bounds the inverse multipliers by two. The
integral representation of K gives the signed density A_j(v)dv.
These functions are C² and uniformly bounded by a constant
times σ₁(j)/√j. For y bounded below by y₀>0, integrating the
absolute majorant at fixed j costs at most that bound times
K₀(2πjy₀), which is ≤exp(−2πjy₀)/(2√(jy₀)) by cosh v≥1+v²/2.
Thus the series converges absolutely thermally on all spins,
locally uniformly after restoring √y, both before and after a
modular transformation on compact sets. There is no scalar
contribution. It is a genuine invariant with cusp decay. No
randomness or assumptions about individual Fourier signs enter.

### Combine the two constructions

Start E103 with M+W in place of M. The origin and scalar inputs
are unchanged. Prescribe f(u)=−m₁(2u)−A₁(2u) on [−L,L].
It is real even and C², sufficient for (1) in E102. The
origin moment remains 6−∫ f₀. Thus the threshold cancels,
the scalar band is empty and the spin-one correction is exact.

On 0≤v≤V the remaining spin-two coefficient per dv is

    −D(v) + A₂(v)−A₁(h+v)−A₁(h−v)
       = −D(v) + Σ (b_n/q_n)[λ_n(2)−2cos(hr_n)] cos(r_n v)
       = 0.

The even extension handles the branch switch at v=h.
The [isolated mode review](einstein_cusp_modes_referee_20261226.txt)
uses a sine basis for the third derivative and only two moments,
since evenness fixes the first derivative. Both proofs assume
the mode availability established in E104.

All higher spins already have t≥|J|≥3. The direct vacuum is
untouched and every contribution is individually modular or a
locally uniformly convergent sum of invariants. Thermal absolute
convergence gives local finiteness in energy since only finitely
many spins occur below a fixed energy and each exponential is
bounded below there. These are statements for one infinite
solution of the interpolation problems, without exchanging a
variable solution or an uncertified energy tail with a limit.

## E106 · The surviving odd-spin deficit

The large odd-spin sign problem for the gravitational vacuum sum
is known. See [Benjamin, Ooguri, Shao and Wang](https://arxiv.org/abs/1906.04184).
Here we test whether our added terms can change the sign and
bound the mass to be replaced. This is a result about this family
of repairs only. We do not assume universality of such small
windows for positive invariant spectra.

In the notation of E69 let j>0, t=j+2s²=j cosh v, X=√(j+s²),
α=p√10.5, β=p√6.5. The density per dv is the E69 density
per ds times X/2. Put

    ε=exp(−α√j/4),     s=bε,     b≥0.

For the final signed density ρ_j(v), uniformly on compact
b intervals as j→∞,

    ε² ρ_j(2 asinh(bε/√j)) = 8π² b² + (−1)^j + o(1).              (3)

To see the two leading signs, write L(x)=cosh(αx)−cosh(βx)
and P(x)=cosh(αx/2)+cosh(βx/2). The q=1 term is 2L(X)L(s).
Use X−√j=O(ε²/√j), L(X)~exp(α√j)/2 and
L(s)=(α²−β²)s²/2+O(s⁴). The q=2 Kloosterman phase is
(−1)^(j+l) for input spin l. Its contribution including the
subtraction at the formal origin is

    (−1)^j [P(X)P(s)−4].

This gives the second term of (3) since P(s)→2. The remaining
images and the continued term cost at most
8α²(j+2s²) exp(α(X+s)/3)+8000√j by E69. They disappear after
multiplication by ε².

The new cusp density is polynomially bounded in j. The effective
radius weight f(u) for u≥0 is uniformly bounded by the ordinary
profile and the ℓ¹ norm of the regularized coefficients. For each
pair ab=j the map v=|2u−log|a/b|| has at most two inverse branches,
each with Jacobian 1/2. Summing the divisors gives at most polynomial
growth in j, also at small positive v. Both repairs are therefore
negligible on the scale in (3). This argument applies to any fixed
additional densities with such a polynomial bound.

Take odd j and b*=1/(2√2π). On every fixed compact subinterval
of [0,b*) the sign is eventually negative. Through the endpoint
t=j+2 b*² ε² the **signed** mass is

    −[√2/(3π)+o(1)] exp(α√j/4) / √j.

Indeed dv/db=2ε/X and the limiting integral after multiplication
by √j ε is 2∫₀^{b*}(8π² b²−1)db. The negative part has the same
leading magnitude, without assuming that the exact zero is b*.
The [independent edge check](einstein_odd_edge_referee_20261226.txt)
reproduces the constants. The numerical tests enclose the M terms
alone at sample spins. They do not specify the onset for the final
signed solution, whose added coefficients are unknown.

In addition the remaining scalar measure at large z contains the
positive entire F. The ordinary f₀ on u≥0 is bounded and decays
as exp(−2u), so its actual two-axis sum is O(z) for z≥1, by
splitting at k=z. The E101 scalar mixtures cost O(z²). The cusp
part contributes zero there. Since F exceeds every polynomial
eventually, the high scalar continuum cannot have disappeared.
Neither positivity nor quantization is a small technical detail.

## Checks and limitations

Use the bootstrap environment under AGENTS.md.

    python scripts/einstein_signed_gap.py
    python scripts/einstein_theta_tail.py
    python -m unittest tests/test_einstein_{signed_gap,theta_tail,radius,cusp}.py

The packet ceiling fails as a sufficient bound at log T=500,
a control on the window estimate. At j=25 the scaled M at b=0
lies within 0.00357 of −1 and the even j=26 control exceeds 0.99.
At j=401 the sampled values at b/b*=0,1,2 are within 10⁻⁸
of −1,0,3. These are checks of signs, normalization and explicit
bounds. They do not numerically solve either infinite expansion.
The analytical existence argument invokes established spectral
facts and the stated M completion. No priority or independent
external replication is claimed.

The [combined E100–105 review](einstein_signed_integration_referee_20261226.txt)
accepted the argument conditional on the thermal input M. The
opening of [E100](einstein_theta_tail_20261226.md) gives the
absolute convergence deduction from the E75 envelope. That review
did not cover E106 or [E107](einstein_edge_transport_20261226.md).
