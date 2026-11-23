# Original ordered replica word: continuum domain decision

2026-10-25, interval 11. Completed bounded independent review; core
saved early and the actual midpoint obstruction strengthened on audit.
Only this new review is owned. The original scalar, ell=.16, radial
epsilon=.04, R=.4, cap gap, same-center source squares, reflected banks
and fixed C0 are retained. No numerical campaign or frozen-file change.

**Core decision.** The original assembled scalar tangent has a continuum
BKM form, and its faithful finite representation can use positive
angular transfers followed by the logarithmic resolvent. This supplies
a viable definition of the full source quantity, not of each LC24
out-of-order word. The ACTUAL fixed-angle source rows fail every
positive Rindler-energy exponential moment. More strongly, their
standalone midpoint Q0 fails to act on the free KMS reference vector:
its two-created-particle norm diverges as the UV cutoff is removed.
Section 3 proves this for the original rows. It is a rejection of that
standalone operator construction, not a proof of divergence of the
assembled correction or its selected gravitational channel. The latter
needs a labelled estimate before resolvent/ordering cancellations are
undone.

## 1. Same source, positive transfers, and the full quadratic form

The actual densities and action-source sign are from the
[source kernel, lines 30--93](holographic_bulk_modular_source_kernel_20261025.md).
The fixed-background continuum covariance and state construction are
the [Gaussian family, lines 24--141](holographic_bulk_actual_gaussian_sewing_family_20261025.md),
independently accepted in the
[conditional response review, lines 789--963](holographic_bulk_conditional_sewing_response_review_20261025.md).

Use beta0=2pi for the actual reference, a=tan(pi/8), g=tanh(.25)/2,
and reserve d for the HALF relative angle of an endpoint pair. In the
reference-state formulas beta=beta0; in LC23--27 and the replica seed
beta denotes its variable circumference. The source density is exactly

```text
s_c(z,x,y)=sqrt(2pi) z^(5/2) tau(z) f_c(x,y),
tau=-w', f_c=chi_bank(y) H_ell((x,y)-c),
Q_c=(O_c^2-C0_cc)/sqrt(2), O_c=integral dvol s_c phi.       (OD1)
```

The source-bank mask is applied to the integration variable. Each c is
in one original Euclidean bank; the full measure includes its reflected
partner. There is no new independent two-point source. Push OD1 forward
in the saved Rindler chart; order its two points by their OWN angles.
At a faithful finite realization the source tangent is

```text
T_12=Z^-1 e^[-(beta-theta_>)H] Phi_>
              e^[-(theta_>-theta_<)H] Phi_< e^[-theta_< H],
A_J=integral dJ(c) [integral dmu_c(1)dmu_c(2) T_12
                                      -C0_cc rho]/sqrt(2),
X=A_J-rho Tr A_J,             delta rho=-X,
R_v=(rho+v)^-1,
B(X,X)=integral_0^infinity dv Tr[X R_v X R_v]
      =integral_0^infinity dv ||R_v^(1/2)X R_v^(1/2)||_HS^2. (OD2)
```

All three propagation lengths in T_12 are nonnegative. The integrand
in the last line is positive for the complete Hermitian X, although an
individual ket T_12 is not positive or Hermitian. The fixed reference
and normalization remain inside X; they must not be deleted in metric
derivatives. No midpoint product has to exist separately for OD2.

In the continuum use the existing vacuum STANDARD representation, not
an infinite-wedge trace-class density matrix. With L=-log Delta,
m(l)=l/(1-exp(-l)), and the original ket vector xi_J, the established
form is

```text
b_J=(1+J_mod)m(L)^(1/2)xi_J,
B_J=||b_J||^2 <=4[||xi_J||^2+||xi_J|| ||L xi_J||]<infinity. (OD3)
```

Here J_mod is modular conjugation, not the source measure. The accepted
actual-source graph bound xi_J in D(L) supplies OD3. The positive
source covariance C on L2(dJ), its Fredholm determinant and the normal
OS state family justify the scalar preparation; they do not turn an
arbitrary old finite thermal cutoff into an approximation of OD3.

## 2. Which part of the word is in a positive KMS simplex

This audits the actual winding convention in
[LC23--27, lines 557--687](holographic_bulk_labelled_contour_reduction_review_20261025.md).

For LC23--26 put alpha=theta+d-beta and b=theta-d after the indicated
cyclic movement of the WHOLE word. For the full b-source cap word write
its ordered angles eta_> >= eta_<. The cyclic four-field word is

```text
Tr rho B_b O_eta_> O_eta_< A_alpha.                       (OD4)
```

It has a positive-transfer realization in this order precisely when
the corresponding lifted angles obey

```text
beta >= b >= eta_> >= eta_< >= alpha >=0.                 (OD5)
```

For example its propagation lengths are beta-b, b-eta_>,
eta_>-eta_<, eta_<-alpha, alpha. Equality is a boundary value and keeps
the inherited coincidence prescription. On compact strict subdomains
of OD5 the negative segment seen in LC24 was only a bad choice of cut:
the cyclic movement restores positive transfers. It is not legitimate
to diagnose divergence from one negative length without first making
this check. Conversely, outside OD5 there is no cyclic cut which
restores the same cyclic order of these four angle-labelled factors;
one has to interchange factors and retain the LC26 commutators.

The original source has nonzero support outside OD5, as documented in
LC26's actual-support argument. Its finite cap gap and spatial Gaussian
do not force every b pair between the wrapped c endpoints. Thus OD5
does not give an all-source proof. A general source-density estimate
must retain the endpoint integration and ordering corrections together.

## 3. An actual-source obstruction to separate negative propagation

The chart and measure are the [source kernel, lines 10--19](holographic_bulk_modular_source_kernel_20261025.md).
The genuine support zeros used here follow directly from
[cap_filter, lines 27--33](../scripts/holographic_bulk_heat_preparation.py)
and [CollarWeight.raw, lines 29--38](../scripts/holographic_bulk_collar_smear_transport.py).
The original lower radial endpoint and normal covariance contact are
kept as reviewed in the [scalar spectral review, lines 18--56](holographic_bulk_scalar_spectral_review_20261024.md).

This concerns the free scalar whose Rindler KMS representation is
already used in OD2. It is not a new choice of matter Hamiltonian. On
the theta=0 Rindler slice let N^2=rho^2-1 and

```text
dmu_h=(sqrt(gamma)/N) drho du=rho/(rho^2-1) drho du,
A=-N/sqrt(gamma) partial_i[N sqrt(gamma) gamma^ij partial_j]
                                                   +N^2 m_phi^2,
h=A^(1/2),                  m_phi^2=-3/4.                (OD6)
```

The normalizable free wedge realization uses the positive spatial
operator A. Its coefficients are real analytic and elliptic on every
compact subset of rho>1. The ACTUAL fixed-angle row is

```text
q_c,theta(rho,u)=N^2 s_c(z(rho,u,theta),x(...),y(...)),
O_c=integral dtheta Phi(q_c,theta),
Phi(q)=integral dmu_h q phi.                              (OD7)
```

The measure factor N^2 is required: dmu_h q=rho s_c drho du.
For every angle at which this row is nonzero, q_c,theta is L2(dmu_h)
and vanishes on a nonempty open interior set. Indeed the chart gives
|y|<=a sqrt(rho^2-1), so |y|>=g implies
rho>=sqrt(1+(g/a)^2). Independently the unchanged tau vanishes where
z>R. On the nonempty support at fixed theta the same chart gives

```text
cosh(u)<=sqrt(rho^2-1)/rho * [a |sin(theta)|/g-cos(theta)].
```

Thus u is bounded at that angle. At large rho the squared L2 integrand
is O(rho^-2) or better, since z=O(rho^-1), q=O(rho^-1/2).
These are fixed-angle statements; no uniform bound through all angle
limits is being inferred from them.
Its nonzero part retains the original Gaussian and compact radial
profile. It is therefore NOT a nonzero real-analytic function on the
connected open wedge slice.

This gives an exact UV test, without estimating a numerical tail. If
q belonged to D(exp(epsilon h)) for some epsilon>0, write
q=exp(-epsilon h)r with r in L2. The Poisson extension
U(s)=exp(-s h)r solves (-partial_s^2+A)U=0. Analytic interior elliptic
regularity makes U, and hence q=U(epsilon), real analytic in the
interior. Vanishing on the open set would force q=0, a contradiction.
Applying a slightly smaller exponential absorbs any finite power of h.
Consequently for every epsilon>0 and every finite p,

```text
integral_[1,infinity) exp(epsilon omega)(1+omega)^(-p)
                        d<q,E_h(omega)q> = infinity       (OD8)
```

for a nonzero actual fixed-angle row. This is a high-energy statement;
no assumption about a zero-energy atom or an infrared inverse is used.

For example the incorrectly ordered thermal two-point expression for
the SAME actual row contains

```text
<Phi(q) Phi_E(epsilon,q)>_beta
 =integral d<q,E_h(omega)q>/(2omega)
       [(1+n_omega)exp(epsilon omega)
                        +n_omega exp(-epsilon omega)],
n_omega=(exp(beta omega)-1)^-1.                          (OD9)
```

Its high-energy part diverges for every epsilon>0 by OD8. The positive
spectral integrand rules out a cancellation in this test. It is the
same radial/heat/cap row, not an arbitrarily chosen rough test. Thus an
endpointwise construction which assumes all such negative propagations
are ordinary smeared operators fails for the actual source.

OD9 is not the full original four-point correction. Distinct endpoint
rows need not give a positive mixed spectral measure, and integration
with the modular resolvent can restore damping before any separated
limit is taken. Neither OD8 nor OD9 licenses declaring that assembled
quantity divergent. Conversely the Poincare energy bound exp(-g E)
of a PREPARED ket vector is not an exponential Rindler-energy bound of
the unevolved slice row OD7; the two are different objects.

### 3.1 The actual midpoint product itself fails the vacuum-vector test

The obstruction is not restricted to a test with coincident spatial
rows in OD9. Take ANY two nonzero actual rows q_A=q_c,theta_> and
q_B=q_c,theta_<, with d=(theta_>-theta_<)/2>0. They retain the same c.
Use the free quasifree KMS STANDARD realization, in which positive
frequency creation in Phi(q) has one-particle coefficient

```text
g_q=[(1+n_h)/(2h)]^(1/2) q.
```

The other thermal sector and the annihilation terms are present but
cannot contribute to the sector with TWO created positive-frequency
particles and no particles in the other sector. This is just the
Gaussian thermal mode representation of the same wedge vacuum. It
uses no trace-class density matrix or changed temperature.

Project both created particles to 1<=h<=Lambda; the lower threshold
isolates a UV question and is not a change to the original source.
For the UV-cutoff midpoint product
Q0=Phi_E(d,q_A)Phi_E(-d,q_B)/sqrt(2), its projected component is exactly

```text
Pi_(++,Lambda) Q0_Lambda Omega
 =a^dagger(v_A,Lambda) a^dagger(v_B,Lambda) Omega/sqrt(2),
v_A,Lambda=e^(d h) 1_[1,Lambda](h) g_qA,
v_B,Lambda=e^(-d h) 1_[1,Lambda](h) g_qB,
||Pi_(++,Lambda) Q0_Lambda Omega||^2
 = [||v_A,Lambda||^2 ||v_B,Lambda||^2
                          +|<v_A,Lambda,v_B,Lambda>|^2]/2. (OD9a)
```

OD8 implies ||v_A,Lambda|| increases without bound. The second norm
converges to a finite strictly positive number: exponential damping
controls the high spectrum, and a nonzero actual q_B cannot have its
spectrum confined below 1, again by OD8. The right side therefore
diverges. This proves

```text
the standalone fixed-angle Q0 has no action on Omega obtained
as the limit of these faithful free UV spectral products. (OD9b)
```

It holds for distinct q_A and q_B; no diagonal source-center set of
zero measure was selected. The fixed C0 changes only a vacuum-sector
component and cannot cancel OD9a. No other Wick/thermal component can
cancel an orthogonal two-particle norm. The failure occurs for every
nonzero fixed-angle pair with d>0, not just for a fictitious sharp
point source.

This rules out treating LC23 as an ordinary reference-domain operator
and then freely multiplying it to form LC24 in the continuum. It does
NOT rule out a weak form between sufficiently damped transfer states,
or an assembled modular/endpoint integral. Such operations can supply
the missing damping BEFORE the limit. In particular an integral of
finite-cutoff products can converge even though its pointwise operator
vectors do not. OD9b cannot be used to interchange those operations in
the opposite direction or to declare the full source correction infinite.

## 4. A constructive replica continuation which does not expose Q0

At the SAME faithful finite realization let rho_lambda be the normalized
original OS family represented by its cut kernel. Write rho'_0=-X,
rho''_0=Y. For integer n>=2, differentiation of its original replicated
word gives

```text
partial_lambda^2 Tr rho_lambda^n|0
 =n Tr rho^(n-1)Y
   +n sum_(j=0)^(n-2) Tr[X rho^j X rho^(n-2-j)].          (OD10)
```

Insert the actual T_12 in EACH X before expanding any fields. At integer
n, both endpoints of a source insertion stay on the same original
sheet. The intervening rho powers add positive entire sheets. Centering
terms subtract scalar multiples of rho. This exact construction uses
neither a separate Q0 nor a negative propagation operator. Y is the
existing second derivative of the nonlinear Gaussian preparation, not
an affine-state zero; it stays in the replica expression. The stationary
relative-entropy Hessian isolates the tangent BKM form, but absolute
entropy/state curvature bookkeeping must retain Y.

There is an explicit continuation of the PAIR term in OD10. Put
r=n-1, 0<r<1. With p_i the eigenvalues of rho,

```text
D_n = n sum_ij |X_ij|^2 (p_i^r-p_j^r)/(p_i-p_j)
    = n sin(pi r)/pi integral_0^infinity dv v^r
                                             Tr[X R_v X R_v],
lim_(r down 0) D_(1+r)/r = B(X,X).                       (OD11)
```

The divided difference is continuous at equal eigenvalues. The
Stieltjes identity behind the second line is

```text
(p^r-q^r)/(p-q)=sin(pi r)/pi
                    integral_0^infinity dv v^r/[(p+v)(q+v)].
```

Thus the continuation relevant to the tangent coefficient can be taken
BEFORE trying to factor a midpoint word. At small v the known BKM
integrand dominates v^r times itself; at v>=1 use
Tr[X R_v X R_v]<=||X||_HS^2/v^2 and r<=r0<1. These bounds prove OD11
for a type-I realization whenever the displayed BKM form is finite.
They are not a construction of Tr rho^n for a continuum type-III wedge.
There OD3 is the existing standard-representation limit/form, and the
accepted modular mollifier supplies its proof sequence. In particular
OD11 is not an assertion that arbitrary finite thermal matrices have
that limit.

This fixes a useful fidelity point: choosing the ordered LC24 word as a
continuation of a POINT midpoint insertion is not an independent proof
that it is the continuation of OD10 for the actual two-angle source.
One must derive that identification, with the internal imaginary
segments and commutations, from OD10/OD11. The endpoint labels cannot
be individually reduced modulo beta while retaining the old word.

## 5. A source-specific absolute bound which DOES permit a decomposition

This uses the unchanged source/vector normalization and graph estimate
in [C3--C13, lines 64--243](holographic_bulk_combined_source_domain_review_20261025.md).
OD3 itself is [C15, lines 245--277](holographic_bulk_combined_source_domain_review_20261025.md);
the already accepted assembled modular proof sequence is in that same
review, lines 481--661. None is repeated as a new proof count.

The scalar bound can be made stronger than mere finiteness of the total
answer in one limited, useful respect: it permits splitting by original
SOURCE CENTERS, with each same-center ket square and its reflected bra
kept assembled. Denote by c a ket center, with its reflected contribution
already understood, and use dJ_-(c) once. The accepted coefficients give

```text
xi_c=u_c tensor_sym u_c,
||xi_c||=||u_c||^2,
||L xi_c||<=4pi ||u_c|| ||k u_c||,
b_c=(1+J_mod)m(L)^(1/2)xi_c,
||b_c||<=2 sqrt[||u_c||^4+4pi ||u_c||^3 ||k u_c||].       (OD12)
```

The original cap gap and transported full row prove these norms finite
uniformly on the original center set. This invokes C9--C13 of the
existing combined-source review, not a new modal calculation. With
U0=integral dJ_- ||u_c||^2 and
U1=4pi integral dJ_- ||u_c|| ||k u_c||, Cauchy--Schwarz on the source
measure gives

```text
integral dJ_- ||b_c|| <=2 sqrt[U0(U0+U1)],
integral dJ_-(b)dJ_-(c) |<b_b,b_c>|
                           <=4 U0(U0+U1)<infinity.      (OD13)
```

Consequently the original fully assembled scalar BKM form is a
well-defined double integral of polarized center-pair forms. Bounded
restrictions of the CENTER measure converge by this estimate. The
same-c square was formed before this polarization; OD13 introduces
no independently tunable crossed source. For real positive J the
operation is real linear, as required by the modular conjugation.

There is also a simple bound for the ORIGINAL geometrically ordered
Euclidean source integral. The actual tau and cap/Gaussian weights are
nonnegative, and the Dirichlet Euclidean scalar Green function is
positive. Wick's theorem gives

```text
integral dJ(b)dJ(c) <O_b^2 O_c^2>_E
                 =(Tr C)^2+2 Tr(C^2)<=3 B_source^2,
B_source=2 M_J/ell^2 integral_0^R z^2 tau(z)^2 dz.         (OD14)
```

Here the full ket-plus-bra measure is used, consistently with C. A
bounded angular partition of THIS original geometrically ordered
four-point integral is absolutely dominated by OD14; the fixed C0
terms are finite separately. This verifies its source integration at
fixed regulators, including coincident endpoints in the original
Gaussian sense. If source slots are transported to different lifted
angles or a different replica circumference, their covariance is no
longer automatically C: OD14 cannot simply be applied to that new
integrand. In particular OD5 identifies a positive KMS simplex, but
does not alone supply a uniform all-source bound throughout a replica
deformation. OD14 also does not bound a separately out-of-strip
contraction or a metric/stress derivative.

OD13 is a decomposition of a CONTINUOUS BKM bilinear form. Neither
selecting a Wick/graviton topology nor undoing the angle integration
has been shown to be a bounded projection on that form space. Therefore
OD13 and OD14 cannot be reused as an estimate for the labelled s-channel
ordered correction without an additional argument.

## 6. The missing channel weight is explicit

Two complementary tests locate the missing estimate.

First, at a finite realization OD4 has the exact spectral word

```text
Z^-1 sum_ijkl B_ij (O_>)_jk (O_<)_kl A_li
 exp[-(beta-b+alpha)h_i-(b-eta_>)h_j
                         -(eta_>-eta_<)h_k-(eta_<-alpha)h_l]. (OD15)
```

If eta_<<alpha, a high h_l carries exp[(alpha-eta_<)h_l]. If eta_>>b,
a high h_j carries exp[(eta_>-b)h_j]. A sufficient ordinary spectral
definition is absolute summability/integrability of OD15 WITH these
weights after the exact endpoint densities have been included. The
finite cyclic identity does not remove either weight. OD8--OD9 prove
that a separate endpointwise exponential-vector bound cannot supply
it for the actual source rows. They do not prove the absolute integrated
OD15 bound false, since the other energies and the combined resolvent
can matter. Analytic continuation of a kernel beyond its spectral
convergence tube, if supplied, is additional boundary-value data; a
common i0 or finite cutoff is not that proof.

Second, a positive-resolvent formulation identifies a sufficient
CHANNEL estimate without negative propagation. Let X(h),rho(h) be
the SAME finite original source/state with metric windows attached
before differentiation. Keep every row, normalization and gluing
variation. For a declared direction dot h put

```text
a(v)=R_v^(1/2) X R_v^(1/2),
y(v)=R_v^(1/2) dot X R_v^(1/2),
z(v)=R_v^(1/2) dot rho R_v^(1/2).
```

Exact differentiation, with no square-root derivative omitted, yields

```text
dot B =2 Re integral dv Tr[a(v)^dagger y(v)]
                            -2 integral dv Tr[z(v)a(v)^2]. (OD16)
```

The formula is for Hermitian state/metric variations; polarization
gives the separate b,c and complex branch coefficients. In its
unpolarized form a concrete sufficient bound is

```text
integral dv ||y(v)||_HS^2 < infinity,
integral dv ||z(v)||_op ||a(v)||_HS^2 < infinity.          (OD17)
```

Together with OD2 these dominate OD16. For an individual labelled
coefficient the corresponding products of b- and c-labelled a/y and
the actual z must be absolutely integrable, with uniform integrability
in a common approximation. An unnecessarily strong but transparent
sufficient condition for the second line is -c rho<=dot rho<=c rho,
which makes ||z(v)||<=c. Such relative boundedness has NOT been proved
for the original metric variation and is not being assumed.

The general version for a selected coefficient of the fully labelled
resolvent integrand f_ch(v) is

```text
f_ch,Lambda -> f_ch in L1(dv),
and, for the replica limit, a common L1 majorant for
v^r |f_ch,Lambda(v)|, 0<=r<=r0<1.                        (OD18)
```

This is the specific resolvent-weight obligation. It must be applied
after the labelled action, BOTH geodesic rows, conditional precision,
fixed-reference normalization and initial-basis terms have been
combined as dictated by the original word. Coefficient extraction is
then continuous and the desired original channel exists by dominated
convergence. The base trace-class covariance and normal C2 state
family prove none of OD17--18 for a gravitational metric coefficient.
They control the scalar preparation and its lambda curvature, not
the inverse-density weights in its labelled metric response. This is
why calling the same-source family Gaussian does not settle the cut.

In particular the bare real-fold multiplier cannot replace OD18 by
an exponential estimate. With F_theta=W_hat_theta its exact multiplier
is

```text
L_theta(nu,omega)=[F_theta(nu)-F_theta(omega)]/[i(nu-omega)]
 =F_theta(nu)/[i(nu-omega)]+exponentially small numerator/(nu-omega)
                                        at fixed nu, |omega|->infinity. (OD19)
```

It supplies only an inverse power in that regime. No finite power
repairs OD8. The stronger damping of the FULL modular-logarithm
multiplier is recovered only in the combined source/resolvent or
the already established fully W-integrated weak charge; it cannot
be assigned to the isolated selected fold by itself. Conversely this
asymptotic alone does not prove the actual fold divergent: the full
labelled numerator and its contact/ordering sum are still relevant.

The exact signs and asymptotic used in OD19 are the
[fold spectral note, lines 33--88](holographic_bulk_modular_fold_spectral_20261025.md).
The already established fully W-integrated thermal cancellation is
the [original modular review, lines 680--703](holographic_bulk_original_modular_assignment_review_20261025.md).
It is specifically distinguished from a bare fold there.

### 6.1 Application to the new labelled geometric seed and midpoint spine

The concurrent [ordered-word review, OW12--19, lines 223--398](holographic_bulk_ordered_replica_word_review_20261025.md)
now gives a useful finite refinement: start from a positive-transfer
geometric seed, carry its region labels analytically, or retain separate
spine and preparation bookkeepers R,X,P_b,P_c. At finite dimension the
equality on the diagonals P_b=R and P_c=X implies

```text
Pi_s delta_R^G delta_X^G F_G
 =Pi_s (delta_R+delta_Pb) delta_X F_S
                  +Pi_s (delta_R+delta_Pb) delta_Pc F_S. (OD20)
```

The first term is the real-spine/fold contribution; the second is its
original internal preparation/row contribution. This is not an extra
copy of the already included cap P. It is an assignment of the c-row
variation inherited from the original seed. The finite algebra and the
useful distinction of those directions are consistent with this review.

OD20 does NOT transfer a continuum bound of the assembled diagonal to
the two off-diagonal directional coefficients separately. Even when
all equal-bookkeeper scalar expressions are defined, cancelling
negative transfers on that diagonal can leave uncontrolled derivatives
in an independent spine direction. In the actual problem even the
gravitational derivative of the assembled form still needs its stated
domain. The scalar C2 source-family theorem is not that derivative.

To lift OW12--19 as an analytic seed argument, one needs uniform
locally bounded holomorphic source-integrated forms along the specified
deformation, followed by controlled boundary values and the required
metric derivatives. Finite matrix analyticity is insufficient. OD9b
does not disprove such a WEAK continued form between damped states;
it disproves obtaining one by applying the bare Q0 to the reference
vector. OD18 is a concrete alternative sufficient condition after the
resolvent assembly. To quote the first term of OD20 alone requires
that condition separately for that coefficient, not only for their sum.

The smallest faithful procedure is to carry the original endpoint
integrals and seed labels through the full transfer/resolvent before
splitting these terms. Retaining their sum until a separate limit is
proved does not replace the target with a new source; it leaves the
requested isolated real-fold quantity explicitly UNCOMPUTED. There
is no permission to call that larger sum D0 or to discard its P_c term.

## 7. Final feasibility decision and limits

The full original scalar quantity is feasible at the existing fixed
source: use OD2/OD10--11 and its standard-representation form OD3,
with OD13 if source-center polarization is useful. This is a genuine
assembly which avoids imaginary endpoint operators outside their KMS
domain. OD14 additionally controls the original untransported Euclidean
endpoint integral; OD5 identifies the positive-transfer region but is
not a uniform bound on all transported replicas. No source heat,
radial support, cap or state has been replaced to obtain these facts.

The proposed extraction of a standalone LC24 continuum ordered word
outside OD5 is NOT presently justified. The obstruction is sharper
than a generic absence of a smoothness estimate: the very endpoint
exponential-domain hypothesis that would justify that extraction is
false for the actual rows by OD8. A selected-channel proof must instead
carry the original endpoint/sheet order and all compensating terms
through the positive transfer/resolvent assembly, and meet OD18 or an
equivalent explicitly derived continuity bound. The finite expression
may still define that combined channel; this review does not assert
its divergence, its value, or its equality to a naive geometric T2.

No gravity/edge state, RT trace, channel cancellation, or full
metric-derivative domain follows from the scalar BKM/OS results. The
scalar statement also cannot erase the ordering terms on grounds that
they only change crossed free Wick contractions: the quantized metric
and its ordered responses must be kept for that claim, as the separate
channel review is investigating. This review does not repeat that
derivation or change any frozen contour result.

## 8. Closeout and input receipt

The new analytic results are the actual-row exponential-domain failure
OD8, the stronger two-particle midpoint obstruction OD9a--b, the
positive-resolvent replica formula OD11, and the absolutely integrable
center polarization OD13. OD16--18 specify sufficient labelled norms;
they are not claimed proved for the selected gravitational coefficient.
The source-covariance/OS/graph-core results were reused, not rerun.
The scalar thermal and Poisson-extension arguments above are analytic;
no numerical calculation, new script, external search or agent was used.
Only this owned review was written. No further work is assigned here.

Frozen input SHA256, recorded 2026-10-25 15:25 UTC:

```text
docs/holographic_bulk_labelled_contour_reduction_review_20261025.md
e45915b05d830602e3b57716faa2eaf74be8a72ada34fd5fdc00126f5072ec91
docs/holographic_bulk_original_modular_assignment_review_20261025.md
0df3a2bea9c40c6c9068642424ff51eb4d13704e11b2978559fa9a44a594de3e
docs/holographic_bulk_actual_gaussian_sewing_family_20261025.md
a8b4bc80b4919e93590787b797440ea23636b155b27bd71edc4f052332901114
docs/holographic_bulk_combined_source_domain_review_20261025.md
28d61a8fc6222966a9a78ac688b90cbbb0a0f713754a86f8fe073f7c6105fded
docs/holographic_bulk_conditional_sewing_response_review_20261025.md
9042cf6b9ac412c486a042fc143422c9a4bedbaf9eb52e2bf12f11c714137977
docs/holographic_bulk_modular_source_kernel_20261025.md
98ef6b781ecbd23f3e4d223f827fb8cba05a25adc98837a2cb9cef7791f8cac0
docs/holographic_bulk_modular_fold_spectral_20261025.md
d9fe3baa6c5deb76308aabfccbb693033f06a1daec8c5d712a1de9c341f6b43a
docs/holographic_bulk_scalar_spectral_review_20261024.md
4241c523b1642964dce27261690828d1a51d3bea720a2130322018af9f5d2690
scripts/holographic_bulk_collar_smear_transport.py
c36c449073fba64ba25f56c5be6d2ffe174d1fb71749c7aac0f7e8b5f7bc8478
scripts/holographic_bulk_heat_preparation.py
8c4369400f98e8f251448141e8167a01be0b9bfcf68c5b229fcdd90e9a2edfd7
```

Concurrent interval11 notes are not frozen inputs to an independent
complete review. The portions actually consulted were OW1--20 through
line 416 of the ordered-word note, and OC1--4 plus its conclusion at
lines 442--468 of the channel note. Their SHA256 at the same receipt:

```text
docs/holographic_bulk_ordered_replica_word_review_20261025.md
e7678ca07d8e5b57b7b117a2da9697b828556af469f6f12842a8390f8ed1091d
docs/holographic_bulk_ordering_channel_correction_review_20261025.md
e53bac63ab09aedcc6ebd8a26180ccdc7bbb8cb19d9e68cc77f75292d5c01d14
```

OD20 addresses the finite tag identity and its domain qualification
only. No independent endorsement of the concurrent interacting-channel
calculation or of its original-source integrated value is implied.
