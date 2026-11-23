# Mediation Prior Art And Apparatus: Results And Decision

Date: 2026-09-17. Status: **ALL THREE APPROVED AUDIT STEPS COMPLETE**.
Classification: **KNOWN-METHOD COROLLARY; NO DEMONSTRATED NOVEL CONTRIBUTION**.
Decision: **STOP expanding the transfer-bound branch as a discovery search**.
Retain its verified calculation and controls as a benchmark. No gravity
measurement, new physical theory or error in a published paper was established.

**2026-09-18 follow-up:** the four proposed phase/noise tasks below were approved
and are now complete. Read [the apparatus audit](mediation_phase_budget_results_20260918.md).
It identified missing matched calibrations, not a nontrivial empirical bound.
The earlier proposal/status below is retained as a historical record.

This report supersedes the earlier "novelty unresolved" assessment in the
[calibration results](quantum_mediation_calibration_results_20260917.md).
The [execution contract](mediation_prior_art_contract_20260917.md), acquisition
manifest and original derivation remain frozen. This audit added no science
scan, observational fit or extra parameter family.

## 1. Exact Prior-Art Mapping

The decisive source is [van Velsen (2005)](https://arxiv.org/abs/quant-ph/0503204v1),
Eqs. (4), (11)-(14), (23)-(30), especially Eq. (27), PDF page 3. Its lossless
four-mode scattering matrix and opposite-polarization inputs give our same
two-boson model after a basis relabelling. Setting temporal indistinguishability
to unity recovers our **general concurrence expression**, not just a similar
special-case curve. Partial temporal distinguishability is already included
in that paper, so adding it is not by itself a new direction.

Our variable dictionary and reduction are:

```text
x = U e_A0 = (a,c),  y = U e_B0 = (b,d)
l = ||c||^2,  r = ||b||^2,  z = a^dagger b = -c^dagger d,  s = |z|^2
u = (1-l)r,  v = l(1-r),  D = (1-l)(1-r) + lr

van Velsen's X = [a b], up to input/output basis labels
G = X^dagger X = [[1-l,z],[z*,r]]
det G = u-s,  det(I-G) = v-s
tr G - 2 per G = D-2s = p_success

Eq. (27), |alpha| = 1:
C = 2 sqrt((u-s)(v-s)) / (D-2s)
```

For clarity, `per` is the permanent; `C` is concurrence, not calibration or
confidence. Orthogonality and normalization of the two input columns enforce
the shared Gram-matrix constraints. Conditional quantities require `p>0`.

The Bell-overlap step needs no new theorem. With normalized Schmidt
coefficients q1,q2, the largest overlap with any maximally entangled state is
`(q1+q2)^2/2 = (1+C)/2`; a fixed Bell projector cannot exceed that value.
The algebra in our [frozen derivation](quantum_mediation_calibration_derivation_20260917.md)
bounds the above C by its s=0 value. Hence

```text
F <= 1/2 + sqrt(lr(1-l)(1-r)) / D,  D>0.
```

The exact last inequality has **not** been located printed verbatim in this
reading set. Our assessment is that it is an elementary corollary of the
known parent expression, not that the 2005 paper used our calibration wording.
No substantive novelty or new experimental utility has been demonstrated.
The exact-bound endpoint D=0 has no successful event in this model.

[Lo Franco and Compagno (2018)](https://arxiv.org/abs/1712.00706v2), Eqs. (5),
(6), (8) and the concurrence following Eq. (6), also supply the attaining
spatial-overlap family and its success probability. Distinguish their complex
amplitudes L,R,L',R' from our probability variables l,r:

```text
|L|^2=1-l, |R|^2=l, |L'|^2=r, |R'|^2=1-r
P_success = |LR'|^2 + |L'R|^2 = D
C = 2|LR'L'R| / P_success = 2sqrt(lr(1-l)(1-r))/D
```

A local basis flip and aligned relative phase give our saturating Phi+
overlap. This is a known conditional resource, not deterministic generation.
[Wiseman and Vaccaro (2003)](https://arxiv.org/abs/quant-ph/0210002v2), Eqs.
(12)-(13), explicitly distinguish local-number-sector entanglement from its
probability-weighted operational yield under number superselection. Our
successful-subensemble F must not be reported as that unconditional resource.

## 2. Apparatus And Observable Audit

| Source and inspected location | What it actually supplies | Consequence for this project |
| --- | --- | --- |
| [Barros et al., 2019 preprint / 2020 journal](https://arxiv.org/abs/1912.04208v1), main theory/experiment, Eqs. (5)-(9), Figs. 2-4, supplement | Real two-photon spatial-overlap/delay experiment with polarization measurements and coincidence postselection | A relevant quantum-optics analogue already exists. Not a gravity experiment or a blind test of our transfer ceiling. |
| [Di Pietra et al. (2024)](https://arxiv.org/abs/2410.19601v1), locality conditions, setup and witness discussion, PDF pp. 3-6 | Nanodiamond BMV design and path/spin readout model; stresses competing non-gravitational interactions | Proposed apparatus, not a recorded gravity-entanglement measurement. Its witness is not our fixed Bell projector. |
| [Vicentini et al., v3 revised 3 September 2026](https://arxiv.org/abs/2405.21029v3), Eqs. (1)-(4), Secs. III-IV, Eq. (19), Fig. 8 | Table-top nanodiamond proposal, magnetic control model, shielding/calibration requirements and sensitivity forecasts | Magnetic/electric dipole and Casimir-Polder forces are material competing channels. A shield adds force/noise calibration requirements. |
| [Rizaldy et al., submitted 9 September 2026](https://arxiv.org/abs/2609.10697v1), Sec. II, Eqs. (13)-(16), Appendix B (B8)-(B10), Sec. III | Theoretical PPT-witness/decoherence analysis assuming gravity-only inter-probe interaction | Useful current baseline, not empirical verification of that assumption. PPT-spectrum invariance under local phases is not invariance of a fixed Bell overlap. |

The Barros preprint uses an unnormalized postselected operator in Eq. (8).
Its subsequent concurrence convention would need a separate normalization
check before numerical reuse; this audit does **not** use its Eq. (9) as a
quantitative benchmark or claim a consequential error. The clean exact
mapping above instead uses van Velsen and Lo Franco-Compagno.

Our model-applicability conclusions, rather than claims made by the sources:

| Required assumption | Photonic analogue | Nanodiamond gravity proposals |
| --- | --- | --- |
| Two identical bosons, two orthogonal local modes each | Plausible idealization of the selected photon modes | Not established by describing each composite probe as a qubit |
| Closed, lossless four-mode quadratic propagation | Laboratory loss, extra modes and distinguishability need calibration | Continuous motion, spin, environment and direct two-probe interactions are not this restricted channel |
| Same-setting single-particle transfer measurements | In principle experimentally accessible; full matched record not acquired here | No matching record identified in the audited papers |
| Identical state preparation and fixed witness basis | Requires calibrated optics/readout and selection model | Proposed path/spin or PPT witness must be explicitly mapped, not renamed F |
| All relevant non-gravitational entangling channels excluded | Not needed for an optics demonstration | Transfer alone cannot exclude direct interaction phases |

In particular, a bosonic ladder operator for a nanodiamond's **motional
oscillator** is not an operator transferring that diamond between the two
subsystems. Similar notation does not supply the missing model equivalence.
Design distances, masses, coherence times and forecast witness values are not
measured calibration intervals, and values from different geometries cannot
be combined as if they describe one completed experiment.

**Data outcome:** no public, same-setting calibration dataset sufficient for
this bound was identified in the selected PDFs/abstract records. The photon
paper contains experimental plots, but we acquired neither raw coincidence
records nor an independently specified selection/uncertainty model. This is
a bounded reading-set result, not proof that no relevant data exists anywhere.
No figure digitization, dataset fit, author contact or raw-data acquisition
was performed. No nanodiamond forecast was promoted to an observation.

## 3. Decision And Next Question

**STOP** adding transfer-bound cases for novelty. Preserve the 269-case
benchmark, independent artifact verification and two-body limitation control.
Neither more CPU threads nor a larger scan changes the known parent formula.
Do not report the reclassification as falsifying our restricted calculation.

The consequential unresolved experimental issue is **non-gravitational
entangling phase plus noise**, not simply population transfer. The existing
zero-transfer controlled-phase control already demonstrates why the latter
does not constrain all direct interactions. This is a known limitation, not
our discovery about gravity.

Proposed next bounded task, **not executed or separately approved here**:

1. Choose one published apparatus geometry and its actual measured witness;
   retain measured component properties separately from design assumptions.
2. Audit existing electromagnetic/shield/decoherence phase budgets and any
   public calibration records before proposing new equations or simulations.
3. Ask whether those independent intervals give a nontrivial maximum
   false-positive witness for that apparatus. Fix the uncertainty convention
   and nuisance model before looking at putative signals.
4. Continue only if there is either a demonstrable gap from the closest
   published result or a useful reanalysis of public measurements. Otherwise
   record missing measurements or stop; do not relabel another reproduction
   as progress toward a final theory.

This proposal requires a new bounded contract before acquisition or science.
The wider quantum-gravity discovery programme remains open. No arbitrary
bridge formula, string assumption or new astronomical target follows from
this audit.

## Provenance And Verification

Frozen manifest: `config/discovery_mediation_prior_art_v1.json`, SHA256
`92b75e3a8fa65be6276cfb73f01e192959d22167d4a5fe5bd198b98f730fbcd5`.
Frozen execution contract SHA256:
`5b984bfe82f94fe1e6bcc75b03e7b7adc2d513425ba798efdd92f85ccc2ca438`.

All seven pinned PDFs and adjacent receipt JSON files are in
`data/raw/physics-bridge-references/mediation-prior-art-v1/`.
Exact per-source URLs, retrieval times, sizes and SHA256 hashes:

- Acquisition: `data/derived/mediation-prior-art-v1/sources_20260917T212246731969Z.json`.
- Offline verification: `data/derived/mediation-prior-art-v1/sources_20260917T212945372127Z.json`.

PDF payloads total **11,635,105 bytes**, receipts **2,664 bytes**; retained
source total **11,637,769 bytes / 16,000,000 allowance**. Updated cumulative
counted acquisition: **2,144,673,607 bytes**. This is acquisition accounting,
not total workspace size; logs, notes and local checkpoint copies are separate.
Seven serial transfers/verification took **10.177139 s**; no failed download,
corrupt resume, budget reallocation or threshold change occurred. No science
run consumed or restarted the completed batch's numerical budget.

`scripts/audit_mediation_prior_art.py` reuses the unchanged source/hash/budget
helpers, validates modern and legacy arXiv IDs, and defaults to offline
verification. Four new guard tests passed, followed by **all 156 main tests**
in 0.873 s. Separate ringdown-environment/native suites were not rerun.
Logs: `data/verification/discovery_prior_art_*20260917.log`.

The original calibration configuration, derivation, science script, parent
protocol, validation register and source helpers retain their pinned hashes.
Local SHA256 receipts establish byte identity, not publisher attestation,
independent scientific review or truth. Tests establish implementation checks,
not experimental evidence. No paid work, deletion, holdout access or MCMC.

Reading limitations: this was a targeted equation/assumption audit, not an
exhaustive systematic review or replication of every paper. Online full-text
cross-checks were the same van Velsen PDF, Lo Franco-Compagno v2 HTML and
Vicentini v3 PDF; no additional scientific payload entered the retained set.
arXiv HTML conversion dates are not submission/revision dates. Vicentini's
PDF internal date is 4 September; the version history records 3 September.
`pdftotext` emitted font-type warnings for Vicentini and Rizaldy. Local rendered
pages of van Velsen p. 3 and Vicentini p. 8 were visually checked; temporary
PNGs in `/tmp` are reproducible views, not retained scientific inputs. Browser
PDF screenshots were unavailable; the local renderer supplied that check.

Offline restart commands, not instructions to resume science:

```bash
.venv/bin/python scripts/audit_mediation_prior_art.py
.venv/bin/python -m unittest discover -s tests -v
```

To recover missing source payloads only, add `--fetch-sources` to the audit
command; verified cached files are not silently replaced. The checkpoint
script includes this reading set and ledgers. Use the latest
`data/verification/research_checkpoint_*.tar.gz` with its SHA256 sidecar;
it is a local snapshot, not an off-machine or public archive.
