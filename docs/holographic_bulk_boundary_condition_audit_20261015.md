# Boundary Response Is Not an Undeclared Boundary Condition

## Authoritative setup and literature check

The accepted local inverse argument explicitly fixes the leading boundary
metric and vacuum filling (`holographic_bulk_inverse_argument_20261004.md`,
Specified Inverse and Normalization). Its final reviewer acceptance applies
to a qualified bulk-only convolution, with a declared no-extra-finite-source
metric vertex for the leading primary. It does not select the full finite
heat/regulator extension or permit replacing Dirichlet data by a Neumann
condition. Retain that accepted result and its limitations.

Primary sources rechecked October15:

- de Haro, Skenderis, Solodukhin, hep-th/0002230v3, sections1-3:
  https://arxiv.org/html/hep-th/0002230 . Boundary metric is source data;
  renormalized stress is related to subleading metric coefficients.
  Reconstructing the interior requires additional state/global information.
- Bianchi, Freedman, Skenderis, hep-th/0112119, introduction and section4:
  https://arxiv.org/html/hep-th/0112119 . Dirichlet data, interior conditions,
  and finite local counterterm ambiguities are distinct parts of the
  variational and renormalization problem.

Fetched HTML copies are preserved under
`data/raw/holographic-boundary-condition-audit-v1/`. These are primary
references for the distinction, not evidence that our new comparator
already satisfies their complete renormalized dictionary.

## Variational distinction for this project

Our numerical B_ij is a derivative of a declared regulated preparation
functional W with respect to a boundary metric family:

    delta W = integral B_ij delta g0_ij.

The bulk variational equation instead uses arbitrary allowed interior
metric variations with delta g0=0 in the fixed-Dirichlet problem:

    delta I_total|delta g0=0
       = bulk Einstein/matter variation
         + delta(source normal-operator/regulator/embedding terms).

The explicit heat, source-measure and purely boundary reference pieces
are differentiated with respect to g0 in B. Their presence in that
derivative does not establish a nonzero variation under every interior
normalizable perturbation. Conversely, finite radial operator/regulator
and embedding terms may respond to interior variations even at fixed g0;
they must be calculated, not silently discarded.

If E maps a boundary variation h0 to a chosen filling perturbation,
the measured response is the projected derivative E*V plus explicit
boundary terms. Knowing E*V on some modes does not recover V for arbitrary
bulk variations. This is a functional-variation limitation, not an error
in the checked Fourier calculations.

An elementary counterexample prevents an automatic identification:
add a c-number functional F[g0,J,chi] independent of interior dynamical
fields to the action. At fixed g0, delta_bulk F=0, so it does not change
the interior saddle equations. But it shifts delta W/dg0 by a nonzero
boundary contact response. At fixed background it also cancels from a
normalized preparation state. Thus feeding that response shift into the
bulk as an additional force would generally change the problem rather
than reconstruct the same state. A cutoff functional depending on induced
bulk data is NOT covered by this argument until its limit is analysed.

The tested identity/curvature boundary reference alternatives illustrate
why this distinction matters; neither is yet a complete physical scheme.
Do not equate B with g0, or impose B as a Neumann datum in the existing
Dirichlet inverse. A Brown-York/state dictionary can relate a renormalized
stress response to normalizable coefficients, but requires the SAME
counterterms, source contact/embedding terms and normalization. Our free
regulated preparation response alone does not establish that identification.

## Required decision and next calculation

Keep the original fixed-leading-metric Euclidean problem. Do not change
its boundary condition or fit a homogeneous mode to the replica target.
Boundary response computations remain useful scheme/Ward consistency
data, but they are not a license to invent an extra boundary force.

Next derive the first metric variation of the actual finite-heat source
for a general allowed bulk perturbation with h0=0. Separate:

1. The already computed minimal scalar bulk stress contraction.
2. Explicit variation of the radially regulated normal operator, support,
   normal vector and any cutoff-induced measure.
3. References depending solely on fixed g0 versus terms depending on
   finite-cutoff bulk data.
4. Gauge transformations needed to use the accepted TT inverse while
   preserving the specified source and regulator definition.

Test the resulting conserved source/domain before applying trace+TT.
The physical trace reduction must appear once; the TT projector's
auxiliary scalar branch is not a second physical trace. Extract join
curvature from the solved metric and compare the constraint afterward.

This audit does not claim those interior terms vanish, or that gravity is
solved. It prevents an unjustified boundary-condition switch and directs
work back to the actual bulk source variation. The state dictionary,
modular surface term and full matter/entropy ledger remain unchanged.
No external review of this new audit has occurred. Full goal ACTIVE.
