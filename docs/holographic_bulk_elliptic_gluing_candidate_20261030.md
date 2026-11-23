# Local contour rotation and induced full-seam Gaussian gluing

2026-10-30. Candidate EG1--6, initially under construction and review.
Purpose: construct the previously conditional full-seam Gaussian weight
from the SAME admitted harmonic action. No physical right algebra or
partial replica permutation is assumed in the statements below.

## EG1. A local contour with the full inverse

In the invariant symmetric-tensor bundle let Pi_tr=g tr/3, Pi_tf=I-Pi_tr,
S3=I-g tr/2, and P0=-Box_tensor-2+2g tr on complete H3. The inherited
positive proper realization has P0>=1. Define the parallel bundle map

 J=Pi_tf+i sqrt(2) Pi_tr, J^t=J, J^2=S3^-1.

J commutes with P0. For real auxiliary tensor psi put h=2sqrt(kappa)J psi.
The original BILINEAR harmonic action becomes

 I_H[h]=<h,S3 P0 h>/(8kappa)=<psi,P0 psi>/2.       (EG1)

The positive real auxiliary Gaussian has covariance P0^-1. Its complex
metric covariance is exactly 4kappa J P0^-1 J^t=D_H, not a Hermitian
covariance and not a positive physical metric measure. The original
half source <K,h>/2 becomes <f,psi>, f=sqrt(kappa)J^t K. Its normalized
functional is exp(<f,P0^-1 f>/2)=exp(<K,D_H K>/8).
Finite Jacobians/cycles must be retained consistently; this normalization
identity alone does not evaluate continuum or replica determinants.

## EG2. Domain for a complete smooth artificial seam

Take the complete totally geodesic Sigma={tau=0}, isometric to H2, and
the two sides Omega_+,Omega_- of complete H3. All tensor components are
retained, including normal slots. Let a(u,v)=<u,P0 v> be the closed
proper quadratic form, with H1 form domain. Its inherited gap and bounded
zeroth-order potential give equivalence to the H1 norm. The trace on
Sigma is in H^(1/2)(Sigma); the bounded-geometry normal collar supplies
a continuous H1 extension of every such trace.

Let V_D be the subspace with zero trace. It is the direct sum of the
two side H1_0 spaces, interpreted as zero-trace form domains, with proper
conditions at the original conformal infinity. For each y in H^(1/2),
minimize a among fields with trace y. Coercivity on V_D gives a unique
harmonic extension E y. This is the a-orthogonal complement of V_D:

 u=u_D+E y, a(u_D,E y)=0,
 a(u,u)=a(u_D,u_D)+<y,Lambda y>.                  (EG2)

Lambda is the sum of the two OUTWARD Dirichlet-to-Neumann forms. The
side fields are not individually given a new physical wall: their fixed
trace is subsequently integrated as the common global field variable.
Extension and trace estimates imply <y,Lambda y> is equivalent to
||y||_(H^(1/2))^2, so Lambda:H^(1/2)->H^(-1/2) is invertible by its
closed coercive form. No independent edge covariance is chosen.

The seam field of a Gaussian is generally a distribution, not an H1
sample with a classical trace. EG2 is initially a Cameron--Martin/form
decomposition; covariance/functionals on smooth tests define the random
distribution. It must not be justified by tracing individual rough samples.

## EG3. Derived source and inverse identity

For an admitted bulk L2 source f, define the boundary functional E^t f
by <E^t f,y>=<f,E y>. With G_D the direct-sum proper Dirichlet inverse,
solving the variational equation gives

 P0^-1=G_D+E Lambda^-1 E^t.                       (EG3)

Both terms have fixed normalization. The first is the conditional bulk
covariance at fixed seam; the second reconstructs the induced seam part.
The source ratio factors into the Dirichlet source contribution and
the integral over y with weight

 exp[-<y,Lambda y>/2+<E^t f,y>],
 log Z[f]/Z[0]=<f,G_D f>/2
                 +<E^t f,Lambda^-1 E^t f>/2.      (EG4)

The metric source is f=sqrt(kappa)J^t K, including the ORIGINAL K and
all its preparation terms. Removing E^t f would change the actual source
response. Multiplication by J commutes with restriction and geometric
transport; it cannot license deletion of a constrained trace contribution.

## EG4. Canonical and ghost scope

The original EH/GHY plus gauge-fixing action-momentum row differs from
the minimal row by CM's fixed symmetric face generator. On the complete
matched seam, its two opposite-oriented generator contributions cancel;
on a subregion CM7's edge and the original joint remain. Differentiating
the unsplit normalized source functional must reproduce CM8's contact
and LF's ordered canonical limits, rather than adding another contact.

The proper free ghost operator A_v=-Box_vector+2>=4 has an analogous
local elliptic form and weak inverse decomposition. At finite regulators
its Berezin integration gives the corresponding ghost determinant and
Schur matching. Its normalization, orientation and removed zero modes
must accompany the same global integral. This does not prove that an
arbitrary finite bosonic discretization preserves BRST, nor that the
nonlinear scalar/dressing Ward identities vanish on a partially cut bank.

## EG5. Replica limitation

EG2--4 glue the WHOLE smooth seam back to one admitted global free
Gaussian. The entropy replica cyclically permutes only the original right
region, leaving its complement on the same sheet. That piecewise matching
ends at RT. Its form domain, trace cycle, normal-frame/ghost matching,
smooth-cover reference and source transport must still be constructed.
Neither a full-seam inverse identity nor positivity of auxiliary psi
supplies the physical replica state, its analytic continuation or entropy.

The existing smooth-cover isometry may transport the WHOLE construction
once its domain is identified. It does not prove the discontinuous
partial-seam matching is an unrestricted bounded operator on H^(1/2).
Do not independently choose a boundary state or change the original source
to obtain agreement. The selected volume AND surface and missing matter
obligations remain open.

## EG6. Evidence required

Challenge EG1--4's domains, source placements, determinant qualification
and action conversion independently. Separately identify the actual
partial-permutation form domain and endpoint/BRST requirements before
using this construction to assert the published selected contribution.
The original full objective and physical source/state distinctions remain.
