# Source-operator variation, the full tensor, and the mixed metric leg

2026-10-24. Bounded analytic sidecar. Only this file is written. No agents,
numerical campaign, frozen-file edit, handoff edit, or inverse-contact
rederivation. This is an internal derivation, not external peer review.

**Result.** The direct first metric variation of the declared geodesic
operator is precisely the preparation part already included in the full
Euclidean source tensor. For the original fixed-reference probe, the
leading connected insertion and the action-source response have opposite
signs:

```text
A_b[h] := <delta_g Q_b[h]>_scalar,0 = -<P_bb,h>/2,
T_bb = -K_E,b + P_bb,             K_E,b = <T_m Q_b>_scalar,connected,
M_E,b := <h Q_b>_connected,leading = -D_E T_bb/2 = -R_E[T_bb],
partial_lambda <h>_(I_m+lambda Q_b)|_0 = -M_E,b = R_E[T_bb].       (1)
```

Thus adding an extra `D_E A_b` to a mixed leg already computed as
`-R_E[T_bb]` double counts the preparation vertex. A leg computed with
`K_E,b` alone instead needs that vertex. These statements hold for the
complete Euclidean first variation on its declared domain. They do not
identify a Euclidean inverse with a Wightman kernel or determine where
every term belongs in the selected E/L contour placement. In particular,
the Lorentzian interaction commutator is not obtained by substituting
`T_bb` for its physical stress commutator without deriving the contour
source variations.

## Scope, conventions, and actual inputs

Use the fixed minimally coupled real scalar, `m^2=-3/4`, with the original
normal weight, cap, heat kernel, fixed boundary representative, reference,
and geodesic completion. Write `O_b=O_w[g](f_b)` and

```text
Q_b[g,phi] = (O_b[g,phi]^2 - C0_bb)/sqrt(2),
L_b(X) = <phi(X) O_b>_0,
S_ab(F,G) = partial_(a F partial_b) G
           -g_ab[(grad F).(grad G)+m^2 F G]/2.
```

`T_m` denotes the canonical matter stress, `T_bb` the lambda-stripped
action-source tensor, and `P_bb` its preparation part. They are distinct.
`<T,h>` includes the invariant volume and both symmetric mixed indices.
`D_E` is the formal metric Wick inverse in actual metric variables;
`R_E[T]=D_E T/2` is the already qualified full conserved-source response.
No positivity of the Euclidean conformal metric form is assumed.

The authoritative first-variation identity and mean/crossed factors are
in the [Gaussian ledger, lines 33–69](holographic_bulk_regulated_gaussian_ledger_20261024.md),
accepted in its [review, lines 123–194](holographic_bulk_regulated_gaussian_ledger_review_20261024.md).
The geodesic operator and its explicit metric variation are in
[interior-normal results, lines 5–61](holographic_bulk_interior_normal_results_20261015.md).
The actual polarized tensor is in the
[polarization review, lines 35–88](holographic_bulk_regulated_coincidence_review_20261024.md).
The signs below use the [physical-action review, lines 44–107](holographic_bulk_physical_action_review_20261004.md),
and its two-operator Dyson derivation at lines 109–160. The
[AdS3 sewing review, lines 268–326](holographic_bulk_ads3_sewing_review_20261024.md)
separates the selected kernel identity from physical mixed-leg equalities.

Identities below can first be read on a common finite scalar/metric
regulator, with smooth metric directions and prescribed boundary data.
The continuum Euclidean response statements use the accepted full
conserved-source domain. Point metric insertions are distributional;
smear them with admissible metric tests. This does not establish a
nonlinear Gaussian measure on arbitrary rough metrics, an independently
defined inverse on each nonconserved source piece, or regulator removal.

## 1. The operator derivative is the preparation vertex

At fixed scalar field and fixed background source labels, the exact
Euclidean functional variation is

```text
delta_g Q_b[h] = sqrt(2) O_b delta_g O_b[h].                    (2)
```

For a noncommuting Lorentzian realization, the corresponding expression
is `(O_b delta O_b + delta O_b O_b)/sqrt(2)`, with the specified contour
ordering; one cannot assume the two factors commute there. Equation (2)
is the commuting Euclidean functional identity used in the ledger.

Put `N=sqrt(2pi)`, `psi=phi/sqrt(z)`, `H_MN=z^2 h_MN`. For the actual
boundary-anchored geodesic coordinates, the existing normal variation is

```text
xi^z(z,X) = z/2 integral_0^z Hzz(s,X)/s ds,
xi^i(z,X) = integral_0^z [Hzi(s,X)
                      -(z^2-s^2)partial_i Hzz(s,X)/(4s)] ds,
delta_g psi = -xi^z(partial_z psi+psi/(2z))-xi^i partial_i psi,
delta_g O_b[h] = N integral d^2X dz f_b(X) w'(z)
                  [xi^z(partial_z psi+psi/(2z))+xi^i partial_i psi]. (3)
```

The last sign follows from integration by parts in
`N integral w partial_z(delta psi)`. The endpoint term vanishes under
the already prescribed normalizable boundary conditions and upper
cutoff. It is not set to zero by assuming `w(0)=0`: that assumption is
false for the original weight. The geodesic-coordinate measure and
weight are held fixed; their coordinate transport is in `xi`.
See [normal results, lines 18–36](holographic_bulk_interior_normal_results_20261015.md).

With `psi_b=L_b/sqrt(z)`, taking the scalar expectation of (2) yields
the following explicit linear functional, before any metric inverse:

```text
A_b[h] = sqrt(2) N integral d^2X dz f_b w'
             [xi^z(partial_z psi_b+psi_b/(2z))+xi^i partial_i psi_b]. (4)
```

This expectation is a scalar one-point contraction of the varied
composite. It must not be discarded as scalar-disconnected: in
`<h Q_b>` its metric leg connects it to the external `h`. The fixed
subtraction `C0_bb` does not subtract (4).

For clarity, the radial tail multipliers acting on a leg are

```text
(U f)(z,X) = integral_z^R w'(r)[r partial_r psi_f+psi_f/2](r,X) dr,
(V f)(z,X) = integral_z^R w'(r) psi_f(r,X) dr,
(W f)(z,X) = integral_z^R (r^2-z^2)w'(r) psi_f(r,X) dr.
```

Swapping the radial integrals in (4), and retaining the original
spatial integration-by-parts prescription, gives

```text
P_bb,zz = -sqrt(2) N {f_b U f_b
                         +(1/2)div[f_b grad(W f_b)]},
P_bb,zi = -sqrt(2) N z f_b partial_i(V f_b),
P_bb,ij = 0,
A_b[h] = -<P_bb,h>/2.                                         (5)
```

These are exactly the old preparation components, not an additional
dressing tensor. Their radial definitions and support are in
[preparation-tail argument, lines 5–34](holographic_bulk_preparation_tail_argument_20261015.md).
The mixed component includes the symmetric-index factor: contraction
contains both `h_zi` and `h_iz`. Omitting this doubles or halves the wrong
vertex. At the operator level, if `delta(O_b^2)=<K_b^op,h>`, then
`delta Q_b=<K_b^op,h>/sqrt(2)` and
`P_bb=-sqrt(2)<K_b^op>_0`. This is the lambda-stripped version of
[normal results, lines 54–61](holographic_bulk_interior_normal_results_20261015.md).

Polarization supplies the check for unequal legs:

```text
C1_op(b,c)[h] = <delta O_b O_c + O_b delta O_c>
              = -<P_bc,h>/sqrt(2).
```

On the diagonal `C1_op(b,b)=sqrt(2) A_b=-<P_bb,h>/sqrt(2)`.
There is no extra identical-leg factorial in (5).

## 2. Complete covariance derivative and the insertion/source sign

Transport the scalar quadratic action to one common space, writing
`G_s=mathsf K^-1`, `O_b=ell_b phi`, and `C_g(b,c)=ell_b G_s ell_c^T`.
Here `ell_b(g)` contains the declared geodesic operator; `mathsf K(g)`
contains the minimal scalar action, measures and boundary realization.
The transpose denotes the analytic bilinear covariance, not a silently
inserted Hermitian conjugate; reflected preparations must be supplied as
their actual reflected source legs.
For one smooth metric direction,

```text
G_s' = -G_s mathsf K' G_s,
C1(b,c)[h] = ell_b' G_s ell_c^T + ell_b G_s (ell_c')^T
             -ell_b G_s mathsf K' G_s ell_c^T.                 (6)
```

This is the first derivative of the same operator expression used for
the Hessian in the [Gaussian review, lines 230–255](holographic_bulk_regulated_gaussian_ledger_review_20261024.md).
Equivalently, normalized expectation gives

```text
C1(b,c)[h] = -<O_b O_c delta I_m[h]>_connected
             +<delta O_b O_c+O_b delta O_c>,
delta I_m[h] = -<T_m,h>/2,
K_E,b = <T_m Q_b>_connected = sqrt(2) S(L_b,L_b),
C1(b,b)[h]/sqrt(2) = <K_E,b,h>/2 + A_b[h]
                   = -<T_bb,h>/2,
T_bb = -sqrt(2) S(L_b,L_b)+P_bb = -K_E,b+P_bb.                 (7)
```

The fixed-metric mean is `(C_g(b,b)-C0_bb)/sqrt(2)`. Equation (7)
therefore directly determines its linear coefficient. It also explains
why `-T_bb`, rather than `T_bb`, is the completed insertion vertex:

```text
K_E,b^eff := K_E,b-P_bb = -T_bb,
delta_g <Q_b>_g|_0 = <K_E,b^eff,h>/2.                         (8)
```

`K_E^eff` is a derivative vertex, not the bare operator correlator
`<T_m Q>`. With the inhomogeneous regulated scalar legs,
`(Box-m^2)L_b=j_b=N z^(5/2)w' f_b`, one has

```text
div K_E,b = sqrt(2) j_b dL_b = div P_bb,
div(K_E,b-P_bb)=0.                                           (9)
```

Thus the derivative construction, the actual components (5), and the
existing Ward identity agree. Conservation alone would not have fixed
the vertex's coefficient; the direct functional derivative does.

Now contract its one metric leg. For centered leading metric fluctuations,
or after taking the connected metric covariance,

```text
M_E,b = <h Q_b>_connected,leading
      = (1/2)D_E K_E,b + D_E A_b
      = (1/2)D_E(K_E,b-P_bb)
      = -(1/2)D_E T_bb = -R_E[T_bb].                          (10)
```

This is leading one-metric-contraction perturbation theory. It is not an
all-orders identity. The first two terms are separate diagrams only in
a common regulator/gauge in which those contractions are defined. The
accepted continuum inverse acts on the *full conserved* `T_bb`; its
theorem does not separately qualify `D_E K_E,b` or `D_E P_bb` as responses
to nonconserved sources. The sum in (10), and the scalar derivative
preceding it, do not require inventing such separate response theorems.

The action sign is independently fixed by the normalized source identity

```text
Z(lambda) = integral exp[-I_m-I_grav-lambda Q_b],
partial_lambda <h>_lambda|_0 = -<h Q_b>_connected.             (11)
```

At fixed background metric, the source changes the expectation of the
*total* stress through two terms:

```text
partial_lambda <T_total>_lambda|_0
   = -<T_m Q_b>_connected -2<delta Q_b/delta g>
   = -K_E,b+P_bb = T_bb.                                     (12)
```

The first minus sign is expansion of `exp(-lambda Q_b)`; the second
contribution is explicit variation of `+lambda Q_b` in the action.
The canonical response to that action source is consequently `+R_E[T_bb]`,
whereas its connected `Q_b` insertion is `-R_E[T_bb]`. This reconciles the
ledger with the physical action's positive Euclidean half vertex. It
does not change that vertex to negative or add another Wick factor two.

The double-counting test is now exact. In a regulator where the pieces
are defined, adding a second explicit source variation to (10) gives

```text
M_wrong = -D_E T_bb/2 + D_E A_b
        = D_E(K_E,b-2P_bb)/2,
M_wrong-M_E,b = -D_E P_bb/2.                                  (13)
```

There is no general reason for this error to vanish. Conversely, if the
starting mixed leg is only `D_E K_E,b/2`, its missing term is exactly
`D_E A_b=-D_E P_bb/2`. One must inspect which starting vertex was used.

## 3. A fixed reference is not the operator's metric variation

The actual `C0_bb` is a background number. Its value includes the full
radially smeared covariance, including its contact. Its interior metric
derivative in this prescription is zero. The local geodesic operator's
derivative (2) is nonzero even though the reference derivative is zero.
Nor should a derivative of the reference be silently inserted into
`C1` or `C2` of the unchanged scalar covariance. See the
[Gaussian review, lines 46–51 and 267–274](holographic_bulk_regulated_gaussian_ledger_review_20261024.md).

For a genuinely different probe with a metric-dependent subtraction
`c_b[g]`, the exact first-variation formulas would instead be

```text
Q_b^new=(O_b^2-c_b[g])/sqrt(2),
delta_g <Q_b^new> = C1(b,b)/sqrt(2)-c_b'[h]/sqrt(2),
M_E,b^new = -D_E T_bb/2 - D_E(c_b'/sqrt(2)).                  (14)
```

Here `c_b'` is a specified linear functional on metric variations and
the last contraction has that meaning. Choosing `c_b[g]=C_g(b,b)` would
cancel this entire conditional-mean derivative. It changes the source
and removes the mean-exchange mechanism; it is not a harmless way of
normal ordering the original preparation. References defined from
varying cutoff geometry require their own terms, as already excluded
from the zero-derivative claim in
[normal results, lines 87–90](holographic_bulk_interior_normal_results_20261015.md).

## 4. Finite support and where the direct vertex can be placed

For the actual ket profile,
`f_b(x,y)=chi_-(y) H_ell(x-b_x,y-b_y)` with
`ell=.16`, `GAP=tanh(.25)`, and `b_y<=-GAP`, its support has
`y<=-GAP/2`. The reflected bra has the opposite gap.
These are the original [spectral argument, lines 66–95](holographic_bulk_scalar_spectral_argument_20261024.md)
preparations. The compact set of source **centers** is not compact
support for each Gaussian boundary profile; their spatial and deep-cap
tails are retained. Nor is this source a single smear of `:O(X)^2:`:
it is the square of the already smeared linear operator.

Equations (3)–(5) locate the metric source variation explicitly. Its
metric argument lies on the radial anchor segment `0<z<R` and in the
boundary support of `f_b` (or its closure under derivatives). The moments
vanish above `R`. They generally do not vanish near `z=0`:
`P_zz=O(1)`, `P_zi=O(z)` under the stated endpoint prescription. The
geodesic lower anchor remains zero; replacing it by a finite numerical
lower wall with new zero displacement changes the operator.

For the gapped ket, `P_bb` is zero in the original Euclidean time strip
around `y=0`. This is a local source-support statement, not a statement
that its mixed field `D_E P_bb` vanishes at a metric observation outside
that strip. Propagation connects different points. The scalar stress
`K_E,b`, unlike `P_bb`, also extends outside the collar/cap source support.

A finite artificial integration box must retain every face term when
deriving (5) or using (9); the original full-space identities do not
authorize dropping flux through that box. The actual upper radial
cutoff and normalizable lower endpoint are the specified ones. A
restricted branch or fold is also a windowed source, not a new globally
conserved tensor. Its derivative has the oriented face distributions
spelled out in the [sewing review, lines 384–398](holographic_bulk_ads3_sewing_review_20261024.md).

Finally, a smooth capped source is not to be analytically continued by
evaluating its mask at `y=it`. Continue the *prepared matrix element*
with its source integral retained. The established scalar continuation
does this. It does not yet transport the full geodesic source under the
Rindler modular flow; its embedding, metric derivative, measure, profile,
and boundary labels must all be carried along. The
[spectral review, lines 174–200](holographic_bulk_scalar_spectral_review_20261024.md)
explicitly distinguishes these operations.

## 5. What follows for the actual E/L legs, and what does not

The physical-action dictionary starts with the **bare stress insertion**
and its causal discontinuity:

```text
K_E(X;b)=<T_m(X) Q_b>_connected,
K_C(Y;c_s)=i<[T_m(Y),Q_c(s)]>,     C_h=i<[h,h]>,
M_int(sigma;b)= +(1/2) integral_E D_W(sigma,X) K_E(X;b),
R_int(sigma;c_s)= -(1/2) integral_0^s C_h(sigma,Y) K_C(Y;c_s),
D_EL,int= -(1/4) integral_E integral_0^s K_E D_W K_C.          (15)
```

These are precisely the interaction contributions, with the fixed
initial observation slice used in the sewing problem; the moving-
observation lower limit and its jets have the distinctions already
derived in [physical-action review, lines 162–197](holographic_bulk_physical_action_review_20261004.md).

**Euclidean leg completion.** If the selected cap includes the original
source variation support and the continued metric kernel is defined on
that support, its direct term is

```text
M_op(sigma;b)= integral_cap D_W(sigma,Z) A_b^E(Z)
            = -(1/2) integral_cap D_W(sigma,Z) P_bb^E(Z).      (16)
```

In a common branch regulator the combined cap leg is therefore the
contraction with `(K_E-P_bb)/2`, with supports kept as in (16). The full
Euclidean identity (10) proves the source coefficient. It does **not**
by itself prove that the same kernel, domains, and integrations in (16)
are the physical contour continuation. If a parent already constructs
this leg from the complete contour covariance derivative, (16) is a
component of it, not an extra correction to add afterward.

There is a useful finite placement identity before any sewing. If the
cap-source vertex is included in the selected E/L completion, while
leaving the bulk fold interaction in (15) unchanged, its contribution is

```text
D_EL,cap-completed = D_EL,int
                    -(1/2) integral_cap integral_0^s A_b^E D_W K_C
                  = D_EL,int
                    +(1/4) integral_cap integral_0^s P_bb^E D_W K_C.
                                                                    (17)
```

The sign is fixed: the cap vertex is `A_b=-P_bb/2` and the fold vertex
is `-K_C/2`. This is a component bookkeeping identity, not an evaluation
or an assertion that the paper's bare diagram already contains it.
It is valid when the indicated contractions exist on a common finite
domain and this is their selected branch placement. If the starting
cap vertex was already `-T_bb/2`, (17)'s extra term is already present.

**Lorentzian operator term.** At a common regulator, suppose the actual
transported operator admits `Q_c=Q_c^(0)+Q_c^(1)[h]+...`, where

```text
Q_c^(1)[h] = integral dZ h(Z) V_c(Z),
A_c(Z)=<V_c(Z)>_0.
```

With the independent free algebras used in the Dyson calculation, its
direct contribution is exactly

```text
R_op(sigma;c) = i<[h(sigma),Q_c^(1)[h]]>_0
             = integral dZ C_h(sigma,Z) A_c(Z).               (18)
```

For a contour-supported source the integral and ordering in this
formula have to be realized on its actual branches; they cannot be
replaced by a guessed instantaneous endpoint. A real-time version of
`A_c=-P_cc/2` requires that very source/embedding transport. Equation (18)
is a direct operator contraction, not the interaction integral over
`0<t<s`. A constraint-induced initial mixed bracket may also exist in
the chosen physical metric realization. The free-algebra assumption
does not determine it. Such contributions must be matched once if they
are already built into a completed constrained field or contour kernel.
This is the qualification of
[physical-action review, lines 137–145](holographic_bulk_physical_action_review_20261004.md).

In particular, the physical `K_C` for the free quadratic probe is the
discontinuity of its stress Wick correlator,

```text
K_C = i sqrt(2)[S(W_+,W_+)-S(W_-,W_-)]
    = 2 sqrt(2) S(W_av,C_phiO),
W_av=(W_++W_-)/2,  C_phiO=i(W_+-W_-),                         (19)
```

with a common regulated boundary-value prescription. It is not obtained
by relabeling the action-source `-sqrt(2) S+P` as a physical correlator.
See [spectral review, lines 178–200](holographic_bulk_scalar_spectral_review_20261024.md).

An implementation-independent way to prevent this relabeling error is
to differentiate the original scalar functional on each contour branch
before taking any discontinuity. For finite branch coordinates `h_alpha`
in an exponent `exp(-I_C)`, let
`I_C=phi^T mathsf K_C[h] phi/2`, `G_C=mathsf K_C^-1`.
All Lorentzian `i` factors, orientations and tensor continuations belong
in this quadratic form and the continued `ell_b[h]`. Then

```text
V_b,alpha = (1/sqrt(2)) partial_(h_alpha) C_C(b,b)
 = (1/sqrt(2))[(partial_alpha ell_b)G_C ell_b^T
       +ell_b G_C(partial_alpha ell_b)^T
       -ell_b G_C(partial_alpha mathsf K_C)G_C ell_b^T],
<h_a Q_b>_connected,leading = sum_alpha D_C,a alpha V_b,alpha. (20)
```

The fixed reference has no term here. Equation (20) is a finite Gaussian
identity, not a construction of the physical `D_C`. It shows exactly
where each direct source derivative belongs, alongside its action
derivative, and why a further `delta Q` term would repeat it. Splitting
the sum into E, forward, backward and join pieces must retain the two
`partial ell` terms, including the transported geodesic embedding. This
is the appropriate input to the parent's contour derivative residual;
it does not solve that residual or supply an unknown metric kernel.

The original gapped source excludes a direct cap-source vertex exactly
at the untransported initial slice. It does not prove vanishing of all
constraint or ordering contacts of bulk vertices, nor decide whether
they lie in E/E, E/L, L/L, or joins. The complete inverse contact and its
sewing remainder are already distinguished in the
[sewing review, lines 252–326](holographic_bulk_ads3_sewing_review_20261024.md).
No independent inverse-contact calculation is needed for this result.

## 6. Exact finite algebra check and disposition

A one-scalar, one-metric-coordinate check was evaluated symbolically
in memory with SymPy; no file or numerical campaign was created. Let
`<phi^2>=v`, `<h^2>=d`,
`I_m=phi^2/(2v)+h k phi^2/2`, `O_h=(l+h a)phi`,
and `Q_0=(l^2 phi^2-l^2 v)/sqrt(2)`. To first order in `h`,

```text
C1 = 2 l a v - k l^2 v^2,
K_E = -sqrt(2) k l^2 v^2,
A = sqrt(2) l a v,
P = -2 sqrt(2) l a v,
T = -K_E+P = -sqrt(2) C1,
M = -d k l^2(3v^2-v^2)/(2sqrt(2)) + d A
  = d C1/sqrt(2) = -d T/2.                                  (21)
```

Six exact polynomial residuals simplified to zero: covariance/source
normalization; mixed/full-source identity; bulk-plus-direct decomposition;
source-response sign; the error from adding the direct term twice; and
the change `-d c'/sqrt(2)` for an explicitly varying reference. This tests
only Wick/factor bookkeeping; it is not a scalar field, contour, domain,
gravity kernel, or entropy validation. The direct derivation (3)–(7)
provides the actual source-specific content missing from that toy check.

The following reproduces the same six bookkeeping identities directly
from (21), with a symbolic reference derivative `cr`:

```python
import sympy as s
l, a, v, k, d, cr = s.symbols("l a v k d cr")
r = s.sqrt(2)
C1 = 2*l*a*v - k*l*l*v*v
K = -r*k*l*l*v*v
A = r*l*a*v
P = -2*A
T = -K + P
M = -d*k*l*l*(3*v*v-v*v)/(2*r) + d*A
residuals = [C1+T/r, M+d*T/2, M-d*(K/2+A),
             -M-d*T/2, d*(K-2*P)/2-M+d*P/2,
             (M-d*cr/r)-d*(C1-cr)/r]
assert all(s.simplify(x) == 0 for x in residuals)
```

**Concrete advance:** (4)–(12) identify the exact original geodesic-source
vertex in the physical insertion dictionary, with its sign and
normalization. They exclude the proposed Euclidean repair of adding an
explicit dressing to a response that already uses `T_bb`. Equation (17)
fixes the sign and factor of that vertex if the starting selected cap
leg instead used the bare stress correlator. Equation (20) gives a
finite branch-derivative bookkeeping test for the parent's candidate.

**Remaining obstruction:** the full Euclidean derivative does not
specify the transported geodesic-source derivative and constrained
metric kernel on every branch, nor its joins and physical Cauchy data.
That requires an actual common-contour prescription and its selected
source-contracted comparison. No zero or nonzero value of the sewing
remainder follows from (1); no QES surface, missing matter term,
renormalization, unfitted replica comparison, or new physics is claimed.
