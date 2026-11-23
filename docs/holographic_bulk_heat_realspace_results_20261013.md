# Actual-source metric and finite-regulator existence

Previous goal turn: verified progress on the outer coordinate tail and
infrared coefficients. This turn tests the entire compact preparation in
position space and supplies a reviewed constructive tensor-H1 existence
argument at fixed positive wall and heat regulators. The full goal remains
ACTIVE; physical state selection and entropy reconstruction are incomplete.

## Result and exact scope

The direct radial tail R=integral(t-z^2/t)S/2 decays for the actual source,
not just for a finite set of Fourier modes. An independently derived ray
profile predicts z^3 R(z,z*w)/Jtotal without fitted coefficients.

More importantly, the analytic source estimates imply R defines a finite
AdS tensor-H1 perturbation. Adding the FULL Lie derivative of a radially
cutoff outer vector restores the original wall data while retaining this
norm and the same smooth interior Einstein equation. The transition must
include its normal-normal and normal-tangential components.

See `holographic_bulk_heat_regular_argument_20261013.md` for the construction,
source estimates and review. This establishes finite-regulator linearized
bulk Dirichlet existence on [zeta,infinity) x R^2. It is not a claim that
the original unbounded coordinate vector is globally proper, that the
metric extends smoothly across a new conformal boundary, or that the
complete quantum source/reference variational problem has been solved.
No earlier TT uniqueness theorem is applied to this traceful finite-wall
problem without establishing its hypotheses.

## Reproducible evidence

Report: `data/derived/holographic-bulk-heat-realspace-v1/report.json`.
SHA256 `2ebef79ba2ce4b1fa65ed6adc6ed9b68816109eff067e17168ddd25da4b7638a`.
All seven gates and a fresh full replay pass; six immediate provenance
hashes match. Twelve rows ran using12 independent processes, with BLAS
threads limited to1. Production and replay processes are terminal.

Actual source mass: .0635657083807995, both reflected supports included.
Maximum relative refinements across the rows:

| Integration | Relative change |
| --- | --- |
| source64x128 to96x192 | 5.09039e-13 |
| radial16 to24 | 2.75395e-15 |
| heat4x4 to6x6 | 1.23071e-15 |

At z=64, the profile errors are .00219880 on the axis, .00199008 on
w=(.5,0), .00367130 on w=(0,.5), and .000288834 on w=(1,0). Each ray's
error decreases from z=16 to32 to64. These are finite-distance deviations
from the asymptotic profile, not estimated integration error bars.
Changing the regulators to wall=.08,ell=.16 gives relative profile error
.00806199 at z=32,w=(.5,0), within the preregistered .05 limit.

Five main and four supplementary tests pass. Supplementary checks compare
the smoothed scalar leg and its derivatives with an independent Hankel
integral, derive the full cutoff Lie components, detect a constraint error
when those components are omitted, and verify the exact axial coefficient
2sqrt(2)/5. Frozen production artifacts are unchanged. The full project
suite was not rerun; prior failed reports remain preserved.

The numerical ray tests support the field asymptotics. They do not replace
the analytic all-plane Sobolev estimates in the existence argument.

## Review and next decision

Reviewer Kepler independently checked the existence argument and then the
Poisson-kernel and Gaussian estimates that close its initial conditional
source-bound premise. It confirmed the fixed-regulator PDE claim with the
documented limits. This was analytic AI review, not an external review or
an independent numerical production run. Reviewer completed and closed.

The next question is no longer whether a growing radial coordinate term
precludes any finite-norm solution: the construction supplies one for the
specified smooth regulated source. Now establish physical uniqueness or
the permissible homogeneous/gauge freedom for this finite-wall problem,
with boundary contacts and charges specified. In parallel, control the
constructed family's common-regulator weak limit on boundary-sensitive
Dirichlet probes. Its norm constants may diverge as regulators vanish;
preserving wall jets makes the prior scalar-contact comparison still
necessary, not automatically satisfied. Do not fit counterterms to hide
a residual or swap in the interior asymptotic metric prematurely.

The original interacting state dictionary, actual modular graviton
integral including its QES surface term, complete same-order matter/metric/
counterterm/gravity ledger, and unfitted entropy comparison remain required.
