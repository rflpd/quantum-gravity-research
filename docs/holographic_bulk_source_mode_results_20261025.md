# Original-source boundary-mode overlap and modular transport

2026-10-25. Continuation of the October24 physical-prescription cycle,
under the unchanged full scalar-AdS3 reconstruction goal and resource cap.

## What is now established

The original minimally coupled scalar preparation has an explicit,
source-dependent overlap with the canonically normalized free boundary
metric modes. The full Poincare-bank half-vertex splits into its initial
surface J and conformal-boundary preparation contribution B. The cap gap
sets B to zero on the bank opposite the preparation; it does not set J
or that bank's complete half-vertex to zero.

The separate modular review gives the explicit gauge adjustment needed
to transport the radial mode representative. That adjustment is trivial
at the asymptotic boundary on the stated packet domain but nonzero on
the RT surface. Its charge and the sourced stress-volume term must both
be retained, with the stated induced orientation. This is a result
within the existing model, not evidence for new physics.

## Original-source calculation

The prospective [protocol](holographic_bulk_halfcap_initial_protocol_20261025.md)
and [implementation](../scripts/holographic_bulk_halfcap_initial.py) use
the original ket index47 and reflected-bra index83, energies E=1,3,
both bank signs, and two integration resolutions. The entire spatial
line is integrated by Fourier convolution. The radial domain is
0<z<32/E, with a separate analytic tail envelope. No coefficients are
fitted and no preparation regulator is changed.

The [frozen report](../data/derived/holographic-bulk-halfcap-initial-v1/report.json)
passes all nine prospective gates. Eight tasks used eight workers, one
BLAS thread each, and 23.861 seconds of computation wall time. The
campaign wrote 512,216 bytes including its report. The largest absolute
coarse/fine difference in a bank coefficient is 2.523e-10; the largest
fraction of the frozen absolute-plus-relative refinement allowance is
0.002323. This is quadrature agreement, not a rigorous total error bound.

With AdS radius1, kappa=1 and q=+E, the fine-rule coefficients are:

| Source | E | J on beta=+1 | J on beta=-1 |
| --- | ---: | --- | --- |
| ket47 | 1 | 0.03942572464 + 0.00052233155 i | 0.00443094218 + 0.00005870332 i |
| ket47 | 3 | 0.08768420260 + 0.00348668348 i | 0.02006698396 + 0.00079794558 i |
| reflected bra83 | 1 | 0.00379945903 - 0.00058166108 i | 0.01870587326 - 0.00286369149 i |
| reflected bra83 | 3 | 0.00389141951 - 0.00190736278 i | 0.01634011860 - 0.00800903989 i |

Restore an overall sqrt(kappa). The complex phase is the known spatial
translation exp(i E bx), not an unexplained imaginary observable.
Opposite Fourier chirality is its conjugate. The individual b,b
attachment does not include its center quadrature weight. Both original
center coordinates and weights are saved in every task record.

For ket47, the beta=+1 column is the complete half-vertex on the bank
opposite the preparation, V=J. For reflected bra83 this applies to
beta=-1. The other column is an initial-face contribution only; its
nonzero preparation boundary functional remains to be included. The
deliberately wrong omission of J fails the frozen significance control
by factors greater than4739 in all four applicable source/energy cases.
That is a diagnostic relative to the frozen numerical allowance, not a
statistical significance, discovery claim or certified physical error.

The independently checked analytic radial-tail formulas evaluate to
approximately4.158e-16 at E1 and8.016e-15 at E3. The formulas concern
only the exact original-source tail z>32/E; these displayed decimals
are not outward-rounded enclosures. Momentum truncation, floating-point
error and all other integration errors are not certified by these bounds.

## Derivations and independent internal challenge

- [Parent half-cap argument](holographic_bulk_halfcap_source_argument_20261025.md)
  specifies the normalized banks, Stokes signs, full conserved source,
  boundary preparation functional, original-source Fourier formula and
  radial-tail envelope.
- [Half-cap review](holographic_bulk_halfcap_source_review_20261024.md)
  independently derives the oriented identity, both normalized Wick
  continuations and a square-integrable bound for the complete source
  coefficients at fixed regulators. Its J[v] and C conventions map to
  the parent's J_beta=-beta J[v_beta] and B=-C. The lower source mode is
  the continued Lorentzian conjugate, with matched Fourier labels.
- [Modular review](holographic_bulk_boundary_mode_modular_review_20261024.md)
  gives the full cutoff-dependent compensator, its dense packet domain,
  a nonvanishing RT witness and the orientation qualification. The
  auxiliary sigma has a nonlocal transformation; treating it as an
  ordinary weight-zero scalar loses a term. Finite free norm alone
  does not supply the unbounded modular generator's domain.

These are internal mathematical/code reviews. External specialist review
and novelty assessment have not been obtained. Both completed reviews,
including their supplements, were read in full by the parent.

### Completed supplemental results

The half-cap review accepts the parent Fourier formulas, both bank and
reflection signs, all constants in the radial-tail bound, and the static
implementation's normalization and minimal stress. It found no blocking
implementation defect in that scope. The passed numerical gates retain
their stated limits.

The new [occupied-bank reduction](holographic_bulk_occupied_bank_reduction_20261025.md)
is also accepted, including absolute convergence at fixed E>0. Three
preparation moments reduce to two radial covariance symbols C(P),D(P):

```
V=-C f/N,  W=-D f/N,  U=-[C+(P/2)C']f/N.
```

The resulting two-dimensional Fourier integral for B keeps the original
cap on the real y line. Its shifted source transform is
fhat(-k-q,-omega-i beta E); the radial symbols are evaluated at the
unshifted real P=sqrt(k^2+omega^2). Positivity gives
0<=C+(P/2)C'<=C<=C(0) and0<=D<=R^2 C, which control its convergence
with the original smoothed source. B itself remains unevaluated.

The modular review's supplement establishes the missing domain statement
for the **complete** actual-source coefficient I. With I(E)=E^(3/2)F(E),

```
F=F0+O(E(1+|log E|)),  F'=O(1+|log E|),  F''=O(1/E),
G I=i E^(3/2)[4F'+E F''+a^2 E F]/(2a).
```

The leading inverse-energy terms cancel exactly. The weighted-source
proof also gives I,I',I''=O(E^(-7/2)) at large E and explicit cutoff
convergence in graph norm. Thus the complete coefficient lies in the
closure of the smooth packet core for the infinitesimal modular
generator. This is stronger than the earlier finite-norm statement.
It does not extend separate potentially divergent J and B pieces, prove
continuity of the RT/source traces in that norm, or establish the full
finite-flow/modular-contour construction. A preliminary logarithmic
control coefficient in the review was corrected from6 to4 and the
failed hand expectation is explicitly retained in that review.

Reproducibility check: the [integrity audit](../data/derived/holographic-bulk-source-mode-audit-20261025/report-v1.json)
checks the nine frozen input hashes,19 saved artifact hashes, all eight
saved array/JSON pairs, the component sums and integrals, and the scope
flags. It snapshots these completed derivations and reviews without
rerunning the scientific campaign.

## Remaining selected-source equality

This Poincare-bank computation does not identify the regular/excess
regions of the published modular contour. The full initial plane includes
the wedge and its complement. The full geodesic source, radial extent,
heat kernel and cap must accompany modular transport. The current result
cannot silently restrict any of them to a point or to the wedge.

The next construction must supply the occupied-bank B functional and
the original modular window/flow placement, retaining the explicit
compensator's RT and source-volume terms and the previously fixed radial
constraint and ordering contacts. The target remains

```
D_EL-Omega(M_phys,R_phys)
 =Delta_ker-Omega(deltaM,R0)-Omega(M0,deltaR)-Omega(deltaM,deltaR).
```

Its actual source-contracted value has not been computed. The physical
interacting contour, full selected volume AND surface, missing matter
contribution, complete same-order ledger and unfitted full entropy
comparison remain open. The goal remains active and incomplete.

Do not repeat this passed diagnostic or launch a wider energy/source
scan merely to produce more samples. Use it as a qualified building
block for that one missing equality.
