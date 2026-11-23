# Network Signal And Nuisance Rank

## Executed Result

Metadata-only calculation on the11channels remaining after the declared PTB-Sr3
quarantine gives6clock nodes and incidence rank5. The synchronous graph has
6independent closure combinations. Five species/transition labels give a
species-difference design of rank4. These are graph upper bounds, not a claim
that every channel was valid at once or that four physical couplings are measured.

Script: `scripts/clock_network_rank.py`.
Receipt: `data/derived/clock-network-rank-v1/checks.json`.
No measured amplitudes or uncertainty columns were used. Source/script hashes,
node order, edge order, matrices and closure basis are retained.

## Normalization And Assumptions

For comparator delta=(nu_B-rho0*nu_A)/sB, a small fractional node perturbation x
has response nu0_B*x_B/sB-rho0*nu0_A*x_A/sB. After dividing by the nonzero
row scale nu0_B/sB, this is x_B-q*x_A with q=rho0*nu0_A/nu0_B.
Using60-digit Decimal arithmetic, max|q-1| in the retained metadata is
1.5573376768e-28. The unit-incidence idealization is therefore an excellent
algebraic approximation for these nominal constants. This says nothing about
finite counter kernels, interleaved interrogation or actual measured offsets.

Let B be the oriented edge-by-node incidence matrix. At synchronized times,

    y = B x + link_noise.

Uniform node shifts lie in B's null space. A closure matrix C satisfying
C^T B=0 removes every node signal, physical or instrumental. Its utility is
testing link consistency only when edges provide independent comparison paths.
Derived pairs built from the same underlying links may close by construction.
For hypothetical independent unit-variance node noise, the edge covariance is
B B^T, rank5, with shared-node correlations. This illustrative covariance is
not an empirical replacement for the experiment's noise model.

## Species And Spatial Response

The species assignment matrix P maps Hg, Sr, Yb, YbE2 and YbE3 to nodes.
Rank(BP)=4 only describes arbitrary spatially uniform species shifts. It does
not assert that all those shifts correspond to independent fundamental couplings.
Actual sensitivity coefficients must be sourced and derived separately.
Two separated YbE3 clocks cancel a spatially uniform identical response, but
may retain a spatial-gradient response. Their pair must not be discarded as
universally insensitive. The present graph audit has no halo or propagation fit.

If every clock has an unrestricted coherent instrumental amplitude and phase,
any physical node pattern is in that nuisance space: Bx_physical=Bq with
q=x_physical. This exact model degeneracy survives additional redundant edges.
The numerical species-response projection residual is1.5543e-15. It is NOT
evidence that real instrumental oscillations are arbitrary or present. A
calibrated stochastic-noise model can distinguish unlikely coherent behavior;
the audit identifies what such a claim relies on, not an impossibility theorem.

## Checks And Next Decision

Controls pass: connected-graph rank, uniform-node cancellation, closure-times-B
zero, positive nominal normalization agreement, species response containment
in the node-nuisance space, and covariance rank. No observational significance
or new physics was computed. The previous source audit was progress; this turn
replaces an incorrect count of potential independent measurements with an
explicit response/noise requirement. No jobs remain running.

Next bounded task: choose one physically defined coupling and establish its
species response from primary literature; enumerate which same-species and
different-species channels constrain it. Identify which environmental/servo
noise components can be bounded using independent information and which cannot.
Do not let arbitrary per-clock sinusoidal nuisance absorb everything and then
call the experiment impossible; equally, do not assume independent edge noise
to manufacture significance. If calibration cannot be justified, restrict the
work to a clearly conditional sensitivity study, not a discovery search.
Counter-response uncertainty and historical processing provenance remain open.
