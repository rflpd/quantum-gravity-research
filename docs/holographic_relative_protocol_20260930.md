# Nonlinear bulk entropy benchmark and centered prediction

September 30, 2026. Frozen before numerical evaluation. Continuation of
the [nonlinear entropy gate](holographic_quench_next_20260930.md), not a
replacement for its off-center target. GO for leading reproduction and
centered quadratic-sector challenge. Off-center extension remains gated
on deriving its exact mode transformation.

## Model and source conventions

Same AdS3 real scalar, mass m^2=Delta(Delta-2), standard reflecting
quantization, normalized primary one-particle state, vacuum subtraction
and order G^0 as the quench protocol. No Gaussian-state substitution.
Write d=Delta=2h, where h is the weight in
[1805.08782v3](https://arxiv.org/abs/1805.08782v3). Its Eqs3.31-3.32
give exact global/Rindler mode coefficients; Eqs5.5,5.21-5.26 specify the
reduced state and quadratic entropy. [2004.15010v3](https://arxiv.org/abs/2004.15010v3)
Eqs4.76-4.79 supply the equivalent leading local-quench spectral integral.

Set s=theta/2 for a global interval of angular length theta. At centered
local-quench t=xc=0, s=2 atan(R/alpha). The primary case is d=3/2,
alpha=1. Let a=sin(s)^d and q_i=exp(-2 pi omega_i). In a phase convention
with real coefficients the source gives

```text
alpha_i = a exp(s omega_i) F_i,
beta_i  = -a exp(-s omega_i) F_i,
F_i^2 = 2^(2d)/(4 sinh(pi omega_i)) * f_d(omega_i,k_i),
f_d(w,k) = |Gamma(d/2+i(w+k)/2) Gamma(d/2+i(w-k)/2)|^2/Gamma(d)^2.
```

The reduced state is X rho0 X^dagger, where
X=sum_i(u_i b_i^dagger+v_i b_i), u_i=(1-q_i)alpha_i and
v_i=(1-1/q_i)beta_i. Its global one-particle normalization is not replaced
with a fixed-frequency small-s expansion. Connected contractions remove
the vacuum trace term before expanding.

## Bulk derivation and independent controls

The quadratic relative-entropy functional is

```text
D2 = 1/2 sum_mn |delta rho_mn|^2
     * (log(p_m)-log(p_n))/(p_m-p_n).
```

The coincident-eigenvalue limit is 1/p. D2 is positive. It is not full D.
After commuting rho0 through X, the normal-ordered operator coefficients
in delta rho rho0^-1 are

```text
Cij = u_i u_j/q_j + v_j v_i q_i             (b_i^dagger b_j),
Eij = (u_i v_j q_j+u_j v_i q_i)/2            (b_i^dagger b_j^dagger),
Bij = (v_i u_j/q_j+v_j u_i/q_i)/2            (b_i b_j).
```

Thermal contractions and the divided-difference factor yield our finite-s
quadratic-sector expression, to be challenged rather than presumed correct:

```text
D2 = sin(s)^(4d) 2^(4d)/(32 pi^4) integral dw1 dw2 dk1 dk2 f1 f2 *
 [H(w1-w2) cosh(s(w1+w2))^2 + H(w1+w2) cosh(s(w1-w2))^2],
H(v)=pi v/sinh(pi v), H(0)=1; w1,w2>0, k1,k2 real.
```

At s=0 after removing sin(s)^(4d), this is the published leading integral.
Check the finite-s contraction algebra against an explicitly constructed
two-mode thermal density matrix and its exact matrix divided differences:
frequencies .7,1.1, F=(.3,.2), a=.2, s=.1,.3; occupancies8 and12.
These are algebra controls, not a discretized claim about the complete
AdS state. Require agreement and cutoff change each <1e-8 relative.

Barnes' first lemma reduces the leading integral analytically:

```text
g_d(w)=|Gamma(d+i w)|^2,
integral dk f_d(w,k) = 4 pi g_d(w)/Gamma(2d),
integral dv g_d(v)g_d(y-v)
 = 2 pi Gamma(2d)^2 |Gamma(2d+i y)|^2/Gamma(4d),
C_d = 2^(4d)/(2 pi Gamma(4d)) integral dy |Gamma(2d+i y)|^2 H(y)
    = 2^(4d) Gamma(2d+1)^2/Gamma(4d+2)
    = Gamma(3/2) Gamma(2d+1)/Gamma(2d+3/2).
```

The integrands are nonnegative and exponentially integrable for d>1.
Factorization of momentum integrals is exact, not a physical approximation.
Numerically challenge it with direct f_d momentum quadrature at d=1.25,
1.5,2, frequencies0,.7,2; require relative <1e-8. Evaluate the full
separable four-dimensional leading integral without replacing momentum
integrals by their analytic forms, and compare with C_d to <1e-8.
Independently integrate the reduced one-dimensional Barnes expression at
40 digits to relative <1e-25. No sampled-data fitting in either route.

## Boundary prediction

For the generalized-free real primary, pair reconnections in the source's
exact finite-integer-n Wick contractions give

```text
pair_n(s) = n/2 sum_j [sin(s/n)^(4d)/sin(pi j/n)^(4d)
                  + (sin(s/n)^2/(sin(pi j/n)^2-sin(s/n)^2))^(2d)].
```

At d=3/2, derive the replica continuation using the exact residue
polynomials S_p(n)=sum_{j=1}^{n-1}csc(pi j/n)^(2p), p=3,4. Their
derivatives at n=1 are C=16/35 and S4'/S3'=8/9. Thus the unfitted prediction is

```text
D2_boundary = C sin(s)^6 [1+(4/3)sin(s)^2+O(s^4)]
            = C s^6 [1+s^2/3+O(s^4)]
            = (1024/35)(R/alpha)^6 [1-(2/3)(R/alpha)^2+O((R/alpha)^4)].
```

The target R^8 coefficient comes from both pair channels, including
finite-separation terms omitted by simply expanding the leading formula.
Check exact finite-n sums at n=2,3,4,5 and s=.08,.04,.02 using50digits:
the leading error is O(s^2), and the prediction's relative remainder is
O(s^4). Require improved errors by>5 and halving ratios12..20, with all
remainders >1e-20. Do NOT analytically continue fitted integer-n samples.

At d=3/2 three-replica cycles first contribute at s^9. Consequently the
R^8 coefficient belongs to full leading-in-G relative entropy, but the
next remainder of FULL D is generically O(R^9), not O(R^10). The R^10
absolute/O(R^4) relative remainder tested here belongs to D2 only.
Control the order counting by enumerating real-scalar Wick pairings at
n=2,3,4 and counting non-internal pairs; minimum nonzero count must be2,
and a three-replica connected cycle has3. A non-Gaussian state is retained;
Wick contractions apply to the underlying vacuum correlators only.

## Fixed numerical challenge and scope

Use tensor Gauss-Legendre quadrature, w in[0,12], k in[-20,20], base
96 frequency/192 momentum nodes, refinement160/320. A larger-domain
check uses w in[0,16], k in[-26,26],192/384 nodes. Require individual
coefficient changes <1e-8. These are convergence checks, not certified
global bounds. Gamma functions evaluated in log form; H(0) handled.

Centered radii .08,.04,.02, d=1.5, alpha=1: compare our bulk D2 integral
with the frozen boundary leading and R^8 predictions. Require improvement
>5 and corrected relative remainder halving ratios12..20, resolved>1e-12.
Omitting a pair channel or changing C by1/2 must fail the leading target
at1e-8. Check positive D2 and exact polynomial coefficient algebra.

At these radii, combine D2 with the separately computed area and bulk
modular terms: Sbulk_truncated=Kbulk-D2, Sboundary_truncated=Kboundary-D2.
This combination is order-consistent but their resulting equality reuses
the previously tested modular identity, so it is NOT a new independent
test of full FLM. Keep that limitation explicit in the report.

Archive sources and code hashes, exclusive-create report, exact JSON
serialized replay, focused tests plus existing holographic regression tests.
No novelty claim: this is a finite-order consequence of published exact
coefficients. R^8 prior-art and off-center mode/independent challenge remain
required; no discovery, full entropy, string completion or many-worlds claim.
