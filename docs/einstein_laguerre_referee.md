# Lead correction to the first verdict

The positive-subspace and norm arguments below hold. The final
zero-count calculation has an error. At fixed ℓ, z²/K can grow as
√D. Its contribution to the angle need not be O(√D). Retain the
relative loss λT²/(4n+3), which tends to zero as ℓ decreases
after taking the liminf. See [the corrected proof](einstein_laguerre_20261226.md)
for this repair and a separate moving-circle argument. The first
review is preserved below, including the problematic step.

# First verdict — the stated implication holds

Isolated review using only the brief, the required skills and quota checks. The conclusion counts sites of a purely atomic positive measure. It does not require integral weights. No physical premise beyond the brief is assessed.

Write A=S², H=T², g(V)=(V−A)(H−V), and dν=2L(j+V)L(V)dV. Fix ℓ>0, ρ=exp(−ℓ), R=(1+ρ)/(1−ρ), and 0<ε<1. Take

    b=D/(2R),   h=pb,   n=floor((1−ε)CD/(4ℓ)).

All estimates are for j sufficiently large with these parameters and S,T fixed.

## A comparison on the entire half-line

Set u=(α+β)/2, w=(α−β)/2, both positive. For v≥0 the continuous extension F(v)=L(v)/√v equals

    2uw [sinh(u√v)/(u√v)] [sinh(w√v)/(w√v)].

Its logarithm is increasing and concave. Indeed the derivative of log(sinh z/z) in z² is (z coth z−1)/(2z²), positive since z cosh z−sinh z increases from zero. Its decrease follows from
z sinh z cosh z + z² ≥ 2 sinh² z, by differentiating the derivative and clearing denominators. In that inequality the difference is (z/2)sinh(2z)+z²−cosh(2z)+1, whose quadratic term vanishes and whose coefficients at z^(2k) for k≥2 are (k/2−1)2^(2k)/(2k)!.

Thus f(V)=log(2L(j+V)F(V)) is increasing and concave, since log L(v)=½ log v+log F(v) for v>0. Write c+sV for its chord through A,H. At either fixed endpoint E,

    log L(j+E) = α√(j+E) − ½ log(j+E) − log 2 + o(1)
               = 2CD − log D + O(1).

Here α√j=2CD and β<α. Hence 0≤s=O(1), c=2CD−log D+O(1) and λ=h−s>0. Concavity puts f above the chord inside and below its extension outside. Multiplying by g therefore gives, for every real polynomial q,

    ∫ e^(−hV) g q² dν ≥ e^c ∫ g q² dW,     dW=√V e^(−λV)dV.       (1)

This includes both roots, the zero-density endpoint and the unbounded tail.

## Uniform transfer to the given measure

Let P_k be ordinary Laguerre polynomials normalized by P_k(0)=1. Their generating series is
G(z,x)=(1−z)^(−1) exp(−xz/(1−z)). Integrating G(z,x)G(y,x) against e^(−x)dx on [0,∞) gives 1/(1−zy) near zero, proving orthonormality. With Δ=μ_j−ν understood as a difference inside absolutely convergent integrals, the k-th Taylor coefficient of

    (T_j(B(t))−I_j(B(t)))/(1−t)

is ∫ e^(−hV)P_k(2hV)dΔ. On |t|≤r<1 the real part of B(t) is at least b(1−r)/(1+r). For each j this gives an integrable exponential majorant for both measures by hypothesis and the subexponential growth of the model in V. Polynomial factors are absorbed by halving the decay rate. This justifies holomorphy and coefficient extraction with no uniform tail assumption in j. By the given circle estimate and Cauchy, for k≤2n these coefficients are at most in absolute value

    poly(D) exp(3CD/2 + 2nℓ) ≤ poly(D) exp((2−ε/2)CD).             (2)

For deg q≤n−2 put Q(x)=q(x/h), and expand g(x/h)Q(x)² in P_k(2x) up to k=2n−2. Its coefficients are

    a_k=2∫ e^(−2x) P_k(2x) g(x/h) Q(x)² dx.

Here and below x ranges over [0,∞). For y≥0,
|e^(−y/2)P_k(y)|≤e(k+1) follows by Cauchy on |z|=k/(k+1) applied to e^(−y/2)G(z,y), since Re((1+z)/(1−z))>0. The case k=0 is direct. Thus

    |a_k| ≤ const (k+1) ∫ e^(−x)(1+x²)Q² dx.

In the norm N²=∫e^(−x)Q²dx, multiplication by x on degrees ≤n has norm O(n+1) by the recurrence
xP_i=(2i+1)P_i−(i+1)P_(i+1)−iP_(i−1) obtained from G, bounding the three shifts separately. Also expansion of Q in P_i and Cauchy-Schwarz give e^(−x)Q²≤e²(n+1)³N². For δ=1/(2e²(n+1)³) at most half of N² lies below δ. Consequently

    N² ≤ 2δ^(−1/2)∫ √x e^(−x) Q² dx
       ≤ 2δ^(−1/2) h^(3/2) ∫ q² dW,

using λ≤h. Summing the bounds gives ∑|a_k|≤poly(D)∫q²dW. Combining with (2) and c above proves

    |∫ e^(−hV) g q² dΔ| ≤ o(1) e^c ∫ q² dW.                      (3)

The small factor is bounded by a fixed polynomial times exp(−εCD/2), independently of the coefficients, zeros or conditioning of q.

## Positive dimension and count

Take n-point Gaussian quadrature for W, with nodes V_i the roots of L_n^(1/2)(λV) in standard generalized Laguerre notation. For completeness, the polynomial in x is given by
x^(−1/2)e^x (d/dx)^n(e^(−x)x^(n+1/2))/n!.
Integration by parts gives orthogonality to lower degrees, all boundary terms vanishing. It has n simple interior roots since otherwise multiplying by the product over its interior sign changes contradicts orthogonality. Division by the degree n polynomial followed by interpolation of the remainder gives exactness through degree 2n−1. Applying exactness to squared cardinal polynomials gives positive weights.

Fix 0<η<(T−S)/2. Let M count nodes with √V_i in (S+η,T−η). Impose q(V_i)=0 at all other nodes on degrees ≤n−2. The resulting dimension is at least M−1. Exactness for gq² and q² gives ∫gq²dW≥m∫q²dW there, with m the strictly positive minimum of g on [(S+η)²,(T−η)²]. By (1) and (3) the μ_j form with weight e^(−hV)g is strictly positive on nonzero members for large j. If fewer than M−1 distinct sites lay in (A,H), vanishing at all of them would leave a nonzero polynomial on this subspace. Its form would be nonpositive by positivity of the measure outside, a contradiction. Boundary atoms contribute zero and infinitely many interior sites already suffice.

To evaluate M, write P(x)=L_n^(1/2)(x). The Rodrigues formula above gives successive coefficient ratio −(n−k)/((k+1)(k+3/2)), hence xP''+(3/2−x)P'+nP=0. Thus Y(z)=z exp(−z²/2)P(z²) satisfies

    Y''+(4n+3−z²)Y=0.

Set K=√(4n+3). The continuous angle of (Y'/K,Y) has derivative K−(z²/K)sin²(angle), by direct differentiation. On the interval from √λ(S+η) to √λ(T−η) this is positive for large j and differs from K by O(1), since λ=O(D) and K is of order D. Zeros are multiples of π in angle, so

    M = K√λ (T−S−2η)/π + O(√D+1).

Using √j=D√(a/2), λ=pD/(2R)+O(1), and Cp=2π²a, the liminf of the site count divided by √j is at least

    (T−S−2η) √(2(1−ε)/(Rℓ)).

Take η and ε down to zero and then ℓ down to zero, since ℓR→2. This proves the claimed bound. Each circle and ratio b/D was fixed before taking the liminf, so no joint uniformity as ρ approaches one is needed.
