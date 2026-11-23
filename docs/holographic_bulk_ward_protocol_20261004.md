# Regulated Source-Contracted Ward Protocol

October 4, 2026. Frozen before implementation and comparison. The preceding
causal batch rejects an uncontracted homogeneous-Einstein-mode-only cut.
This batch tests a source-contracted identity using the actual complete
continued covariant TT kernel, without assuming that representation.

## Identity and Domain

Use AdS-Rindler coordinates (t,r,Y), metric diag(-(r^2-1),1/(r^2-1),r^2),
sqrt(-g)=r. H_ab[f]=nabla_a nabla_b f-g_ab f. Since the integrated leg of
G2 is traceless and transverse at separated regulated points,

    integral_D r G2^{ab} H_ab[f]
      = sum_faces sign(face) integral_face r G2^{jb} partial_b f.

The external tensor indices are fixed; only the second leg is raised.
Both discontinuities are taken before forming the product. The same
identity applies to C2=i Disc G2 and c_f=i Disc f. The six faces include
both time joins, both radial cutoffs and both transverse sides. Coordinate
face fluxes have lower-face minus and upper-face plus; no extra timelike
normal sign is added to this divergence-theorem convention.

For K_Q=3H[f]/(16pi), G_can=32piG G2, the candidate canonical fold is
-3G times this boundary functional. The target continued response is
3G H[c_f]. This batch does NOT equate them without canonical jump and
boundary-limit evidence. Its domain is an interior finite slab, not the
entire wedge or a removed-regulator SK contour.

## Frozen Inputs

External point X=(0,2.4,-.35); external component (r,r), with additional
local component and tensor tests as specified below. Boundary source
(s,Ys)=(.8,.2). Region t in [0,.8], r in [1.2,1.9], Y in [-.6,.5].
The external point is outside the region. Positive-frequency regulator
uses delta_t=t_X-t-i epsilon_g in the geodesic invariant and
delta_t=t-s-i epsilon_f in the boundary scalar. Pairs
(epsilon_g,epsilon_f)=(.4,.3),(.2,.15) are finite contour displacements,
not a proof of the distributional zero-regulator limit.

The invariant is
Z=r_X r cosh(Y_X-Y)-sqrt(r_X^2-1)sqrt(r^2-1)cosh(delta_t).
Continue all five bitensor structures of the previously qualified
trace-reconstructed inverse. Use n=dZ/sqrt(Z^2-1) and parallel transport
-d_X d_y Z+(d_X Z)(d_y Z)/(1+Z), with x=(1+Z)/2. The scalar g and its
derivatives are the same complete fastest inverse, not only its scalar
branch. The Lorentzian metric and time indices are part of the construction.

Use tensor-product Gauss-Legendre quadrature at orders12,20,32. Require
finest bulk-versus-total-flux relative discrepancy below1e-6 and decreasing
discrepancies. Record each face separately. Require omission of the two
time faces and reversal of their combined sign to change the finest
answer by more than1e-6 relative. A zero total boundary answer must fail.
Thresholds are prospective and any failing branch must be retained.

## Independent Local Checks

At interior points (.2,1.35,-.3),(.55,1.65,.25), compare the complete
continued bitensor implementation with high-precision coefficient
evaluation and numerical differentiation of the invariant. Check trace
and second-leg covariant divergence, and the scalar equation (Box-3)f=0.
Use relative1e-8 for double-precision comparisons and finite-difference
transversality (step1e-5); explicit Christoffel-symbol contraction for
the scalar Hessian. Verify the new Euclidean-compatible coefficient
implementation against the archived inverse at x=1.2,2,5 to relative1e-9.
Require nonzero norms to exclude all-zero tensor construction.

Independently audit the Einstein symplectic current relative to the raw
TT Green current, retaining exact-divergence improvements and canonical
normalization. Do not substitute this algebra for the source-contracted
SK composition or assume an interior flux equals an HW surface charge.
Preserve report inputs, source receipts, failures and review. No replica
fit, state equivalence or complete order-G claim is permitted.

## First Numerical Failure and Prospective Repair

The first run passes the full six-face identity and local continued-tensor
checks, but the direct double-precision hypergeometric coefficient at
x=5 differs from the archived 50-digit inverse by 1.78226e-8, above the
frozen 1e-9 threshold. This branch and its discrepancy are retained.
No coefficient or comparison threshold is changed. The prospective repair
uses the exact Pfaff transformation

    F(a,b;c;1-x)=x^-a F(a,c-b;c;1-1/x)

where the original argument has magnitude above one and the transformed
argument lies inside the unit disk. The relevant c-b=-1/2 for all three
derivative evaluations. Test the same x values and tensor/slab inputs
after that evaluation change; do not treat the initial failure as a
physical violation of the Ward identity.

## Prospective Canonical Current Check

Before evaluating this additional test, compare the five-term Einstein
P-tensor contraction with the proposed TT reduction

    16piG omega^a(A,B)=nabla_d(A^{df}B^a_f-B^{df}A^a_f)-J^a/2,
    J^a=A^{bc}nabla^a B_bc-B^{bc}nabla^a A_bc.

The canonical action is integral(R+2)/(16piG). Wedge conventions in a
paper must be converted to the ordered bilinear evaluation, not used to
silently double this normalization. Use H[f] fields for two different
continued Euclidean scalars f_A=f_E(t+.2,r,Y-.1;.7) and
f_B=f_E(t-.3,r,Y+.2;1.1) at the two frozen local points, 50 digits.
Differentiate the Hessian covariantly, retaining all P-tensor terms and
both terms in the product-rule divergence. Require relative agreement
below1e-30 and a nonzero current. Require omitting the improvement to
change the current by relative above1e-6. Separately check conformal
fields f_A g and f_B g give the scalar bilinear current in three bulk
dimensions with the same normalization. This tests the local action
current, not its integrated charge or renormalized boundary completion.

## Prospective Compact-Source Surface and Shell Test

The independent review derives a local bare EH charge. Before evaluating
it, use the existing compact-source quadrature (unchanged profile and
ball radius a=tan(pi/8)). With A(Y),C from the metric batch,

    F(p,m,Y)=2 Re integral w a^3/[sqrt(1+pm) A(Y)+p C+m conj(C)]^3,
    F_pp|X=24a^3 integral w Re(C^2)/A^5,
    F_pY|X=24a^3 integral w Re(C) A_Y/A^5.

Time reflection gives F_mm=F_pp and F_mY=F_pY for the full real source.
With epsilon_pmY=+1/2 and the fixed-vector bare EH chi convention in
the review, evaluate

    chi_Y/G = -(9/2)[F_pp^2+F_pY^2/4].

The inner slice boundary has orientation -dY. First compare direct
mpmath differentiation of the regular source kernel with these formulas
at Y=0,.5,1 on the 24x48 source grid (relative1e-10). Evaluate the full
increasing-Y integral using matched (source_s,source_phi,Y_order,Y_limit)
grids (24,48,64,6), (40,80,96,8), (64,128,128,10). Require the last two
values agree within relative1e-5; test Y tails separately with the finest
source grid and orders128 on limits6,8,10. This is a bare charge input,
not yet the renormalized term in the selected diagram.

Independently integrate the full five-term P current at t=0 on the
finite shell r in [1.05,2.5], Y in [-2,2]. Use the finest source grid
and tensor Gauss orders16,24,36, with every one of its four oriented
charge faces retained. Compute h=-(3G/sqrt2)H[F] and
Lie_xi h=2pi partial_t h, using scalar jets through fourth time order;
do NOT define the volume integrand by differentiating chi. Normalize
both by G. Require final relative volume/face discrepancy below1e-6
and decreasing errors. Record the conformal-boundary and horizon limits
as unproved; this is a finite shell. The symbolic descendant identity
omega_P=d chi must be checked independently of the numerical integral.

For this same smooth descendant metric only, additionally check the
regular-coordinate inner-limit prediction chi_Y(r->1)=chi_Y|X at
Y=0,.5,1, r-1=1e-2,1e-4,1e-6. Require decreasing norm errors and
final relative norm error below5e-2. Check the outer charge norm decreases
at r=8,16,32 and is below1e-3 of the X norm at the final point. Analytic
source-free falloff F=O(r^-3) predicts chi_Y=O(r^-6); this is a bare
descendant falloff test, not removal of the singular causal-contour
regulator or an interacting counterterm proof.
