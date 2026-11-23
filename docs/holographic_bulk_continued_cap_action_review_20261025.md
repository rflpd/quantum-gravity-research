# Continued cap mean, observation vertices and the initial cut

2026-10-25. Bounded independent action/contour review. Only this new
file is owned; earlier files are frozen. Core saved early. The original
source, scalar, kappa, normal rows and regulators are unchanged.

**Core result.** The original compact-kernel WHOLE-Sigma sewing extends
to the actual noncompact cap against a compact real-spacetime second
vertex. It uses both Poincare banks, including the angular pi cut on
the complement, and the already proved weighted cap traces. It is
not yet an identity for the unregulated two-angle fold. A correctly
ordered cap contraction at the initial
cut, its free harmonic Cauchy evolution, and the continued interacting
mean are three related objects, not one interchangeable convolution.
The local sourced completion and its gauge root were ALREADY proved
in actual-prepared-domain D13--19 and sourced-propagation P5--14.
They are reused here, not presented as new results. What remains to
check is the two-bank kernel identification and the placement of the
observation vertex in the original selected channel. In particular,
zero initial data for a particular do not imply zero initial data for
its modular time derivative.

## 1. What the primary actually specifies

The local archived primary,
[2512.11754v2](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt),
was read at 4.25--38, 4.55--68 and Appendix E. Equation 4.30 selects
one Euclidean metric vertex and one real metric vertex. Equations
4.35--38 define its contracted legs on the initial slice Sigma; they
do not define a homogeneous continuation of the full interacting
metric at all later observation times. Appendix E explicitly retains
Euclidean interaction vertices for Wightman correlators and real-fold
vertices for observation evolution. The paper also calls complex-time
Schwinger correlators "Wightman" (footnote 12); that name alone does
not authorize replacing their contour ordering by one homogeneous
branch throughout an integral.

Equation 4.55 uses the sourced mean after source integration. Equation
4.68 requires the Einstein source in its Noether identity. A free
harmonic bisolution convolution differentiated at fixed contour has
zero E_H in an open Lorentzian region, but this by itself is not a
contradiction: it omits observation evolution, and E differs from
E_H by D F. At the initial slice that difference can already carry
the correct Einstein normal constraint.

## 2. Existing completion, with the source and sign fixed

Use L v=Lie_v g, Fh=div(h-g tr h/2),
D f=nabla_(a f_b)-g_ab div f/2, E=E_H+D F,
E_H=S P/2, S=I-g tr/2, S^-1=I-g tr. The previous local result is

```text
h_an=m+r,                 E_H m=0,
E_H h_an=E h_an=kappa K_M, F(h_an)=0,
r=(1/2) D_H^ret[Theta_+ K_M],
r|Sigma=0,  nabla_n r|Sigma=0,
nabla_n^2 r|Sigma=2kappa S^-1 K_M|Sigma.
                                                               (CP1)
```

Here m uses the SAME Wick-rotated metric value and first jet as the
full Euclidean response R_H K_E, and CP1 holds on the already admitted
compact causal patch. It does not assert a new global reflecting
source theorem. The original cap-first ordinary matter attachment
is K_M,b=<Q_b T>_0,c. In its two scalar endpoint slots it is
sqrt(2) S_matter(L_b1,L_b2), with the original endpoint densities
and ordering retained. The completed Euclidean metric vertex is
K_E,b=K_bulk,b-P_b. P_b contributes to the Euclidean mean and its
initial data, but is not a second real-time matter stress in CP1.
For the action state derivative the corresponding ordinary stress
has the original outer minus; no sign of that state derivative is
silently transferred to a cap-first attachment.

Writing q_b=n^a K_M,ab|Sigma, the old root equations are

```text
F(m)|Sigma=0,   nabla_n F(m)|Sigma=+2kappa q,
F(r)|Sigma=0,   nabla_n F(r)|Sigma=-2kappa q,
n^a E_ab(m)|Sigma=kappa q_b,   n^a E_ab(r)|Sigma=0.
                                                               (CP2)
```

These signs follow from n^a(D F)_ab=dot F_b/2 when F vanishes on
the entire slice. They agree with D16--18. The nonzero initial cap
rho_M is D19, not the separately modularized rho_mod=0. Thus the
initial Noether stress-volume contraction can be correct for m even
though E_H m=0. One may not impose F(m)=0 throughout its homogeneous
evolution by using conservation of the unwindowed Euclidean source.

## 3. Two banks and the normalization of the whole-slice identity

Let T be a smooth compact real-spacetime tensor test in the admitted
reflecting kernel class. Set C_T=C_H T. In the Euclidean SOURCE slot
define b_T, separately on y_X>0 and y_X<0, by integrating the original
continued kernel D_(W,+/-)(X,Y) against T(Y). The continuation follows
the Euclidean time order on that bank. In a common Wick frame its
one-sided boundary jumps are

```text
[b_T]:=b_T,+-b_T,-=-i C_T|Sigma,
[nabla_nE b_T]=-nabla_n C_T|Sigma.
                                                               (CP3)
```

These signs are fixed, not adjustable sewing conventions. For example
the two boundary values are the two orders of the SAME covariance;
with C=i(D^>-D^<), their difference is -i C. The Euclidean normal
derivative contributes the further inverse Wick factor, giving the
second line. The full tensor Wick maps and source-index contractions
are applied on both lines. No TT projection or positive-state
interpretation is used.

For h_E=R_E K_E, P_E h_E=2kappa S^-1 K_E. Apply Green's formula
on the two Euclidean halves. The upper half has outward normal
-n_E on Sigma, and the lower half has +n_E. Since P_E b_T=0 in
each open half, their common interface contribution is

```text
<K_E,b_T>
 =(1/(2kappa)) int_Sigma dSigma
           [-h_E:S[nabla_nE b_T]+(nabla_nE h_E):S[b_T]]
 =(1/(2kappa)) int_Sigma dSigma
           [h_L:S nabla_n C_T-(nabla_n h_L):S C_T]
 =2 Omega_min,Sigma(A K_E,C_T).
                                                               (CP4)
```

Here h_L and its first jet mean the Wick-rotated Cauchy data, not
the entire sourced Lorentzian continuation. In the second line
nabla_nE h_E becomes -i nabla_n h_L; its product with -i C_T has
the required minus sign. The equation has no extra i, half-delta,
or ket/bra multiplicity. At a finite outer boundary its Green form
is retained unless the same admitted boundary conditions set it to
zero. For the compact reflecting kernels the previously established
Green realization supplies that limit. Arbitrary unrelated cutoffs
do not inherit it merely from the displayed local jumps.

With the original two half vertices,

```text
D0(T)=-(1/4)<K_E,b_T>,
R0(T)=-(1/2)C_T,
D0(T)=Omega_min,Sigma(A K_E,R0(T)).
                                                               (CP5)
```

This independently checks the parent's factor 2 in CP4 and the
minus quarter in the graph. It is the same compact identity as
CB7, now written as an explicitly oriented two-bank Green formula.
It supplies no physical positivity or constrained right-algebra
factorization statement.

## 4. Which banks are actually being sewn

The bank label is the sign of the METRIC VERTEX coordinate y_X.
It is not the ket or bra label of a source center. The same original
ket source produces stress on both signs of y_X. Thus the split is
J_+=1_(y_X>0) K_E and J_-=1_(y_X<0) K_E, each retaining its own
bulk and preparation contributions. Identifying these with two
different source states would change the problem.

The original angular chart gives on the complete Poincare slice

```text
theta=0 mod 2pi on r,       theta=pi on Sigma\r,
partial_theta=v partial_y,
v=(a^2-x^2-z^2)/(2a),       n_E=(z/v)partial_theta.
                                                               (CP6)
```

The last expression is used only away from v=0 and with covariant
tensor/frame transport. The global Poincare normal is smooth at RT;
there is no physical wall at the angular coordinate degeneracy.
On the complement the angular normal points in the opposite direction.
Using one source-first angular branch or a right angular normal on
all of Sigma would therefore not give CP3--4.

One can implement the same fact as Euclidean Gaussian transmission
across the ENTIRE plane. At a common regulated quadratic realization,
integrating each half with fixed whole-plane metric q gives
I_+^on=1/2<q,Lambda_+ q>-<eta_+,q>+constant and likewise for -.
The source rows eta_+/- already include the metric half vertex K_E/2.
Sewing the shared q gives

```text
q=(Lambda_++Lambda_-)^-1(eta_++eta_-),
pi_L=i(Lambda_- q-eta_-)
    =-i(Lambda_+ q-eta_+).
                                                               (CP7)
```

The momentum uses the minimal action conormal S nabla_nE h/(4kappa)
and the same global normal as CP4. The two source-dependent conormals
balance; there is no independent seam source introduced in CP7.
This is a formal Gaussian action identity on its inherited integration
cycle, not a positive graviton wavefunction claim. The trace sector
remains indefinite. The operators act on the WHOLE plane, with their
off-diagonal r/complement blocks retained. Replacing them by independent
Dirichlet problems on the two spatial regions would erase that sewing.
This is the auxiliary counterpart of the two-cut/commutant bookkeeping;
it does not require assuming a physical tensor product for gravity.

For a cap restricted by an actual angular window, the two interface
currents are instead the old LC5--6, with their opposite signs. They
cancel on a matched closed contour test, not on arbitrary open-bank
tests. P vanishes locally at the original seams but remains in eta
and the propagated Cauchy data. The explicit source-normal geodesic
rows are not replaced by a source-center angular insertion.

## 5. Passage to the actual cap, and exactly what remains on the fold

No new cap regularity theorem is needed. D10--11 already gives, for
0<s<1/2, approximation of each original bank in unweighted plus
weighted H^s, and the continuous Cauchy map

```text
A J=(W R_E J|Sigma, i W nabla_nE R_E J|Sigma),
A J in BOTH unweighted and weighted
          H^(s+3/2) x H^(s+1/2) on Sigma.
                                                               (CP8)
```

The approximants may avoid a shrinking collar around the initial
plane, since s<1/2. Their cutoff divergence is retained. For each
compact approximant the two-bank kernel matches CP8 before CP5 is
used. The [new domain review](holographic_bulk_continued_cap_domain_review_20261025.md)
CD3--10 proves that the admitted compact reflecting test T supplies
j(T)=(R0(T),nabla_n R0(T)) in L2 x L2, with a continuous smooth-test
seminorm bound. Finite propagation controls the upper and lateral
ends, while the full frame O(z^2 times finite logarithms) behavior
controls the AdS end. This is the full kernel, with its trace and
projector cancellations retained.

Consequently, for compact cap approximants J_j,J_l,

```text
|D_j(T)-D_l(T)|
 <=C/|kappa| ||A(J_j-J_l)||_(L2 x L2) ||j(T)||_(L2 x L2)
 <=C_(s,B)||J_j-J_l||_X_s p_(B,N)(T).
                                                               (CP9)
```

The limit is a limit of the original ordered integrals, independently
of the admitted exhaustion. It proves Xi_Sigma(T)=0 for the actual
cap against this compact tested second slot. It also identifies M0's
initial data with A K_E in this distributional Cauchy sense. This is
more precise than defining M0 by a desired symplectic equality.
It does not claim absolute pointwise convergence of the unsmeared
complex cap integral, or an all-time analytic family of metric states.

CP9 directly extends the SAME bank distribution b_T to X_s's dual.
No piecewise H1 assertion for b_T, or absolute complex integral, is
needed. The density of compact bank functions away from the seam for
s<1/2 also excludes adding an arbitrary seam distribution while
preserving this continuous extension. The unweighted trace norm in
CP8 must be retained: the geometric weight can decay at the upper
end, so weighted control alone would not prove the stated L2 pairing.

At a finite FIELD realization the covariance, causal kernel, current
and jump projector must come from the SAME quadratic action. Then
CP5 holds on its retained canonical subspace with its actual projector.
An unrelated spectral truncation of D_W and an unprojected local C_H
jump do not prove a finite-regulator identity. This is a specific
compatibility condition, not an interacting-Fock analyticity demand.

The actual c-side is the assembled two-angle functional, with both
endpoint measures, midpoint modular weight, imaginary branches and
ordered normal rows. Write this functional as T_Lambda only after
the regulator makes it a valid tested slot. The precise missing
extension is continuity of T_Lambda on the cap Cauchy space Y in CP8,
uniformly enough to pass its own combined contour/regulator limit.
For example, convergence of j(T_Lambda) in Y* suffices for the
pairing once the original diagram has the same limit. A norm or
pointwise estimate for an isolated displaced Wick factor does not
establish this condition for the assembled functional. No assertion
Xi_Sigma=0 for the unregulated fold follows here.

The domain review CD22--24 gives a weaker sufficient criterion that
does not require a strong fold-field limit. For the fully assembled
LABELLED functionals F_Lambda on compact cap inputs, require a uniform
X_s-dual bound C and convergence on the dense compact bank core.
Then for the original cap approximants J_j,
|F_Lambda(J)-F_Mu(J)| is bounded by
2C||J-J_j||_X_s+|F_Lambda(J_j)-F_Mu(J_j)|. This fixes the order of
limits and supplies the actual source's tail control. Neither this
uniform bound nor compact-core continued-fold convergence is proved
by the present cap-side calculation.

If an unmatched angular prescription gives Cauchy data A K_E+e
while the bankwise diagram is unchanged, its exact initial defect is
-Omega_min,Sigma(e,R0). When e is supported on the complement this
is a complementary cut pairing, not a new entropy counterterm.
Thus the angular pi bookkeeping has a concrete, testable role.

## 6. Observation evolution has a distinct vertex placement

For forward time, the already normalized particular is
p_b(t)=1/2 int_0^t C_H(t,u) K_M,b(u). Replacing the homogeneous
cap leg in the original selected real trunk gives the exact difference

```text
-1/2 int_0^s (m_b+p_b):K_C,c
 -[-1/2 int_0^s m_b:K_C,c]
 =-1/4 int_(0<u<t<s) K_C,c(t):C_H(t,u):K_M,b(u).
                                                               (CP10)
```

All spatial measures and original source slots are understood in the
display. Both metric interaction vertices in the new triangle are
real. The b scalar endpoints remaining on the cap do not move its
metric vertex u back to E. This is the concrete reason not to insert
the full sourced mean into the selected E/L graph and count the
triangle again as an E/L completion. Negative times use oriented
integrals. Direct normal-row attachments retain their own locations.
CP10 is an allocation identity, not a computation of the whole L/L
diagram or its entropy weight.

The source in CP1 arises when observation evolution or contour
ordering is differentiated. In the Duhamel representation the first
upper-end derivative sees C_H(t,t)=0, while the next sees
nabla_n C_H|Sigma=4kappa S^-1 delta_Sigma. Its half vertex produces
2kappa S^-1 K_M in the acceleration, exactly CP1. On the SK contour
the two real branches produce this retarded endpoint term. It is
absent if a single homogeneous Wightman branch is differentiated
under a fixed cap integral without its moving-observation term.
This resolves the apparent differential-equation mismatch without
claiming a contradiction in the paper.

## 7. The new differentiated-particular contact

Let xi be the background ball Killing vector, normal on Sigma, with
signed lapse f=-n.xi. Put u_c=Lie_xi p_c. Differentiating CP1 gives

```text
u_c|Sigma=0,
nabla_n u_c|Sigma=2kappa f S^-1 K_M,c,
F(u_c)|Sigma=-2kappa f q_c.
                                                               (CP11)
```

All terms differentiating xi multiply vanishing lower jets of p_c.
The last line also follows from F commuting with the background
Killing derivative and CP2. Thus the zero-Cauchy result for p itself
does not apply to Lie_xi p. This step is not present in old P11--18.

The minimal current and the fixed gauge-current conversion give

```text
Omega_min,r(m_b,u_c)=1/2 int_r dSigma f h_b:K_M,c,
Omega_gf,r(m_b,u_c)=-int_r dSigma f n_a bar(h_b)^(ab) q_c,b,
Omega_EH,r(m_b,u_c)
 =1/2 int_r dSigma f h_b:K_M,c
                      +int_r dSigma f n_a bar(h_b)^(ab) q_c,b
 =1/2 int_r dSigma f s_b^(ij)(K_M,c,ij-gamma_ij rho_c).
                                                               (CP12)
```

Here h_b and m_b have identical initial data, s_b is their spatial
metric variation, rho_c=K_M,c(n,n), and j_c,i=K_M,c(n,e_i).
Explicitly h:K=h_nn rho-2h_ni j^i+s_ij K_sp^ij and
n_a bar(h)^(ab)q_b=-(h_nn+tr_gamma s)rho/2+h_ni j^i.
These expressions cancel the lapse/shift components and give the
last line with its displayed plus sign. The algebraic improvement
Upsilon(m_b,u_c) vanishes because u_c itself vanishes on Sigma.
The term proportional to F(m_b) in the gauge current also vanishes
for this reason; that conversion does not require F(m_b)|Sigma=0.

The independent ADM check is

```text
delta k_u,ij=kappa f(K_M,c,ij-gamma_ij tr_3 K_M,c),
delta pi_u^(ij)/sqrt(gamma)
             =(f/2)(K_M,c^(ij)-gamma^(ij)rho_c).
                                                               (CP13)
```

The trace subtraction uses tr_3 K=-rho+sigma, which is essential
to the rho coefficient. Contracting CP13 with s_b is CP12. For a
fixed embedding/frame, u has no metric-value corner variation;
at RT f=0 also makes this added first jet vanish. This does not
dispose of independent shape, source, dressing or joint variations.
The statements first use the common smooth regulator, followed by
the available initial trace limits; no sharp interface product is
assumed.

For identical legs, in each SAME polarization separately,

```text
Omega(h,Lie_xi h)-Omega(m,Lie_xi m)
                    =Omega(m,Lie_xi p).
                                                               (CP14)
```

Terms with p in the first slot vanish by its two zero jets. A
statement that sourced completion never changes canonical energy
would therefore be false. CP14 is a source-determined difference,
not an independently additive entropy contribution.

On r, K_M=O(z^3), f=O(1/z), so the coefficient f K_M and each
spatial trace combination in CP12 lie in L2(dSigma). The actual cap
trace is in L2 by CP8. Both displayed integrals converge absolutely,
including the conformal endpoints, without an all-time evolution
bound. Neither is shown here to be nonzero for the integrated source.

For unit rapidity, f=N v on r. Writing N v_+ in an integral over the
whole plane is merely extension of this right-region weight; the
global Killing lapse remains SIGNED, not a step-modified vector.
The minimal line of CP12 then equals the previous CC11 full harmonic
surface coefficient, since the Wick map preserves the full bilinear
contraction. The generator K0=2pi H_mod multiplies this comparison
by 2pi. The EH line additionally includes the explicit gauge-current
volume. This relation does not turn the Euclidean excess derivative
into the primary's continuation-first T2 limit.

## 8. Accepted scope and closeout

The new cap-side result is whole-Sigma sewing against a compact tested
second slot, with actual noncompact cap data and both angular cuts.
The new action result is CP11--14, including the physical-current
and ADM check. The local sourced completion itself is old work.
The original two-angle fold still needs its assembled continuation
and dual-trace bound. The separate published local boundary source
does not automatically share the finite-collar two-angle dictionary.
Its primary formulas specify the contour target, not a proof of that
state identification for the present regulator family.

Full physical Res_EL, the published volume-plus-surface match, the
complete missing-matter ledger and the full entropy coefficient remain
uncomputed. No positive metric state, new theory, source change,
numerical campaign or old test replay was used.

The parent CB1--14, including CB7a--b and CB8a, was checked in full.
Its displayed formulas are accepted with the explicit unweighted-plus-
weighted meaning of Y used in CP8. The domain review CD1--24 was read,
including its weaker dense-core/uniform-dual completion criterion.
The parent's exact component script was read, not run or changed.
Its five reported passing checks concern local algebra only; they are
not a proof of bank limits or a physical source value. The component
contractions and ADM reduction in CP12--13 were independently derived
above without that script's output.

Read-input receipts, excluding the final parent receipt below:

```text
holographic_bulk_continued_cap_domain_review_20261025.md
2e2fc9bca9f3da2506ab4f68374a4dfb4726e87d8c2a42bb462ab2958e62cc6c
holographic_bulk_actual_prepared_domain_review_20261025.md
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377
holographic_bulk_actual_source_extension_results_20261025.md
8a45eb79176339212c1907cc3a9c0bf351c9b70b00eefd7c91ff3f79f1e49d9a
holographic_bulk_sourced_propagation_placement_review_20261025.md
9d4c38ae3460064e38ceb817a788284fe33de84cb02a6813e3b7c9683f865768
holographic_bulk_harmonic_join_review_20261025.md
cf4f6d50838a685fd1c072cf63ce3b3ac1810953f51e73894eeb4e6c692d8b2f
data/derived/holographic-citation-followup-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
scripts/holographic_bulk_continued_cap_algebra.py
f4c5b3e8f3a8e14149752200fe802836f06217883e80362d39556e6788d7bda7
```

Final parent read receipt (CB1--14, CB7a--b and CB8a):

```text
holographic_bulk_continued_cap_argument_20261025.md
190b0a2cda2f6655b8f2bbe54068b9db5f47d99eaa7c4792c35cf4e0c87dd4f9
```

All displayed parent formulas are accepted. Its CB3 prose's
"weighted ... hence L2" is read with the BOTH-unweighted-and-weighted
norm explicitly required in CP8 and CD2; weighted control by itself
would not justify that implication. This is a norm wording
clarification, not a missing estimate. The signed global Killing
lapse and the v_+ right-integral convention are retained separately.

Completed within the requested bounded interval. Only this review
was written. Structural checks found 14 unique equation labels,
balanced fences and valid local links. The own-file SHA256 is
reported in the completion message.
