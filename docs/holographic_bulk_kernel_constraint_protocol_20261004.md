# Initial Scalar Constraint Kernel Protocol

October4,2026. Classify the preceding turn as progress: all-spin source
and initial constraint obstruction proved under stated assumptions; compact
Ward test qualified, large spectral and coarse Ward failures preserved.
This batch constructs the required initial scalar constraint block, not
an assumed identification with the paper's complete gauge-fixed kernel.

On the initial Poincare hyperbolic plane gamma=(dz^2+dx^2)/z^2, let
L=Delta_gamma-2. In conformal spatial gauge s_ij=-u gamma_ij, the ADM
Hamiltonian constraint gives L u=16piG tau_nn. Test the positive Green
function

```text
w=1+((z-z0)^2+(x-x0)^2)/(2zz0),
K=Q1(w)/(2pi), Q1(w)=w/2 log((w+1)/(w-1))-1,
L K=-delta_gamma, u=-16piG integral K tau_nn dSigma.
```

Require exact radial homogeneous equation, logarithmic delta flux -1,
normalizable asymptotic decay and Dirichlet image K_D=K(X,Y)-K(X,Yreflected)
at the original half-space edge x=0. For the actual advanced probe,
tau_nn=(3/(16pi sqrt2))z^2 Htt and u/G=(3/sqrt2)q.

The probe's initial support is x in[.4,3.6],z<=1.3. Keep a finite domain
x in[0,3.7],z in[epsilon,1.4]. Its only nonzero q boundary data lie on
z=epsilon. Evaluate source and boundary terms independently:

```text
I=integral_domain K Htt dz dx,
B=integral_bottom (q K_z-K q_z) dx,
q(X)=B-I for X inside,
0=B-I for a reflected observation point outside.
```

Evaluate full and reflected kernels on the same source grid, then their
Dirichlet difference. A four-triangle Duffy map about the interior
observation point uses radial coordinate a^2 to resolve the logarithmic
singularity. Source jets come from the exact plane implementation, not
the spectral construction or the Green identity being tested.

Use the original-fold points(rho,Y)=(1.8,.4),(1.95,.5); map to(z,x).
Grid/source/epsilon configurations(96,384,.03),(128,384,.03),
(192,384,.03),(192,512,.03),(192,512,.015). Require relative full and
Dirichlet reconstructions and separate128to192/source384to512 refinements
below1e-6; reflected zero and its refinements absolute1e-7. Require the
epsilon change of the boundary-completed answer below the same limits.
Record the nonzero discarded-bottom error, without presuming its size.
No cutoff exhaustion or full causal metric kernel is established by this
finite-region identity. Stop/freeze failures rather than fit a coefficient.

Use at most10 independent single-BLAS-thread source cases. Obtain an
independent analytic challenge of contact interpretation, momentum sector,
half-space domain and actual paper conventions before claiming a kernel
completion. The selected diagram, cap/fold sum, surface charges and
matter/state/counterterm ledger remain required.
