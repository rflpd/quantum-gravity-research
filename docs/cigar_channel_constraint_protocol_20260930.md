# Cigar Scattering and Entanglement Constraint Protocol

September 30, 2026. The preceding goal turn made progress: the superstring
probe sector, mass gap, future-horizon phase, and reference count were checked
and archived. This batch must advance from an amplitude to a specified
quantum channel and a falsifiable correlation relation. No new ODE grids.

## Derivation and Evidence

Use Maharana and Schwarz, hep-th/9207016v1, equations 2.1-2.8, for the
two-derivative NS-NS action and internal metric kinetic term. Their dilaton
phi is twice our conventional Phi. For the two flat brane directions choose
G=diag(exp(q),exp(-q)), independent of their coordinates; a constant rotation
turns this into the off-diagonal tensor polarization. det G=1, so the shifted
dilaton and background sphere H flux give no q potential. Verify the Ricci
scalar directly from Christoffel symbols of diag(-A(r),1,exp(q),exp(-q)),
with q(t,r), and compare to the metric-reduction formula. Keep the other
fields fixed only at the quadratic probe level; q backreacts at second order.

Reduce the resulting kinetic action to the canonical u variable of the
previous batch, tracking its spatial total derivative. Derive its conserved
symplectic flux and positivity of the static Hamiltonian. This justifies a
passive geometric scattering problem in the positive Killing-frequency
basis, not a global vacuum, Hawking-state construction, or full string action.

Use Holevo, arXiv:0802.0235, section 6, for the one-mode Gaussian
entanglement-breaking threshold. Pin the actual PDF version before download.
Read Bradler and Adami, arXiv:1405.1097v3, equations 1 and 19-20, as nearby
black-hole-channel prior art. Their Schwarzschild formation-mode Bogoliubov
map is not silently identified with the stationary cigar probe.
Archive these three small primary PDFs with size and hash receipts.

## Conditional Channel and Target Constraint

In the stationary free-field approximation with independent phase-invariant
environment modes, b_i=R_i*a_i+sqrt(1-|R_i|^2)*h_i. Quadratures use vacuum
covariance I/2. The geometric channel follows the quadratic action. Inserting
the exact cigar unit-modulus factor into R is a CONDITIONAL Gaussian
completion: it does not derive interacting or inelastic string dynamics.

Since R_string=D_phase*R_geo with unchanged magnitude, the channel is a
local output phase rotation of the geometric channel if the noise covariance
is invariant under those rotations. Prove this at the characteristic-function
level (including non-Gaussian inputs), then check a finite Gaussian example.
All reflected-mode/reference entanglement monotones must agree in that
completion, even though calibrated correlations can differ. An environment
with anomalous or inter-frequency correlations need not obey this equivalence.

At fixed complex R, vary the environment occupation. Verify both an
entangled output and an entanglement-breaking channel are possible. In our
convention N_add=(1-eta)*n_h; Holevo's source k^2 is eta, NOT the cigar level.
The known threshold is N_add>=eta. Do not call it a new theorem.

For an entangled input packet f and reference a_R, the anomalous correlation
z_i=<a_R*b_i>=R_i*f_i*sinh(s)*cosh(s). Divide by the calibrated input factor
and R_geo, then use an unwrapped phase. With four energies choose real c of
unit norm annihilating (1,E,p); sum c_i*arg(z_i/(R_geo*f_i*sinh(s)*cosh(s)))
must equal sum c_i*theta_string. This cancels the three reference offsets.
Unknown arbitrary receiver dispersion defeats this relation, and classical
coherent probes can measure the same transfer phase: it is not a witness
of inherently quantum gravitational dynamics. Phase wrapping must be stated.

## Frozen Tests

Use E=(1.05,1.2,2,4), k=(2,4,8), equal real input amplitudes f_i=1/2 and
squeezing s=(0.4,0.8). Environment cases: vacuum; n_i=1/expm1(2*pi*E_i)
as a conditional Hawking occupation, not a global state proof; and
n_i=eta_i/(1-eta_i)+0.1 to make every frequency channel entanglement breaking.
Only 18 five-mode covariance cases, no optimization or frequency scan.

Check uncertainty eigenvalues >=-1e-11, covariance equivalence <=1e-12,
logarithmic negativity invariance <=1e-10, and the four-point correlation
closure <=1e-11. Independently check the one-mode thermal threshold using
the explicit two-mode partial-transpose spectrum at E=1.2, s=0.8 and
n=(0,0.5,1,2)*eta/(1-eta). Check full-spectrum and closed-form negativity
agreement <=1e-11. Treat zero to numerical tolerance, not literal noise-free
experimental certification.

For vacuum environment, project onto the geometric matched output packet
g_i=R_geo_i*f_i/sqrt(eta_eff), eta_eff=sum eta_i*|f_i|^2. Derive and test
eta_fixed=eta_eff*|sum w_i exp(i*theta_i)|^2, w_i=eta_i*|f_i|^2/eta_eff.
An exactly rephased matched detector recovers eta_eff. Verify using covariance
projection rather than the overlap formula alone. Distinguish mode-restricted
loss from the entanglement of all reflected modes. A matched receiver is an
ideal mathematical resource, not an engineered local apparatus.

As a deliberate assumption-breaking control, use independent squeezed
environment modes with quadrature variances exp(+/-0.6)/2 at k=4, s=0.8.
Keep those squeezing axes fixed when changing the reflection phase. The
covariance local-rotation equivalence must fail by more than 1e-6. This is
not a claim that such an environment is prepared by the NS5 background.

Store exclusive-create report with source/script/protocol hashes, focused
tests, exact replay, and a written scientific decision. Close this channel
if it merely reproduces the known phase-unitary equivalence: the next
physical extension must specify non-Gaussian/inelastic dynamics, a restricted
receiver, or independently fixed correlated state, not arbitrarily alter R.
No discovery, quantum-capacity estimate, many-worlds claim or global-state
regularity conclusion is authorized by these checks.
