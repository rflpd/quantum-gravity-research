# Leading cap-source local Lorentzian stress

## Claim and scope

The cap-preserving leading scalar preparation converges in canonical,
vacuum-subtracted stress in every C^k norm on fixed compact real bulk
regions with z bounded away from zero. This supplies the local Einstein
source missing from the earlier state-vector convergence argument.
It does not identify the physical gravitational inverse or prove a
modular horizon integral, QES displacement, or entropy limit.

## Local bound

Use coordinates (t,z,x), g=diag(-1,1,1)/z^2 and m^2=-3/4. For ket
source u=(u_x,u_y), set a=-u_y, R^2=z^2+(x-u_x)^2 and

```text
D=R^2+(it+a)^2
K_u=(z/D)^(3/2)/sqrt(2*pi)
|D|^2=(t^2+a^2-R^2)^2+4*a^2*R^2.
```

The filter is zero for u_y>=-d/2, one for u_y<=-d, d=tanh(.25).
On its nonzero support, |D|>=d*z_min. For real t other than zero,
Im D=2ta is nonzero; at t=0, D is positive. Continue the branch from
t=0. At source infinity the real part grows quadratically, uniformly
on each fixed bulk compact. All fixed mixed source and spacetime
derivatives are consequently bounded on the supported region.

Define f_X(u)=chi_-(u_y) K_u(X) there and extend it by zero elsewhere.
Flatness of the smooth filter makes this a smooth extension. Do not
evaluate an excluded singular kernel before multiplying by zero.
For a source center b_y<=-d and standard Gaussian Z in two dimensions,

```text
L_ell,b(X)=E[f_X(b+ell*Z)]
sup_(X,b) |partial_X^alpha(L_ell,b-K_b)|
 <= ell^2 sup_(X,u) ||Hess_u partial_X^alpha f_X(u)||.
```

This is Taylor's integral remainder, with the centered linear term
zero and E|Z|^2=2. It holds also at b_y=-d. Products of the two legs
converge smoothly on products of bulk compacts, so their coincident
point-split leading stress is well defined. Specifically,

```text
B_ab[L]=partial_a L partial_b L
        -g_ab*((partial L)^2+m^2 L^2)/2
T_ell,ab=-sqrt(2) integral_caps J(b) B_ab[L_ell,b] db
||T_ell-T_0||_Ck(Q) <= C_(Q,k,d,chi)*ell^2*integral_caps |J|.
```

The same-cap bilinear has no conjugation between its two legs.
For our real reflected source the bra supplies the complex conjugate
of the ket result; there is no ket-bra product at this source order.
Each smeared leg solves the Klein-Gordon equation, hence this canonical
stress is conserved in the bulk. Finite-heat stress need not be traceless.

## Normalization and actual-source checks

For the unsmoothed leg, F=(z/D)^3 obeys

```text
B_ab[K]=3/(32*pi)*(Hess_ab-g_ab)F
T_0,ab=-3/(16*pi*sqrt(2))*(Hess_ab-g_ab)F
       =h_part,ab/(16*pi), at G=1.
```

The special Hessian identity is not asserted for a general smeared leg.
The null direction n=(1,0,1) has D_n K=3K*(t+i*b_y-x+b_x)/D.
The calculation smears each leg, squares it, and then integrates the
actual source. It does not square a coherent sum over source centers.

At ell=.01 the relative errors versus zero heat are 0.00348060,
0.00743224 and 0.00070401 at (t,z,x)=(0,.2,.1), (.15,.2,.1),
(.4,.3,-.2), respectively. Independent source refinement is at most
8.391e-7; heat quadrature refinement is at most 1.055e-6. The separated
finite-difference metric normalization error is 3.934e-8. All four
protocol gates pass. Negative tangent stress values are not a claim
about positivity of a complete finite-coupling state's energy.

## Reproduction and correction record

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_stress.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_stress.py
```

Full numerical replay including five input hashes and three focused
tests pass. Report:
data/derived/holographic-bulk-cap-stress-v1/report.json
SHA256 c080432d15e4b5739fbad98a475544a81fb5afc05051289e8ef49b08c28c4063.

Before replay, tuple point coordinates were normalized to lists to agree
with JSON reconstruction. The original report and script are preserved
as report.pre-replay-normalization.json and script.pre-replay-normalization.py
in the same output directory. The scientific JSON payload is exactly
unchanged; only script provenance changes. This was a serialization
correction, not a changed threshold or scientific failure.

## Remaining physical gate

Compact bounds do not control an unbounded horizon, asymptotic boundary,
or infinite modular boost. They also do not bound metric variations of
the regulator. The next required argument must transport the same
cap-preserving source through a physically specified gravitational
inverse and its horizon/surface operation, with explicit tail and
contact bounds. Neither an unrestricted plane-heat calculation nor
this local theorem can substitute for that argument.
