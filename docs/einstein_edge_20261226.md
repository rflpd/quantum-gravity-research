# E61 · A sharp image cutoff cannot be completed

26 December 2026. Conditional theorem in the [milestone](project_einstein.md).
The entire high part of [E60](einstein_packet_20261226.md) is incompatible
with S, even if we replace all levels below any fixed spin cutoff and
allow real positive weights there. A finite repair at other spins also
cannot help. The failure survives changing the integration rule whenever
the resulting error obeys the bounds below. No exclusion of general
modular spectra follows.

## A stronger test than the 125 rows

Write p=2π, a=21/4, C=πa, α=p√(2a), β=p√(2a−4).
The shifted chiral energies are U,V≥0 with J=U−V. The primary
trace P has weights exp(−p(lU+rV)). The reduced vacuum is
W(l,r)=exp(C(l+r))(1−exp(−pl))(1−exp(−pr)).
Use the [two-temperature continuation](einstein_farey_20261223.md).
Take R large, λ=α/(4R³), l=λ/p, B=√R or 2√R, r=B−l.
S requires

    P(l,r) − W(1/l,1/r)/√(lr) = P(1/l,1/r)/√(lr) − W(l,r).

The right side is exp(O(√R)) in magnitude. Indeed the primary
term before division is at most P(1/r,1/r) ≤ r(W(r,r)+P(1,1)).
For J≤J₀ fixed the direct primary sum is bounded by
exp(pJ₀) P(1,1) for l≤1 and B≥2, comparing each weight in
coordinates J,V. This covers all negative spins as well as
arbitrary unbounded energies at the replaceable spins.

Use the E60 rule for J=j≥23. On summing over j, rounding errors
are O(λ^(−3/2)) for B≥1. The [quadrature bound](einstein_packet_referee.md)
with a fixed disk radius exp(11)/2 at large j gives
O(exp(cB)) summed over j,m for a fixed, possibly huge c. The
remaining finitely many j use disk radius 1. This estimate still
works with image weights in [0,1] constant on each block and
N≥32+floor(√j)+m² of the same growth. It suffices to study the
unrounded integrals. All rearrangements at l>0 follow by Gaussian
decay against the E60 absolute block bounds.

## Discrete endpoint identity

For an integer n≥23, real θ, write z=exp(2πiθ) and let

    f(w)=exp(−λw) cosh(c√(w+s²)/q)/√(w+s²),   c=α or β.

For θ nonintegral the sum of z^j f(j) over j≥n equals

    z^n [ f(n)/(1−z)
        + Σ_{k∈ℤ} i sign(t) ∫₀^∞ exp(−2π|t|y)
              (f(n+i sign(t)y)−f(n)) dy ],   t=k+θ.

At integral θ instead use ∫ₙ^∞ f(w)dw + f(n)/2 and the displayed
correction with t≠0. To verify, periodize the half-line function
exp(2πiθx)f(n+x) for x≥0, zero to the left. Fourier convergence
gives the average at the jump. Rotate each nonzero-frequency integral
toward the decaying imaginary ray. For λ>0 the exponential beats
exp(O(√|w|)) throughout that quadrant. Subtracting the endpoint
constant leaves an absolutely summable correction. Its removed
contribution including the half endpoint is 1/(1−z) times f(n),
as also seen by taking the test function exp(−εx) and sending ε
to zero. At integral θ the paired constants cancel.

For θ=−h/q, h reduced, q≥2 and n=max(23,q⁴−m²),
m≤s≤m+1, put X=√(n+s²)≥q². On the ray the derivative is bounded by

    const · exp(−λn+cX/q) X⁻¹ (λ+q⁻³) exp(α y/(2qX)).

This follows by differentiating and using |√(n+s²+iy)|≥X.
For all sufficiently large q the last exponential is absorbed by
half the Fourier damping. Summation of |k−h/q|⁻² over k and h
costs O(q²), while Σ_h |1−z|⁻¹=O(q log q). For bounded q the
alternative bound exp(α√y/q) in the derivative gives finite
constants uniform for 0<λ≤1, also for integer θ with k≠0.

## Subtracting the first image

Use exactly the image integrands from [E20](einstein_farey_20261223.md)
in s=√V. Put H_h(x)=cosh(αx/q)−exp(−2πih'/q)cosh(βx/q),
with h' the inverse and h=h'=0 for q=1. The summand is

    4 exp(−pBs²) z^j exp(−λj) H_h(√(j+s²)) conj(H_h(s))
       / (q√(j+s²)).

For q=1 use the integer endpoint identity at n=23. The endpoint
and ray corrections are bounded uniformly after integration in s.
Change variables x=√(j+s²) in the continuous term and extend x
down to zero. The added region x≤√(23+s²) costs O(1), since
r≥1. The product of the two half-Gaussian integrals with factor 8
is exactly W(1/l,1/r)/√(lr), including both null subtractions.
Thus S would require the summed q≥2 contribution F(B) to be at
most exp(O(√R)) at both temperatures.

## A filter that exposes the jumps

Set E(q)=αq−λq⁴ and define

    A(B)=√(4pB/π) exp(−β²/(4pBR²)) F(B).

The maximum E(R)=3αR/4 occurs at R. In A keep
|q−R|≤√R log R and m=0. All other terms together are
o(exp(E(R)) R^(−M)) for any fixed M. Indeed the preceding ray
bounds, X≤q²+s+5, and −λn≤−λq⁴+λm² give at most a polynomial
in q,B times exp(E(q)) after s integration, with an extra
O(exp(−pB/2)) for m≥1 by Gaussian decay. Outside the window use

    E(R)−E(q) = α(q−R)²((q/R)²+2q/R+3)/(4R).

In the window n=q⁴, z^n=1. Write c_h=exp(2πih'/q) and
L_q=exp(E(q))/q³. Freeze the entire left sum at s=0, keeping
the right factor exact. In units exp(E(q))/(2q²), the left
sum at zero is 1/(1−z)+b_h, where Σ_h |b_h|=O(q⁻¹) by the
ray estimate and the exponential suppression of the smaller cosh.
This error is independent of B. Charging it separately at the
two temperatures would swamp the signal.

To bound the change in s, differentiate in s² once, leaving
n fixed. The same endpoint and ray bounds gain a factor O(q⁻³).
Indeed a derivative of cosh(c√w/q)/√w on Re w≥q⁴ costs at
most O(1/|w|+1/(q√|w|)) in its absolute exponential envelope.
The second derivative costs the square of this factor. These
bounds also justify differentiation under the ray integral.
On 0≤s≤1 freezing therefore costs O(s² q⁻² log q) summed
over h in the same units.

Extend the right Gaussian to infinity for the frozen term at
exponentially small cost. The contribution to A(B) is

    2 L_q Σ_h [1/(1−z)+b_h] [exp((α²/q²−β²/R²)/(4pB))
              − c_h exp((β²/q²−β²/R²)/(4pB))]
       + O(L_q log(q)/(B q²)).

The normalization of A makes the constant half-Gaussian integral
one before the exponential adjustment. Subtract the expression at
2√R from that at √R. With d=(α²−β²)/(8p R^(5/2))>0 the second
bracket difference is d(1+O(log R/√R)) uniformly, including
the c_h term. Pairing opposite residues gives Σ_h 1/(1−z)=φ(q)/2.
Thus the difference at each q equals

    2 L_q d [φ(q)/2 + O(√R log²(R) + log(q))].

The error is smaller since q/φ(q)≤ζ(2)(1+log q) by expanding
the product of 1+1/p' over prime divisors p'. The nearest integer
to R alone contributes at least a constant times
exp(E(R)) R^(−9/2)/log R. All other terms in the window have the
same sign. Hence the logarithm of the difference divided by R
tends to 3α/4, contradicting the modular bound. The [fresh internal
review](einstein_edge_referee.md) proves the key filtered estimate
using residues, with a different normalization by a fixed positive
constant. There a,b denote α,β. The reduction from S is by the lead.

## Scope and a boundary control

One may move the switch from q⁴ to q⁴+k for any fixed integer k
at all sufficiently large q, keeping the −m² shift. The derivative
bounds are unchanged up to constants, and the endpoint amplitude
changes by 1+O_k(q⁻³). Now sum z^k/(1−z). Its real value starts
at φ(q)/2 for k=0 and changes by −Σ_h z^k on each forward step.
At k=0 this change is −φ(q). For fixed nonzero k the sum is
bounded by Σ_{d divides |k|} d, by inserting the divisor formula
for coprimality. Thus k≤0 keeps the positive sign and k≥1 flips
it, with the same exponential rate. Averaging k=0 and 1 cancels
this leading test exactly. That cancellation alone gives no
bound on the next term. [E62](einstein_delay_20261226.md) tries
a much wider average before rounding.

These comparisons also explain why meeting the two separate E60
asymptotics does not suffice. A small error at each spin can add
coherently across the whole series. The exclusion is specific to
the image prescription and to errors below this signal. Other high
spectra are unrestricted by this contradiction.
