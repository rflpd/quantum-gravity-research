# Nonlinear entropy response from geodesic perturbations

September 30, 2026. This is the next analytic and numerical method, not an
executed nonlinear prediction. The finite-energy pilot is completed. Its
negative deviations suggest a resolvable correction, but fitting them is
not an independent theoretical prediction.

## Independent amplitude identity

For the stationary proper length A_geo(epsilon,lambda) with endpoints
fixed when epsilon varies, the local metric derivative is
partial_epsilon g_vv=M(v). The first-variation formula therefore gives

```text
d A_geo/d epsilon = (1/2) integral M(v) (dv/dtau)^2 d tau
                 = (U/2) integral_-1^1 M(v) z^2 h^2 du.
```

Here tau=U*u and dv/dtau=-z*h. Endpoint motion under lambda is a separate
derivative and must not be omitted or conflated with the amplitude
derivative. The mass profile and radial cutoff are held fixed. For M>=0,
this identity predicts monotonic geodesic length on a differentiable
stationary branch; it is not a theorem about all QNEC derivatives or
global branch changes. This follows directly from local metric variation,
not from fitting the pilot values.

Write the state as Y=(v,y,x,p_v,h,p_x) with y=log(z). If
Y_u=U*f(Y,epsilon), its amplitude derivative W=partial_epsilon Y and
V=partial_epsilon U solve

```text
W_u = V*f + U*(f_Y*W + f_epsilon).
```

The position components of W vanish at both endpoints. The seventh
linearized boundary condition is (2H)_Y*W+(2H)_epsilon=0 at the left.
Derive f_Y and f_epsilon symbolically and test them independently by
finite differences. Do not finite-difference two nearly identical full
geodesics as the sole definition of this response.

Let A_geo=A0+epsilon*A1+epsilon^2*A2+O(epsilon^3), with coefficients
defined without factorials. At epsilon=0 the integral identity gives A1
and its amplitude derivative gives

```text
2*A2 = (V/2) integral M*z^2*h^2 du
     + (U/2) integral z^2*[M'*W_v*h^2
                          +2*M*W_y*h^2+2*M*h*W_h] du.
```

All quantities on the right are evaluated on the vacuum geodesic and
its inhomogeneous Jacobi response. This is a proposed independent way
to obtain A2 with the cutoff fixed, not an already-verified number.

## Nonlinear QNEC coefficient

With primes denoting the same null endpoint derivative as before,

```text
q_epsilon = q1 + epsilon*q2 + O(epsilon^2),
q2 = -[A2''+2*A0'*A2'+(A1')^2].
```

The last term is required by the nonlinear entropy contribution. Removing
it to improve agreement is forbidden. Use finite-cutoff A0 and separately
refine the regulator before comparing to the continuum. The pilot's
cutoff shift already matters at the percent level of the A64 nonlinear
deviation; it cannot be ignored when qualifying q2.

## Bounded next batch

1. Implement the linearized BVP and the amplitude integral identity.
   Check vacuum and constant-mass BTZ analytic amplitude derivatives.
2. Freeze the numerical supplement before obtaining q2 for the same
   A16 inward/outward and A64 inward settings. Fix tolerances and cutoff
   refinements using control accuracy, not desired coefficient values.
3. Predict q2 without fitting finite-energy data, then compare against
   the retained pilot at all three energies. Separate physical truncation
   from numerical and radial-regulator errors.
4. Check whether subtraction of epsilon*q2 leaves the expected
   quadratic-in-epsilon remainder in q_epsilon. Retain a failed scaling
   test and investigate nonuniform limits rather than retuning powers.
5. Audit prior art for the exact smoothing and nonlinear relations and
   qualify what is a reproduction, a local derivation or potentially new.
   Reassess the full goal against both scope and control limitations.

No large download, blind parameter sweep or new speculative interpretation
is authorized by this note. The aim remains a challenged relationship
between quantum-information observables and gravitational dynamics, not
a claim to solve quantum gravity through numerical precision alone.
