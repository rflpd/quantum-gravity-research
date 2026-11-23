**Finite-T interacting mixed contour: independent feasibility review**

2026-10-24. Bounded analytic/code review in `/home/rfl/jwst`. Only this
document was written. No interacting value, source quadrature, primary
target, production calculation, or frozen-input modification was performed.

**Decision: GO for a branch-preserving complex Mellin adapter and a bounded
six-configuration check. NO-GO for launching the full finite-T source
integral through the existing numerical API.** The existing all-channel
tree amplitude is the appropriate input in its fixed-physical-dimension
scheme. It is not missing. Its numerical wrappers and positive-real error
budget do not implement the actual four-leg problem. The source margins
are sufficient to prove an absolute-convergence domain for this particular
tree inverse, including its three channels and modular endpoints, as
derived below. That result is weaker than an interacting operator-entropy
reconstruction or a justified derivative of a finite-G entropy family.

The parent reports the completed same-angle primary benchmark
`Q1(pi/4)=0.12264401624268727`, with 12 gates and 3 replay checks passing.
This is parent-supplied status, not an independent evaluation here. The
parent's status correction and branch index own that result. No part of
the proposed next task repeats it.

The overlap check matters. The October 1 Mellin argument/review already
supplies the complete seed, regular term, crossed leading-pole correction,
three pairings, and Ward normalization. The moving-map review already
requires opposite chiral boost directions and derives positive-real
off-diagonal invariants. The October 24 wavepacket review, especially its
signed-flow addendum at line 358, already fixes the four labelled locations
used below. Its earlier sections already construct the free modular L2
vector under the stated GFF reconstruction assumptions. None of those is
claimed as a new derivation here. The additional work is their explicit
four-independent-leg Mellin interface and a phase-sensitive tree bound.

Keep `D=3/2`, `alpha=pi/4`, fixed physical dimension, unit external
two-point normalization, and the October 1 zero-independent-finite-quartic
prescription. Keep the original cylinder source fixed. The corrected
order-G note already explains why this convention is legitimate and
distinct from the older fixed-bare-mass benchmark. No mass conversion is
computed or needed within this branch.

For each independent source label `a=(t_a,phi_a)`, reuse exactly

```text
zeta_a = exp(-T-t_a+i phi_a),   0<t_a<2,
R = tan(alpha/2),  w_a = i(zeta_a-1)/(zeta_a+1),
eta_a = (R+w_a)/(R-w_a),   u_a=log|eta_a|,  theta_a=-arg eta_a,
f(zeta) = 1-2 cos(alpha) zeta+zeta^2,
dnu_a = [j(t_a) exp(-D t_a)/I(D)] dt_a dphi_a/(2pi)
        * (2 sin(alpha))^D/|f(zeta_a)|^D.
```

This is the original source measure divided by the known primary
amplitude `b0=exp(-DT)I(D)`. Reflection is
`zeta -> 1/conjugate(zeta)`; it gives the same real measure for an
independently integrated bra endpoint. It does not identify bra and ket
integration variables. No additional coordinate integration Jacobian is
introduced while the variables remain `t,phi`.

Set `sigma=2pi s`, with precisely
`rho^(is)O(theta)rho^(-is)=O(theta-i sigma)`. Choose the first copy as
flowed and label the operators in the `12-34` prefactor convention:

| Leg | Source label | Spatial coordinate | Thermal angle Theta |
| --- | --- | --- | --- |
| 1, upper flowed | i | u_i | pi+theta_i-i sigma |
| 2, lower flowed | j | u_j | pi-theta_j-i sigma |
| 3, upper unflowed | k | u_k | theta_k |
| 4, lower unflowed | l | u_l | -theta_l |

Angles are continued from their ordered Euclidean values at `s=0`; labels
are not an assertion of increasing angular order. At `s=0` their cyclic
order is `2,3,4,1`. The four gaps are

```text
theta_j+theta_k-pi,   2pi-theta_k-theta_l,
theta_i+theta_l-pi,   2pi-theta_i-theta_j.
```

They agree with the powers in the modular trace for independent
`a=theta_i/(2pi), b=1-theta_j/(2pi)` and primed `k,l`. In particular,
neither `j=i` nor `l=k` is imposed.

Define `A_a=exp(u_a+i theta_a)`, `B_a=exp(u_a-i theta_a)`. The two
chiral plane coordinate arrays are exactly

```text
xi       = (-exp(sigma) A_i, -exp(sigma) B_j, A_k, B_l),
xi_tilde = (-exp(-sigma) B_i, -exp(-sigma) A_j, B_k, A_l).

z_plus  = xi12 xi34/(xi13 xi24),
z_minus = xi_tilde12 xi_tilde34/(xi_tilde13 xi_tilde24),
U = z_plus z_minus,   V = (1-z_plus)(1-z_minus).
```

At real nonzero `s`, `xi_tilde` is not the conjugate of `xi`. Retain the
coordinate-level opposite boost directions even if a symmetric limit
hides a mistake in the reduced cross-ratios. Here `u_a` is a spatial
coordinate, `s` is modular time, and `U,V` are Mellin invariants.

An equivalent interface avoids exponentiating large boosts. Define

```text
d_ab = 2[cosh(u_a-u_b)-cos(Theta_a-Theta_b)],
d_ab = (xi_a-xi_b)(xi_tilde_a-xi_tilde_b)/exp(u_a+u_b),
U = d12 d34/(d13 d24),   V = d14 d23/(d13 d24).
```

The last identity also proves the thermal conformal prefactor. With
branches continued from `s=0`, the four-point function is

```text
<O1 O2 O3 O4>_thermal = d12^(-D) d34^(-D) F(U,V).
```

The unflowed intrapair denominators are positive and independent of `s`:
`d12=2[cosh(u_i-u_j)-cos(theta_i+theta_j)]`, and similarly for `d34`.
Put `Zbar=integral dnu_i dnu_j d12^(-D)`. Then the correct formal tree
coefficient is

```text
Cbar_1(T,s) = integral dnu_i dnu_j dnu_k dnu_l
                 d12^(-D) d34^(-D) F1(U,V; continued sheet),

Q1_tree(T) = [1/(2 Zbar^2)] integral_R ds w(s) Cbar_1(T,s),
w(s) = pi/[2 cosh^2(pi s)].
```

All four measures and the two-point prefactors remain inside the source
integral. Dividing the correlator by two pointwise bilocal norms, or
averaging `F1` with the raw product of four source measures, would change
the observable. One may equivalently use two normalized bilocal measures
`dmu_ij=dnu_i dnu_j d12^(-D)/Zbar`; these are not four independent
one-leg measures. A finite primary table or one primary coefficient
cannot replace the required function of the two invariants.

In this fixed-D scheme the two-point function, `dnu`, and `Zbar` have no
G derivative. Thus the complete tree connected correction supplies the
displayed coefficient without an additional norm term. More generally,
the already established accounting is

```text
Q1 = (1/(2 Z0^2)) integral w C1
     -2 (Z1/Z0)(Q0+1/2).
```

The parent's subsequently supplied
[global-module clarification](holographic_mixed_global_module_20261024.md)
sharpens this point: the boundary descendant coefficients `b_n` and their
norm are already fixed by global conformal symmetry at fixed physical D.
There is no source-coefficient fitting or new state-tail run to do.
Constant coefficients do not identify bulk Fock vectors, regional
algebras, or encodings across G, and do not set connected F1 to zero.
The next task remains the ordered correlator continuation described here.

The within-copy term `Z(G)^2` cancels against normalization, while the
two crossed free pairings stay in `Q0`. At finite T there is no Wick
factorization of the connected `Cbar_1`. In the primary limit the weights
and intrapair factors cancel, giving the old primary interface; that is
a regression condition, not another target to evaluate here.

**Branch prescription and the additional tree estimate.** Write
`ell_ab=Log d_ab`, starting real at `s=0` and continued along real `s`.
Use the following sums, rather than resetting logarithms of products:

```text
S = ell12+ell34   (real),
A = ell13+ell24,       B = ell14+ell23,
L_U = S-A,             L_V = B-A.
```

Then `exp(L_U)=U`, `exp(L_V)=V`. The full October 1 expression must be
evaluated as

```text
F1 = E(L_U,L_V)
     + exp[D(L_U-L_V)] E(L_V,L_U)
     + exp[D L_U] E(-L_U,L_V-L_U).
```

Here `E` denotes the same seed exchange, with logarithms supplied as its
arguments. This notation changes its interface, not its amplitude. The
explicit leading-pole term is

```text
P(L) = 2 D^2 [L coth(L/2)-2],
P(L) = 2 D^2 [L^2/6-L^4/360+L^6/15120-...], near L=0.
```

It uses the second supplied logarithm in each channel. The crossed pole,
regular term and Ward factor must all remain. Taking `log(V/U)` anew,
using absolute values, projecting a single diagram onto its real part,
or conjugating one chirality by hand is not this prescription. This review
does not assert that a principal cut is actually crossed on every source
trajectory; it gives the continuation without relying on that shortcut.

The support proof can be sharpened just enough to establish a useful
Mellin domain. For all `T>=1`, set `m=tanh(1/2)` and take

```text
delta = atan[m(m^2-R^2)/(2R)] > 0,
epsilon = atan[2R m/(m^(-2)-R^2)] > 0,
u_star = log[(R+1/m)/m].

pi/2+delta <= theta_a <= pi-epsilon,   |u_a| <= u_star.
```

The lower angular margin is already in the source-support argument.
For the upper margin, use `-Im w>=m`, `|w|<=1/m` and
`tan(pi-theta)=2R(-Im w)/(|w|^2-R^2)`. The spatial bound follows by
bounding both `|(R+w)/(R-w)|` and its inverse by `(R+1/m)/m`.
These estimates also hold at the closure of the source support and at
`zeta=0`. Numerically the conservative margins are approximately
`delta=.02341286495`, `epsilon=.08466083441`; the proof uses the formulas.

For same-side crossed pairs,

```text
d13 = 2[cosh(u_i-u_k)+cos(theta_i-theta_k-i sigma)],
d24 = 2[cosh(u_j-u_l)+cos(theta_j-theta_l+i sigma)].
```

Their real parts are positive. For `c>=1` and `|v|<pi/2`,
`|arg[c+cos(v +/- i sigma)]|<=|v|`: the imaginary-to-real ratio is
bounded by `|tan v|`. Consequently

```text
|Im A| <= 2(theta_max-theta_min)
       <= pi-2delta-2epsilon =: a_star.
```

For opposite-side crossed pairs,

```text
d14 = 2[cosh(u_i-u_l)+cos(theta_i+theta_l-i sigma)],
d23 = 2[cosh(u_j-u_k)+cos(theta_j+theta_k+i sigma)].
```

For `sigma>0`, `d14` has negative imaginary part and `d23` positive
imaginary part; both start on the positive real axis. For
`pi<v<2pi`, the argument of `c+cos(v-i sigma)` lies between `v-2pi`
and zero. To check the lower boundary, multiply by `exp(-iv)`; its
imaginary part is `-sin(v)[c+exp(-sigma)cos(v)]>0`. The upper boundary
follows from its negative imaginary part. The conjugate statement holds
for `d23`. Thus their opposite-signed arguments give

```text
|Im B| <= pi-2delta =: b_star.
```

Negative `s` conjugates all these statements. Individual `ell_ab` may
therefore be computed with their principal logarithms on this support;
the channel logarithms are their specified sums and differences.
The elementary modulus bound from the free review applies to the
denominators themselves, without using Wick's theorem:

```text
|c+cos(v+i sigma)| >= 1+cos(v),  c>=1,
d12,d34 >= 4 sin^2(epsilon),
|d13|,|d24| >= 2,
|d14|,|d23| >= 4 sin^2(delta).
```

There are therefore no boundary pair collisions along these real-s
trajectories. Absence of pair collisions alone would not prove the
interacting inverse exists. The following additional estimate does.

Use Mellin variables `alpha_M=kappa+i x`, `beta_M=kappa+i y`,
`0<kappa<1/2`, `D>1`. The inverse's external factor is

```text
exp[(alpha_M+beta_M)L_U-beta_M L_V].
```

With `p=Im L_U` and `q=Im(L_U-L_V)`, its frequency-dependent modulus
is `exp(-p x-q y)`. The three squared Gamma factors provide exponential
decay `exp[-pi(|x|+|y|+|x+y|)]`, up to a polynomial. A sufficient strict
convergence domain, obtained on the six rays dividing the frequency
plane, is

```text
|p|<2pi,   |q|<2pi,   |p-q|<2pi.                 (*)
```

These inequalities are invariant under the channel transformations
above. Here `p=-Im A`, `q=-Im B`, so all three channels satisfy (*)
with uniform margin at least

```text
eta_gap = 2pi-a_star-b_star = 4delta+2epsilon > 0.
```

Indeed, on every sector of the frequency plane,

```text
pi(|x|+|y|+|x+y|)+p x+q y
    >= (eta_gap/2)(|x|+|y|).
```

The spectral sum is uniformly bounded by its positive weight sum divided
by the contour's pole distance; the remaining Mellin amplitude grows
at most polynomially. This is the specific amplitude estimate proved in
the October 1 review. Together these give an integrable, source-uniform
frequency majorant. The same reasoning holds for each fixed shifted
contour `0<Re alpha_M,Re beta_M<1/2` used in a mesh bound. It also
bounds pole truncations uniformly. No appeal to generic analyticity of
an arbitrary interacting CFT, or positivity of a connected diagram, is
used here. Continuation of the H=1 seed from positive real `U,V` in this
logarithmic tube fixes its sheet; a new dimensionally continued H limit
is unnecessary for this task.

The residue introduces no hidden pole on this tube: `P(L)` is analytic
for `|Im L|<2pi`, with the singularity at zero removable. All three
second logarithms `L_V,L_U,L_V-L_U` stay strictly within that strip.
The nonzero poles at `L=2pi i n` are excluded. This check is needed in
addition to convergence of the fixed inverse.

There is also a uniform modular endpoint bound for the formal tree
function. Put `sigma=2pi|s|`. Each crossed denominator is
`exp(sigma)` times a unit phase plus a uniformly bounded remainder.
For example its relative remainder is at most
`2 cosh(2u_star)exp(-sigma)+exp(-2sigma)`. For sufficiently large
`sigma` this is below `1/2`, uniformly in the four sources. The products
`d13 d24` and `d14 d23` have the same leading continued phase:
for positive `s` it is `theta_i-theta_j-theta_k+theta_l`. Hence

```text
|U| is bounded above and below by positive constants * exp(-2sigma),
L_V = O(exp(-sigma)),   |V| -> 1,
Re L_U = -2sigma+O(1),
```

uniformly on the source support. The phase-sensitive inverse bound gives
the same spatial powers as the old three-channel calculation, but with
new finite constants:

```text
|F1_fixed| <= K [ |U|^(2kappa)|V|^(-kappa)
                 + |U|^(D-kappa)|V|^(2kappa-D)
                 + |U|^(D-kappa)|V|^(-kappa) ].
```

The direct explicit pole is `O(exp(-2sigma))`; the crossed explicit
poles, including their prefactors, are
`O((1+sigma)exp(-2D sigma))`. The complete bound is consequently

```text
|F1| <= K' [ exp(-4kappa sigma)
             + exp(-2(D-kappa)sigma)
             + exp(-2sigma)
             + (1+sigma)exp(-2D sigma) ]
```

outside a fixed compact s interval. On that interval the denominator
bounds, the strict phase margin, and compact source support give a
finite uniform bound. The source has uniformly finite mass, its two-point
prefactors are bounded, and `Zbar>=1`. Multiplication by `w(s)` therefore
gives an absolutely integrable majorant for `Q1_tree`, uniform for
`T>=1`. At `D=3/2,kappa=1/4` the slowest displayed F1 decay is
`exp(-sigma)`; its weighted tail is bounded by a constant times
`exp(-4pi L)`. No numerical value of that constant or certified tail
enclosure is supplied here.

This establishes existence of the **specified perturbative tree
functional**, and permits its four source integrals, frequency integral,
and pole limit to be interchanged by absolute domination. It also allows
the formal tree functional's primary limit using uniform convergence of
the coordinates and weights. It does not identify an actual finite-G
entropy derivative. The old real-positive constants, including the
static/moving spatial moments and frequency-tail budgets, cannot simply
be reused: they suppressed the phase factors which are essential above.

**What the numerical interface must change.** Inspection found no
complex four-leg adapter in the relevant existing scripts.

| Existing entry point | Actual limitation | Required bounded extension |
| --- | --- | --- |
| `holographic_mellin_inverse.py:62`, `kernel` | Source-independent Gamma/amplitude grid | Reuse unchanged at D=3/2,H=1 |
| Same file:90, `single_exchange` | Requires positive finite real U,V; uses real logarithms; rejects imaginary inverse; returns its real part | Accept continued complex L_U,L_V, use their exponentials in the inverse, preserve complex output |
| Same file:37, `leading_pole` | Real positive v and real log/tanh | Use the analytic complex P(L), including its stable small-L series |
| Same file:104, `full_exchange` | One real diagonal z | Compose three channels from the supplied log pairs and complex prefactors |
| `holographic_moving_interaction.py:19`, `exchange` | Two real z values strictly between zero and one | Does not implement the finite-T four-leg domain |
| `holographic_mellin_error_budget.py:31,40,52` | Absolute, mesh, and lattice bounds for real-positive invariants | Derive/evaluate bounds with the retained phase factors and shifted-contour margins |
| `holographic_mixed_wavepacket.py:43,60,67` | Correct source grid, followed by GFF pair arrays and contractions | Reuse source geometry/weights, not the Wick contraction reduction |

For a cached lattice `(frequencies,base)` the required fixed part is
explicitly

```text
exp[2kappa L_U-kappa L_V]
 * sum_xy base_xy exp[i x L_U+i y(L_U-L_V)].
```

The original kernel already includes its mesh measure. No new factor of
two, Bose multiplicity, amplitude, or contact term belongs in this adapter.
Freeze the theory arguments to the stated D,H instead of silently mixing
different dimensions with fixed crossing powers. Reject inputs outside
the proven log-phase domain. Only combine conjugate contributions after
preserving their complete complex values and contour labels.

A full source tensor product is not a bounded next run. Even the smallest
old `16*24=384` one-leg grid has about `2.17e10` four-tuples per modular
node, before any inverse-Mellin work. A sparse source quadrature,
descendant expansion, or another compression would require its own
derivation and convergence/error evidence. No such reduction follows
from the successful free two-pair calculation.

**The precise remaining mathematical distinction.** To promote the
formal tree answer to the derivative of the physical mixed BKM
coefficient, a sufficient condition is the following, in the same
physical thermal/standard representation and with a compatible regulator
limit. Write `H_T(G,s)=Cbar_T(G,s)/Zbar_T(G)^2`. Require

```text
(H_T(G,s)-H_T(0,s))/G -> Cbar_1(T,s)/Zbar_0(T)^2
    for almost every s in the fixed-D branch,

|(H_T(G,s)-H_T(0,s))/G| <= B_T(s),
integral_R ds w(s) B_T(s) < infinity,
```

uniformly for small physical G and for the compatible approximants used
to construct the interacting modular vector. Alternatively, an explicit
dominating bound before source smearing suffices. The reconstructed
quarter-sandwiched vector must represent the physical source functional,
with convergence of mixed inner products and the corresponding L1
identification; the free review explains this distinction in detail.
If the source scheme has `Z1!=0`, the first limit includes the previously
displayed normalization derivative.

Neither the bound on the isolated tree coefficient above, nor a bound on
the full positive correlator at each G, gives this difference-quotient
bound. Positivity of the full modular kernel does not bound its connected
G derivative. A uniform primary-limit/physical-G interchange would need
the corresponding uniform version of this condition. This review does
not attempt a nonperturbative construction, a finite-G remainder theorem,
or a new gravity algebra existence proof. These are limitations on the
physical interpretation, not a reason to call the already completed
perturbative amplitude absent.

The combined boundary coefficient is a separate target from operator
entropy in a reconstructed bulk algebra. For the affine probability
mixture its quadratic ordinary-entropy contribution is `-G p^2 Q1_tree`
at the perturbative level. Computing it does not supply the bulk matter
entropy, dressing/reference response, graviton modular volume and surface
terms, displacement, counterterms, or a term-by-term common-gauge/QES
comparison. The actual pure-source benchmark remains a different state.
Adding those separate bulk terms to a complete boundary F1 answer would
double count. The real-s boundary tree domination also does not authorize
deforming a bulk vertex contour, extracting horizon distributions, or
interchanging bulk shape derivatives.

**Smallest defensible next task.** Implement the log-based adapter in a
new supplemental script and challenge it before budgeting any source
integral. The initial interacting check can be capped at six pointwise
F1 configurations: two four-tuples of actual `T=1` source coordinates,
each at `s=0,+.3,-.3`. Concrete distinct `(t,phi)` tuples are

```text
((.2,.1),(.7,1.2),(1.1,2.4),(1.6,4.0)),
((.4,.8),(.9,3.1),(1.3,5.2),(1.8,2.0)).
```

These are implementation probes, not a quadrature or a new state.
Before interaction evaluation, check raw chiral boost ratios, the two
cross-ratio routes, the continued logs, and exact GFF Wick reconstruction
for the same independent legs. At `s=0`, compare the new three-channel
adapter with the old positive-U,V seed calls on those Euclidean
configurations. At signed s retain imaginary parts and check conjugacy,
channel covariance with the transported logs, and a separately shifted
admissible Mellin contour. Use the parent's existing primary checks as
regressions without another same-angle integral.

For these six configurations, a second mesh/window setting can diagnose
stability. It does not certify error. Before a finite-T Q1 run, supply an
evaluated phase-sensitive frequency/mesh budget, a modular-tail constant,
and a bounded four-leg smearing plan with its own error accounting.
The original positive-real bounds cannot serve as their receipts.
Failure of the complex adapter or excessive phase-weighted cost is a
concrete stop condition; increasing the old free grids is not the next
action. A successful pointwise check establishes only the adapter, not
the smeared coefficient or the physical derivative condition above.

For provenance, a small in-memory coordinate check used Python's standard
library, no repository imports, and no saved output: 128 deterministic
four-tuples with seed `20261024`, cycling T=1,2,3, with independent
uniform `t in (0,2), phi in (0,2pi)` and s=-2,-.3,0,.3,2. Maximum relative
residuals were `5.89e-15` for the cross-ratio identities, `2.23e-15` for
the chiral-to-thermal denominator identity, and `8.03e-16` for

```text
exp(-D S)[1+exp(D L_U)+exp(D(L_U-L_V))]
    = exp(-D S)+exp(-D A)+exp(-D B).
```

All sampled points obeyed the analytic angular and phase bounds.
One actual T=1 tuple at s=.3 gave
`U=.05951480671-.02137489887i`,
`V=.56920081679+.06068417293i`, demonstrating why a real-only API is
insufficient. These are coordinate diagnostics, not certified enclosures,
continuum proofs, or interacting evaluations. Zero F1 values were computed.

Source locations used for the mathematical input:

| Source | Location and role |
| --- | --- |
| [Wavepacket argument](holographic_mixed_wavepacket_argument_20261024.md) | Lines 10-57: actual source and measure; 59-157: free reduction and bounds |
| [Wavepacket review](holographic_mixed_wavepacket_review_20261024.md) | Lines 28-64: independent reflection; 162-280: free physical modular vector; 358-415: signed four-leg contour |
| [Source-support argument](holographic_mixed_source_contour_20261024.md) | Mobius bounds, positive-gap threshold, and T=.5 exclusion |
| [Mixed modular kernel](holographic_mixed_modular_kernel_20261024.md) | Lines 9-75: Hessian normalization and four ordered powers |
| [Order-G accounting](holographic_mixed_wavepacket_orderG_20261024.md) | Fixed-D versus fixed-bare scheme; norm derivative; four independent connected legs |
| [Global-module clarification](holographic_mixed_global_module_20261024.md) | Boundary b_n and norm are already fixed; this does not identify an interacting bulk regional state |
| [Mellin argument](holographic_mellin_inverse_argument_20261001.md) | Full existing tree amplitude, residue and three-channel convention |
| [Mellin review](holographic_mellin_inverse_review_20261001.md) | Lines 129-289: amplitude/channel/Ward normalization; 486-575: spectral and Gamma bounds; 690-870: positive-real numerical bounds |
| [Moving-map review](holographic_moving_map_review_20261001.md) | Four chiral positions; unequal-angle interface; asymmetric crossing powers; final code-check closure |
| Costa, Goncalves, Penedones, 1404.5625v1, archived locally | [Extracted text](../data/derived/holographic-exchange-audit-v1/1404.5625v1.txt), lines 1635-1745, eqs. (157),(160),(164)-(166), printed pp. 29-30; [PDF](../data/raw/holographic-exchange-audit-v1/1404.5625v1.pdf). Reused primary source, no new download. |

Reviewed immutable-input read receipts (SHA256):

```text
holographic_mixed_wavepacket_argument_20261024.md
  a4ae3e135ca3490062be976ddc0390512671277b40bd7974ae8981adb0d1aaf3
holographic_mixed_wavepacket_orderG_20261024.md
  00b59f6d52ec02ff054763cbc2b760db271019a5081880e2c1feb1ba3074ba1c
holographic_mixed_modular_kernel_20261024.md
  ece6db3956e8f43ea50bf79abcb1756cb4e6e8f957c06fb21ceab3ae7398dcbe
holographic_mellin_inverse_argument_20261001.md
  81d9c0df96542ee19c3b8e4dd585636add60324f8f2796acb3f40c069f21648f
holographic_mellin_inverse_review_20261001.md
  4ff8d94ff00b6d78edb53b7f4553a420ec041f54a6b16ac800b9c2ed342e1656
holographic_moving_map_review_20261001.md
  d1428d215ad583772a9221b794b4219b12788809d6018c57256c15e5f318dc63
holographic_mixed_wavepacket_review_20261024.md
  ebe7d6ae79f44f13128e2d1967d11d9abf2be138e0363377278ea1e237cc30fa
scripts/holographic_mellin_inverse.py
  8f3f2bfa65363efa8890c122de1d031514c627c6d6d410deb9e9b7dbeb297d80
scripts/holographic_moving_interaction.py
  3f4ff141b85a0ee56707f1c095cd77e5e00fb2fe9005dd800112b511716d6964
scripts/holographic_mellin_error_budget.py
  b1a213e69bc20ebb0ea5c04bbc681d1459ef83f186140e87fa2dea83e8dbcc57
scripts/holographic_mixed_wavepacket.py
  269d45bc76066afbd509cb692d3526321cf5f10498784c25a87b829826f05059
```
