# Author release and template conventions

Date: 2026-09-26. Previous turn: progress (fixed-spin plunge controls).
This batch acquired and statically inspected the published release. No author
script executed, no environment installed, and no detector data restored.

## Acquisition

`scripts/direct_wave_release_acquire.py` uses the previously pinned Zenodo
record20017347. Download in `data/raw/direct-wave-author-release-v1/`:
GW250114_horizon_signatures.zip,53049832 bytes.
Publisher MD5 4874fef35088209c9fa4073f15a27a78 matched;
SHA256 752eb33b21ee1a332ad7282eb5ddee695d6cc1ec2859120c779e17fbfcd7c862.
All member CRCs passed. Receipts retain UTC,URL,metadata hash and member sizes.
60MB download cap,300MB aggregate uncompressed cap; no extraction.

Read README,DW_utils.py,pixi.toml,fig_3_10_11/modes.py and relevant sections
of fig_2_6/DW_fitting_and_SNR.py directly from ZIP. The archive includes an
embedded git directory and tool settings, neither applied to our workspace.
README confirms qnm_filter commit55f14436d4ea510b71754b95da9701009e8a1c12.
DW_utils.gwosc_setup would download strain/posterior files if executed.
The released environment uses Python3.11 and scipy<1.15, unlike our isolated
runtime. Code review is not an exact-environment reproduction.

## Template and filter conventions

`modes.py` reads phase.mat (screened),phase_noscreening.mat,omegaG.mat and
time.dat from fig_3_10_11. A Mathematica generate_DW_waveforms.nb is included.
It converts analytic time to total-mass units by multiplying byMf/Mtotal,
filters the surrogate22 mode with only220/221/222 primary poles, and fits
a time shift with Nelder-Mead plus an analytic complex amplitude least square.
The displayed filtered time is (raw_time+tshift)/mf, with

    tshift = sum[-2 Im(omega_n)/abs(omega_n)^2] * mf

when poles are expressed in remnant units. The fit starts at -7*mf-tshift
in raw filter time. The upper raw fit boundary is15, not automatically20Mf.
The raw waveform phase is also rotated by a constant pole-dependent angle;
the complex fitted amplitude can absorb that constant phase.

The source template is fitted directly to the filtered mode, not automatically
passed through the same rational filter again. The detector fit similarly
conditions its analytic injection and fits complex amplitude/time shift to
filtered detector data. It uses a doubled filter-time correction for its
real-strain primary/mirror convention. No assessment of its statistical
validity is implied by this static inventory.

## Correction to previous applicability note

Our prior raw-time-only comparison against the paper's displayed[-7,20]
window was incomplete: it omitted the filter-time correction. Reusing frozen
pole lists from direct-wave-pair-boundary-v1, the above formula in native
units gives shifts16.336637(0305 ten poles),11.599232(0178 ten poles);
the respective first-three-pole shifts are3.851972 and1.420532.
For0178 the diagnostic raw[-20,-10) would thus map approximately to
[-9.47,1.80) remnant units using the ten-pole correction, before resolving
the different peak convention. This is not an exact physical delay correction
for every frequency or a validated equivalence to the event analysis.

Therefore do not retain the categorical claim that this diagnostic is wholly
earlier than the published model's range based on raw times alone. Its
non-equivalence still follows from different filtering,spin,peak convention,
and estimator. No27% result establishes a violation of the full model or GR.
The time-shift expression is a filter group-delay convention, not permission
to optimize windows for disagreement or to apply the same shift twice.

## Next

Load only the four cached model arrays from ZIP with structured parsers,
without executing the notebook. Check dimensions,time ordering,complex sign,
and the relation between phase and omegaG. Compare our independent plunge
against those arrays with only an explicit time origin and complex amplitude.
Inspect Mathematica source as needed to settle any derivative/time mismatch.
Do not fit the NR pair until this template check passes. All jobs terminal;
no discovery; broad goal incomplete.
