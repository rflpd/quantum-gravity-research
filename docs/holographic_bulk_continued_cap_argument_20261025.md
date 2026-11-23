# Actual cap sewing and the differentiated observation particular

25 October 2026. Bounded calculation under independent challenge.
The original source, real scalar, AdS3 geometry, kappa=8piG, fixed
C0 and all origin labels are retained. This note does not replace
the original two-angle fold by a compact test in the final physical
claim; it first proves exactly which test-side extension is available.

The initial search found that the sourced/homogeneous split and its
nonzero gauge root were ALREADY established in
[prepared-domain D13--19](holographic_bulk_actual_prepared_domain_review_20261025.md)
and [sourced propagation P5--18](holographic_bulk_sourced_propagation_placement_review_20261025.md).
They are reused below, not counted again as new work. The new steps
are the actual noncompact cap's tested whole-slice sewing, and the
effect of differentiating its observation particular before taking
the initial symplectic pairing.

The two challenges are the [action/contour review](holographic_bulk_continued_cap_action_review_20261025.md)
and the [actual cap/domain review](holographic_bulk_continued_cap_domain_review_20261025.md).

## 1. Ordered cap integral and its initial data

The complete attachment is K_E,b=K_bulk,b-P_b, with both scalar
endpoints carrying b before the original dJ integration. Split only
the METRIC vertex coordinate into y>0 and y<0. These two banks are
not the labels of a ket/bra source center; even one source produces
bulk stress on both banks. Let R_E=D_H,E/2 and define

```text
J_(b,+/-)=1_(+/-y>0) K_E,b,
A J=(W R_E J|Sigma, i W nabla_nE R_E J|Sigma),
n_E=z partial_y,             n=z partial_t.             (CB1)
```

W is the original tensor time-index Wick map. For smooth compact
approximants on the declared bank, continue the OBSERVATION slot
of the same Euclidean kernel, with its actual ordering:

```text
m_(b,+/-,j)(Y)=(1/2)int_bank dV_X J_(b,+/-,j)(X)
                                            :D_(W,+/-)(X,Y),
E_H,L m_(b,+/-,j)=0,
(m_j,nabla_n m_j)|Sigma=A J_j.                          (CB2)
```

Value and first-jet matching follow at t=0 before any cutting
identity is imposed. Compact separation from the cut permits the
derivatives under the integral. The actual source is approached in
the established space X_s: unweighted and weighted H^s(H3),
0<s<1/2, with w=z^-alpha(cosh r_o)^eta,
alpha>=0, eta>=0, alpha+eta<1, eta<1/2. D9--11 provides

```text
||A(J_j-J)||_Y <= C_s |kappa| ||J_j-J||_X_s ->0,         (CB3)
```

where Y contains weighted H^(s+3/2) values and H^(s+1/2) first
normal jets, hence L2 x L2 on the complete initial H2 slice.
The restriction s<1/2 retains the actual source jump; the
approximants' cutoff divergences are not discarded by a false Ward
conservation assertion.

In angular coordinates the SAME Poincare initial slice meets
theta=0 on x^2+z^2<a^2 and theta=pi on its complement. With
v=(a^2-x^2-z^2)/(2a),

```text
partial_theta|Sigma=v partial_y,
n_E|Sigma=(z/v)partial_theta,                    v!=0.  (CB4)
```

The angular normal reverses orientation on the complement. Tensor
frames must be transported as well. At v=0 use the smooth Poincare
chart; no wall or separate half-delta is introduced there. Keeping
only the theta=0 part would not be the whole-slice identity below.

## 2. Actual-cap extension of the whole-slice Green identity

Let T be a smooth compactly supported real-spacetime tensor test
and put r_T=-C_H T/2. The matched reflecting full kernel supplies
its Cauchy data j(T) and, for each fixed compact support B,

```text
||j(T)||_(L2 x L2) <= C_B p_(B,N)(T).                   (CB5)
```

The seminorm is finite and depends on the compact support. Finite
propagation controls the upper-z and x extent; the full kernel's
fast frame behavior O(z^2 times finite logarithms) controls z=0,
including after reflections. This uses the complete tensor sum,
not an isolated nonlocal TT projector. The detailed domain argument
is in the [cap domain review](holographic_bulk_continued_cap_domain_review_20261025.md).

For S h=h-g tr(h)/2 the ordered minimal initial current is

```text
Omega_min,Sigma(e,f)=(1/(4kappa))int dSigma
                              [e0:S f1-f0:S e1].        (CB6)
```

Its normalization follows from nabla_n C_H=4kappa S^-1 delta_Sigma.
For each compact cap approximant the original ordered convolution
therefore satisfies

```text
D_j(T)=-(1/2)<m_j,T>=Omega_min,Sigma(A J_j,j(T)),
|D_j(T)-D_l(T)|
 <=C_(s,B)||J_j-J_l||_X_s p_(B,N)(T).                  (CB7)
```

This proves a unique distributional limit of the actual cap
integrals, independent of the admitted compact exhaustion. Denote
it M0, with both banks summed as originally prescribed. Then

```text
D0(T)=-(1/2)<M0,T>
      =Omega_min,Sigma(A K_E,j(T)),
Xi_Sigma(T)=0.                                         (CB8)
```

There is a direct two-bank check of these signs and the extension.
For compact T contract the same continued kernel with T to form
b_T(X), and let C_T=C_H T. After Wick mapping the X indices its
traces obey

```text
[b_T]=-i C_T|Sigma,
[nabla_nE b_T]=-nabla_n C_T|Sigma,
[b]=b(0+)-b(0-).                                      (CB7a)
```

For compact cap J, P_E R_E J=2kappa S^-1 J and the opposite
outward normals on the two banks give

```text
<J,b_T>_E=(1/(2kappa))int_Sigma dSigma
       [-h_E:S[nabla_nE b_T]+(nabla_nE h_E):S[b_T]]
        =2 Omega_min,Sigma(A J,(C_T,nabla_n C_T)).       (CB7b)
```

The second term uses W nabla_nE h_E=-i(AJ)_1. The product of
the two -i factors fixes the current sign. CB3 and CB5 bound
this SAME compact-source functional by
`C_(s,B)||J||_X_s p_(B,N)(T)`, so b_T extends uniquely to the
dual of the actual bankwise cap space. No broken-H1 assertion for
each unsmeared b_T bank, or absolute complex integral, is needed.
Density for s<1/2 prevents adding a new arbitrary seam distribution
while preserving this continuous extension.

The equality is proved from the original compact kernel and CB3;
it is not a definition chosen to fit the cut answer. It establishes
the actual b-cap side of sewing with a compact tested second slot.
It needs no new global finite-energy evolution theorem for arbitrary
cap data. It also does not identify the sourced analytic mean with
M0 at later times, or assert pointwise convergence of the unsmeared
complex cap integral. Negative oriented fold tests retain their
orientation by linearity.

The actual c-side still contains the two endpoint angles, the
midpoint modular kernel, the open real trunk, internal imaginary
branches and ordered metric rows. Those are not automatically a
test in CB5. At a common cutoff CB8 can be used only after checking
the chosen test realization; its unregulated extension requires a
bound on the ASSEMBLED fold functional in the dual of the cap trace
space. A standalone out-of-strip Wick factor is not supplied by this
theorem. No conclusion Xi_Sigma=0 for that unregulated fold is made.

One sufficient larger test class is explicit. For regulated real
tests define

```text
||T||_cut,Y' = sup_(||e||_Y<=1)|Omega_min,Sigma(e,j(T))|. (CB8a)
```

After quotienting its null space, a Cauchy sequence in this norm has
a unique paired limit against the actual cap. With cap approximants
e_j->e in Y and fold tests T_j, the difference of two paired
approximants is bounded by
`||e_j-e_l||_Y ||T_j||_cut,Y' + ||e_l||_Y ||T_j-T_l||_cut,Y'`.
The actual ordered,
source-integrated fold still needs this bound or a weaker justified
paired limit. An arbitrary common numerical cutoff is not enough:
its source, Cauchy space, jump and current must be matched first.

## 3. Differentiating a zero-data particular changes the first jet

For the full conserved original cap, let h=m+p be the already
established local sourced continuation, with m the homogeneous
harmonic Cauchy piece and p the observation particular. In a compact
causal patch its original half-vertex normalization gives

```text
E_H m=0,    E_H h=E h=kappa K_M,    Fh=0,
p|Sigma=0,  nabla_n p|Sigma=0,
nabla_n^2 p|Sigma=2kappa S^-1 K_M,
F(p)|Sigma=0, nabla_n F(p)|Sigma=-2kappa q,
q_b=n^a K_M,ab|Sigma.                                  (CB9)
```

These are old D15--18. P_b remains in the Euclidean initial data;
it is not a second real matter source. K_M is the original ordinary
cap-first stress; the action-state derivative has the corresponding
outer minus. No sign is transferred between those state conventions.

Let xi be the background ball Killing field, normal on Sigma, and
f=-n.xi its signed lapse. On the right disk f>0 and f=0 at RT.
Since xi is Killing, its tensor Lie derivative commutes with the
background operators. Put u=Lie_xi p. CB9 gives

```text
u|Sigma=0,
nabla_n u|Sigma=2kappa f S^-1 K_M,
F(u)|Sigma=-2kappa f q.                                (CB10)
```

Terms differentiating xi multiply vanishing lower jets of p.
Thus Omega(m,p)=0 does NOT imply Omega(m,Lie_xi p)=0. The latter
uses the second jet in CB9, which the original source fixes.

## 4. Explicit correction in the minimal and physical currents

For two separately labelled cap legs, with h_b carrying the initial
data of m_b, the minimal current immediately gives

```text
Omega_min,r(m_b,Lie_xi p_c)
                 =(1/2)int_r dSigma f h_b:K_M,c.        (CB11)
```

The gauge-current correction is essential. Since u|Sigma=0, its
term multiplying F(m_b) vanishes without needing F(m_b)=0.
The existing current convention gives

```text
Omega_gf,r(m_b,Lie_xi p_c)
 =-int_r dSigma f n_a bar(h_b)^(ab) q_c,b.
```

The algebraic minimal-to-covariant improvement vanishes because
u itself is zero on the whole slice. Therefore

```text
Omega_EH,r(m_b,Lie_xi p_c)
 =(1/2)int_r dSigma f h_b:K_M,c
              +int_r dSigma f n_a bar(h_b)^(ab) q_c,b
 =(1/2)int_r dSigma f s_b^(ij)
                         [K_M,c,ij-gamma_ij rho_c],
s_b,ij=h_b,ij|Sigma,     rho_c=n^a n^b K_M,c,ab.         (CB12)
```

An independent ADM check is direct. CB10 has zero spatial metric,
lapse and shift variations on the slice, and its momentum is

```text
delta pi_u^(ij)/sqrt(gamma)
                =(f/2)[K_M,c^(ij)-gamma^(ij)rho_c].      (CB13)
```

Contracting with s_b reproduces CB12. Fixed-frame face/joint
conversions have no additional metric-value contribution from u.
At RT also f=0, so its first jet vanishes there. This does not
settle other independent source, embedding or edge variations in
the full entropy problem.

For identical legs the exact initial-current difference is

```text
Omega_r(h,Lie_xi h)-Omega_r(m,Lie_xi m)
                         =Omega_r(m,Lie_xi p),           (CB14)
```

because every term with p in the first slot has zero value/first
jet. The current on each side must be the SAME chosen polarization.
CB11 applies to the minimal one, CB12 to the physical EH/ADM one.
This is an order-kappa source-volume correction; its value and sign
have not been computed and it is not asserted to be the complete
selected modular-Witten contribution.

## 5. Actual-source convergence and relation to the previous result

On the right initial disk the existing source bound is K_M=O(z^3)
in frame components and f=O(1/z). Thus f K_M and the spatial
trace combination in CB12 are L2(dSigma). The actual cap h_b has
the L2 initial trace supplied by CB3. Cauchy--Schwarz makes CB11--12
absolutely convergent, including the two conformal endpoints. This
defines the integrated initial-jet identities from the local germs
without asserting a uniform global complex-time analytic strip.

For the UNIT-rapidity Killing field f=N v_+ on r, Wick rotation
preserves the full bilinear tensor contraction. CB11 is precisely
the surface coefficient CC11 in the
[previous conserved-join argument](holographic_bulk_conserved_join_argument_20261025.md).
For xi=2pi times that generator it is multiplied by 2pi. CB12 shows
why this auxiliary coefficient is not alone the physical canonical
energy correction: the fixed gauge-current volume must accompany it.
This relation does not identify a Euclidean excess derivative with
the primary's continuation-first T2 limit.

The next missing construction is the actual assembled c-side
continuation in CB8's test domain, followed by the original
EH/GHY/RT and preparation ledger. The published local-source state
dictionary, its selected volume plus surface comparison, the full
Res_EL and the complete order-G entropy remain uncomputed.
