# Independent full crossed-metric review — 2026-10-24

**Accept the candidate as the full linearized Einstein response to the
specified crossed stress, uniquely within the stated diagonal symmetric
ansatz with a regular axis and fixed boundary clock.** Its normalization,
Poincare expression, separated boundary Ward coefficient, radial pairing,
and one-sided finite-cutoff asymptotic all pass independent analytic
checks. In particular,

```text
R6 B_epsilon/G = (9/2)log(R/epsilon)-15/8
                -(63/2)(epsilon/R)^2+O((epsilon/R)^3).
```

**Do not promote this result to a reciprocal regulated graviton covariance,
a completed composite two-point correction, the selected modular diagram,
or entropy.** The distinction between a full-space response paired over a
cut region and a common two-vertex regulator remains substantive.

This review addresses the frozen [argument](holographic_bulk_crossed_metric_argument_20261024.md)
and [protocol](holographic_bulk_crossed_metric_protocol_20261024.md), using
the preceding [trace review](holographic_bulk_crossed_trace_exchange_review_20261024.md),
the [canonical action audit](holographic_bulk_gravity_hessian_argument_20261013.md),
and the [October 15 domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md).
Only this new review is written. Checks used analytic derivations and
in-memory symbolic algebra, with bytecode writing disabled and numerical
libraries restricted to one thread. No parent production or quadrature
was rerun, no frozen input was changed, and no external contact or goal
change was made. The later parent receipt and separate modular memo were
read, with their evidence distinguished below.

**1. Canonical source and Einstein normalization**

Use A=1+r2, D=3/2, C=R^(-3)/(2 pi), and F=C A^(-3/2). The two legs obey

```text
partial_eta B_b=-D B_b,       partial_eta B_c=+D B_c,
partial_r B_b=-D r B_b/A,    partial_r B_c=-D r B_c/A,
grad B_b.grad B_c = D2 F(1-2/A).
```

Substitution into the minimally coupled polarized stress gives exactly

```text
S_etaeta=-(3/4)AF,
S_rr=(3/2)F/A,
S_phiphi=r2 F[-3/4+9/(4A)],
tr S=9F/(4A).
```

The mixed eta-r stress cancels between the two polarized derivatives.
The radial conservation equation also vanishes exactly. The source is
neither traceless nor equivalent to the old same-label mean source.
Its negative Euclidean eta-eta component is consistent with Wick rotation
of a positive Lorentzian energy; changing that sign would spoil Einstein's
equations below.

The factors are fixed by the existing action convention: the gravitational
quadratic bulk Taylor term is integral h:E[h]/(32 pi G), and the scalar
linear vertex is -integral h:S/2. Therefore E[h]=8 pi G S. No known
anomalous dimension or binding coefficient enters this derivation.

The primary-state comparison has an independent elementary explanation.
The lowest Lorentzian scalar mode is

```text
u0=(2 pi)^(-1/2) exp(-i D t) A^(-D/2).
```

Its KG norm is one because 2D integral_0^infinity r A^(-D-1) dr=1.
For a real scalar, the vacuum-subtracted one-particle stress is
2S(u0,u0*). Continuing its two legs to Euclidean time therefore gives
S_bc as half that stress times R^(-3). This checks the polarized source;
it does not identify the double-trace preparation with a primary/vacuum
mixture.

**2. Independent full Einstein derivation and restricted uniqueness**

To derive the equations rather than assume the radial constraints, take
the general diagonal metric

```text
ds2=f(r) exp(2 beta(r)) d eta2 + dr2/f(r) + r2 d phi2.
```

Direct Christoffel and Ricci contraction gives the exact mixed components
of the cosmological Einstein tensor G^a_b-delta^a_b:

```text
eta:  f'/(2r)-1,
r:    f'/(2r)+f beta'/r-1,
phi:  f''/2+(3/2)f' beta'+f(beta''+beta'^2)-1.
```

All off-diagonal components vanish. An independent symbolic contraction
reproduced these three expressions with zero residual. Set f=A+a and
retain first order in a,beta. The equations E[h]=8 pi G S are

```text
a'/(2r) = -6 pi G F,
a'/(2r)+A beta'/r = 12 pi G F,
a''/2+3r beta'+A beta'' = 8 pi G F[-3/4+9/(4A)].
```

The first two yield a'=-12 pi G rF and beta'=18 pi G rF/A. With
k=12 pi G C, their general solution is

```text
a=a0-k(1-A^(-1/2)),
beta=beta0-(k/2)A^(-3/2),
h_etaeta=a0-k+2 beta0 A,
h_rr=[k(1-A^(-1/2))-a0]/A2,
h_phiphi=0.
```

Substitution into the third equation gives zero residual independently;
the angular equation has not been omitted. All three source equations
were also checked symbolically after substituting k=12 pi G C.

At fixed phi period 2 pi, smooth polar geometry requires f(0)=1, hence
a0=0. A nonzero a0 is a conical mass mode, not another smooth-axis
solution with that period. The leading boundary coefficient of d eta2
is changed by 2 beta0, so the fixed clock requires beta0=0. This gives
precisely the candidate. Near the axis,

```text
h_rr=(k/2)r2+O(r4),    h_etaeta=-k.
```

In transverse Cartesian coordinates the radial term is smooth; it is not
a hidden defect. These conclusions concern the first-order response.
Inserting the displayed a,beta into the nonlinear metric does not claim
an exact nonlinear matter solution.

Uniqueness is proved within diagonal areal gauge and the imposed
eta/phi-independent, reflection-compatible sector. It is not uniqueness
among arbitrary metric representatives. Pure gauge fields, nonsymmetric
boundary data, and other source-supported boundary extensions are outside
that ODE argument. If “symmetric” means only two Killing fields without
the diagonal/reflection restriction, twist and gauge sectors require
their own conditions. The frozen argument states the appropriate narrow
uniqueness claim.

**3. Poincare form, global domain, and the previous trace split**

For D_b=z2+|x-b|2 and D_c=z2+|x-c|2,

```text
A=D_b D_c/(R2 z2),    eta=(1/2)log(D_b/D_c)
```

reproduce both original mixed scalar kernels, including their factors
1/sqrt(2 pi). The identity A>=1 follows, with b,c placed at (+/-R/2,0),
from

```text
D_b D_c-R2 z2=(z2+x2+y2-R2/4)^2+R2 y2.
```

Since dr2=dA2/[4(A-1)], rationalizing 1-A^(-1/2) gives

```text
h=-k d eta2 + k dA2/[4 A^(5/2)(sqrt(A)+1)].
```

The coefficient is finite at A=1, and dA vanishes on the axis. The
Poincare tensor therefore extends smoothly there. This coordinate
conversion was checked symbolically independently of the parent's
three-coordinate metric-jet implementation.

The source and response are bounded in geometric norm for a fixed
separated pair, but are not globally L2. Their nonzero norms are
independent of eta, which ranges over the whole real line; the radial
integrals are finite while the eta integral diverges. Consequently the
October 15 L2 inverse/domain theorem still cannot be imported unchanged.
The endpoints eta=+/-infinity approach the boundary insertions. Regularity
at finite interior points and a fixed leading metric away from those
insertions do not determine their distributional boundary prescription.
The estimates are also not uniform as R tends to zero.

There is no inconsistency with psi=-pi G F from the trace review.
The present areal-gauge field has

```text
tr h=-k A^(-3/2)=-12 pi G F,
tr(2 psi g)=-6 pi G F.
```

Thus h-2 psi g is not itself a TT metric in this gauge. It solves the
remaining sourced Einstein equation, with vanishing Einstein trace, but
a further gauge/domain treatment is needed before identifying it with a
specified TT inverse. Adding an unchanged old TT response to this full
metric, or treating this residual as automatically TT, would be incorrect.
For b=c the crossed construction degenerates; the earlier qualification
about the homogeneous field -pi G B_b2 remains in force.

**4. Leading FG tensor and the separated Ward coefficient**

Away from b,c let eta0=log(|x-b|/|x-c|), v=grad eta0, and
a(x)=|x-b|2|x-c|2/R2. Then |v|2=1/a and A=a/z2+O(1). The candidate gives

```text
h_zz=k|v|2+O(z),    h_zi=O(z),
h_ij=-k v_i v_j+O(z2).
```

With the active convention h -> h+Lie_xi g, the leading radial shift
xi^z=-k|v|2 z3/4 cancels the constant h_zz and adds
+k delta_ij|v|2/2 to h_ij. A tangential shift of order z4 and higher
radial terms complete FG gauge; they do not change this g_(2). Thus

```text
g_(2)ij=-k[v_i v_j-delta_ij|v|2/2].
```

It is traceless. Its divergence is zero away from the insertions because
v is a gradient and div v=0. Independent rational differentiation with
b,c at (+/-R/2,0) verified both the norm identity and this divergence.
The leading radial shift alone is not a complete finite-z FG construction.
Its coefficients are singular at the insertions, so its harmlessness on
an ordinary boundary patch does not remove endpoint/source terms.

Use the boundary variational convention matching the local action audit,
delta I_ren=-integral T_BY^ij delta g_(0)ij/2. Off the source insertions,
on the flat boundary,

```text
T_BY,ij=[g_(2)ij-delta_ij tr g_(2)]/(8 pi G).
```

This is the standard Einstein–Hilbert/GHY plus area-counterterm response
in the stated sign convention. In complex coordinates use
T(w)=-2 pi T_BY,ww and

```text
partial_w eta0=(1/2)[1/(w-b)-1/(w-c)].
```

For the candidate alone this gives

```text
T(w)[h]=(3 d_bc/8) (b-c)^2/[(w-b)^2(w-c)^2],
d_bc=R^(-3).
```

The two-external-scalar insertion produces **2S_bc**, since the mixed
coefficient in S(j_b B_b+j_c B_c,j_b B_b+j_c B_c) is 2j_b j_c S_bc.
Its normalized metric response is therefore 2h/d_bc. The resulting
Ward ratio is

```text
<T(w) O(b) O(c)>/<O(b) O(c)>
 = (3/4) (b-c)^2/[(w-b)^2(w-c)^2]
 = (D/2) (b-c)^2/[(w-b)^2(w-c)^2].
```

The sign and coefficient pass. This factor two belongs to the Ward
insertion; it must not be used to double h again inside the definition
of B. Distributional contacts at b,c, finite source counterterms, and
the full generating functional are not determined by this separated
Ward check.

**5. Radial pairing and the exact finite-cutoff reductions**

Raising the stress indices with the background metric gives

```text
S:h = k C[(9/4)A^(-5/2)-(3/2)A^(-3)]
    = 9 pi G C2 A^(-5/2)[3-2A^(-1/2)] > 0.
```

Integrating with 2 pi r dr, per unit eta, yields

```text
integral 2 pi r dr S:h = (3/4)pi k C
                     = 9 pi2 G C2 = 9G/(4R6).
```

The contraction identity and the exact radial integral were independently
checked symbolically. This finite density does not make the full eta
integral finite.

For the declared one-sided cutoff, the displayed embedding gives
sqrt(A)cosh eta+r cos phi <= K, K=1/(2 delta). Hence its allowed eta
length is exactly 2 arcosh[(K-r cos phi)/sqrt(A)] when the argument
exceeds one, and zero otherwise. Changing to u=A^(-1/2), with
r dr=-u^(-3)du, gives the argument's coefficient 9/(4 pi) and weight
P(u)=u2(3-2u). The angle threshold
u_star=4 delta/(1+4 delta2) follows from Ku=1+sqrt(1-u2). The protocol's
angle splitting is correct for its delta<=0.2 cases.

The incomplete-beta reduction is also correct. For p>1, Feynman
combination of D_b^(-p)D_c^(-p), followed by the planar integral, yields

```text
pi Gamma(2p-1)/Gamma(p)^2
 times integral_0^1 dt w^(p-1) R^(2p)
 times integral_epsilon^infinity dz
           z^(2p-3)(z2+wR2)^(1-2p),    w=t(1-t).
```

The substitution q=wR2/(z2+wR2) gives

```text
J_p=pi Gamma(2p-1)/(2 Gamma(p)^2)
    times integral_0^1 dt B_(w/(delta2+w))(p,p-1)/w.
```

Thus R6 B/G=(9/(4 pi))[3J_(5/2)-2J_3]. Also
J_3=4 pi2 R6 H, reducing to the protocol's J_3=4 pi2 H at R=1.
These reductions retain the actual z=epsilon surface; multiplying the
radial density by an arbitrary eta length would not fix the finite part.

**6. Endpoint control and the finite constant**

The fixed-u expansion alone would not justify integration near u=0.
The following split closes that gap. For sufficiently small delta split
the interval at u=8 delta. On the lower interval, the exact nonnegative
eta length is bounded by a constant, while

```text
integral_0^(8 delta) u2 |log(u/delta)| du = O(delta3).
```

Consequently replacing that endpoint by its logarithmic approximation
has only an O(delta3) weighted error. On the upper interval set
t=u/(2 delta)>=4 and q=sqrt(1-u2). The whole angular circle is allowed.
Expansion of arcosh(t-q cos phi), with the angular odd terms cancelled,
gives the uniform average

```text
average_phi ell_eta
 = 2 log(u/delta)-2 delta2(2-u2)/u2+O(delta4/u4).
```

Multiplication by P(u) makes the remainder integral O(delta3). Extending
the explicit delta2 correction down to zero costs another O(delta3).
The required exact moments are

```text
integral_0^1 P(u)du=1/2,
integral_0^1 P(u)log u du=-5/24,
integral_0^1 (3-2u)(2-u2)du=7/2.
```

They give

```text
R6 B/G=(9/2)log(1/delta)-15/8-(63/2)delta2+O(delta3).
```

This proves the frozen asymptotic interchange and finite constant, with
an additional unfitted correction. At delta=1e-5 it predicts a shift
-3.15e-9 from -15/8, agreeing with the subsequently read parent result.
The negative finite constant is compatible with the positive exact
pairing; it is the constant left after subtracting a positive divergence.

For the original compact source, R stays in a fixed positive bounded
interval. The error estimate is therefore uniform on its source-pair
support. Reusing the already defined N and L gives

```text
W_cross,metric/G = 9N log(1/epsilon)+9L-(15/4)N+o(1)
```

under the same one-sided convention. No new source quadrature or change
of source normalization is required. The correlated pair-label average
must still be retained; separately averaging the two stresses changes
the graph.

**7. Covariance, gauge and modular qualifications**

The canonical h[T]=(1/2)<hh>T relation, together with M_cross=8 S_bc
tensor S_bc and the +<hh>:M/8 term in log Z, gives W_cross=2B when the
chosen response is used in that pairing. This conditional factor agrees
with the previous trace review. It supplies neither a self-adjoint
boundary domain nor a common cutoff prescription.

Here h_bc is sourced throughout H3 and only its pairing vertex is
restricted to z>=epsilon. Cutting off both source vertices, or solving a
finite-wall Green problem, is a different operation. The previous scalar
analysis explicitly shows that boundary contributions can survive this
change. Its positivity argument must not be transferred to the full
tensor kernel: the sign or net size of the full change has not been
calculated. The completed action must select and compare the prescriptions.

Likewise, conservation alone does not make the cut pairing gauge
independent. For a smooth vector xi at a finite boundary,

```text
integral_Omega S:Lie_xi g
 = 2 integral_boundary n_a S^ab xi_b.
```

The EH/GHY surface action, source/operator variations and any corner
terms must account for this boundary form. Fixed leading g_(0) away
from the insertions is insufficient to erase it. A family of regular
classical solutions is not, merely by satisfying Einstein's equations,
the inverse of one common gauge-fixed quadratic action on the required
source space.

The separate [modular gate memo](holographic_bulk_crossed_metric_modular_gate_20261024.md)
was read. Its topology distinction also follows directly from the local
Wick ledger: S_bc(X)S_bc(Y) sends one b and one c leg to each vertex,
whereas the mean block S_bb(X)S_cc(Y) sends both identical labels to
one vertex. The crossed t/u topology therefore cannot be identified
with the selected mean s-channel Figure 4(a) just by continuing this
Euclidean metric. The memo's primary-paper/contour audit is separate
work, not a paper audit repeated here. The physical SK covariance,
causal branch weights, original modular volume and actual surface still
require their own identification.

No comparison with a known anomalous dimension was used as evidence for
the metric or finite part. Interpreting this partial logarithm as a
complete renormalized two-point logarithm would require the other
sectors and their common boundary/composite prescription. It would
still not compute entropy.

**8. Evidence and finite disposition**

Independent symbolic checks returned zero residuals for the exact
three-component Einstein formulas, all three sourced linearized
equations, the invariant contraction, the Poincare radial coefficient,
and the separated boundary norm/divergence identities. Exact integration
gave the radial density and all three asymptotic moments. These checks
did not call the parent's metric or quadrature code.

The completed [parent receipt](../data/derived/holographic-bulk-crossed-metric-v1/report.json)
was read without replay. It records all fourteen gates passing, including
maximum Poincare Einstein error 6.833e-15, real-step error 1.004e-9,
beta/geodesic relative disagreement <=4.622e-16, and finest
logarithm-subtracted B=-1.87500000314999998. Its projected coefficient
of log(1/epsilon) is 1.6157658493417323e-5 and its one-sided finite
part is 3.7524098252569883e-6. Those are parent numerical evidence,
not certified global error bounds or independent numerical reproductions.

The frozen input hashes read for this review are

```text
argument  ff4b62ccdcb49aca456cc037c0200e2ee870c60ba394c81e4e21c19b00c8fc71
protocol  b85d23333cdfd1201ea5973b024fff59fe698add899eb9192afdc69e1b4e2a3e
```

The accepted claims are finite:

1. The canonical crossed source and the complete linearized Einstein
   solution, with all components and action factors as stated.
2. Smooth axis, fixed off-insertion boundary clock, and uniqueness in
   the specified diagonal symmetric gauge sector.
3. The Poincare expression and the separated primary Ward coefficient,
   including the distinction between S_bc and the 2S_bc Ward insertion.
4. The radial density, both exact one-sided cutoff reductions, their
   logarithm and finite constant, and the uniform compact-source projection.

The remaining gates are also finite: a common reciprocal covariance and
its boundary/gauge/source extension; completed action and composite/contact
renormalization including the other same-order sectors; and the actual
original-state SK/modular volume–surface calculation and entropy sum.
The broader strategy reassessment remains separate from this successful
analytic gate. A four-distinct-boundary-point reciprocity/exchange test
may avoid this particular coincident-composite divergence, but still
needs its own boundary-form and common-inverse justification. No such
test, production, or physical tree-amplitude acceptance is performed here.
