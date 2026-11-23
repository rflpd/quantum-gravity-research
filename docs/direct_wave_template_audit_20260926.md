# Cached template consistency audit

Date: 2026-09-26. Previous turn: progress (verified author release).
This batch checks author arrays without running imported code or notebooks.

`scripts/direct_wave_template_audit.py` verifies the ZIP hash, reads time.dat
with NumPy and three MATLAB structures with scipy.io.loadmat, explicitly
selecting Expression1.arr. All547771 samples are finite, same length; times
increase from-1041.054136 to35.880059. Steps range0.00186035..4.01343368.
These are highly nonuniform samples, not a uniform waveform grid.
Member SHA256s retained in `data/derived/direct-wave-template-audit-v1/report.json`.

## Algebraic check

For screened h, unscreened h0 and supplied omegaG, fit the linear identity

    h = slope*omegaG*h0 + intercept*h0
    omegaH = -intercept/slope.

Relative complex-waveform residual is5.54069e-13. The inferred constant is
0.385905375708339 - 0.212769260249871i. Under unit remnant mass Kerr formulas,
the real part implies spin0.671768934000629; the imaginary component agrees
with that same spin to1.96e-14. Three separate time windows recover the same
constant to about1e-12. Thus the screened-prefactor relationship is strongly
supported as an identity among these cached arrays.

The notebook's visible input sets spin0.6725092294422927 (line426 of decoded
fig_3_10_11/generate_DW_waveforms.nb), consistent with the rounded supplement
value0.672509. That spin instead gives omegaH0.386479847692892-
0.212658331831820i. Fixing this value and fitting only amplitude gives
relative waveform residual9.04083e-5. The mismatch cannot be explained solely
by rounding the printed spin to six decimals. It is a cache/notebook
provenance discrepancy, NOT an astrophysical spin measurement or GR failure.
The small whole-array norm is weighted strongly by early samples; it does
not bound effects on the detector likelihood or late-time template shape.

Static notebook review confirms u=t-r_star, omegaG=i*phase'/u', and screening
omegaG-2OmegaH+i*kappa, with phase=-2i(phi-OmegaH*r_star)+2*kappa*r_star.
This is consistent with our analytic time-conversion implementation. The
visible notebook need not reflect the exact state that generated cached files.

## Derivative check and limitations

Unscreened i*h0'/h0 agrees with omegaG to maximum errors6.64e-8 on[-100,-20],
8.57e-7 on[-20,0],6.85e-4 on[0,20], using nonuniform numerical derivatives.
Late sample spacing widens strongly; the last difference is not evidence of
new physics or an author derivative bug. Resampling cannot create missing
late-time information. No direct comparison of our model trajectory to these
arrays has yet been completed; algebraic consistency alone does not do that.

Executed with one BLAS/OMP thread in .tools/direct-wave:

    python -m scripts.direct_wave_template_audit

Next compare the independent geodesic trajectory to omegaG at BOTH explicitly
labeled spins: published notebook value and cache-implied value. Fix each
spin, allow only observer-time origin, and compare screened/unscreened shapes
with complex normalization. Do not silently replace the published spin.
Retain both outcomes to determine whether the mismatch is explained by cache
provenance. No detector posterior rerun or external contact warranted yet.
All jobs terminal; no discovery; ultimate goal incomplete.
