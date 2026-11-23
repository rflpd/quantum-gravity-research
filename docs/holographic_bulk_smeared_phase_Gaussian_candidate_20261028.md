# Common finite realization of smeared configuration and momentum rows

2026-10-28. UNREVIEWED candidate SP1--4. This extends the auxiliary free
Gaussian only. No physical cut, replica state or entropy is constructed.
Inputs: global BRST Gaussian BG1--5 and canonical momentum CM1--9, with
their original action, domains, frames, source factors and contact term.

## SP1. A common contact-noise realization

Use CM's orthonormal six-vector q, flat spacetime pairing and action row
S=M+C. Its kinetic coefficient is A=a0 S3, a0=1/(4 kappa z),
S3=I-t t^T/2, t=(1,1,1,0,0,0). Set P_tr=t t^T/3 and P_tf=I-P_tr.
The complex symmetric multiplication matrix

    W=sqrt(a0)(P_tf+i P_tr/sqrt(2))

satisfies W W^T=A. This is a BILINEAR square root, not W W^*=A.
Take BG's finite q_m and independent real standard coordinates zeta_m
in nested orthogonal finite-rank projections P_W,m -> I strongly in
flat six-vector L2. Define eta_m=W P_W,m zeta_m and, distributionally,

    p_act,m=i S q_m+eta_m.                         (SP1)

Tests u,v below are smooth and compactly supported inside the Poincare
chart, away from z=0 and infinity. Thus W^T v and S^T v are L2.
No global boundedness of multiplication by sqrt(a0) is assumed. Every
q test is converted once to BG's invariant tensor dual and measure.
This constructs a finite Gaussian functional; it does not assert that
the global projections define a local time-sliced phase-space action.

## SP2. Exact finite observations and limit

For each of finitely many tests define

    Y_i=<u_i,q_m>+<v_i,p_act,m>,
    j_i=u_i+i S^T v_i.

Let D_m denote BG's covariance in CM's frame and dual pairing. Then

    Cov(Y_i,Y_j)=<j_i,D_m j_j>
                     +<W^T v_i,P_W,m W^T v_j>.    (SP2)

All transposes here are bilinear, including complex coefficients; there
is no conjugation. BG strong convergence, applied to the corresponding
fixed invariant L2 tests, and P_W,m -> I imply entrywise convergence to

    C_ij=<j_i,D j_j>+<v_i,A v_j>.

For fixed finite observations entrywise convergence is matrix-norm
convergence. Expanding the first term gives exactly CM8's blocks
(D, i D S^T; i S D, A delta-S D S^T). The independent noise supplies
the already required A delta; it is not additional gravitational matter,
an independent edge state or a second contact added to CM8.

A source exp(<K,q_m>/2) gives mean(Y_i)=<j_i,D_m K>/2, hence the
CM9 configuration and action-momentum rows. This limit requires K to
map to an admitted BG L2 source; all stated compact tests do. A general
noncompact preparation must retain its previously proved source domain.

## SP3. A necessary condition before using a Schur inverse

If the limiting observation matrix C is invertible, finite C_m is
invertible eventually and C_m^-1 -> C^-1. The inverse identity gives
the usual bound once ||C^-1(C_m-C)||<1. For another fixed finite set X
of smeared observations, its joint Gaussian generating functional then
has the algebraic Schur block

    Cov(X)-Cov(X,Y) C^-1 Cov(Y,X).                 (SP3)

The same statement holds before taking the limit. It is an identity of
analytic Gaussian functionals, not proof of probabilistic conditioning
on a real physical cut. A compatible integration cycle and actual gauge
reduction still have to identify this with RS2. No inverse is asserted
for a singular C; no pseudoinverse or extra noise is licensed here.

Indefinite/complex covariance makes this restriction substantive. For
independent standard real x1,x2, Y=x1+i x2 is not zero but E[Y^2]=0.
Its Hermitian variance is 2. Treating its bilinear covariance as a
positive covariance or inverting it would fail. Conditioning on Re Y
and Im Y is a different real-variable construction, not that inverse.

## SP4. Remaining obstruction

These are fixed spacetime-smearing limits only. Replacing v by a
delta-sequence at a sharp face changes the tests as the regulator is
removed; strong convergence on fixed L2 vectors gives no uniform bound
for that operation. In particular the contact and derivative terms must
be combined before a limit, since each can diverge separately. The same
issue applies to RT endpoints and replica derivatives. Actual cut
observations, constrained/ghost/edge transmission, cycle, determinant
and physical state identification remain open. The next decisive gate
is joint contact/cut convergence for the original observations, not an
arbitrary finite matrix inversion. This candidate has no external or
independent internal review and does not complete the full objective.
