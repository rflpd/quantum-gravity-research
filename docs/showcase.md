# Showcase

These are the current outputs worth opening first. They are not discovery
claims; they are the clearest visual and tabular evidence trails in the local
workspace.

## Best Local JWST Candidate

MSA 10025 is still the strongest local JWST-only pressure point.

```text
z_spec: 7.882
current interpretation: high-priority early-universe emission-line source,
not a confirmed black hole
```

Open:

```text
data/derived/top_candidate_image_cutouts/msa_010025_rgb_f444w_f356w_f277w.png
data/derived/top_candidate_spectrum_plots/msa_010025_z_7.8820.png
data/derived/candidate_line_complex_fits/msa_010025_hbeta_oiii_complex_fit.png
data/derived/light_wave_structure/msa_010025_light_wave_structure.png
data/derived/two_epoch_light_changes/msa_010025_two_epoch_flux.png
```

## External Black-Hole Candidate Anchor

UHZ1 remains the strongest externally anchored high-redshift black-hole
candidate lane.

```text
z: 10.073
current local result: JWST source detected; weak local Chandra quick-look
excess; not a formal local X-ray reproduction
```

Open:

```text
data/derived/uhz1_cutouts_1p5arcsec/uhz1_rgb_f444w_f356w_f277w.png
data/derived/uhz1_chandra_offset_scan/full_0p5_7kev_offset_snr.png
data/derived/uhz1_chandra_offset_scan/hard_2_7kev_offset_snr.png
data/index/uhz1_chandra_local_control_summary.csv
```

## Best Comparison Object

MSA 110003 is useful because it is a strong, lower-redshift line source with a
possible but not robust two-epoch change.

```text
z_spec: 5.663
current interpretation: line-dominated feedback/comparison object
```

Open:

```text
data/derived/top_candidate_image_cutouts/msa_110003_rgb_f444w_f356w_f277w.png
data/derived/top_candidate_spectrum_plots/msa_110003_z_5.6630.png
data/derived/candidate_line_complex_fits/msa_110003_hbeta_oiii_complex_fit.png
data/derived/variability_validation/msa_110003_variability_sensitivity.png
```

## JADES Frontier Controls

The new JADES catalog join is one of the most important results because it
turns blind spectral peaks into catalog-redshift objects.

Open:

```text
data/index/jades_spectra_catalog_context.csv
data/index/jades_spectra_photometry_context.csv
data/index/jades_frontier_xray_crossmatch_r3arcsec.csv
data/derived/jades_photometry_context/jades_specz_vs_photoz.png
data/derived/jades_photometry_context/jades_color_vs_line_strength.png
```

Top high-redshift/high-ionization rows:

```text
goods-n-mediumhst-00003991  z=10.606  Ne3_3869 SNR~19.28
goods-n-mediumhst-00001899  z=8.279   O3_5007 SNR~70.84
goods-n-mediumhst-00001129  z=7.087   O3_5007 SNR~63.63
```

Open matching spectra:

```text
data/derived/jades_spectra_pilot_scan/hlsp_jades_jwst_nirspec_goods-n-mediumhst-00003991_clear-prism_v1.0_x1d_EXTRACT1D.png
data/derived/jades_spectra_pilot_scan/hlsp_jades_jwst_nirspec_goods-n-mediumhst-00001899_clear-prism_v1.0_x1d_EXTRACT1D.png
data/derived/jades_spectra_pilot_scan/hlsp_jades_jwst_nirspec_goods-n-mediumhst-00001129_clear-prism_v1.0_x1d_EXTRACT1D.png
```

Note: strict 3 arcsec HEASARC crossmatch found zero X-ray catalog matches for
the top JADES frontier rows. Loose 10 arcsec neighbors exist but should not be
treated as counterpart detections.

## JADES Photometric Hunt

The GOODS-N photometric catalog is now ranked for future target pulls.

Open:

```text
data/index/jades_photometric_frontier_candidates.csv
data/derived/jades_photometric_frontier/jades_photoz_redblue_rank.png
```

The first strict X-ray proximity lead, JADES NIRCam `1175619`, was followed up
with local imaging and downgraded as an X-ray counterpart because the X-ray
catalog positions sit on/near a brighter neighboring source, not on the
photometric high-z target.

Open:

```text
docs/jades_1175619_candidate_note.md
data/derived/jades_1175619_cutouts/jades_1175619_rgb_f444w_f356w_f277w_xray_overlay.png
data/index/jades_1175619_nircam_photometry.csv
```

The strongest newly promoted local-tile control is JADES NIRCam `1074111`
/ NIRSpec `74111`: clean image detection, JADES spectroscopic redshift
`z=8.60253`, no strict X-ray match, and no strong local spectral residual in
the quick scan.

Open:

```text
docs/jades_1074111_followup_note.md
data/derived/jades_image_sanity_checks/jades_1074111_rgb_sanity.png
data/index/jades_1074111_spectrum_scan.csv
data/derived/jades_1074111_spectrum_scan/hlsp_jades_jwst_nirspec_goods-n-mediumjwst-00074111_clear-prism_v1.0_x1d_EXTRACT1D.png
```

## Outside-Field WIDE Controls

WIDE gives the project a second outside-field line-emitter control set.

Open:

```text
data/index/wide_spectra_pilot_unique_targets.csv
data/derived/wide_spectra_pilot_scan/hlsp_wide_jwst_nirspec_aegis-2017003839_clear-prism_v1.0_3nod-spec1d_EXTRACT5PIX1D.png
data/derived/wide_spectra_pilot_scan/hlsp_wide_jwst_nirspec_aegis-2017004369_clear-prism_v1.0_3nod-spec1d_EXTRACT5PIX1D.png
data/derived/wide_spectra_pilot_scan/hlsp_wide_jwst_nirspec_aegis-2017000687_clear-prism_v1.0_3nod-spec1d_EXTRACT5PIX1D.png
```

## Model/Evidence Summary

Open:

```text
data/derived/black_hole_tension_scores/tension_vs_redshift.png
data/derived/candidate_physical_state_fits/top_candidate_physical_state_scores.png
data/derived/candidate_physical_state_fits/accretion_vs_dust_dual_fit.png
data/derived/phase_cycle_features/phase_pc1_pc2_tension.png
data/derived/phase_cycle_features/tension_redshift_curl_proxy.png
data/index/theory_pressure_targets.csv
data/derived/theory_pressure/theory_pressure_top_targets.png
data/derived/theory_pressure/theory_pressure_phase_plane.png
```

Current read:

```text
MSA 10025: strongest local JWST-only tension point
UHZ1: strongest external black-hole-candidate anchor
JADES-GN 3991 / z~10.6 lane: known frontier high-z/high-ionization control
Theory-pressure ranking: keeps the GR/QM/black-hole/end-goal compass explicit
```
