# Actual mixed-source null force and the shape/state limit

2026-10-24. Prospective argument for the next bulk-ledger input. The preceding
interaction answered the user's goal-editor question; it did not evaluate
a new physical coefficient. The completed literature review changes the
next action: calculate the canonical force, but retain its precise entropy
domain qualifications. The full order-G reconstruction remains unfinished.

## Fixed state and canonical convention

Use unit AdS3 radius, the minimally coupled real scalar m^2=-3/4,
Delta=D=3/2, standard reflecting boundary conditions, the AdS vacuum,
and rho_p=(1-p)rho_vac+p|1_T><1_T|, 0<=p<1. The smooth angularly uniform
Euclidean source is exactly the one in
[the mixed preparation](holographic_mixed_preparation_argument_20261024.md):
j(t)=exp(-t-1/t-1/(2-t)), 0<t<2, with gap T>=1. Neither the pure
double-trace source nor a Gaussian finite-p state is being substituted.

Let a=tan(alpha/2), alpha=pi/4, zeta=exp(-T-t+i phi),
w=i(zeta-1)/(zeta+1)=b_x+i b_tau, and I(D)=integral j(t)exp(-Dt)dt.
The flat boundary source measure divided by its known primary amplitude is

```
dmu = [j(t)exp(-Dt)/I(D)] dt dphi/(2pi) * 2^D/|1+zeta|^(2D),
Zbar = sum_n |b_n/b_0|^2,
b_n/b_0 = (D)_n/n! exp(-2nT) I(D+2n)/I(D).
```

The conformal factor follows by differentiating w with respect to
log(zeta); the normalization 1/sqrt(2pi) is the already fixed canonical
bulk/boundary mode normalization. Each source leg is summed coherently
BEFORE taking its squared modulus. An incoherent average of point-source
stress would prepare a different state.

On the future horizon with affine coordinate lambda>=0 and transverse Y,

```
A=(a^2+|w|^2)cosh(Y)-2a b_x sinh(Y),
B=(|w|^2-a^2)/2-i a b_tau,
v_T(lambda,Y)=a^D/sqrt(2pi Zbar) integral dmu (A+lambda B)^(-D),
v'_T=-D a^D/sqrt(2pi Zbar) integral dmu B(A+lambda B)^(-D-1),
v''_T=D(D+1)a^D/sqrt(2pi Zbar) integral dmu B^2(A+lambda B)^(-D-2).
```

Here v_T=<0|Phi|1_T>. For T>=1, |w|>=tanh(1/2)>a, so Re B>0 and
A>0 uniformly after dividing A by cosh(Y). The principal power is the
Euclidean continuation without a branch crossing. Vacuum subtraction gives

```
delta<T_lambda,lambda>=2|v'_T|^2,
s_can(Y)=-2pi integral_0^infinity delta<T_lambda,lambda>d lambda
        =-4pi integral_0^infinity |v'_T|^2 d lambda.             (1)
```

Equation (1) is the canonical modular-energy shape density, and the
sequential shape derivative of the vacuum first-law coefficient. Reflection
gives the same past-horizon force. The affine probability derivative is
taken at p=0. Interpretation as the reversed-order entropy derivative
requires the qualifications below. The factor two is the number-state
Wick contraction, not the pure-source bra/ket factor from the older pilot.

Put lambda=cosh(Y)q/(1-q), 0<q<1, and
Abar=a^2+|w|^2-2a tanh(Y)b_x. Then an endpoint-regular integral is

```
s_can(Y)= -2D^2 a^(2D)/Zbar * sech(Y)^(2D+1)
 integral_0^1 dq (1-q)^(2D)
 |integral dmu B/[Abar(1-q)+qB]^(D+1)|^2.                    (2)
```

The positive gap bounds the inner denominator away from zero. In particular
|s_can(Y)|<=C sech(Y)^4 uniformly for T>=1. This controls the transverse
radius-family moment, both horizon endpoints, and the constant-flat-cut
flux (whose weight is exp(-Y)). It is not an entropy error certificate.

## Independent global-mode and spatial-energy checks

Use the existing KG-normalized radial modes u_n(r), n=p_mode=q_mode, and
v_T(t,r)=sum_n (b_n/b_0)u_n(r)exp[-i(D+2n)t]/sqrt(Zbar). This is an
independent evaluation of v and its null derivative, without a boundary
source quadrature. For A_g=1+r^2 and angularly uniform v,

```
delta<T_tt> = |partial_t v|^2+A_g^2|partial_r v|^2
              +A_g m^2 |v|^2.                              (3)
```

The negative mass squared is retained. At t=0 the ball wedge Killing field
is xi^t=2pi[(r/sqrt(A_g))cos(phi)-cos(alpha)]/sin(alpha). Write
s=sin(alpha), c=cos(alpha), u=1/sqrt(A_g),
Phi(u)=acos[c/sqrt(1-u^2)], and E(u)=delta<T_tt>(r(u)). Then

```
K_bulk = 4pi/s integral_0^s du E(u)/u [sqrt(s^2-u^2)-c Phi(u)],
d_alpha K_bulk = 4pi/s^2 integral_0^s du E(u)/u
                              [Phi(u)-c sqrt(s^2-u^2)].      (4)
```

There is no moving-boundary term because xi vanishes on the original cut.
The state is held fixed. The previously reviewed radius deformation is
delta X^p=delta X^m=-cosh(Y)delta alpha/sin(alpha), hence the independent
check is

```
d_alpha K_bulk = -2/sin(alpha) integral_R cosh(Y)s_can(Y)dY.  (5)
```

The mode sum, spatial energy and boundary-source null flux share physical
normalization, but have different integration formulas. Their agreement
tests the actual wavepacket, not merely a fitted primary limit.

At T=infinity, the known normalized primary is
v=(2a)^D/[sqrt(2pi)(A+lambda B)^D], with
A=(1+a^2)cosh(Y), B=(1-a^2)/2+i a. Direct integration gives

```
J(c)=integral_0^infinity (1+2cu+u^2)^(-5/2)du
    =(c+2)/[3(1+c)^2],
s_primary=-(3/4)sin(alpha)^3*(c+2)/(1+c)^2 * sech(Y)^4,
K_bulk,primary=3pi(1-c)^2/[4 sin(alpha)],
d_alpha K_bulk,primary=(3pi/4)sin(alpha)^2*(c+2)/(1+c)^2.      (6)
```

The last two expressions also follow from (3)-(4), using
delta<T_tt>=2D(D-1)(1+r^2)|v|^2. They describe BULK matter modular
energy, not the boundary result 2D(1-alpha cot(alpha)). The elementary
identity integral sech(Y)^3 dY=pi/2 verifies (5) analytically. Reproducing
these controls is not a novelty claim.

## Improved stress needs its cut term

For xi=1/8 define F=delta<Phi^2>=2|v|^2. The fixed-background conformal
map does not change the minimally coupled metric stress:

```
T_imp=T_can-xi F'',
F'=4 Re(v* v'),   F''=4(|v'|^2+Re(v* v'')),
s_can=s_imp+2pi xi F'(0).                                  (7)
```

All state-dependent infinity terms vanish by the positive-gap decay.
For the primary, the cut term is
-2xi D sin(alpha)^3 cos(alpha)sech(Y)^4, or -3/32 sech(Y)^4 at alpha=pi/4.
The old pure-source one-third ratio does not apply. Test improved stress
integrated directly, then add the cut term; do not build the check by
defining improved flux as canonical minus the endpoint result.

## A conditional uniform shape/state argument

The [separate literature review](holographic_mixed_null_shape_literature_review_20261024.md)
checks the actual hypotheses of [Ceyhan-Faulkner](https://arxiv.org/abs/1812.04683)
and [Hollands-Longo](https://arxiv.org/abs/2503.04651). A finite BKM norm
does not itself establish their mixed-state representative/domain premise.
Keep that gate open. A second route uses the regular free-field
[QNEC proof](https://arxiv.org/abs/1509.02542), SSA and the canonical null
modular Hamiltonian in its continuum null-quantization prescription.
Reflection doubling identifies constant Dirichlet wedges with the odd
factor of the full flat free field; tensoring the even vacuum preserves
relative entropy exactly. This covers the regular mixed Fock state under
that prescription; it is not an arbitrary-regulator theorem.

Here is the remaining elementary argument, with convexity a named premise.
Let W(cut) be constant P-translated wedges in the flat Dirichlet frame.
Suppose D_p(cut)=D(rho_p|W(cut)||omega|W(cut)) is convex for |cut|<=c0.
Enclose these wedges in the ball alpha_big=.82. The endpoint map
P=(a+u)/(a-u) gives u_cut=a(cut-1)/(cut+1). Thus containment follows from
a(1+c0)/(1-c0)<tan(alpha_big/2); choose c0=.01. The other null endpoint
is unchanged, and the finite diamond fits in this larger diamond.

The mixed-wavepacket common-GFF BKM construction extends to alpha_big
because tan(alpha_big/2)<tanh(1/2). Its explicit all-s bound is obtained
by replacing alpha by alpha_big in the reviewed formulas:

```
R=tan(alpha_big/2), m=tanh(1/2), r=exp(-1),
delta=atan[m(m^2-R^2)/(2R)]>0,
M=(2sin(alpha_big))^D/(1-r)^(2D),
B=M^4[2^(-2D)+(4sin(delta)^2)^(-2D)], Q_big<=B/2.
```

Data processing and the existing affine-mixture entropy inequality imply
0<=D_p(cut)<=L(p)=B[p+(1-p)log(1-p)]=O(p^2), uniformly in this interval.
Any convex function valued in [0,L] on [-c0,c0] has absolute secant slopes
at most 2L/c0 inside [-c0/2,c0/2]. For a signed compact profile f(Y), the
flat displacement is g(z)=z f(log z), z=exp(Y). Put F=||g||_infinity.
Geometric nesting gives W(|h|F) subset R(hf) subset W(-|h|F), and hence

```
|D_p(R(hf))-D_p(W(0))| <= (2L(p)/c0) |h| F.                 (8)
```

No convexity for a sign-changing cut is assumed. Dividing by p|h| makes
the remainder O(p), uniformly as h->0. Thus the leading shape coefficient
of vacuum-subtracted entropy is (1) in the canonical prescription, with
one-sided limsup/liminf control if differentiability at fixed p is not
proved. The state-independent vacuum piece is subtracted throughout.
Equation (8) does not assert an ordinary derivative exists at every p.
It does not prove the abstract HSMI domain hypothesis. Nor does it justify
a simultaneous G limit, moving metric, arbitrary cut counterterm, or
noncompact shape theorem. The radius-family check instead has the direct
spatial derivation (4) and the integrable flux tail.

## Ledger boundary

This supplies a G^0 leading matter force for the actual affine mixed
source, subject to explicit entropy qualifications. QES displacement
also needs the same state's order-pG metric force and the area Jacobi
operator. A force by itself is neither that displacement nor the order-G
surface entropy. The interacting four-leg contour, complete matter and
counterterm contributions, and published PURE-source volume/surface
benchmark remain independent obligations. Do not append these bulk terms
to an already complete boundary entropy and double count them.
