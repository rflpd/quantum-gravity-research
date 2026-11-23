# Crossed L/L contour result — 2026-10-24

For the same global contour as the [E/L result](holographic_bulk_EL_branch_result_20261024.md), the separated crossed L/L sum at `0<t_X<t_Y<s` is

```text
A_cross,LL = 2 [G_av C_X + G_C A_X] C_Y,

C_V = S_V(u_V,c_V),       A_V = S_V(u_V,a_V),
u_V = <O_b phi_V> (cap ordered),
c_V = i(<phi_V O_c> - <O_c phi_V>),
a_V = (<phi_V O_c> + <O_c phi_V>)/2,
G_av = (G^> + G^<)/2,     G_C = i(G^> - G^<),
G^>_{ab;cd}(X,Y)=<h_ab(X) h_cd(Y)>,
G^<_{ab;cd}(X,Y)=<h_cd(Y) h_ab(X)>.
```

Here scalar symbols include their first derivative jets, `O_c=O(c_s)`, and products mean the tensor contraction `S_X^{ab} G_{ab;cd} S_Y^{cd}`. The coefficient **2** includes both labelled vertex domains mapped into the ordered domain, both canonical half-vertices, and the two normalized Q insertions. On just one half of the original labelled square, while retaining `1/2!`, the coefficient is **1**. These alternatives must not be combined.

This is a contour identity for the separated crossed graph, conditional only on the existence of its stated separated boundary values. It retains a gravity average and a gravity commutator. It neither evaluates a physical AdS gravitational covariance nor establishes that its contraction is nonzero. All finite-regulator differences, including cap spectators and distinct gravity gaps, are displayed below before taking this limit. The calculation uses local inputs only; it does not address the parent's radial tails.

**Normalization inherited without alteration.** The entire E/L document, including its normalization and preservation addendum, was read. Use unit-radius AdS3, one real minimally coupled canonical scalar with `m^2=-3/4`, standard quantization `Delta=3/2`, and

```text
O = sqrt(2pi) lim_(r->infinity) r^(3/2) phi,
Q = :O^2:/sqrt(2),
S_ab(u,v) = (u_a v_b + u_b v_a)/2
            - g_ab (g^mn u_m v_n + m^2 u v)/2,
T_ab = :S_ab(phi,phi):.
```

The free reference is the vacuum, thermal with inverse modular temperature `2pi` in the wedge. All products are complex bilinear; the Euclidean leg is not conjugated. Normal ordering and normalized source differentiation remove same-vertex/vacuum-disconnected contractions, not the interacting graph's contact renormalization. The two minus signs from action sources `+a Q(b)+bpar Q(c)` multiply to plus; this mixed source derivative has no additional Taylor half.

For labelled stress vertices, the split-leg topology is

```text
M_cross = 8 S_X(B_b,B_c) S_Y(B_b,B_c).
```

The check independently enumerates all 105 perfect matchings of eight labelled scalar fields and finds 16 crossed pairings. The two `1/sqrt(2)` source factors divide these by two, giving 8. No flavor limit, external-label interchange, or extra reflection factor is used. Canonical metric variation gives `delta S_L=+int h:T/2`, hence `+i/2` on the forward branch and `-i/2` on the backward branch. As in E/L, these are correlator/source coefficients before the separate relative-entropy sign and modular measure of (4.13).

**Four orderings, before any factorization.** Traverse forward from 0 to s, insert `Q_c` at the turn, traverse backward to 0, and close with the Euclidean cap containing `Q_b`. Contour-later operators stand to the left. Write `V_X=h_X:T_X` and `V_Y=h_Y:T_Y`, without the half inside V. Each graviton and both scalar fields at a vertex occupy the same contour point. For the strict real-time ordering in question:

| X branch, Y branch | Full ordered string | X–c bank | Y–c bank | Gravity bank at (X,Y) | Product of half-vertices |
| --- | --- | --- | --- | --- | --- |
| `++` | `Q_b Q_c V_Y V_X` | `<` | `<` | `G^<` | `-1/4` |
| `+-` | `Q_b V_Y Q_c V_X` | `<` | `>` | `G^<` | `+1/4` |
| `-+` | `Q_b V_X Q_c V_Y` | `>` | `<` | `G^>` | `+1/4` |
| `--` | `Q_b V_X V_Y Q_c` | `>` | `>` | `G^>` | `-1/4` |

In every row the b lines are ordered `<O_b phi_X>` and `<O_b phi_Y>`. Their regulated values need not be identical across branches. The gravity column specifies boundary-value order, not equality of its finite imaginary separations. In particular, the `++` and `+-` gravity lines approach the same lesser bank through different gaps; similarly `-+` and `--` approach the greater bank. No independent ordering is assigned to any one line.

Keep the finite notation

```text
P_X^+ = S_X(u_X^+,v_X^+),    P_X^- = S_X(u_X^-,v_X^-),
P_Y^+ = S_Y(u_Y^+,v_Y^+),    P_Y^- = S_Y(u_Y^-,v_Y^-).
```

The plus/minus superscript is a branch, so `v^+` tends to the lesser c bank and `v^-` to the greater c bank. With the ordered-domain normalization, the four separate contributions are exactly

```text
A_++ = -2 G_++ P_X^+ P_Y^+,
A_+- = +2 G_+- P_X^+ P_Y^-,
A_-+ = +2 G_-+ P_X^- P_Y^+,
A_-- = -2 G_-- P_X^- P_Y^-.
```

This unfactored expression is the starting point of every numerical check, including the finite spectators and all four gravity values.

**Why the ordered coefficient is 2.** Start with the full labelled square `0<t_X,t_Y<s` and the expansion `1/2!`. At each branch assignment the crossed prefactor is

```text
(1/2!) * 8 * [(+/- i)/2] * [(+/- i)/2] = +/- 1.
```

The two halves `t_X<t_Y` and `t_Y<t_X` are related by exchanging the integration labels, both stress index pairs, and the arguments/order of the contour covariance. The crossed scalar attachments are symmetric under this exchange. With this same exchange applied to the regulator, the full square is twice its ordered half; this cancels `1/2!`. Thus the ordered coefficients are `(-2,+2,+2,-2)`. Equivalently use the full square with coefficients `(-1,+1,+1,-1)`, without a second factor of two.

The result to integrate in the first convention is `int_0^s dt_Y int_0^{t_Y} dt_X`, together with both spatial invariant measures. The strict diagonal has been excluded in making this argument: distributions supported on equal times and derivative-ordering contacts require their own regulated treatment. This symmetry calculation creates no extra `b<->c` symmetry, since those insertions are on different parts of the contour.

**Exact finite-bank identity and its remainder.** This paragraph does not identify any two finite spectator or gravity values. Define

```text
L = (G_++ + G_+-)/2,        H = (G_-+ + G_--)/2,
delta_L = (G_+- - G_++)/2,  delta_H = (G_-+ - G_--)/2,
G_av,eps = (H+L)/2,         G_C,eps = i(H-L),
Pbar_V = (P_V^- + P_V^+)/2, C_PV = i(P_V^- - P_V^+).
```

Direct addition of the four rows gives

```text
A_four,eps
 = 2 [G_av,eps C_PX + G_C,eps Pbar_X] C_PY + R_eps,
R_eps = 4 [delta_L P_X^+ + delta_H P_X^-] Pbar_Y.
```

This follows first as
`2(L P_X^+ - H P_X^-)(P_Y^- - P_Y^+) + R_eps`; the two differences each contribute `1/i`, fixing the final plus sign. The calculation is componentwise, with each gravity tensor in its original contraction position.

The stress differences themselves retain both scalar bank changes. For either vertex put

```text
ubar=(u^-+u^+)/2, Cu=i(u^--u^+),
vbar=(v^-+v^+)/2, Cv=i(v^--v^+).

C_P = S(ubar,Cv) + S(Cu,vbar),
Pbar = S(ubar,vbar) - (1/4) S(Cu,Cv).
```

These are exact identities of jets at a common finite regulator. In particular, the last term in `Pbar` is required before identifying the b spectators. There is no assumption that `Cu=0` at finite epsilon.

One consistent global regulator uses the real parts of the Euclidean-time coordinate `tau=i t`:

```text
X+ : -3epsilon,   Y+ : -2epsilon,   c : 0,
Y- : +2epsilon,   X- : +3epsilon,   b : pi/2.
```

The X–Y gaps in the four rows are `(-epsilon,-5epsilon,+5epsilon,+epsilon)`. The script keeps exactly these gaps; it does not assign a common gravity value merely because two rows have the same limiting order. The observation-first greater c bank is `t-i epsilon`, or positive real part of tau, consistently with the E/L sign convention.

Only in a separated region with smooth cap-to-fold b jets and well-defined bounded gravity boundary values may we take

```text
Cu_X,Cu_Y -> 0,  ubar_V -> u_V,
delta_L,delta_H -> 0,  L -> G^<, H -> G^>,
C_PV -> C_V,     Pbar_V -> A_V,    R_eps -> 0.
```

This yields the formula at the start. A surviving cut, pinch, equal-time term, or regulator contact invalidates that simplification; the full regulated expression must then be retained. The numerical gravity gaps below are synthetic algebraic controls, not a verification of these analytic properties for the prepared inverse.

The other strict time ordering of this symmetric graph follows by exchanging X and Y, rather than adding another copy of the coefficient 2. In terms of `G_C(X,Y)` with its original index order, the exchanged ordered expression is

```text
2 [G_av C_Y - G_C A_Y] C_X,       t_Y<t_X,
```

where contractions are transposed as well: `G_C(Y,X)=-G_C(X,Y)^T`. This exchange statement does not process the equal-time diagonal, cap/fold joins, or E/E sector.

**Nested commutator and the actual unitarity control.** Before Wick decomposition, the fourfold sum with the ordered half-vertices is

```text
-(1/4) <Q_b [V_X,[V_Y,Q_c]]>.
```

Expanding this nested commutator reproduces all four strings and their signs. It is not the product `[V_X,Q_c][V_Y,Q_c]`; that product even contains the turn insertion twice. For the crossed contractions, the inner commutator selects the Y c-line difference; the outer commutator acts on both the X c line and the graviton line. These two actions give `G_av C_X C_Y` and `G_C A_X C_Y` with the normalization above.

A valid no-insertion/unitarity control replaces the *entire turn operator* by the identity. Then `[V_Y,1]=0`, so the full fourfold sum is zero, independently of Q_b, the reference density matrix, and the interactions' mutual commutator. This is the coefficient-level form of `U^dagger 1 U=1` with identical forward/backward Hamiltonians. It does not require every term in a correlator with a nontrivial turn insertion to cancel. A removal of Q_c also removes the split-leg scalar attachment topology itself; retaining its four c legs while declaring `Q_c=1` would not be this control.

The check verifies this without relying on Wick factorization. Take two-dimensional Hermitian matrices

```text
V_X=sigma_x, V_Y=sigma_z, Q_b=sigma_z+sigma_y, rho=I/2.
Q_c=sigma_x: four weighted terms = (1/4,1/4,1/4,1/4), sum=1.
Q_c=I:      four weighted terms = (-i/4,+i/4,-i/4,+i/4), sum=0.
```

In both cases the independently evaluated nested commutator agrees exactly. These are finite operator algebra controls, not a gravitational covariance or a model of the original prepared state.

There is also a valid selected-topology cancellation with Q_c present: if the *latest vertex's* c jets have equal boundary values, then `C_Y=0` and the separated fourfold sum vanishes, even when `G^> != G^<` and `C_X != 0`. The script exhibits this with Y spacelike to c_s. This is the appropriate latest-vertex cancellation. It does not force a cancellation when Y has a causal c leg.

**Concrete controls that discriminate the shortcuts.** Use the actual free scalar kernel and derivatives

```text
B=N D^(-3/2), N=1/sqrt(2pi),
D=2[r cosh(chi-chi_source)-sqrt(r^2-1) cos(tau-tau_source)],
partial_t=i partial_tau,
r_X=r_Y=5/3, t_X=log 2, t_Y=log 4, s=log 16,
b=(tau_b=pi/2,chi_b=0), original c=(tau_2=3pi/2,chi_c=0),
c_s=(t=s,chi=0), chi_Y=0.
```

These are the same nonzero reflected original-source labels checked in E/L. The original `tau_2` stays in `1/[4 sinh^2((s+i tau_2)/2)]`; it is not inserted again as an imaginary shift of c_s. No source smearing, cap preparation regulator, or modular integration is performed here.

For the algebraic gravity multiplier choose the two pairs

```text
pair I:  (G^>,G^<)=(2+i,2-i),   G_av=2, G_C=-2,
pair II: (G^>,G^<)=(2+3i,2-3i), G_av=2, G_C=-6.
```

**These pairs are synthetic coefficients only. They are not a physical AdS gravity covariance.** They are not asserted to solve the Einstein equations, obey KMS/constraints, or define a positive bilinear form. The following numbers weight the covariant `(tr;tr)` scalar tensor component by that synthetic multiplier; they are not contracted physical observables.

1. With `chi_X=0`, `D_Xc=-15/2`, `D_Yc=-7/3`. Both c legs are timelike. The half-integer scalar has `v^>=-v^<`, so `a_X=0` in this open region. Both pairs give

   ```text
   A_(tr;tr) = -3.13934310275430e-5 - 2.02480934610763e-5 i.
   ```

   This is the `2 G_av C_X C_Y` term alone. Even the equal synthetic pair `G^>=G^<=2`, for which `G_C=0`, gives this same nonzero value. Thus replacing the difference of the product by a product of its differences is already falsified. More precisely,

   ```text
   i(G^> P_X^> - G^< P_X^<) = G_av C_PX + G_C Pbar_X,
   ```

   not `G_C C_PX`. The latter shortcut would give `2 G_C C_X C_Y`, which vanishes for the equal pair. A genuine product of the two *scalar* causal stresses does occur as one term of the correct answer; it is its use as the whole answer that needs qualification.

2. With `chi_X=log 8`, keep everything else fixed. Now `D_Xc=65/24>0`, `D_Yc=-7/3`, and `D_Xb=325/24-2i`. Thus `C_X=0` while `A_X` and `C_Y` are nonzero. The two pairs give

   ```text
   pair I:  A_(tr;tr) = -2.44863215657414e-5 + 3.11702248005841e-5 i,
   pair II: A_(tr;tr) = -7.34589646972241e-5 + 9.35106744017524e-5 i.
   ```

   Their ratio is 3, despite the same `G_av`. Factoring a supposed common G out of the four rows gives zero here, so it loses a finite algebraic term. This example isolates `2 G_C A_X C_Y`. It is deliberately **not** a physical nonzero-gravity witness: the bulk invariant is `Z_XY=145/16>1`, so X and Y are spacelike. A microcausal graviton commutator would vanish there. The synthetic nonzero G_C tests the branch polynomial, not that microcausality property or the constrained AdS inverse. No conclusion about a surviving physical contraction is drawn from this pair.

3. With `chi_X=0` and `s=log 5`, `D_Xc=-8/15` while `D_Yc=3/5`. The earlier c leg is timelike and the latest is spacelike. For pair I the four component terms cancel pairwise: `A_++=-A_+-`, `A_-+=-A_--`, and the full rank-four array is exactly zero at the separated limit. At finite epsilon it need not be zero. This tests the appropriate causal cancellation without erasing the earlier leg or identifying the gravity banks.

The two numerator structures are therefore algebraically independent. The first timelike witness alone would have missed the gravity-commutator term because its scalar average vanishes. Conversely, the second control cannot prove a physical nonzero gravity-commutator contribution. Neither limitation licenses dropping a bank in the general contour identity.

The distinction from the selected mean attachment is also explicit. If both b legs attach at the earlier X and both c legs at Y, its coefficient before the vertices is 2, not 8, and its X stress has no c-bank change. The same four-row calculation gives

```text
A_mean,bX_cY,LL = (1/2) S_X(u_X,u_X) G_C i Disc S_Y(v_Y,v_Y)
               = (1/4) K_T,b^W G_C K_T,c^C,
K_T,b^W=sqrt(2) S_X(u_X,u_X),
K_T,c^C=sqrt(2) i Disc S_Y(v_Y,v_Y).
```

The exchanged mean attachment cancels in this time ordering because there is no c line at the latest Y. Thus a gravity-commutator times composite-scalar-commutator structure is valid for this *different attachment*. Appendix E's causal mixed leg and Appendix F's s-channel T4 do not turn the crossed graph into that mean graph. The local [primary text](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt), (4.24)–(4.44), Appendix E, and (F.1)–(F.6), was checked for precisely this distinction; it explicitly treats an s-channel example and leaves the other channels' allocation open.

**Distributions, contacts and preparation are not bypassed.** All displayed numerical scalar values have nonzero denominators. On a boundary light cone, `D^(-3/2)` denotes the inherited boundary-value/finite-part distribution, not an ordinary integrable function. In particular, the pointwise timelike relation `a_X=0` is not permission to discard `G_C A_X C_Y` inside an integral: the boundary values, intersecting singular supports and contacts must be handled with the common regulator and smearing before taking limits.

For comparison, the same-source composite stress has integer powers,

```text
S_ab(B_c,B_c) = (1/(2pi))[(9/4) D_a D_b D^(-5) -(3/4)g_ab D^(-3)],
i Disc S_ab(B_c,B_c)
 = sign(t-s)[(3/32)D_a D_b delta''''(D) -(3/8)g_ab delta''(D)].
```

Its vanishing as an ordinary timelike value does not erase these distributions. It is `2 S(vbar,Cv)` at a common finite regulator, not `S(Cv,Cv)`. Products in the crossed formula and in this polarization identity are asserted first at finite regulator; multiplication of independently taken singular limits is not established here.

The operator derivation uses contour ordering of the actual vertex operators. Derivatives of contour step functions, canonical derivative-coupling contacts, coincident stresses, gravitational constraints/projectors, seagulls, composite-operator/source metric variations and counterterms can add local or surface terms. This separated tree exchange does not compute them. No passage through the diagonal, horizons, t=0/s joins, source coincidences, or negative s was made. Negative s requires the corresponding reversed/advanced contour and oriented integrations.

To apply this identity to the original prepared source and full modular entropy still requires:

- The actual common capped/heat/radial preparation and reference prescription, its continuation and distributional smearing, retaining the correlated `J_-(b)J_+(c)` average. Do not multiply independently averaged crossed stresses. Both original source caps and the full noncompact modular weight and Hessian sign remain.
- The reciprocal constrained gravitational covariance with canonical normalization, both Wightman banks, projector/source-variation contacts, and the appropriate gauge and contour joins. A Euclidean sourced metric or either synthetic pair is not that covariance. No positivity assumption is introduced.
- The E/E crossed sector, all relevant cap placements and contact completions, and their combination with E/L and L/L. Label exchange supplies the other strict L/L ordering only for the symmetric separated graph; it does not settle its integrated regulator terms or the graph's matter/gauge allocation.
- The other same-order mean, line/self-energy, seagull, reference and counterterm contributions. The selected mean still needs its original-contour mixed-leg identification and volume-plus-surface comparison. The stress-volume term in (4.68) remains, and the matter cancellation stated but not computed after (4.73) is not proved by unitarity of an identity-insertion control.

Outward radial and spatial tail qualification is the parent's separate task. This calculation makes no integrated entropy, gauge-cancellation, or physical nonzero-covariance claim.

**Small reproducible evidence and immutable artifacts.** The standalone [script](../scripts/holographic_bulk_LL_branch_check.py) uses only Python's standard library, one process, four epsilon values, and 81-component tensor arrays. It imports no parent modules and performs no integrations or large-grid calculations. The [v1 report](../data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/report-v1.json) passed all 20 gates on its first run. These include exact branch-order and polynomial controls, the Wick count and normalization, both stress polarization identities, the full finite-bank remainder, all separated limits, the two rejected shortcuts, and both operator unitarity cases.

The finite gravity control uses `G(gap)=G_order+(.3+.2i)*gap` with all four global gaps. This is another algebraic function, not a gravitational kernel. Over the three scalar configurations and `epsilon=10^-3,10^-5,10^-7,10^-9`, the maximum complete identity residual is `1.733e-16`, normalized by the sum of the four branch norms. At the finest epsilon the three component errors against the separated limits are respectively `2.834e-11`, `5.858e-10`, and `1.740e-10` on that same limiting-branch scale. Near-zero controls are never divided by their vanishing sum. The cap-X and cap-Y jet differences remain explicitly nonzero; for the collinear timelike case they are `9.325e-10` and `3.541e-10` at the finest epsilon.

The writer exclusively creates its report before evaluation, then preserves its exact [script snapshot](../data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/report-v1.script.py) and both input files under `report-v1.inputs/`. The script SHA256 is

```text
ae0cb5fe98fc99b7c48669bc4d6db87fae54976f660fa52531c8b339fc523573
```

A [replay](../data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/replay-v1.json) using that snapshot and its archived inputs passes the same 20 gates and exactly matches the report content apart from artifact basenames. The [preservation receipt](../data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/preservation-verification.json) records all artifact hashes and the overwrite probe: exit 2, with every existing artifact unchanged. No failed gate or revised script was needed; every script/report remains exactly as first run. The final document was written once, after those checks.

To replay without relying on current parent inputs, choose a new output name:

```bash
PYTHONDONTWRITEBYTECODE=1 python \
  data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/report-v1.script.py \
  --root data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/report-v1.inputs \
  --output data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/replay-parent-01.json
```

The existing-output path is always refused. If any future gate fails, retain that version, snapshot and report; use a newly named script or diagnostic rather than editing the run artifacts.

Only this document, `scripts/holographic_bulk_LL_branch_check.py`, and files in the new `data/derived/holographic-bulk-LL-branch-separated-20261024-f21c/` directory were created. The E/L artifacts, parent's protocols and integrations, and radial-tail work were not modified. No external contact or external validation was used.
