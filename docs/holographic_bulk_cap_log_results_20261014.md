# Actual-source logarithm in the partial collar action

## Decision

The declared reduced canonical gravity plus linear-source stationary action
has a nonzero radial logarithm for the actual filtered cap source. At ell=.16
the empirically converged hybrid coefficient is approximately0.54298559*G,
with source amplitude squared understood. This is a PARTIAL ACTION term,
not a full effective action, entropy correction, anomaly, observed signal,
or new subtraction prescription. Its sign reverses in logZ=-I.

Previous goal turn made progress on the constrained radial action/collar
relation. This continuation evaluates the action divergence that relation
does not remove. No counterterm is fitted or adopted. Goal remains ACTIVE.

## Coefficient and exact source representation

Let f_b(X)=chi_cap(y)*exp(-|X-b|^2/(2*ell^2))/(2*pi*ell^2), and
A(X)=sum_caps integral J(b)*f_b(X)^2 d^2b. The actual source gives

    q(z,X)=z*q1(X)+O(z^2), q1=C*A*I, C=16*pi^2*G/sqrt(2),
    S(z,X)=-q1(X)/z+O(1).

In the reduced stationary action, the kinetic term and canonical source
term together give

    I_log=K_ell*log(w/epsilon),
    K_ell=integral C(q1,q1)/(64*pi*G)=4*pi^3*G*integral A(X)^2 d^2X.

Here C(q1,q1)=tr(q1)^2-tr(q1*q1), not the scalar prefactor C.
This sign includes both terms in the stationary action; the gravity
kinetic term alone has the opposite sign. Positive source weights and
nonzero profiles make K_ell positive. The statement is at fixed heat
regulator and leading order in the metric response/source amplitude.

Because the filtered caps have disjoint supports, A_-*A_+=0 exactly.
Writing ket centers b=(bx,by), define

    H(m)=E[chi_-(Y)^4], Y normal with mean m and variance ell^2/4.

Exact Gaussian integration in x, and completion of the square in y, give

    integral A^2=1/(16*pi^3*ell^6)*integral_ket dJ(b)dJ(c)
                  exp(-|b-c|^2/(2*ell^2))*H((by+cy)/2),
    K_ell/G=1/(4*ell^6)*the_same_pair_integral.

Both reflected caps are already included in these coefficients. The
unfiltered comparison means the sum of two SAME-CAP square integrals;
it does not introduce an unfiltered cross-cap term.

## Failed pair grid and continuous-source replacement

The original pair grid gives K/G=.77013716,.59824606,.55702228 at source
orders16,24,32. Its source refinements28.7% and6.89% fail the unchanged
1e-3 gate. These are NOT accepted coefficient estimates. The frozen report
data/derived/holographic-bulk-cap-log-v1/report.json is retained failed.
SHA256: 54409eaf5aa504b74cdc0a15dfc0356bddfe39e5860bb2701be25b9dff117783.
The narrow near-diagonal Gaussian cannot be integrated reliably by that
coarse pair grid. Passing the earlier one-source integrals did not certify
this different quadratic integral.

The separate supplement evaluates the unfiltered pair integral using the
continuous planar density. For w=i*(zc-1)/(zc+1), zc=exp(-s-.5+i*phi),

    zc=(i+w)/(i-w), Omega=2*|zc|/|1+zc|^2,
    d^2w=Omega^2*ds*dphi,
    J(w)=Omega*exp(-s-1/s-1/(2-s))/(2*pi), 0<s<2,

and J=0 outside that ket support. The factor1/(2*pi) is required by the
FROZEN source_grid weights: its phi quadrature uses dphi/(2*pi), not an
unnormalized angular measure. A test reconstructs every source weight
from this density and the Jacobian. No original normalization changed.

For Z standard two-dimensional Gaussian,

    K_unfiltered/G=pi/(2*ell^4)*integral_ket J(b)*E[J(b+ell*Z)] d^2b.

The inner density remains the ket density, without reflecting sample points
into the bra. Hermite nodes use offsets sqrt(2)*ell*(t_i,t_j) and weights
h_i*h_j/pi. The outer integral uses the existing source quadrature.

The hybrid subtracts the separately evaluated cap-filter correction
7.3837206671e-7 from the unfiltered coefficient. Its summed empirical
source/transition changes are1.3287e-11 in coefficient/G units. This
subtraction is reported explicitly, not hidden as full convergence of
the failed pair calculation. Direct integration with1-H would be preferable
if cancellation or tighter accuracy becomes limiting; current floating-point
subtraction uncertainty is not a certified error bound.

Configurations(outer,Hermite)=(48,32),(64,48),(80,64),(64,64) give corrected
coefficients .5429855876602,.5429855923079,.5429855926869,.5429855926598.
The largest reported relative change is8.56e-9. Independent inner-order
refinement at outer64 and outer-order refinement at Hermite64 are both
included, not only simultaneous refinement. These are empirical checks,
not rigorous enclosures of the quadrature or a heat-removal limit.

## Heat scaling and the entropy distinction

As a continuum identity for each cap,

    A_cap=chi_cap^2/(4*pi*ell^2)*exp((ell^2/4)*Delta)J_cap.

Since chi=1 on the actual smooth compact source support, the leading
continuum small-ell coefficient is

    K_ell ~ G/(4*pi*ell^4)*sum_caps integral J_cap^2.

The continuum source limit must precede this asymptotic statement: a fixed
discrete source grid instead eventually displays diagonal ell^-6 behavior.
No numerical heat-scaling test or full regulator-uniform estimate is claimed.

This G*J^2 sector is distinct from a source-linear reference subtraction
and from the previously studied operator/source anomalous-dimension logs.
It has not been added to the entropy coefficient. If a replicated action
has logarithmic coefficient K_n, normalized entropy probes
partial_n K_n at n=1 minus K_1. One cannot conclude cancellation from the
unreplicated K_1 alone; K_n=n*K_1 would be sufficient. Likewise a genuine
common scalar multiplier cancels from a normalized state, but a geometry-
dependent action term need not be harmless under gravitational variation.
No complete replica extension of this partial coefficient was evaluated.

## Evidence and next physical calculation

Four focused tests pass: radial coefficient sign, Gaussian factor,
continuous density/Jacobian normalization and support. The continuous
supplement passes all three gates; the original source-refinement gate
remains FAILED. Scripts and protocols have cap_log and cap_log_continuous
stems. No frozen report or threshold was altered.
Supplement report: data/derived/holographic-bulk-cap-log-continuous-v1/report.json.
SHA256: f10ae33b95ef21161762c6a32feac0de07ea2315deba68e366aa30b9ee6fc3c0.
Full supplement replay with five immediate input hashes passes; it also
checks all six original report input hashes. The failed original production
was not rerun. All owned processes are terminal and reviewer is closed.
No full-project test-suite pass is claimed.

Lorentz (01a13a23-1df5-73f1-9d83-e2296a69e462) independently checked
the coefficient, pair Gaussian formula, source-density normalization and
continuous convolution. It required separate inner/outer refinement and
clear action-versus-entropy scope. Internal analytic review only; the
reviewer ran the two original symbolic tests, not the production integral.

Next extend the same regulated boundary/source functional to the replica
variation, or prove its normalized same-cap cancellation with geometry
dependence retained. Include all physical-boundary/contact/reference and
matter terms before assigning a subtraction or an entropy remainder.
Do not add this action coefficient to the frozen replica target as though
it were an entropy contribution. Full state/modular/QES matching remains open.
