# Boundary finite parts and exact-source convergence

## Verified numerical result

Report: data/derived/holographic-bulk-boundary-bessel-v1/report.json
SHA256: 8fda9e0736ee3f482afb819ea18d14a8636fd7bc74b87bae1c40f7820b0de6a9.
All five predeclared gates pass; fresh full replay matches, including
the three input hashes. Two focused tests pass; no full-suite
claim. The production precision is35 decimal digits, not35 digits of
proven physical accuracy. No failures occurred in this batch.

Independent K2 radial integrals and the K1/K0 identity agree within the
working precision at all eight samples (stored difference rounds to0).
At z=.01 the worst relative leading-rate errors are1.704e-4 for A and
7.821e-3 for B. Both decrease at every tested halving.
The compensated quadratic residual decreases from .0092190 to .00166065
at p=.5 and1.67073 to .338328 at p=2. These are finite-z residuals,
not a claim that numerical q_(2) has already become exactly zero.
The exact absence of q_(2) follows from the expansion proof below.

## Uniform multiplier proof

Assume exact J in C_c^infinity(R^2), Jhat(P)=integral exp(-iP.x)J(x)dx,
p=|P|, v=pz. All C^k norms below are maximum sup norms of tangential
derivatives through order k. Define

    L(v)=integral_v^infinity K2(u)du
        =2K1(v)-integral_v^infinity K0(u)du
    H(v)=integral_v^infinity (u^2-v^2)K2(u)du
    E(v)=L(v)-2/v+pi/2.

Then H'=-2vL, H(0)=3pi/2 and

    0 <= E(v) <= min(v/2,pi/2)
    0 <= 3pi/2-H(v) <= min(4v,3pi/2).

Proof: (vK1)'=-vK0 and positivity give K1<=1/v. Consequently
v^2 K2(v)=2-integral_0^v t^2 K1(t)dt, so
0<=E'=2/v^2-K2<=1/2. Use E(0)=0 and E(infinity)=pi/2.
Also 0<L<=2/v, giving 0<=-H'<=4. The constants at zero follow
from the convergent series/integrals, not fitted numerical values.

The standard small-argument series used here is recorded in
[NIST DLMF10.31.1](https://dlmf.nist.gov/10.31.E1).
It gives L=2/v-pi/2+v/2+O(v^3(1+|log v|)); integrating H' gives
H=3pi/2-4v+pi*v^2/2-v^3/3+O(v^5(1+|log v|)).
For v>=1, the positive cosh integral in
[NIST DLMF10.32.9](https://dlmf.nist.gov/10.32.E9)
and cosh(t)-1>=t^2/2 bound Knu(v)<=c*exp(-v)/sqrt(v), nu=0,1,2.
One may take c=sqrt(pi/2)*exp(2). Then L obeys the same bound and
H<=4c sqrt(v)exp(-v). The SUBTRACTED expressions have polynomial,
not exponential, large-v bounds. Both source pages checked October13.

Let M_(k,s)=(2pi)^-2 integral (1+p)^k p^s |Jhat|d^2P. Fourier inversion
with the bounds above gives

    ||A-pi*J/(2z)-AFP||_Ck <= pi*z*M_(k,2)/8
    ||B-B0||_Ck <= pi*z*M_(k,0)
    AFP_hat=-pi^2*p*Jhat/8, B0_hat=3pi^2*Jhat/(8p).

No zero-mean assumption is needed. The1/p multiplier is integrable
against the two-dimensional measure p dp dtheta at p=0; its value at
the isolated origin is immaterial. This does not define a periodic
zero mode. Schwartz decay controls infinity and every tangential
derivative. Finite source quadrature must not be substituted into this
Schwartz argument as though it were the exact source.

For N_k=(2pi)^-2 integral (1+p)^k p^4(1+|log p|)|Jhat|d^2P,
split pz<=1 and pz>=1 in the series bounds to obtain, for0<z<=1,

    F=aJ/z+bz Delta J+R_F
    A=aJ/z+AFP-bz Delta J+R_A
    B=B0-2azJ-z^2 AFP+(2b/3)z^3 Delta J+R_B
    a=pi/2, b=pi/8
    ||R_F||_Ck+||R_A||_Ck <= c z^3(1+|log z|) N_k
    ||R_B||_Ck <= c z^5(1+|log z|) N_k.

For the high-frequency subtractions the dimensionless F,A,B remainders
are bounded by constants times v^4,v^3,v^5 respectively. For low
frequencies use |log(pz)|<=|log p|+|log z|. These are tangential norm
statements, not unrestricted joint smoothness through z=0.

## Boundary completion and remaining physical requirements

In a collar with cutoff1, the PBH vector has
xi^z=z*sigma, xi^i=epsilon^i-z^2*partial_i sigma/2,
sigma=-C*AFP/2, epsilon=-C*grad B0/4, C=3/sqrt(2).
Its compact tangential Lie tensor is -q0+(C/2)z^2 Hess AFP.
Combined with q=C(F-A)I+(C/2)Hess B this yields

    q_comp=Cz[2b Delta J I-a Hess J]+O_Ck(z^3(1+|log z|)).

Use N_(k+2) for Hess B remainder control. The leading metric and the
ordinary z^2 coefficient vanish globally. Off source all local J jets
vanish, and the sharper separated expansion is

    q_comp=(4C/3)z^3 [integral J(b)/|x-b|^6 d^2b] I+O_Ck(z^5).

This is consistent with zero separated primary mixed boundary stress.
It is stronger than conservation/tracelessness alone, which can allow
nonzero homogeneous stress data. It is NOT proof of zero full renormalized
response on source support, nor a determination of contact terms.

Correction to the earlier finite-part note: B0 itself is the ordinary
locally integrable convolution (3pi/16) integral J(b)/|x-b|d^2b, including
on source. AFP and naive singular differentiated kernels require the
distributional prescription. Earlier frozen records are not rewritten.

Internal analytic reviewer Jason,01a13560-e0a8-7571-be34-22c247e00a35,
supplied the uniform bounds, expansion control, PBH coefficient check
and wording correction. Read-only review; no reviewer numerics or
external validation. Reviewer completed and was closed; production,
tests and replay all terminated successfully. This is not a novelty claim.

Next establish convergence of the EXACT finite-heat outer remainder
to this completion, with the declared wall/heat removal order; retain
the shrinking collar in source/reference and surface pairings. Its
global admissibility, contacts and actual QES symplectic term remain
uncomputed. Do not replace the regulated remainder by xi_b prematurely.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_boundary_bessel.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_boundary_bessel.py -v
```
