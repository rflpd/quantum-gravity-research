# NS5 Exterior Ground State Acceptance Protocol

Frozen before execution, September30,2026. Construct and challenge a full
linear-field reference state on the static exterior, not another few-mode
oscillator example. Keep the interacting/string-state distinction explicit.

## Analytic Target

Map the anchored diamond to static coordinates via
U=2exp(u/sqrt(2))-1, V=1-2exp(-v/sqrt(2)),
t=log(U/(-V))/2, x=log(-UV)/2, X=1+exp(2x).
For psi=sqrt(X)q use the prior canonical action C/2 and
H=-partial_x^2+Veff, Veff=2f-f^2, f=expit(2x).
Derive/check the map, wave normalization and zero-energy solutions.

Veff is nonnegative, bounded and smooth; H has no negative or L2 zero
mode. The continuum nevertheless starts at zero on the horizon side,
not at the infinity-channel mass threshold E=1. Test the decaying
zero-energy solution y0=sqrt(1+exp(2x))*log(1+exp(-2x)); its horizon
slope should be -2, ruling out a bounded zero-energy resonance.
Use this to derive the low-E receiver spectral density proportional to E.

The candidate vacuum is the static positive-frequency quasifree state
Wpsi=epsilon*exp[-i sqrt(H)(t-t')]/(2sqrt(H)), epsilon=hbar/C.
State positivity and CCR come from the spectral construction, not numerical
positivity alone. It is an exterior ground state, not a horizon-regular,
Hawking, Unruh or thermal NS5 state. Do not claim interacting stability.

## Frozen Numerical Checks

Use the smooth spacetime receiver from the quantum-map batch. Compute its
vacuum variance divided by epsilon with Dirichlet-box/lattice regulators
(B,dx)=(16,.02),(24,.02),(32,.02),(24,.01),(32,.01),(32,.005).
Interior lattice Hamiltonian uses the second-difference Laplacian plus
Veff; include ALL eigenmodes via scipy.eigh_tridiagonal. Interpolate lattice
eigenfunctions linearly to receiver positions, with 1/sqrt(dx) continuum
normalization. Gauss48/64 receiver quadrature; modes may be processed in
blocks. Store sums, spectral bands and diagnostics, not eigenvectors.
At most6 concurrent box jobs, one numerical thread each, with57GiB RAM
available at planning. Do not grow beyond these regulators automatically.

Independently compute the subgap horizon-incident continuum modes from the
decaying right solution at x=+B, normalized to unit incoming amplitude at
x=-B. Use B16, DOP853 rtol1e-11,atol1e-13,maxstep.05. Integrate the subgap
receiver density with E=sin(theta), Gauss48/96 over theta in(0,pi/2),
including the smooth filter cos(pi*E/2)^2. Compare the same filtered band
in the finest box. This is a continuum ODE check, not a box fit.
IR fixtures E=1/16,1/32,1/64,1/128 at B12,16 test density/E against the
analytic zero-energy slope. Independent ODE jobs may use up to32processes.

Acceptance: symbolic residuals zero; every box eigenvalue positive;
Gauss48/64 variance difference<0.2%; fine dx comparison<2%; B24/32 at
dx.01 comparison<1%; finest above-E256 fraction<0.1% (numerical tail
diagnostic, not a rigorous continuum tail bound); subgap quadratures agree
within0.2%; continuum/finest-box filtered subgap within5%; lowest-E slope
within0.2%, and B12/16 slope agreement<0.1%. Retain failures and do not
relax gates. Exact whole-report replay and focused tests required.

## Physics Qualification

Archive math-ph/0002021v1. Read its actual assumptions and dimension range
before applying its passivity/microlocal result; do not substitute a theorem
requiring dimension>=3 for this2D sector. Document the full-line state
construction separately from finite numerical regulators. Display the
finite-patch curvature, coupling and proper-frequency conditions symbolically
in k,g_tip; neither local estimates nor a detector-tail check establishes
control at the horizon or fixes all quantum string corrections. Derive the
overall C in terms of the parent10D action coefficient and spectator volume,
without conflating conventions for the dilaton and gravitational coupling.
