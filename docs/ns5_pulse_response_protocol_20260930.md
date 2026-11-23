# NS5 Finite Pulse Response Protocol

September 30, 2026. The previous goal turn made progress by checking the
classical NS5 reduction, interaction vertices and omitted equations. This
batch computes a finite characteristic response, not a string amplitude or
an entanglement observable. The quantum state and connected quantum kernel
remain open requirements of the broad goal.

## Equations and Reference Geometry

Derive directly from the retained covariant equations, using
ds^2=-exp(2rho) du dv, X=exp(-2phibar), Y=rho-phibar, phibar=phi-phi0.
The constant phi0 is absorbed into the positive action normalization, not
fixed to a strong-coupling value by the choice X=O(1). Set L=1 for the
dimensionless calculation. Check the evolution and constraints:

```text
X_uv = -exp(2Y),    Y_uv = -q_u*q_v/4,
q_uv = -(X_u*q_v+X_v*q_u)/(2X),
C_u = X_uu-2Y_u*X_u+X*q_u^2/2 = 0,
C_v = X_vv-2Y_v*X_v+X*q_v^2/2 = 0.
```

Verify d_v(C_u)=d_u(C_v)=0 using the evolution equations. The minimally
coupled CGHS theory (hep-th/9111056v1, equations 1-5) differs: its matter
kinetic term has no exp(-2phi). Archive this small primary PDF and explicitly
reject imposing Y=0 where q_u*q_v is nonzero in our model.

Use the regular exterior diamond 0<=u,v<=0.5. Fix rho=0 on both initial
null segments, making their coordinates affine with a fixed corner boost.
Vacuum embedding into Kruskal coordinates is

```text
U=2 exp(u/sqrt(2))-1,
V=1-2 exp(-v/sqrt(2)),
X0=1-U*V, Y0=log(2)/2+(u-v)/(2sqrt(2)).
```

Here X0(0,0)=2, partial_u log(X0)=+1/sqrt(2) and
partial_v log(X0)=-1/sqrt(2) at the corner. Both U>0 and V<0 throughout
the diamond; the horizon is outside it. Endpoint X is a scalar evaluated
at the intersection of characteristic rays anchored by these affine boundary
labels. This is a relationally specified classical response, not an
asymptotic scattering cross section.

## Incoming Pulses and Consistent Boundary Data

On v=0 set q=a*f(u); on u=0 set q=b*f(v), with
f=exp(4-1/[s(1-s)]) for s=(coordinate-0.1)/0.3 in (0,1), otherwise zero.
The pulse is smooth with compact support, but not strictly band limited.
Holding rho=0 requires

```text
partial_coordinate^2 log(X) = -[partial_coordinate q]^2/2,
Y=log(X)/2
```

on each initial segment. Integrate these boundary equations with DOP853,
rtol=1e-12, atol=1e-14, and max_step=0.005, retaining the vacuum corner
values/slopes. Holding X fixed to vacuum while injecting a pulse violates
the constraints and is a deliberate negative control, not a valid run.

## Response and Independent Construction

Compute f1=partial_a q and f2=partial_b q on the exact vacuum background.
They solve the linear nonminimally coupled wave equation with the two
separate boundary pulses. Derive the mixed second responses

```text
(Y_ab)_uv = -(f1_u*f2_v+f2_u*f1_v)/4,
(X_ab)_uv = -2 exp(2Y0)*Y_ab,
```

with zero mixed data on the two initial segments. Integrate these source
equations causally over the diamond. Compare X_ab at the final corner to
the full nonlinear central difference
[X(a,a)-X(a,-a)]/(2*a^2), using global q-parity. Separately test that parity
with a negative-negative run; do not assume a nonzero mixed result.

As a scalar flux check derive

```text
m = X + exp(-2Y)*X_u*X_v = X-(grad X)^2/(4X),
m_u = -exp(-2Y)*X*X_v*q_u^2/2,
m_v = -exp(-2Y)*X*X_u*q_v^2/2.
```

At mixed second order this gives two boundary paths to the same endpoint
mass response. Compare them; path disagreement tests the matter equation
and numerical integration. m is a normalized local mass function, not an
ADM mass measurement or a quantum information quantity.

## Frozen Numerical Scope

Use uniform grids N=128,256,512 per direction. Full nonlinear evolution
uses midpoint characteristic diamonds and fixed-point iteration, tolerance
1e-13, maximum25 iterations; fail if X loses positivity or iteration fails.
Solve the linear waves with the algebraic midpoint update, then cumulative
cell integrals for the mixed geometry. These are different response
constructions, though they share the grid discretization order.

Run (a,b)=(0,0),(.02,.02),(.02,-.02),(.01,.01),(.01,-.01) on each grid,
plus (-.02,-.02) on N=128. At most8 independent process workers with one
BLAS/OpenMP thread each; vectorize independent cells on characteristic
diagonals. Store small summaries, not all fields or repeated source PDFs.

Acceptance: vacuum endpoint error<1e-5 on N512; parity error<1e-11;
fine mixed X change from N256 and two mass-path discrepancy each below
max(1e-5,0.005*absolute fine response). Fine nonlinear mixed response at
a=.01 must agree with the independently integrated mixed response within
the same tolerance; amplitude halving must not increase its discrepancy
by more than max(1e-6,10 percent). Interior constraint residual<1e-3 on N512
and must decrease from N128 to N512. Preserve any failures; do not loosen
thresholds to manufacture a result. Show convergence values, not only pass flags.

No duration/energy feasibility or exact string correction follows from
dimensionless numerical convergence. Large k, small coupling, and bounded
local derivative scales must be addressed before mapping these pulses to a
controlled string experiment. A connected classical response is not evidence
of entanglement, quantum gravity, or a theory of everything. Next work must
use this response to specify a state-dependent quantum kernel or identify
why that continuation is unavailable, not indefinitely refine this grid.
