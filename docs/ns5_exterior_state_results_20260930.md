# NS5 Exterior Field Reference State

September 30, 2026. The frozen exterior-state batch is complete. A full
linear-field reference for the retained tensor singlet now replaces the
four-input oscillator examples as the quantum covariance baseline. It is
not the full NS5 string state or an interacting quantum-gravity result.

The important scope correction is spectral: E=1 is the threshold for waves
incident from infinity, not the bottom of the exterior field spectrum.
Horizon-incident modes with 0<E<1 contribute to a local receiver. For the
previous smooth receiver their continuum contribution is approximately
0.0595073*epsilon, about 14% of the total regulated variance. Omitting them
does not define the same local canonical field. This is established-model
consistency, not a newly discovered effect or an astronomical measurement.

## Artifacts and Execution

- Frozen protocol: `docs/ns5_exterior_state_protocol_20260930.md`.
- Implementation: `scripts/ns5_exterior_state.py`.
- Tests: `tests/test_ns5_exterior_state.py`.
- Report: `data/derived/ns5-exterior-state-v1/report.json`.
- Source PDF and acquisition receipt: `data/raw/ns5-exterior-state-v1/`.
- Extracted source: `data/derived/ns5-exterior-state-v1/passivity_source.txt`.

Report SHA256:
`c0cc47b67d6ae6dfb1bdeb5d2ebd65c8a14ae848f2b2f0f1545f5aef32702b98`.
Script SHA256:
`b40d2827421ae6400ab3a21a8f21e0ce2e7e0b223b137503c625d7be0a1a3b9d`.
Protocol SHA256:
`5a4361d3ce3b37148501508f104e0b3b64b84e2aaa18c177c8fe69e98b98aa95`.
The script verifies its quantum-map parent and recursive source receipts.

Executed with NumPy1.26.4, SciPy1.11.4, SymPy1.12. Six box jobs ran with at
most six workers; 144 continuum quadrature cases plus eight infrared fixtures
ran with up to 32 workers. Each worker used one numerical thread. All modes
of each lattice Hamiltonian were included, up to 12,799 modes. No eigenvector
arrays are retained on disk. Whole-report replay was exactly equal.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_exterior_state.py --workers 32 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py'
```

Eight new tests and 47 selected NS5 tests passed. The pre-existing adaptive
pairing quadrature warning in `ns5_quantum_response_map.py` remains visible;
its independent Gauss audit passes. No warning was suppressed. All batch
processes have terminated. No goal or acceptance gate was weakened.

## Exterior Coordinates and Action

Set L=1 for the following coordinate equations. With
U=2exp(u/sqrt(2))-1 and W=-V=2exp(-v/sqrt(2))-1, define

```text
t = log(U/W)/2, x = log(UW)/2
X = 1+exp(2x), f = exp(2x)/(1+exp(2x))
ds^2 = L^2 f (-dt^2+dx^2)
psi = sqrt(X) q
Veff = f' + f^2 = 2f-f^2
S2 = C/2 integral dt dx [psi_t^2 - psi_x^2 - Veff psi^2]
     + C integral dt dx partial_x(f psi^2/2).
```

The pullback metric components, field-rescaling boundary divergence and
potential identity have zero symbolic residuals. The canonical equation is
psi_tt+H psi=0, H=-partial_x^2+Veff. Since Veff is smooth, bounded, real and
nonnegative, H is self-adjoint on H^2(R) and nonnegative. Its quadratic form
rules out a square-integrable zero mode: zero form would require both a
constant function and Veff*psi=0. The two asymptotic limits Veff(-infinity)=0
and Veff(+infinity)=1 give a horizon continuum beginning at zero; the
infinity incident channel opens only at E=1.

Two exact zero-energy solutions are

```text
yg = sqrt(1+exp(2x))
y0 = sqrt(1+exp(2x)) log(1+exp(-2x))
H yg = H y0 = 0
yg y0' - yg' y0 = -2.
```

At positive infinity y0~exp(-x), while at negative infinity y0~-2x and
y0'~-2. Any solution bounded at positive infinity must be proportional to
y0, which is unbounded at negative infinity. Thus there is no bounded
zero-energy resonance. These are analytic statements about the full-line
operator, not conclusions inferred from positive finite-box eigenvalues.

## Infrared Normalization

For 0<E<1 the right-decaying real solution solves
y''=(Veff-E^2)y. At xL=-B extract

```text
Ain = exp(-i E xL) (y(xL)-i y'(xL)/E)/2
psi_H = y/Ain
```

so the horizon-side incoming wave exp(i E x) has amplitude one for the
time dependence exp(-i E t). The right-decaying normalization cancels.
Choosing the zero-mode convention above gives Ain~i/E and
psi_H~-i E y0 on compact exterior sets. Consequently the receiver spectrum
is locally integrable at E=0:

```text
R = integral du dv w(u)w(v) q(u,v)
w(s) = normalized smooth bump supported in (.40,.48)
a(E) = integral du dv w(u)w(v) exp(-i E t) psi_H(x,E)/sqrt(X)
rho_R(E) = |a(E)|^2/(4 pi E)
lim_E->0 rho_R(E)/E
  = [integral du dv w(u)w(v) log(1+exp(-2x))]^2/(4 pi)
  = 0.05192916095404033.
```

The same compact-support estimate applies to general smooth test functions,
not just this positive bump. The absence of a zero resonance is essential:
the free massless scalar on the whole 1+1 line would not have the same
infrared behavior. At E=1/128 the measured slope differs from the analytic
limit by 0.0103905%; moving B12 to B16 changes it by 9.37e-10 relatively.

## Linear State Qualification

The candidate quasifree state is defined by spectral calculus on the
full-line operator, not by treating a numerical wall as a physical horizon:

```text
epsilon = hbar/C
Wpsi(t,x;t',x') = epsilon [exp(-i sqrt(H)(t-t'))/(2 sqrt(H))](x,x')
Wq = Wpsi/(sqrt(X(x)) sqrt(X(x'))).
```

The covariance is positive, is a bisolution, and has the canonical
antisymmetric part. In particular its equal-time derivative gives
[psi(t,x),psi_t(t,x')]=i epsilon delta(x-x'). Compact smearing and the
infrared estimate above supply the low-energy existence check; smooth
spacetime smearing controls high frequencies. The positive-frequency Fock
construction is a ground state for static time translations.

[Sahlmann and Verch, math-ph/0002021v1](https://arxiv.org/html/math-ph/0002021v1),
section3.2 and theorem5.1, cover dimension m>=2. Their hypotheses are a
stationary globally hyperbolic spacetime, a passive state, a two-point
bisolution modulo smooth terms, and weak locality. The conclusion is a
microlocal spectrum inclusion. Here the canonical wave operator is the
Minkowski 1+1 wave operator plus a smooth static potential. The spectral
ground state is passive; its CCR causal propagator vanishes at spacelike
separation. These verify the hypotheses for this linear canonical sector.
Smooth nonzero field rescaling on the exterior transfers the local
wavefront statement to q. This application is our inference, not an NS5
result stated in that paper.

The theorem does not certify an extension across a horizon. The source
explicitly distinguishes exterior regularity from global extension in its
Schwarzschild discussion. We likewise claim no Hartle-Hawking, Unruh or
thermal NS5 state here, no full-string stability, and no interacting
renormalized stress tensor. The different vector-field Hadamard-equivalence
paper math-ph/0008029 assumes dimension>=3 and is not used for this2D claim.

The archived PDF is 361,435bytes, SHA256
`aa8344f1954570a75d53ae0fff28d588c68588b67554b0826e961b97f3253c0b`.

## Numerical Results

Dirichlet boxes use the second-difference spatial operator and continuum
normalization phi_n=eigenvector_n/sqrt(dx). Linear interpolation to receiver
points is part of the regulator. With the receiver still integrated in
du dv, no coordinate Jacobian is inserted a second time:

```text
Var(R)/epsilon = sum_n |integral du dv ww exp(-i omega_n t)
                                     phi_n(x)/sqrt(X)|^2/(2 omega_n).
```

| B | dx | Modes | Variance/epsilon, Gauss64 |
|---|---|---|---|
| 16 | .02 | 1599 | .408463589614 |
| 24 | .02 | 2399 | .408555505669 |
| 32 | .02 | 3199 | .408587811197 |
| 24 | .01 | 4799 | .412904773423 |
| 32 | .01 | 6399 | .412937078213 |
| 32 | .005 | 12799 | .413977619659 |

The fine-spacing difference is 0.251352%, below the frozen2% gate; the
B24/32 difference at dx.01 is 0.007823%, below1%. Maximum Gauss48/64 total
variance difference is 0.005590%, below0.2%. Modes above E256 contribute
5.36647e-7 of the finest total, below0.1%. This tail estimate is only for
the chosen regulated receiver, not a rigorous continuum tail or stress bound.
The listed digits are replay identifiers, not continuum precision claims.

Independent subgap continuum integration gives

```text
integral_0^1 rho_R(E) dE                    = .059507297812579
integral_0^1 cos(pi E/2)^2 rho_R(E) dE      = .0115557012771662
finest box, same filtered subgap           = .0115140704072694
filtered continuum/box relative difference = .003602626002381
```

The 48/96-node transformed continuum quadratures agree to 2.10e-15
relatively; that agreement alone does not bound ODE or endpoint systematic
errors. The filtered box comparison differs by 0.3603%, below5%.
The sharp unfiltered band converges less regularly as box modes cross E=1;
its finest value .0589689470096362 is retained, not replaced by the continuum
number. Dividing the continuum subgap contribution by the finest total
gives about14.4%, an approximate diagnostic combining the two regulators.

Dropping all subgap modes would replace the full equal-time commutator
kernel by a spectral projection missing 0<E<1. Merely rescaling the
remaining covariance cannot recover that missing projector. This necessary
canonical-completeness constraint is what the batch establishes for later
state-dependent calculations. It is not evidence against string theory.

## Normalization and String Control

Let the parent string-frame action have coefficient 1/(2 kappa_10,0^2)
in front of exp(-2Phi), with the constant coupling NOT absorbed into that
kappa. For the same tensor normalization and unit internal flat metric,
integration over spectator volume V5 and an S3 of radius L gives

```text
Phi = Phi_tip - log(X)/2
g_tip = exp(Phi_tip)
C = V5 * 2 pi^2 L^3 / [(2 kappa_10,0^2) g_tip^2].
```

Both the volume convention and the parent dilaton convention matter. A
finite normalization volume can regulate the zero spectator momentum mode;
it does not establish that a compactified quantum theory has no additional
sectors. No numeric C or physical fluctuation amplitude has been assigned.

Using L^2=k alpha', the derived curvature and local scales are

```text
alpha' R2 = 4/(k X), alpha' R_S3 = 6/k
g_s^2(x) = g_tip^2/X
alpha' omega_local^2 = E^2/(k f).
```

Necessary local conditions are 1/k<<1, g_tip^2/Xmin<<1 and
Emax^2/(k fmin)<<1, together with small perturbations. On the anchored
diamond Xmin=1.404377 and fmin=.2879405; on the receiver support they are
1.701835 and .412399. The finest receiver has about0.0523% of its variance
above E128. Controlling even that finite band over the whole diamond
requires k much larger than approximately5.69e4 by the proper-frequency
criterion. This is a necessary scale estimate, not a chosen valid model
point or a bound on all alpha' corrections. The effective-field covariance
formally includes arbitrarily high frequencies; its convergence must not be
mistaken for a UV-complete string calculation.

As x approaches the horizon f tends to zero. No finite k controls all
static frequencies uniformly there by this local criterion. Neither the
small receiver tail nor a weakly curved patch establishes global string
control, a small renormalized vacuum stress, or quantum truncation closure.

## Decision and Next Work

The last user-facing exchange only explained goal controls; it produced no
research evidence. This resumed batch implemented and executed the pending
protocol, changing authoritative state and the next scientific action.

The broad goal remains open. Do not repeat these box grids or advertise
their convergence as discovery. The next bounded task is to derive a
state-dependent gravitational observable from this full-field covariance:
identify the smeared stress/dilaton source and its retarded gravitational
response in the anchored chart, then derive the corresponding connected
quantum correlation at controlled perturbative order. Check Ward identities,
contact terms, state dependence and required renormalization before numbers.

Prefer a necessary response/noise consistency relation that can be tested
independently over another arbitrary oscillator truncation. Compare that
specific relation with prior art before claiming distinctness. A Gaussian
two-point function is not itself a gravitational entanglement result. The
boundary/dressing prescription and the omitted quantum string sectors remain
explicit acceptance gates, not assumptions silently filled in by this batch.
