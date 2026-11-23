# Independent SP1--4 review

2026-10-30. FINAL scoped acceptance, bounded stop 07:25 UTC. Only this file is owned.
No agents, external sources, or changes to frozen inputs.

## Read scope and provenance

Read all SP1--4 in `holographic_bulk_smeared_phase_Gaussian_candidate_20261028.md`;
verified SHA256 `ce9564fc91b4b60a1037af7cc6f1f69a81eb31d29260d34fb98ce3d6ab8fb9a1`.
Read all original BG and CM argument files, respectively hashes
`8acff68b241dd8245d9d50cced30e1176eeb0d6594a1afbe469bdb1528a4a89a` and
`4a4408295d72423a776a4f6878d350d411f1ff9489fa8b0dcadc5684b6f20c1d`.
Read AGENTS and checkpoint heads in AGENT_HANDOFF and RESEARCH_STATE.
The eight finite controls were not used as proof or rerun.

## R1. Explicit dual conversion

Write `F h=q=z^2 h_cov` in CM's six orthonormal symmetric tensor slots,
with sqrt(2) on off-diagonal entries. Invariant volume is `dV=z^-3 dp`.
For a flat frame test j, define the invariant tensor dual Tj by
`(Tj)_frame=z^3 j`, equivalently `(Tj)_cov=z j`.
Then `integral dp j.q = <Tj,h>_inv` exactly, with bilinear pairing.
Also `||Tj||_inv^2=integral dp z^3 |j|^2`, finite for the stipulated compact tests.
Consequently the unambiguous covariance notation is
`<j,D_m k>_flat := <Tj,D_H,m Tk>_inv`.
Do not identify D_m with a globally bounded operator on flat L2.
S^t includes flat integration by parts, derivatives of its coefficients,
and the six-slot convention. For compact interior v, T(S^t v) is admitted.
No boundary integration or extra conversion of the contact is required.

## R2. Contact and cycle

On trace-free slots S3 has eigenvalue 1; on trace it has eigenvalue -1/2.
Thus SP1's W satisfies `W W^t=A` and has imaginary trace direction.
Take real orthogonal noise projections, extended complex-linearly, so
`P_W,m^t=P_W,m`; arbitrary complex Hermitian projections would not suffice.
The candidate's real Gaussian coordinates naturally give this convention.
Even when W times a basis vector is not globally flat L2, it defines a
local distribution since W is bounded on each compact interior test support.
Independent noise has covariance `W P_W,m W^t` and zero cross covariance
with q_m. Hence p_m=i S q_m+eta_m gives the minus sign in `-S D_m S^t`.
This realizes an affine complex Gaussian cycle for these observations;
it does not prove equivalence to a local finite time-sliced phase action.
The contact is CM8's single contact, not an added physical degree of freedom.

## Operations so far

Fresh direct guard 07:23:18.214397 UTC: 65%, continue.
Own watcher session 32034 confirmed live at 07:23:30.543448 UTC: 65%.
Second direct guard 07:24:39.589599 UTC: 65%, continue; direct gap 81.375202 s.
Inspected watcher output at closure, including 07:24:17.192106 UTC: 65%.

## R3. Fixed tests, common ranks, source factor

For j_i=u_i+i S^t v_i, the invariant tests Tj_i are fixed L2 vectors.
BG strong convergence therefore gives every bilinear matrix element
`<Tj_i,D_H,m Tj_k> -> <Tj_i,D_H Tj_k>` by Cauchy--Schwarz.
Likewise W^t v_i is fixed flat L2, so the noise matrix converges to
`<v_i,A v_k>_flat`. Complex tests follow by complex linear extension.
All projections may tend to identity along the same rank parameter;
no nesting relation between tensor-sector ranges and noise ranges is needed.
This is not a claim that the combined covariance is an inverse of a
locally truncated differential action. Fixed finite matrices converge in norm.
Their entire Gaussian generating functions converge locally uniformly in
finite source parameters, since their quadratic exponents converge.
The source tilt gives `<j_i,D_m K>/2` and covariance unchanged, exactly
the original half vertex. Here a flat K must satisfy TK in invariant L2;
if the prepared source was originally invariant, use T inverse only once.
No global Gaussian measure on L2, H2 convergence, or sharp trace is implied.

## R4. Schur and scope verdict

SP3 is correct for invertible limiting complex symmetric C: the Neumann
criterion implies eventual invertibility and convergence of finite inverses.
Mixed blocks for any additional fixed finite observations also converge,
so the Schur expression converges. Positivity is neither used nor supplied.
The example x1+i x2 correctly has zero bilinear variance but Hermitian
variance 2. Even invertibility alone supplies no admissible physical cut
integration cycle; algebraic elimination is an analytic Gaussian identity.
Independent contact noise does not repair constraints or identify a state.
SP4 correctly excludes changing-test/delta-sequence and replica-derivative
limits: fixed-vector strong convergence cannot control them. Contact and
derivative distributions require their original joint prescription there.

Verdict: ACCEPT SP1--4 as a fixed smooth compact spacetime-test auxiliary
analytic Gaussian construction, with the explicit dual map and real-basis
projection convention above. No equation correction is required. BG's
admitted inverse/domain and CM's action row remain inherited hypotheses.
No physical conditioning, constrained cut, ghost/edge sewing, entropy,
or full reconstruction result is established by this acceptance.
Research complete; only monitor shutdown and final hash remain operational.

Shutdown receipt: watcher 32034 stopped with exit 130; its final inspected
sample at 07:25:03.124187 UTC remained 65%. Shutdown clock was 07:25:22 UTC.
The final write/shutdown exceeded the assigned 07:25 deadline by 22 seconds;
this lapse is recorded, not treated as authorized extra time. No further
review followed. No agents or owned monitors remain. No active sidecar goal
exists. This final operational append changes no mathematical finding.
