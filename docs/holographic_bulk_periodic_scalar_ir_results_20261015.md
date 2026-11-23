# Periodic Scalar Tail Cannot Be Used as the Global H3 Source

## Obstruction in the current compact-normal implementation

This extends the earlier periodic-image warning in
holographic_bulk_cap_box_results_20261013.md to the current radial-smear
source. It is a numerical-domain limitation, not new physics or evidence
against the continuum construction.

For z>R, the normalized compact weight gives exactly

    P(z,0)=-N integral w'(s) min(z,s)ds=N,    P_z(z,0)=0.

A finite periodic FFT therefore retains, for each source b,
L_b=sqrt(z) N mean(f_b)+exponentially decaying nonzero modes. Define
beta=N^2 sum_b weight_b mean(f_b)^2>0, including both caps. The connected
minimal scalar stress has covariant asymptote

    z T_ab -> -sqrt(2) beta diag(1/2,1/4,1/4),   order(z,x,y).

The pointwise orthonormal tensor norm squared is asymptotically
(3/4)beta^2 z^2. Even per periodic cell of area L^2, its radial L2 norm
diverges as (3/4)beta^2 L^2 integral dz/z. The preparation stress is zero
above R and cannot cancel this tail. Consequently this finite periodic
scalar approximation must NOT be inserted as though it were the regular
complete-H3 bulk source at arbitrarily large z.

Important distinction from the independent TT-domain review: this does
NOT prove that the same leading mode survives the physical trace
subtraction. With M=-sqrt(2)beta, S=M z and psi=-pi G M z,
E[2psi g]/(8pi G)=(M/z)diag(1/2,1/4,1/4), exactly the leading scalar
stress above. It cancels in the TT remainder. That cancellation does not
make S or Ttotal L2, remove periodic repetition, or validate mixing a
windowed periodic source with the complete-H3 trace solution. The numerical
domain still needs a consistent nonperiodic completion; do not claim a
proved divergent TT remainder from the scalar stress diagnostic alone.

Actual current source16/grid129/length10 gives beta=3.98920668739e-5 and
positive logarithmic coefficient1.19353274960e-7. Its small numerical size
does not turn a divergent norm into a finite one.

## Direct check

A cheap source4/grid65 example computes the actual local stress at depths
20,40,80 and compares z T to the predicted constant tensor over the whole
grid. Maximum relative discrepancies are1.42978e-4,9.56418e-10,5.31285e-15.
The code directly reports P0=2.506628274630994 and Pz0=0 at each depth.
A separate focused test verifies the zero-mode identity and positive beta.
The diagnostic confirms an obstruction; its passing gate is NOT approval
of this periodic source for the physical inverse.

## Consequences and defensible route

The extra physical trace F=C/2+trace(Tprep) has compact radial support.
Its present H3 convolution never uses this deep-bulk scalar tail, so the
diagnostic does not invalidate that calculation or its separate image-error
checks. Local Ward checks also remain finite-grid consistency evidence.

The full metric/TT calculation does need the scalar source outside the
collar. Use continuous momenta or a nonperiodic position-space Dirichlet
kernel for that part, or a controlled patch-plus-continuum-tail construction.
Do not delete the single zero mode by hand: that changes the finite-box
state and does not restore the continuum low-momentum neighborhood or
remove image cross terms. Do not impose an arbitrary infrared cutoff and
describe the result as the specified global inverse.

For the continuous boundary kernel, integration over the low-momentum
neighborhood gives the familiar decaying far-field behavior rather than
a discrete constant mode. Existing unsmeared/wall real-space routines,
including holographic_bulk_heat_realspace.py, are useful implementation
references but are not drop-in replacements for this compact normal smear
and cap prescription. Their state/regulator conventions must be preserved
or rederived before reuse.

Report: data/derived/holographic-bulk-periodic-scalar-ir-v1/report.json,
with three implementation hashes, diagnostic and actual-source coefficients.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_periodic_scalar_ir.py

Independent TT-domain reviewer was informed of this distinction. The
continuum source and TT-domain argument are separate from this diagnosed
failure of the current periodic numerical realization.
