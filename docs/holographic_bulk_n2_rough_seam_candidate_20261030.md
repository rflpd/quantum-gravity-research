# Rough original source in the actual seam decomposition

2026-10-30. Parent candidate for independent challenge. Conditional on
the actual compact singular support having positive distance from the
original seam union. This concerns the linearized auxiliary Gaussian
source ratio, not the nonlinear prepared state or physical entropy.

## RS1. Use the actual trace quotient, including corner compatibility

Let V=H1 of the full symmetric-tensor bundle on the admitted smooth H3
cover, with the coercive P0 form a. Let V_D be the closed subspace with
zero trace on the UNION Sigma of the original cell/complement seam planes.
Use B=V/V_D with its quotient topology, not independent unrestricted
H1/2 data on every half-face. The original sheet/frame atlas specifies
which traces match. This retains the corner compatibility inherited from
one global field without asserting an independent RT boundary condition.

The a-orthogonal minimal extension E:B->V has P0 E y=0 inside each cell.
Define Lambda:B->B* by <Lambda y,z>=a(E y,E z); global coercivity and
the quotient norm make it a bounded coercive isomorphism. The direct
Dirichlet inverse on V_D is G_D. On ordinary V* sources the variational
identity remains G=P0^-1=G_D+E Lambda^-1 E^t, with full tensor slots.
This is the old whole-seam argument on the actual matched trace quotient.

## RS2. Induced trace source for the compact singular part

Use the fixed parallel J=Pi_tf+i sqrt(2)Pi_tr and
f=sqrt(kappa)J^t K=f_s+f_r. Choose f_s compact and supported strictly
inside the cells, containing every critical image; f_s is H^-s for
1<s<2. The EXACT remainder f_r is H^-1 by the completed exterior theorem,
with the cutoff derivatives retained. For y in B, interior elliptic
regularity gives ||chi E y||_Hs<=C||y||_B for a smooth chi=1 near
supp f_s, supported strictly inside the cells. Thus

 g=E^t f, <g,y>=<f_s,chi E y>+<f_r,E y>

is an actual B* functional. The first term is independent of chi because
chi is one near the distributional support. No H1 pairing at the fold
is assumed. Supported H^-s convergence of f_s and H^-1 convergence of
f_r imply strong convergence of g in B*. All cells and center factors
remain those of K, and the transpose is BILINEAR, not Hermitian.

## RS3. Extended Dirichlet solution, constructed inside the cells

For f_s split by its finitely many compact cell supports, let u=G f_s.
It is globally L2 and smooth away from supp f_s. Choose chi_i supported
strictly in its cell and equal to one near that support. Then
P0(chi_i u)=f_s,i+[P0,chi_i]u, with the commutator smooth compact L2.
Solve the negative commutator in the ordinary zero-trace V_D form domain
and add it to chi_i u. This constructs G_D f_s as an L2 distributional
solution, H1 away from its interior singular support, with proper zero
trace. Independence of these cutoffs follows from coercivity on V_D.
For the remainder use the ordinary Dirichlet form solution G_D f_r.

Supported smooth approximations to f_s converge in this construction;
the commutator estimates use interior elliptic regularity separated from
the source. Passing the ordinary inverse identity to the limit yields

 G f=G_D f+E Lambda^-1 g

as distributions. It does not assert G f is globally H1 or that f is
a bounded functional on the whole positive form domain.

## RS4. The finite bilinear identity and its consistent regulator

On the compact singular supports G-G_D is a smooth correction to the
same local parametrix: E y is harmonic there, with uniform interior
derivative estimates. Thus the compact Dirichlet leading pairing has
the same rank-one cancellation as the admitted full kernel; its difference
from the full pairing is the finite induced-face form. The mixed regular
terms are controlled by the same separated-source argument and ordinary
H^-1 duality. The expected exact extension is therefore

 <f,G f>=<f,G_D f>+<g,Lambda^-1 g>.

One common supported source approximation proves this identity with all
face sources retained. For the previously admitted common FULL heat
cutoff, smooth the WHOLE source f_e=exp(-e^2 P0/2)f before sewing.
This gives <f_e,G f_e>=<f,G exp(-e^2 P0) f>. For f_r the heat smoothing
converges in H^-1. For f_s, split with chi: the nearby piece converges
in H^-s and the piece leaking toward Sigma tends to zero in H^-1 by
short-time off-diagonal Gaussian estimates. Hence E^t f_e->g in B*.
The finite-e identity then gives the same Dirichlet and face limits.
Independent cell heat cutoffs are NOT asserted equivalent by this proof.

With Q=<K,D_H K>=4<f,Gf>, the resulting auxiliary normalized source
ratio has log Z[f]/Z[0]=Q/8. This only describes the fixed linear metric
vertex. It is not the full nonlinear Q_b observable, a metric probability
measure, or a physical replica determinant/entropy calculation.

## RS5. Contacts and remaining physical scope

The same matched trace and common regulator cancel opposite-oriented
whole-face generators before limits. The separate phase-source completion
still supplies its single canonical contact A delta-S D S^t; source-only
configuration differentiation does not generate it. On partially sewn
faces retain the original edge/current and joint references. No new RT
trace theorem or cancellation of an actual entropy surface term follows.

The critical-support/seam geometry, actual trace quotient identification
and rough-source estimates require independent challenge. Even acceptance
does not establish the physical BRST/dressed-state map, ordered E/L graph,
replica continuation, nonlinear matter/counterterm ledger or the full
unfitted entropy. It must not equate the distinct source/mixture states.

Inputs read: elliptic gluing E1--E6,
94a1161a57c02b7e08b6830c30523e838f55281360518ea24379b36e2b4313a6;
actual atlas AT1--AT5,
eebc33b22f254c0809fcb39f9a5876b710f9ada735ca3cf6e4acfd3166775d4d;
global n=2 pairing results and its final exterior/compact/gluing reviews.
No source replacement, new physical boundary condition or numerical fit.
