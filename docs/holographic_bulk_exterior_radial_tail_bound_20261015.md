# Continuous Radial Exterior Tail Bound

2026-10-15. Derivation and implementation reviewed by the parent after the
independent worker completed them. Only the new script, test module,
and this note are added. At this checkpoint no production report has been
written; subsequent report receipts belong in the separate results note. The previous
Gaussian H3 exterior bound remains valid and frozen; this is an additional,
tighter majorant for the continuous radial density specified below.

## Parameters and Radial Moments

Use the exact stored binary values R=float(.4), epsilon=float(.04),
ell=float(.16), GAP from the existing heat-preparation module, and
Q=CollarWeight(.04,.4,36).normalization. On this runtime Q is exactly
0.99915282239297076305462042000726796686649322509765625.
The continuous target is w(r)=exp(-r/epsilon)*cutoff(r)/(epsilon*Q),
supported on [0,R]. Q is a quadrature-produced stored number, not the
exact continuous integral. Consequently integral w <= 1/Q; unit continuous
radial mass is not assumed. All parameter conversions use exact_float.

The cutoff is one on [0,R/2]. On [R/2,R], t=2r/R-1 lies in [0,1] and

    1-10t^3+15t^4-6t^5 = (1-t)^3(1+3t+6t^2),
    0 <= 1+3t+6t^2 <= 10,
    cutoff(r) <= 80(R-r)^3/R^3.

For J_k=integral_0^R w(r)/(R-r)^k dr, k=1,2,3, the first half obeys
(R-r)^-k <= (2/R)^k and the raw exponential mass is at most one.
On the second half exp(-r/epsilon)<=exp(-R/(2epsilon)). Thus

    J_k <= (2/R)^k/Q
           + 80 exp(-R/(2epsilon))/(epsilon Q R^3)
             * (R/2)^(4-k)/(4-k).

In particular J3 is finite: its endpoint integrand has a finite limit.
There is no endpoint atom. These bounds specifically use the continuous
density, not a substitution of discrete collar nodes. The implementation
returns interval enclosures of the majorant expressions, not enclosures of
the actual J_k. Their upper endpoints bound J_k; their lower endpoints do
not bound J_k from below.

## Poisson and Stress Bounds

For each exact capped Gaussian f, 0<=cap<=1 and Gaussian normalization give
||f||_1<=1 uniformly in its center and cap sign. With N=sqrt(2*pi) and
P_a(U)=a/[2*pi*(a^2+|U|^2)^(3/2)], the radial scalar is

    q_s = (N/2) integral_0^R w(r) [P_(s-r)*f + P_(s+r)*f] dr.

For s>R both separations are at least s-r>=R-r. The two weights 1/2 sum
to one. Minkowski over the positive radial measure gives, uniformly in s,

    ||q_s||_inf       <= N J2/(2*pi),
    ||q_s||_2         <= N J1/sqrt(8*pi),
    ||grad_3 q_s||_inf <= sqrt(2) N J3/pi,
    ||grad_3 q_s||_2   <= N sqrt(3/(8*pi)) J2.

Here grad_3 includes s and both transverse directions. To check constants,
use fhat(k)=integral exp(-ik.U)f(U)dU and |fhat|<=1. The multiplier of
P_a is exp(-a*p), p=|k|; the gradient vector has norm sqrt(2)*p.
Inverse Fourier triangle inequalities give 1/(2*pi*a^2) and
sqrt(2)/(pi*a^3). Plancherel gives squared norms 1/(8*pi*a^2) and
3/(8*pi*a^4), using integral p^3 exp(-2ap) dp=3/(8a^4).
Integrating these norms in r yields exactly the displayed J bounds.
Dominated convergence with finite J3 extends the bounds to s=R; that single
slice also has zero volume in the final norm. No derivative of w is taken.

Write L=sqrt(s)q and A=grad_orth L. On R<=s<=Z=2R,

    F_inf=sqrt(Z)*q_inf,          F2=sqrt(Z)*q2,
    A_inf=sqrt(Z)*(q_inf/2+Z*g_inf),
    A2=sqrt(Z)*(q2/2+Z*g2),
    M=[(2+sqrt(3))*A_inf*A2 + (3sqrt(3)/4)*F_inf*F2]/sqrt(2).

Indeed A=sqrt(s)*(e_s*q/2+s*grad_3 q). The existing stress Frobenius
inequality and ||v^2||_2<=||v||_inf||v||_2 give ||T_hat(s)||_2<=M.
Every J already includes 1/Q, so M includes Q^-2 without another radial
mass multiplier.

For s>=Z, s-R>=s/2. Retain the existing deep constants, now with n=N/Q:

    c0=2n/pi,                   d0=2n/sqrt(8*pi),
    c1=8sqrt(2)n/pi,            d1=4n*sqrt(3/(8*pi)),
    H=[(2+sqrt(3))*(c0/2+c1)*(d0/2+d1)
       +(3sqrt(3)/4)*c0*d0]/sqrt(2).

They bound q_inf<=c0/s^2, q2<=d0/s, grad_inf<=c1/s^3,
grad2<=d1/s^2, hence ||T_hat(s)||_2<=H/s^2. H also contains Q^-2.
Integrating the squared norms with hyperbolic volume s^-3 ds d^2U gives

    source_L2 <= W sqrt[M^2*(R^-2-Z^-2)/2 + H^2/(6 Z^6)].

W multiplies once because the original source measure sums individual
leg stresses after squaring each leg. It is not a squared sum of legs.
The source64 target uses twice the interval sum of the original stored
source_grid(64,128) one-cap weights. The separate continuous target uses
continuous_source_mass(ctx,512), the existing positive interval enclosure.
No discrete-to-continuous approximation error is inferred from these masses.

## Kernel and Evaluation

The existing majorant_terms helper supplies C at D0=4. For the requested
observers z0=.8,1 and D=8,12,16,20,24,28,32, D exceeds both D0 and
log(z0/R). The same exterior kernel formula is

    K^2 = pi*(z0/R)*C^2*exp(-3D)
          *[(1+D)^2/3+2(1+D)/9+2/27],
    response_orth <= 16*pi*|G_N|*K*source_L2,
    response_cov  <= response_orth/z0^2.

The script reports per unit |G_N|. At 50 interval digits, the majorants
are approximately J1=5.56621115, J2=29.23598495, J3=167.25386247,
M=7190.19125919 and H=104.42210335. The source64 source norm majorant is
about 699.73145949; the continuous-mass majorant upper endpoint is about
719.21581362. Only upper endpoints certify an upper bound, including when
the continuous mass interval has a nontrivial width.

The following covariant majorant upper endpoints are rounded upward to six
significant digits for readability. Exact rational endpoints and both
orthonormal and covariant rows are available from evaluate() / the CLI.

| D | source64 z0=.8 | source64 z0=1 | continuous z0=.8 | continuous z0=1 |
|---|---:|---:|---:|---:|
| 8  | 2.39556 | 1.71412 | 2.46226 | 1.76185 |
| 12 | 8.48007e-3 | 6.06785e-3 | 8.71620e-3 | 6.23681e-3 |
| 16 | 2.73225e-5 | 1.95504e-5 | 2.80834e-5 | 2.00948e-5 |
| 20 | 8.33495e-8 | 5.96401e-8 | 8.56704e-8 | 6.13008e-8 |
| 24 | 2.45332e-10 | 1.75546e-10 | 2.52164e-10 | 1.80434e-10 |
| 28 | 7.04121e-13 | 5.03828e-13 | 7.23727e-13 | 5.17857e-13 |
| 32 | 1.98332e-15 | 1.41915e-15 | 2.03854e-15 | 1.45866e-15 |

## Verification and Report Interface

Run the focused tests without bytecode/cache writes and with one library
thread:

```sh
env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python -B -m pytest -p no:cacheprovider tests/test_holographic_bulk_exterior_radial_tail_bound.py -q
```

Tests check exact cutoff factorization and endpoint order, independent
high-precision integration of actual J1,J2,J3 (sanity, not proof), source
mass linearity, inverse normalization squared in stress, both observers and
all cutoffs, decreasing tails, 30/50-digit interval overlap, covariant
scaling, invalid inputs, and exclusive output collision handling without
writing a report.

After parent review, the report interface is:

```sh
python -B scripts/holographic_bulk_exterior_radial_tail_bound.py --output NEW_PATH.json --dps 50
```

The output parent directory is created if necessary. The CLI uses exclusive
creation ('x'), rejects existing paths, records source weight and input file
hashes, and reuses the existing exact interval endpoint serializer. It has
no default production path. This command has not been run to write a report.
Set library thread limits externally as in the test command; importing the
module does not modify the caller's environment or bytecode settings.

This is an analytic exterior tail bound for ideal continuous capped-Gaussian
legs and the recorded continuous collar. It does not certify finite-ball
quadrature, Gaussian/cap/source approximations, collar integration error,
the collar contribution, or a full metric. There is no entropy, novelty,
or unification claim. The parent's active collar run is outside this task.
