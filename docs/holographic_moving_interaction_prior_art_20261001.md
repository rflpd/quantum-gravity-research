# Moving interaction prior art comparison

Date: 2026-10-01. This bounded supplement compares the newly evaluated
moving mixture coefficient with selected primary passages. It is not an
exhaustive novelty search. The earlier
[static audit](holographic_static_entropy_prior_art_20261001.md) and
[synthesis audit](holographic_synthesis_prior_art_20261001.md) remain in force.

## Closely related work

[Caputa et al., 2608.19305v1](https://arxiv.org/abs/2608.19305v1),
submitted 19 August 2026, constructs local primary quenches with momentum
or spin. Section 3.1 specifies independently regulated chiral insertions.
Section 4.2 explicitly takes a large operator dimension with Delta/c held
fixed, employing the heavy-heavy-light-light vacuum block for entropy.
See PDF Eqs. (4.31)-(4.35), numbered (125)-(129) in the HTML. These are
important precedents for separate Lorentzian chiral coordinates and
moving entanglement; those concepts are not new here. Our inference is
that the inspected calculation is not the fixed-Delta=3/2, order-G
Hessian of an affine vacuum/one-primary mixture. Unequal observed chiral
angles in our setup do not mean we prepared unequal chiral regulators or
a state with intrinsic spin. No claim about every result in the paper
follows from the sections inspected.

[Doi and Takayanagi, 2507.23729v2](https://arxiv.org/abs/2507.23729v2)
studies combined local-operator and mixed-state excitations. Its mixed
state, Eq. (3.1), is a canonical sum over primary and descendant states;
Section 3.1 describes its two preparation parameters and path-integral
construction. This is not our two-endpoint affine mixture. Sections 2.1
and 2.3 use the HHLL and classical geometric description. This is relevant
prior art on time-dependent mixed-state quenches, but replacing our state
by that ensemble would change the target rather than verify it.

[Zhao et al., 2412.10735v2](https://arxiv.org/abs/2412.10735v2) was already
archived and reviewed. The existing synthesis audit distinguishes its
holographic sandwiched-Renyi, large-dimension setting and problematic
continuation from our ordinary vacuum-reference relative entropy. Its
source receipt was reverified here; no duplicate PDF was downloaded.
The HTML v3 request failed, so only the accessible versioned v2 is used.

The modular bilocal method itself is established in
[Sarosi and Ugajin, 1705.01486v3](https://arxiv.org/abs/1705.01486v3),
including time-dependent states. The independent moving-map review
rechecked its relevant primary passages. The new implementation is an
application and check of that framework, not a newly invented mapping.

## What this does and does not establish

The bounded comparison identifies different states, approximation orders,
and observables. It does NOT positively establish that the precise moving
coefficient or an equivalent formula has never been calculated. Likewise,
the numeric slope is fixed by already derived OPE data and is not a new
law. The best current external-review target remains the concrete
finite-spin VMFT versus minimal-EFT comparison in the
[local review packet](holographic_static_entropy_review_packet_20261001.md),
now with a moving consistency check. Do not announce a paper error,
priority, experimental confirmation, or a completed theory.

The original goal's precise community-open qualification remains partial.
The moving state map, coefficient calculation and independent challenge
are genuine progress, but cannot substitute for that qualification.

## Reproducible source record

The [source helper](../scripts/holographic_moving_interaction_sources.py)
uses the existing archive/receipt checks. New local PDFs and extracted
texts occupy 3,935,749 PDF bytes in total:

| Version | PDF bytes | PDF SHA-256 |
| --- | ---: | --- |
| 2608.19305v1 | 2013945 | `467cede76f4b39b1c48bacda452f4d078791c661c80dc999cde37da1e027d9b7` |
| 2507.23729v2 | 1921804 | `74c7821d152172dd2400ad63869df881a869bd3e38ce3c856a7eae616a5ada3d` |

PDFs and receipts are in `data/raw/holographic-moving-interaction-audit-v1`;
texts are in `data/derived/holographic-moving-interaction-audit-v1`.
Receipts include retrieval times, exact URLs, resolved URLs, byte sizes,
both PDF/text hashes and extraction stderr. The first extraction emitted
`Syntax Warning: Mismatch between font type and embedded font file`.
That warning is retained. The cited PDF passage was inspected alongside
the primary HTML; no blanket extraction-fidelity claim is made. The second
extraction had empty stderr. Both receipts verify without fetching again.

Searches were performed on October 1 before the 09:27 UTC archive fetch:

```text
"holographic" "local quench" "relative entropy" "graviton"
"local quench" "order G" entropy scalar
"2107.07516" "2512.11754"
site:arxiv.org "Relative Renyi entropy under local quenches in 2D CFTs"
site:arxiv.org "Entanglement suppression due to black hole scattering"
```

The actual Renyi-title query used the accented spelling shown on the
paper. Search snippets and secondary aggregators were discovery leads
only. Conclusions above use primary HTML, selected archived PDF passages,
and the explicitly identified previous audit. No exhaustive citation
closure is implied by these five queries.
