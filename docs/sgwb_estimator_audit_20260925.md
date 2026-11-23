# SGWB Estimator Audit

Previous turn made progress by retaining a fixed-template mismatch rather than
promoting a near match. This batch eliminates two numerical explanations while
leaving the scientific qualification gate closed.

## Source Check

Four primary documentation pages retained with URL/time/size/SHA256 under
`data/raw/sgwb-estimator-sources-v1/`. HTML-derived text is for inspection;
original HTML and receipts are authoritative. No downloaded code executed.

[O4a paper v1](https://arxiv.org/html/2508.20721v1), II.2 Eq.10, reduces for
alpha=0 to our inverse-variance average. Section III.7 discusses calibration
nuisance treatment, not a license to rescale the observed mean to match a table.
The v1 HTML is an earlier source, not asserted byte-equivalent to the later DCC
PDF used for the frozen comparison. General-alpha uncertainty formulas require
their own audit before implementation; only alpha=0 is evaluated here.

The retrieved [pygwb baseline documentation](https://pygwb.docs.ligo.org/pygwb/_modules/pygwb/baseline.html)
uses inclusive frequency boundaries in `set_frequency_mask`; true entries are
included after combining with a notch mask. The
[postprocessing implementation](https://pygwb.docs.ligo.org/pygwb/_modules/pygwb/postprocessing.html)
implements the same weighted mean/variance for finite alpha=0 inputs.
This is the retrieved documentation version, NOT a verified production commit.
It supports our convention but does not prove the release reproduces that exact
configuration. No edge bins were removed or mask values flipped to force a match.

## Independent Summation And Rounding Bound

`scripts/sgwb_rounding_audit.py` rehashes the unchanged TXT input and uses the
same 49,993 selected rows. Python math.fsum agrees with the earlier NumPy mean
within 1e-22 absolute. Under ordinary round-to-nearest decimal serialization,
each printed value/sigma is allowed to vary by half its last printed place.
Interval products, sums and a positive denominator give a conservative mean
envelope, with 1e-20 floating-point padding:

    [-2.129109264048317e-9, -2.1288551498477737e-9]

This is disjoint from [-2.25e-9, -2.15e-9], the rounding interval for the
published -2.2e-9. Text rounding under this explicit assumption cannot explain
the mismatch. This is a numerical envelope, not a physical confidence interval
or a proof about arbitrary undocumented file transformations. Two tests pass:
printed decimal-place handling and inclusion of all corners of a two-bin example.
Receipt: `data/derived/sgwb-rounding-audit-v1/checks.json`.

## Revised Data Audit And Next Action

The [updated paper v1](https://arxiv.org/html/2608.23477v1) describes separate
revised O4a and O4b-O4c1 notch lists. The inspected DCC P2600217 record lists the
paper, not revised cross-spectrum payloads. Two targeted official-domain searches
and inspection of the paper's links did not locate a revised spectrum release.
This is a bounded negative search, not proof of global unavailability.
T2500310 is a future sensitivity projection, not the missing measured spectrum;
do not substitute it. The existing G2502630 files remain historical inputs.

Decision: no physical alternative fit yet. One final useful local check is to
inspect the released spectrum's effective exclusions (zero-weight/sentinel bins
as well as its explicit mask) against the paper's documented notch fractions,
and identify whether the release is figure-only versus estimator-ready. Also
inspect the official release directory for README/notch metadata, without guessing
many URLs or downloading additional run spectra. If exact mask/configuration
cannot be established, retain the mismatch and stop pursuing exact historical
replication; do not keep adjusting numerical implementations that already agree.
Revised-data access and a qualified likelihood remain prerequisites to new fits.

No amplitude search, new physical constraint or significant finding. The overall
goal remains active. No user input or external review was requested this batch.
