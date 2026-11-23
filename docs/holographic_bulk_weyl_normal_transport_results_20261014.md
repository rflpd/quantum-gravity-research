# Boundary Weyl Normal-Field Transport

## Derived local dictionary

Use delta=+Lie_xi in Poincare AdS3 and the Fefferman-Graham collar vector

    xi^z=-z sigma(x), xi^i=z^2 partial_i sigma/2.

Direct component tests give delta g_zz=delta g_zi=0 and
delta g_ij=2sigma delta_ij/z^2+partial_i partial_j sigma. The leading
boundary curvature varies by -2Delta sigma, so this is not restricted
to the earlier flat time-reparametrization family.

The physical minimal scalar pulls back as a scalar, whereas psi=phi/sqrt(z)
uses the fixed coordinate z. Hence

    delta psi=-sigma psi/2-z sigma psi_z
               +z^2 partial_i sigma partial_i psi/2.

With psi=z beta+... and controlled derivatives in a source-free collar,
delta beta=-3sigma beta/2. This derives the separated normal-field primary
weight3/2 from the bulk pullback. It does not fix a distributional local
term or an interacting composite reference.

For exponential radial smear w_e, the finite-width operator instead obeys

    delta O_e=-3sigma O_e/2-sigma e partial_e O_e
      +sqrt(2pi) partial_i sigma integral w_e
          [z partial_i psi+z^2 partial_i psi_z/2] dz.

The extra terms cannot be discarded at finite width. This also shows why
transporting only boundary half-densities does not implement radial-smear
transport under a nonuniform boundary Weyl change.

## Off-diagonal covariance calculation

For normalized radial sine modes, let B,A,D be the three amplitudes in
the frozen protocol. With outgoing q=k+Q, the coefficient of sigma_Q in
the half-density covariance variation is

    delta Cbar_Q(q,k)=pi[|k|/(1+e|k|)^3+|q|/(1+e|q|)^3]
                     +Q.[q J_D(|q|)-k J_D(|k|)],
    J_D(K)=pi e[(eK)^2+4eK+7]/[4(1+eK)^4].

Both varied legs are retained. The scalar-coordinate radial integral
has divergent contact pieces; adding one C_e per half-density endpoint
gives the finite expression above. As e->0 at fixed external momenta,
J_D=7pi e/4+O(e^2 K) and the result tends to pi(|k|+|q|), the coefficient
of -{sigma,C_fp}/2 for C_fp=-2pi|D| in the stated finite-part convention.

This limit is not uniform over arbitrary external momenta. It must not
be inserted into an unbounded momentum trace without a separate bound.

## Evidence and failure record

Direct spectral integration agrees with the reduced formula within
1.732e-14 relative over two noncollinear momentum pairs and four widths.
At width.08, the finite-width values differ from the primary-only limits
by13.8729% and28.8313%. At width.01 the differences are still1.8946% and
4.3574%. The tangential-gradient contributions are nonzero in both cases.
All four gates and four focused tests pass. Tests independently integrate
the radial mode amplitudes and gradient bilinear and check the FG metric
components; they do not establish a global state.

Report: `data/derived/holographic-bulk-weyl-normal-transport-v1/report.json`.
SHA256: e528b211150c5780ed7cf942dccc1d30d253da7e8e12748ba96d8d2772ad15f3.
Full replay matches all numbers and four provenance hashes, exit0.
Initial production failed on a NumPy-bool JSON gate before writing any
report. Native boolean conversion and a serialization test fixed the
output; formulas and gates were unchanged.

Internal reviewer Dirac independently derived the field transport,
radial amplitudes, rational J_D, covariance signs and limiting coefficient.
This is internal AI review, not a literature novelty claim or external review.

## Obstruction: collar versus global smear

The polynomial PBH vector is a valid infinitesimal FG construction in a
boundary collar. Its global admissibility, finite flow, and interior
transport have not been established. The exponential smear samples all
z, so the finite-e calculation above assumes that polynomial extension
throughout the integral. It must remain labeled FORMAL EXTENSION, not
the physical covariance of an independently selected curved-boundary state.

The smallest defensible next alternative is a normalized radial smear
supported entirely inside a fixed FG collar. Choose a fixed smooth cutoff
kappa=1 near z=0, zero before the collar ends, and w_e,R proportional to
kappa(z) exp(-z/e)/e. Compute the covariance and Weyl variation with this
actual weight. Do not silently reuse the exponential closed formula.

For any such smooth weight w, integration by parts represents the mode
amplitudes as derivative-field smears with weights

    a_w(z)=z w'(z)-w(z)/2,
    d_w(z)=integral_z^infinity s w(s) ds+z^2 w(z)/2.

Specifically B_w=2p integral w cos(pz), A_w=2p integral a_w cos(pz),
D_w=2p integral d_w cos(pz). Boundary terms must vanish. This gives a
route to a collar-supported calculation using the same Dirichlet covariance
bilinear, rather than inventing an interior extension. Its contact term
is2pi integral w^2 and must be varied with the same convention.
The scalar covariance form satisfies |C[f,g;K]|<=2pi||f||_2||g||_2,
so differences of w,a_w,d_w can control extension errors at fixed momenta.
Those cutoff-dependent bounds and the actual compact-smear response have
NOT yet been evaluated. They are the next gate before physical adoption.

Only after that step and local/reference bookkeeping should the curved
boundary response feed the source tensor and the existing Euclidean
trace-plus-TT inverse. The selected modular surface, actual-state mapping,
missing matter contribution and full entropy coefficient remain open.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_weyl_normal_transport.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_weyl_normal_transport.py'
