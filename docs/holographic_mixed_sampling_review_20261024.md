# Finite-source positive sampling: independent normalization and concentration review

2026-10-24. **The proposed rejection law and primary control are correct in
exact arithmetic, with the tail qualification below. The additional cylinder
identity and the improved time envelope are also correct.** A bounded,
predeclared resource pilot is defensible. Its empirical standard errors and
replicate agreement would not certify the finite-source coefficient. An
explicit finite-N Hoeffding bound does follow from the existing uniform
majorant, but it is far too loose to make a modest pilot a precision result.

This review writes only this file. It does not implement a sampler, draw source
points, evaluate F1, execute a repository module, or rerun the parent's checks.
The parent owns implementation, saved/random-pair comparisons, and the frozen
pilot argument/protocol. There was no external contact or research.

The principal inputs are the [domain budget review](holographic_mixed_domain_budget_review_20261024.md),
[global-module clarification](holographic_mixed_global_module_20261024.md),
[interacting-contour review](holographic_mixed_interacting_contour_review_20261024.md),
and [source-integration decision](holographic_mixed_source_integration_next_20261024.md).
The source-contour note, free wavepacket argument/results, and Mellin budget
review/results supply the additional checks cited below. Keep fixed physical
`D=3/2`, `alpha=pi/4`, `T>=1`, unit external two-point normalization, and the
existing zero-independent-finite-quartic prescription throughout.

**Exact time rejection and its normalization.** Avoid using the same `f` for
the time density and the conformal-map polynomial. Write

```text
k_D(t) = j(t)exp(-Dt) = exp[-(1+D)t-1/t-1/(2-t)],  0<t<2,
I(D) = integral_0^2 k_D(t)dt,
dw = k_D(t)dt/I(D) * dphi/(2pi).
```

For a uniform proposal on `(0,2)`, the proposal density is `1/2`. If
`k_D(t)<=C_t`, accept with probability `k_D(t)/C_t`, not with a density
ratio missing that proposal normalization. The exact unconditional acceptance
probability and accepted density are

```text
a_t = I(D)/(2C_t),
[(1/2)k_D(t)/C_t]/a_t = k_D(t)/I(D).
```

An independent uniform angle gives exactly `dw`. It may be generated after
the time acceptance. Neither I(D) nor a numerical normalization integral is
needed in the acceptance decision.

Both proposed envelopes are valid:

```text
1/t+1/(2-t) = 2/[t(2-t)] >= 2,
C_old = exp(-2),

(1+D)t+1/t >= 2sqrt(1+D),   1/(2-t) >= 1/2,
C_new = exp[-2sqrt(1+D)-1/2].
```

For D=3/2, `C_new` is approximately `0.0256739695031835`; the acceptance
probability improves by the exact factor
`C_old/C_new=exp[2sqrt(5/2)-3/2]`, approximately `5.27130342`. The two
AM-GM bounds need not saturate simultaneously for this envelope to hold.
As an optional analytic cost bound, the convex function
`(5/2)t+1/t+1/(2-t)` is at most `9/2` on `[1/2,1]` (check its two
endpoints). Hence

```text
I(3/2) >= (1/2)exp(-9/2),
a_t >= exp(-9/2)/(4C_new) = 0.10817373348... .
```

No time quadrature was used to obtain this lower bound.

**Independent derivation of the cylinder pair identity.** Here J denotes the
radial-stripped, already D-powered factor in the proposal, not the full
cylinder-to-thermal Jacobian:

```text
zeta_a = exp(-T-t_a+i phi_a),
f_map(zeta) = 1-2cos(alpha)zeta+zeta^2,
J_a = [2sin(alpha)/|f_map(zeta_a)|]^D,
dnu_a = J_a dw_a,
d12 = 2[cosh(u_i-u_j)-cos(theta_i+theta_j)] > 0.
```

The reflected bra at time `T+t_i` and ket at `-T-t_j` have Euclidean
cylinder separation `A=2T+t_i+t_j` and angular difference
`Delta_phi=phi_i-phi_j`. Unit normalization fixes their two-point function:

```text
G_cyl = [2(cosh A-cos Delta_phi)]^(-D)
      = exp(-DA)[1-2r cos Delta_phi+r^2]^(-D),
r = exp(-A).
```

The full conformal factor on each endpoint is
`exp[-D(T+t_a)] J_a`; reflection gives the same positive factor on the
bra. Conformal covariance therefore also gives
`G_cyl=exp(-DA) J_i J_j d12^(-D)`. Cancelling the common factor proves

```text
g_ij := J_i J_j d12^(-D)
      = [1-2r cos(phi_i-phi_j)+r^2]^(-D)
      = |1-zeta_i conjugate(zeta_j)|^(-2D).
```

Equivalently, before taking powers,

```text
d12 = (2sin(alpha))^2 |1-zeta_i conjugate(zeta_j)|^2
      / (|f_map(zeta_i)| |f_map(zeta_j)|).
```

These identities use independently integrated endpoints; they do not set
`i=j`. The preparation weight divided by `b0^2=exp(-2DT)I(D)^2`
supplies exactly `dw_i dw_j`, with no further Jacobian. At the primary
limit `zeta_i=zeta_j=0`, `d12=4sin^2(alpha)` and
`J_i=J_j=(2sin(alpha))^D`, so `g_ij=1` on both routes.

This cancellation explains why the pair law and norm are independent of the
interval angle. The four-point invariants, F1, and final coefficient retain
their alpha dependence. The proven interacting contour domain is still the
specified alpha and T domain.

Since `r<=exp(-2T)<1`,

```text
|1-r exp(i Delta_phi)| >= 1-r >= 1-exp(-2T),
g_ij <= R_pair(T) = (1-exp(-2T))^(-2D).
```

The endpoint limit makes this the support supremum, although the smooth
source density vanishes at the time endpoints. At T=1 it is approximately
`1.54688057933`, compared with approximately `30.1671844416` for the valid
older envelope `M_T^2 d_-^(-D)`. The cylinder formula is thus an exact
simplification with a much tighter envelope, not a change of measure.

Angular integration provides another independent normalization derivation.
Expanding the two conjugate binomial factors and retaining equal Fourier
indices gives

```text
integral dphi_i dphi_j/(2pi)^2 g_ij
 = sum_(n>=0) [(D)_n/n!]^2 r^(2n),

Zbar_T = E_(dw_i dw_j) g_ij
 = sum_(n>=0) [(D)_n/n!]^2 exp(-4nT)
                         [I(D+2n)/I(D)]^2.
```

Absolute convergence holds uniformly for this T domain. This is precisely
the existing global-descendant norm, so it is an independent target for
acceptance diagnostics, not a fitted constant. In particular,
`1<=Zbar_T<=(1-exp(-4T))^(-9/4)`.

**Pair rejection and independence.** Propose an ordered pair from
`dw_i dw_j` and accept with probability `g_ij/R_pair`. Then

```text
a_pair = Zbar_T/R_pair,
dP((i,j) | accept)
 = dw_i dw_j (g_ij/R_pair)/(Zbar_T/R_pair)
 = dnu_i dnu_j d12^(-D)/Zbar_T = dmu_ij.
```

Thus two independent accepted pairs have exactly the required law

```text
dmu_ij dmu_kl = dnu_i dnu_j dnu_k dnu_l
               d12^(-D)d34^(-D)/Zbar_T^2.
```

No estimate of Zbar is divided into the accepted-sample estimator. Applying
another `g_ij g_kl`, conformal weight, or `Zbar^(-2)` would double-count
the change of measure. The fixed-physical-D global-module argument also
means there is no additional order-G norm derivative in this branch.

At T=1, the analytic norm bounds give

```text
1/R_pair <= a_pair <= (1-exp(-4))^(-9/4)/R_pair,
a_pair in approximately [0.64646231478, 0.67391713667].
```

The numerical endpoints here are display values of exact expressions.
Expected work per independent four-leg observation is

```text
pair proposals:          2/a_pair,
accepted dw endpoints:   4/a_pair,
uniform time proposals:  4/(a_pair a_t).
```

The last two count discarded pair candidates as well. These are expectation
identities, not worst-case runtime bounds; rejection has an unbounded waiting
time. The stated analytic acceptance lower bounds give a conservative finite
expected-cost ceiling without knowing I(D) numerically.

Important independence conditions are operational, not just notation:

- On pair rejection, propose both endpoints afresh. Holding i fixed while
  retrying j generally preserves the wrong marginal for i.
- Pair endpoints are correlated after acceptance. The two accepted pairs
  and successive four-leg observations must be independent for the iid
  concentration statement below. Use disjoint accepted pairs; recycling a
  finite pool, sharing endpoints, or forming all cross-combinations needs a
  different variance/concentration argument.
- Draw modular x independently of both accepted pairs. Avoid selecting
  completed observations by their F1 runtime or omitting failed/extreme values.
- A fixed number of pair proposals gives binomial acceptance counts. A fixed
  number of acceptances gives a negative-binomial proposal count. Match the
  diagnostic uncertainty calculation to that design; the observed ratio is
  not an exact normalization identity.

The parent's planned comparison of the cylinder and thermal formulas on saved
and random pairs is useful implementation evidence. Agreement of the accepted
rate with the independently computed mode norm tests normalization too. Neither
diagnostic proves the continuum sampling law or certifies floating arithmetic.
This review does not duplicate those runs.

**Modular factor and the precise unbiased target.** With the continued logs
and fixed ordered labels of the contour review, put

```text
F_T(s;i,j,k,l) = F1(LU,LV),
F_T(-s;i,j,k,l) = conjugate(F_T(s;i,j,k,l)),
w(s) = pi/[2cosh^2(pi s)],
Q_T = (1/2) integral_R w(s) E_(mu x mu) F_T(s) ds.
```

The conjugacy follows from conjugating the individual continued denominator
logs and the real amplitude data. It is not permission to reset product logs
or to remove crossed channels. The modular weight has total mass one.
For `x=tanh(pi s)`, `w(s)ds=dx/2`; hence

```text
x_L = tanh(pi L),
Q_T,<=L = integral_0^L w(s) E Re F_T(s) ds
        = (1/2) integral_0^(x_L) E Re F_T(x) dx
        = (x_L/2) E Re F_T(X),   X uniform(0,x_L).
```

This accounts separately for the original Hessian factor `1/2`, the two
signed half-lines, and the variable-change factor `1/2`. Uniform s would
require a different weight. Drawing both signed times without adjusting the
normalization would introduce another factor-of-two error.

For the source-independent primary function, evaluated at the same X,

```text
z(X) = sin^2(alpha)(1-X^2),
LU_primary = 2log z,   LV_primary = 2log(1-z),
F_p(X) = F1(LU_primary,LV_primary),
Q_p = (1/2) integral_0^1 Re F_p(x) dx.
```

The already known `Q_p=0.12264401624268727` is the parent's numerical
benchmark, not a newly evaluated exact decimal. Use its independent error
status when reporting a total error. A single coefficient does not supply
the function F_p(X); an interpolation or approximate evaluation needs its
own error accounting.

For N independent observations and a fixed coefficient one, define

```text
Y_n = Re[F_T(X_n;i_n,j_n,k_n,l_n)-F_p(X_n)],
Qhat_cv = Q_p + (x_L/2N) sum_(n=1)^N Y_n,

tau_T(L) = (1/2) integral_(|s|>L) w(s) E F_T(s) ds,
tau_p(L) = (1/2) integral_(|s|>L) w(s) F_p(s) ds.
```

The exact identities are

```text
Q_T = Q_p + (x_L/2) E Y + tau_T(L)-tau_p(L),
E Qhat_cv = Q_T-tau_T(L)+tau_p(L).
```

Thus Qhat_cv is unbiased for the displayed primary-plus-truncated-difference
target. Omitting the tail difference does not give an exactly unbiased
estimator of the full Q_T. There is no `x_L Q_p` baseline: Q_p already
integrates the full modular line. Subtracting only the positive-half truncated
primary integral while adding Q_p without subtracting its tail is also wrong.

Using the same X for the two evaluations is essential to the proposed
cancellation. Fixing the coefficient to one avoids an extra fitted-parameter
bias question. Learning a control coefficient on the same observations, or
selecting a control after inspecting outcomes, needs separate justification.
At the exact primary limit the paired difference vanishes pointwise; at
finite T this does not guarantee useful variance reduction.

The source-domain bound includes the primary limit. With
`Sigma=2pi L`, `L>=0.420889`, and the full tube gap
`eta_*=1.193385758140043...`, define the reviewed explicit bound

```text
K = [24/sin(eta_*/4)^5+36/sin(eta_*/4)^3]/pi,

E1(L) = K[3.600399 exp(-2Sigma)+79.508461 exp(-7Sigma/2)]
        +67.873655 exp(-3Sigma)
        +(11719.518+2871.139 Sigma)exp(-4Sigma).
```

The decimal coefficients are the prior review's checked upward bounds.
Both `|tau_T|` and `|tau_p|` are at most E1(L), so

```text
|tau_T-tau_p| <= 2E1(L).
```

There is no sign or cancellation theorem for these two interacting tails.
The prior evaluated E1 values at L=1,2,3 are approximately
`0.0494673`, `1.72200e-7`, and `6.00519e-13`, respectively. Double them
for this conservative control-difference allowance. These display values
do not convert the parent's high-precision evaluations into outward numerical
enclosures; the defining inequality owns the bound.

**An explicit finite-N concentration statement exists.** The prior domain
review supplies a complete all-channel, all-source majorant, including the
three explicit residues. Denote its compact bound by

```text
B_c = K[Wc^(1/2)+2Wc^(5/4)] + C_eta Rc^2[1+2Wc^D],
```

where `Wc,Rc,C_eta` are exactly the constants in that review. Its tail
majorant, for `sigma>=sigma0`, is

```text
H(sigma) = K[A1 exp(-sigma)+A25 exp(-5sigma/2)]
           +A2 exp(-2sigma)+(A30+A31 sigma)exp(-3sigma).
```

All terms decrease there: the last derivative is negative because
`3A30>A31` and `sigma>=sigma0>0`. Consequently

```text
B = max(B_c,H(sigma0))
```

is an explicit uniform bound on `|F_T(s)|`, including the primary limit,
for every real modular time. No unknown compact supremum remains. Substituting
the reviewed K formula gives approximately

```text
K = 3932.713772682287...,
B_c = 2.915616953071307... * 10^9,
H(sigma0) = 3511.499998747666... .
```

A convenient conservative bound is **B_*=3*10^9**. Formula-only interval
checks described below verified `B_c<B_*`, `H(sigma0)<B_*`, and the
derivative condition. This bounds the exact formal tree function, not a
floating implementation.

For the control difference, `|Y_n|<=2B_*`. The normalized summand
`(x_L/2)Y_n` lies in `[-x_L B_*,x_L B_*]`. Hoeffding therefore gives,
under ideal independent sampling and exact evaluation,

```text
Pr(|Qhat_cv-E Qhat_cv| >= epsilon)
 <= 2exp[-N epsilon^2/(2x_L^2 B_*^2)],

h_N(delta) = x_L B_* sqrt[2log(2/delta)/N],
Pr(|Qhat_cv-E Qhat_cv| <= h_N(delta)) >= 1-delta.
```

An ideal interval for the full coefficient has radius
`h_N(delta)+2E1(L)` around Qhat_cv. This is a probabilistic statement, not
a deterministic error guarantee for every sample. For x_L near one,
delta=.05, and epsilon=.01, this particular sufficient sample-size formula
is approximately `6.64e23`. That number describes the weakness of this bound;
it is not a lower bound on the sample size another justified method would
need. At epsilon=1e-8 the same formula is approximately `6.64e35`.

The primary control may greatly reduce observed variance without reducing
this worst-case radius: bounding the difference by two individual bounds
loses its cancellation. A useful uniform bound on the difference, a proved
variance bound, or another valid finite-sample method would be new work.
Boundedness ensures finite variance and an asymptotic iid central limit
theorem for the ideal observations, but supplies no useful normal
approximation at the pilot's N. Sample standard deviations divided by
sqrt(N), normal error bars, bootstrap intervals, and replicate agreement
are empirical diagnostics unless an applicable finite-N coverage argument
is supplied. A stated confidence level alone is not that argument.

If several states, cutoffs, or comparisons receive confidence claims, allocate
failure probability across them. Outcome-dependent stopping or increasing N
until an estimated standard error passes does not inherit this fixed-N
theorem. Predeclare N or use a separately justified sequential procedure.

**Independent G0 control and its analytic tail.** For the same accepted
samples and continued logs the centered generalized-free function is

```text
G0 = exp(D LU)+exp[D(LU-LV)] = U^D+(U/V)^D,
Q0,<=L = (x_L/2) E Re G0.
```

Fractional powers mean the displayed exponentials of the continued logs.
The identity before source integration is

```text
(d12 d34)^(-D) G0
 = exp[-D(ell13+ell24)] + exp[-D(ell14+ell23)].
```

It reproduces the two crossed Wick contractions in the independent free
calculation. The omitted within-copy term is exactly one after normalization;
including it adds `1/2` to full Q0. Do not subtract either crossed contraction.
An individual sample can be complex, and its real part need not be positive;
positivity of the source-integrated free result does not justify clipping.

The [existing free calculation](holographic_mixed_wavepacket_results_20261024.md)
gives the independent numerical benchmarks

| T | Previously computed Q0 |
| --- | ---: |
| 1 | 0.3587542816760448 |
| 2 | 0.2210033467680017 |
| 3 | 0.2085299529202924 |
| Primary limit | `3pi/8-34/35 = 0.206668673667601...` |

The finite-T entries are convergence-supported numerical estimates, not
certified enclosures. Do not fit the sampler, norm, or control to them.
In the primary limit the sample integrand must reduce to
`z^(2D)+(z/(1-z))^(2D)`, which is a separate factor and normalization check.

A sharper free tail follows directly from the already proved endpoint
geometry. For `sigma>=sigma0`,

```text
|U|, |U/V| <= U_+ exp(-2sigma),
U_+ = 51.851474956033046...,
|G0| <= 2U_+^D exp(-2D sigma).
```

Using the exact normalized bilocal measure, `w(s)<=2pi exp(-2pi|s|)`,
and the cancellation of the two half-lines with the defining `1/2` gives

```text
|Q0_tail(T,L)| <= [2U_+^D/(2D+1)] exp[-(2D+1)Sigma]
               = (U_+^(3/2)/2) exp(-4Sigma),  D=3/2,
Sigma=2pi L >= sigma0.
```

The coefficient is approximately `186.6859681915`; its exact defining
formula owns the bound. The source-integrated GFF tail is additionally
nonnegative by the previously established two-contraction representation.
This tail estimate, approximately proportional to `exp(-8pi L)`, is not
an error bound for a sampled G0 mean. A finite-L control must be compared
with the known full Q0 allowing for its omitted tail and sampling error.
The older free norm-tail bound also remains valid but is much looser here.

**Approximation errors are separate from unbiasedness.** The probability
proof uses ideal uniform randomness, exact acceptance decisions, exact source
coordinates and continued logs, and exact F1 and primary values. Neither a
pseudorandom seed nor a floating implementation certifies those assumptions.
Endpoint rounding, underflow, envelope rounding, and clipping an acceptance
probability above one can alter the law. Preserve the open time interval and
the log continuation; do not silently replace numerical failures with zeros
or discard their observations.

Rejection eliminates the need to numerically normalize by I or Zbar. Their
approximation errors enter diagnostics, not the estimator, if they are kept
out of the sampling decisions and final weights. Sampling a discretized time
density or using a self-normalized raw-weight ratio would be a different
estimator; the latter is generally biased at finite N.

For orientation, if deterministic uniform evaluation bounds
`|Ftilde_T-F_T|<=e_T` and `|Ftilde_p-F_p|<=e_p` were available, their
contribution to the coefficient error would be at most
`(x_L/2)(e_T+e_p)`. Add an independent baseline error for the stored Q_p,
the two modular-tail bounds, and the sampling radius. Any error in the
sampling law needs its own allowance. Shared numerical evaluation of source
and primary does not prove cancellation of their errors. The existing
Mellin truncation/mesh/window budget can supply its covered exact-arithmetic
components, but finite-case FFT agreement does not supply a uniform bound
on roundoff, special functions, input logs, or rejection decisions. Therefore
the ideal Hoeffding interval is not presently a certified interval for the
actual floating calculation.

**What a modest prospective pilot can decide.** Freeze the actual state T
(including T=1 if that is the target), L, accepted sample counts, independent
random streams, primary-control coefficient, evaluator settings, selected
refinement checks, resource cap, and failure rules before numerical source
sampling. The source-integration decision already requires that ordering.
Keep the primary benchmark independent and retain all three channels and
their explicit residues.

For example, four independent batches of 32 four-leg observations at one
fixed T and L would be a modest resource experiment, not a precision plan
or an instruction to run it here. It entails 128 source evaluations and
128 paired primary evaluations if the latter are computed directly. Each
evaluation means the complete three-channel function. Account separately
for setup, rejection, coordinate/log evaluation, selected refinement calls,
and memory; extrapolate measured costs with those terms retained. A fixed
predeclared cheaper G0 diagnostic can precede the costly F1 stage without
rerunning the old free quadrature.

Such a pilot can measure acceptance and cost, test the known G0 normalization,
compare paired and unpaired empirical variability, reveal whether the primary
control visibly helps at T=1, and expose observed branch, cancellation, or
resource failures. Record the source and primary terms separately as well as
their difference; retain seeds, counts, failures, and individual observations
for a replay. A deeper T is a useful control but cannot replace the target T=1.

It cannot establish a small true variance from a quiet sample, rule out rare
large contributions, certify convergence from replicate agreement, or justify
a small total Q1 error bar. A variance-based cost extrapolation is a conditional
planning estimate. If it motivates a precision run, freeze that run's method
and error statement separately; selecting settings on the pilot and treating
the same selected data as confirmatory needs additional analysis. Abort or
report incomplete work when a resource cap is hit; do not silently relabel a
smaller or selectively completed sample as the planned experiment.

Even a subsequently certified finite-source formal tree integral would remain
a boundary benchmark. It would not prove domination of finite-G difference
quotients, construct the interacting regional bulk state/algebra, or complete
the separate bulk volume, surface, gauge, and counterterm obligations.

**Verification record.** The cylinder identity, both rejection conditional
laws, Fourier norm series, half-line factor, control-tail sign, free tail,
and Hoeffding scaling were checked algebraically. The existing wavepacket
and complex-exchange source code was read for convention alignment only.
One in-memory `python3 -B` calculation evaluated elementary majorant and
envelope formulas at 50 digits. A separate 45-digit `mpmath.iv` evaluation
checked four strict inequalities: `K<4000`, `B_c<3e9`,
`H(sigma0)<3e9`, and `3A30>A31`. Hyperbolic functions in the interval
calculation were expressed through exponentials. These checks concern the
stated elementary formulas within that interval implementation; they do not
certify F1 evaluation or a sampler. No source norm/time quadrature, source
draw, F1 call, or Q1 evaluation was performed, and no sampler was implemented.

Read receipts for the four principal inputs (SHA256):

```text
holographic_mixed_domain_budget_review_20261024.md
  fbc30f10019a8a4be15b87455fd1076a4d8ca4501fbbc918bf8c20fd3391253d
holographic_mixed_global_module_20261024.md
  9a13ea7f5e8878a26683a342e4d69bc586d62e5c91ca61a369d0420a24a906af
holographic_mixed_interacting_contour_review_20261024.md
  69cf4b72c0f1316af76d875a89b53abc427bf147f67c68ecb72f84b82771ee3b
holographic_mixed_source_integration_next_20261024.md
  b3f79b2fa769f0bed77dab45274fce0a475194b48aedad43f0655edf18e162c8
```
