# Classical gravitational constraint calibration

Approved continuation of step 3, 2026-09-20. Freeze before the numerical
batch. This is known Einstein-Maxwell physics, not a quantum-gravity claim.
Retain the previous mode/action files byte-for-byte.

## Question and methods

Does the restored odd-metric/even-electromagnetic ell=2,m=0 sector reproduce
all six unreduced Einstein-Maxwell equations, including the angular
constraint and both gauge identities? Compare three formulations:

1. Direct four-dimensional Lorentzian Ricci, stress tensor and Maxwell
   divergence from coordinate jets, differentiated about magnetic RN.
2. Nomura/Yoshida/Soda2004.07560v2, Eqs.3.25-3.30, specialized to Maxwell
   and written in the time domain; use Appendix B for gauge restoration.
3. Euler derivatives of the compact gauge-invariant classical bulk action
   written in the accompanying derivation, obtained by automatic numerical
   differentiation rather than copying the six source equations.

Use kappa^2=8*pi*G, electromagnetic gauge coupling one, horizon radius one,
eta=kappa^2*chi^2/2. This normalization is not the earlier off-shell algebra
test with independently variable eta and chi. Lorentzian signature (-+++).
The charge-absorbed variables equal canonical ones only with this specified
unit coupling; general canonical coupling restoration remains necessary.

Restore G and s in addition to h0,h1,p0,p1:
delta g_theta,phi=-G*sin(theta)*(Y''-cot(theta)*Y'),
delta A_theta=s*Y'. Use the gauge transformations/invariants in the
previous next-gate document. No source constraint is substituted before
variation. Real local time/radial derivative jets, not on-shell wave fits.

## Bounded batch and tolerances

Radius 3/2,3; theta 7/10,6/5; chi +2,-2; eta=1/2; two deterministic
nontrivial profile families; precision50 and70 decimal digits:32 tasks.
At most32 actual worker processes, one native thread each.600 second wall
limit per run;2MB maximum retained output;100GiB disk reserve.

Each task checks background equations, gauge-fixed and gauge-restored
linearized tensors against the six source equations, the six action Euler
derivatives against the tensor projection, pointwise bulk-action gauge
invariance and pure-gauge null response. Require normalized discrepancies
abs(a-b)/max(1,abs(b)) <1e-35. Record absolute null residuals separately.

Negative controls: changing kappa^2 by1% while keeping f fixed must violate
the background equation and produce a nonzero pure-diffeomorphism residual;
omitting chi*xi/r^2 from the angular electromagnetic gauge transformation
must violate the null test. Require both failures to exceed1e-8. These
deliberate failures are expected controls, not anomalies.

Require high/low-precision agreement <1e-35 and exact replay of science
fields after removing only creation time and worker timing/pids.
Before launch, test derivative jets, normalization, both gauge identities,
source/action equivalence and direct tensor geometry. Preserve any failures
and explain repairs; do not silently change a frozen acceptance threshold.

## Limits

Success is CLASSICAL_BULK_CONSTRAINT_CALIBRATION_CHECKED. The compact
quadratic bulk action is reconstructed and tested at the Euler-equation
level. Equality to the raw Einstein-Hilbert angular density INCLUDING its
total derivatives, boundary action and physical flux is not asserted.
No full NLED or curvature quadratic action, corrected background, quantum
scattering correction, EFT remainder, observation, novelty or discovery.

No new retained sources, downloads, installs, paid work, author-code execution,
deletion, observations or external publication. The broad research objective
remains unfinished; a passed calibration is not goal completion.
