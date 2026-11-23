# Published low spin benchmark and next calculation

October 1, 2026. This batch advances the approved quantum-correction goal:
a published Hamiltonian calculation independently supports our gravitational
number channel. It does not establish a new theory, novelty, or an error in
another paper. The full finite OPE coefficient still needs an independent
amplitude-level challenge.

## Result

The [frozen protocol and derivation](holographic_lowspin_benchmark_argument_20261001.md)
adapt the gravity-only equations of
[Fardelli, Fitzpatrick and Li](https://doi.org/10.1007/JHEP08(2024)202)
to d=2 with regular center and fixed leading boundary metric. The source's
stated domain is d>2; the extension is ours and is checked against the d=2
equations directly. The photon sector is excluded, not continued.

```text
K_number = -8D^2(D-1)/(2D-1)
D=1.2: -1.6457142857142857
D=1.5: -4.5
D=2:   -10.666666666666667
D=2.5: -18.75
```

The published Gamma expression, direct source-stress integral and existing
radial number-channel computation agree without fitting. Five symbolic
identities check the Gamma reduction, two gravity equations, contraction
normalization and regular center. The source has h_tt=O(1), not zero at the
boundary; multiplying by y^2 gives the required vanishing relative metric
perturbation. Fixing boundary time removes the homogeneous 1/y^2 lapse mode.

The same-charge model omits the real-scalar annihilation channel. At D=3/2
the earlier local pair integral is zero, so this benchmark supports the
full local K=-9/2 only WITH that earlier input. At D=2 the pair contribution
is -8/15 and the models differ, as the negative control requires. No claim
of an independent pair-channel, finite OPE, full entropy or ultraviolet
completion benchmark is made. Floating quadratures are diagnostics, not
certified intervals.

## Independent review

Socrates independently inspected the primary sources, challenged the d=2
field equations, boundary constants and kappa^2=8piG conversion, and checked
the normalized two-particle factor and effective-action factor. No defect
was found. A subsequent implementation review ran all six initial tests and
the report replay successfully. This is agent review, not external peer review.

The reviewer identified test coverage gaps for Klein-Gordon normalization,
the Fock factor and explicit boundary limits. Two additional parent-written
tests now reconstruct those checks, including a deliberately disallowed
boundary-time mode. They postdate the independent review. The frozen
argument, script and report were not changed to hide or erase prior output.

## Literature route to the next discriminator

[Sleight and Taronna 1807.05941v5](https://arxiv.org/abs/1807.05941v5)
explicitly excludes finite-support spin contributions (footnote 7, printed
p. 3). The conserved-exchange result (3.14)-(3.15), p. 31, cannot alone
justify a physical spin-zero answer. Equations (2.6)-(2.8), p. 14, require
attention to colliding physical and spurious poles; footnote 23 flags
off-shell contact terms. Decision: NO-GO for merely inserting spin zero
into the analytic-in-spin formula.

[The Unique Polyakov Blocks, 1912.07998v2](https://arxiv.org/abs/1912.07998v2)
provides the relevant corrections: for spin-two exchange retain (3.34)-(3.35),
the spin-zero endpoint term (3.39), and nonanalytic pieces (3.42)-(3.43),
printed pp. 19-21. OPE finite parts require (3.9)-(3.12), p. 13. The cyclic
Regge prescription (1.16), identical-field assembly (1.20), and Appendix C
fix or classify contact freedom, but do not identify a canonical minimal
AdS3 action. The check after (3.43) is in d=4 and allows a phi^4 difference.
Decision: GO for a regulated amplitude comparison, not an immediate quoted
AdS3 benchmark.

These are bounded source conclusions, not a comprehensive literature review
or proof that the remaining question is community-open. Parent checked the
archived relevant passages after the independent source review.

## Next bounded batch

1. Construct the conserved spin-two cyclic Polyakov amplitude in a regulated
   d-to-2 limit, with Ward normalization and all identical-field pairings.
   Keep physical/spurious collision residues and endpoint contributions.
2. Derive its lowest-scalar K and finite a1 without borrowing the local full
   exchange answer. Freeze the contact-independent comparison
   I=a1-(5-8log(2))K before numerical evaluation.
3. Compare against the existing exact local invariant certificate and formal
   VMFT target. Agreement tests the amplitude beyond one fitted energy;
   disagreement triggers a normalization/limit/contact audit, not a discovery.
4. Only then match the remaining constant Mellin contact to the canonical
   action. Do not identify a Regge prescription with minimal coupling by name.
5. Consolidate the local review packet and reassess prior art. Keep the
   community-open qualification partial unless positive evidence resolves it.

This extends the existing approved verification sequence, not a new goal or
a promise of a final theory. Stop this branch if the regulated prescription
cannot be defined unambiguously; retain that result and do not replace it
with fitted low-spin data. No external submission, spending or deletion.

## Reproduction and provenance

```sh
python3 -B scripts/holographic_lowspin_sources.py
python3 -B scripts/holographic_polyakov_sources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_lowspin_benchmark.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_lowspin_benchmark.py' -v
```

Report: `data/derived/holographic-lowspin-benchmark-v1/report.json`
SHA256: `decac35593189c8fa68faae83f0572aed3df1d42446a86df9c80a85ef63097f3`.
The exclusive-create report records the argument, implementation, source and
old radial report hashes. Baseline action and previous reports are unchanged.

Archived source PDFs and independent text checksums have receipt files:

- JHEP08-2024-202, 4,895,723 bytes, PDF SHA256
  `f53dc0d068db12622da4774f1a85d96c11d52a02f6911fe3851dc93f47951b66`.
- 1912.07998v2, 610,022 bytes, PDF SHA256
  `8b0cd9d836cc4357dcf86629cdab6427d26b3d0a5f999fd02c65e536a8afa95c`.
- 1807.05941v5, 1,375,257 bytes, PDF SHA256
  `a4c3a9a32a0de5895c4687bc9f3beb1d2361edd8de3cbf2122f03f5f844c52d4`.

Acquisition/inspection failures retained here: guessed nonexistent local
argument/test paths failed before `rg --files` resolved their real locations;
web PDF screenshots returned cache misses, so the archived PDF page was
rendered locally with pdftoppm and visually inspected. Prior arXiv HTML
version probes failed; the journal PDF and pinned Polyakov PDFs succeeded.
No report or mathematical test failure was suppressed. Source archives use
the existing 8 MiB cap, exclusive files and receipt validation.

Verification completed: 220 holographic tests passed in the full run (which
loaded the initial six new tests), all eight final focused tests passed,
67 entropy tests passed and 10 citation tests passed. This is 299 distinct
passing tests: the focused rerun adds two, not eight, to the full-run count.
Standalone report replay passed. Source receipt validation passed. The
reviewer is closed and all command sessions are terminal.
