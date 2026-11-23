# Normalized original-source responses and joint modular weights

2026-10-25, interval12. Parent candidate for independent challenge.
This supplies exact finite response identities for the original source
and a conditional free-product spectral reduction. It does not construct
the continuum gravitational right algebra or establish a metric bound.
No original preparation, metric kernel or source pair is replaced.

## 1. Positive cut kernel before normalizing

Take an admitted faithful finite realization of the SAME boundary-replica
sewing prescription in the [replica review](holographic_bulk_replica_right_sewing_review_20261025.md).
The quantum metric/scalar variables and the action-derived constraint,
interface, gauge and basis prescription belong to this one realization.
Do not use the unreduced indefinite conformal covariance as a positive
state. The existence and common continuum domain of that full realization
remain obligations, not consequences of the scalar Gaussian family.

Let Sigma(lambda,a,b) be its unnormalized cut density, divided by the
fixed reference partition function at lambda=a=b=0. Thus Tr Sigma_0=1.
All geometry/basis identifications are made consistently in the same
finite cut space before taking derivatives. Here lambda is the original
source strength. a,b are independent interaction/metric bookkeepers
whose vertices keep their original contour slots. Define at lambda=0

```text
sigma(a,b)=Sigma(0,a,b),         z(a,b)=Tr sigma(a,b),
S(a,b)=-partial_lambda Sigma|0, s(a,b)=Tr S(a,b),
rho(a,b)=sigma(a,b)/z(a,b),
X(a,b)=S/z-rho s/z,             partial_lambda rho_lambda|0=-X.
                                                               (NQ1)
```

The minus sign is the existing action +lambda Q convention. All traces
below are finite representation traces, not a continuum wedge density.
No logarithm or standalone midpoint product is introduced here.

At the reference point write n_A=Tr sigma_A, n_AB=Tr sigma_AB,
s_A=Tr S_A and s_AB=Tr S_AB. Derivatives of z rho=sigma and
z X=S-s rho give the compact exact jets

```text
rho_A=sigma_A-n_A rho,
rho_AB=sigma_AB-n_A rho_B-n_B rho_A-n_AB rho,
X=S-s rho,
X_A=S_A-s_A rho-s rho_A-n_A X,
X_AB=S_AB-s_AB rho-s_A rho_B-s_B rho_A-s rho_AB
                         -n_A X_B-n_B X_A-n_AB X.        (NQ2)
```

Their traces vanish except Tr rho=1. In particular it is incorrect to
take X_AB=S_AB solely because the external bookkeepers are linear.
Normalization, mixed state response and both first responses remain.
Equivalently rho_AB=sigma_AB-n_A sigma_B-n_B sigma_A
+(2 n_A n_B-n_AB)rho; this checks the mixed normalization factors.

An identity shift Q->Q+c(a,b) changes S->S+c sigma and s->s+c z,
so X is unchanged identically. Fixed C0 and its induced density terms
must therefore be retained consistently until they cancel through NQ1.
Dropping only a C0 rho_A term at an intermediate stage is not this
identity. No new metric-dependent normal ordering is chosen.

## 2. Original action and source give each unnormalized jet

Let C[ ... ] denote the reference cut path-integral insertion map,
including the original gluing, action normalization and fixed cut basis.
Its fields include the quantum metric. Write the transported regulated
action and original source as

```text
I(a,b)=I0+a V_A+b V_B+ab W_AB+...,
Q(a,b)=Q+a Q_A+b Q_B+ab Q_AB+... .
```

Use a fixed integration space: measure/Jacobian, basis and boundary
action derivatives must be included in these effective insertions or
explicitly retained in C's derivatives once, not silently set to zero.
W_AB includes genuine mixed action/contact derivatives when present.
It is zero only for a sector that has actually been proved linear in
these directions. If constraints are eliminated, their induced action
and source terms inherit the same original labels.

For that fixed-space representation, ordinary differentiation gives

```text
sigma=C[1],
sigma_A=-C[V_A],
sigma_AB=C[T V_A V_B-W_AB],
S=C[Q],
S_A=C[Q_A-T Q V_A],
S_AB=C[Q_AB-T Q_A V_B-T Q_B V_A-T Q W_AB
                                             +T Q V_A V_B]. (NQ3)
```

T denotes the original full contour ordering and positive-sheet source
insertion map. Q is NOT an instantaneous composite which can be moved
past a vertex as a block: it retains its two separately integrated
endpoints and normal-geodesic metric slots. Thus T Q V in NQ3 is
notation for the ordered multilinear source integral. It is not a new
midpoint operator. The original density products, same-center source
square, center measure and reflected bank are used once.

Explicitly each source pair before integration has the row derivatives

```text
Q_A=(Phi_1,A Phi_2+Phi_1 Phi_2,A)/sqrt(2),
Q_AB=(Phi_1,AB Phi_2+Phi_1,A Phi_2,B
                 +Phi_1,B Phi_2,A+Phi_1 Phi_2,AB)/sqrt(2), (NQ4)
```

with the original ordering inherited at every term. Here Phi_i,A also
includes density/embedding transport encoded in that row; moving-order
contact terms are retained by the insertion map. C0 is fixed, and
any identity-density transport is treated by NQ1. Both geodesic rows
and their second variation are present. Q_AB can be nonzero even when
the bulk interaction V is linear in the metric.

The vertices V_A,V_B contain the original action's half-stress coupling
with its already fixed Euclidean/canonical Wick signs. Quantize their
metric factors through the same contour before extracting the selected
b,b;c,c exchange. Replacing them by a single classical metric history
before sewing loses the contour commutators found in the
[channel review](holographic_bulk_ordering_channel_correction_review_20261025.md).

NQ2--4 specify all entries of the exact mixed resolvent identity MR1
in the [mixed response](holographic_bulk_mixed_resolvent_response_20261025.md).
They do not prove the integrability of those entries or permit an
unbounded diagram/placement projection after the limit.

## 3. What a genuine free-product reference does and does not simplify

This section is conditional on a physical finite free reference that
actually factorizes as rho0=rho_phi tensor rho_g. Its g factor must be
the admitted charged gravitational degrees of freedom and interface
prescription, not an extra arbitrary oscillator or a positive version
of the conformal gauge sector. A constrained algebra with shared center
may instead require a blockwise formulation with its original measure.
This paragraph does not settle which realization the original replica
construction admits.

Suppose rho_phi has eigenvalues p_i>0 and rho_g has eigenvalues q_mu>0.
For a Hermitian tangent Z of the JOINT state the exact logarithmic
resolvent form is

```text
B_joint(Z,Z)=sum_(i mu,j nu) |Z_(i mu,j nu)|^2
                  L(p_i q_mu,p_j q_nu),
L(x,y)=(log x-log y)/(x-y), L(x,x)=1/x.                  (NQ5)
```

Let ell_phi=-log(p_i/p_j), ell_g=-log(q_mu/q_nu),
zeta_(i mu,j nu)=Z_(i mu,j nu)/sqrt(p_j q_nu), and
m(ell)=ell/(1-exp(-ell)), m(0)=1. Then

```text
B_joint(Z,Z)=sum |zeta_(i mu,j nu)|^2 m(ell_phi+ell_g).   (NQ6)
```

This is the sum of the two FREE modular generators in the standard
Hilbert--Schmidt representation. The continuum version requires an
admitted product standard representation and the appropriate form
domain. It is not a thermal trace construction for a type-III wedge.

For Z=X_phi tensor rho_g, only mu=nu survives; sum_mu q_mu=1 gives

```text
B_joint(X_phi tensor rho_g,X_phi tensor rho_g)
                                    =B_phi(X_phi,X_phi). (NQ7)
```

This justifies tensor invariance of the zero-interaction source form.
It does NOT factor R_v=(rho_phi tensor rho_g+v)^-1, nor does it apply
automatically to NQ3's interacting jets. An original h:T vertex or
normal-row response has quantum metric transitions mu!=nu; NQ6 then
contains ell_g. For a finite sum of tensor response vectors zeta_alpha,
the polarized joint form has the exact convolution

```text
sum_(alpha,beta) integral m(ell+k)
                     dmu_phi,alpha beta(ell) dmu_g,alpha beta(k). (NQ8)
```

These measures are the matrix elements of the corresponding modular
spectral resolutions for those actual response vectors. Off-diagonal
polarizations need not be positive. The expression is formal until
its integrability is proved. It retains joint modular energy instead
of averaging a scalar weight over a classical metric covariance.

For a well-defined joint vector zeta the elementary bound
0<m(l)<=1+|l| implies the sufficient estimate

```text
B_joint(Z,Z)<=||zeta||^2+||zeta|| ||(L_phi+L_g)zeta||.    (NQ9)
```

Thus an actual joint response graph-domain estimate would be useful.
It has not been supplied by the existing scalar source graph estimate:
the new vectors involve stress insertions, normal rows, the cut basis
and the admitted gravitational representation. Nor does NQ9 separately
bound MR1's rho-response and mixed-response terms.

## 4. Exact marginal projection and its selected-graph qualification

In the admitted free product of section3 let T_g=Tr_phi and define
P_g Z=rho_phi tensor T_g Z for traceless Hermitian tangents. The
Fréchet logarithm obeys

```text
Dlog_rho0(rho_phi tensor Y_g)=I_phi tensor Dlog_rho_g(Y_g),
B_rho0(Z,P_g Y)=B_rho_g(T_g Z,T_g Y).                    (NQ10)
```

The first identity follows by differentiating
log[rho_phi tensor (rho_g+tY_g)] on the SAME finite product space.
Thus P_g is an orthogonal projection for this BKM bilinear form:

```text
B_rho0(Z,Z)=B_rho_g(T_g Z,T_g Z)
                         +B_rho0((1-P_g)Z,(1-P_g)Z).    (NQ11)
```

Both terms are nonnegative for a Hermitian tangent. One can also
subtract P_phi Z=(Tr_g Z) tensor rho_g; the two marginal projections
are mutually orthogonal on traceless tangents, leaving a component
with both partial traces zero. This is a decomposition of the same
finite tangent, not permission to change the target observable.

For the original zero-interaction source X0=X_phi tensor rho_g,
T_g X0=0. Let the actual interacting marginal family be
rho_g(a,b)=T_g rho(a,b), X_g(a,b)=T_g X(a,b), in this same admitted
fixed cut space. Then its SOURCE relative-entropy Hessian is
F_g(a,b)=B_rho_g(a,b)(X_g(a,b),X_g(a,b)). At a=b=0,

```text
partial_A partial_B F_g|0=2 B_rho_g(Y_A,Y_B),
Y_A=T_g X_A,
Y_A=T_g S_A-s_A rho_g-s T_g rho_A.                     (NQ12)
```

The n_A T_g X0 term is zero. For the actual reference-centered source
s=0, the last expression simplifies to T_g S_A-s_A rho_g. Reference
metric derivatives and X_AB do not enter this PARTICULAR marginal
Hessian at this order because X_g(0)=0. They remain essential in the
full joint MR1, whose scalar source tangent at zero is nonzero.

If the original scalar trace in T_g S_A is performed on the same
positive preparation sheet, its connected contraction closing the two
scalar source legs onto the first vertex gives the actual linear
metric insertion

```text
J_A[h]=(ell_1,A G ell_2^T+ell_1 G ell_2,A^T
                           -ell_1 G K_phi,A G ell_2^T)/sqrt(2),
Y_A=C_g[J_A]-rho_g Tr C_g[J_A]                         (NQ13)
```

in that sector. The endpoint integrals, both normal rows, original
vertex window and fixed reference are inherited. At an ordinary
completed Euclidean cap J[h]=<K_full,h>/2. This is the same attachment
already derived, not a new factor of two or a new graviton source.
C_g here is the original cut metric insertion map after the scalar
trace. Formula NQ13 requires the declared free product/canonical
realization; an unreduced gauge kernel cannot serve as C_g.

The marginal construction has an important geometrical distinction:
forming rho_g=Tr_phi rho closes the scalar cut on EACH individual
sheet BEFORE gravitational replication. The original JOINT replica
sews the scalar cut cyclically as well. Its scalar kernels and source
responses can therefore depend on replica index in a different way.
NQ12 is an exact marginal coefficient, but this alone does not identify
it with the paper's selected T2 or with the whole original bb|cc graph.
Such an identification requires the original scalar-sewing/replica
derivatives, preparation terms and constraint/interface map. No part
of MR1 is deleted by the nonnegative projection identity.

## 5. Consequence for the actual research target

There is a necessary finite covariance check on any proposed basis
completion. For an actually admitted unitary change of the SAME right
cut basis, rho(a,b)=U rho U^dagger and X(a,b)=U X U^dagger, the entire
resolvent integrand is unchanged for every v>0:

```text
Tr X(a,b)(rho(a,b)+v)^-1 X(a,b)(rho(a,b)+v)^-1
                                      =Tr X R_v X R_v. (NQ14)
```

Its mixed derivative is zero only after all source, state, inverse-
density and mixed connection terms have been included. This is a
consistency control, not an assertion that an actual charged metric
variation is a unitary basis change inside the fixed right algebra.
A normal displacement, nonzero RT value or charged AdS transformation
can change the cut identification and its interface action; those
terms must be transported in the original sewing instead. In particular
it cannot erase the sourced Noether volume of primary equation (4.68).

NQ1--4 give a direct way to obtain the normalized entries before applying
MR1/OD18, using only positive source sheets. NQ5--9 show exactly what
can be lost if those entries are reduced to a scalar background family
too early. The full reference, source and state responses must be
combined; individual joint terms can cancel, so a nonfactorizing weight
alone is not a claim that the final gravitational residual is nonzero.

The original selected attachment/placement remains b,b on E and c,c
on X, followed by the faithful real-spine/preparation distinction of
OW19. There is no claim here that a scalar conditional Hessian already
equals the complete joint gravitational entropy, or that this finite
description supplies the physical-mode/interface continuum map.

Status: parent analytic candidate; independent response/domain and
joint-contour reviews pending. No source campaign or fitted coefficient.
