# Holometer response and data-product resolution

## Decision

The preceding apparent auto-spectrum/cross-spectrum mismatch is resolved at
the source-identification level, not confirmed as an error. The recent paper
compares to a single-interferometer noise measurement made by correlating two
readouts of that same interferometer. Do not pursue a paper-refutation claim.
No new physics or empirical fit. Previous goal batch was progress (source
acquisition and a concrete statistical question); this batch answers that
question using primary supplementary evidence.

## Pinned evidence

Publisher article: https://www.nature.com/articles/s41467-025-67313-3

`data/raw/holometer-supplement-v1/receipts.json` records publisher-linked files:

- `supplement.pdf`, 416364 bytes, SHA256
  `80054f9ee04046ea767a510f89e0a1df6aa39c33312b3c59d6870d3e2ea73486`.
- `peer_review.pdf`, 146297 bytes, SHA256
  `e35ae508d1f019ed9fce009bdb0095d024dd4c6a0f824d300ba46bb08ddaf424`.

Downloaded using `scripts/holometer_supplement_fetch.py` and the bounded
acquisition helper in `scripts/holometer_source_fetch.py`.

Instrument paper: https://arxiv.org/abs/1611.08265v2

`data/raw/holometer-instrument-v1/instrument.pdf`, 5236078 bytes, SHA256
`f110ebbcc7dc85bd4e4f841dfc72d0baa21a00ff53452fbdfa95e20249b1673c`.
URL, timestamp and content type in adjacent receipts.json. Acquired through
the same helper with an explicit output path and source dictionary.

## What resolved the question

The public author response to Reviewer 3, major comment 1, identifies the
Holometer comparison as Fig. 12 of Chou et al., CQG 34, 065005 (2017).
This is the instrument paper above, NOT the between-interferometer null-search
plot from the earlier PRL. Instrument-paper section 6.5.1 and Fig. 12 describe
the thermal spectrum of one interferometer using two photodetector readouts.
Uncorrelated readout shot noise averages down, while common instrumental
motion remains. Such a statistic can constrain a single-interferometer signal
through a noise envelope without assuming coherence across two separate
interferometers.

Supplement p. 7, Eqs. 43-49, explicitly distinguishes the zero-separation PSD
from nonzero-separation CSD. The latter includes the factor exp(i k dot delta_r)
in the wavevector integral; it recovers the former at zero separation.
Thus the formalism already contains the needed distinction. These equations
were visually checked in a rendered PDF page, not only extracted text.
This does not independently validate every derivation or normalization.

Instrument Fig. 12 and its caption were also visually inspected on PDF p. 19.
Its vertical units are m/sqrt(Hz), so numerical reuse would need an explicit
amplitude-versus-power conversion as well as the original data definition.
No curve digitization performed. Text locates the narrow features near
harmonics of 226 kHz and attributes them to thermal mechanical modes; they
are NOT candidate quantum-spacetime oscillations.

## Remaining scope and next action

The exact numerical single-interferometer product underlying Fig. 12 has not
been acquired. The advertised PRL2016 CSV is still inaccessible locally and
its columns unknown; do not assume it contains the Fig. 12 data. Bounded web
searches for Holometer/Zenodo and an author code release found no qualified
alternative measurement payload. This is not proof no mirror exists.

Keep separate:

1. Replaying the published single-instrument envelope: needs its numerical
   spectrum, calibration conventions and treatment of additive backgrounds.
2. A stronger between-instrument test: needs actual cross-spectral data,
   instrument geometry, vetoes/covariance, and the separation-dependent model.

No additional numerical scan or invented likelihood is authorized by the
current evidence. The next useful data action is targeted qualification of
an official release containing those products; if none is available, return
to the broader inventory instead of generating more synthetic Holometer tests.
No contact sent, no access restriction bypassed. All processes terminal.
Research objective remains active and incomplete.
