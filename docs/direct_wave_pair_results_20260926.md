# Two-simulation direct-wave diagnostic

Date: 2026-09-26. Previous turn: progress (strict local waveform decoding).
Current batch: executed filters on both archived known-GR simulations, then
performed targeted boundary checks. No detector fit or new-physics finding.

## Frozen method

Script: `scripts/direct_wave_pair_filter.py` in `.tools/direct-wave`.
Decoded input SHA256s verified against the prior report. No network allowed.
Time zero is the sampled maximum of full waveform norm. Native time units
retained. CubicSpline resampling; no extrapolation. Initial window[-1000,100],
sine-squared edge taper, zero padding before/after. Positive-exponent forward
transform uses ifft; inverse uses fft, as in the reviewed upstream NR path.

Ten QNM frequencies from qnm0.4.4: l=m=2,n0..6 prograde;
negative conjugates of l=2,m=-2,n0..1 for retrograde; l=3,m=2,n0 prograde.
Divide remnant-mass-normalized QNM frequencies by the metadata remnant mass.
Each factor is (w-omega)/(w-conjugate(omega)).

Instantaneous complex frequency is i*h_dot/h, using a centered numerical
derivative. Exclude amplitudes below1e-5 of the filtered maximum. Compare real
frequency with2Omega_H=chi/[M_f*(1+sqrt(1-chi^2))] and damping with
kappa=sqrt(1-chi^2)/[2*M_f*(1+sqrt(1-chi^2))]. These are comparison scales,
not a justified assertion that the filtered source must equal them.

Fixed windows[-20,-10),[-10,0),[0,10) relative to full-norm peak. Reported
10/50/90% quantiles describe time variation, NOT statistical confidence.

## Initial and boundary results

Reports and waveform snippets:
`data/derived/direct-wave-pair-filter-v1/` and
`data/derived/direct-wave-pair-boundary-v1/`.
Initial report predates addition of explicit end field; all its end times100.
Eight configurations per simulation across the two reports, not independent
observations. Sampling0.2/0.1/0.05, padding409.6/819.2, taper20/40/80 and
end100/140 test numerical choices, not astrophysical parameter variation.

At dt0.05,padding819.2,end140,taper40:

| Simulation | Window | Median frequency / 2Omega_H | Median damping / kappa |
| --- | --- | --- | --- |
| 0305 | -20 to -10 | 1.01872 | 0.91268 |
| 0178 | -20 to -10 | 0.72865 | 0.81363 |
| 0305 | -10 to 0 | 1.09904 | 1.91391 |
| 0178 | -10 to 0 | 0.79309 | 2.16533 |
| 0305 | 0 to 10 | 0.76829 | 0.47161 |
| 0178 | 0 to 10 | 0.83955 | 3.32461 |

Increasing padding alone changes the printed initial medians negligibly.
Changing initial taper40 to80 changes some later-window quantities greatly;
therefore padding convergence alone does not establish extraction robustness.
Follow-up with end140 and taper20/40 gives early medians1.01872..1.01873 and
0.72865. Even the deliberately broad initial taper leaves the early high-spin
frequency below0.73 of2Omega_H. Later windows remain boundary-sensitive and
must not be used to infer horizon deviations from this diagnostic.

## Interpretation and remaining controls

The high-spin early-window frequency is about27% below the simple horizon
frequency comparison. This is a known-GR waveform: such a difference cannot
itself be a GR violation. The pattern qualitatively resembles the published
critique already in `direct_wave_source_gate_20260926.md`, not a new discovery.
It does not refute models with source evolution, screening, and finite-window
transfer, nor validate the critique quantitatively across simulation versions.

Missing before strong interpretation: independent filtering implementation;
interpolant/derivative convergence beyond this grid; resolution/extrapolation
comparison; exact units/frame/peak conventions of the target paper; additional
mirror-mode control; comparison with the full evolving source model. These
checks should target the same two simulations, not expand a search over spins
or optimize a window for disagreement. No area-law test or observed-event
posterior reweighting is justified yet.

Next implement a time-domain representation of the same rational filter and
compare it on the frozen early interval, with boundary conventions explicit.
That will distinguish a Fourier implementation issue from a model-mapping
issue before investing in further waveform acquisition. All jobs terminal;
broad goal incomplete.
