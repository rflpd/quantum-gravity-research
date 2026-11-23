# Interior Normal-Operator and Constraint Vertex

## Explicit candidate extension

Fixed leading metric g0, minimally coupled scalar with fixed m^2=-3/4,
and compact radial weight in0<r<R. Define r,X by

    |dr|_g^2=r^2, grad r.grad Xi=0, r/z->1, Xi->xi,
    O_e[g,phi](X)=sqrt(2pi) integral dr w(r) partial_r[r^-1/2 phi(r,X)].

This boundary-anchored geodesic extension agrees with the existing flat
operator. It is a DECLARED candidate off-background completion, not a
proof that finite curvature/composite counterterms are uniquely absent.
Do not silently identify it with every possible interior regulator.
The rescaling psi=phi/sqrt(r) does not replace the minimal bulk action
by a conformally improved action under general metric variations.

For H_MN=z^2 h_MN, h0=0 and convergent near-boundary integrals,

    xi^r=delta r=z/2 integral_0^z Hzz(s)/s ds
    xi^i=delta Xi=integral_0^z [Hzi(s)-(z^2-s^2)partial_i Hzz(s)/(4s)] ds.

At fixed scalar phi, the inverse embedding changes the pulled-back field:

    delta psi=-xi^r(psi_z+psi/(2z))-xi^i partial_i psi.

Then delta O=sqrt(2pi) integral w partial_z delta psi. For fixed normalizable
boundary variations, compact upper support and the tested profiles,
endpoint terms vanish and this equals -sqrt(2pi) integral w' delta psi.
The weight normalization and dr measure are fixed in the geodesic
coordinate; inverse embedding accounts for their coordinate transport.

For h=Lie_v g with boundary-trivial v, these formulas return xi=v.
Metric-induced operator variation cancels the scalar pullback Lie_v phi.
For FG-restricted variations Hzz=Hzi=0, xi=0. HOWEVER, this does not permit
dropping lapse/shift constraint equations by fixing gauge before variation.

## Interior source vertex

Let A=int J[H(chi O)]^2, and b(X)=chi H J H chi O(X). At fixed g0,
delta A=2 int b delta O. Define coordinate densities

    Ar(r,X)=2sqrt(2pi) w'(r) b(X)[psi_r+psi/(2r)]
    Ai(r,X)=2sqrt(2pi) w'(r) b(X) partial_i psi.

Then delta A=int dr dX [Ar xi^r+Ai xi^i]. Swapping radial integrals
and integrating the boundary derivative by parts gives

    Vzi(s)=integral_s^R Ai(r)dr
    Vzz(s)=(1/(2s))integral_s^R r Ar(r)dr
           +(1/(4s))partial_i integral_s^R (r^2-s^2)Ai(r)dr
    delta A=int ds dX [Vzz Hzz+Vzi Hzi].

With delta A=int sqrt(g) K^MN h_MN, symmetric-index convention implies

    Kzz=z^5 Vzz, Kzi=z^5 Vzi/2, Kij=0.

The half in Kzi is essential: hzi and hiz both occur in tensor contraction.
For I_prep=lambda A/sqrt(2), and delta I=-1/2 int sqrt(g) T^MN h_MN,
the explicit preparation stress is T_prep^MN=-sqrt(2)lambda K^MN.
This is an operator identity before actual-source Wick contraction.

## Divergence and why this matters

For the background AdS metric, direct differentiation of the tail kernels
gives, with component labels (z,i),

    nabla_M K^MN=-(z^5/2)(Ar,Ai).

The scalar functional derivative, under the same vanishing endpoint
conditions, is

    E_A=(1/sqrt(g))delta A/delta phi
       =-2sqrt(2pi) z^(5/2) w'(z)b(X).

Since (Ar,Ai)=-z^-3 E_A partial_(z,i)phi,

    nabla_M K^MN=E_A partial^N phi/2.

Thus the explicit preparation stress has divergence
-lambda E_A partial^N phi/sqrt(2). This is the term needed to cancel
the scalar-source divergence in the modified field equation. It explains
why just the scalar stress insertion can fail the regulated gravitational
constraints. Quantum connected contractions/contact terms still need
verification; this operator calculation is NOT that completed check.

Pure g0 c-number references have zero variation for these fixed-g0
interior perturbations. Cutoff references involving bulk induced data
are not covered and must be audited separately. No boundary condition
has been changed and no homogeneous gravity mode has been fitted.

## Numerical evidence

Four original tests plus one Ward supplement pass: gauge-vector recovery,
general normal/shift displacement, finite inverse-map operator variation,
tail-vertex pairing/symmetric-index normalization, and finite-difference
AdS covariant divergence. The metric oracle uses the finite pullback's
inverse Jacobian, not the linear variation formula as its output.

At widths.08,.04,.02,.01, predicted fixed-field derivatives are
-.0452219278506,-.0172080516336,-.00499024126304,-.00133445401269.
Max relative finite-difference discrepancy1.5691e-8 over metric steps
1e-4/1e-5. Joint metric+field pullback is invariant to reported roundoff;
orders40/64 agree within the1e-10 gate. All three production gates pass.

Report: `data/derived/holographic-bulk-interior-normal-v1/report.json`,
SHA256 `7c50aec69c3e68f4a4dcc0e8cf9714e02bb3e64f5df96cdfd1748256008eecc8`.
Five inputs hashed; supplement Ward test is separate. No full replay,
independent agent or external review. No new failures; commands terminal.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_interior_normal_transport.py tests/test_holographic_bulk_interior_vertex_ward.py

## Next actual-source calculation

Wick-contract this K in the same regulated heat/cap preparation and combine
it with the connected minimal scalar stress insertion. Verify conservation
including radial source support BEFORE the trace+TT inverse. Keep the
compact radial weight, not an unqualified global extension. The normal
field cross-propagator and its radial inhomogeneous equation give a direct
route to testing the cancellation. Do not replace the required quantum
contraction by additional off-shell geometry examples.

Full state mapping, renormalization, regular bulk domain, modular surface
and order-G matter/entropy sum remain open. Previous/current turns progress;
full objective ACTIVE. This advances the actual interior variation,
not a new boundary-response or unification claim.
