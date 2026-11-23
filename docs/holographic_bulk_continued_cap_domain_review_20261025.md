# Original cap convolution and the complete initial cut: domain review

2026-10-25. **Completed bounded independent review.** Only this new
file is owned. Core saved at 17:59 UTC; final scoped read at 18:09 UTC.
The original source, fixed C0, same-center rows, action, and reflecting
kernel are unchanged. No numerical campaign or new source is used.

**Core result.** The already established cap trace theorem extends the
ordered compact-cap convolution and its WHOLE-Sigma minimal-current
sewing to the actual cap, when the other vertex is a smooth compact
real-spacetime tensor test. This extension is a limit of the original
integrals, not a definition chosen to make sewing hold. It requires no
new global finite-energy evolution estimate for arbitrary tensor data.
It does not yet extend the other vertex to the actual separately
continued two-angle fold. The missing bound is on that assembled fold
functional; it is not the original b-cap Sobolev bound.

## 1. Established inputs, and the precise new question

The sourced continuation, homogeneous Cauchy piece, observation
particular, and their opposite gauge roots are ALREADY D13--D19 in
[the prepared-domain review, lines 252--418](holographic_bulk_actual_prepared_domain_review_20261025.md).
They are inputs, not new results here. In particular a gap in P is not
a gap in the complete bulk stress. We do not differentiate a whole
complex cap convolution through that stress and call it a bisolution.

The useful existing estimates are D2,D9--D11, [lines 28--250](holographic_bulk_actual_prepared_domain_review_20261025.md):

```text
K_E,b = sqrt(2) S_matter(L_b,L_b)-P_bb,
R_E = D_H,E/2,
J_b,epsilon = 1_(epsilon y>0) K_E,b,       epsilon=+ or -,
J_b,epsilon in X_s := H^s(H3) intersect w^-1 H^s(H3),
0<s<1/2,
w=z^-alpha (cosh r_o)^eta,
alpha>=0, eta>=0, alpha+eta<1, eta<1/2.                 (CD1)
```

The unweighted norm is included. One can take alpha=1/2 and a small
positive eta. The half-space label epsilon denotes the METRIC VERTEX
coordinate y. It is not the label of a ket or reflected-bra center b.
Even a single ket b has a bulk stress at both signs of y. P has its
original support and is included once before splitting the metric
vertex. The construction also applies to an already specified cap
window with the D10 interface regularity; it does not choose a new bank.

Let W be the time-index Wick map, n_E=z partial_y and n=z partial_t.
Define the existing cap Cauchy map

```text
A J = (W R_E J|Sigma, i W nabla_nE R_E J|Sigma) =: (e0,e1).
||A J||_Y <= C_s |kappa| ||J||_X_s,
Y = [H^(s+3/2) intersect w^-1 H^(s+3/2)]
  + [H^(s+1/2) intersect w^-1 H^(s+1/2)] on Sigma.       (CD2)
```

The plus in Y means the ordered pair norm, not addition of its slots.
All tensor sizes use an orthonormal frame and a positive regularity
norm; the symplectic contraction itself retains Lorentz signature and
trace reversal. In particular Y embeds continuously in L2 x L2.
CD2 also supplies the earlier RT traces, but the proof below uses the
complete initial slice and does not need to take an RT trace.

## 2. Identify the initial data of the original ordered integral first

Take smooth compact approximants J_b,epsilon,n supported strictly on
their stated half-space, tending to J_b,epsilon in X_s. Removing a
shrinking collar at y=0 is allowed precisely because s<1/2. Retain its
cutoff divergence; do not declare these approximants conserved.

For each approximant retain the SAME Euclidean full harmonic kernel
and its ordered continuation in the observation slot:

```text
m_b,epsilon,n(Y)
 = (1/2) integral_(epsilon y>0) dV_X
               J_b,epsilon,n(X) : D_W,epsilon(X,Y).
E_H,L m_b,epsilon,n = 0,
(m_b,epsilon,n, nabla_n m_b,epsilon,n)|Sigma
 = A J_b,epsilon,n.                                    (CD3)
```

The last equality is checked before any sewing: at t=0 the continued
kernel is its Euclidean value; its first observation jet is i times
the Euclidean normal jet, with W on its time indices. Compact support
separated from the cut permits both operations under the integral.
The two continuations in CD3 are the two banks of ONE Euclidean
kernel, not one arbitrarily chosen Wightman ordering used for all X.
They follow the original order and source-index contractions. The
full reflecting continuation, including its jumps and reflected cuts,
is established for compact tests in [the reflecting review, lines
327--431](holographic_bulk_reflecting_tensor_domain_review_20261025.md).

There is an important angular check. On the complete Poincare cut,

```text
theta_Sigma(q)=0 mod 2pi  if x^2+z^2<a^2,
theta_Sigma(q)=pi        if x^2+z^2>a^2,
v(q)=(a^2-x^2-z^2)/(2a),
partial_theta|Sigma=v(q) partial_y,
n_E|Sigma=(z/v(q)) partial_theta,       v(q) != 0.        (CD4)
```

This follows directly from [the original chart, lines 10--28](holographic_bulk_modular_source_kernel_20261025.md).
Thus the same Euclidean value is sewn at angle 0 on the disk and
angle pi on its complement. The angular normal derivative reverses
orientation on the complement. Tensor slots and the frame connection
must be pulled back as well; CD4 is not a license to replace a
covariant tensor normal derivative by partial_theta on raw components.
At v=0 use the smooth Poincare chart, not division by v. The cut has
no additional physical wall at this angular coordinate degeneracy.
Using only the right angular derivative everywhere would fail CD3.

## 3. A controlled test class on the other side of the cut

Let T be an arbitrary smooth compactly supported tensor in the real
Poincare interior, with its declared orientation in time, and put

```text
r_T = -(1/2) C_H T,
j(T)=(r_T|Sigma,nabla_n r_T|Sigma).                     (CD5)
```

For each fixed compact support B, j is a continuous map into L2 x L2:

```text
||j(T)||_(L2 x L2) <= C_B p_(B,N)(T).                    (CD6)
```

Here p is a finite smooth-test seminorm, not an assumed norm for the
actual imaginary-time fold. To justify CD6, finite propagation bounds
the x and upper-z support of the initial data by B and its finite time
extent. Reflection does not give infinite coordinate travel speed.
At z=0, the FULL continued kernel has frame field and geometric jets
O(z^2 times finite logarithms), with finite compact-test seminorms;
this is [the reflecting review, lines 253--280 and 311--325](holographic_bulk_reflecting_tensor_domain_review_20261025.md).
Their squares are integrable in dSigma=dx dz/z^2. These estimates use
the complete scalar/vector/tensor sum and its massless cancellations,
not separate unbounded projector pieces. Smooth compact forcing makes
the interior fields smooth. Together these facts prove CD6 globally
on Sigma, including the AdS end. No noncompact evolution theorem for
the cap field has entered this argument.

## 4. Continuity of the original compact-cap sewing

Use S h=h-g tr(h)/2. With the project's ordered current and future
normal, the pullback of the minimal current is

```text
Omega_min,Sigma(e,f)
 = (1/(4kappa)) integral_Sigma dSigma
                    [e0:S f1 - f0:S e1].               (CD7)
```

Its sign follows from omega_min^a=[h2:S nabla^a h1-h1:S nabla^a h2]/(4kappa)
and epsilon_a=-n_a dSigma; see [the action/join review, lines 164--176](holographic_bulk_harmonic_join_review_20261025.md).
The jump nabla_n C_H=4kappa S^-1 delta_Sigma therefore gives
Omega_min(m,C_H T)=<m,T>, with no further factor of i.

For each compact cap approximant the reflecting Green identity gives

```text
D_n(T) := -(1/2)<m_n,T>
        = Omega_min,Sigma(A J_n,j(T)).                  (CD8)
```

Here the two bank sums, or the specified bank, are understood exactly
as in CD3. This is the ordinary compact-kernel identity: m_n is already
the original cap integral with independently identified data. The
normalizable boundary form vanishes for the compact-source kernels;
the other initial spatial ends cause no term because j(T) has bounded
upper/lateral support. This is a WHOLE-slice identity. It neither
deletes the RT current on a subregion nor imposes F(m_n)=0.

Since the fiber norm of S is bounded, CD2,CD6,CD7 give

```text
|D_n(T)-D_l(T)|
 <= C |kappa|^-1 ||A(J_n-J_l)||_(L2 x L2) ||j(T)||_(L2 x L2)
 <= C_(s,B) ||J_n-J_l||_X_s p_(B,N)(T).                 (CD9)
```

Consequently the original ordered cap integrals converge as real-
spacetime distributions, independently of the admissible compact
exhaustion. Call this limit M0. It is homogeneous in the observation
variable, has the data A J in the transposition/Cauchy sense, and obeys

```text
-(1/2)<M0,T> = Omega_min,Sigma(A J,j(T)).                 (CD10)
```

The estimate proves the limit of the pre-existing integral; CD10 is
not imposed as a replacement definition to force the answer. It is
also a constructive weak reflecting extension of the cap convolution.
No claim of pointwise convergence of an unsmeared complex integral,
or a uniform global complex-time analytic strip for R_E K_E, follows.

For negative oriented folds, T includes w_s(lambda)=integral_0^s
dt delta(lambda-t). Linearity of CD8--10 preserves its sign. There is
no replacement of the oriented interval by its absolute length.

## 5. Direct two-bank Green formulation: an actual dual-domain bound

The parent's more explicit bridge gives a second way to state the
extension without first naming a global homogeneous evolution. For
compact real T let b_T(X) be its contraction with the SAME continued
Euclidean kernel, with the two original observation-order banks at
y>0 and y<0. Write C_T=C_H T and [b]=b(0+)-b(0-). After Wick mapping
the X tensor slots, the compact-kernel boundary identities are

```text
[b_T]             = -i C_T|Sigma,
[nabla_nE b_T]    = - nabla_n C_T|Sigma.                 (CD11)
```

The signs can be read directly on a frequency component: the two
Euclidean banks are exp(-omega y)exp(+i omega t)/(2omega)
and exp(+omega y)exp(-i omega t)/(2omega). Their value difference
is i sin(omega t)/omega, while C(0,t)=-sin(omega t)/omega;
their normal-derivative difference is -cos(omega t). This checks
bank orientation, not a substitution of a scalar oscillator for the
full tensor kernel. The tensor jump, trace reversal and time-index
pullbacks remain those of R25 and CD3.

Put h_E=R_E J, P_E h_E=2kappa S^-1 J. For a compact smooth J
away from the seam, the two-bank reflecting Green identity reads

```text
<J,b_T>_E
 = (1/(2kappa)) integral_Sigma dSigma
       [-h_E:S[nabla_nE b_T] + (nabla_nE h_E):S[b_T]]
 = 2 Omega_min,Sigma(A J, (C_T,nabla_n C_T)|Sigma).        (CD12)
```

The first line uses the common n_E=+z partial_y, not two outward
normals with an additional sign. In the second line
W nabla_nE h_E=-i (A J)_1; hence (-i)(-i)=-1 supplies
the minus in the second slot of CD7. No new 2 or i is adjustable.
The complete source includes its half-vertex only through h_E=R_E J.
The two half-vertices of the selected graph then give exactly

```text
-(1/4)<J,b_T>_E
 = Omega_min,Sigma(A J,-(C_T,nabla_n C_T)|Sigma/2).        (CD13)
```

For the actual J there is NO NEED to first assert that each b_T bank
belongs to ordinary H1(H3), nor to exchange an unsupported absolute
Euclidean integral. CD2,CD6 and the compact identity CD12 prove
directly

```text
|<J_n,b_T>_E-<J_l,b_T>_E|
 <= C_(s,B) ||J_n-J_l||_X_s p_(B,N)(T).
||b_T||_(X_s)' <= C_(s,B) p_(B,N)(T),                   (CD14)
```

where the dual is understood bankwise with the original ordering.
In fact the unweighted H^s norm suffices for this compact-T bound;
the established stronger X_s norm supplies the actual cap exhaustion
and the earlier initial/RT control. CD14 is a global, quantified
continuous-extension estimate for the very same b_T distribution
tested on compact cap inputs. The actual source belongs to its
domain by CD1, so CD12--13 extend to it. Smooth cap functions away
from the seam are dense in the stated half-space H^s class for
s<1/2. Consequently there is no freedom to append a seam distribution
or an independent boundary datum while preserving this extension.

This is stronger than saying an unspecified b_T should be admissible,
and weaker than an unproved absolute integral or broken-H1 bound for
each bank. Those stronger properties are unnecessary for the paired
original-source identity. The complete tensor inverse and all its
massless/projector cancellations must stay combined when applying
CD12--14. P_bb has not been discarded or recopied at the seam.

## 6. What this removes, and the exact remaining fold condition

For the original b cap and arbitrary compact T, the whole-slice
identification defect of original-cut C1 is zero in the minimal
polarization, with M0 defined by the convergent ORIGINAL cap bank
integrals above. This is an auxiliary harmonic statement. The
covariant harmonic current still differs by its outer improvement,
and the EH current by its gauge term. The right-region RT, complement,
GHY and joint conversions in [original-cut C2--C11, lines 35--191](holographic_bulk_original_source_cut_assignment_20261025.md)
are not removed by this whole-slice result.

There is a precise larger sufficient class for T. Define

```text
||T||_cut,Y' := sup_(||e||_Y<=1) |Omega_min,Sigma(e,j(T))|.
||T||_cut,Y' <= C |kappa|^-1 ||j(T)||_(L2 x L2).         (CD15)
```

The first expression is a seminorm on compact spacetime tests; take
the completion modulo its null space. CD10 extends continuously to
that completion. This is the appropriate dual-Cauchy bound, not an
assumption that T itself is in L2 spacetime. For two converging sequences
J_n -> J in X_s and T_l -> T in this seminorm, the error is bounded by

```text
|Omega(AJ_n,j(T_l))-Omega(AJ,j(T))|
 <= ||A(J_n-J)||_Y ||T_l||_cut,Y'
                         + ||AJ||_Y ||T_l-T||_cut,Y'.   (CD16)
```

Thus strong convergence, rather than a uniform bound alone, supplies
the joint limit. Uniformity of the original cap estimates over its
bounded center set also permits its finite center measure, keeping
each same-b completed source intact. No new b,c crossed vertex is
introduced.

For the ACTUAL c fold, T is the original w_s K_C,12 followed by its
same-c endpoint, center and modular integration. The smallest new
domain question is whether that ASSEMBLED, labelled functional has a
Cauchy limit in CD15 (or directly in its pairing with this fixed AJ).
Keep the common angular/spectral cutoff through all those integrals
and ordered contacts. A fixed-s imaginary-shifted K_C is not already
an admissible compact test. The [modular review, lines 583--678](holographic_bulk_original_modular_assignment_review_20261025.md)
and [replica-domain review, lines 480--547](holographic_bulk_ordered_replica_domain_review_20261025.md)
exhibit the out-of-strip obstruction and the bare fold's 1/omega
tail. The cap trace theorem does not control either by itself.
Full scalar BKM/OS bounds and the fully integrated weak charge cannot
be substituted for this particular selected-fold norm.

At a finite regulator, sewing is exact if the regulated fold is an
admissible test of the unchanged harmonic kernels. It is also exact
in a finite canonical metric truncation when its Cauchy space,
projected jump, current and sources are ALL matched. An arbitrary
finite angular/spectral metric prescription is not automatically such
a canonical truncation. The common cutoff by itself therefore does
not prove Xi_Sigma=0. CD8--16 state the precise compatible construction
and the continuity condition required for removing it. No claim of
BRST covariance, physical right-cut factorization or final T2 follows.

## 7. New initial pairing with the Killing derivative of the particular

This section audits the parent's additional initial-jet statement.
It USES the old D15 particular p and does not rederive its propagation:

```text
p|Sigma=0, nabla_n p|Sigma=0,
nabla_n^2 p|Sigma=2kappa S^-1 K_M|Sigma.                 (CD17)
```

Take the fixed background interval Killing field with
xi|Sigma=f n, f=N v=(a^2-x^2-z^2)/(2az). Tangential derivatives
of the identically zero first jets also vanish. In differentiating
Lie_xi p, all terms containing p or its first derivatives drop out,
including the derivatives of xi. Hence, writing ell=Lie_xi p,

```text
ell|Sigma=0,
nabla_n ell|Sigma=2kappa f S^-1 K_M|Sigma,
F(ell)|Sigma=-2kappa f q_M,       q_M,b=n^a K_M,ab.       (CD18)
```

For h with the D11 cap data, this gives the exact initial corrections

```text
Omega_min,r(h,ell) = (1/2) integral_r dSigma f h:K_M,
Omega_gf,r(h,ell) = - integral_r dSigma f n_a bar h^ab q_M,b,
Omega_EH,cov,r(h,ell)
 = (1/2) integral_r dSigma f h_sp^ij(K_M,ij-gamma_ij rho_M),
rho_M=n^a n^b K_M,ab.                                   (CD19)
```

The gauge current sign is the original-cut C6 sign. Its second term
vanishes because ell itself is zero on Sigma. Adding the remaining
gauge conversion cancels the h_nn and h_ni terms in the first line;
no assumption j_M=0 or F(h)=0 is needed for this algebra. The minimal
line has the same half coefficient as the fixed-source CC11 surface
functional when its unit normal displacement is f=Nv and the same
Wick/source contractions are used. Equality of these initial
functionals is not an identification of their full contour graphs.

Here the domain assertion is concrete. On the right disk the actual
gap-source bound gives, in an orthonormal frame,

```text
|K_M,0| <= C z^3/(1+x^2+z^2)^3,
|f K_M,0| <= C v_+ z^2/(1+x^2+z^2)^3,
||f K_M,0||_L2(r,dSigma) < infinity.                    (CD20)
```

This is the original image-kernel estimate already used in the
[conserved-join review, actual source and layer bounds](holographic_bulk_conserved_join_domain_review_20261025.md).
The lower-end integrand of the squared last norm is O(v_+^2 z^2)
in dx dz, with bounded x and upper z. Since h|Sigma is in L2,
all CD19 integrals converge absolutely by Cauchy--Schwarz. The same
bound controls the normal jet and F(ell) in CD18. Smooth compact
exhaustions converge in these pairings. Compactly supported local
germs for p suffice: their zero first jets eliminate cutoff-derivative
terms in CD18, and CD20 controls the limit of their remaining jets.
This argument needs no common global analytic time radius for h_E.

On the open RT curve f=0, so both ell and its first jet vanish there.
Its value in fact vanishes on ALL Sigma. In the fixed embedding/frame
polarization, Upsilon(h,ell), the algebraic GHY conversion, and the
area/boost bilinear with ell consequently vanish. Their endpoint
limits are zero in the same exhaustion, not an inferred generic
operator restriction to RT. Field-dependent xi, independently moving
embeddings/frames, or physical edge variables would have their own
variations; none is silently set to zero by CD18. Differentiating a
prematurely imposed sharp right window is also not this calculation.

CD19 is an additional initial canonical-energy pairing when one
replaces the sourced mean by its homogeneous cap piece before taking
a Killing derivative. A zero-data p alone has zero initial Omega;
its Killing derivative need not. We do not infer a nonzero total
coefficient, the original two-angle modular derivative's equality to
Lie_xi, or an identification with continued selected T2. Those require
the original source/contour and physical-current assignments.

## 8. Parent CB1--14 audit and a weaker sufficient fold criterion

Read [the parent continued-cap argument](holographic_bulk_continued_cap_argument_20261025.md),
CB1--14 and its domain/placement paragraphs, at 18:05 UTC. Accept the
ordered bank construction and compact-tested extension CB1--8 in the
domain proved above. One norm clarification is necessary in CB3:
Y includes BOTH the unweighted and weighted trace norms, as CD2
states. Weighted control alone is not the reason for L2 x L2. For
example w=z^-1/2(cosh r_o)^eta can decay as z^(eta-1/2) at large z.
The required unweighted estimate is already an input of D9--11 and
CB3's unweighted X_s, so this is a wording correction, not new data
or a gap in the estimate.

Accept CB10--14 with the fixed Killing field, original half-vertex
normalization and fixed-face scope. CD18--20 independently verify
their signs and absolute convergence. In particular F(m_b)|Sigma=0
is sufficient but is not needed for CB12's conversion: the term
containing F(m_b) is multiplied by the identically zero value of
Lie_xi p_c. The ADM formula CB13 follows from

```text
k_u,ij=kappa f (K_M,ij-gamma_ij tr_3 K_M),
tr_Sigma k_u=kappa f (rho_M-tr_3 K_M),
(k_u^ij-gamma^ij tr_Sigma k_u)/(2kappa)
               =(f/2)(K_M^ij-gamma^ij rho_M).           (CD21)
```

CB14 then follows by bilinearity because p in the first slot has
zero value and first jet. It does not replace the actual two-angle
modular variation by a Killing derivative. The unit-rapidity/2pi
distinction and the CC11 Wick-contraction qualification are retained.

There is a useful WEAKER completion condition than strong convergence
in CD15. At each admitted common regulator Lambda, assemble the
original c endpoints, angles, center weights, fold orientation and
required contacts FIRST. Let its compact-cap functional be

```text
F_Lambda(J)=Omega_min,Sigma(AJ,j_Lambda),
J in the smooth compact bank core D, dense in X_s.       (CD22)
```

The notation j_Lambda is optional: F_Lambda may be supplied directly
by the ordered transfer/resolvent, without asserting existence of an
individual out-of-strip continuum field. For the extension it is
enough to prove

```text
sup_Lambda ||F_Lambda||_(X_s)' <= C < infinity,
F_Lambda(J) converges for every J in D.                  (CD23)
```

The norm is for the full assembled LABELLED coefficient, not the
scalar BKM tangent or an untagged sum of distinct placements. CD23
permits weak-* convergence; it does not require j_Lambda to converge
strongly in L2 x L2. For the ORIGINAL fixed source choose its existing
compact approximants J_n. Then

```text
|F_Lambda(J)-F_Mu(J)|
 <= 2C ||J-J_n||_X_s + |F_Lambda(J_n)-F_Mu(J_n)|.        (CD24)
```

First choose n using the actual cap bounds, then take Lambda,Mu large.
This proves a unique finite limit for the actual J. It also controls
any simultaneous exhaustion J_n -> J, because the same bound is
uniform in Lambda. Uniform boundedness WITHOUT convergence on D
does not suffice; convergence on D WITHOUT uniform tail control does
not suffice either. An even narrower fixed-source condition is
sup_Lambda |F_Lambda(J-J_n)| -> 0 together with convergence for each
J_n. CD23 is a concrete norm estimate that guarantees that condition.

This is the smallest current-side continuity test identified here.
The already proved b-cap estimates provide the first term in CD24,
including its lower-radial P contribution. They do not provide the
uniform C or the compact-cap CONTINUED two-angle limits in its second
term. These remain actual c-side tasks, with the scalar/metric
reference and ordered contacts kept. A direct renormalized assembled
coefficient estimate may establish CD23--24 without a normal analytic
interacting vacuum family in free Fock space. No such family is
made a necessary condition.

## 9. Final disposition and input receipt

The final parent read includes CB1--14, CB7a/b's two-bank proof and
CB8a's mixed-sequence estimate. Accept those formulas with CD2's
explicit unweighted-plus-weighted interpretation of Y. CB8a's bound
has the correct first term ||e_j-e_l||_Y ||T_j|| and second term
||e_l||_Y ||T_j-T_l||. CD23--24 give the weaker sufficient alternative
when strong dual-norm convergence is unavailable.

The concrete advance is an actual original-cap distributional
extension and exact WHOLE-Sigma sewing against compact real tests,
plus a quantified criterion for its assembled-fold extension. The
new differentiated-observation correction has finite actual-source
pairings and the accepted fixed-face EH/ADM conversion. None of this
defines an isolated out-of-strip midpoint operator or computes the
continued physical T2, RT/edge remainder, or total entropy correction.

The optional global extension of the old vector gauge-root formula
is not counted as an additional theorem here. CD10 defines F M0 on
compact vector tests by using F-dagger=-D on those tests. Equating
that derivative to a complete C_A surface-source convolution also
requires the tensor/vector initial Green-concomitant identification
on the chosen weak reflecting domain. Its local formula and signs
remain D16--18; this bounded review does not replace that remaining
identification with a claim of global energy uniqueness. The new
CB10--14 initial pairings require no such additional assertion.

Read-only input hashes, SHA256; scopes are those cited above:

```text
holographic_bulk_continued_cap_argument_20261025.md
190b0a2cda2f6655b8f2bbe54068b9db5f47d99eaa7c4792c35cf4e0c87dd4f9
scope: CB1--14, CB7a/b, CB8a; 18:09 read, Y clarification retained.

holographic_bulk_actual_prepared_domain_review_20261025.md
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377
holographic_bulk_reflecting_tensor_domain_review_20261025.md
42a57f0129001a8c6e7b932695f26cab81e7a8634130020392ad11cba8ba05c0
holographic_bulk_harmonic_join_review_20261025.md
cf4f6d50838a685fd1c072cf63ce3b3ac1810953f51e73894eeb4e6c692d8b2f
holographic_bulk_harmonic_resolvent_review_20261025.md
0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39
holographic_bulk_original_source_cut_assignment_20261025.md
adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478
holographic_bulk_modular_source_kernel_20261025.md
98ef6b781ecbd23f3e4d223f827fb8cba05a25adc98837a2cb9cef7791f8cac0
holographic_bulk_conserved_join_domain_review_20261025.md
dbdf6737260c624d6d70b873f7360fe7bac70881d18699af962093cbd00d18b9
holographic_bulk_original_modular_assignment_review_20261025.md
0df3a2bea9c40c6c9068642424ff51eb4d13704e11b2978559fa9a44a594de3e
holographic_bulk_ordered_replica_domain_review_20261025.md
267796f685c1fa54798da270652d71a79e22dc75fb2aae07c6689ec2e1ad4f0d
```

Validation was analytic: bank jump signs, full tensor current
normalization, density/trace estimates, uniform-functional limit and
initial component/ADM conversion. Markdown fences and referenced
local files were checked. No numerical source campaign, new physical
regulator, external claim, agent, or frozen-file edit was introduced.




