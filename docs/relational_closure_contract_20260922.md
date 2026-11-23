# Relational Closure: Execution Contract

2026-09-22. User approved steps 1-6 of
`relational_equations_next_steps_20260922.md`. Frozen before numerical work.
One finite quantum representation, three qubits, no astronomical inference.
This is an explicit test of a deliberately strong conjecture, not a novelty claim.

## 1. Vocabulary And Assumptions

An abstract causal order C has C_ii=0 and transitivity; it does not specify
distances, elapsed time or intervention probabilities. We do not simulate it.
Joint probabilities P(a,b|s,t) are nonnegative and normalized. Correlation alone
does not establish causal direction. Quantum states obey rho>=0, Tr rho=1;
rho_A=Tr_complement rho, S_A=-Tr rho_A log rho_A (natural logarithms),
I(A:B)=S_A+S_B-S_AB. Mutual information is not an entanglement measure for
general mixed states. Neither quantity is a spacetime distance.

For support(rho) contained in support(sigma), K_sigma=-log sigma on its support,
D(rho||sigma)=Delta<K_sigma>-Delta S. Otherwise D can be infinite. The identity
does not assert that finite Delta S equals finite Delta<K>. The first variation
delta S=delta<K> requires a differentiable admissible family and fixed reference.

POSTULATED here: H=(C^2)^tensor3, tensor factors, calibrated Pauli axes, Born
rule, unitary evolution, fixed Hamiltonian, external clock and coupling g.
Time is reported as tau=g*t, with g having inverse-time units. No metric,
preferred spacetime frame, gravitational action or emergent clock is derived.
Relabelling means simultaneous permutation/conjugation of state, Hamiltonian
and readout. Rotating a state alone relative to fixed controls is a physical
change, not gauge equivalence. Only unconditional outcomes are used.

## 2. Known Bridge And Reading Map

Reuse `geometry_bridge_first_law_sources_20260915.md`,
`geometry_bridge_first_law_20260915.md` and
`geometry_bridge_nonuniqueness_20260917.md`; do not rerun their benchmarks.

The conditional chain is: quantum subsystem states -> entropies -> supplied
holographic entropy functional and boundary dictionary -> linearized bulk
constraints around AdS. It imports the state class, background, entropy
functional, region family and boundary conditions. The Einstein leading static
choice S=Area/(4G_N), with appropriate homology, differs from higher-curvature
and quantum-corrected prescriptions. It does not uniquely select an action.

Primary reading checked on 2026-09-22:

- [Faulkner et al., 1312.7856v2](https://arxiv.org/pdf/1312.7856v2), section 2.1,
  equations 2.1-2.4 and the previously recorded sections 4-5 audit. Cached PDF:
  `data/raw/physics-bridge-references/geometry-first-law-v1/faulkner_2017_v2.pdf`.
  SHA256 `0048d573ffb2efd0e1d335c89b54acb24e00787a82f60acc888835fe5f17a577`.
  The local September17 comparison already exhibits action nonuniqueness.
- [Linden, Popescu, Wootters, quant-ph/0207109v1](https://arxiv.org/pdf/quant-ph/0207109v1),
  equations 4-5 and 13: maximum-entropy marginal completion, operator expansion,
  exceptional GHZ-type states. Most pure three-qubit states ARE determined by
  their pair marginals; a universal assertion still fails on the exceptions.
- [Zhou, 0803.2747v2](https://arxiv.org/pdf/0803.2747v2), theorem 2 discussion,
  PDF page 3: explicitly compares GHZ with its incoherent mixture. Higher-order
  correlation and maximum-entropy treatment are established prior art.

The two quantum-marginal PDFs were read through the web tool; no local copies
or publisher-attested hashes are claimed. Re-fetch pinned URLs if required.
Incorrect exploratory v2/v3 URLs returned 404; version histories corrected
them to Linden v1 and Zhou v2. No conclusion relies on those failed requests.
Two additional full texts, one cached text revisited. Other plan source anchors
are context, not falsely marked as freshly read. This is not a latest-literature
exhaustiveness claim. All batch algebra below is independently specified.

## 3. Frozen Sufficiency Question

Given all three complete pair density matrices at t=0, calibrated H and t,
can an exact, single-valued pair-data-only predictor give every later pair
measurement distribution, for ALL compatible three-qubit states?
An explicit differing pair of distributions falsifies it. Providing complete
pair matrices is stronger than providing scalar pair entropies/correlations.
The observable is fixed BEFORE computation: Y_2 X_3 after
H=hbar*g*X_1 Z_2, with identities on unstated factors.

Allowed witness family:
rho_eta=(|000><000|+|111><111|)/2
        +eta*(|000><111|+|111><000|)/2, -1<=eta<=1.
eta is available to the truth simulator ONLY, not the pair-only predictor.
All share marginals diag(1/2,0,0,1/2); pure endpoints are physically distinct
relative to the fixed readout and Hamiltonian, even though locally unitarily
related. The witness family is a known construction, not a search discovery.

## 4. Three Principles And Selection

1. MAXIMUM-ENTROPY EXACT CLOSURE (selected):
   M(R)=argmax_sigma S(sigma) subject to all Tr_k sigma=R_ij;
   P_hat=Tr[U M(R) U^dagger E_ab]. Domain: compatible finite-dimensional pair
   data and specified U. Recovery: exact when the compatible state is unique
   or the actual state is M(R). Prediction here: zero Y_2 X_3 correlator.
   Falsifier: compatible initial states with different specified outputs.
   The inference construction is known; asserting universal exact dynamics
   from it is the conjecture being rejected or retained.
2. RESTRICTED RECOVERY: impose rho_ABC=(id_A tensor R_B->BC)(rho_AB), with a
   specified completely positive trace-preserving recovery map, and require
   compatibility with the other supplied marginals. Prediction: propagate this
   recovered state. Product states recover via R(x)=x tensor rho_C. A mismatch
   of recovered marginals or measured outputs falsifies the proposed map/domain.
   Conditional mutual information I(A:C|B)=0 motivates a quantum Markov
   subclass, but is not imposed as a universal law or inferred from pair data.
   Extra map/class assumptions reduce generality; not selected for calculation.
3. OBSERVABLE CLOSURE: choose V containing readout and identity such that
   (i/hbar)[H,V] is contained in V. Then dot<v_a>=sum_b L_ab<v_b>.
   Domain: known finite Hamiltonian and supplied initial expectations for V.
   Recovery: commuting H/readout gives a constant. Prediction: closed linear
   evolution. Falsifier of a proposed truncation: a commutator outside V or an
   output mismatch. This is known Heisenberg evolution, not a new law; an
   unknown H is not thereby inferred. Not a separate implemented branch.

Selection: principle 1 has the strongest testable claim with the fewest extra
inputs. Principle 2 restricts the state class; principle 3 explicitly requires
more relational data. No claim that the selected known control is novel.

## 5. Analytic Prediction Before Run

Let A=X_1 Z_2, O=Y_2 X_3, B=X_1 X_2 X_3. A^2=I,
[A,O]=-2iB and [A,B]=2iO. Therefore
O(t)=cos(2*tau)*O+sin(2*tau)*B,
<O(t)>_eta=eta*sin(2*tau),
P_eta(a,b;t)=(1+a*b*eta*sin(2*tau))/4, a,b in {+1,-1}.

Pair constraints force zero populations except 000 and 111; positivity forces
all rows/columns outside that support to vanish. The remaining matrix has
diagonal (1/2,1/2), free complex off-diagonal c with |c|<=1/2, and eigenvalues
1/2 +/- |c|. Entropy is uniquely maximal at c=0: M(R)=rho_0.
Thus this is the max-entropy completion over ALL compatible states, not merely
over the chosen real-coherence family. Its output is uniform.

At tau=pi/4, eta=+1 gives (++/--) only, eta=-1 gives (+-/-+) only.
Their total variation distance is 1. A pair-only predictor must give the same
prediction for both; its worst-case TV error is at least 1/2 by the triangle
inequality. Uniform attains this within the family. More generally the minimax
TV error is |sin(2*tau)|/2. This is a known information-loss obstruction with
an explicit operational witness, not a quantum-gravity finding.

## 6. Verification Contract

Exactly 12 primary cases: eta in {-1,0,1}, tau in {0,pi/8,pi/4,pi/2}; no seeds
or fits. Compare analytic probabilities to full matrix exponential and direct
Born projectors. Tolerance 1e-12. Controls: density positivity/trace, all pair
marginals equal, entropy maximum, commuting-pair algebra, unitary composition,
simultaneous factor relabelling, untouched qubit3 stays I/2, invalid eta rejected.
Assertions/tests revisit these inputs, not extra parameter searches. No generic
max-entropy optimizer; the restricted completion is analytic and input-checked.

No relativistic causality test: U acts on 1,2, and the readout includes2. There
is no signalling to the untouched3 marginal. No metric or gravity is represented.
We do not conclude that pair marginals NEVER suffice or that all relationships
fail; higher-order information is itself relational.

One worker, one native thread. No installs, source acquisition, observational
data, paid services or outreach. <=50MiB new files and >=100GiB free disk.
Record input contract/script/test hashes, versions, outputs and offline replay.
Steps7-8 remain conditional and unexecuted. Existing branch closures stand.
