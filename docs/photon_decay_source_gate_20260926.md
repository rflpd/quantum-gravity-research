# Photon survival: source and reproducibility gate

Date: 2026-09-26. Status: new route qualification, not a new bound or discovery.
Search of all local docs for photon decay/photon-decay/LHAASO found no prior
route before this batch. Previous batch was progress: it completed the timing
invariance record and ruled out detector refinement as an identifying input.

## Why this route

An observed photon need not have a known emission time to test whether a
proposed theory permits it to survive. This avoids the particular timing
degeneracy. It does not avoid assumptions about interactions, decay rates,
energy reconstruction, or the particle theory. A kinematically permitted decay
is not by itself a measured decay probability. No global claim that this is
the best quantum-gravity test is warranted.

## Acquired primary sources

Acquisition used `scripts/holometer_source_fetch.py` with explicit source maps:
45-second timeout, 8 MB cap per source, PDF signature validation, immutable raw
directories, and SHA256 receipts. All three requests completed successfully.

- `data/raw/photon-decay-source-v1/theory.html`: arXiv:2308.02021v2,
  286488 bytes, SHA256
  `bac1cf4054128946ba9f092b01f367209ef16c5a5cb15dc7691c76b3976e0908`.
- Same directory `theory.pdf`: 572981 bytes, SHA256
  `00c5eaf83d60fe1cdd1a5f6b3a2f8304520bba7277221a421e473953bc2ff197`.
- `data/raw/lhaaso-decay-experiment-v1/experiment.pdf`: 183059 bytes, SHA256
  `9c510da064e40a09eebf79f00bb81e2ec68d58445d1778d253998dabf4b20598`.
  The requested URL was unversioned arXiv:2106.12350. The acquired PDF header
  and arXiv submission history identify **v2, 10 January 2026**. Future retrieval
  should specify https://arxiv.org/pdf/2106.12350v2 and verify the hash.
  Do not silently identify this revision with the 2022 journal text.

## Evidence and scope

[He and Ma, arXiv:2308.02021v2](https://arxiv.org/html/2308.02021v2)
already analyze joint photon/electron dispersion modifications. The 1.42 PeV
photon is detected; the 2.3 PeV electron is inferred using a Crab emission model,
not directly observed. Their photon-only limit assumes zero electron
modification. Their Eq. (6) determines the decay threshold by maximizing over
the outgoing momentum fraction, not invariably splitting momentum equally.
PDF page 3, Eqs. (4)-(10), was visually inspected using pdftoppm/view_image.
These are established results, not a new conceptual approach.

[LHAASO, arXiv:2106.12350v2](https://arxiv.org/abs/2106.12350v2)
uses a binned Poisson likelihood with background and a response-folded source
spectrum. Spectral parameters are profiled as the cutoff changes. Table I gives
summary cutoff limits, not the per-bin likelihood inputs. The collaboration
reports no LIV signature. The APS abstract is accessible but its full-text/
supplement links request authorization; no bypass attempted. No measured
count table, background array, or response matrix was acquired in this batch.

## Decision

This is a plausible non-timing test but is not yet qualified for our own
empirical inference. Do not convert a nominal highest-photon energy into a new
95% confidence bound, combine an inferred electron energy as an independent
measurement, or use a summarized cutoff as a complete likelihood. Do not call
compatibility with a string-inspired model evidence favoring it over ordinary
Lorentz invariance.

The next bounded action is to locate a public numerical release for an existing
photon-survival analysis, potentially another observatory if LHAASO provides
only summary products. Require counts/background, energy response, exposure,
and energy-scale systematics or an explicitly reusable likelihood. Before a
joint-sector reinterpretation, specify a consistent interaction model including
helicity and electron/positron assumptions; dispersion alone does not establish
all decay rates. A replay is useful only as validation for a distinct justified
test, not as a discovery target in itself.

No sampler, parameter scan, external contact, or new physics claim. Broad goal
remains incomplete; all acquisition jobs are terminal.
