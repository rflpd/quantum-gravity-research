# qBounce Public Reanalysis Closure

## Outcome

The previous turn made progress through source acquisition and epoch separation.
This bounded follow-up did not establish an accessible numerical measurement
release sufficient for independent fitting. Close the present qBounce anomaly
reanalysis lead. This is not proof that no public data exist anywhere, and not
a physics exclusion. No model fit, combined significance, or discovery claim.

## Checks Completed

The retained thesis PDF SHA256 is
`85a05d00cbb2259e5fafe7e08ae8d7efe449f3fa50d5d22db4f9904a1be71304`.
Reproducible local checks:

    pdfdetach -list data/raw/qbounce-source-gate-v1/2026_thesis.pdf
    pdfinfo -url data/raw/qbounce-source-gate-v1/2026_thesis.pdf
    pdftotext -layout data/raw/qbounce-source-gate-v1/2026_thesis.pdf /tmp/qbounce-thesis.txt

The first reports zero embedded files; the second prints only its column header,
with no URL annotations. Text search for repository/data links located no separate
numerical release. This does not exclude links encoded in figures or plain text
missed by extraction. The original source receipts remain unchanged.

In the [thesis](https://repositum.tuwien.at/handle/20.500.12708/228705),
Appendix F (printed pp.87-88) gives velocity windows, excitation settings,
algorithms, cycles and alignment methods, not per-scan counts and exposures.
Appendix H discusses multiparameter confidence contours. Consequently the
reported error bars cannot be assumed to be interchangeable one-parameter
Gaussian errors. We do not rescale them to manufacture a larger significance.

Three targeted searches checked qBounce/Lachaume repository and numerical-data
terms, plus arXiv 2301.08583 data sources. Relevant primary results inspected:

- [TU Wien group page](https://www.tuwien.at/phy/ati/neutronen-und-quantenphysik/mitarbeiter-innen/forschungsgruppen/qbounce): personnel page, no numerical release identified.
- [2025 conference metadata](https://repositum.tuwien.at/handle/20.500.12708/223708?mode=full): marks no full text; not a data deposit.
- [Bosina, Moriond 2025 slides](https://moriond.in2p3.fr/2025/Gravitation/transparencies/6-saturday/2-afternoon/02_bosina.pdf): plots and results summaries, with ongoing evaluations distinguished. No numerical scan package or calibration covariance located there. This slide deck is not a new independent measurement set.

Unverified third-party anomaly claims returned by search were not adopted as
experimental evidence. The previously retained ILL landing record explicitly
requires credentials for data downloads. No further attempt at that URL.

## Minimum Reopening Inputs

Require scan frequencies, actual mirror phase/amplitude, counts and exposure,
background/normalization treatment, run/cycle IDs, velocity-distribution inputs,
alignment/calibration records, and the likelihood or covariance conventions.
The point is not that every analysis must use raw counts: a validated reduced
likelihood with adequate nuisance information could also qualify.
First reproduce the same run's published standard-gravity fit, with known
corrections applied once. Only then compare a specified physical alternative.
Do not fit a universal gravity shift to selectively chosen summary numbers.

## Next Research Direction

Stop generic qBounce data searches, plot digitization and synthetic replacements.
No user credentials are requested for this closed lead. For the next batch,
return to explicit theoretical consistency questions rather than another
experimental archive hunt: inspect the neutron/entropic-gravity papers cited
by the collaboration and the existing local mediation/entanglement closures.
Determine whether they specify a genuinely distinct, falsifiable dynamical
assumption before proposing calculations. Do not assume entropic gravity is
correct or that a known classical-limit calculation would be a discovery.
The overall objective remains unachieved; other research actions remain possible.
