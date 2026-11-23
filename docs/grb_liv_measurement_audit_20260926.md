# GRB energy-column and publication audit

## New evidence

Acquired original published Liu2022 paper, DOI10.3847/1538-4357/ac81b9,
from https://inspirehep.net/files/26dab017715aaa7bd603c2a25d57486a.
1663703bytes, SHA256 e67b4bdf9212eca0071418ba03df9e119735593e1969771cd70ddd0e4f84036c.
Receipts: `data/raw/grb-liv-measurement-source-v1/receipts.json`.

The direct IOP2026 PDF request returned a validation HTML page; it was rejected
as not a PDF, with no challenge bypass or retry. INSPIRE's DOI-indexed metadata
identified an independently hosted IOP-sourced published document:
https://inspirehep.net/files/4d4ef7d2d19a8f3c4c621eab741aa50d.
4485697bytes, SHA256 c42e9997cd58ffee45bcd75575f48483fb87db4687416efb0d21e9ab0e85798c.
Saved as `data/raw/grb-liv-published-v1/du2026.pdf` with adjacent receipts.
Metadata retained in the measurement-source directory. Acquisition uses the
existing bounded `holometer_source_fetch.main(out,sources)` helper.

## Energy semantics

Liu2022 section2 pp2-3 describes energy-banded light curves and the midpoint
of energy boundaries as the plotted energy. Burst-specific time/energy binning
was chosen by trials meeting signal-to-noise requirements. It selects32bursts
with lag transitions from135long bursts with redshift, not a random sample.

All596adjacent pairs in the released32tables satisfy EXACTLY in parsed binary64

    (E[i+1]-Eerr[i+1]) - (E[i]+Eerr[i]) = 0.

Thus the two columns reconstruct contiguous interval endpoints. Combined with
the paper's midpoint definition this strongly supports interpretation as band
centers and half-widths. It does not independently establish detector energy
resolution, a Gaussian random energy error, an error on the mean energy, or
the within-band photon energy distribution. No such calibration was acquired.
The author README calls the values1sigma errors; preserve that stated label
and the interpretive tension rather than silently replacing their schema.

Reproduction of the adjacency count: load each32text table with np.loadtxt;
form the expression above for all consecutive rows; concatenate; np.unique
returns value0.0 with count596. There are628total rows.

## Published-version check

Du2026 published PDF p3 Eq8 and the following paragraph were rendered and
visually inspected. The paragraph explicitly uses only d(tau_LIV)/dE times
sigma_E for the spline case, while the parametric case uses the derivative
of intrinsic plus propagation lag. This matches the code being tested.
The PDF issue header says February10; online publication metadata says
February3. These are not interpreted as discrepant scientific versions.

The fixed-grid mean degeneracy/variance dependence is therefore relevant to
the published prescription, not just a stale demo. It remains a local
implementation and identifiability audit, not externally confirmed criticism.

## Decision

Do not claim a physical LIV bound from this spline route without a generative
justification for the variance prescription and the meaning of sigma_E.
Do not treat interval width/sqrt(3) as a ready repair: that would assume a
uniform latent-energy distribution and would still leave source/propagation
nonidentifiability. A lag of band-integrated light curves is not automatically
a noisy point evaluation of a lag-energy curve.

Unsent note: `grb_liv_unsent_reproducibility_note_20260926.md`.
Next substantive question: what independently justified source restriction or
external observable could break the delay/emission degeneracy? More sampling
of the same flexible spline is not that information. Keep dataset and tests;
do not restart closed routes. All jobs terminal, goal active, no discovery.
