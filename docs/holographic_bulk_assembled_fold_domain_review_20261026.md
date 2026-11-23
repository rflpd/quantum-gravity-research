# Recombined actual cap and the assembled-fold dual domain

26 October 2026. **Completed bounded independent audit**; only this new
file is owned. Review window 08:27--08:34 UTC. The live weekly
allowance was checked before research and remains above the 35% stop
threshold. No agent, numerical campaign, source change, or frozen-file
edit is part of this review.

**Disposition.** Accept AF1--5 as estimates for the initial data of the
SUM of the two original ordered metric-vertex banks. The loss caused by
each bank mask disappears in that sum. The stated negative Sobolev
orders and weighted intersection duals are correct. The order of the
bank and fold limits must be retained. This supplies a larger sufficient
test class; it proves neither the actual folded tensor's bound nor any
exponential modular-frequency estimate.

## 1. Which original object has the higher regularity

The [parent AF1--2, lines 7--48](holographic_bulk_assembled_fold_domain_20261026.md)
uses the already proved [D2,D9, lines 28--169](holographic_bulk_actual_prepared_domain_review_20261025.md).
Keep

```text
K_b=sqrt(2) S_matter(L_b,L_b)-P_bb,
R_E=D_H,E/2,
A J=(W R_E J|Sigma, i W nabla_nE R_E J|Sigma),
X2=H^2(H3) intersect w^-1 H^2(H3),
w=z^-alpha (cosh r_o)^eta,
alpha,eta>=0, alpha+eta<1, eta<1/2.                     (AR1)
```

The H2 norm means geometric Sobolev order two on H3. The scalar normal
row, ell=.16, finite C2 radial profile, cap mask, fixed C0 and same-b
center integration are unchanged. D2 includes the nonzero lower-end
preparation moment P_zz=O(1); P occurs ONCE before the split. Its being
zero in the observation gap is not permission to remove its nonlocal
contribution through R_E. No new derivative of the original C2 profile
is required by this argument.

The full harmonic inverse, with its trace and massless cancellations
combined, maps X2 boundedly to unweighted and weighted H^4. The global
trace theorem on the totally geodesic complete Sigma gives

```text
Y2=(H^(7/2) intersect w^-1 H^(7/2))
                 x (H^(5/2) intersect w^-1 H^(5/2)),
||A K_b||_Y2 <= C |kappa| ||K_b||_X2.                   (AR2)
```

Here w on Sigma is its restriction. Tracing the weighted normal
derivative is legitimate: nabla_nE(w h)=w nabla_nE h+(n_E w)h,
and derivatives of log w have the bounded geometric coefficients
used in D9. In fact n_E w=0 at y=0 for this symmetric weight. Time-index
Wick maps and trace reversal are bounded bundle maps on these spaces.
Both unweighted and weighted norms are present, not an inference that
w>=1 everywhere.

By the [ordered-bank proof CD1--4, lines 26--110](holographic_bulk_continued_cap_domain_review_20261025.md),
the actual independently ordered continuations have Cauchy data
A(1_(y>0)K_b) and A(1_(y<0)K_b). Both use the SAME inverse and the
Poincare normal, including angle 0 on the disk and angle pi on its
complement. Therefore

```text
data(M0,+ + M0,-)=A K_b in Y2.                          (AR3)
```

This is an equality of value and FIRST normal jet. It is not an
equality of Euclidean/sourced and homogeneous second normal jets,
nor a claim of H4 spacetime regularity for a Lorentzian continuation.
The old sourced observation particular remains necessary after the
initial slice. A single ket center already produces bulk stress on
both metric-vertex banks; adding them introduces no reflected-center
factor and no new b,c crossed vertex.

AR3 fails as a proposed regularity upgrade if one drops a bank,
changes its tensor normal orientation, weights the two banks by
different operators before summing, or retains a nontrivial source
window whose seam has not canceled. The claim is for their original
sum. A sharp right-region restriction of that smooth sum also does
not preserve H^(7/2) or H^(5/2) automatically.

## 2. The approximation order is an essential assumption

Choose globally smooth compact K_n -> K_b in X2, as in the existing
D2 density theorem. For fixed n, first take the two original bankwise
inner limits in X_s=H^s intersect w^-1 H^s, 0<s<1/2. Their exact sum
then has data A K_n. Only this recombined data is estimated in Y2:

```text
||A K_n-A K_b||_Y2 <= C |kappa| ||K_n-K_b||_X2.          (AR4)
```

This proves AF2 without asking a source with a removed shrinking
seam collar to converge in H2. Such a request would generally be
false. With raw inner approximants e_(n,epsilon), there is a separate
error

```text
|Omega(e_(n,epsilon)-A K_n,j_Lambda)|,
```

which the old bank estimate controls only in the lower trace topology
Y_s. Boundedness of j_Lambda in Y2's dual does NOT control this error:
Y_s is weaker than Y2. For each fixed admissible smooth fold regulator
one can first take epsilon ->0 by the old compact/dual-bank proof.
Then AF5 controls the recombined outer and fold limits. To take all
three cutoffs to zero on a common arbitrary diagonal instead requires
a uniform bound for that additional inner error. AF5 does not supply
it. This is a qualification of limit order, not a source modification.

The old [CD8--14, lines 160--273](holographic_bulk_continued_cap_domain_review_20261025.md)
identifies this limit from the original compact kernel integrals; no
new definition of M0 is chosen to force the cut identity.

## 3. Dual slots, weighted sums, and AF5

The ordered minimal current is

```text
Omega(e,j)=(<e0,S j1>-<j0,S e1>)/(4kappa),
S h=h-g tr(h)/2.                                       (AR5)
```

The opposite slots therefore give precisely

```text
j0 in H^(-5/2),      j1 in H^(-7/2),
N(j)=||j0||_H^(-5/2)+||j1||_H^(-7/2),
|Omega(AK_b,j)| <= C |kappa|^-1 ||AK_b||_Y2 N(j)
                 <= C ||K_b||_X2 N(j).                 (AR6)
```

This verifies AF3--4, including which exponent belongs to which slot.
The positive Sobolev norm is used only for continuity; the bilinear
still includes the Lorentz fiber contraction and the indefinite S.

For Z_r=H^r intersect w^-1 H^r with its intersection norm,

```text
Z_r' = H^(-r)+w H^(-r),
||j||_Zr' equivalent to
 inf_(j=j_a+w j_b) [||j_a||_H^(-r)+||j_b||_H^(-r)].       (AR7)
```

Indeed <w^-1 u,w j_b>=<u,j_b>; the continuous dual of the
intersection is the sum of these two duals. The weight is w, not
w^-1, in the second summand. There is no assumption that a singular
distribution has an ordinary pointwise weighted value. Multiplication
by the smooth positive w is interpreted distributionally. AF4's
unweighted class is a convenient sufficient subclass of AR7.

AF5 is the exact two-term continuity estimate obtained by subtracting
Omega(AK_n,j_l)-Omega(AK_b,j). It is valid for the recombined data of
AR4 and strong convergence in N, or in the sum norm AR7. The constants
are independent of n,l within the fixed source weight and kernel domain.
It does not bound the individual terms of a prematurely split fold.

## 4. Contact-order audit and a global RT coefficient criterion

On a compact curve segment in two dimensions, a smooth density times
the m-th normal derivative of a delta belongs to H^-r for
r>m+1/2. For a point derivative of total order m the condition is
r>m+1. Applying these strict inequalities gives exactly the parent's
table: m<=1 in j0 and m<=2 in j1 for both listed types. In particular
the second curve-normal derivative is at the excluded borderline in
j0; a third is at the excluded borderline in j1. Accidental vanished
leading coefficients do not enlarge this generic sufficient table.
Smooth curve densities here are compactly supported along the curve;
endpoints or density jumps need their own distributional accounting.

There is a concrete sufficient GLOBAL extension for RT contacts.
Let Gamma be the complete original RT geodesic, parameterized by

```text
x=a tanh u, z=a sech u, a=tan(pi/8), dlength=du,
w_Gamma = [(1+a^2)/2]^eta z^(-(alpha+eta)).               (AR8)
```

For smooth geometric tensor coefficients a_m on Gamma define a
normal-derivative contact by its pairing with a test, with the usual
(-1)^m and tensor contractions. Global bounded-geometry trace estimates
and the bounded derivatives of log w give, for r>m+1/2,

```text
|<a_m partial_normal^m delta_Gamma,e>|
 <= C ||a_m/w_Gamma||_L2(du) ||w e||_H^r(Sigma).          (AR9)
```

To see the weight placement explicitly, substitute e=w^-1 U. Each
normal derivative is w^-1 times a finite sum of derivatives of U of
order at most m, with bounded coefficients. Their curve traces are
in L2 when r>m+1/2. The global RT normal tube has bounded geometry,
so no constant deteriorates as u -> +/-infinity. The contact thereby
belongs to w H^-r, one of the admitted summands in AR7.

Thus for the contact orders in the parent's table, it is sufficient
to prove the actual global coefficient moment

```text
integral_R du z(u)^(2(alpha+eta)) |a_m(u)|^2 < infinity. (AR10)
```

For example a bounded coefficient is allowed if alpha+eta>0; a
coefficient growing like z^-p at either end is covered when
p<alpha+eta. These are sufficient tests, not assertions about the
actual fold's coefficients. They derive from the existing actual-cap
weight, not a new RT regulator, and do not define a quantum field's
standalone restriction to the RT curve. Cutoff-dependent coefficients
still require uniform bounds and a convergent assembled limit.

## 5. The weaker paired limit is valid, but is still an unproved input

AF5's strong convergence is sufficient, not necessary. Its following
sentence about a bounded sequence and convergence on a dense core is
also correct. One useful formulation directly on the full source is

```text
F_Lambda(K)=Omega(AK,j_Lambda),
sup_Lambda ||F_Lambda||_X2' <= C_F,
F_Lambda(K_n) converges for every smooth compact K_n.    (AR11)
```

The core here is GLOBALLY smooth compact input, recombined before
using X2. It is not the seam-deleted bank core. Uniform N(j_Lambda)
is one sufficient way to obtain the first line's bound through AR6;
a direct bound on the assembled functional can be weaker. Existing
compact approximants to the actual K_b give the quantitative argument

```text
|F_Lambda(K_b)-F_Mu(K_b)|
 <= 2 C_F ||K_b-K_n||_X2
                   + |F_Lambda(K_n)-F_Mu(K_n)|.         (AR12)
```

First take n large, then Lambda,Mu large. This proves convergence
against the fixed actual cap without strong convergence of j itself.
Uniform norms without convergence on the core, or core convergence
without uniform control of the actual cap tail, are insufficient.
The same statement holds with the weighted dual-sum norm. Uniformity
of D2 over the original bounded center set permits its finite-total-
variation dJ integral, once the required uniform fold bounds exist;
each same-b quadratic source is assembled first.

Nothing in AF1--5 proves AR11 for the original c-side. In particular:

- Higher INITIAL Sobolev regularity does not give an exponential
  Rindler-energy or modular-generator bound. It supplies the finitely
  many polynomial orders in AR6; the Rindler chart also degenerates
  at RT, so it is not an unrestricted global frequency-coordinate
  conversion theorem.
- The real-trunk divided difference still has a 1/omega tail. No
  finite increase of ordinary Sobolev order removes an independently
  exposed exponential out-of-strip midpoint factor.
- The two endpoint angles, original same-c source, midpoint kernel,
  oriented trunk, internal branches, both metric rows, and prescribed
  contact/normalization terms must be combined before estimating the
  labelled coefficient. Full scalar BKM boundedness cannot be imported
  as the bound of a separated metric/fold coefficient.
- The result is whole-Sigma auxiliary harmonic sewing. It does not
  remove gauge, complement, physical EH/GHY, moving-interface or RT
  contributions. A current with additional derivatives or a sharply
  restricted cap needs its own mapping estimate.

These are consistent with the [prior domain warning, CD15--24,
lines 287--489](holographic_bulk_continued_cap_domain_review_20261025.md).
This review neither proves the actual fold estimate nor disproves
existence of the properly assembled renormalized coefficient. It does
not require an analytic interacting vacuum family in free Fock space.

## 6. Final scope and provenance

AF1--5 and the local contact table are accepted, with the explicit
inner-bank/outer-recombination order in section 2. The use of higher
regularity is justified for the summed continued cap's initial data,
without identifying its later homogeneous evolution with the sourced
mean. AR9--10 give a useful global weighted RT coefficient test; no
actual c-fold coefficient has been evaluated or assumed to pass it.

Input receipts, SHA256:

```text
holographic_bulk_assembled_fold_domain_20261026.md
979889a74acdcb4e540bd82da446273863afad521c2a032820b86302304a1882
scope: AF1--5 and sections 3--4, entire 127-line parent read.

holographic_bulk_actual_prepared_domain_review_20261025.md
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377
scope: reused D2,D9--D11 and their source/trace hypotheses.

holographic_bulk_continued_cap_domain_review_20261025.md
e1ba2c8d6764ddcb65e726417110dacb4ef90148a3439b4729dc57e1b24ed089
scope: original ordered bank limit, minimal sewing, and dual-domain criteria.
```

The current checkpoint in AGENT_HANDOFF.md and docs/RESEARCH_STATE.md
was read. The live meter authorized this bounded review above the
reserve threshold; no snapshot is authorization for a later turn.
Validation was analytic, plus local-link and Markdown-fence checks.
Only this owned review was written.

## 7. Bounded optical-source follow-up: OS1--7

Added 26 October 2026, 08:38--08:42 UTC, on explicit authorization to
append to this review. The earlier AF receipt and frozen parent files
are unchanged. This section audits the new
[optical source note](holographic_bulk_optical_source_domain_20261026.md),
OS1--7; it does not review the other sidecar's branch-kernel algebra.

**Accept OS1--7.** No coefficient or domain error was found in the
saved note. In particular it correctly distinguishes ordinary H1 on
the half-domain from the lower regularity of the odd extension. The
precise derivations and remaining qualifications are as follows.

### 7.1 Operator, measure and source normalization

Use the original scalar kinetic Hilbert measure and spatial operator
in [OD6--7, lines 127--160](holographic_bulk_ordered_replica_domain_review_20261025.md).
With rho=coth(v), N=csch(v), the positive measure transforms as

```text
dmu_h=coth(v) dv du=N cosh(v) dv du,
g_opt=dv^2+cosh(v)^2 du^2,
A=-Delta_opt+coth(v)partial_v-(3/4)csch(v)^2,
U q=sqrt(N)q.                                           (AR13)
```

Thus U is unitary into L2(cosh(v)dvdu). For q=sqrt(sinh(v)) Q,
conjugation changes the first-derivative coefficient to -tanh(v).
The remaining multiplication term is

```text
(1/4)coth(v)^2-(1/4)csch(v)^2-1/2=-1/4,
U A U^-1=-Delta_opt-1/4.                                (AR14)
```

The normalizable scalar field behaves as v^(3/2), so its transformed
field behaves as v and obeys Dirichlet at v=0. The horizon is at
v=infinity. This concerns the scalar wave operator at the stated mass;
the original metric vertex still varies the minimal scalar action.
It licenses no conformal improvement of that stress.

For the source q=N^2 s, s=sqrt(2pi)z^(5/2)tau f, multiplication
by sqrt(N) gives (Nz)^(5/2)= (a/D)^(5/2), exactly OS2.
There is no omitted lapse or square root of the optical measure.

### 7.2 Actual support, regularity and boundary trace

The actual cap gap implies the stronger inequality

```text
D<=a |sin(theta)|/g,
cosh(v)cosh(u)<=a |sin(theta)|/g-cos(theta)<=1+a/g.       (AR15)
```

The weaker OS3 is consequently valid. For any fixed nonzero row
sin(theta) is nonzero and D(0,u)>=1+cos(theta)>0. Its optical support
is compact up to v=0. At that fixed angle the chart coefficients are
smooth on this support; the original C2 w makes tau=-w' C1, and the
unchanged cap-filtered Gaussian is smooth. This proves the stated
half-domain H1 property, with no claim of uniform constants as theta
approaches an exceptional angle.

The source files were read: [CollarWeight.raw/base, lines 29--39](../scripts/holographic_bulk_collar_smear_transport.py)
give tau(0)=1/(epsilon^2 normalization)>0;
[cap_filter, lines 27--33](../scripts/holographic_bulk_heat_preparation.py)
vanishes inside the gap and is positive strictly beyond it. If Q is
nonzero at (v,u), reducing v to zero increases |y| without changing
its sign. The Gaussian remains strictly positive at the resulting
finite coordinates. OS4 is therefore nonzero at that u, and by
continuity on a neighboring open set. This proves the actual boundary
trace assertion, not just a generic assertion about non-Dirichlet
test functions. Angles 0,pi,2pi have no nonzero finite row and are
excluded as in OS4's following paragraph.

This argument applies to each original same-c row. It does not assert
that an independently signed combination of different rows has a
nonzero boundary trace; such a combination could cancel it.

### 7.3 Sharp spectral threshold and the creation row

The odd extension of Q has a genuine jump at the optical geodesic
v=0. On a patch with nonzero trace, integration over the tangential
separation in the fractional seminorm yields

```text
int_0^epsilon dv int_0^epsilon dw (v+w)^(-1-2sigma).
                                                               (AR16)
```

It is finite for sigma<1/2 and diverges logarithmically at sigma=1/2.
Piecewise H1 and compact support supply the upper membership bound
for 0<=sigma<1/2. The failure at every higher Sobolev order follows
by nesting; the first-difference seminorm need only be used at the
fractional endpoint, not as a formula for all orders above one.
Crucially Q itself is still H1 on the HALF-domain. The obstruction
belongs to its odd extension, or equivalently to the Dirichlet
fractional operator domain.

The complete optical metric is hyperbolic, reflection is an isometry,
and the Dirichlet operator is the odd sector of -Delta_H2-1/4.
For an exactly UNITARY odd-extension map include 1/sqrt(2):
E_odd Q(v,u)=sgn(v)Q(|v|,u)/sqrt(2). Raw odd reflection has twice
the squared L2 norm. This harmless normalization does not change
OS5--7, but should be retained if equating spectral measures numerically.

Elliptic Sobolev equivalence on the complete plane, restricted to
energies omega>=1, proves exactly

```text
int_[1,infinity) omega^(2sigma) dmu_q(omega)<infinity
                                  for 0<=sigma<1/2,
int_[1,infinity) omega dmu_q(omega)=infinity.             (AR17)
```

The threshold is 1/2 for the power h^sigma in the graph norm, and
ONE for the raw positive spectral-moment exponent. No exact cutoff
asymptotic of the divergent spectral integral follows from AR16.

At omega>=1, (1+n_omega)/(2omega) is bounded above and below by
positive constants times omega^-1. Consequently the creation row
g_q has weighted squared norm comparable to
int omega^(2r-1)dmu_q. This is finite for r<1 and divergent at r=1,
as OS7 states; r<1/2 also follows directly from the unweighted L2
row since the remaining UV power is nonpositive. The UV projection
is essential. No infrared inverse-power or Bose-factor estimate has
been supplied by this argument.

### 7.4 Scope of this additional actual-source input

OS6--7 are a sharper polynomial-domain statement than the earlier
failure of exponential moments. They do not imply a pointwise
spectral density, estimates of off-diagonal stress matrix elements,
or convergence/divergence of a surviving 1/p diagram. Spatial vertex
derivatives, two-angle integration, internal branches and contacts
still have to be assembled and bounded. No uniform angular limit
or exchange with source integration is proved here.

In particular this unevolved fixed-angle row is not the Euclidean
prepared vector, scalar BKM tangent, or completed metric cap of AF1.
Their established domains are not replaced by AR17. No source data
were regenerated, numerical campaign run, or parent file edited.

Final optical input receipt, verified unchanged at 08:41 UTC:

```text
holographic_bulk_optical_source_domain_20261026.md
22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df
scope: OS1--7, actual support/trace proof and final interpretation;
entire 149-line note read. Independent wave-operator algebra and
fractional-domain reasoning, no rerun of the parent's symbolic script.
```

Follow-up complete before 08:42 UTC. The final live quota check reported
95% weekly allowance remaining, above the 35% research stop threshold.


