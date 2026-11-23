# MAGIC photon-survival sensitivity gate

Date: 2026-09-26. Previous turn: progress (verified event archive acquisition and
overlap audit). Current batch: actual event/GTI/response inspection and a scoped
sensitivity comparison. Not an empirical bound or discovery.

## Inspected sample

Prespecified `dark/single_offset` only, excluding alternative response versions
and moon samples. `scripts/magic_energy_gate.py` reads FITS in the verified ZIP
without extraction. Results: `data/derived/magic-energy-gate-v1/report.json`.

- 98 observations with distinct OBS_ID values; 927693 event candidates.
- Zero event times outside the provided GTIs.
- Maximum reconstructed candidate energy: 99.88650512695312 TeV.
- Effective-area true-energy grid and RAD_MAX reconstructed-energy grid both
  end at 100.00000762939453 TeV (stored float precision).
- Event candidates include hadronic background. No angular source selection,
  background subtraction, source-photon identification, or likelihood fit made.
- Grid endpoints are not a demonstration of calibrated precision or useful
  sensitivity throughout that range. Energy migration remains relevant.

For repeated OBS_ID5032065, both versions use the same UTC time reference,
MJDREFI52706, and common GTI start. Multi-offset has 6746 events and GTI stop
341548284.142852 s; single-offset has 7249 events and stop341548409.6874405 s.
The difference is present in the GTIs, not just the index. It is a real
selection/exposure difference; no explanation or release-error claim established.
The two versions must not be stacked as independent exposure.

## Reach calculation

For the photon-only superluminal dispersion model with standard electrons and
usual energy-momentum conservation, the leading threshold relations are

```
linear:    E_LV = E_gamma^3 / (4*m_e^2)
quadratic: E_LV = E_gamma^2 / (2*m_e)
```

These follow by equating the effective photon mass squared to 4*m_e^2 at a
symmetric pair threshold. They apply to this restricted model, not arbitrary
joint photon/electron modifications or an unspecified interaction theory.
Relevant pinned sources and equation inspection are recorded in
`photon_decay_source_gate_20260926.md`.

Using 100 TeV as an optimistic *reference energy*, not an identified photon,
and m_e=0.00051099895 GeV gives 9.57414e20 GeV (linear) and 9.78476e12 GeV
(quadratic). Relative to the published LHAASO 1.14 PeV cutoff limit in the
acquired experimental Table I, these nominal scales are smaller by factors
1481.544 and 129.96, respectively. This is a dimensional reach comparison, not
a confidence bound or rigorous information-theoretic ceiling. We have not
computed MAGIC's attainable cutoff limit or survival likelihood.

## Decision

Close a full MAGIC fit whose sole purpose would be a stronger photon-only
vacuum-decay threshold bound. The inspected sample offers no evidence of a
competitive high-energy reach; reproducing a weaker limit would not advance
the stated discovery objective. No need to install Gammapy for that purpose.

The archive is valid and reusable for a separately justified question or
calibration work. Do not label the data themselves a dead end or delete them
automatically; any later cleanup must retain the acquisition script, release
identity, checksum, license, audit reports and these reasons. A different
spectral feature test needs its own model, source/background identifiability,
power calculation and prior-art check, not a relabeling of this rejected fit.

All jobs terminal. Broad goal incomplete; no significant independently checked
physics finding. The next route must offer both usable data and a specific
observable with defensible sensitivity, rather than another generic archive.
