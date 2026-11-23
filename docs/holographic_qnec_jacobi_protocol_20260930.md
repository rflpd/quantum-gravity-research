# Nonlinear shell response numerical contract

September 30, 2026. Frozen before obtaining the nonlinear coefficients.
Execute the derivation in holographic_qnec_nonlinear_next_20260930.md.
This is an independent perturbative prediction, not a fit of the saved
finite-energy results. Preserve prior reports and every failed gate.

## Model and method

Same classical AdS3 shell metric, large-c entropy and null direction
conventions as the completed finite-energy pilot. Solve the inhomogeneous
linearized canonical BVP about the exact finite-cutoff vacuum geodesic
for W=dY/d epsilon and V=dU/d epsilon. Use symbolic differentiation of
the Hamiltonian RHS and unit-norm boundary condition; challenge the
generated derivatives against separate numerical differentiation.

Compute A1 and A2 from the metric-amplitude integral identity in the
preceding derivation note. Check A1=2V independently. Compute A1' from
endpoint response momenta; A1'' from four-point differentiation of that
momentum. Compute A2' and A2'' from five-point length-coefficient
differences. Keep

```text
q1_cut = M(t)-A1''-2*A0'*A1',
q2_cut = -A2''-2*A0'*A2'-(A1')^2.
```

The prediction for the retained pilot is q1_cut+epsilon*q2_cut at its
same cutoff, not the continuum q1. Also retain the deliberately incomplete
q2_wrong=q2_cut+(A1')^2 to test the nonlinear entropy term. No tuning of
a sign, coefficient, exponent or offset against the finite-energy data.

## Independent static controls

For the equal-cutoff BTZ formula, write cosh(A_geo)=C0+epsilon*C1+
epsilon^2*C2+..., where D=dx^2-dt^2, dx=l-s*lambda, dt=-lambda:

```text
C0 = 1+D/(2*zcut^2)
C1 = (dx^4-dt^4)/(24*zcut^2)+dt^2/2
C2 = (dx^6-dt^6)/(720*zcut^2)+dt^4/24
A1 = C1/sqrt(C0^2-1)
A2 = C2/sqrt(C0^2-1)-C0*C1^2/[2*(C0^2-1)^(3/2)]
```

Evaluate these at 50-digit precision independently of the Jacobi solver.
Use l=2,t=1,lambda=-.001,0,.001, both directions,zcut=.001. Require
absolute A1,A1',A2 agreement<1e-8. Independently differentiate the exact
coefficients with mpmath to obtain thermal q2, require agreement<1e-5.
The omitted square term must spoil the thermal continuum cancellation.

Numerically challenge generated RHS and norm derivatives at three fixed
off-shell states at epsilon=0,.01 with step1e-6, tolerance1e-6 absolute.
Use both constant and smooth mass profiles. Check the linearized norm
along every solved curve to1e-8, endpoints to1e-9, BVP status0, and the
independent identity A1=2V to1e-8. These controls precede physical claims.

## Fixed nonlinear prediction

Exactly the pilot settings l=2,t=1, (A=a*l,s)=(16,-1),(16,+1),(64,+1).
Base zcut=.001, lambda step.0005, tolerance1e-10, mesh401/max30000;
Gauss8 on each adaptive mesh interval for the coefficient integrals.
Refine separately: step.00025, tolerance1e-11, Gauss12, zcut.0005.
Use relative-plus-absolute numerical threshold3e-5*(1+abs(q2)) for q2
refinements and1e-5*(1+abs(q1)) for q1. Report relative changes to the
actual coefficient too; these thresholds alone do not qualify a tiny
remainder. At refined cutoff compare q1 to the known continuum result.

Compare the base prediction to all nine retained finite-energy cases,
not just favorable cases. Also recompute their momentum-based gaps with
tolerance1e-10 as a direct-solver check at the same cutoff and step.
Do not overwrite the pilot. At each energy define a diagnostic noise
scale from the direct tolerance change plus Jacobi tolerance and
quadrature changes: delta_q1+abs(epsilon)*delta_q2. This is NOT a rigorous
error bound and intentionally excludes a cutoff change when comparing
quantities at the same cutoff. Endpoint-step changes are recorded
separately; finite-stencil artifacts must not be called continuum physics.

The predicted correction must improve absolute error by at least a
factor5 wherever the original discrepancy exceeds ten times this noise
scale. For adjacent energies differing by2, the corrected remainder
ratio must lie between3 and5 ONLY when both remainders exceed ten times
their noise scales. Otherwise label the scaling test UNRESOLVED, not
passed and not a physical failure. Preserve resolved scaling failures.
Report the squared-entropy omission as a negative control, with no
assumption that every individual setting separates it equally well.

## Provenance and boundaries

Exclusive-create JSON, hashed scripts/protocol/input reports, exact replay,
focused tests. No more astronomical data. Independent cases are small;
one numerical thread avoids oversubscription and allows deterministic
comparison. The prior turn made verified progress, with ten pilot gates
and exact replay; this batch addresses its unresolved nonlinear prediction.

Second-order holographic entropy via inhomogeneous geodesic/Jacobi response
is already established: Ghosh and Mishra, arXiv1607.01178 and1710.02088.
Do not claim this method as new. The exact time-dependent shell coefficient
and edge application require a fuller prior-art comparison. Neither a
search without matches nor agreement among local calculations establishes
novelty, finite-c control, global HRT branch selection or many-worlds.
