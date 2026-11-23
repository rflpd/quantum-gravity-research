# Next NS5 Spacelike Correlator Calculation

September 30, 2026. Proposed bounded next step after the sharp-square
causal failure. No resolvent kernels have been computed yet. Candidate
analytic tail envelopes below have been evaluated numerically, but the
method's qualification tests are still pending. Preserve both failed main
report and successful cutoff audit.
Do not repeat the1200mode job except for its required reproducibility
replay, and do not optimize detector settings to hide the failure.

## Same State Through an Elliptic Kernel

For the SAME retained static field, H=-d_x^2+V(x), V=2f-f^2 in[0,1],
let G_zeta(x,y) be the full-line kernel of (H+zeta^2)^-1. Functional
calculus gives the Euclidean ground-state kernel

```text
W_E(tau;x,y)/epsilon
 = integral_0^infinity cos(zeta tau) G_zeta(x,y) dzeta / pi
 = [exp(-sqrt(H)|tau|)/(2 sqrt(H))](x,y).
```

The candidate off-diagonal spacelike continuation is

```text
W_q(t;x,y)/epsilon
 = integral_0^infinity cosh(zeta t) G_zeta(x,y) dzeta
   / (pi sqrt(X(x)X(y))),  |t| < |x-y|.
```

This is a route derived from the specified static ground state, not a
choice of a thermal Euclidean period or a new vacuum. Establish the
analytic-continuation domain before using it; an operator-norm integral
of cosh is not valid globally. Off-diagonal spatial decay is essential.
The general static Klein-Gordon Wick-rotation literature is a starting
point, not proof of every assumption here: Derezinski and Siemssen,
[Feynman Propagators on Static Spacetimes](https://arxiv.org/abs/1608.06441).
That source was opened online; no PDF archived in this batch.

Derivation to audit: the scalar identity
`integral_0^infinity cos(zeta tau)/(lambda+zeta^2) dzeta/pi
=exp(-sqrt(lambda)|tau|)/(2 sqrt(lambda))` establishes the Euclidean
expression by spectral calculus, with local infrared integrability
checked separately. The positive-potential resolvent estimate supplies
locally uniform convergence for complex tau with
`|Im(tau)|<|x-y|`. In that off-diagonal strip, analytic continuation
from positive Euclidean time identifies the ground-state boundary value.
This does not justify evaluating the same cosh integral at coincident
points or timelike separations.

For a constant positive mass m, the flat reference follows independently
by substituting zeta=m sinh(s). Write the cosh as two exponentials and
shift s by arctanh(t/|x-y|); their half-line pieces combine into
`K0(m sqrt((x-y)^2-t^2))/(2 pi)` for W/epsilon. Use this derivation,
including its normalization and derivative signs, as a numerical fixture.

## Stable Construction and Independent Tests

Use positive left/right decaying solutions of the elliptic ODE and a
Wronskian Green kernel. A Riccati/log-amplitude formulation should avoid
overflow at large zeta. At a reference x0 between the two receivers:

```text
r_L'=V+zeta^2-r_L^2,  r_R'=V+zeta^2-r_R^2
G_zeta(x,y)=exp[integral_x0^x r_L + integral_x0^y r_R]
            /(r_L(x0)-r_R(x0)), x<y.
```

Asymptotic boundaries are r_L(-infinity)=zeta and
r_R(+infinity)=-sqrt(zeta^2+1). Evaluate both derivatives and values;
do not differentiate noisy sampled Green functions. Verify the delta
source derivative jump and symmetry. Check the zero-frequency limit
using the known Wronskian-2 zero modes. In particular, for x<y,
`G_0(x,y)/sqrt(X(x)X(y))=log(1+exp(-2y))/2`.

The candidate Riccati bounds can be checked by invariant intervals:
at r_L=zeta the forward derivative is V>=0; at
r_L=sqrt(zeta^2+1) it is V-1<=0. The negative interval has the
corresponding inward flow when integrating r_R backwards. Thus the
decaying full-line solutions should satisfy
`zeta<=r_L<=sqrt(zeta^2+1)` and
`-sqrt(zeta^2+1)<=r_R<=-zeta`. Include this as an explicit sampler
check; finite artificial boundary errors must still be controlled.

Benchmark against the constant-potential massive flat kernel
`G_zeta=exp[-sqrt(zeta^2+m^2)|x-y|]/[2 sqrt(zeta^2+m^2)]`
and its spacelike Bessel-K0 covariance before the NS5 calculation.

Time and spatial derivatives then give four real cross-field kernels.
Use the complete Wick combination
`(W_xx'^2+W_tt'^2-W_tx'^2-W_xt'^2)/(2 Z_A Z_B)` under the
two spatial bump integrals. This computes the same geometric cross
correlation as the mode calculation; it is not an imported scalar-field
detector interaction. Integrate with the existing F_G(u) and
cos((gA-gB)u/2). Compare directly with the five existing M_sym values,
not the cutoff-contaminated M_T.

## Error and Claim Boundaries

Because V>=0, the resolvent kernel has the candidate comparison bound
`0<=G_zeta(x,y)<=exp(-zeta|x-y|)/(2 zeta)` for zeta>0.
Establish it via the positive heat kernel/resolvent representation.
Combine with verified Riccati comparison bounds and the strict support
margin0.12 to derive exponential bounds for all four derivative tails.
For example, with |r|<=sqrt(zeta^2+1), a common derivative envelope
above zeta=K>=1 is proportional to

```text
exp(-0.12 K) [K/0.12 + 1/0.12^2 + (4+4/K)/0.12].
```

Track prefactors, spatial normalization and Wick-square propagation
explicitly. Use the finite G_0 limit for low-frequency bounds, since
the free comparison alone has an unhelpful1/zeta infrared divergence.
Numerical refinement remains different from interval-certified error;
do not convert sampled maxima into proved suprema.

More explicitly, put m=.12, x_min=-.20, y_min=.40 and
`C=1/[2 pi sqrt(X(x_min)X(y_min))]`. A common candidate absolute tail
bound for each cross derivative of W_q/epsilon is

```text
d_K = C exp(-m K) [K/m + 1/m^2 + (4+4/K)/m], K>=1.
```

For zeta<=1 use G_zeta<=G_0, and for zeta>=1 use the free resolvent
bound. With the Riccati comparison bounds this gives the candidate
global derivative envelope

```text
B = log(1+exp(-2 y_min))/2 * exp(.24) * (sqrt(2)+1)^2/pi
    + C exp(-m) [1/m + 1/m^2 + 8/m]
  = 9.22186317028.
```

This uses neither a sampled maximum nor the actual small NS5 cross
correlation. Since the bumps are positive and normalized,
`Z_A>=f(x_min)` and `Z_B>=f(y_min)`. A conservative propagated bound
for the smeared geometric cross term is therefore

```text
|delta M| <= 4(2 B d_K + d_K^2)/(2 f(x_min) f(y_min)).
```

At K256, d_K is about6.98412e-12 and this last bound is below1e-9.
Check all premises, derivative signs and factors in the implementation
before labeling this an accepted bound. These are analytic envelopes
evaluated in floating point, not an interval certificate for the complete
ODE/quadrature result, and not a string/EFT remainder bound.

For a negative entanglement conclusion, a useful asymmetric strategy is
available: finite-band local P_j contributions are nonnegative, hence
lower bounds on full P_j once their own numerical errors are bounded.
A controlled upper bound on the full |M| can then be compared with
sqrt(P_A,lower P_B,lower). Upper bounds on omitted local noise are NOT
required for that negative test. A positive witness needs the stronger
opposite error accounting. State this distinction before calculations.

Freeze numerical nodes, boundaries, cutoffs, tolerances and process count
in a supplement before execution. No extra detector scan, no full-string
claim, no many-worlds assumption. A clean retained-field result still
does not resolve omitted quantum sectors or the finite-k error budget.
