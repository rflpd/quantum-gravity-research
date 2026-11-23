# NS5 Geometric Fluctuation Protocol

Frozen before numerical execution, September30,2026. Extend the qualified
linear exterior state to a leading induced geometric correlation, not a
new oscillator benchmark or another linear receiver precision scan.

## Target and Assumptions

The retained classical equation gives A=R+2box(phi)=(dq)^2/2. On the
background A0=0, so its linear gravitational perturbation is invariant
under infinitesimal diffeomorphisms. Derive that identity and its conformal
expression, plus the polarized metric/dilaton source Ward identities.
For leading centered fluctuations, use the Wick quadratic operator of
the previous full linear-field ground state. State-independent local
renormalization terms drop out of centered connected covariance at this
order; do not infer a renormalized mean, interacting state, complete metric
propagator, or global gravitational dressing from this.

Use normalized smooth bumps a(t),b(x) proportional to
exp(1-1/(1-z^2)), |z|<1, with t=.38+.12z, x=-.08+.12z.
This compact rectangle lies inside the previously anchored exterior
diamond. Z=integral dt dx f(x)a(t)b(x) (L=1), and define
G=integral sqrt(-g) a b A/Z. The leading centered operator is
(2Z)^-1 integral dt dx a b :[q_x^2-q_t^2]:.
No restriction of a quantum stress distribution to a sharp null boundary.

With normalized box modes h_n=phi_n/sqrt(2omega_n X), derive the symmetric
pair vertex B_nm=a_hat(omega_n+omega_m)/(2Z) times
integral dx b(x)[h_n'h_m'+omega_n omega_m h_n h_m].
Ground-state Var(G)=2epsilon^2 sum_nm |B_nm|^2, epsilon=hbar/C.
Compute spectral contributions, including pairs with one or two subgap
modes, and time-shifted connected correlations at shifts 0,.1,.25,.5.
The stationary spectral noise/commutator identity is a consistency check,
not a newly derived principle or the full local gravitational susceptibility.

## Frozen Computation

Use full eigenmode sums in boxes (B,dx)=(16,.02),(24,.02),(24,.01),(24,.005),
all eigenmodes, up to4 independent box workers, one numerical thread each.
This reuses the exterior spectral method for a NEW quadratic observable.
No eigenvectors archived. Cubic spline evaluation and derivatives from
local lattice nodes with at least four spacing margins; store this regulator
choice. Spatial Gauss48/64, temporal transform Gauss128/192.
Tabulate the even temporal Fourier transform in Omega with spacing .125,
use cubic interpolation, and challenge it at 257 off-grid points across
the full pair-frequency range. Pair sums may be block processed.

Acceptance: symbolic identities zero; box spectrum positive; finest
dx comparison<2%, B16/24 at dx.02 comparison<1%; spatial48/64 variance
agreement<0.5%; temporal128/192 transform maximum absolute difference<1e-9;
Fourier interpolation maximum absolute error<1e-9; above-pair-frequency160
contribution<0.1% on finest box. These are convergence diagnostics, not
rigorous continuum bounds. Preserve failed gates without adjusting them.

Independently implement a direct spacetime Wick contraction for the retained
E<=8 modes of box B16,dx.02, using time/space Gauss16/24. Compare with the
pair-vertex computation using matched quadrature, requiring relative error
<1e-9 for the variance and absolute normalized error<1e-9 for correlations.
The two routes share eigenfunctions but not their contraction/integration
implementation. Deliberately omit a cross Wick term as a negative control.
Test polarized Ward identities analytically for generic on-shell solutions;
do not promote an exact symbolic identity to a finite-grid error estimate.

Archive gr-qc/9808048v2 (dilaton Ward/anomaly scope) and 0802.0658v1
(connected stress noise/induced gravity framework), read their relevant
equations, pin acquisition hashes. Focused tests and exact report replay
required. Retain all limitations and update local handoff after verification.
