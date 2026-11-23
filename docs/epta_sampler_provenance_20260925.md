# EPTA Sampler Provenance Gate

Previous turn made progress through fixed chain diagnostics. This batch traced
the specific NG15 swap bug and inspected the EPTA-linked dependency sources.
The outcome is an unresolved per-run provenance requirement, not an allegation
that EPTA's published inference is wrong.

## Verified History

In upstream PTMCMCSampler, commit
`862ca79c349b670cf5bc160e17f255d0612f4e86` (author date2022-08-22,
"synchronous swaps!") adds the in-place assignments
`p0s[j] = p0s[swap_map[j]]` and analogous likelihood assignment. The preceding
implementation in that diff is different. Commit
`58e85522787cab8930572b4483ea85db8eb1d650` (2025-10-20) replaces those writes
with separate destination arrays; [PR58](https://github.com/nanograv/PTMCMCSampler/pull/58)
was merged2025-10-21. This is the already-known bug, not our discovery.

The introduction predates the2023 EPTA release, so release date alone cannot
exclude exposure. Conversely, a commit author date does not establish which
package release was installed, whether this branch was used, or whether a
given run used more than one temperature. No empirical bias magnitude for EPTA
has been derived. Do not conflate this swap overwrite with other asynchronous
tempering issues or assume all prior PTA results are affected.

## EPTA-Linked Software

Inspected [enterprise_extensions](https://gitlab.in2p3.fr/epta/enterprise_extensions)
at commit `1e80ab986a3a7492c13457e6182c8cf5823a16fa`, dated2024-10-10.
Requirements and setup list `ptmcmcsampler` without a version constraint.
This2024 source is not established as the2023 production revision.
`sampler.save_runtime_info` writes `runtime_info.txt`, including sampler version,
and separate `priors.txt`. Our downloaded TAR contains only chain_1.txt and
pars.txt (plus a directory), not these runtime/priors files.

`model_utils.PostProcessing` has a default25% burn fraction; this generic
helper does not establish it was used for the released chain. Do not turn its
default into an inferred archive preprocessing instruction.

## Durable Evidence

`data/raw/pta-sampler-history-v1/` holds introduction/fix diffs and four pinned
EPTA source files; SHA256 receipts cover all six payloads. No upstream source
was installed or executed. `scripts/pta_sampler_history_snapshot.py` records
the exact git commands. Its temporary clone prerequisites can be recreated:

```bash
git clone --filter=blob:none https://github.com/nanograv/PTMCMCSampler.git /tmp/pta-sampler-history-audit
git clone --depth 1 https://gitlab.in2p3.fr/epta/enterprise_extensions.git /tmp/epta-extensions-audit
```

The inspected commits must remain obtainable to recreate the snapshot; retained
payloads do not depend on keeping these temporary clones. Output directory is
single-use to protect evidence. No new numerical fit or toy bug demonstration.

## Decision And Next Work

Keep the EPTA chain as a descriptive reference, but stop escalating it into a
verified discovery likelihood. Reopen qualification with the chain's runtime
version/commit, temperature configuration, burn-in/thinning instructions and
mapping to its independent-pipeline cross-check. Do not silently repair samples
or presume a rerun is required without establishing exposure.

The NG15 corrected-grid calculations remain conditional and their apparent
spectral anomaly was already weakened by spatial-nuisance sensitivity. Neither
PTA route currently supplies a robust new-physics anomaly. Preserve these
negative findings, not more selected-bin scans.

Next research batch should review the existing local route inventory and choose
a measurement with a complete published likelihood or a documented independent
numerical cross-check before adding new model freedom. This closes the current
EPTA provenance search, not the overarching research goal. No significant,
independently checked discovery has been established.
