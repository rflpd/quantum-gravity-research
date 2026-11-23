# A sufficient regularity criterion for vanishing inner charge

## Decision and scope

Uniformly bounded physical metric components and first derivatives in
an admissible inverted radial-FG chart imply vanishing inner Hamiltonian
flux. This supplies a geometric sufficient condition independent of an
entropy target or fitted homogeneous coefficient. It does NOT establish
that the cap-prepared metric exists in this class, or that the current
finite-wall pilot can be put in it by a permissible gauge transformation.

The condition is on h'_VV=delta g_VV, NOT merely on U^2*h'_VV. Gaussian
source regularity alone does not select a gravitational homogeneous
solution. Temporal/end/source terms in the full action identity remain
separate from the inner radial flux bounded here.

## Hamiltonian current without radial gauge

On the background t=0 slice gamma=z^-2(dz^2+dx^2), lapse N=1/z,
raise indices of h using gamma and let htrace=gamma^ij h_ij. Define

    V^i=N*(nabla_j h^ij-nabla^i htrace)
         -h^ij*nabla_j N+htrace*nabla^i N.

Because Hess N=N*gamma and Delta N=2*N, the linear curvature identity is
nabla_i V^i=N*delta R. The slice has zero background time extrinsic
curvature, so its quadratic terms do not enter the linear constraint.
For the normal toward decreasing z, n_z ds=-dx/z^2. Direct covariant
differentiation gives

    -V^z/z^2=hzz+2*hxx+z*partial_z hxx-z*partial_x hzx,
    Q(z)=integral_R dx [-V^z/z^2]/(16*pi*G).

In radial gauge this reduces to integral q_xx'/z divided by16*pi*G.
The upper face has opposite outward orientation; a slab gives Q(epsilon)
minus Q(Z), with any spatial-side terms retained until controlled.
This is a coordinate-covariant constraint current. It is not a license
to discard charges induced by arbitrary perturbative gauge changes.

## Inversion and the correct clock

Use the Lorentzian AdS inversion

    (U,T,V)=(z,t,x)/(z^2+x^2-t^2).

At t=0, R=z^2+x^2, U=z/R and V=x/R. The spatial Jacobian J obeys
J^T J/U^2=I/z^2. Since partial_z T=partial_x T=0 at this slice,
temporal components of a primed perturbation do not enter the induced
spatial pullback. For primed radial gauge h'_UU=h'_UV=0 and H=h'_VV,

    h_ij=H(U,V)*partial_i V*partial_j V.

The image of the ENTIRE line z=Z is the circle

    (U-1/(2*Z))^2+V^2=1/(4*Z^2), U>0,

minus its tangency point. It is not a semicircle. Throughout the line,
sqrt(U^2+V^2)=1/sqrt(Z^2+x^2)<=1/Z. Thus one chart neighborhood contains
the complete integration surface, including its arbitrarily tangential
approaches to U=0.

The original time generator becomes (U^2+V^2)*partial_T at this slice,
with lapse N'=(U^2+V^2)/U. Replacing it by1/U would compute a different
charge. The implementation stays in the original chart with N=1/z,
so this transformation is not omitted or replaced by a new clock.

## Uniform bound

Assume in a full half-neighborhood 0<U, U^2+V^2<delta^2 on T=0:

    |H|<=M, |partial_U H|<=M1, |partial_V H|<=M1.

Bounds only along fixed angles or bounded x/Z would not suffice.
The inversion Jacobian has norm1/R. Its component derivatives are
bounded by6/R^(3/2), obtained by differentiating R^-1 times its
orthogonal reflection matrix. The pullback therefore satisfies

    |h_ij|<=M/R^2,
    |partial_k h_ij|<=2*M1/R^3+12*M/R^(5/2).

Using z<=sqrt(R), the absolute flux density is bounded by

    |-V^z/z^2|<=27*M/R^2+4*M1/R^(5/2).

For Z>1/delta, integrate this envelope over ALL x:

    integral dx (Z^2+x^2)^-2 = pi/(2*Z^3),
    integral dx (Z^2+x^2)^(-5/2) = 4/(3*Z^4),
    |Q(Z)| <= [27*pi*M/(2*Z^3)+16*M1/(3*Z^4)]/(16*pi*G).

Hence Q(infinity)=0 without an unproved interchange of the x integral
and a pointwise limit. The bound is sufficient and conservative, not a
claim that every physical perturbation saturates Z^-3.

## Checks and excluded control

H=1 has zero integrated flux. H=1+U has the same constant contribution
plus a nonzero Z^-4 term; numerical Z^4*Q is -0.017578125 at Z=2,4,8.
These are kinematic smooth-tensor tests, not solutions of the actual
sourced Einstein problem. They satisfy the M=2,M1=1 envelope.

The earlier homogeneous mass control has physical spatial h=B*dx^2.
Inversion gives

    h'_VV=B*(U^2-V^2)^2/(U^2+V^2)^4,
    h'_VV at U->0 = B/V^4, for V!=0.

It fails regularity near the inverted boundary point. Direct inversion
does not preserve its FG gauge; no admissible smoothing gauge transform
has been supplied. Its original nonzero charge was per unit x, not a
finite integrated counterexample to the theorem. Its zero source is
also a reminder that source smoothness does not prove domain membership.

## Next actual state test

Use the cap preparation's global gravitational boundary/domain data to
construct or bound the response near this inverted point. The metric
estimate must include the allowed homogeneous sector and the source/
reference completion; a scalar-source bound alone is insufficient.
Establish an admissible primed FG representation and uniform physical
C1 bounds, or identify explicitly why the prepared response violates
them. Do not gauge away a singular or charged mode without tracking its
boundary contribution. The existing pilot has not passed this test.

If membership is established, the inner radial pairing vanishes and
the canonical matter constraint can fix the outer charge. The remaining
time-end/source terms, full Cauchy data and modular/QES observable still
require their own analysis. No complete state inverse or entropy sum
has been obtained by this sufficient-condition theorem.

## Evidence and review

Eleven gates and two focused tests pass. Report:
data/derived/holographic-bulk-inner-chart-v1/report.json.
SHA256: 8ce73bc603eea136b5f3dce45312e15e2a3eae361ef1a28155652ca617b0c0b7.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_inner_chart.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_inner_chart.py

Linnaeus (01a13a02-d56b-7d90-b120-4368cbe0ed1b) independently checked
the signs, all-x bound, clock transformation and domain qualifications.
It corrected the draft verbal description from semicircle to full tangent
circle. Read-only analytic audit, no implementation or production rerun.
It expressly rejected inferring metric regularity from Gaussian source
flatness alone. Internal review only; no novelty or empirical claim.

Full replay with three input hashes passes. Reviewer closed; all owned
production, replay and test sessions terminal. Original goal ACTIVE.
