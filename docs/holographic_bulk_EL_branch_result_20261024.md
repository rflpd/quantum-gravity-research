# Separated E/L crossed-branch result — 2026-10-24

**The separated crossed E/L numerator is nonzero and is not the selected
Figure 4(a) mean numerator.** With the canonical gravitational half-vertices,
the contour specified below gives

```text
A_cross,EL = -2 S_X(B_b,B_c) G_W(X,Y) S_Y(B_b^W,B_c,C),
A_mean,EL  = -(1/4) K_T,E(X|b) G_W(X,Y) K_T,C(Y|c_s),
B_c,C = i <[phi(Y),O(c_s)]>,
K_T,E = sqrt(2) S_X(B_b,B_b),
K_T,C = sqrt(2) i Disc S_Y(B_c,B_c).
```

Tensor indices and invariant measures are implicit in this display. The
minus sign includes the real-fold orientation and uses observation-first
`i[,]`; it is not the Euclidean `+M/8` coefficient. A concrete local
component of the crossed numerator, including these action factors but
**before any contraction with a graviton covariance**, is

```text
A_cross,EL_(tau r; t r)
 = 7.32702157360764e-6 + 1.94287413496831e-4 i,
A_mean,EL_(ab;cd) = 0   (all components at this timelike point).
```

The mean equality is an ordinary separated-point value. Its nonzero
light-cone distributions are retained below. This is an **unregulated,
separated local topology control** for the free canonical scalar. It is
not the capped/heat/radial prepared covariance, a regulated gravitational
contraction, or a source-smeared modular integral.

**Existing-work and source check.** Searches of the local documents,
scripts, and derived records for `E/L`, `branch sum`, `Disc_Y`, and
`B_c,C` found the proposed test in the
[modular gate](holographic_bulk_crossed_metric_modular_gate_20261024.md)
and its decision reference, but no completed E/L branch result. The
[two-stress ledger](holographic_bulk_two_stress_argument_20261024.md)
already supplies the Euclidean Wick multiplicities, so that result is
used and independently checked, not claimed as new work. The
[causal action audit](holographic_bulk_causal_argument_20261004.md) and
[prepared-pairing review](holographic_bulk_prepared_pairing_review_20261004.md)
already fix the canonical fold sign for the mean placement. The additional
work here is the crossed global-contour branch sum, including the finite
bank differences of its spectator lines, and the separated scalar witness.

Read the requested local [primary text](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt):
(4.14)–(4.30), (4.33)–(4.44), Appendix E, Appendix F's T3 cancellation,
and (4.67)–(4.73) with the following qualification. Source coordinates and
normalization follow the
[original-source dictionary](holographic_bulk_modular_source_results_20261009.md)
and [compact-source protocol](holographic_bulk_source_compact_protocol_20261001.md).
The [canonical action calculation](holographic_bulk_gravity_hessian_argument_20261013.md)
and [crossed-trace review](holographic_bulk_crossed_trace_exchange_review_20261024.md)
fix the half-vertex and distinguish a response from a reciprocal covariance.
No external source lookup or external review was used.

**Model and normalization.** Keep unit-radius AdS3, one real minimally
coupled scalar, `m^2=-3/4`, standard quantization `Delta=3/2`, and
`O=sqrt(2pi) lim r^(3/2) phi`. No curvature improvement is added. Write

```text
S_ab(u,v) = (partial_a u partial_b v + partial_b u partial_a v)/2
            - g_ab (g^mn partial_m u partial_n v + m^2 uv)/2,
T_ab = :S_ab(phi,phi):,       Q=:O^2:/sqrt(2).
```

The reference is the free vacuum, thermal at inverse modular temperature
`2pi` in the AdS-Rindler wedge. Wick products are complex bilinear, without
conjugating the Euclidean leg. Normal ordering and normalized source
differentiation remove the disconnected vacuum pairings. They do not
renormalize the integrated interacting graph. For action sources
`+a Q(b)+bpar Q(c)`, the two insertion minus signs multiply to plus. There
is no further Taylor `1/2` for this mixed derivative. The source label
`c` remains attached to the same two scalar legs when continued to `c_s`.

For two labelled stresses, before their metric vertices,

```text
M_mean = 2 [S_bb(X) S_cc(Y) + S_cc(X) S_bb(Y)],
M_cross = 8 S_bc(X) S_bc(Y).
```

Enumeration of the eight labelled scalar fields gives 105 pairings, 45
excluded same-vertex contractions, four removed by vacuum normalization,
four for each mean attachment, 16 crossed, and 32 line/self-energy.
Dividing by two for the two unit-Q factors gives `2,2,8,16` respectively
(the line total splits into the two coefficient-eight monomials in the
existing ledger). Thus the crossed coefficient eight is for one real
scalar; no flavor suppression or additional reflection factor is used.

**A definite contour, with every line tracked.** Take `s>0`. Traverse the
real forward branch from 0 to s, insert `Q(c_s)` at the turn, traverse the
backward branch from s to 0, and then close with the Euclidean cap
`z_time=-i tau`, `0<tau<2pi`. Contour-later operators stand to the left.
Put `Q(b)` at `tau_b` and X at `tau_X>tau_b` on that cap. At the witness
below take the smooth limit `tau_X downarrow tau_b`; X remains interior,
so this is not a source or operator-coincidence limit. For `0<t_Y<s`, the
two relevant ordered strings are

```text
forward Y:  T_X Q_b Q_c T_Y,
backward Y: T_X Q_b T_Y Q_c.
```

Each T includes its contracted h at the same contour point. This is a
cyclic representation of the thermal trace, not separate order choices
for individual contractions. For the split-leg Wick topology the banks
are therefore:

| Line | Y forward | Y backward | Difference in the separated limit |
| --- | --- | --- | --- |
| X to b | cap order `<phi_X O_b>` | same | zero |
| X to c | `<phi_X O_c>` | same | zero |
| Y to b | `<O_b phi_Y>` | `<O_b phi_Y>` | zero, but finite bank regulators differ |
| X to Y graviton | `<h_X h_Y>` | `<h_X h_Y>` | zero if the cap-to-fold kernel is holomorphic here |
| Y to c | `B_c^< = <O_c phi_Y>` | `B_c^> = <phi_Y O_c>` | `B_c^> - B_c^<` |

In particular `B_b^W(Y)` is **cap ordered** `<O_b phi_Y>`, not an
independently chosen observation-first Wightman function. Only the causal
c leg uses the observation-first commutator. The assignment of forward
to lesser and backward to greater follows from the two full strings.

Our positive-frequency bank convention is

```text
B_c^> = B_c(t_Y-i epsilon), B_c^< = B_c(t_Y+i epsilon),
C_c = i(B_c^> - B_c^<), epsilon downarrow 0.
```

In the coordinates `tau=i t` this means `tau_Y=+epsilon+i t` for the
greater bank. This operator-order definition fixes the sign. There is a
notation hazard if one literally imports the first printed
`i(s_x+i epsilon)` bank in (4.26): with this coordinate convention it is
the *opposite* bank. The paper's bank labels, contour direction, and
operator definitions must be translated together. We use the
order-defined `i[,]` of (4.21)/(4.28) and the local canonical sign audit;
we do not use that printed bank label as an additional sign. Similarly,
the bare commutator printed in (4.38) must carry the i in this convention.

This table does **not** assume equality of all spectator lines at finite
epsilon. To see exactly what is being dropped in the limit, put

```text
u_>,u_< = the two cap-b scalar jets at Y,
v_>,v_< = the two c scalar jets at Y,
u_bar=(u_>+u_<)/2, C_u=i(u_>-u_<),
v_bar=(v_>+v_<)/2, C_v=i(v_>-v_<),
P_>=S(u_>,v_>), P_<=S(u_<,v_<),
G_bar=(G_>+G_<)/2, C_G=i(G_>-G_<).

i(P_>-P_<) = S(u_bar,C_v)+S(C_u,v_bar),
i(G_> P_>-G_< P_<)
 = G_bar [S(u_bar,C_v)+S(C_u,v_bar)] + C_G (P_>+P_<)/2.
```

These are exact finite-bank algebra, including the derivatives in S.
Only after this calculation may one set `C_u -> 0`, `C_G -> 0` and
`u_bar -> B_b^W`. At the witness, all cap denominators stay off their
cuts, the c denominator is bounded away from zero, and all needed jets
are bounded on the two banks. Thus the omitted terms actually vanish.
For a genuine cap-to-fold gravitational kernel the analogous holomorphy
is a **contour assumption**, not a conclusion about the prepared inverse.
The local numerator comparison does not need a graviton kernel at all.
The script also checks the complete product identity with a nonconstant
holomorphic scalar spectator; that is an algebraic control, not a model
of the gravitational covariance. If a cut/pinch/contact in a spectator
survives, the displayed extra terms must remain. No such factorization
is asserted for L/L placements, joins, or regulator removal.

**Action factors and the actual branch sum.** Covariant metric variation
gives `delta I_E=-int h:T/2` and `delta S_L=+int h:T/2`. Hence `e^-I_E`
supplies `+1/2`, forward `e^iS_L` supplies `+i/2`, and backward evolution
supplies `-i/2`. Combining one E and one L insertion cancels the expansion
factor `1/2!` against the two assignments of vertices. With X thereafter
restricted to E and Y to L, the result is

```text
(+1/2)[(+i/2) M_< G_< + (-i/2) M_> G_>]
 = -(1/4) i (G_> M_> - G_< M_<).
```

Equivalently start with the Euclidean `M/8` on the full ordered two-vertex
domain and include both E/L placements. Keeping only one ordered domain
with `1/8` would miss a factor two. The paper's schematic (4.24) uses a
vertex without the canonical half; its displayed normalization is not
copied in place of this action calculation. This is a correlator/source
coefficient, before the separate minus and modular measure in (4.13).

Using the full-bank identity and then its separated limit gives

```text
i Disc M_cross = 8 S_bc(X) S_Y(B_b^W,C_c),
A_cross,EL = -2 S_bc(X) G_W S_Y(B_b^W,C_c).

i Disc M_mean,bX = 2 S_bb(X) i Disc S_Y(B_c,B_c),
A_mean,EL = -(1/2) S_bb(X) G_W i Disc S_Y(B_c,B_c)
          = -(1/4) K_T,E G_W K_T,C.
```

At a common finite regulator,
`i Disc S(B_c,B_c)=2 S(B_c,bar,C_c)`; it is **not** `S(C_c,C_c)`.
The product of two singular limiting distributions is not licensed by
that finite-regulator identity. For the other mean attachment there is
no c leg at Y, so its limiting branch sum vanishes. This is Figure 4(b)'s
cancellation, independently of the nonzero split-leg crossed term.

**Actual source labels and an exact separated witness.** In the
AdS-Rindler chart use

```text
ds_E^2=(r^2-1)d tau^2+dr^2/(r^2-1)+r^2 d chi^2,
ds_L^2=-(r^2-1)dt^2+dr^2/(r^2-1)+r^2 d chi^2,
B=N D^(-3/2), N=1/sqrt(2pi),
D=2[r cosh(chi-chi_source)-sqrt(r^2-1) cos(tau-tau_source)].

b=(tau_b=pi/2,chi_b=0), c=(tau_2=3pi/2,chi_c=0),
c_s=(t=s=log 8,chi_c=0),
X=(tau_X=pi/2,r_X=5/3,chi_X=0),
Y=(t_Y=log 2,r_Y=5/3,chi_Y=0).
```

Here c's original `tau_2` remains in the weight
`1/[4 sinh^2((s+i tau_2)/2)]`; after the modular representation it is not
the imaginary part of `c_s`. Continuing `c_s` with both `tau_2` and s
inside the scalar denominator would compute a different object.

These labels really are in the original reflected compact-source
supports. In the source dictionary set `a=tan(pi/8)=sqrt(2)-1`,
`A=a+i`, `B=a-i`, `q=exp(chi+i tau)`, and
`zeta=(B-q A)/(q B-A)`. Then

```text
q_b=i       -> zeta_b=(1+a)/(1-a)=1+sqrt(2),
q_c=-i      -> zeta_c=(1-a)/(1+a)=sqrt(2)-1,
u_source=|log|zeta||-1/2=log(1+sqrt(2))-1/2
        =0.381373587019543..., inside (0,2).
```

The two original cylinder labels are distinct, reflected, and at angle
zero; the bump and map derivative are nonzero. This checks support and
label identity only. Neither source averaging nor the original preparation
regulators is being continued in this control.

At the point, `sqrt(r^2-1)=4/3` and

```text
D_Xb=2/3,
D_Xc=10/3-21i/2,
D_Yb=10/3-2i,
D_Yc=2[5/3-(4/3)cosh(log 4)]=-7/3.
```

All are nonzero. Also `0<t_Y<s`; Y is strictly inside the causal past of
c_s. The X/Y scalar embedding invariant is `25/9-4i/3`, off the usual
coincidence/null singularities. At the real c leg let
`d=t_Y-s=-log 4`. Positive-frequency continuation gives

```text
D_c^> = D_c+i0 sign(d) = -7/3-i0,
D_c^< = -7/3+i0,
B_c^> = -i N(7/3)^(-3/2), B_c^< = +i N(7/3)^(-3/2),
C_c = 2N(7/3)^(-3/2) = 0.223859167084636... .
```

This follows from `(-q +/- i0)^(-3/2)=exp(-/+3pi i/2)q^(-3/2)`.
It also holds for the jets with their real logarithmic derivatives.
In particular `B_c^< = -B_c^>` throughout an open timelike neighborhood,
so the two quadratic stresses coincide there.

For an explicit nonzero mixed tensor use off-diagonal components, where
the metric term vanishes. Denote `b_X=N(2/3)^(-3/2)`,
`c_X=N D_Xc^(-3/2)`, `b_Y=N D_Yb^(-3/2)`, and `C=C_c`.
Ordinary differentiation, including `partial_t=i partial_tau`, gives

```text
partial_r b_X=(9/8)b_X, partial_tau b_X=0,
partial_tau c_X= -65 c_X/(4 D_Xc),
S_X,tau r(b_X,c_X)= -585 b_X c_X/(64 D_Xc).

partial_t b_Y=5i b_Y/D_Yb,
partial_r b_Y=(-3+45i/16)b_Y/D_Yb,
partial_t C=(45/14)C, partial_r C=-(477/224)C,
S_Y,tr(b_Y,C)= -45(6+i)b_Y C/(56 D_Yb).
```

Every factor in the last two stresses is nonzero. Their exact product
`-2 S_X,tau r S_Y,tr` is the crossed component quoted above; the raw
`i Disc M_cross` is four times its negative. A complex result is expected
for this single labelled Euclidean insertion. Reflection/smearing has not
been performed. This is an equality failure of rank-four local tensor
numerators, without assuming that a particular constrained covariance
has a nonzero contraction with the displayed component.

**Why the mean vanishes here without losing its cone distribution.** The
boundary-null embedding form obeys `(grad D)^2=D^2`. Therefore the minimal
same-source stress is exactly

```text
S_ab(B_c,B_c) = (1/(2pi))[(9/4) D_a D_b D^(-5)
                                      -(3/4) g_ab D^(-3)].
```

The exponents are integers, so both banks agree at every nonzero real D.
On the cone, however, their boundary-value distributions differ:

```text
i Disc D^(-3) = pi sign(d) delta''(D),
i Disc D^(-5) = (pi/12) sign(d) delta''''(D),
i Disc S_ab(B_c,B_c)
 = sign(d)[(3/32)D_a D_b delta''''(D)-(3/8)g_ab delta''(D)].
```

The smooth prefactors multiply the indicated distributions; they must
not be evaluated off the cone and then discarded in an integral. The
coefficient for `K_T,C` is additionally `sqrt(2)`. Thus Figure 4(a) can
have a nonzero integrated value even though its local numerator vanishes
in this timelike open set. The crossed stress instead has one c leg and
one smooth Euclidean b leg, and retains the scalar's nonzero timelike
discontinuity. The mismatch is stronger than different Wick multiplicities.

The scalar causal boundary value vanishes in an open spacelike region.
Inside the cone its ordinary value is
`C_c=-2 sign(d) N(-D)^(-3/2)`. At the cone this notation needs its inherited
boundary-value/finite-part distribution; it is not an integrable function
to insert into quadrature. Multiplication by the smooth b leg is harmless
locally, while multiplication of two scalar commutators is not the mean
kernel. As a spacelike control, keep X,Y,b but choose `s=log(5/2)`.
Then `0<t_Y<s` still holds and `D_Yc=3/5>0`; the limiting crossed and mean
branch sums both vanish. For negative s the integral and branch placement
must be reversed/advanced consistently, not replaced by `|s|`. No extension
of this point argument through the cone, horizons, or contour ends is used.

**Reproducible small evidence.** The standalone
[check](../scripts/holographic_bulk_EL_branch_check.py) uses only Python's
standard library in one process. It imports no parent modules and performs
no integrations. The final [report](../data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/report.json)
records input hashes, Wick counts, all tested epsilon values, the exact
component formula, and both fixed-spectator and full finite-bank controls.
At `epsilon=1e-9`, allowing the b leg to differ between banks reproduces
the exact crossed component to relative `1.80e-15`. The full product
identity residual is `1.82e-16` when scaled by the individual branch sizes;
the analytic spectator variant has residual `1.87e-16`.

The b-bank jet difference at this finite epsilon is `3.11e-10`, explicitly
nonzero; it was not silently set to zero in the full-bank check. In the
fixed-spectator diagnostic the mean timelike tensor norm is `2.27e-9`,
tending to zero, while the crossed norm tends to `0.00853785177`. The
spacelike crossed norm is `7.23e-10`, tending to zero; finite regulators
need not obey exact microcausal support. These coordinate-array norms are
diagnostics, not invariant observables. Eleven checks pass, including the
nonzero sign reversal control and the full-bank product identities.

The [initial report](../data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/report-initial-relative-zero-control.json)
is retained: two tests initially failed because they demanded relative
accuracy for a branch difference tending to zero. The final checks use
individual branch sizes for the algebraic residual and test sign reversal
on the nonzero timelike case. The raw ill-conditioned spacelike relative
errors remain in the final report. No physical tolerance or saved parent
result was changed. For replay, use the preservation wrapper below; the
historical script itself can overwrite an existing output. The wrapper
uses exclusive creation and refuses existing paths before starting it:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
PYTHONDONTWRITEBYTECODE=1 python \
  data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/preservation/replay.py \
  --version final \
  --output data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/replay-final-parent-01.json
```

**What remains after this local audit.** The proposed E/L topology test is
executed: a graviton-only cut of this split-leg block cannot yield two
single-local-Q mixed legs by replacing its local numerator with Figure
4(a)'s. A regulated integrated identity could still redistribute diagrams,
gauge terms and contacts; none follows from this point inequality. The
smallest next contour calculation is the crossed L/L placement, for one
fixed ordering `0<t_X<t_Y<s`, summing all four branch assignments while
retaining the bulk graviton and both c-leg bank changes. E/E and the other
L/L ordering must also be included before allocating the full crossed
sector to a physical observable.

Separately, applying any such result to the physical prepared state needs
the common capped/heat/radial source and reference prescription, its actual
continuation, a reciprocal gravitational covariance with the canonical
half-vertex, constraints/projector and source-variation contacts, and
joint limits. The mean sector still needs its original-contour mixed-leg
identification, the full modular weight and both source caps, and the
volume plus surface calculation with joins and other faces retained. The
stress-volume term in (4.68) and the paper's uncomputed matter cancellation
after (4.73) remain. Self-energy/seagull/counterterm completion is separate
from this crossed topology. None of these is removed by the scalar control.

Only this document, its new check script, and the two small reports in the
uniquely named output directory were written. Existing scripts, protocols,
handoffs, and the parent's parallel mean integration were not touched.
No entropy completion, new physics, or external validation is claimed.

**Preservation addendum — exact historical recovery and replay.** This
follow-up changes no derivation, physical calculation, or acceptance
threshold. The original working script and both original reports are
unchanged. The previous file-scope statement describes the initial audit;
this addendum also creates the preservation files identified below.

Recovered the initial script by reversing the two subsequent recorded
patches, preserving its original bytes. Its SHA256 equals the script
input hash already stored in the failed report, without changing that
report or repointing its input ledger:

| Preserved version | Exact script SHA256 | Historical process exit |
| --- | --- | --- |
| [Initial script](../data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/preservation/initial-script.py) | `1e221c2a69c844667783eaa972a947e45b193a1ab31a5a681b48d00601ca7eb6` | 1, retaining the two failed checks |
| [Final script](../data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/preservation/final-script.py) | `675864c0d0aa394507ab76942f1f5193014ee825bfc3dad6f13abeb08dffc10a` | 0 |

The [preservation manifest](../data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/preservation/manifest.json)
records both scripts, the unchanged report hashes, the Python/platform
record, and the five shared input files. Exact copies of those inputs are
under `preservation/inputs/` at their original relative paths. Thus replay
does not depend on the parent retaining current versions of these inputs.
The archive contains the original source names and bytes; the frozen
reports still name the original `scripts/holographic_bulk_EL_branch_check.py`.

The [replay wrapper](../data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/preservation/replay.py)
checks every archived input against the historical ledger, reserves a
new destination using `open('xb')`, and materializes the selected script
at its original relative path in a temporary root with the frozen inputs.
Only that isolated historical script uses its old overwriting writer.
Do not run the archived snapshots directly: their original `ROOT` logic
requires this restored directory layout. The wrapper compares the output
with the frozen report byte for byte and checks the historical exit code.
Wrapper success for the initial version means reproducing exit 1 and its
failed checks, not converting them to a pass.

Both historical versions were replayed sequentially, with one numerical
thread. The [verification receipt](../data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/preservation/replay-verification.json)
records exact byte equality for both reports and hashes every other
preservation artifact, including the two newly saved replay reports.
The unchanged original report hashes are:

```text
initial: f3efa18becdcb4e57bea20f96625ccb4c81dd2a2fa50c471c269b9b79b0e9441
final:   b03a8108ad6d47dbb4da90869a8db6c6552993af796abca315857f073583cdba
```

An overwrite-refusal check targeted the existing final report: the
wrapper returned exit 2 before launching a child, and the report bytes
remained unchanged. The final replay command above targets a new,
not-yet-created parent replay path. For the initial failed version use:

```bash
PYTHONDONTWRITEBYTECODE=1 python \
  data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/preservation/replay.py \
  --version initial \
  --output data/derived/holographic-bulk-EL-branch-separated-20261024-a7c9/replay-initial-parent-01.json
```

Use a new output name on every subsequent replay; existing paths are
always refused. This follow-up modified only this document and added
files below the existing uniquely named output directory's `preservation/`
subdirectory. The working check script, original reports, existing
protocols/handoffs, and parent integration remain untouched.
