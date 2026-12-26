# High-energy positivity with the signed gap intact

E107 · 26 December 2026 · [Project Einstein](project_einstein.md)

**Claim conditional on the E69 and E105 inputs.** At the fixed
charge c=64 one can retain the vacuum, integer spins and the exact
support t=Δ−21/4≥max(11/4,|J|) of the signed construction while
making the density positive for all sufficiently large t, uniformly
in spin. Possible negative weights are now confined to a compact
range of shifted energy. The range is not effective. In particular
no finite list of inequalities is certified to suffice. We have
neither proved positivity everywhere nor removed the continuum.

The idea of correcting the gravitational sum using seeds with large
variation is present in [Chang, Liu and Ma, §§3–7](https://arxiv.org/pdf/2609.39930v2#page=5).
We use their vacuum completion, a zero-mass transport at each high
odd spin and the low-sector interpolation of
[E105](einstein_signed_gap_20261226.md). We do not invoke a
large-central-charge existence theorem at c=64.

## Step 1 · Move weight locally

Write p=2π, α=p√10.5, β=p√6.5. For each signed odd k with
j=|k|≥23 set ε=exp(−α√j/4). Take the signed seed

    dν_k = [2/(√j ε)] (2−6b²) db,    0≤b≤1,   u=j+2ε² b².

Here u denotes seed energy, t output energy. The total mass is
zero exactly. Its variation is O(1/(√j ε)), while
∫ |u−j| d|ν_k|=O(ε/√j). The latter is summable even after any
fixed polynomial in j. The former is thermally summable at every
positive height because exp(α√j/4) is subexponential in j.
The direct changes are above the low-spin gap and preserve
t≥|k|, including the boundary without an edge atom.

Let P be the sum of the seed trace over left translation cosets
in PSL(2,ℤ), including the identity. At height Y the seed trace
is √Y times the sum over k of exp(ipkx) ∫ exp(−pYu) dν_k.
After subtraction of exp(−pYj) in each integral, its modulus
is bounded by pY^(3/2) Σ ∫|u−j|d|ν_k|. This proves locally
uniform absolute convergence **of the grouped seeds** over
images, by the convergent two-dimensional lattice sum with
power three. The resulting invariant is real and even by
reflection. Splitting the zero-mass pairs before summing images
would forfeit the bound.

## Step 2 · Control every nonidentity image

For each signed output J the nonidentity density is relative
to dt/√(t²−J²) on t>|J|, and has coefficient

    D_J(t) = 2 Σ_k Σ_{q≥1} S(J,k;q)/q ∫ Φ_{q,J,k}(t,u) dν_k(u),
    Φ = cos(p√((t+J)(u+k))/q) cos(p√((t−J)(u−k))/q).

Here S is the ordinary Kloosterman sum with positive phases,
over invertible d modulo q, of exp(ip(Jd+k d⁻¹)/q).
We justify the formula directly since an unregulated individual
seed need not sum absolutely.

For bottom row (q,d), q>0, write r=x+d/q. The translated point
is a/q−1/[q²(r+iy)] with ad=1 modulo q. Apart from the phase
exp(ipka/q) the transformed term at energy u is

    √y/[q√(r²+y²)] exp(−p(uy+i k r)/(q²(r²+y²))).

Use L=(u+k)/2, R=(u−k)/2. For c with positive real part,

    ∫₀^∞ exp(−pcℓ) cos(2p√(ℓL)/q) dℓ/√ℓ
         = exp(−pL/(q²c))/√(2c).

Multiply for (L,y−ir) and (R,y+ir) with independent variables
ℓ and m. Set t=ℓ+m and ξ=ℓ−m. The measure dℓ dm/√(ℓm)
becomes dt dξ/√(t²−ξ²). The transformed term is thus the
inverse Fourier integral in ξ of the claimed t integral times
2√y/q. The shift from x to r gives exp(ipJd/q) on periodizing.
The two conjugate phases have fixed the signs in Φ.

For rigor perform this transform after integration against each
ν_k. The bound |∂_u Φ|≤p² t/q² follows from |sin x|≤|x|
including edge limits. Subtract Φ(t,j) before integration.
Then the original function of r is in L¹ by the earlier
height estimate and the inverse transform has a continuous
L¹ density in ξ. Indeed replace t by √(ξ²+w²) in the absolute
bound t exp(−pyt) dt/√(t²−ξ²), giving exp(−py√(ξ²+w²))dw.
This also handles ξ=0 by domination, including continuity of
the actual quotient after the change of variable away from
w=0. Fourier uniqueness and continuity now justify evaluation
at each integer ξ=J. Sum over all translates and use
|S|≤q. We obtain

    |D_J(t)| ≤ 2p² ζ(2) t Σ_k ∫ |u−j| d|ν_k|.

The nonidentity measure has no atom, including at t=J=0.
All spins converge absolutely after any positive thermal
damping by the E75 integral comparison. Fourier coefficients
therefore identify the invariant pointwise.

The D_J are smooth to the edge on compact t intervals.
For each fixed derivative order, derivatives of cos √x
are bounded on x≥0, by the series at zero and differentiation
away from zero. Differentiating Φ once in u and finitely
many times in t thus costs at most C(1+j)^m/q² on each
compact output interval. The centered sums converge uniformly
with all such derivatives. In particular D₀(0)=0 and D₀(t)=O(t).
This argument only needs one-sided derivatives at the endpoint.

The [independent internal review of steps 1–2](einstein_transport_images_referee_20261226.txt)
also obtains D₀′(0)>0 from the signed first moment
−32ε/(15√j). Thus even this very localized move leaks into the
forbidden scalar interval. Its image cannot simply be ignored.

## Step 3 · Restore the gap after transport

Apply E105 to M plus the modular seed sum. The identity seeds
do not change spins 0, ±1 or ±2. In the low sectors replace

    m_j(v) by m_j(v)+D_j(j cosh v),     j=1,2,
    F(z) by G(z)=F(z)+2D₀(z²/2),       z=√(2t).

The scalar factor two converts dt/t to dz/z. No change to the
origin atom occurs. The spinning inputs remain smooth and even.
Use the new spin-two discrepancy for the cusp interpolation in
E105. For the scalar step G is smooth and O(z²) at zero. The
positive series used for F in [E103](einstein_theta_tail_20261226.md)
is no longer needed. Use the arithmetic Möbius function μ to set

    f₀(u) = −½ Σ_{n≥1} μ(n) G(exp(−u)/n).

Derivatives of any fixed order converge locally uniformly and
are O(exp(−2u)) for u≥0 by smoothness and the double zero.
For fixed z>0, expanding 2Σ_{k≥1} f₀(log(k/z)) costs at most
C_z z² ζ(2)² in absolute value, using the maximum of |G(w)|/w²
on 0<w≤z. Summing by product kn and using Σ_{n|m} μ(n)=1_{m=1}
gives −G(z). This is the formal scalar cancellation required
before folding to u≥0. Now impose the same even profile on
[−L,L] using the modified spin-one input and cusp correction,
with the origin moment changed to 6−∫₀^∞ f₀(u)du. E102–105
apply with these data. Thus every forbidden component vanishes
and the vacuum survives. All sums retain finite thermal variation.

## Step 4 · Uniform positivity at high energy

At spin zero the total scalar density per dz/z is F(z)+O(z²)
at infinity. Indeed the new D₀ term costs O(z²), the ordinary
axes O(z) by the decay of f₀ and the regularized terms O(z²)
by E101. The cusp sum has no scalar part. F grows faster than
any polynomial, so the result is eventually positive.

For j=|J|>0 use the measure dv=dt/√(t²−j²). The nonidentity
images and E105 corrections together cost at most a fixed
polynomial in t uniformly in j, by step 2, the divisor count
and the Hecke bound. Retain the direct packets separately.
Put s=√((t−j)/2), X=√(j+s²), D=α(X+s), and use E106's L and P
for the hyperbolic difference and half-argument sum. For M the
first two terms and remainder bound are

    2L(X)L(s) + (−1)^j [P(X)P(s)−4] + R,
    |R| ≤ 8000√j + 8α²t exp(D/3).

* For s≥0.01 the leading term exceeds c exp(D) with c>0,
  since L(w)exp(−αw) is positive on [0.01,∞) with limit 1/2.
  The second term is O(exp(D/2)). Since D≥α√t the leading
  term dominates all errors uniformly. Direct packets are absent.
* For s≤0.01 and t large, j tends to infinity uniformly.
  At even j the second term is positive and at least a constant
  times exp(αX/2), hence dominates the errors. The first term
  is nonnegative.
* At odd j and 0≤s=bε≤ε the Jacobian dv/db=2ε/X means that
  ε² times the direct density equals (X/√j)(2−6b²). Adding
  E106's limit gives **1+(8π²−6)b²+o(1)** uniformly on [0,1].
  This has a strictly positive lower bound for all large j.
* At odd j and ε<s≤0.01 there is no direct correction.
  For large j, L(X)≥0.4 exp(αX) and L(s)≥8π²s². The first
  term is at least 0.8·8π² exp(αX/2) since X≥√j. The absolute
  second term is at most 4 exp(D/2)+4≤5 exp(αX/2)+4.
  The remaining errors are o(exp(αX/2)) uniformly here.

Values at the packet endpoints are immaterial to the measure.
This proves eventual positivity conditional on the earlier inputs,
including after the low-energy adjustment. No threshold for the
final solution has been computed. The infinite interpolation may
have enormous norm. The image review concerns steps 1–2 only.
Steps 3–4 still need a separate combined challenge.

## Reproduction and decision

Run the E106 checks plus the packet tests in
`tests/test_einstein_signed_gap.py`. These check the direct change,
moments and sampled bounds for M, excluding unknown interpolation
coefficients. They cannot certify the unknown compact range.
Next seek an effective bound for the low repair, starting with
the [finite-band alternative](einstein_wide_20261223.md). Check
that it controls the spin edges before attempting a finite scan.
Even full continuous positivity would leave the discrete positive
integer requirement and the physical interpretation open.

**Later review.** The [combined challenge](einstein_transport_combined_referee_20261226.txt)
accepted steps 3–4 conditionally on the stated inputs. The
[effective alternative](einstein_edge_floor_20261226.md) uses a
different high-spin move and a different low-band inverse.
