# Unprojected Pair Stress and the Initial Constraint Sector

Completed bounded internal analytic review, 2026-10-04. This is an AI
challenge, not external peer review or a novelty claim. No parent numerical
calculations were run, and no existing file was changed.

## Decision and Scope

The proposed all-spin pair identity has the stated coefficient
`3/(32pi)`. It follows by coefficient extraction from a local free-field
Wick identity, before any angular projection. For the specified real
probe, the resulting stress commutator is
`tau_ab=3 H_ab[q]/(16pi sqrt(2))`.

There is a concrete initial-data obstruction. The actual positive probe
has a nonzero lowest scalar-mode coefficient. Its initial Hamiltonian
source cannot vanish identically. In contrast, every distributionally
convergent fold of genuinely homogeneous vacuum Einstein modes has zero
linearized initial constraints. Consequently such a fold, by itself,
cannot equal a full metric response obeying the sourced Einstein identity
with this `tau`. This conclusion already uses the spatial metric on the
initial slice, not an assumed second-time-derivative extension of it.

This is a conditional obstruction to the literal homogeneous-mode reading
of (4.31)-(4.38), not a computation or vanishing theorem for the selected
exchange diagram. Appendix E does contain a genuine interaction term.
A constrained/contact sector, or a different gauge-fixed kernel and field
map, could complete that term. Such a completion is not supplied by the
homogeneous mode sum alone.

The inputs are the minimally coupled free scalar with `Delta_phi=3/2`,
the leading composite `Q=:O^2:/sqrt(2)`, reflecting standard AdS boundary
conditions, and the weak leading sourced Einstein equation. No interacting
bare metric operator or all-order composite dictionary is established.
The actual smooth, gapped Euclidean preparation remains the other leg;
the positive-time probe below does not replace that preparation.

## Conventions and Free Domain

Use unit-radius global AdS3 and future time orientation:

```text
g=-A dt^2+dr^2/A+r^2 dphi^2,       A=1+r^2,
E_ab(g)=G_ab(g)-g_ab,
H_ab[f]=nabla_a nabla_b f-g_ab f,
m_phi^2=-3/4,
S_ab(u,v)=partial_(a u partial_b) v
          -g_ab ((nabla u).(nabla v)+m_phi^2 u v)/2.             (1)
```

Symmetrization has weight `1/2`. Scalar modes are KG normalized, with
`I=(p,q)`, `omega_I=3/2+p+q`, `ell_I=p-q`, and

```text
c_pq=sqrt((3/2)_p (3/2)_q/(p! q!)),
u_I=e^(-i omega_I t+i ell_I phi) f_I(r),
sqrt(2pi) lim_(r->infinity) r^(3/2) f_I(r)=c_I.                (2)
```

These are the conventions of the
[source construction](holographic_bulk_source_argument_20261001.md) and
its [mode implementation](../scripts/holographic_bulk_source.py).
The stress is the minimal, vacuum-normal-ordered stress, not an improved
stress selected merely because the mass equals a conformal effective mass.
Identities below are first identities of analytic separated kernels or
finite coefficient sums, and then of smoothly smeared distributions.

## All-Spin Collapse Without Projection

For a boundary point `(T,Phi)`, put

```text
D_g=sqrt(A) cos(t-T)-r cos(phi-Phi),
K_d=(2D_g)^(-d),
B=<phi(t,r,phi) O(T,Phi)>=K_(3/2)/sqrt(2pi).                  (3)
```

Initially give `t-T` a negative imaginary part. The embedding null-vector
identities are
`nabla_a nabla_b D_g=g_ab D_g` and `(nabla D_g)^2=D_g^2`.
Writing `a_a=partial_a log D_g` gives directly

```text
H_ab[K_3]=K_3(12 a_a a_b-4g_ab),
S_ab(B,B)=K_3(9 a_a a_b-3g_ab)/(8pi)
         =3 H_ab[K_3]/(32pi).                                (4)
```

This establishes the coefficient using the canonical scalar stress and
the boundary normalization, without inferring stress from a metric.
In particular, `Box K_3=3 K_3`; its Hessian descendant is tracefree and
conserved. An individual pair stress need not be tracefree.

Here is the two-variable extraction that matters for the unprojected
claim. Set `a=r/sqrt(A)`, `w=exp(-i(t-T))`, and introduce independent
formal variables `u=w exp(i(phi-Phi))`, `v=w exp(-i(phi-Phi))`.
The generating function is

```text
K_d=A^(-d/2) w^d [1-a(u+v)+uv]^(-d).

[u^P v^Q] [1-a(u+v)+uv]^(-d)
 =(-1)^n (d)_m/m! a^L P_n^(L,d-1)(1-2a^2),
n=min(P,Q), m=max(P,Q), L=m-n.                                (5)
```

For example, when `P=m>=Q=n`, first extract `v^n`. The result is
`(-1)^n (d)_n (u-a)^n (1-au)^(-d-n)/n!`; its `u^m`
coefficient is exactly the finite binomial expansion of the Jacobi
polynomial in (5). The opposite ordering follows by symmetry. Thus this
is a two-chiral-index identity, not an extrapolation from `P=Q`.

At `d=3`, restoring the prefactors in (5) gives

```text
K_3=sum_(P,Q>=0) R_PQ(r) e^(-i E(t-T)+i ell(phi-Phi)),
E=3+P+Q, ell=P-Q,
R_PQ=(-1)^n (m+1)(m+2)/2
       * r^L A^(-(3+L)/2)
       * P_n^(L,2)((1-r^2)/A).                               (6)
```

The same expansion at `d=3/2`, together with (2), is
`B=sum_I c_I u_I exp(i omega_I T-i ell_I Phi)`.
Consequently extraction of each coefficient in (4) proves

```text
sum_(p_a+p_b=P, q_a+q_b=Q) c_a c_b S_munu(u_a,u_b)
 =3 H_munu[R_PQ e^(-iEt+i ell phi)]/(32pi).                    (7)
```

The sum is ordered. There is no additional identical-particle factor in
(7). Normal ordering gives `sum_ordered S(u_a,u_b) a_a a_b` in the
annihilation part of the stress. The two Wick contractions against
`:O^2:/sqrt(2)` multiply (4) by `sqrt(2)`, not by `2sqrt(2)`.
Checks on (6) include `R_00=A^(-3/2)` and
`R_PQ~(3)_P(3)_Q r^-3/(P!Q!)` at the boundary.

Coefficient extraction and bulk differentiation commute in a small
polydisc in `u,v` on every bulk compact set. Analytic continuation then
defines the Wightman boundary value. This procedure does not take a
conditionally convergent real-time double series term by term.

## Probe, Weyl Weight, and Causal Sign

Let the nonnegative, nonzero probe be

```text
Q_j=integral ds db j_P(s,b) Q_plane(s,b),
j_P=bump((s-1)/.3) bump((b-2)/.3),
s in (.7,1.3), b in (1.7,2.3).

T_b=atan(s+b)+atan(s-b),
Phi_b=atan(s+b)-atan(s-b),
Omega=sqrt((1+(s+b)^2)(1+(s-b)^2))/2,
B_PQ=integral ds db j_P Omega^-3 exp(i E T_b-i ell Phi_b),
Psi=sum_(P,Q) B_PQ R_PQ exp(-iEt+i ell phi),
q=-2 Im Psi.                                                  (8)
```

The cylinder measure is `ds db=Omega^2 dT_b dPhi_b`; using cylinder
coordinates would therefore give the smooth test function
`j_cyl=Omega^-1 j_P`, not `j_P Omega^-3` with that measure.
There is no extra angular averaging factor in (8).
The real-source condition is essential for the last formula; complex
tests require the difference of the two banks instead of taking an
imaginary part after smearing.

Hermiticity and (4) give, in the stated order of the commutator,

```text
<T_munu(X) Q_j>=alpha H_munu[Psi],
tau_munu(X):=i<[T_munu(X),Q_j]>=alpha H_munu[q],
alpha=3/(16pi sqrt(2)).                                       (9)
```

There is no preparation minus sign in (9). Such a sign in the Euclidean
prepared-state tangent comes from expansion of its source exponential.

On the initial slice and its source-free neighborhood, (8) is the
appropriately continued exact plane advanced scalar used in the
[initial commutator review](holographic_bulk_initial_commutator_review_20261004.md).
In plane coordinates the earlier observation has lower-bank denominator
`d-i0`, where `d=z^2+(x-b)^2-(t_P-s)^2`. Thus
`(d-i0)^(-3)=PV d^-3+(i pi/2)delta''(d)` and
`q_A=-pi z^3 integral j_P delta''(d)`.
Equivalently, for `R=sqrt(z^2+(x-b)^2)`,

```text
q_A=-(pi z^3/8) integral db
 [j_ss(t_P+R,b)/R^3-3j_s(t_P+R,b)/R^4+3j(t_P+R,b)/R^5].       (10)
```

The equality is one of local distributions with the specified bank and
conformal weight. It does not label the full periodic global commutator
an advanced propagator at arbitrary observation times.

Smooth compact support in `(T_b,Phi_b)` makes `B_PQ` rapidly decreasing:
integration by parts in `T_b` supplies any inverse power of `E`, uniformly
in `ell` since `|ell|<=E`. The requisite polynomial mode bounds also
follow from (5): for real `0<=a<=1`, `|u|,|v|<=rho<1`,
`|1-a(u+v)+uv|>=(1-rho)^2`, since `|u-a|<=|1-au|`.
Cauchy extraction with `rho=1-1/(P+Q+2)` bounds the `d=3`
coefficient by `O((P+Q+2)^6)`; each fixed derivative in `a` increases
this by at most two polynomial powers. Time and angular derivatives
also cost only powers of the energy. This supplies the compactified
boundary bounds; regularity and local elliptic estimates give the
Cartesian bounds at the axis. The smeared sum and any fixed number of
required derivatives therefore converge. In a source-free initial collar,

```text
q=O(r^-3), q_r=O(r^-4), q_t,q_phi=O(r^-3).                    (11)
```

These are bounds for this smooth continuum probe, not for point boundary
insertions, arbitrary distributions, or a nonsmooth spectral cutoff.
At `t_P=0`, (10) also puts the support in `x>=.4`, `x<=3.6`,
`z<=1.3`. The initial scalar data and their local derivatives are thus
inside the right wedge, although they need not be compact towards the
conformal boundary. The map at global `t=0` is
`z=1/(sqrt(A)+r cos(phi))`, `x=r sin(phi)/(sqrt(A)+r cos(phi))`.
This entire initial hyperbolic plane is the plane `t_P=0`.

## The Actual Initial Hamiltonian Source Is Nonzero

This can be certified without a numerical unprojected sum. On the probe
support,

```text
atan(7/29)<T_b<atan(13/11)<pi/3,
Im B_00=integral ds db j_P Omega^-3 sin(3T_b)>0.                (12)
```

Let `q_0(r)` denote the angular average of the initial `q` only for this
nonvanishing test. The scalar radial Sturm-Liouville modes with `ell=0`
are orthogonal with weight `r/A`. Equations (6) and (8) imply

```text
integral_0^infinity (r/A) R_00(r) q_0(r) dr
 =-2 Im B_00 integral_0^infinity r A^-4 dr
 =-Im B_00/3 != 0.                                            (13)
```

This tests one coefficient of the full unprojected field; it does not
replace that field with its angular projection. In particular the full
initial function `q` is not zero.

Write the induced metric on the initial hyperbolic plane as `gamma`, its
covariant derivative as `D_i`, and its Laplacian as `Delta_Sigma=D^i D_i`
(negative in the integration-by-parts convention). The scalar equation
`(Box-3)q=0` gives

```text
H_nn[q]=(Delta_Sigma-2)q,
H_ni[q]=D_i(q_t/sqrt(A)),       n=A^(-1/2) partial_t.           (14)
```

If `H_nn[q]` were zero everywhere initially, regularity at the center
and (11) would give

```text
0=integral_Sigma q (Delta_Sigma-2)q dSigma
 =-integral_Sigma (|Dq|^2+2q^2) dSigma,
```

contradicting (13). The boundary term is zero: its large-radius size is
`O(r^-5)`, and a regular center has no inner flux. Hence `tau_nn` is
nonzero somewhere initially. Its support lies in the right wedge by
(10); a compactly supported test in the wedge detects it. This is an
actual-probe Hamiltonian obstruction, stronger than a generic assertion
that some stress component might be nonzero. It does not say that every
point or every component is nonzero; the central prearrival region can
have `q=H[q]=0`.

## Constraints Use Only Initial Data

Let `s_ij=h_ij|Sigma` and let `k_ij` be the perturbation of extrinsic
curvature with convention `K_ij=(Lie_n gamma)_ij/2`. The background has
`K_ij=0`, lapse `N=sqrt(A)`, and zero shift. Explicitly,

```text
k_ij=(partial_t h_ij-D_i h_tj-D_j h_ti)/(2N),
s=gamma^ij s_ij, k=gamma^ij k_ij,
C_perp[h]:=n^a n^b E^(1)_ab[h]
 =(D_i D_j s^ij-Delta_Sigma s+s)/2,
C_i[h]:=n^a E^(1)_ai[h]=D_j k^j_i-D_i k.                     (15)
```

The `+s` uses `Ric(gamma)_ij=-gamma_ij`. No second time derivative
appears; the Hamiltonian expression does not even require the first time
derivative. Variations of the normal in these projections multiply the
zero background Einstein equation.

For a leading physical metric response
`R_ab=i<[delta g_ab,Q_j]>`, the necessary weak sourced identity is

```text
C_perp[R]=8piG tau_nn,       C_i[R]=8piG tau_ni.               (16)
```

This is an assumption about the metric/matter dictionary that a full
response must satisfy, not something obtained by defining `R` as a fold.
It is a commutator identity, not a time-ordered Green function equation;
time-ordering contact terms cannot silently be imported into (16).
In the bulk interior the initial slice is separated from the boundary
probe insertions. A proposed contact modification still needs an explicit
operator or constraint Ward identity.

For each regular vacuum Einstein mode `f_k`,
`E^(1)[f_k]=0` implies `C_perp[f_k]=C_i[f_k]=0`.
Consequently a fold

```text
R_fold|Sigma=sum_k (a_k[j] f_k+b_k[j] f_k^*)|Sigma             (17)
```

with the corresponding normal derivatives has zero constraints. Vertex
integrals such as those in (4.36) determine the coefficients `a_k,b_k`;
they do not alter this conclusion. It suffices that (17) and its initial
jets converge as distributions locally: linear differential constraints
are continuous on distributions. Claiming pointwise convergence without
convergent constraint jets would instead leave the fold unidentified.

This argument applies to global modes, Rindler modes, or their thermal
linear combinations, provided they really solve the vacuum Einstein
equation locally. It does not rely on the absence of spin-zero global
boundary gravitons. Wedge edge data may require extra terms, but cannot
repair a smooth interior constraint residual merely by changing the mode
basis. If differentiating an observation-dependent integration limit
produces an endpoint/contact contribution, that contribution is additional
initial data, not the fixed-coefficient homogeneous expression (17).

Equations (12)-(17) rule out the simultaneous assertions that the cut is
only (17), that it is the full metric commutator for this probe, and that
the latter satisfies (16). An overall causal `i` convention cannot turn
a zero constraint into a nonzero one.

## An Explicit Minimal Constraint Completion

Set `kappa=3/sqrt(2)`. The all-angle particular representative is

```text
R_part=G kappa H[q],
E^(1)[H[q]]=H[q]/2,
E^(1)[R_part]=8piG tau.                                       (18)
```

The middle identity can be checked without a TT inverse. On AdS3,
`E^(1)[f g]=(-nabla nabla f+g Box f-2g f)/2` and
`E^(1)[Lie_V g]=0`. With

```text
V^a=-G kappa nabla^a q/2,
R_conf=R_part+Lie_V g=-G kappa q g,
```

the identity follows from `Box q=3q`. A particularly transparent
completion of the initial constraints is therefore

```text
s_ij^con=-G kappa q gamma_ij,
k_ij^con=-G kappa q_t gamma_ij/(2N),
h_ti^con=0, h_tt^con=G kappa A q.

C_perp[con]=G kappa (Delta_Sigma-2)q/2=8piG tau_nn,
C_i[con]=G kappa D_i(q_t/N)/2=8piG tau_ni.                    (19)
```

In coordinate components, set `k=G kappa`, so that `h=-k q g`.
The same ADM calculation gives explicitly

```text
E^(1)_tt[h]=k A/2
 [A q_rr+(1/r+2r)q_r+q_phiphi/r^2-2q],
E^(1)_tr[h]=k/2 (q_tr-r q_t/A),
E^(1)_tphi[h]=k q_tphi/2.                                    (19a)
```

These expressions use only `q,q_t` and their spatial derivatives.
They follow directly from (15), even before invoking a scalar evolution
equation; the KG equation is needed to equate them to `k H_tmu[q]/2`
and hence to the actual source. The apparent polar singularities at
`r=0` are interpreted through the smooth Cartesian scalar field, not by
independently specifying singular angular data.

It is not necessary to solve a new all-angle elliptic problem to exhibit
these data for this special descendant source. The data are not unique:
vacuum constraint data and proper gauge transformations can be added.
Specifying lapse, shift, a physical dressing, global homogeneous data,
and contour conditions is a further field-identification problem.

At the conformal boundary (11) gives
`V^r=O(r^-2)`, `V^t,V^phi=O(r^-5)`. Smooth scalar modes make the vector
regular at the axis in Cartesian coordinates. Thus this is a proper
asymptotic gauge transformation with fixed boundary metric and clock,
and it does not create a Brown-Henneaux charge. Both representatives
have zero boundary stress at this order. This agrees with the leading
boundary Ward identity `<T_boundary Q>=0` for the dimension-three scalar
primary. That Ward identity does not set the bulk matter correlator (9)
to zero. Proper behavior at infinity also does not make `V` vanish at a
QES or remove a finite internal-surface charge.

Equation (19) specifies what a missing initial sector must at least
supply. It is not permission to add `R_part` to an already complete
covariant propagator calculation: that could double count the same
particular solution. Initial completion and subsequent sourced evolution
must be matched in one gauge and one operator convention.

## Green Identity and the Missing Sector

For an orientation-explicit test use the current convention of the
[gauge/source review](holographic_bulk_gauge_source_review_20261004.md):
`omega_P(A,B)=delta_B theta(A)-delta_A theta(B)`,
`epsilon=Nr/sqrt(A) dt wedge dr wedge dphi`, and
`epsilon_a=i_(partial_a) epsilon`. With `E^(1)[h_i]=8piG tau_i`,

```text
d omega_P(h_1,h_2)
 =((h_1)_ab (tau_2)^ab-(h_2)_ab (tau_1)^ab) epsilon/2,

omega_P(h,Lie_zeta g)
 =-d chi_zeta(h)-zeta_b tau_h^ab epsilon_a.                    (20)
```

The vector `zeta` is held fixed in the variation. The first identity
follows by antisymmetrizing the EH first variation
`delta L=-E^ab h_ab epsilon/(16piG)+d theta`; the second is the sourced
Noether identity, with `chi_zeta=delta Q_zeta-i_zeta theta`.
On the future-oriented initial slice `epsilon_a|Sigma=-n_a dSigma`.
For a vector compactly supported away from its boundaries,

```text
Omega_P(h,Lie_zeta g)=integral_Sigma n_a zeta_b tau_h^ab dSigma.
                                                               (21)
```

A vacuum-mode fold has zero right side. The actual response gives a
nonzero result for a suitable compact normal vector, by (12)-(14).
This is a finite, gauge-test version of the obstruction. Boundary
terms must be restored in (20) when the test reaches the entangling
surface, a spatial regulator, or the AdS boundary.

Thus a minimal corrected cutting prescription must include constrained
initial data satisfying (16), together with its boundary current, in
addition to any radiative homogeneous reconstruction. A symplectic
completeness formula on the vacuum physical solution space cannot by
itself reconstruct an affine space with nonzero constraint source.
For a finite spacetime region, (20) is the requisite Green identity:
it retains source-volume and all boundary terms before any cutoffs are
removed. It does not yet identify the missing term in a particular
gauge-fixed exchange representation.

## What Appendix E Does and Does Not Settle

The archived primary text
[2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
lines 1556-1637, explicitly passes from homogeneous graviton modes in
(4.31) through the causal fold (4.36) to a full mixed commutator in (4.38).
Appendix E, lines 2426-2463, does not omit interactions: it inserts one
`T h` vertex on `0<t<s`, combines four contour terms into matter and
graviton commutators, and argues that Euclidean vertices cancel for this
causal expression. It explicitly retains Euclidean vertices for the
Wightman problem. Those are genuine distinctions.

As noted in the earlier
[operator review](holographic_bulk_constraint_operator_review_20261004.md),
the extracted informal product labels its second commutator `[h,T]`.
The free contraction of a `T h` vertex and (4.36) require `[h,h]` there.
The present obstruction does not rest on that apparent notation slip.

In a reduced-variable description with
`delta g=gamma h_free^can+G C[:T_free:]+...`,
`gamma=sqrt(32piG)`, and `H_int=gamma V_int`, the schematic leading
initial response contains

```text
i<[delta g(0),Q_H(s)]>
 =-gamma^2 integral_0^s
       <[h_free^can(0),[V_int(t),Q_0(s)]]> dt
   +G i<[C[:T_free:](0),Q_0(s)]>
   +matched dressing/contact/boundary terms.                  (22)
```

Here `Q_H(s)=Q_0(s)+i gamma integral [V_int,Q_0]` fixes the displayed
sign; spatial vertex integrations are understood. Formula (22) describes
the required distinction, not an asserted all-angle construction of the
operator `C`. Equation (19) supplies its necessary vacuum-to-composite
constraint data in this matrix element. Appendix E's interaction term
is not automatically that second term.

Nor is conservation of the untruncated bulk stress enough to discard
these issues: multiplying a conserved source by a finite time window
produces endpoint fluxes, since
`nabla_a(Theta_window tau^ab)=(partial_a Theta_window) tau^ab`.
An instantaneous lapse/shift sector, a constrained initial insertion,
or an explicit boundary current could account for them. Covariant
gauge-fixed modes can also differ from homogeneous *physical Einstein*
modes; if so, that change of domain has to be declared at (4.31)-(4.33).
The already known nonlocal Euclidean TT projector is not used as a
substitute for this independent physical-state constraint test.

## Remaining Gates and Next Discriminant

Verified here are the unprojected free-pair collapse, Weyl/spectral
normalization, causal sign, nonzero actual initial Hamiltonian source,
and the explicit source-satisfying initial representative (19). The
homogeneous-fold obstruction is rigorous under the literal physical-mode
and weak sourced-Einstein assumptions stated above.

Unresolved are the full metric operator/dressing, the contact or reduced
constraint contribution in the paper's chosen representation, and its
finite boundary current when joined to the actual Euclidean preparation.
The source-free homogeneous complement and the original contour common
limit also remain to be matched. None is settled by fitting a numerical
bare metric response or by a change of angular basis.

The smallest next discriminant is to write the initial Hamiltonian Ward
identity for the *specific* kernel used in (4.36), with its lapse/shift
and endpoint prescription retained, and test it against a compact normal
vector supported where (14) is nonzero. A result of zero identifies a
radiative-only fold, not the full (4.38) response. A result of
`8piG tau_nn` must identify which extra kernel/contact sector supplies it
and include that sector's term in the finite Green identity (20).
The parent's unprojected mode-versus-plane comparison is an independent
implementation check of the right-hand source, not a premise here.

An order-`G` rescaling or interacting mixing of the source operator does
not delay this leading test: (9) is a `G=0` stress block and (16) first
uses it at order `G`. Such a source change first changes that right side
at order `G^2`. It cannot repair the leading missing constraint sector
or prevent auditing the leading selected diagram with the fixed `J_0`.

No selected-diagram value, full SK identity, modular integral, or complete
bulk reconstruction is claimed. A failure of the literal identification
does not imply that the diagram vanishes, or that an explicitly completed
gravitational cutting prescription cannot exist.

## Read-Only Provenance

Only local archived primary material and frozen local inputs were used.
No new literature archive, numerical report, or test run was needed.
SHA-256 digests of the inspected inputs:

```text
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
docs/holographic_bulk_initial_commutator_review_20261004.md
acd657c6b61459354617ff83bbcb2eebd82125221f74565a1f134b1e85b4013a
docs/holographic_bulk_constraint_operator_review_20261004.md
3da06d78fd49df246dfc95a2f97cf1d28688e729e4d38267059d2fc3f3cd6284
docs/holographic_bulk_gauge_source_review_20261004.md
34c5ff5e6376dd4c51f10196e24c3bcc483a78f91c7ae867cdda9705e139797f
scripts/holographic_bulk_source.py
ccd9dd03e780b6f910565c969a2dd3d1216b73be6d4b3ea597d1b3caa60c0803
docs/holographic_bulk_source_argument_20261001.md
d6b3293d93775bb08392a1bba78253c16c12c2ea9c53c80d97b2707f81fc7d18
```
