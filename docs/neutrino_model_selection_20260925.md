# Neutrino Model Selection and Scale Gate

Previous turn made progress: current reader and actual decoherence analysis
contract pinned. This batch tests candidate novelty and one explicit recent
model's ORCA scale, rather than launching an unqualified parameter scan.

## Sources

`scripts/neutrino_identifiability_sources.py` acquired3primary sources,
with hashes/URLs and extracted text in `data/raw/neutrino-identifiability-v1/`:

- Max Fahn,2019 ORCA research project, institutional repository:
  https://ecap.nat.fau.de/wp-content/uploads/2019/02/2019-02_MaxFahn_RP_KM3NeT.pdf
  Discusses two strengths and an additional decoherence angle nearEq34.
  Removing the published collinear restriction is not a new idea. This is
  prior-art evidence, not validation of every printed formula or a claim the
  whole enlarged parameter region has already been bounded with ORCA6 data.
- Akhmedov/Smirnov2022v2, https://arxiv.org/abs/2208.03736v2 .
  Shows wave-packet-separation damping can be absorbed into modified energy
  resolution under its setup. Reactor/source estimates do not automatically
  transfer to atmospheric production. Detector calibration cannot simply be
  ignored when interpreting damping as fundamental decoherence.
- Nandi et al.,2026v3, https://arxiv.org/abs/2503.13061v3 , revision20Feb2026,
  journal PRResearch8,023130. Stochastic kappa-Minkowski framework; proposed
  E^-4damping, not experimental confirmation of quantum gravity.

## Recent-Model Feasibility Calculation

Printed Eq66 on PDFpage8 visually checked. For the31pair, the printed rate is

    Gamma31 = chi*tP*a0^2*(Delta m31^2)^4/(16*E^4), chi=(s+1)^2.

Eq68 requires |s*a0*E|<1. Hence, at a given energy,

    chi < (1+1/(a0*E))^2,
    Gamma31 < tP*(a0+1/E)^2*(Delta m31^2)^4/(16*E^4).

Using the paper's representative a0=1e-28eV^-1 and rounded tP=1e-28eV^-1,
Delta m31^2=2.517e-3eV^2, and a generous12742km Earth diameter, the
conditional damping-exponent envelope at1GeV is1.6198097551935319e-80.
It is2.22196e-83 at3GeV and1.61981e-86 at10GeV. Natural-unit conversion
uses hbar*c=1.973269804e-7eV*m. Dimensions give Gamma in eV.

Runner `scripts/neutrino_spacetime_scale.py`, -W error exit0;
`data/derived/neutrino-spacetime-scale-v1/report.json` pins inputs and formulas.
The boundary |s*a0*E|=1 deliberately overestimates what a controlled small
perturbation would allow. Each energy uses its own generous envelope; a
single s valid across the whole band is more restrictive. A0 fixed here is
the representative Planck-scale choice, not all imaginable deformations.

At1GeV a0*E is1e-19 and E is safely ultrarelativistic for known mass scales.
No extrapolation to nonrelativistic cosmic-background neutrinos was used.
No claim to have validated the paper's full generator or all pairwise formulas:
the detailed32pair terms elsewhere differ from the compact Eq66 expression.
This calculation uses the31pair where the displayed scaling agrees and is
only a conditional feasibility check, not a refutation or external review.

## Decisions

- Close ORCA-scale experimental pursuit of this explicit representative
  perturbative model: even the generous envelope is unmeasurably small.
- Do not scan chi far outside its perturbative regime and call that testing
  the same model. A phenomenological free-rate constraint would be a different
  task and remains subject to the unresolved detector-nuisance qualification.
- Do not label a general decoherence angle, wave-packet damping, or the E^-4
  law as our discovery. These are prior art.
- Preserve the working ORCA nominal pipeline; no additional precision sweeps,
  generic toy proofs or repeated inaccessible-source searches.

Next route selection must start with a physically derived observable that
survives its own scale/validity test and a calibrated public likelihood or
response. A low-energy laboratory source may be relevant, but mere stronger
inverse-energy scaling does not establish measurability or identify gravity.
Check actual accessible calibration products before acquisition. Overall goal
active, no discovery; all jobs terminal.
