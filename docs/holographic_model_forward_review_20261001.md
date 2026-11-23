# Bounded model-identification and forward-source review

Date: 2026-10-01. Independent, targeted source comparison. Sole write scope:
this document. No external contact, goal/state changes, or numerical
rederivation. Page numbers below are PRINTED PDF pages; equation numbers
are PDF numbers, not the sequential numbers in arXiv HTML.

## Finding and scope

The inspected sources supply recent, explicit statements that a related
bulk-entropy calculation remains unfinished, and a partial derivation of
quantum-extremal displacement. They do not resolve the identification of
the formal lowest-scalar VMFT data with the specified minimal
Einstein-real-scalar EFT at physical Delta=3/2.

This is a bounded search result, not proof that no resolution exists. It
does not establish novelty, a publication error, or community recognition
of the exact two-observable model-identification question as open.

Inputs from the parent, not independently recomputed here:

| Prescription | K | a1 | Contact invariant I |
| --- | ---: | ---: | ---: |
| Minimal EFT | -9/2 | approximately -14.8283 | approximately -17.28165 |
| Completed Polyakov prescription | -21/4 | approximately -14.4195 | same as minimal EFT |
| Stipulated formal VMFT | -9 | -36 | 9 - 72 log(2) |

The first two differ by the parent's derived single constant contact.
The formal-target invariant gap is [23.6248521157, 23.6250381612]. These
are supplied results from [RESEARCH_STATE](RESEARCH_STATE.md) and the
[Polyakov results](holographic_polyakov_results_20261001.md), not results
of this literature review. No physical model chosen by 2107 is inferred
from a contact prescription.

## Known partial resolutions

### Modular Witten diagrams: 2512.11754v2

[Bhattacharya--Parrikar, v2, 14 April 2026](https://arxiv.org/pdf/2512.11754v2).
Section 4.1, (4.2)-(4.3), p. 21, prepares a pure Euclidean double-trace-source
deformation of vacuum; section 1.1 uses a ball/half-space and neglects
graviton fluctuations. Minimal scalar-stress coupling is (4.24), p. 25.
The displacement is O(lambda G_N), (2.24), p. 11; its entropy contribution
is O(lambda^2 G_N). Section 4 processes Fig. 4(a), with one Euclidean and
one Lorentzian vertex. Equations (4.72)-(4.73), p. 40, recover the QES
displacement, alongside the gravitational canonical-energy contribution.

### Other prioritized target citations

| Version and inspected passage | Established scope and limit |
| --- | --- |
| [2404.03252v2, Precision tests of bulk entanglement entropy](https://arxiv.org/pdf/2404.03252v2), section 3.3, pp. 36-38, (3.52)-(3.53); section 4, pp. 58-59 | Scalar primary/descendant superposition tests of FLM. First-order metric backreaction gives O(G_N^0) entropy after division by 4G_N. Its second-order density-matrix expansion is not the target next order in G_N. The conclusions do not evaluate the gravitational-interaction correction at issue here. |
| [2406.12851v2, Generalized entropy of photons in AdS](https://arxiv.org/pdf/2406.12851v2), 14 May 2025, abstract; discussion, p. 69 | Maxwell/current excitations in d>2, first subleading generalized entropy, and vanishing vacuum-subtracted electromagnetic edge entropy. The discussion's prospective graviton calculation belongs to another sector. No light-scalar coefficient comparison is established. |
| [2501.08308v2, Generalized entropy of gravitational fluctuations](https://arxiv.org/pdf/2501.08308v2), 17 June 2025, section 1, pp. 2-3; abstract | Describes 2107, reference [16], as a partial check beyond first subleading order. Supplies a graviton generalized-entropy prescription and O(G_N^0) checks, with the explicit CFT examples in d>2. This does not settle the scalar data. |

The photon discussion's prospective work must be read alongside the
subsequent gravitational-fluctuation paper; an older future-work sentence
alone is not evidence that its whole program remains unresolved.

## Supported unresolved candidates

### Deferred completion in 2512.11754v2

After (3.44), p. 20, the paper defers the matter terms of (3.40), p. 19.
After (4.73), p. 40, it expects remaining matter diagrams to cancel the
unwanted homology-surface stress term in (4.68), p. 39, but does not perform
that cancellation. Section 4.2, p. 31, also leaves other exchange diagrams
unprocessed and proposes large flavor number to suppress crossed diagrams.
These are explicit limitations of the partial resolution above.
[Primary passage](https://arxiv.org/html/2512.11754v2#S4.SS4).

Comparison inference: neither the pure source-state preparation nor the
optional large-flavor construction has been identified with the parent's
affine one-particle mixture and single real scalar. Therefore this selected
diagram cannot be used as its complete coefficient benchmark without
additional matching. Conversely, the parent's combined replica result
does not itself supply the deferred separation and gauge cancellation.

### Direct recent assessment in 2606.17625v1

[Imprints of dynamical phases in semiclassical entanglement entropy in 2D
CFT, v1](https://arxiv.org/pdf/2606.17625v1), section 4, printed p. 30:
the paragraph discussing higher 1/c corrections cites reference
[32] = 2107.07516 for the perturbed area and boundary entropy, then states:

> The expression of the bulk entanglement entropy in this order is not available in the literature as per our knowledge.

This quotation supports the authors' June 2026
assessment concerning the next-order bulk entropy, with their knowledge
qualification retained. Their own computation concerns driven scalar
primary/descendant superpositions and O(c^0) entropy, not the requested
O(1/c) interacting-scalar contribution. It is neither a theorem about
literature completeness nor an explicit statement that the Delta=3/2
spin-zero VMFT identification remains open.
[Discussion passage](https://arxiv.org/html/2606.17625v1#S4).

This is the most directly targeted recent affirmative open-work statement
located in this pass. It strengthens the historical motivation in 2107
without converting the parent's combined replica computation into a
term-by-term solution of the separate bulk problem.

## Original identification and observable

[2107.07516v3](https://arxiv.org/pdf/2107.07516v3), 4 February 2022:
section 2.4, pp. 10-12, excludes other single-trace exchanges and independent
scalar quartics, then imports the lowest anomalous dimension and OPE data
in (2.33)-(2.36). Equations (2.22)-(2.24), pp. 10-11, distinguish the
infinite-c external weight from its correction. Section 3.3,
(3.38)-(3.40), pp. 19-20, permits one-body mass adjustment. Thus

```text
Delta_O = 2h + 2 delta_h/c + ...
Delta_[OO]00 = 4h + (gamma_00 + 4 delta_h)/c + ...
Delta_[OO]00 - 2 Delta_O = gamma_00/c + ...
```

The mass shift cancels in the connected observable. The lowest free squared
OPE coefficient is 2 independently of external dimension, so external-mass
reparametrization supplies no derivative correction to its leading finite
coefficient. This checks commensurability, not either exchange calculation.
Page 13 limits the demonstrated bulk match to the first line of (2.37).
Section 5.1, pp. 26-27, defers metric, shape, and gravitational-interaction
bulk-entropy effects; section 5.2, p. 27, leaves their cancellations and
finite scalar contribution unresolved. These historical statements concern
more than the total replica answer.

The [existing target review](holographic_scalar_target_review_20261001.md)
retains a separate qualification: the literal unsquared ratio in (2.34)
must not be described as directly deriving the stipulated a1=-36. That
target follows the two-chiral-residue prescription and agrees with the
displayed (2.36). This pass does not reopen that normalization derivation.

[1811.05710v4](https://arxiv.org/pdf/1811.05710v4), 30 May 2019:
section 3.1, (3.3), p. 22, defines the formal vacuum-block product and
distinguishes it from a single-valued physical Euclidean correlator.
Section 3.2, footnote 16, p. 25, excludes discrete-times-discrete states
from the stated large-spin universality sector. The lowest scalar belongs
to that excluded sector. Appendix C.2, after (C.8), p. 59, explains that
low-spin contributions can be missed by Lorentzian inversion even when
the relevant double discontinuity vanishes. These restrictions are
independent of the already-audited footnote 25 on p. 35.

Consequently, extending large-spin vacuum data to this physical scalar
requires extra justification. These source restrictions invalidate that
inference as a proof; they do not independently falsify a numerical
coefficient or demonstrate which physical completion the authors intended.

## Search coverage and provenance

Read the current reconstruction header and existing finite-spin, binding,
static-entropy, and scalar-target audits. Checked the archived original
observable and mass-scheme passages directly. Screened the 23 target-seed
citation titles in
`data/derived/holographic-model-citations-v1/citation-index.json`; this is
an index screen, not a full-text review of all 23 works. Prioritized primary
passages in the sources above. Targeted web searches also sought later
VMFT low-spin work, corrections, and the proposed Part II. No direct
resolution was located in the inspected material; failure to find Part II
or an erratum is not evidence of absence.

The parent separately handles the 1811/1912 citation-index screen and the
newly archived 2606.30723v1 and 2609.20924v1. No substantive conclusions
about those two papers are claimed here. This document is not the combined
parent audit, and its recent-source assessment remains bounded accordingly.

Archived primary PDFs used here, with SHA-256:

| Local path, relative to repository root | SHA-256 |
| --- | --- |
| `data/raw/holographic-model-audit-v1/2512.11754v2.pdf` | `169b4d656963817f26473702be368d96e807872d1c7a313aad1fd69f0d1d7d8a` |
| `data/raw/holographic-citation-audit-v1/2606.17625v1.pdf` | `0db80983bedc46b5b9d4f81cd0481a12a2bedc220f381ad5f2b9629204492321` |
| `data/raw/holographic-citation-audit-v1/2107.07516v3.pdf` | `0c0bdb8c73e1077e30e7261b61cfd38d7130fce185f7048c6c92299f1492f78a` |
| `data/raw/holographic-ope-audit-v1/1811.05710v4.pdf` | `7182d31e753148d6c2de712a027bcead5d5ec88a7c89f8d49a2de27e01814e4c` |
| `data/raw/holographic-binding-audit-v1/2404.03252v2.pdf` | `67dd6e05b533bcc82ecfebbfd3c9ae564a601e3aa57d1a1090d1e4c2baddaace` |

The 2512 PDF in `holographic-citation-followup-v1` has the same hash as the
parent's `holographic-model-audit-v1` copy. The photon and gravitational-
fluctuation passages were read from primary arXiv pages/PDFs; this pass
created no archives for them. Source versions are fixed above, not claimed
to be a comprehensive latest-publication survey. All prose is paraphrase
except the single quotation from 2606.17625v1.
