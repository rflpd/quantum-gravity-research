# Finite amplitude holographic entropy test

September 30, 2026. Frozen before implementation and pilot results. This
bounded batch tests the first-order smooth-shell prediction at nonzero
energy, not a new gravitational theory. Keep all failed gates. Do not
alter the completed first-order report or use its agreement as a substitute
for validating the nonlinear geodesics.

## Equations and observables

Use the preceding QNEC conventions and m(v)=epsilon*[1+tanh(a*v)]/2.
For ds^2=z^-2[-(1-m*z^2)dv^2-2dv dz+dx^2], take y=log(z), h=z*p_z.
Canonical Hamiltonian 2H=-2z*p_v*h+(1-m*z^2)*h^2+z^2*p_x^2=1 gives

```text
dv/dtau = -z*h
dy/dtau = (1-m*z^2)*h-z*p_v
dx/dtau = z^2*p_x
dp_v/dtau = (1/2)*z^2*m'(v)*h^2
dh/dtau = m*z^2*h^2+z*p_v*h-z^2*p_x^2
dp_x/dtau = 0
```

Derive these from the canonical Hamiltonian and verify preservation of H
symbolically. Solve with scipy.integrate.solve_bvp on u in [-1,1],
tau=U*u, treating U as the seventh unknown. Six endpoint position
conditions and 2H(left)=1 give seven boundary conditions. Length is 2U.
Coordinates at the left are (v,x,z)=(t+lambda-zcut,-l/2+s*lambda,zcut),
and at the right (t-zcut,l/2,zcut). Only their boundary limit is physical;
test the radial regulator explicitly. Smooth branches connected to the
vacuum are sought, not a proof of global HRT minimality.

Hamilton-Jacobi gives A'=-p_v(left)-s*p_x(left). Differentiate this
momentum with a four-point central derivative for A''. Cross-check with
five-point second differences of the proper length. Subtract the exact
finite-cutoff vacuum combination before forming

```text
q_epsilon = M(t) - [(A''-A0'')+(A'^2-A0'^2)]/epsilon.
```

This subtraction removes the vacuum regulator artifact; it does not
remove mass-dependent cutoff effects. Those must be refined separately.
At lambda=0, A0'=-2s/sqrt(l^2+4*zcut^2) and
A0''=-4*(l^2+2*zcut^2)/[l*(l^2+4*zcut^2)^(3/2)].

## Vacuum and thermal controls

The finite-cutoff vacuum length is 2*asinh(sqrt(D)/(2*zcut)),
D=l^2-2s*l*lambda. Its exact trajectory supplies the initial guess.
Check its tangent against the Hamiltonian ODE and its endpoints.
Check the symbolic Hamiltonian identity before physical runs.

For constant positive m, an independent equal-cutoff BTZ length obeys

```text
cosh(A) = [cosh(sqrt(m)*dx)
          -(1-m*zcut^2)*cosh(sqrt(m)*dt)]/(m*zcut^2),
dx=l-s*lambda, dt=-lambda.
```

Check vacuum/BTZ lengths and first derivatives with l=2, zcut=.001,
lambda=-.001,0,.001, m=0,.01, both directions. Length and momentum
absolute errors must be <1e-7. Check unit norm along all solved curves
to1e-7 and boundary mismatch to1e-8. A converged collocation flag alone
is insufficient. BTZ controls assume the exterior, not horizon crossing.

## Bounded pilot and thresholds

Set l=2,t=1, A=a*l=16 for both directions and A=64 inward only.
For each use epsilon=.01,.005,.0025, so epsilon*l^2<=.04.
Use zcut=.001, lambda step .0005, BVP tolerance1e-9 (initial mesh401,
maximum30000 nodes). For the smallest epsilon in each setting refine
step to.00025, zcut to.0005 and tolerance to1e-10, one change at a time.
Keep all absolute and prediction-relative differences; scale the decision
threshold by 1+abs(q_linear) only to avoid unstable division near zero.

Frozen numerical gates: each refinement and momentum-vs-length q
discrepancy <1e-3*(1+abs(q_linear)); BVP status0, norm/boundary controls
above. Frozen physical challenge: at smallest epsilon the discrepancy
from first order <.03*(1+abs(q_linear)); it decreases as epsilon is
halved unless it is already beneath three times the measured numerical
refinement scale. These are pilot acceptance thresholds, not certified
remainder bounds or arbitrary-energy claims. Report both relative and
absolute errors; the outward response can be much smaller than one.

Use deterministic one-thread solvers, exclusive-create report, source and
script hashes, exact replay and focused tests. This small pilot does not
warrant launching 32 simultaneous high-memory boundary solvers. If it
fails numerical qualification, diagnose on these cases, preserve failures,
and do not replace them with easier settings. No broad parameter scan.

## Claim boundary and next gate

Passing would establish finite-energy numerical support only for these
settings on the vacuum-connected extremal branch. Require a controlled
nonlinear correction or uniformity test and prior-art audit before claiming
a distinct physical prediction. Large-c HRT connects CFT entanglement to
geometry but is not a computation of bulk-loop entanglement. Many-worlds
is neither assumed nor tested. Global branch selection, finite-c and a
microscopic realization remain separate limitations.

Sources: the archived 1901.04499v2 for the physical context; the
[SciPy 1.11.4 BVP documentation](https://docs.scipy.org/doc/scipy-1.11.4/reference/generated/scipy.integrate.solve_bvp.html)
for the numerical API. The Hamiltonian variables, vacuum subtraction and
pilot are local derivations/choices, not attributed to that API reference.
