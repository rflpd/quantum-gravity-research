# Labelled gravitational constraints and the initial physical block: interval10

2026-10-25. PROGRESS in the SAME bounded analytic allocation. The
scalar/vector eliminated sector, its effective physical source rows and
several action-face terms are now explicit for the original theory.
The fully integrated original E/L remainder is not evaluated. These are
derivations within the fixed model, not new physics or a novelty claim.

## 1. Actual covariant trace, divergence and seam reduction

The [harmonic reduction](holographic_bulk_labelled_harmonic_reduction_review_20261025.md)
does not replace the original sources by conserved test tensors.
For each labelled J let tau=tr J, d=div J, sigma=div d, and
b=tau-G4 sigma. The full harmonic quadratic form is

```text
<J_E,D_H J_L>=4kappa<J_E,TT,L_TT^-1 J_L,TT>
              -2kappa<b_E,G3 b_L>+8kappa<d_E,A_v^-2 d_L>.
```

Its spacetime TT source is explicitly
J_TT=J-g tau/3+C M^-1(d-d tau/3), where C is the tracefree
symmetrized gradient and M=A_v-(1/3)d div. The derivative d tau
here is a gradient; d=div J in the first term is the vector source.
The projection acts AFTER the original metric-vertex window is
applied. Projecting first and then windowing loses fixed seam terms.

Relative to the earlier trace/TT representative D_0, the difference
has the explicit source functional

```text
<J_E,(D_H-D_0)J_L>
 =2kappa[<Theta_E,tau_L>-<a_E,div J_L>],
a_E=d(Phi_E-Psi_E)+4V_E.
```

Phi_E is the actual cap trace paired with G3G4; Theta_E and Psi_E
are its outward seam flux paired with a cap derivative of G3G4 and
G4G3G4 respectively; V_E is the same seam flux paired with A_v^-2.
Equations L23--L26 give these kernels, orientations and the original
root, terminal, lateral and ordered-contact terms. The selected
diagram has its existing factor -1/4 multiplying this difference.
Continuation acts on the complete resolvent products, including mass
derivatives, not products of real-time Wightman or causal kernels.

For a completely closed conserved cap the vector contribution drops,
but a scalar gradient paired with the open fold divergence remains.
For the REGULAR replica cap there are two distinct oriented seam
currents. The [contour review](holographic_bulk_labelled_contour_reduction_review_20261025.md)
shows that the original normal source gives a nonzero seam density,
-3sqrt(2)z^3 l_b(x)^2/4+O(z^5), with l_b>0. The geodesic preparation
is separated from the seam, but its propagated bulk stress is not.
Cancellation on a closed periodic Euclidean test cannot be imposed
on two differently ordered open banks. Nonzero source factors alone
do not prove a nonzero complete physical remainder.

## 2. The constraint inverse and its conditional interface data are explicit

The [canonical review](holographic_bulk_canonical_constraint_reduction_review_20261025.md)
derives the scalar and vector saddle matrices from the original
EH/GHY action in a maximal York chart. With A0=-Delta_H2+2,
A1=Delta_Hodge,1+2, G0=A0^-1, G1=A1^-1, M=L^dagger N L,

```text
K_s^-1=kappa [0,G0; G0,-4G0 N G0],
K_v^-1=kappa [0,-G1; -G1,G1 M G1].
```

These are action saddle inverses, not positive covariance matrices.
N remains in its displayed operator order. For source components
rho=tau_nn, j_i=tau_ni, sigma=gamma^ij tau_ij, put u=G0 rho and
w=G1 j. The Lorentzian induced source action is

```text
S_ind=integral dt {kappa<N sigma,u>+2kappa<u,N u>
                                  -(kappa/2)<Lw,N Lw>}
                       +the original action faces.
```

Its polarized two-source coefficient, Wick continuation and actual
half-vertex signs are CR7/CR28. Lapse and shift alone have zero
quadratic blocks; their partner fields cannot be omitted when inverting.
The cap source and the windowed two-angle fold keep their original
different signs and labels.

CR19--CR21 also give Poisson extension, source-to-interface rows and
the conormal map of this constraint block. Conditional Dirichlet
interiors are sewn by integrating their ORIGINAL shared traces.
Replacing the restricted full-space Green function by a zero-trace
Dirichlet Green function without that trace integration changes the
problem. The right matter projection is still j_R=1_r j, with its
fixed Hodge surface distributions and harmonic-one-form sector.

The compatibility condition for the scalar multiplier is the actual
normal stress Ward defect, proportional to
dot rho-N div j-2 DN.j. Window endpoints and ordering contacts enter
this defect. The saddle inverse does not by itself supply a conserved
physical contour source.

## 3. The physical initial TT block has an explicit regular representative

The [parent York construction](holographic_bulk_initial_york_source_pairing_20261025.md)
was independently accepted in CR24--CR26. For f=exp[iE(t+x)] and
r=Ez the vector

```text
zeta_Y=(f exp(-r)/2)(1+r,1+r+r^2,i r(1+r))
```

in (t,x,z) components gives q_Y=iE^3 f exp(-r)[1,i;i,-1] and
k_Y=i q_Y/2. Both are TT on the INITIAL H2 slice. The full metric
includes h_ti=q_Y,xi/2, essential to that canonical momentum.
This gauge is not asserted harmonic in spacetime.

The difference from the original regular boundary representative is
explicit and proper at AdS. Its initial spatial and normal parts are
the unique proper York/maximal projections. In Y4a the inverse G1
acts on the spatial ONE-FORM; lower the displayed vector components
before applying that formula. With the original normalization,

```text
||q_Y[b]||_L2(H2)^2=2kappa integral dE/(2pi)|b(E)|^2.
```

The initial TT Fourier equations give all complete-H2 L2 TT tensors
as u_k=a(k)e^-|k|z, v_k=i sign(k)u_k; growing and zero-frequency
distributional branches are excluded. This is initial TT completeness,
not completeness of the covariant spacetime inverse or a full right
operator-algebra identification.

All fixed geometric Sobolev orders are controlled by the same
coefficient L2 norm. The original I and GI cutoff errors are,
respectively, O(epsilon^2+Lambda^-3) and
O(epsilon^2(1+|log epsilon|)+Lambda^-2). Their proper vector boundary
behavior is O(z^3) and O(z^3(1+|log z|)); fixed-energy O(z^3) is not
claimed uniform in the latter packet. Frequency/chirality/bank
conjugations stay as in the original normalization.

For constraint particulars q_c=2kappa G0 rho gamma and
pi_c=-sqrt(gamma)L(G1j)/2, the mutual ADM pairing is zero pointwise.
The mixed charged/constraint pairing instead is

```text
Omega_cross(1,2)=-B_boundary(q_T1,G1 j2)+B_boundary(q_T2,G1 j1),
B_Gamma(q,w)=integral_Gamma dlength m_i q^ij w_j.
```

Y9/CR26 give its explicit original-RT Fourier/source contraction.
Initial trace bounds make it continuous for the original I/GI and
right-source limits. Properness at AdS does not remove its RT value.

## 4. Action faces recover one source row and retain another surface term

The induced charged term <Nt,Lw> must be combined with the canonical
kinetic face -B(dot q,w). For a correctly transported free solution,
dot q=2Nt+Lie_beta gamma, so their sum is

```text
-<beta,j>-integral_boundary m_i beta_j(Lw)^ij.
```

The original shift traction has the opposite surface term. Their
sum recovers the original half-vertex shift row -<beta,j>, in
addition to its spatial stress row. This is a direct on-shell source
conversion, not an inference from a mode norm or a generic Schur
identity. Integrating the kinetic face by parts in fold time retains
its lower PLUS and upper MINUS action endpoints.

The scalar curvature/GHY conversion leaves a different surface:
-integral u q(m,dN). For the paper's UNIT-RAPIDITY modular time,

```text
N_mod=(a^2-x^2-z^2)/(2az),
Hess N_mod=N_mod gamma,  N_mod|RT=0,  partial_m N_mod|RT=-1,
K0=2pi H_mod.
```

Thus this scalar surface tends to +integral_RT u q_mm; zero lapse
does not erase it. The original area/boost joint, its moving frame
and the sourced gauge/Noether volume remain. The cap's nonzero rho
can contribute to area even where its conformal ADM trace pairing
vanishes.

Poincare-time locality cannot be relabelled as modular-time locality.
The formulas apply to either static Killing lapse in its own chart;
the full evolving modular gauge, fields, domain and source transport
still have to be identified. Replacing N alone is not that proof.

## 5. A precise ordered-source fidelity obstruction

The finite source retains two endpoint angles and metric points along
both geodesic paths. Its modular derivative has a real trunk, internal
imaginary branches and direct row variations. Keeping only the trunk
changes the source derivative. The one-moving-cut argument for the
paper's angular-local insertion is not yet a proof for this source.
The contour review LC23--LC27 now derives the distinction at a finite
canonical regulator. The original operator is

```text
Q0=exp(dH) A exp(-2dH) B exp(dH)/sqrt(2).
```

For a source center theta in the thin excess strip, its endpoint
theta+d can cross beta while theta-d does not. Cyclicity moves the
WHOLE word across the thermal trace. Individually wrapping the two
points and then geometrically time ordering them instead changes the
word. If a cap factor O lies outside the interval between the wrapped
endpoints, the difference is explicitly a thermal expectation of
B[O,A] or [B,O]A. The actual original support is not confined to the
special ordering domain where these terms vanish. Their fully
integrated metric derivatives have not been computed; no nonzero
physical remainder is inferred merely from the existence of the
commutators.

This is a specific unproved identification in applying the paper's
geometric T2 to the finite source. Preserving only two metric-vertex
labels does not resolve it. At a fixed common regulator an ordinary
geometric excess integral can tend to zero when its integrand has a
uniform integrable bound. That pre-continuation limit need not equal
the ordered word's Duhamel trunk. Join/tip/coincidence regions and
d->0 prevent claiming the bound for the full actual source without
proof. The correct finite extension keeps the exact transfer word,
including its negative Euclidean lengths, sheet labels and rows.
The corresponding continuum KMS/domain limit remains an obligation.

There are two narrower verified zeros: after forming the matched
causal bank difference, the vector inverse-square pure initial
root/root pairing vanishes. The scalar Q344 combination has vanishing
initial jets through order four, so its compact root/root double-
divergence pairing also vanishes. Q34 has zero jets through order two.
These statements require the same mass-independent Cauchy jump/domain;
they do not apply to either Wightman bank individually or establish
the RT endpoint limit. Bulk-cap/root, terminal, imaginary, lateral
and the kinetic surface terms remain.

The concrete next task is to fix and evaluate that ORIGINAL ordered
replica insertion with its metric-vertex labels, then match the
explicit constraint/interface maps and harmonic correction on its
common contour domain. Preserve the actual source rather than
silently replacing it by an angular-local operator. If the claimed
identification fails, record that obstruction and independently assess
the smallest faithful alternative under the full goal.

Only after that identification may the original selected residual
Res_EL be evaluated from the physical legs and all retained contacts.
The known I/GI charged amplitudes do not alone supply this comparison.
No missing order-G matter contribution is inferred from a boundary
target or computed under an unproved state substitution.

Three internal reviews and the explicit parent construction supply
this interval's evidence. The
[exact York algebra script](../scripts/holographic_bulk_york_reduction_algebra.py)
checks the full Lie/ADM components, proper vector, H2 TT equations and
normalization, RT traction, effective shift-source identity, conformal
potential, actual modular-lapse identities, finite ordered-word
corrections and scalar mass-jet cancellations. Its
[31-check receipt](../data/derived/holographic-bulk-labelled-reduction-20261025/york-algebra-v1.json)
and [lineage audit](../data/derived/holographic-bulk-labelled-reduction-audit-20261025/report-v1.json)
preserve the reviewed versions. These are algebra/provenance checks,
not certification of the unresolved contour limit or external peer
review. No numerical source campaign, fitted term, source change or
dense/exterior production ran. The full goal remains ACTIVE and
incomplete.
