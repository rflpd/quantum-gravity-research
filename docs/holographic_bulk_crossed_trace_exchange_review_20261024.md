# Independent crossed-trace exchange review — 2026-10-24

**Accept the scalar response and all displayed constants and signs for the
specified separated-source representative.** The fastest scalar convolution
exists despite the failure of the point-source L2 hypotheses. The finite
boundary conversion is nonzero, and the original compact-source projection
is uniform. **This does not identify a regulated physical graviton covariance
or an entropy contribution.** In particular, the specified pairing cuts off
the observation integral while using a full-H3 response; cutting off both
vertices defines a different quantity. The coincident-source limit also
requires a separate boundary analysis.

Reviewed inputs are the frozen [argument](holographic_bulk_crossed_trace_exchange_argument_20261024.md)
and [protocol](holographic_bulk_crossed_trace_exchange_protocol_20261024.md),
the previous [two-stress review](holographic_bulk_two_stress_review_20261024.md)
and [trace supplement](holographic_bulk_two_stress_trace_20261024.md),
the [October 15 domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md),
and the [compact-source protocol](holographic_bulk_source_compact_protocol_20261001.md).
Only this new review is written. Independent checks used analytic estimates
and in-memory symbolic algebra with bytecode writing disabled and numerical
libraries restricted to one thread. No parent script or source quadrature
was rerun, no frozen file was changed, no external contact was made, and no
goal status was changed. The proposed full-metric candidate is outside this
review and has not been evaluated here.

**1. Trace, action and finite polarized signs**

For the canonical minimally coupled scalar, m2=-3/4, and two KG solutions,
let F=uv and a=grad(u).grad(v). Direct contraction gives

```text
Box F = -3 F/2 + 2a,
tau = tr S(u,v) = -a/2 + 9 F/8 = -(Box-3)F/4.
```

The conformal Einstein variation and its trace are

```text
E[2 psi g] = -Hess psi + g(Box psi-2 psi),
tr E[2 psi g] = 2(Box-3)psi.
```

Thus E[h]=8 pi G S requires (Box-3)psi=4 pi G tau, and
psi=-pi G F has the correct sign and normalization. Substitution into
integral h:E[h]/(32 pi G) and the matter vertex -integral h:S/2 gives
the argument's bulk action

```text
I_conf,bulk = integral psi(Box-3)psi/(8 pi G) - integral psi tau.
```

This is an interior Euler–Lagrange calculation. A finite-boundary
variational problem still needs the boundary action and its allowed data.
The remainder Q=S-E[2 psi g]/(8 pi G) is locally conserved and traceless
by Bianchi and the trace equation; those properties do not establish its
global TT operator domain.

On any finite smooth region, with outward normal n, Green's identity gives
exactly

```text
B12 = (pi G/2) integral F2(Box-3)F1,
B12-B21 = (pi G/2) integral_boundary
                         (F2 n.grad F1-F1 n.grad F2).
```

For a smooth transverse, traceless test tensor t,

```text
integral t:E[2 psi g] = -integral_boundary n_a t^ab partial_b psi.
```

Both signs are correct. Neither identity proves reciprocity or trace/TT
decoupling without its boundary hypotheses. The October 15 argument removes
this pairing using a scalar H2 graph core, L2 stresses, and the specified
complete-H3 TT realization. The new point-source product is not in that
scalar graph domain.

**2. The scalar inverse is valid for b distinct from c**

Write A_b=z2+|x-b|2, A_c=z2+|x-c|2 and R=|b-c|>0. The mixed-leg
normalization gives

```text
F = z3/[2 pi (A_b A_c)^(3/2)],
tau_bc = (9/4) z2 R2 F/(A_b A_c) > 0.
```

There is a useful global proof stronger than a boundary-patch estimate.
Translate and rotate b,c to (-R/2,0),(R/2,0). Then

```text
A_b A_c-R2 z2 = (z2+x2+y2-R2/4)^2+R2 y2 >= 0,
0 < F <= 1/(2 pi R3),
|grad F| <= 3F,
0 < tau_bc <= (9/4)F.
```

The gradient bound follows from |grad B_b|=(3/2)B_b, with geometric
norms. Thus F and its gradient are bounded on complete H3 even though F
is not square integrable.

For A=-Box+3, the stated kernel

```text
G3(d)=exp(-2d)/(4 pi sinh d)
```

satisfies the separated radial equation, has unit small-sphere flux, and
obeys the exact positive integral

```text
integral_H3 G3(X,Y) dvol_Y
 = integral_0^infinity exp(-2d) sinh(d) dd = 1/3.
```

The convolution with tau_bc is therefore absolutely convergent. Apply
Green's identity on a geodesic ball of radius ell about X, excising a
small ball at X. The outer boundary form is bounded by

```text
C R^(-3) sinh(ell)^2 [G3(ell)+|G3'(ell)|] = O(R^(-3) exp(-ell)).
```

The inner flux supplies the delta normalization. Since AF=4 tau_bc,

```text
F(X)=4 integral G3(X,Y) tau_bc(Y) dvol_Y,
psi(X)=-4 pi G (G3 tau_bc)(X)=-pi G F(X).
```

This proves the convolution identity without importing an L2 resolvent
theorem. It also excludes a bounded homogeneous addition: a bounded
solution of Au=0 has bounded gradient by uniform interior elliptic
estimates on H3, so the same geodesic-sphere argument gives u=0.
Unbounded boundary-data solutions lie outside this conclusion. “Fastest”
specifies the Green kernel; the forced response itself need not have a
uniform normalizable falloff at the boundary insertions.

The argument's Poincare boundary estimate is consistent with this proof.
Near b, the remote leg is uniformly separated and

```text
F ~ z3/[2 pi R3 (z2+|x-b|2)^(3/2)].
```

Its planar integral on a fixed patch is O(z2), and that of |partial_z F|
is O(z). For fixed interior X, G3=O(z3) and partial_z G3=O(z2) there.
Including dSigma=z^(-2)d2x and n=-z partial_z gives an O(z3) Green form.
The global sphere proof also controls the Poincare point at infinity.

To see the L2 failure explicitly, use a small Euclidean half-sphere about
b, z=rho cos(theta). Then F tends to cos(theta)^3/(2 pi R3), while
dvol=rho^(-1)cos(theta)^(-3) d rho dOmega. Each insertion contributes

```text
(1/[8 pi R6]) integral d rho/rho
```

to the leading divergence of integral F2. The two insertions explain the
coefficient 1/(4 pi R6). Fixed-interior-point convolution existence is
therefore fully compatible with a divergent response pairing.

**Essential exclusion: b=c.** Here tau_bb=0 identically and G3 tau_bb=0.
Nevertheless -pi G B_b2 solves the homogeneous trace equation and is
unbounded near b. In fact

```text
integral_R2 B_b(z,x)^2 d2x = 1/(4z).
```

Its lower Green boundary form is order one, not vanishing. As c approaches
b, tau_bc tends to zero on each interior compact, but its boundary
concentration still contributes to the convolution. The R^(-3) bounds
above are not uniform in this limit. Consequently the crossed identity
must not be transferred to the old traceless mean branch: inserting
-pi G B_b2 there changes homogeneous scalar data and requires matched
tensor/boundary compensation. There is no contradiction with the vanishing
same-point canonical trace.

**3. Finite pairing and constants**

For these particular elementary legs, |grad B_b|2=(9/4)B_b2. It follows
that |grad F|2=F Box F+6F2 and hence

```text
Box(F2)=4F(Box+3)F,
B_conf = -3 pi G H_epsilon + (pi G/8) Phi_epsilon.
```

The outward normal on z=epsilon is -z partial_z. This fixes the sign of
Phi and of the finite conversion. The original volume integral has the
negative integrand and prefactor stated in the argument. In particular,
B_conf<0 at every finite epsilon for G>0.

Independent Feynman reduction reproduces the normalization constants:
the (3,3) denominator has parameter factor 30 and planar factor pi/5;
the (4,4) denominator has factors 140 and pi/7. The remaining z integrals
give precisely the three displayed parameter formulas. Expanding powers
of w=(s+w)-s reproduces all J,I2,...,I6 coefficients. In-memory symbolic
checks gave zero residual for the finite boundary identity already at
the parameter-integrand level, and for

```text
Phi = 8s partial_s H + 4s2 partial_s^2 H,     s=(epsilon/R)^2,
```

with the common R6 scaling understood. The latter also follows directly
by differentiating H with respect to its lower endpoint; it independently
fixes the surface-flux orientation.

The small-s expansion confirms, with a useful first correction,

```text
R6 H = -log(s)/(8 pi)-1/(16 pi)-3s/(4 pi)+O(s2 |log s|),
R6 Phi = -1/(2 pi)-6s/pi+O(s2 |log s|),
R6 B_conf/G = 3 log(s)/8+1/8+3s/2+O(s2 |log s|).
```

Thus the claimed logarithm -(3/4)log(R/epsilon), finite constant 1/8,
and conversion (pi/8)R6 Phi tending to -1/16 all pass. The bulk contact
piece alone has finite constant 3/16; the boundary converts it to 1/8.
The retained boundary term is not a QES charge or an independently
renormalized observable.

**4. Crossed factor, on-shell quartic and regulator qualification**

For the canonical half-vertex, h[T]=(1/2)<hh>T. Combining this with
M_cross=8 S_bc tensor S_bc and the +<hh>:M/8 term in log Z gives
W_cross,conf=2 B_conf for the specified response pairing. The sign is
for log Z; the effective action -log Z has the opposite sign. In scalar
notation the formal conformal covariance is -16 pi G g_X G3 g_Y,
consistent with the Euclidean conformal quadratic form rather than a
positive probability covariance.

Substitution of the particular solution gives the stated bulk action
-pi G integral phi2(Box-3)phi2/8. On free external scalar solutions,

```text
phi2(Box-3)phi2 = Box(phi4)/6-4phi4,
I_conf,bulk = (pi G/2) integral phi4
             -(pi G/48) integral_boundary n.grad(phi4).
```

The local vertex coefficient is therefore 12 pi G/4!, with the displayed
boundary completion. Four external Wick attachments to the two normalized
Q insertions give 4!/(sqrt(2))^2=12. Consequently

```text
W_local_contact = -6 pi G H,
W_cross,conf-W_local_contact = (pi G/4)Phi
                            -> -G/(8 R6).
```

This is an on-shell four-external-leg representation of the existing
trace response. It is not a new independent coupling, an off-shell
replacement of the full gravitational interaction, or a resolution of
line-sector coincidence contacts. Adding this quartic to the complete
minimal graviton exchange would double count.

There is a concrete finite-regulator limitation beyond the factor count.
Let Omega_epsilon={z>=epsilon}. The pairing actually computed is

```text
B_epsilon = -8 pi G integral_(X in Omega_epsilon, Y in H3)
                       tau(X) G3(X,Y) tau(Y).
```

Restricting the same full-space covariance at BOTH vertices would instead
give

```text
B_epsilon,sym = -8 pi G integral_(X,Y in Omega_epsilon)
                           tau(X) G3(X,Y) tau(Y).
B_epsilon-B_epsilon,sym
 = -8 pi G integral_(X in Omega_epsilon, Y outside Omega_epsilon)
                         tau(X) G3(X,Y) tau(Y) < 0.
```

This difference need not disappear at cutoff removal. Dilate two fixed
compact patches about b by epsilon, with scaled heights respectively in
(1,2) and (1/2,3/4). Hyperbolic volume and G3 are dilation invariant,
while tau_bc on these patches tends to a strictly positive function
proportional to R^(-3). Their contribution to the omitted integral has a
strictly positive limit. This suffices to rule out silently identifying
the quoted finite part with that of the symmetric double cutoff; the
latter is not calculated here. A Green problem with a finite Dirichlet
wall would be another distinct prescription.

Accordingly, the factor two is accepted as conditional bookkeeping for
the defined representative. A reciprocal regulated Gaussian covariance
requires the same source/window/domain at both vertices, or explicitly
matched exterior and boundary contributions. Neither the numerical
boundary identity nor the factor two supplies that missing prescription.
This qualification does not change any value of B,H,Phi as defined in
the frozen argument.

**5. Uniform original-source projection and its correlations**

At leading Q dimension 3, J_plane=Omega J_cyl and
d2w J_plane=Omega3 d tau dphi J_cyl. The Cayley distance identity is

```text
|w_b-w_c|2 = Omega_b Omega_c D_cyl,
D_cyl=2(cosh T-cos theta),    T=1+s1+s2.
```

It cancels the two source weights against R^(-6), so the projected N is
exactly the previously qualified leading compact ket norm. There is no
additional factor two from Q=:O2:/sqrt(2).

Both mapped supports are compact and lie on opposite sides of the cut.
The existing support bounds imply

```text
2 tanh(1/4) <= R <= 2 coth(1/4).
```

Omega is also bounded above and away from zero on the closed cylinder
supports, where 1/2<=|tau|<=5/2. Therefore the point-pair error
R^(-6)O((epsilon/R)^2 |log(epsilon/R)|) is uniform on these supports.
The smooth compact source supplies an integrable majorant. Projection
and the displayed asymptotic subtraction can be interchanged, giving

```text
W_cross,conf/G = (3/2)N log epsilon-(3/2)L+N/4+o(1),
(W_cross,conf-W_local_contact)/G -> -N/8.
```

Uniformity is for this fixed, gapped source family and fixed plane
defining function. It is not uniform when the preparation gap closes,
R approaches zero, or the source/regulator prescription changes.

The correlated source labels must be retained. The actual crossed block
contains integral J_-(b)J_+(c) S_bc(X)S_bc(Y), not the product of two
separately source-averaged stresses. Although the single average of F_bc
has O(z2) behavior near a source patch, the source average of F_bc2 also
has O(z2), rather than O(z4), behavior. Indeed, near the negative cap,

```text
integral db dc J_-(b)J_+(c) F_bc(z,x)^2
 ~ z2 J_-(x)/(8 pi) integral dc J_+(c)|x-c|^(-6).
```

The positive cap contributes its reflected counterpart. Multiplication
by z^(-3)dz d2x leaves precisely the logarithm with coefficient N/(4 pi)
in the smeared H. Smooth source preparation does not remove this
correlated exchange logarithm. The finite norm of a separately smeared
single response is not the relevant quadratic estimate.

For a common continuous angular rotation,
average log Omega=log 2-|tau|. This verifies the reduced formula for L.
Its bracket can also be written

```text
log(D_cyl)/2+log 2-T/2 = log(2 |1-exp(-T+i theta)|).
```

Since T>=1, this gives the independent sign and size check

```text
0 < log[2(1-exp(-1))] <= L/N <= log[2(1+exp(-1))].
```

A same-grid comparison with a direct Cayley sum is a useful implementation
test, but continuum common-angle averaging is not an exact identity for
a finite angular grid. For n equally spaced rotations the correction to
average log Omega is

```text
-(2/n) log |1-exp(-n|tau|) exp(i n phi)|.
```

This is exponentially small here and explains a possible nonzero
same-grid discrepancy without changing the continuum formula. The final
protocol refinement also changes both time and angle; its difference
should be described as a combined refinement, not an isolated estimate
of either error. Neither observation invalidates the reported gates.

**6. Verification record and unresolved gates**

The independent algebra checks returned zero residuals for the geometric
bound, radial Green equation, parameter-integrand boundary identity,
surface derivative identity and on-shell quartic identity; the Green
flux was 1 and its volume integral 1/3. These are independent analytic
and algebraic checks, not a replay of the production calculation.

The completed [parent receipt](../data/derived/holographic-bulk-crossed-trace-exchange-v1/report.json)
was read without rerunning its script. It records all ten gates passing,
including parameter/closed agreement <=7.638e-44, direct planar-flux
relative error <=1.555e-15, and a scalar inverse ratio 1/4. At
delta=1e-5 the conversion is -0.06250000007500000 and the
logarithm-subtracted pairing is 0.12500000015000000, consistent with
the first corrections derived above. It records

```text
N = 1.7952953881574804e-6,
L = 1.1649741700941712e-6,
finite part/G = -1.2986374081018865e-6,
trace-minus-contact limit/G = -2.2441192351968504e-7.
```

The N comparison uses the old receipt's compact.norm_to_32,
1.7952953881568917088e-6, not its different noncompact-source norm.
The reported relative difference is 3.280e-13. Direct Cayley agreement
for L is 9.799e-13; the final source refinements are about 1.1e-10.
These are convergence diagnostics, not outward-rounded error bounds.
The parent separately reports verifying all ten saved input/artifact
hashes; that audit is parent evidence, not an independent replay here.

The frozen argument and protocol hashes read for this review are

```text
argument  68b28b14f0d9a3b93a0f3d6f35db5ae4ebd7f63487dbeee434ca3ba0c270ae27
protocol  dae902f8c5cd34792bd9d015894d5d9aaf08bd0468995b9278f08cd7b9f70408
```

**Disposition:** the bounded crossed-trace analytic gate passes with the
separated-source and regulator qualifications above. No coefficient
correction or new coupling is indicated. The unresolved requirements are
the full tensor response and its compatible boundary/gauge domain; a
common reciprocal covariance and source/regulator prescription; the full
EH/GHY and source/operator surface terms; line, seagull and composite
renormalization; same-cap contributions and the selected modular/causal
volume–surface identification. The local trace logarithm is not a physical
anomalous dimension or an entropy coefficient. The broader strategy
reassessment remains separate and visible: this successful scalar test
does not establish that the remaining full reconstruction is complete.
Any symmetry-adapted full crossed metric is a future independent gate,
with no such production or acceptance implied by this review.
