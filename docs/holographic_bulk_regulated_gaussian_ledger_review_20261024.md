# Independent regulated Gaussian-ledger review — 2026-10-24

**Accept the exact fixed-metric Gaussian identity, the complete first
covariance derivative, and the mean/crossed factors in the proposed
ledger.** The old radially smeared normal covariance supplies a genuine
finite scalar Gaussian covariance at the background, with its radial
contact retained. The qualified L2 source space makes the two displayed
first-derivative response forms finite. **It does not establish the
existence, value, or renormalization of the metric-contracted C2 term.**
The tadpole, source/operator variations and reference prescription must
remain explicit.

This review addresses [the new ledger](holographic_bulk_regulated_gaussian_ledger_20261024.md)
using the accepted [regulated-continuity review](holographic_bulk_regulated_coincidence_review_20261024.md),
the [normal-operator construction](holographic_bulk_interior_normal_results_20261015.md),
the [preparation tensor](holographic_bulk_preparation_tail_argument_20261015.md),
the [normal covariance/contact derivation](holographic_bulk_cap_weyl_argument_20261012.md),
and the [compact radial covariance bounds](holographic_bulk_collar_smear_transport_results_20261014.md).
Only this new review is written. Checks were analytic, supplemented by
an in-memory Gaussian generating-function expansion. No production,
integrated matter calculation, entropy calculation, external contact or
goal change was performed. The separate FG constraint work is outside
this assignment.

**1. The fixed-reference Gaussian identity is exact**

Let X=O_w(f_b), Y=O_w(f_c) be centered real Gaussian observables at a
fixed metric. Write A=C_g(b,b), B=C_g(c,c), C=C_g(b,c), and
A0=C_0(b,b), B0=C_0(c,c). Wick contraction gives

```text
<X2 Y2>=AB+2C2,
<(X2-A0)(Y2-B0)>/2
 = C2+(A-A0)(B-B0)/2.
```

This proves the displayed identity, including the coefficient 1/2.
It is the full fixed-metric expectation of the two background-normal-
ordered probes. Their scalar-connected expectation at fixed g is just
C_g(b,c)^2; the additional term is the product of their nonzero
fixed-metric means. Averaging those fluctuating means over the metric
produces an order-G contribution. It is not removed by subtracting the
product of the final gravitationally averaged one-point functions,
which starts at higher order when the background one-points vanish.

The reference must remain the prescribed C_0. Replacing it by C_g at
each metric would erase this fixed-metric mean term and define different
metric-dependent probes and source variations. It is not an innocuous
normal-ordering simplification. For complexified test functions the
analytic Gaussian identity uses C_g(b,c)^2, not an inserted absolute
value square.

**2. Fixed w and heat give a finite covariance with the normal contact**

At the AdS background, phi=sqrt(z)psi reduces the scalar covariance to
the Dirichlet half-line kernel, at transverse momentum magnitude p:

```text
g_p(s,t)=[exp(-p|s-t|)-exp(-p(s+t))]/(2p),
g_0(s,t)=min(s,t).
```

For O(s)=sqrt(2 pi) partial_s psi(s), distributional differentiation gives

```text
<O(s)O(t)>_p
 =2 pi delta(s-t)-pi p[exp(-p|s-t|)+exp(-p(s+t))].
```

The contact has a finite, definite value after the declared radial
smearing. For w in L2(0,infinity), as for the fixed compact profile,
define its unitary cosine transform w_hat_c. The complete multiplier is

```text
K_w(p)=2 pi integral_0^infinity dnu
               [nu2/(nu2+p2)] |w_hat_c(nu)|2,
0 <= K_w(p) <= 2 pi ||w||_2^2.
```

Equivalently it is the integral of the contact plus direct/image kernel
against w(s)w(t). This is the bounded positive covariance operator
already present in the compact-smearing records. The contact part is
2 pi ||w||_2^2 times the transverse identity, not an undefined delta(0).
For the admissible smooth w, integration by parts against the Dirichlet
field also writes the same covariance as the pairing of -sqrt(2 pi)w'
with the scalar Green function; it does not discard the contact.

The actual capped heat functions f_b are L2, uniformly on the compact
center sets. Therefore

```text
C_0(b,c)=integral d2k/(2 pi)^2
                 conjugate(fhat_b(k)) K_w(|k|) fhat_c(k),
|C_0(b,c)| <= 2 pi ||w||_2^2 ||f_b||_2 ||f_c||_2
```

for real test functions, with the usual bilinear continuation otherwise.
In particular C_0(b,b) is finite and nonnegative. Every finite collection
of these observables has a positive semidefinite covariance matrix and
the required centered Gaussian moments. This establishes the background
covariance needed by the ledger without an additional unsmeared wall
pullback.

For opposite caps the local transverse identity contact pairs to zero
when the two masks have disjoint support. It still contributes to the
diagonal reference and same-cap covariances. Its absence in one separated
matrix element is not permission to delete it from the covariance.
Heat smoothing alone would not define an unsmeared radial delta(0).
Likewise the contact-subtracted wall finite part -2 pi |D| is not, by
itself, the covariance of a real positive Gaussian observable. If a
subtracted contact/reference scheme is used instead of the full smeared
covariance, it must be matched consistently; the Wick polynomial then
has only the status justified by that scheme.

For a nearby smooth admissible metric, C_g additionally requires a common
scalar elliptic realization and the declared metric-dependent normal
operator. Positivity and differentiability cannot be asserted for an
arbitrary L2 metric perturbation merely because the first variation
extends to L2. The old results qualify the background covariance and its
declared first variation, not a nonlinear Gaussian measure on an open
set of rough metric fields.

**3. First variation: both preparation legs and the action sign**

For a normalized scalar expectation, variation at fixed scalar field gives

```text
C_1(b,c)[h]
 =-<O_b O_c delta I_m[h]>_connected
   +<(delta O_b[h])O_c>+<O_b(delta O_c[h])>.
```

With delta I_m=-integral h:T_scalar/2, the connected scalar Wick
contraction is 2S(L_b,L_c). Hence

```text
C_1,bulk(b,c)[h]=<S(L_b,L_c),h>.
```

Polarizing the actual preparation operator supplies one explicit
variation on each leg. With the established
T_bc=-sqrt(2)S(L_b,L_c)+P_bc, the complete answer is

```text
C_1(b,c)[h]=-(1/sqrt(2))<T_bc,h>.
```

The sign and normalization are correct. This is an action/probe
derivative identity, stronger than conservation alone. The source tensor
must include P_bc; the radially regulated scalar legs are inhomogeneous,
so their bulk stress alone is not the conserved source for the old inverse.

The auxiliary source check also works: a probe
lambda O_b O_c/sqrt(2) gives the source-linear log Z term
-lambda C_g(b,c)/sqrt(2). A background normal-ordering constant would
add a metric-independent term in this prescription and does not alter
its interior derivative. Differentiating log Z gives
+lambda<T_bc,h>/2, and therefore the same C_1. The mixed derivative has
no extra Taylor factorial.

This auxiliary bilinear probe is a way to differentiate the covariance.
The physical state source remains the original integral J(b)Q_b. No
physical bilocal deformation has been introduced, and the original
pair-label source integration is unchanged.

**4. Formal metric Wick contraction and the four terms**

Write C_g=C_0+C_1[h]+C_2[h,h]/2+... . Expanding the exact fixed-metric
identity gives the linear term 2C_0(b,c)C_1(b,c)[h] and the quadratic terms

```text
C_1(b,c)[h]^2 + C_0(b,c)C_2(b,c)[h,h]
             +(1/2)C_1(b,b)[h]C_1(c,c)[h].
```

No term proportional to C_0(b,b)C_2(c,c) remains: the diagonal factors
are differences from their background values. An independent Gaussian
generating-function expansion reproduced this polynomial exactly.

On the already selected form domain, the canonical half-vertex makes
the formal metric Wick kernel D=2R on conserved source probes. Since
C_1=-<T,h>/sqrt(2),

```text
cross = (1/2)<T_bc,D T_bc> = B(T_bc,T_bc),
mean  = (1/4)<T_bb,D T_cc> = (1/2)B(T_bb,T_cc),
line/contact = C_0(b,c)<C_2(b,c)[h,h]>_D.
```

B already contains G through R; it must not receive an additional
factor G. The mean factor is independently consistent with the mixed
source coefficient in the stationary-form contribution
log Z=(1/4)B(lambda_b T_bb+lambda_c T_cc,
lambda_b T_bb+lambda_c T_cc).

If the chosen background has a metric one-point function of order G,
the linear term gives exactly

```text
2 C_0(b,c) C_1(b,c)[<h>].
```

This includes whatever scalar determinant, gravitational vacuum and
counterterm contributions define that one-point convention. Centering
a formal free metric Gaussian is not a proof that the interacting
tadpole vanishes. Normalizing the scalar expectation removes disconnected
vacuum normalization factors; it does not erase this tadpole term.

For the purely algebraic unregulated homogeneous-leg comparison,
T_bc=-sqrt(2)S_bc gives cross=2B(S_bc,S_bc) and mean=B(S_bb,S_cc), in
agreement with the prior Wick ledger. This is not permission to feed
those singular point sources into the fixed-regulator Hilbert operator.

**5. What L2 qualifies, and what C2 still requires**

The accepted mixed-leg bounds give a uniform bound
||T_bc||_2<=K q(f_b)q(f_c) on the compact source centers, including
diagonal labels. The response theorem then implies

```text
|B(T_bc,T_bc)|<=16 pi |G| K2 q(f_b)^2 q(f_c)^2.
```

The analogous mean bound has coefficient 8 pi |G|. Integration against
the two finite-total-variation compact source measures is therefore
absolutely finite. This proves feasibility of these two Euclidean
building blocks in the fixed preparation prescription. It does not
evaluate them or give a regulator-removal bound.

In contrast, boundedness of R does not make the metric contraction of a
second functional derivative a trace-class operation. To expose the
missing terms, transport a smooth metric family to a common scalar
Hilbert space and write C_g=ell_b(g) K(g)^(-1) ell_c(g)^T. Here ell_b
includes the normal operator and its specified transport, and K includes
the scalar quadratic action and measures. Put G_s=K^(-1). In one repeated
metric direction,

```text
G_s'=-G_s K' G_s,
G_s''=2G_s K' G_s K' G_s-G_s K'' G_s,

C''=ell_b'' G_s ell_c^T+ell_b G_s (ell_c'')^T
     +2ell_b' G_s (ell_c')^T
     +2ell_b' G_s' ell_c^T+2ell_b G_s' (ell_c')^T
     +ell_b G_s'' ell_c^T.
```

The repeated inverse variation contains the raw two-vertex line term.
The other terms include the quadratic metric scalar vertex, second
normal/embedding variations, both varied external operators, and their
mixed terms with scalar propagation. Normal momentum, radial smearing,
identity-kernel measures and the radial contact must be transported in
the same prescription. Local contact terms may change representation
under this transport; deleting one component in isolation is not an
allowed simplification.

Even existence of this Hessian on smooth metric tests would not establish
its Wick contraction with the singular metric kernel. Internal bulk
coincidence, differentiated scalar kernels and seagulls require a common
metric/scalar regulator and distributional extension. A nonintegrable
power-counting envelope alone does not prove that the completed contraction
diverges; cancellations and contact completions must actually be shown.
The full source Ward identities also carry contact terms at second order.
The established action of D on conserved first-variation probes does not
by itself settle that second-order domain problem.

In the current definition C_0(b,b) is a fixed reference and has zero
metric derivatives. Reference variations should not be inserted into
C_2 of the unchanged C_g. If a metric-dependent reference, additive
contact subtraction, or quantum scalar/composite counterterm is adopted,
its variations enter the corresponding redefined covariance/probe or
additional ledger terms explicitly. Holding a physical external dimension
fixed cannot delete the raw line/contact term before this completion.
Nor does it fix composite-Q renormalization by itself.

**6. Finite disposition and physical exclusions**

Accepted claims are the fixed-reference Wick identity; existence and
positivity of the full radially smeared background scalar covariance;
the complete C_1 action/probe formula; the crossed factor 1 and mean
factor 1/2 multiplying B; the C_0 C_2 and 2C_0 C_1[<h>] coefficients;
and fixed-regulator source-integrated finiteness of the two first-variation
forms. No new coupling, subtraction, or fitted coefficient is needed for
these statements.

Open requirements are the metric-contracted C_2/contact prescription,
any tadpole and quantum counterterm completion, and identification of
the declared Euclidean form with the physical contour/domain. The scalar
Gaussian positivity established above does not make the conformal metric
form a positive Gaussian covariance. No Lorentzian/SK identification
follows from this bookkeeping.

The Euclidean mean form is the mean s-channel summed over its vertex
placements; it does not isolate the cap/fold placement in Figure 4(a).
The crossed form has the other external-leg pairing. Same-cap source
terms, the original modular weight, causal/Wightman continuation, and
the actual volume and surface identity including the stress term in
(4.68) remain separate requirements. The ledger organizes the original
Q-state problem but computes neither its integrated matter correction
nor entropy.

The reviewed ledger SHA256 is

```text
91936c10caa1805729069e6e5a81c1dac580e434dcfeaba4b6fe3dffdb52cef0
```

The symbolic checks found zero residual for the Gaussian identity and
reproduced the linear and quadratic metric polynomials and both response
factors. No numerical production or new covariance/contact trace was
performed or claimed.
