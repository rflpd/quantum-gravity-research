# Black-hole absorption assessment: no production go

2026-09-24. Scope: `bh_absorption_gate_scope_20260924.md`. Standing ultimate
goal remains open. This is a completed bounded assessment, not a completed
calculation, proof of impossibility, novelty certificate or discovery.

## Decision

**NO-GO for production; defer this candidate.** The full-field coupled
absorption observable differs in scope from the two recent papers checked,
but control and remaining-work gates fail. No further automatic prerequisite
chain is proposed. Existing classical and loop-input artifacts remain intact.

## Nearest equations

| Primary source | Inspected content | Consequence for our claim |
| --- | --- | --- |
| [Bastianelli et al.0812.4849v1](https://arxiv.org/html/0812.4849v1) | All-field action at linear curvature order; derivative terms; weak-field agreement with Drummond-Hathrell up to total derivatives | The input action is prior art. Its availability does not supply our full corrected coupled flux observable or a remainder bound. |
| [Nomura et al.2004.07560v2](https://arxiv.org/html/2004.07560v2) | General magnetic nonlinear-electrodynamics perturbation framework; cached action/convention audit | General coupled NLED perturbations are not new. A derivative-free action cannot substitute for the missing curvature/gradient terms. |
| [del Rio/Ester2401.08783v2](https://arxiv.org/html/2401.08783v2) | Effective action Eq12, discussion preceding SecIII; DH and EH treated separately; corrected charged backgrounds and coupled master equations | Generic matter-loop shifts and coupled charged-hole perturbations are already known. Our uncharged heavy-curvature calculation cannot simply fill charged-background omissions. |
| [Becar et al.2606.20931v1](https://arxiv.org/html/2606.20931v1) | SecsII-III Eqs2,6 and explicit proxy qualification; greybody method in SecV | Fixed-background scalar/EM and phenomenological axial spin-2 channels are not the full coupled observable. Distinct scope, not proof of our novelty or their invalidity. |
| [Ahmed et al.2608.23620v1](https://arxiv.org/html/2608.23620v1) | Quadratic-NLED exact magnetic limit Eq2.6, expansion Eq3.5, scalar scattering Eq6.1 | Exactness within a quadratic NLED model is not all-field QED with gradients. Scalar transmission is not coupled gravitational absorption. |

Two additional primary full texts inspected at targeted sections, within
the four-source maximum. Other search results, including2605.04994, were
abstract leads only and are not equation-level evidence. No exhaustive later
literature/erratum census or full rederivation was performed. Absence of an
exact matching paper in this bounded search is not evidence of novelty.
HTML and PDF equation numbering differ; use the explicit section/equation
locations above and the older cached PDF ledger as separate references.

## Physical regime and completeness

The frozen hypothetical species and background reuse the checked scale map;
no new parameter-grid calculation was run. Nonextremal eta=0.5, m*r_plus=1000
and chi_h=1 suggest a slow-curvature expansion while retaining field dependence.
They do not bound its omitted terms. Field strength decreases outside the
classical magnetic horizon, but this alone does not control all coefficient
functions, gradients, higher loops or boundary contributions. No electron or
observed magnetic-black-hole interpretation follows.

The conditional matter-loop response would require

    delta K = S1''[phi0] + S0'''[phi0] delta_phi_background
    S0''[phi0] delta_phi_background = -S1'[phi0]

at fixed physical inputs, with constraints retained and corrected flux/current.
This is the expansion bookkeeping, not a solved operator. Independent UV
Wilson coefficients remain undetermined; setting them to zero would be an
additional matching assumption. Small quadrature error cannot bound them.
An EFT coefficient by itself need not distinguish a quantum origin from a
classical effective operator with the same coefficient.

## Gate table and remaining work

| Gate | Status | Work needed before a defensible result |
| --- | --- | --- |
| Concrete observable and fixed model | Specified conditionally | Coupled sector must be tied to the actual corrected current |
| Novel observable beyond nearest work | Unestablished | Exact full observable comparison, not electric/magnetic relabeling |
| Controlled truncation window | Not established | Bound or justified uncertainty for omitted operators and higher orders |
| Complete response operator | Missing | All-field matter Hessian, background shift, constraint reduction and order reduction |
| Conserved physical flux | Missing for corrected theory | Boundary/current derivation and continuation, including shifted horizon |
| Independent calculation | Route identified only | Separate radial formulation and weak-field/current checks |
| Bounded production cost | Cannot responsibly bound yet | Symbolic reduction size and verification burden have not been piloted |
| Observational discriminator | Not established | Source existence and measurable distinct signature, beyond a hypothetical coefficient |

The two-frequency numerical integration would be downstream of the expensive
uncompleted derivations. More CPU threads do not remove these missing physical
inputs. No wall-time estimate is invented. The present ten-CPU-minute
assessment budget must not be confused with a production estimate.

## Verification and next direction

All three cached B-source PDFs were rehashed against
`data/index/research_direction_sources_v1.json`: three matches. The current
local `nled_gravity_constraint_results_20260920.md` still states that the
nonlinear baseline, curvature/gradient projection, induced background,
order reduction and corrected flux are incomplete. No science code changed;
no new tests, scattering runs, installations or background jobs.
Web pages were browsed, not retained as new raw files. Cumulative retained
source count remains3,743,173,359bytes.

This closes the proposed bounded assessment. Reopen only with a specific
new control/novelty argument and separately bounded production contract;
do not repeat classical controls or silently omit the hard corrections.

Next selection should start from an independently cross-checkable observable
with accessible likelihood/calibration and a precise competing prediction,
not another broad unification promise. Before choosing any candidate, inspect
the local hypothesis/closed-branch records to avoid rerunning failed work.
Select at most one candidate with an explicit discriminating measurement and
stopping rule. If none passes, record that rather than manufacture a winner.
