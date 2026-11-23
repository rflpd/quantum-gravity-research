# Independent Fixed-Cap and Euclidean Exchange Review

October 4, 2026. Bounded independent analytic audit. The only file written
is this document. No parent quadrature, source script, report, test suite,
or agent was run. The symbolic checks below ran in memory.

## Findings That Change the Next Calculation

The Euclidean inverse theorem does not alone identify the fixed-cap mixed
leg in Figure 4(a) with the analytic field `3G H_L[F]`. With the conventions
below, its exact regulated Ward reduction has the additional join

```text
h_cap(y) = 3G { H_L[F](y) + J_F(y) },
J_F,mn(y) = integral_Sigma rho d rho dY
             C2_mn{}^{t b}(y;0,rho,Y) partial_b F_L(0,rho,Y).       (1)
```

Here `C2=i(U_upper-U_lower)` is defined by the actual complete covariant
kernel's cap boundary values, with both legs in Lorentzian components.
It does not assume a canonical homogeneous-Einstein mode representation.
Equation (1) is a removed-boundary statement only when its indicated
distributional limits exist; the finite-domain formula (5) is exact
without that extra assertion. No calculation here proves `J_F=0`, or
proves it nonzero for the parent's particular compact source. Dropping it
is an additional, presently unproved step. Time reflection of the source
alone does not remove its spatial-gradient terms.

There is a positive result for the separate Euclidean topology. Disjoint
smooth sources and the complete kernel's invariant norm bound give an
absolutely convergent double exchange. This supplies a sufficient
justification for the last integration-order swap, beyond the single-leg
inverse theorem. In the declared bulk-only source prescription this gives
the off-diagonal Euclidean coefficient `9G/8` for `Q=:OO:` (`9G/16` for
`Q/sqrt(2)`). It says nothing about extracting Figure 4(a) by continuing
that unlabelled power law. Point-source absolute convergence remains false.

## Inputs and Diagram Labels

Read the current opening of [research state](RESEARCH_STATE.md), the final
two sections of the [Ward review](holographic_bulk_ward_review_20261004.md),
the [inverse argument](holographic_bulk_inverse_argument_20261004.md), and
the sign/domain qualifications in the
[causal review](holographic_bulk_causal_review_20261004.md).
The primary reference is the archived
[2512.11754v2 text](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
equations (4.25)-(4.30) and (4.40)-(4.44), also available in the
[versioned primary article](https://arxiv.org/html/2512.11754v2).

Equation (4.30) integrates one vertex over `0<tau_x<2pi` and the other
over the oriented interval `0<t_y<s`. Equation (4.40) instead integrates
both vertices over the full Euclidean circle at parameter alpha.
Equation (4.41) labels regular/excess placements separately. The second
term, called T2 there, becomes Figure 4(a) through (4.42)-(4.44). This T2
label is unrelated to the unit-normalized composite also named T2 locally.
The displayed last line of (4.44) has a suppressed/mismatched propagator
time argument; (4.30) fixes its dependence on the integrated `s_y`.

We use the fixed-cap expression at alpha=1 after retaining that placement
label. The pure-AdS inverse theorem is not being applied to the alpha>1
excess region. Nor is an interchange of the alpha limit with every other
boundary limit proved here.

## Conventions and Source Domain

Set the AdS radius to one and write

```text
N=rho^2-1,
ds_E^2=N d tau^2+d rho^2/N+rho^2 dY^2,
ds_L^2=-N dt^2+d rho^2/N+rho^2 dY^2,
tau=i t, beta=2pi, sqrt(g_E)=sqrt(-g_L)=rho,
H[F]_ab=(nabla_a nabla_b-g_ab)F,
K_Q=3H[F]/(16pi), G_E=32piG G2.
```

Products are complex bilinear, not Hermitian. The chosen G2 is the
complete, trace-reconstructed fastest Landau TT inverse qualified by the
previous inverse audit. Isolated scalar/gauge branches must not replace
it in coincidence or volume integrals.

For the cap calculation take a smooth compact Euclidean boundary source
J1 whose support has a positive distance from both joins, with the
boundary measure/conformal weights already included in J1. Put
`F=integral J1(b) f(X|b)`, using the previously fixed dimension-three
scalar kernel. F and its continued derivatives agree at the two sides
of the source-free join. This is the source class needed below; arbitrary
distributions at the joins require extra endpoint terms.

First keep `1+delta<rho<R`, `|Y|<L`, a cap endpoint regulator, and the
complex ordering regulators. Observation points lie in a compact
interior part of the Lorentzian wedge. Form identities with these
regulators before taking boundary values. The real-time external leg can
subsequently be tested against smooth compact `j2(s,Y2)`; `s` remains an
oriented variable, including negative values. No sharp causal-product
or horizon limit is justified simply by spatial disjointness of sources.

## Fixed-Cap Ward Reduction and Sign

Let `U_mn{}^{ab}(y;x)` be G2 with observation indices mn already converted
to Lorentzian covariant indices and source indices ab Euclidean
contravariant indices. Fix y and suppress mn temporarily. TT in x gives

```text
U^{ab} H_E[F]_ab = nabla_a(U^{ab} partial_b F).                    (2)
```

No equation of motion for U is used. At finite regulators, with
`V_E^a=U^{ab} partial_b F`, Stokes gives

```text
I_cap = integral_cap dV_E U^{ab} H_E[F]_ab
      = B_spatial + integral d rho dY rho
          [V_E^tau(beta-eta)-V_E^tau(eta)].                       (3)
```

`B_spatial` includes both rho faces and both Y faces, with their actual
orientations. It is not just a conformal-boundary term until the other
faces have been controlled. The plus sign on the upper time face and
minus sign on the lower time face follow directly from coordinate
Stokes; no choice of a timelike unit-normal convention enters (3).

The Wick factors are material. For source indices converted to L,

```text
partial_tau F_E=-i partial_t F_L,
U_E^{tau tau}=-U_L^{tt},
U_E^{tau i}=i U_L^{ti}, U_E^{ij}=U_L^{ij},
V_E^tau=i U_L^{t b} partial_b F_L.                               (4)
```

Each covariant observation time index additionally multiplies the
Euclidean component by i. The displayed source-index rules already
include the change of metric when indices are raised. A scalar-only
continuation followed by Euclidean index raising would give the wrong
flux. There is no extra i in the original real Euclidean cap measure.

Consequently the precise regulated formula is

```text
I_cap,mn = B_spatial,mn
  + i integral d rho dY rho
      [(U_L,mn{}^{t b} partial_b F_L)_upper
       -(U_L,mn{}^{t b} partial_b F_L)_lower].                    (5)
```

At zero join width, F has common initial data, so define

```text
C2_mn{}^{ab}(y;sigma)
   := i[U_L,mn{}^{ab}(y;beta^-,sigma)
        -U_L,mn{}^{ab}(y;0^+,sigma)].                            (6)
```

Equations (5)-(6) give the PLUS join in (1). On the source-free join,
`rho d rho dY` is the lapse times the spatial measure. Replacing it by
`sqrt(gamma) d rho dY` without the lapse changes the formula.

In the same radial boundary prescription as the inverse theorem, the
conformal-boundary flux is `H_L[F](y)`: its finite term is the continuation
of the G2 radial tail contracted with the smooth boundary source. The
source's gap from the joins keeps this boundary contraction away from
the Lorentzian boundary cut at a fixed compact set of observation points.
The small polar tube at rho=1 vanishes for regular fields in the regular
Euclidean chart; the Y edges require the compact-source decay already
used in the inverse/boundary analysis. At finite complex regulators
these reductions are legitimate. A final distributional limit of the
join integral remains a task, particularly under the later causal fold.
Keeping `B_spatial` in (5) avoids assuming any uncontrolled limit.

Since `h_cap=(1/2) integral G_E K_Q=3G I_cap`, (1) follows with these
qualifications. For a reflection-symmetric F, `partial_t F_L(0)=0`, but
`C2^{t rho} partial_rho F + C2^{tY} partial_Y F` still occurs. A proof of
vanishing must address those contracted distributions.

### Which Causal Ordering Appears

Continue the observation through the excess side, `tau_y=beta+0^++it`.
In standard positive-Euclidean-time ordering the upper source endpoint
gives `W^>(y,sigma)` and the lower gives `W^<(y,sigma)`. Thus (6) is the
physical observation-first `i(W^>-W^<)`, if this covariance has the
corresponding operator realization. This is only an ordering convention;
it is not a proof of that realization for the constrained TT kernel.

The archive's literal first argument in (4.26)/(4.28) is
`i(s_x+i epsilon)=-epsilon+i s_x`. Its printed difference is the negative
of the standard physical first-argument commutator convention, as the
earlier causal review already notes. Keep (6) as the definition when
translating. Writing just `C_G(0,y)` without its ordering would obscure
an additional minus sign relative to `C_G(y,0)`.

## Exact Scalar Check of the Continuation Issue

This is a closed-form thermal scalar inverse check, not a rerun of the
parent's finite matrix/Dyson-fold tests. For `omega>0`, let

```text
n=1/(exp(beta omega)-1),
g_beta(v)=[(n+1)exp(-omega v)+n exp(omega v)]/(2 omega),
                                                     0<Re(v)<beta.
```

It is the periodic Green function of `-partial_tau^2+omega^2`. With a
constant forcing, integrating the periodic Euclidean convolution first
gives `I_E(x)=1/omega^2`, whose analytic continuation is constant. But
holding the cap and its mixed ordering fixed gives exactly

```text
I_fixed(t)=integral_0^beta d tau g_beta(tau-it)
         =cos(omega t)/omega^2,
i[g_beta(beta^- -it)-g_beta(0^+ -it)]=sin(omega t)/omega,
AC[I_E](t)-I_fixed(t)
         =integral_0^t du sin(omega(t-u))/omega
         =(1-cos(omega t))/omega^2.                              (7)
```

The missing piece is a causal continuation/interaction segment. The two
answers even share their value and first derivative at t=0. Agreement
of initial values or smoothness of the integrated Euclidean answer
therefore cannot establish equality at finite t. This example does not
evaluate the tensor join in (1); its forcing and differential operator
are intentionally simpler. It refutes only the proposed general
interchange of continuation and fixed-contour integration.

## Selected, Source-Contracted Contour Formula

Use physical `K_C(y;b2)=i<T(y)Q(b2)-Q(b2)T(y)>` with its indicated
ordering, including Wick factors. In the local canonical convention
`S_int=+(1/2) integral h T`, the anchored Dyson vertex is

```text
delta Q(s)=-(i/2) integral_0^s dV h(y)[T(y),Q(s)]
          =-(1/2) integral_0^s dV h(y) K_C(y;s)
```

when contracted with its free external leg. Restoring both canonical
half-vertices, the specified placement with Q1 at the cap vertex is

```text
D_a[J1;b2] = -(1/4) integral_cap dV_x integral_0^s dV_y
                    K_Q[J1]^{ab}(x) G_E,abmn(x;y) K_C^{mn}(y;b2)
           = -(1/2) integral_0^s dV_y h_cap,mn[J1](y) K_C^{mn}(y;b2)
           = -(9G/(32pi)) integral_0^s dt d rho dY rho
                    {H_L[F](y)+J_F(y)} : H_L[c_f(y;b2)].         (8)
```

Here `c_f=i(f^>-f^<)` has bulk-time-first ordering and
`K_C=3H_L[c_f]/(16pi)`. With the paper's literal, oppositely ordered
discontinuity, the first line has a plus sign and `K_C,printed=-K_C`.
This explains how to translate the sign; no fitted sign is used.
The equation restores the explicit normalization of the local action,
rather than reading a factor of 1/4 from the schematic printed (4.30).

The external contraction with `j2(s,Y2)` is performed on (8) before
removing causal regulators. All products and oriented time endpoints
must inherit the SAME contour prescription; multiplying unrelated sharp
boundary-value distributions is not a definition. A compact smooth
external smear does not on its own prove every remaining product exists.
For finite radial/time regulators (5) supplies the corresponding formula
with `B_spatial+join` instead of `H_L[F]+J_F`.

Equation (8) retains the second term's placement label from (4.41).
Replacing its cap leg by `3G H_L[F]` would discard the explicit term
`-(9G/(32pi)) integral J_F:H_L[c_f]`. Whether that term cancels, combines
with a radial/constraint contribution, or survives is the next bounded
question. No homogeneous Einstein Fock cut was inserted. Q1 and Q2
unit-normalization divides (8) by two. A source-preparation variation
also has its separate source minus sign; that sign is not included in
this Q-Q diagram formula.

## Disjoint Euclidean Sources and the Last Swap

Here the sources J1,J2 are instead both smooth compact Euclidean boundary
sources, with disjoint supports separated by a positive distance on the
compactified boundary. Write `Hi=H[Fi]`. Define the common exhaustion

```text
B_epsilon = integral_Mepsilon dV H1:H2,
D_epsilon = integral_Mepsilon dV_x integral_Mepsilon dV_y
                         H1(x):G2(x,y):H2(y).                   (9)
```

At finite epsilon these are different integrals. Inserting the full
inverse theorem inside (9) before controlling its cutoff error would
not be justified by pointwise convergence alone. The following norm
bound supplies that missing control for this source class.

### Complete-Kernel Bound

Use the invariant tensor norm in Euclidean orthonormal frames and the
geodesic distance r. The complete invariant kernel satisfies

```text
|G2(x,y)| <= C/r                         (0<r<=1),
|G2(x,y)| <= C(1+r) exp(-2r)             (r>=1).                  (10)
```

This bound follows from the very coefficient reconstruction used by the
inverse audit, not an assumption about the falloff of a physical graviton.
In its variable `x=cosh^2(r/2)`, the audited fastest solution has
`g=a x^-3+O(x^-4 log x)`, with termwise derivative bounds from the regular
singular expansion. Each reconstructed coefficient involves at most
`x^4 g''`, `x^3 g'`, `x^2 g`. Their potentially x^-1 leading terms cancel.
All five coefficients are therefore `O(x^-2 log x)`. The geodesic unit
vectors and parallel transport tensors have bounded orthonormal norms.

Near coincidence `g=a0/r+O(1)` with a regular next expansion. Substitution
in the complete reconstruction gives only 1/r singularities. The checked
residues of `(G1,G2,G3,G4,G5)` are
`a0*(-1/12,-1/4,-1/12,5/12,1/4)`; no r^-3 or r^-5 remains. Smoothness on
the intervening compact interval completes (10). The symbol G2 in this
five-coefficient list means its second coefficient, not the whole kernel.
The trace-corrected coefficient is essential throughout.
The coefficient formulas used here are independently replayable below;
their local implementation is
[tensor_coefficients](../scripts/holographic_bulk_inverse.py). No invocation
of that module is needed for the algebra check.

### Absolute Double-Integral Estimate

In a boundary collar with defining function z, the known smooth-source
expansion implies `|Hi|=O(z)` in orthonormal norm. A fixed positive
distance from the support of Ji improves this to `O(z^3)`.
Cover the compact boundary with finitely many such charts. For nearby
boundary positions x,y, disjoint supports guarantee at least one of the
two tensors has the improved bound, uniformly after slightly enlarging
the two disjoint source neighborhoods.

For the distant-geodesic part in a Poincare chart, put
`u=x_parallel-y_parallel`, `A=z^2+w^2`. Equation (10) implies

```text
|G2| <= C (zw)^2/(A+|u|^2)^2
                  [1+log((A+|u|^2)/(zw))].                      (11)
```

For tangentially separated points, both tensors may use their weaker
bounds. The volume-weighted product is then bounded by a constant times
`1+|log z|+|log w|`, which is integrable in dz dw.
For nearby boundary positions, one possible product is `|H1 H2|<=C z w^3`.
Multiplying by `dV_x dV_y ~ z^-3 w^-3 dz dw d^2x d^2u` and integrating
the right side of (11) over u gives a bound proportional to

```text
w^2/(z^2+w^2) [2+log((z^2+w^2)/(zw))] dz dw.                    (12)
```

The reversed choice gives the same expression with z and w interchanged.
Both are integrable: the rational factor is at most one and the log is
bounded by a constant plus `|log(z/w)|`. The exact transverse moment used
here is `pi (zw)^2 [2+log(A/(zw))]/A`.

The remaining region r<1 has w comparable to z and bounded hyperbolic
separation. Its `1/r` singularity is locally integrable in three bulk
dimensions. With one tensor normalizable in this boundary neighborhood,
its radial bound is `C z dz`. Compact interior regions cause no issue.
Equivalently, the r<1 contribution to the transverse norm integral is
`O(z^2)` when w is comparable to z, and is absent otherwise. It can be
included in the same right side as (12), after enlarging its constant.
Thus, for fixed disjoint smooth sources,

```text
integral dV_x dV_y |H1(x)| |G2(x,y)| |H2(y)| < infinity.          (13)
```

This is stronger than the conditional signed point-source argument.
Fubini and dominated convergence now identify any common or independent
radial exhaustions with the iterated integral. Using the already qualified
single-inverse identity for smooth J2 gives

```text
lim D_epsilon = integral H1:(G2 H2) = integral H1:H2
             = lim B_epsilon.                                  (14)
```

The bilinear itself is absolutely integrable for these sources: near a
source support its norm density is `O(z dz)`. Its Ward boundary evaluation
is the one in the prior review: at support J2 use
`H1_zz=8z a1+O(z^3)` and `partial_z F2=-pi J2/(2z^2)+O(1)`.
The outward lower-boundary flux tends to `4pi J2 a1`; the opposite source
neighborhood and mixed-index term give zero. Consequently

```text
lim B_epsilon = 4pi integral d^2b1 d^2b2
                          J1(b1)J2(b2)/|b1-b2|^6.               (15)
```

Equations (10)-(13) are the independent analytic addition to the earlier
conditional argument. They justify the last swap on this domain; no
numerical bilinear control alone would have done so. The constants depend
on the fixed source separation and smooth profiles. They are not uniform
under a delta-function source limit. Extracting the off-diagonal
distributional kernel from (15) is permitted; asserting absolute
convergence of its point-source bulk representative is not.

Restoring the canonical factor from the earlier topology audit,

```text
D_s,E[J1,J2] = (1/4)*(3/(16pi))^2*(32piG) * lim D_epsilon
            = (9G/8) integral J1(b1)J2(b2)/|b1-b2|^6.             (16)
```

The two assignments, expansion factorial and scalar Wick factors are
already included in the factor 1/4 and K_Q definitions. There is no new
factor from symmetrizing (14). For unit composites (16) is halved.
This is the specified Euclidean s topology in the minimal source scheme,
not a full interacting two-point function or anomalous dimension.
An extra finite metric-source vertex, changed composite normalization, or
other exchange topology is outside (16). Disjoint supports remove the
need to choose a coincident contact extension; they do not fix every
possible operator normalization convention.

## Independent Symbolic Checks and Limitations

In-memory SymPy computations checked the following, without importing or
executing parent numerical modules:

1. Substitution of the temporal index factors in (4) gave zero residual
   for `V_E^tau-i U_L^{tb} partial_b F` with independent tensor entries.
2. Differentiating the elementary exponential primitive of g_beta and
   evaluating its cap endpoints gave zero residual for (7). The endpoint
   discontinuity also gave zero residual against `sin(omega t)/omega`.
3. Inserting `g=a/x^3+(b log(x)+c)/x^4` into all five corrected coefficient
   formulas gave leading x^-2 coefficients `b*(-1,1,1,1,1)/3`. Inserting
   `g=a0/r+b0+c0 r` gave the five coincidence residues quoted above.
   These are asymptotic algebra checks; the existence of these expansions
   comes from the qualified complete-kernel formula and its radial ODE.
4. Differentiating `-(2+log((A+v)/B))/(A+v)` gave exactly
   `(1+log((A+v)/B))/(A+v)^2`; its endpoint difference is
   `[2+log(A/B)]/A`. Polar integration supplies the pi in (12).
5. The half-vertex normalization simplified exactly to `9/(32pi)` before
   the Ward factor 4pi and Newton's G were restored.

The first direct symbolic integration of the oscillator printed a generic
Piecewise expression, whose nondegenerate positive-frequency branch had
zero residual. A subsequent temporary substitution `q=exp(beta omega)`
was incompletely applied and left a nonzero-looking symbolic expression.
The final check retained the exponential relation explicitly, evaluated
the primitive, and simplified to zero. Neither intermediate expression
was treated as physics evidence. The transverse integral was likewise
verified through its elementary primitive after the integrator returned
an unnecessarily complicated special-function expression.

The strongest selected-diagram result here is (5), and its source-gapped
form (8) with the join retained. Establishing the actual causal join's
removed-regulator contraction is the next action. The Euclidean bound
supports the separate parent bilinear benchmark and its exchange
interpretation on the disjoint smooth domain. Neither result proves the
full SK construction, a homogeneous-mode factorization, a cancellation
with the HW surface term, or completion of the selected diagram.

## Replayable Algebra

This standalone block records the independent calculations with exact
arithmetic. It uses SymPy only and writes no files. Its assertions pass;
the printed lists reproduce the asymptotic coefficients used in (10).

```python
import sympy as s

w, beta, t, tau = s.symbols('w beta t tau', positive=True)
n = 1/(s.exp(beta*w)-1)
W = ((n+1)*s.exp(-w*(tau-s.I*t))
     + n*s.exp(w*(tau-s.I*t)))/(2*w)
P = (-(n+1)*s.exp(-w*(tau-s.I*t))
     + n*s.exp(w*(tau-s.I*t)))/(2*w**2)
assert s.simplify(s.diff(P, tau)-W) == 0
cap = P.subs(tau, beta)-P.subs(tau, 0)
assert s.simplify(s.expand_power_exp(cap)
                  - s.cos(w*t).rewrite(s.exp)/w**2) == 0
cut = s.I*(W.subs(tau, beta)-W.subs(tau, 0))
assert s.simplify(s.expand_complex(cut-s.sin(w*t)/w)) == 0

Ttt, Ttx, Tty, ft, fx, fy = s.symbols('Ttt Ttx Tty ft fx fy')
VE = (-Ttt)*(-s.I*ft)+(s.I*Ttx)*fx+(s.I*Tty)*fy
assert s.expand(VE-s.I*(Ttt*ft+Ttx*fx+Tty*fy)) == 0

v, A, B = s.symbols('v A B', positive=True)
primitive = -(2+s.log((A+v)/B))/(A+v)
assert s.simplify(s.diff(primitive, v)
                  - (1+s.log((A+v)/B))/(A+v)**2) == 0
assert s.simplify(s.limit(primitive, v, s.oo)-primitive.subs(v, 0)
                  - (2+s.log(A/B))/A) == 0

def coefficients(x, g, gp, gpp):
    d = x*(x-1)
    g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
    g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
    g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
    g5 = -(x-1)*(x*x*(x-1)*gpp/3
                 + x*(8*x-5)*gp/3+(4*x-1)*g)
    return (g1, 4*g5-3*g4, g3, g4, g5)

x, a, b, c = s.symbols('x a b c', positive=True)
g = a/x**3+(b*s.log(x)+c)/x**4
large = [s.limit(x*x*q, x, s.oo)
         for q in coefficients(x, g, s.diff(g, x), s.diff(g, x, 2))]
assert large == [-b/3, b/3, b/3, b/3, b/3]
print('large-distance coefficients:', large)

r = s.symbols('r', positive=True)
x = (1+s.cosh(r))/2
g = a/r+b+c*r
gp = 2/s.sinh(r)*s.diff(g, r)
gpp = 2/s.sinh(r)*s.diff(gp, r)
small = [s.limit(r*q, r, 0) for q in coefficients(x, g, gp, gpp)]
assert small == [-a/12, -a/4, -a/12, 5*a/12, a/4]
assert s.Rational(1, 4)*(3/(16*s.pi))**2*32*s.pi == 9/(32*s.pi)
print('coincidence residues:', small)
print('all independent algebra assertions passed')
```

## Final Parent Addendum and Freeze

Parent-reported results received after acceptance of this review; these
numerical calculations were not independently rerun here. The parent
reports 20 focused tests passing and the exact-recurrence replacement
agreeing with 60-digit references at approximately 5e-14. The proposed
stable delta-polynomial implementation's expected sub-1e-14 accuracy is
not recorded here as a completed check. The original failed 64-node
quadrature branch remains retained.

The finest 32x64 disjoint-source grid gives cross norm
`1.7952953845512268e-6`, versus frozen `1.7952953881568917e-6`
(relative difference 2.01e-9), and bilinear limit
`2.2560347164519186e-5`. Reported finite-cutoff bilinears are:

| Cutoff | Bilinear | Relative Error Against Limit |
| --- | --- | --- |
| 0.1 | 2.264886991142963e-5 | 0.00392382 |
| 0.05 | 2.2543236708389032e-5 | 0.000758431 |
| 0.02 | 2.255913224543331e-5 | 0.00005385197 |

The parent reports a 20-to-32 source-grid relative change of 7.8e-6,
passing its 1e-5 threshold. These are bilinear/source controls. The
common-cutoff double-inverse qualification follows analytically from
(10)-(14); no direct six-dimensional exchange integration is claimed.

Review frozen after this addendum. The next selected-contour task is the
actual distributional contraction of J_F, retaining its ordering and
boundary terms. It must not be assumed zero. The selected-diagram
completion flag remains false.
