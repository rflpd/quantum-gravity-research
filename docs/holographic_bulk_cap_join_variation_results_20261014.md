# Nonuniform induced-join-metric response at a finite cutoff

## Decision

An action-derived scalar metric variation now changes the spatial join
geometry, not only its elapsed clock. The actual cap source is projected
onto a finite Dirichlet grid. Its source-linear response reassembles from
conditional covariance, harmonic-extension and join-covariance variations
and agrees with a direct full inverse calculation. Dropping the conditional
scalar gives the wrong sign in this diagnostic.

This validates the complete variation machinery for a specified finite-UV
problem. The numerical coefficient is NOT a continuum physical response,
gravitational metric solution, entropy or QES contribution. Previous turn
made progress on the uniform clock; this turn leaves that special direction.
The original goal remains ACTIVE and incomplete.

## Metric and independently derived scalar operator

Use radial gauge qxx=epsilon*v(z,y), qyy=0, with
v=z^2*exp(-z^2)*bump(y/.6), where bump(t)=exp(-t^2/(1-t^2)) for |t|<1,
zero otherwise. The conformal boundary metric is fixed, but the induced
time-join metric changes with z. This is an off-shell metric probe for
the scalar effective action, not a new solution of Einstein's equations.

In fixed coordinate variables phi=sqrt(z)*psi, the exact scalar radial
action gives the first variation

    delta Sm=integral v/4*(psi_z^2+psi_y^2-psi_x^2)
                    -v_z*psi^2/(8*z).

For Sm=1/2*p^T H p and p=sqrt(cell_volume)*psi, this means

    H1=-partial_z (v/2) partial_z-partial_y (v/2) partial_y
          +partial_x (v/2) partial_x-v_z/(4*z).

The potential equals -.5*(1-z^2)*exp(-z^2)*bump(y/.6), so its apparent
boundary singularity is removable. Divergence-form face assembly includes
the tangential derivatives of v. H1 is indefinite; no response sign is
assumed in advance.

The independent nonlinear-action test uses face coefficients
a_z=a_y=sqrt(1+epsilon*v), a_x=(1+epsilon*v)^(-1/2), and node potential
-partial_z sqrt(1+epsilon*v)/(2*z). Differentiating its directly summed
action agrees with p^T H1 p/2 for smooth and seeded nonsymmetric field
probes. This tests the metric-to-operator mapping independently of inverse
finite differences, which alone could not detect an incorrect H1.

## Regulator and source projection

The production grid has(nz,nx,ny)=(3,5,79), on z in(0,2), x in(-3,3),
y in(-4,4), with homogeneous scalar Dirichlet values at box boundaries.
Nodes are interior grid points: first z sample is at h_z, NOT h_z/2.
The one-sided O=sqrt(2*pi)*partial_z psi observation thus has coefficient
sqrt(2*pi)/(h_z*sqrt(cell_volume)) on the first radial node.

The actual filtered Gaussian cap profiles are integrated over tangential
cells, then combined using the original ket source weights and reflected
bra once each. This is a declared finite projection, including finite-box
truncation; it is not a pointwise sample promoted to a resolved source.
The y=0 cell spans[-.05,.05], entirely inside |y|<=GAP/2. Its source row
is exactly zero, not merely zero at its center. Source variables therefore
belong to the interior blocks when splitting at the time join.

The boundary heat regulator, coordinate observation and reference are fixed
for this probe. At the conformal boundary v=0 and the radial normal is
unchanged, so delta S=delta r=0 in this declared regulator. This does NOT
say a heat operator living on a positive radial wall would be fixed:
v(zeta,y) is generally nonzero there. Likewise v at the finite upper wall
is nonzero. Scalar Dirichlet data eliminate scalar endpoint terms; they
do not make this an admissible fixed-wall gravitational variation without
additional geometry boundary conditions.

## Schur variation with every contribution

Split the scalar action matrix into interior I and join J coordinates:

    H=[[A,B],[B*,E]], D=A^-1, K=-D*B,
    N=E-B*D*B, C=N^-1,
    G_II=D+K*C*K*, Q=K* S K.

In these formulas the star denotes adjoint; source S has interior support.
For arbitrary variations of these blocks,

    delta D=-D*(delta A)*D,
    delta K=-D*((delta A)*K+delta B),
    delta N=delta E+(delta B)* K+K* (delta B)+K* (delta A)*K,
    delta C=-C*(delta N)*C,
    delta Q=(delta K)* S K+K* S (delta K).

Thus for u=Tr(S G_II),

    delta u=Tr(S delta D)+Tr(C delta Q)+Tr(Q delta C)
           =-Tr[S*(G delta H G)_II].

Q changes even though S is fixed. The three terms are respectively the
conditional scalar, harmonic-extension, and join-covariance responses.
With varying source/reference one must additionally retain delta S and
delta r, as in the earlier general ledger. All traces here use fixed
coordinate L2 variables, so no extra half-density Jacobian may be added
to only one term. A geometry-dependent change of variables must transform
operators and measures together. Source-independent measure factors cancel
in the Gaussian partition-function ratio at each fixed geometry; they do
not authorize conditional matter normalization inside a gravity integral.

## Evidence at the declared cutoff

For the actual projected source, the three derivatives of u are

    conditional       -.00038830953883573134
    extension         +.0002602729262474537
    join covariance   -.00007046274236812305
    full derivative   -.00019849935495640185

The sewn/direct relative error is5.88e-15; the independently centered
inverse difference has relative error1.14e-9. Omitting the conditional
term gives a positive result and relative error1.956. These are derivatives
of Tr(SG), before the source functional's sign and1/sqrt(2) prefactor,
not physical continuum energy or entropy numbers.

All four gates and full replay pass, with five immediate input hashes.
Report: data/derived/holographic-bulk-cap-join-variation-v1/report.json.
SHA256: acf0ae0976bca56df336fc7773f61a0a6e1236060c3792be20072cc5443ec980.
Script and protocol have cap_join_variation stems. The focused operator/
source test and separate test_holographic_bulk_cap_join_nonlinear.py pass.
The latter was added after review without changing the frozen main report.

Mendel (01a13a3b-341b-7880-8121-51f1ebe911f2) verified the action
and Schur signs, fixed-coordinate measure convention, and source support.
It required the node-position qualification, finite-wall caveat and
independent nonlinear-action differentiation, now included above. It also
ran a separate finite-matrix Schur check. Internal review, not peer review
or continuum validation.
Reviewer closed; all owned production, replay and test processes terminal.
No full-project green test claim is made.

## Next physical calculation

Use this complete derivative decomposition under spatial/radial cutoff
refinement with a fixed physical probe and common source/reference/contact
prescription. Diagnose boundary-jet divergences rather than quoting the
coarse value. Then identify the renormalized time-join metric momentum
from the coupled action and compare it to the candidate's Cauchy data.
The conditional scalar is now explicitly retained; another calculation
that silently drops it would fail the check above. Global gravitational
state selection, the selected modular/QES term, missing matter and the
unfitted full entropy sum remain open.
