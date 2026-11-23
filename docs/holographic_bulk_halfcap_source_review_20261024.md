# Original-source half-cap Ward identity and decaying boundary modes

Started for the 2026-10-24 physical-prescription cycle; independently
derived after the user's explicit resumption on 2026-10-25. Only this
review is written. No agents, production campaign, historical edits or
goal-status changes. The earlier interrupted review file was absent.

**Result.** For the original ket source and a boundary-mode vector admitted
on the relevant Poincare half-plane, the canonical half-vertex overlaps
obey

```
I_b,-[v] = +J_b[v] - C_b,-[v],
I_b,+[v] = -J_b[v] - C_b,+[v],       C_b,+[v]=0 for a ket.    (1)
```

J is an explicit integral of the original propagated scalar stress on
the initial slice. C is an explicit conformal-boundary functional of the
normal/preparation tensor. The cap gap removes preparation from the
initial slice, but removes neither J nor the upper-half overlap. The
normalizable positive-frequency metric mode continues to the **positive**
Euclidean half-plane; its Lorentzian conjugate continues to the negative
half-plane. In particular, the lower-bank overlap is not obtained by
putting the positive-frequency mode on that bank unchanged.

The actual-source mode coefficients are finite on a wavepacket core and
have a useful stronger bound, (19): their complete metric overlaps are
square-integrable in momentum at fixed preparation regulators. Individual
vector boundary terms need not have that infrared bound separately.
These are Poincare bank/source statements. They do not identify either
half-plane with the paper's regular/excess or selected E/L regions.

## 1. Original source and conventions

Use Euclidean coordinates (y,z,x),

```
g=z^-2(dy^2+dz^2+dx^2),   kappa=8 pi G>0,   m^2=-3/4,
N=sqrt(2 pi),
f_b(x,y)=chi_-(y) H_ell(x-b_x,y-b_y),
supp f_b subset {y<=-d},  d=GAP/2>0,
L_b=<phi O_w(f_b)>_0=sqrt(z) psi_b,
Q_b=(O_w(f_b)^2-C0_bb)/sqrt(2).
```

The heat/cap widths, original radial profile w with upper support R, fixed
boundary representative and c-number reference are unchanged. In
particular w(0) need not vanish. The source is the b,b mean attachment,
not a polarized b,c source, a point primary, or a new operator supported
at the initial slice. All contractions below are analytic bilinear
contractions; conjugation enters only when explicitly specifying a
reflected source or a conjugate mode.

The [source-vertex review](holographic_bulk_source_vertex_review_20261024.md)
and [Gaussian-ledger review](holographic_bulk_regulated_gaussian_ledger_review_20261024.md)
fix the complete insertion tensor and its sign:

```
K_b=Kfull_b=-T_bb=sqrt(2) S(L_b,L_b)-P_bb,
nabla_a K_b^{ab}=0,
delta_g <Q_b>[h]=(1/2)<K_b,h>.
```

P_bb is already the explicit normal/preparation variation. It must not
be added again. Its components, from the
[preparation-tail argument](holographic_bulk_preparation_tail_argument_20261015.md), are

```
P_bb,zz=-sqrt(2) N {f_b U_b+(1/2)partial_i[f_b partial_i W_b]},
P_bb,zi=-sqrt(2) N z f_b partial_i V_b,       P_bb,ij=0,

U_b(z,X)=integral_z^R w'(r)[r partial_r psi_b+psi_b/2](r,X) dr,
V_b(z,X)=integral_z^R w'(r) psi_b(r,X) dr,
W_b(z,X)=integral_z^R (r^2-z^2)w'(r) psi_b(r,X) dr.           (2)
```

Here i ranges over y,x; U_b,V_b,W_b are functions obtained by applying
the radial moment operators to f_b. They are not numbers or functions
that can be pulled through multiplication by f_b. Full conservation uses
these terms because `(Box-m^2)L_b=N z^(5/2) w'(z) f_b` in the collar.

The endpoint hypotheses are those proved for this continuous source in
the [finite-regulator domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md)
and [radial boundary review](holographic_bulk_radial_boundary_review_20261024.md).
The latter supplies the coordinate-component L1 endpoint estimates used
below; geometric L2 membership alone would not justify the boundary flux.

## 2. Half-space Stokes, including the signs and measures

Define H_-={y<0,z>0}, H_+={y>0,z>0}. Start on finite smooth exhaustions
with z bounded away from zero, retaining every face. For any smooth
complex vector v,

```
(1/2) K^{ab} (Lie_v g)_ab
 = nabla_a(K^{ab}v_b) - (nabla_a K^{ab})v_b,
sqrt(g) K^{ab}v_b = z^-1 K_ab v^b.                         (3)
```

Full conservation removes only the second volume term. The factor 1/2
has canceled the two symmetric metric derivatives; there is no further
factor two in the flux.

At y=0 the outward unit normal for H_- is `+z partial_y`; that for H_+
is `-z partial_y`. The induced measure is `z^-2 dz dx`. Consequently

```
J_b[v] = integral_R dx integral_0^infinity dz z^-1
                  [K_b,yy v^y+K_b,yx v^x+K_b,yz v^z]_(y=0). (4)
```

At z=epsilon the outward normal of either half-space is
`-z partial_z`. If

```
v^z/z -> rho(X),           v^i -> epsilon^i(X),
K_b,zz -> b0_b(X),         K_b,zi/z -> bi_b(X),
```

the lower radial flux is minus

```
C_b,±[v] = integral_{H_± boundary plane} dy dx
                         [b0_b rho+bi_b epsilon^i].         (5)
```

All large-z, large-|x| and distant-time terms are retained until the
allowed-mode/source estimates in section5 justify removing them. With
those limits, (3) gives exactly (1), where
`I_b,±=(1/2) integral_H± dV K_b:Lie_v g`.

An equivalent distributional check is
`partial_y Theta(-y)=-delta(y)` and
`partial_y Theta(y)=+delta(y)`. Integrating the windowed source by parts
therefore gives respectively +J and -J. This check does not treat either
windowed tensor as conserved. It also shows why a full-plane conserved
pairing cannot simply be divided between the two banks.

At a finite upper radial face z=Z the sign is positive, and at a distant
negative/positive time face it is respectively negative/positive. These
are the omitted exhaustion terms, not additional adjustable signs in
(1). There is no preparation interface contribution at z=R: the moment
tails vanish there and the total source remains distributionally
conserved. The cap gap prevents a preparation corner source at y=z=0.

## 3. Both retained terms are explicit for the actual b,b insertion

At y=0 all preparation components vanish in an open time neighborhood.
Thus (4) uses only the propagated scalar stress, not a vanishing source:

```
J_b[v] = sqrt(2) integral dx dz/z {
 v^y[(partial_y L_b)^2
       -( (partial_z L_b)^2+(partial_y L_b)^2+(partial_x L_b)^2
                         +m^2 L_b^2/z^2 )/2]
 + v^x partial_y L_b partial_x L_b
 + v^z partial_y L_b partial_z L_b }_(y=0).                 (6)
```

The scalar and all its derivatives are the original cap-prepared ones.
The gap gives smooth initial traces. Near z=0, L_b=O(z^(3/2)), the
tangential derivatives have the same order and partial_z L_b=O(z^(1/2));
the lower radial endpoint of (6) is integrable for the vectors used here.
Large-radius decay is addressed below. No squared absolute values have
replaced the two b legs in (6).

The bulk stress does not contribute to the boundary limits in (5).
Using (2) and K_b=-T_bb fixes their signs:

```
b0_b = +sqrt(2) N {f_b U_b(0)+(1/2)partial_i[f_b partial_i W_b(0)]},
bi_b = +sqrt(2) N f_b partial_i V_b(0).                     (7)
```

Every term in (7) is supported in the negative cap for a ket. Hence
`C_b,+=0` exactly, while `C_b,-` must be retained. Since the source and
its derivatives vanish near y=0, the planar integration by parts in (5)
has no initial-line contribution. It yields the useful equivalent form

```
C_b,- = sqrt(2) N integral_{y<0} dy dx f_b {
 rho U_b(0) - (1/2)partial_i rho partial_i W_b(0)
                         +epsilon^i partial_i V_b(0) }.    (8)
```

This is a boundary-source functional built from the actual geodesic
regulator. A conformal-primary transformation at the source center would
not give (8) at finite w, ell and cap width. Center integration, if
performed, uses the original finite measure J(b); it does not replace
the quadratic b,b source by a product of independently averaged legs.

For a reflected bra the support and roles interchange: C_b,- vanishes,
and C_b,+ has the reflected version of (7)-(8). Tensor reflection flips
each y index and conjugates the source. In particular, a nonzero ket
overlap with H_+ is fully compatible with C_b,+=0: it is `-J_b[v]`.

## 4. The boundary vector is not a proper gauge transformation

For the boundary conformal mode, let rho and epsilon obey
`partial_i epsilon_j+partial_j epsilon_i=2 rho delta_ij`.
The uncut Euclidean PBH vector is

```
zeta0^z=z rho,
zeta0^i=epsilon^i-(z^2/2)partial_i rho.                     (9)
```

It has zero normal metric components and preserves the leading boundary
metric. A normalized mode uses the full vector `v=chi(|k|z) zeta0`.
The metric is `Lie_v g`, with the derivatives of chi and all normal
components, rather than `chi Lie_zeta0 g`.

The [normal-operator construction](holographic_bulk_interior_normal_results_20261015.md)
anchors r/z->1 and X^i->x^i. Its displacement for this metric variation
is therefore

```
delta r = v^z-z rho,
delta X^i = v^i-epsilon^i+(z^2/2)partial_i rho
          = v^i-zeta0^i.                                   (10)
```

This follows directly by inserting
`Hzz=2 z chi' rho`, `Hzi=chi' zeta0^i` in the anchoring integrals.
It is not delta r=v^z, delta X=v^i: that latter assertion required a
boundary-trivial vector. For raw uncut PBH, both displacements in (10)
vanish, as they must when the normal metric components vanish.

Equation (8) can now be written without radial moment shorthand:

```
C_b,- = sqrt(2) N integral_{y<0} dy dx integral_0^R dr f_b w'(r)
 [ zeta0^r(partial_r psi_b+psi_b/(2r))
                                      +zeta0^i partial_i psi_b ]. (11)
```

This identifies the boundary obstruction to a proper-gauge cancellation.
At fixed f_b,w,cap and reference, the joint metric-plus-scalar pullback
of O_w retains the action of zeta0. Indeed the metric variation uses
v-zeta0 from (10), whereas the scalar pullback uses v; their difference
is `-N integral f_b w' zeta0^a partial_a phi/sqrt(r)`.
Its diagonal scalar contraction is precisely minus (11). There is no
new preparation vertex and no assumption that f_b is pointlike.

Because the leading g0 is unchanged, the declared fixed-g0 heat/cap data
and c-number reference are not additionally varied in this calculation.
Actively transporting those data or changing the reference would define
a different Ward variation that needs its own terms. The fixed radial
weight and its geodesic measure are already included through (10).

Two admissible chi profiles with the same boundary values have the same
C, but generally different J. Their **half-space** overlaps consequently
satisfy `Delta I_- = Delta J` and `Delta I_+ = -Delta J` on the respective
bank. Full-plane profile independence cannot remove these initial-face
differences.

## 5. Normalized modes, Euclidean banks, and a sufficient domain

Use the canonically normalized free-sector representative in
[boundary-mode completion](holographic_bulk_boundary_mode_completion_20261024.md),
with the current orientation fixed in its
[separate correction](holographic_bulk_boundary_mode_current_correction_20261024.md).
The full-slice norm does not license dropping the wedge RT charge.

For E=|k|>0, eta=sign(k), define the positive-frequency scalar mode and
its PBH profile by

```
u_L(k)=exp(-iEt+ikx)/sqrt(2E),
F_L(k)=-2i sqrt(kappa) u_L(k)/E,
chi(s)=exp(-s)(1+s+s^2/2),      s=Ez.
```

The Lorentzian vector for a profile of u=t-eta x is
`(v^t,v^z,v^x)=chi(F/2+z^2 F''/4,z F'/2,-eta(F/2-z^2 F''/4))`.
The coordinate continuation is y=i t, so `t=-i y` and

```
v_E^y=i v_L^t,    v_E^{z,x}=v_L^{z,x},
h_E,yy=-h_L,tt,   h_E,yi=-i h_L,ti.                        (12)
```

Let q=+1 label that positive-frequency mode, and q=-1 its **Lorentzian
complex conjugate with the same k label**. Put
`a_E=sqrt(kappa)/(E sqrt(2E))`. Both continued vectors are explicitly

```
(v_q^y,v_q^z,v_q^x)
 = a_E chi(Ez) exp(-q E y+i q k x)
             (q[1-(Ez)^2/2], -Ez, i q eta[1+(Ez)^2/2]).     (13)

rho_q=-a_E E exp(-q E y+i q k x),
epsilon_q^y=q a_E exp(-q E y+i q k x),
epsilon_q^x=i q eta a_E exp(-q E y+i q k x).                 (14)
```

These satisfy `partial_i epsilon_q^i=2 rho_q` and the conformal Killing
equation. Formula (13) also fixes the vector phases at the initial slice;
the temporal component has an extra reflection sign. In particular,
Euclidean conjugation alone is not the operation converting the two banks.

| Mode used at source point | Continued exponential | Decaying source bank |
| --- | --- | --- |
| positive frequency, q=+1 | exp(-E y+ikx) | y>0 |
| Lorentzian conjugate, q=-1 | exp(+E y-ikx) | y<0 |

For the free ordered mode kernel with observation on the initial slice,
the lower source coefficient pairs with the positive-frequency
observation mode, and the upper source coefficient with its conjugate.
The associated half-vertex coefficients are

```
I_b,-(k)=J_b[v_-(k)]-C_b,-[v_-(k)],
I_b,+(k)=-J_b[v_+(k)]-C_b,+[v_+(k)].                        (15)
```

For a ket the last term in the second line is zero. This is the bank
assignment of this free Poincare mode kernel, not a construction of the
entire interacting metric inverse or the original modular cut.

Reflection is a useful sign control. For R:(y,z,x)->(-y,z,x),
`v_-(y,z,x)=R_* conjugate(v_+(-y,z,x))`. A reflected source then obeys
`J_bra[v_+]=-conjugate(J_ket[v_-])` and
`C_bra,+[v_+]=conjugate(C_ket,-[v_-])`. Equation (15) consequently gives
`I_bra,+=conjugate(I_ket,-)`, with the stated paired k labels.

Initially take smooth momentum packets supported in
`0<E0<=|k|<=E1<infinity`, separately smooth on each chirality. On the
correct bank, vectors and any finitely many needed derivatives have
exponential decay in |y| and z, with polynomial factors; their spatial
Fourier packets have the requisite decay in x. The source estimates and
the finite cap gap therefore justify the Stokes exhaustion, all moment
integrations in (8), and the finite initial trace (6). Individual nonzero
k coefficients can equivalently be paired with the integrable source;
the plane modes are not themselves finite-norm states.

On the opposite bank the exponential grows. The source is not confined
to f_b's support: its **bulk** stress has propagated algebraic tails.
The Gaussian decay of f_b thus does not justify integrating a growing
mode against the full K_b. No wrong-bank integral or global one-mode
conserved pairing is substituted for (15).

The cutoff is chi(|k|z), not the earlier Euclidean
chi(sqrt(k^2+omega_E^2)z). Continuing the latter to the massless shell
would erase its radial damping. The fixed spatial-momentum multiplier
in (13) is continued in time as a mode; the two gauges' current and
source conversion remain separate obligations.

## 6. Actual-source coefficient bound without a numerical substitute

There is a stronger useful qualification for the **complete metric
overlap**, even though the vector terms can be infrared singular.
For n=0 and n=3 define

```
A_b,n = sum_ab integral_0^infinity dz z
                       ||partial_x^n K_b,ab(z,.)||_L1(R2). (16)
```

Both are finite for the original fixed regulators. Near zero,
Kzz=O(1), Kzi=O(z), Kij=O(z) in these slice norms. At large z the
preparation vanishes and the bulk component L1 norms are O(z^-3),
with at least as much decay after x derivatives. Gaussian smoothing
supplies the three x derivatives. These are the same source endpoint
arguments used in the radial boundary review, now with the integrable
weight z. They do not require an infinitely differentiable radial cutoff.
More explicitly, products of scalar-leg derivatives are L1 by
Cauchy--Schwarz: near zero their largest covariant stress term is O(z),
and at infinity `||partial L||_2=O(z^-3/2)` and
`||L||_2=O(z^-1/2)` give O(z^-3), including the mass term z^-2 L^2.
Distributing three x derivatives between the two legs preserves these
bounds. The preparation has its explicit f_b factor and finite upper
radial support, giving the O(1) lower bound already stated.

All six continued metric mode components have the form

```
h_q,ab(k;z,y,x)=sqrt(kappa/2) E^(3/2)
                 m_q,ab(Ez,eta) exp(-q E y+i q kx),         (17)
```

where the finitely many polynomial-times-exp(-Ez) functions m are
uniformly bounded on Ez>=0. The invariant source pairing is
`integral dz dy dx z K_ab h_ab`, including both copies of mixed indices.
On the correct bank the time exponential is bounded by one. Applying
(16) directly, or integrating by parts n times in x, gives

```
|I_b,±(k)| <= C0 A_b,0 E^(3/2),
|I_b,±(k)| <= C3 A_b,3 E^(-3/2).                            (18)
```

The constants contain the fixed normalization and bounded m functions.
Combining the two bounds,

```
I_b,± = O(E^(3/2)) as E->0,
I_b,± = O(E^(-3/2)) as E->infinity,
integral dk/(2pi) |I_b,±(k)|^2 < infinity.                  (19)
```

This is a source-specific, fixed-regulator free-mode projection result.
It is not inferred from finiteness of a metric kernel at two positive
radial points. Compact center sets and finite source measures preserve
the bound with the original source integration.

The vectors in (13) contain E^(-3/2), and their boundary rho contains
E^(-1/2). Therefore J and C in (15) can have larger infrared pieces
which must cancel in their complete combination. Equations (18)-(19)
justify defining the coefficient and its packet closure through the
metric overlap; they do not justify taking unqualified separate
infrared limits of J and C. For the ket upper bank, C=0, so the identity
itself forces the corresponding cancellations within J. No individual
boundary piece is silently discarded.

## 7. Relation to the requested modular calculation

The [previous contact-placement review](holographic_bulk_contact_placement_review_20261024.md)
gives the essential geometry:

```
tau_R=arg[a^2-x^2-y^2-z^2+2 i a y].
```

The plane y=0 includes both the right-wedge initial cut at angle0 and
its complement at angle pi, joined at the RT locus. Thus J in (4) is
an integral over the **full Poincare initial slice**. Restricting it to
the disk x^2+z^2<a^2 loses its complementary part and introduces an
inner-face obligation. The two half-planes correspond to the two
Euclidean angular halves, not to the regular versus excess split of
section4.3 in the [archived primary paper](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt).
They are not an E/L split either.

At alpha>1 the geometry and its excess region require their own
continuation, or an equivalent complete SK action prescription. The
full geodesic/radial/heat/cap source must be transported. The source's
finite radial extent and spatial Gaussian do not make it a pointlike
boundary primary. The modular vector, the cutoff commutator with that
vector, and the actual RT current are outside this sidecar's task.

Equations (1),(6),(8),(13),(15) now specify two admissible Poincare-bank
overlaps with their complete initial and conformal faces. Equation (19)
qualifies their free-mode source projection. The radial constraint,
derivative-ordering contacts, gauge conversion, source metric variation
counted once, and sourced volume/RT current must still be combined in
the selected mean E/L comparison. No full E/L residual, entropy
coefficient, state matching, novelty or complete reconstruction is claimed.

## Verification and review status

An exact read-only SymPy calculation independently formed `Lie_v g` from
(13) in the Euclidean metric for all four q=±1, eta=±1 choices. Every
component agreed exactly with the tensor Wick rotation of the accepted
six-component normalized Lorentzian mode. The command exited0 and wrote
no artifact. This checks signs, normalization and all normal components;
it is not a numerical source integration or physical completeness test.

The half-space signs follow directly from (3) and the displayed outward
normals. The preparation boundary functional uses the already accepted
original tensor, with K=-T. This independent derivation is complete;
the parent's separate candidate bank dictionary/protocol, when supplied,
still needs equation-by-equation comparison rather than presumed approval.

All ten actual Markdown links resolve locally. Input SHA256 values at
this independent review are:

```
boundary_mode_completion_20261024.md
c2e203bcab0ac1189681f52af2f2c935fa460e576e4deab07fa7624bae2c28be
source_vertex_review_20261024.md
dfebd02b870ecf93adecaa7bbadae43897b89cc97b1013c47f1d91cde6c13691
radial_boundary_review_20261024.md
ce9722e745c06c93fd5485b73cc13c972bf358f7b46fb436e67d3679ba837388
contact_placement_review_20261024.md
7950f7419c06cae13aa41287f444a3fbc6221a63cfc3404a89ee925f1c49e524
```

## 8. Completed challenge of the parent's equations (1)-(9)

2026-10-25 supplement. The [parent argument](holographic_bulk_halfcap_source_argument_20261025.md)
now exists and has been read in full. This completes the comparison that
was pending at the independent-draft stage above. **Accept equations
(1)-(9) for their stated original-source, fixed-regulator Poincare
diagnostic, with the numerical qualifications below.** No sign,
normalization, Fourier-convolution or mathematical tail-bound correction
is needed. This is not approval of a full modular or physical inverse
identification.

### 8.1 Bank/vector dictionary and Ward terms

The parent's beta is this review's bank q. The parent's eta labels the
**actual Euclidean spatial Fourier sign on either bank**; this review's
eta in (13) labels the positive-frequency member of a conjugate pair.
Their relation is

```
q_review=beta_parent,
eta_review=beta_parent eta_parent.
```

Substitution in (13) gives exactly parent (1): in particular the x
component is `i eta_parent A_E(1+(Ez)^2/2) chi F`, with no extra beta.
Adding beta to this component while retaining the parent's exponential
would be an error. The z component is negative on both banks, and the y
component has beta. The normalization is
`A_E=sqrt(kappa)/(E sqrt(2E))`, with no further root-two or half-vertex
factor. Thus the four exact Wick/Lie checks above cover the parent's
vector after this relabeling.

For the parent's J_beta, which already includes the outward time-face
orientation, the dictionary is

```
J_parent,beta = -beta J_review[v_beta],
B_parent,beta = -C_review,beta,
V_parent,beta = J_parent,beta+B_parent,beta.
```

This accepts parent (2)-(4), including the signs of the preparation
boundary limits. Both root and symmetric-index factors are fixed by
the previously reviewed Kfull=-T_bb. The ket upper bank has B=0; the
reflected bra lower bank has B=0. Neither statement sets the corresponding
initial face to zero.

When reconstructing a mode kernel, its paired labels must still match:
a positive-frequency observation momentum k pairs with the **lower-bank
source momentum -k**, whereas its conjugate observation pairs with the
upper-bank source momentum k. Parent (1) correctly cautions about this.
The source diagnostic with q_x=+E is not itself that complete mode sum.

### 8.2 Initial surface, Fourier normalization and reflection

Inserting parent (1) into its oriented time face gives exactly (5),

```
A_E chi exp(i eta E x) [
 beta E K_yz - i beta eta(1+(Ez)^2/2) K_yx/z
                         -(1-(Ez)^2/2) K_yy/z ].
```

There is no extra factor z or normal-lapse factor to add to this
coordinate-density expression.

For parent (6), the accepted scalar mode coefficients give
`N sqrt(2/pi)/2=1`. The x Fourier inversion retains dp/(2pi), while
the displayed nu integral has no additional 2pi. The ket y derivative
is negative because the observation lies above its negative Euclidean
preparation: its time factor is exp[-E_pnu(y-y_source)]. In particular,

```
Z_p = F_p/(2z) + sqrt(z) exp(-ell^2 p^2/2)
       integral_0^infinity dnu [nu^2 wc(nu)/E_pnu]
                                   A_by(E_pnu) cos(nu z).
```

Dropping F_p/(2z) would change both the stress and its lower endpoint.
The parent defines Z as the full derivative and the implementation
below retains this term.

For the parent's spatial momentum q_x=eta E, integrating the full x line
sets `p'=-q_x-p`. The translation factors are

```
exp[-i(p+p') bx]=exp(i q_x bx).
```

The yy stress is
`sqrt(2)/2 [(L_y)^2-(L_z)^2-(L_x)^2-m^2 L^2/z^2]`.
Consequently the Fourier x-gradient term has **+p p'**, and the fixed
minimal mass contributes **+3/4**. Together with K_yz=sqrt(2)L_y L_z
and K_yx=sqrt(2)L_y L_x, this proves all three convolutions in parent (7).
They are bilinear products, not Hermitian absolute squares. Symmetrizing
under p<->p' adds no Wick multiplicity.

At finite momentum cutoff the natural symmetric variable is
`l=p+q_x/2`, so p<->p' is l->-l. Symmetrization on an unshifted interval
[-P,P] in p would not preserve that interval when q_x is nonzero. The
parent's frozen implementation uses the correct centered l interval.

Reflection of a fixed original label changes L_y's sign and leaves
L,L_z unchanged at y=0. Thus K_yz,K_yx reverse sign and K_yy does not,
giving exactly

```
J_beta,eta,reflected(b)=J_-beta,eta,ket(b)
```

at the same spatial phase. For the real original Gaussian in x, F_p,Y_p,
Z_p are real and even in p. The yz and yy convolutions are real/even in
q_x; yx is imaginary/odd. Hence removing exp(i q_x bx) leaves a real
coefficient, and opposite chirality gives the complex conjugate.
These are useful structural checks. Labels47 and83 are distinct centers;
one must not impose the same-label reflection identity between ket47
and reflected-bra83 themselves.

The lower radial endpoint in (5) is regular, despite the displayed 1/z
and 1/z^2 factors. If `L_b=z^(3/2) a_b(x)+o(z^(3/2))` on the initial
slice, its integrand tends to

```
A_E exp(i eta E x) (3 sqrt(2)/4) a_b(x)^2.
```

In Fourier language this has the convolution of the two a_p coefficients
and the same translation phase as above. The leading endpoint is
independent of beta. This is an analytic endpoint control, not a new
numerically evaluated datum.

### 8.3 Derivation of all constants in the radial-tail bound

The [original image-kernel realization](../scripts/holographic_bulk_scalar_realtime.py)
and the accepted scalar spectral construction fix, at Euclidean y=0,

```
psi_b(z,x,0) = N/(4pi) integral dX dy' f_b(X,y')
                   integral_0^R dr tau(r)
 [((z-r)^2+d2)^(-1/2)-((z+r)^2+d2)^(-1/2)],
d2=(x-X)^2+y'^2,    tau=-w'>=0,
integral_0^R r tau(r)dr=1,    L_b=sqrt(z) psi_b.
```

These statements use the exact normalized original radial measure, and
the actual nonnegative cap source of mass m_b<=1. They do not require
the cap to have compact support at large negative y. For z>R put a=z-R
and alpha=N/(2pi)=1/sqrt(2pi). The image difference equals

```
integral_-r^r du (z+u)/[(z+u)^2+d2]^(3/2).
```

It is bounded by `2r(z+R)/(a^2+d2)^(3/2)`. Its z derivative is bounded
in absolute value by `4r/(a^2+d2)^(3/2)`, since
`|d2-2(z+u)^2| <= 2[d2+(z+u)^2]`. Each tangential derivative is bounded
by `6r(z+R)/(a^2+d2)^2`, using one numerator distance bounded by the
square root of the denominator. Let `mu(X)=integral dy' f_b(X,y')`.
Dropping y'^2 from these denominators yields the pointwise convolutions

```
|L|   <= alpha sqrt(z)(z+R) (mu*g3)(x),
|L_z| <= alpha (5z+R)/(2sqrt(z)) (mu*g3)(x),
|L_x|,|L_y| <= 3alpha sqrt(z)(z+R) (mu*g4)(x),
g3(x)=(a^2+x^2)^(-3/2),    g4(x)=(a^2+x^2)^(-2).
```

Young's inequality uses ||mu||_1=m_b. The exact one-dimensional integrals
are

```
||g3||_2^2=3pi/(8a^5),
||g4||_2^2=5pi/(16a^7).
```

Substituting alpha^2=1/(2pi) proves each coefficient in parent (8),
including 3/16, 3/64 and 45/32. The L_z bound includes the derivative
of sqrt(z); its numerator 5z+R is therefore correct. The bounds hold
for **every z>R**, not only z>=2R. They apply equally to the reflected
bra; the derivatives' signs are irrelevant to these norms.

For z>=Z>R, rho=R/z<=r=R/Z and the positive rational functions of rho
in (8) increase with rho. With m_b<=1 this gives

```
||L||_2^2 <= C0/z^2,
||L_z||_2^2 <= Cz/z^4,
||L_x||_2^2,||L_y||_2^2 <= Ct/z^4,
```

with precisely the parent's C0,Cz,Ct. Cauchy--Schwarz then gives

```
||K_yz||_1 <= sqrt(2 Ct Cz)/z^4,
||K_yx||_1 <= sqrt(2) Ct/z^4,
||K_yy||_1 <= (sqrt(2)/2)(2Ct+Cz+3C0/4)/z^4.
```

The absolute translation phase is one and
`|1-(Ez)^2/2|<=1+(Ez)^2/2`. Thus the tail of (5) is bounded by

```
A_E integral_Z^infinity dz exp(-Ez) H(z),
H(z)=P(Ez)[E A1/z^4+B(1+(Ez)^2/2)/z^5].
```

Every term of H has positive coefficient and a strictly negative power
of z: the first group has powers -4,-3,-2 and the second -5 through -1.
Consequently H(z)<=H(Z), proving parent (9) after integrating the
exponential. It is the **entire expanded H**, not P(Ez) alone, which
is decreasing. No asymptotic fit, spatial cutoff or omitted oscillatory
cancellation enters this bound.

For R=.4 and Z=32/E, the two proposed cases use r=1/80 and3/80. Both
satisfy the necessary strict condition Z>R. Evaluating the exact bound
only (no field integrals), its approximate values are

| E | Z | omitted radial bound / sqrt(kappa) |
| --- | --- | --- |
| 1 | 32 | 4.15769938496464e-16 |
| 3 | 32/3 | 8.01563413726861e-15 |

The formula is the analytic bound; displayed rounded decimals are not
outward-rounded enclosures. A numerical enclosure claim should account
for that final arithmetic. The gap to the prospective 1e-10 threshold
is large, but it does not bound any other numerical error.

The normalization condition integral r tau=1 matters. If an implemented
positive radial measure instead has mass nu_r, the squared-norm constants
in (8) and the J tail scale by nu_r^2. A truncated oscillatory nu
quadrature is not automatically a positive radial measure to which this
argument applies. The proven bound concerns the exact original-source
tail; errors in normalization, the retained spectral representation and
its finite-region quadrature remain separate.

## 9. Static implementation and terminal-report challenge

Read in full, without execution: the [frozen protocol](holographic_bulk_halfcap_initial_protocol_20261025.md)
and [implementation](../scripts/holographic_bulk_halfcap_initial.py).
**No blocking implementation defect was found in the requested
equations (5)-(7), reflection, minimal stress, or output eligibility.**
Specifically:

- `p=l-E/2` on symmetric l nodes, `pp=p[::-1]`, and the assertion
  `pp+p+E=0` implement the required pairing. The symmetric Gauss weights
  allow the displayed symmetrizations. Both conjugate factors are
  evaluated on the same quadrature; they are not absolute squares.
- `wl/(2*pi)` is the sole x-convolution measure. `amp` contains the nu
  weights, nu*wc, Gaussian and original cap factor; dividing by the
  spectral energy gives the scalar amplitude in (6). The implementation
  retains both pieces of Z_p and uses `-reflection` for Y_p.
- The yz and yx products have the correct symmetric averages, with p'
  and p in their respective yx terms. The yy stress has minus Z Z',
  plus p p' F F', and plus .75 F F'/z^2. There is no conformal stress
  improvement or additional identical-scalar factor.
- The radial vector factors in (5), both beta signs, chi_E, A_E at
  kappa=1 and the exact phase exp(i E bx) are applied once. All original
  center weights are recorded but not multiplied into an individual
  b,b attachment. The reflected source center flips by while the
  original ket cap factor is reused with the derivative sign reversed.
- The p interval is centered at -E/2, extends over all saved l panels,
  and is a **momentum truncation**, not a periodic x box. Full-x Parseval
  does not by itself bound the remaining l or nu truncation errors.
- The radial-tail function implements parent (9) exactly in floating
  arithmetic. The retained radial integral still needs its own
  quadrature and spectral convergence checks, particularly at large z
  where sin(nu z) oscillates. Its radial-tail bound cannot be reused as
  an error bound for those retained-region oscillatory quadratures.
- The gate's source-free bank selection is ket beta=+1 and reflected
  bra beta=-1, exactly the banks with B=0. On those banks the full
  Poincare half-vertex equals the computed **parent J_beta**. On the
  occupied bank J alone is not V; B remains uncomputed. The frozen
  protocol, report flags and scope text preserve that distinction.

The [terminal report](../data/derived/holographic-bulk-halfcap-initial-v1/report.json)
was inspected read-only. It records all nine prospective gates passing,
eight completed tasks, 23.8608370819 seconds, and492,959 artifact bytes
before the report. The largest saved total coarse/fine difference is
2.5223177191e-10; the largest total refinement-allowance ratio is
.00232200687744. The reported source centers correctly distinguish ket47
from reflected-bra83. No new campaign or source integration was run for
this review.

The stored eligibility flags remain appropriate:
`numerical_error_certified=false`,
`occupied_bank_boundary_term_computed=false`,
`selected_modular_residual_computed=false`,
`full_entropy_computed=false`. Passing the prospective omitted-face
control distinguishes that shortcut at the sampled resolution. It is
not a rigorous global numerical certificate or a selected modular
contribution. The original mathematical bound (19) concerns the complete
bank overlap; the present campaign computes only J on the occupied bank.

Reviewed parent input SHA256 values:

```
halfcap_source_argument_20261025.md
7e63283e33919302db15677af350c474e15b43e22c40cc20b1374e56436f2402
halfcap_initial_protocol_20261025.md
13c4a352d3f345519b670da26e14a90abf697642bb1d44e8ee3bf539338fefd2
scripts/holographic_bulk_halfcap_initial.py
ca9778d34ebdbe44b92ad8aec7ace0c8810de862006d3cedc76d0635332e172c
```

The next physical comparison still needs the original modular region
assignment, source transport, constraint/ordering completion and full
sourced volume-plus-RT current. This supplement supplies the requested
equation, tail and static-script challenge, without changing those
completion requirements.

## 10. Bounded occupied-bank reduction challenge

2026-10-25 appendix. **Accept equations (1)-(3) of the
[occupied-bank reduction](holographic_bulk_occupied_bank_reduction_20261025.md)
as analytic identities for the declared fixed-regulator source.** The
signs, fixed-weight radial scaling, Fourier measure, and complex source
transform shift are correct. No B value, numerical implementation or
new campaign is approved or evaluated by this appendix.

In this appendix C(P) denotes the radial covariance symbol, not the
boundary functional C_b used earlier. Set
`I(P)=integral dr ds tau(r) g_P(r,s) tau(s)`, with tau=-w' fixed.
The exact homogeneity identity is

```
g_P(lambda r,lambda s)=lambda g_(lambda P)(r,s),
(r partial_r+s partial_s)g_P=g_P+P partial_P g_P.
```

Symmetry under r<->s gives
`integral tau(r) r partial_r g_P tau(s)=(I+P I')/2`.
Adding the explicit psi/2 in the definition of U supplies the other
I/2, so

```
U_b(0,p)=-[C(P)+(P/2)C'(P)] fhat_b(p)/N,
V_b(0,p)=-C(P) fhat_b(p)/N,
W_b(0,p)=-D(P) fhat_b(p)/N.
```

The minus signs are from w'=-tau. No derivative of w or its normalization
is taken in this homogeneity calculation. There is also no radial
integration by parts that would license silently setting w(0)=0.
The kernel is continuous across r=s; its first derivative has a jump,
not an additional delta term in the displayed first-derivative identity.
At P=0 the limit follows from g_0=min(r,s). The original Dirichlet
operator conversion retains the full normal covariance, including its
previously fixed contact prescription.

As independent endpoint checks, the spectral representation implies

```
C_U(P)=C(P)+(P/2)C'(P)
      =2pi integral_0^infinity dnu
                       nu^4 wc(nu)^2/(P^2+nu^2)^2,
0<=C_U(P)<=C(P)<=C(0),
C(0)=2pi integral_0^R w(r)^2 dr,
0<=D(P)<=R^2 C(P),                        P>=0.
```

The D inequality uses positivity of the Dirichlet kernel and tau, with
the original r^2 weight bounded by R^2. The limits do not add an
independent zero-momentum oscillator or remove a contact. These are
checks on the exact mathematical symbols, not quadrature certificates.

Substituting all three minus signs into parent half-cap equation (4)
gives precisely the **plus** overall sign in occupied-bank equation (2):

```
B_beta,b=sqrt(2) integral f_b
 [rho C_U f_b-(1/2)grad rho . grad(D f_b)
                                     +epsilon . grad(C f_b)].
```

Extending this occupied-bank integral to the plane is justified by its
**outer** factor f_b, whose support is entirely in that bank. C_U f_b,
C f_b and D f_b need not have the same support. On the empty bank the
outer f_b is zero; one must not replace that zero bank integral by the
full-plane expression.

For the parent's q=eta E and mode exponential
`F=exp(i q x-beta E y)`, the three Fourier multipliers, after extracting
A_E F, are respectively

```
rho C_U:                  -E C_U(P),
-(grad rho.grad D)/2:      (E/2)(-q k-i beta E omega) D(P),
epsilon.grad C:            (-eta k+i beta omega) C(P).
```

This verifies every term of H in parent (3), including both imaginary
beta signs. With fhat(p)=integral exp(-ip.X)f(X), the remaining real-plane
integral is

```
integral dxdy f_b(x,y) exp[i(k+q)x+i omega y-beta E y]
             =fhat_b(-k-q,-omega-i beta E).
```

Thus the parent shift has **minus i beta E**, not plus. The Fourier
multiplier C,D or C_U acts on the unshifted right-hand source at real
(k,omega). There is no evaluation of P=sqrt(k^2+omega^2) at the shifted
complex momentum in this identity, no hidden contour deformation and
no conjugation of one source factor.

For fixed E, multiplying the actual occupied-cap source by exp(-beta E y)
preserves its Schwartz class and has the decaying bank sign. Both its
Fourier transform and fhat_b therefore decay sufficiently fast; the
bounded-symbol estimates above make (3) an absolutely convergent
two-dimensional Fourier integral. The cap is always evaluated on real y.
Completing the Gaussian square gives exactly the parent's shifted mean
`by+s ell^2` and prefactor `exp(s by+s^2 ell^2/2)`, s=-beta E, while the
cap mask and its endpoints remain fixed. The x-translation factors
multiply to exp(i q bx), as in J. None of these steps replaces the
regulated insertion by a point primary.

This completes the requested narrow analytic challenge. Subsequent
numerics still need their own error qualification, and V=J+B remains
a Poincare-bank coefficient until the physical modular construction is
established. Reviewed parent SHA256:

```
8890db5452ba421f54d054b5aa5686fe8c60600322fdff1f2c31d35ba2c997c8
docs/holographic_bulk_occupied_bank_reduction_20261025.md
```

### Final endpoint addendum and remaining limits

2026-10-25. The parent's subsequently added absolute-convergence section
was read and is **accepted independently**, including its explicit bound

```
|H_beta,eta| <= C(0)[E+(1+E^2 R^2/2)(|k|+|omega|)].
```

Indeed, |q|=E, C_U<=C(0), D<=R^2 C(0), and the triangle inequality
applied to the three terms in H give respectively
`E C(0)`, `(E^2 R^2/2)(|k|+|omega|) C(0)`, and
`(|k|+|omega|) C(0)`. The two original/weighted Schwartz transforms then
give absolute convergence at every fixed E>0. This also covers P=0 by
the finite symbol limits already checked above. No complex contour
deformation or analyticity assumption about the cap mask is needed.

The current accepted parent version has SHA256

```
a98c57b9afda5a80d07cf1a69722ce91cfe2b09294d8b206302e17baf70f978f
docs/holographic_bulk_occupied_bank_reduction_20261025.md
```

The preceding 8890db... hash identifies the earlier version of the same
equations. Its unreviewed/outstanding wording is superseded **only for
the analytic identities and endpoint argument explicitly accepted here**.
The exact remaining limits of this completed sidecar are:

1. The occupied-bank B formula has not been numerically implemented or
   evaluated here. Thus no occupied-bank numerical V=J+B or cancellation
   accuracy is established. The initial-face campaign supplies sampled
   J values; V=J is qualified only on the banks with exactly zero B.
2. Absolute convergence is not a quantified momentum/spectral-cutoff,
   quadrature or floating-point error bound. The reviewed analytic
   radial tail bounds only the omitted exact z tail. The nine passing
   campaign gates remain refinement/resource diagnostics, not a global
   numerical certificate.
3. The endpoint proof is at fixed positive preparation regulators and
   fixed E>0. It does not prove regulator removal, uniform small/large-E
   estimates for B separately, or interchange of its integral with a
   modular/horizon limit. The earlier L2 coefficient bound applies to
   the **complete** free Poincare-bank overlap, with its required J/B
   cancellation, not to separate boundary-vector pieces or an arbitrary
   modular-generator domain.
4. Poincare-bank formulas have not been assigned to the original
   regular/excess contour. The physical constrained metric/source
   continuation, gauge/window and ordering contacts, transported finite
   source, RT charge and sourced stress-volume current still have to
   enter the actual selected mean E/L residual. No full entropy,
   complete matter contribution or reconstruction result follows from
   this review.

All requested analytic, tail and static-implementation challenges are
now finished within the assigned scope. No further calculation or
campaign was started, and only this owned review was changed.
