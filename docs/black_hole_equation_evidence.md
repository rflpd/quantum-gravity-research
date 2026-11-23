# Black-Hole Equations To Evidence

Recorded 2026-09-14. Answer to the user's question: yes, equations predict
observable black-hole signatures. They do not uniquely predict a photograph
without an emission model, nor reveal the interior through escaping light.

**Later execution update:** two real-strain development fits now pass sampling
checks. They estimate 245.95 Hz ringing and 4.606 ms decay, with stated model
assumptions and uncertainties. Native-rate strain and published reference
configurations/covariance are local. Exact reproduction is still incomplete.
Read [the execution checkpoint](physics_bridge_execution_20260914.md); older
"no local fit yet" statements below describe the earlier acquisition stage.

## Predictions We Can Test

For a nonrotating, uncharged black hole, define `r_g = GM/c^2`. In the vacuum,
distant-observer limit the horizon radius is `2 r_g`, the photon-sphere radius
is `3 r_g`, and the critical impact parameter is `3 sqrt(3) r_g`. The angular
shadow diameter is approximately `6 sqrt(3) GM/(c^2 D)` in a nearby flat-space
distance approximation. These are different quantities. Rotation, viewing
angle, plasma and radiative transfer affect the observed image. A broad bright
emission ring is not automatically a resolved, narrow photon subring.
[Analytical shadow derivations](https://arxiv.org/abs/2105.07101v2).

EHT observations already provide evidence consistent with this class of
prediction. Their apparent brightness asymmetry also depends on emitting
plasma motion. Reproducing that evidence locally would be replication, not
discovery of a new black hole.
[EHT M87 results](https://arxiv.org/abs/1906.11238).

For small perturbations of a settled Kerr black hole, late gravitational-wave
strain is described by damped modes, schematically:

```text
h(t) = sum_k A_k exp[-(t-t0)/tau_k] cos[2 pi f_k (t-t0) + phi_k]
f_k = Re(omega_hat_k(a)) / (2 pi M_detector T_solar)
tau_k = -M_detector T_solar / Im(omega_hat_k(a))
T_solar = G M_sun / c^3
M_detector = (1+z) M_source
```

The mode functions depend on dimensionless spin `a`; mass sets the time scale.
This is gravitational strain, not an optical light curve or a line spectrum.
The early nonlinear merger cannot be treated as an arbitrary sum of linear
modes without start-time and waveform-systematic checks. We use the established
`qnm` solver rather than inventing its eigenfrequency calculation.
[qnm implementation documentation](https://qnm.readthedocs.io/en/latest/_autosummary/qnm.html).

JWST is useful for unresolved accretion signatures and host galaxies, not
imaging the horizons of our high-redshift candidates. Two local NIRCam epochs
cannot establish a periodic light curve. For light variability, compare
accretion/plasma and stellar explanations first; periodicity alone is not a
black-hole identification or a gravity test.

## Real Data Now Local

GW250114 is an already published black-hole merger, selected as a strong
replication anchor, not a project discovery. Its published analyses test Kerr
ringing and report consistency with GR.
[Discovery analysis](https://arxiv.org/abs/2509.08054),
[spectroscopy analysis](https://arxiv.org/abs/2509.08099).

`scripts/fetch_gw250114_pilot.py` downloaded two 4,096-second strain records at
4,096 Hz (H1/L1), plus 19,990 published NRSur7dq4 posterior samples. Products
are HDF5, with event version v1 and a pinned Zenodo record. Posterior publisher
MD5 is checked; strain has transport length/structure checks and local SHA256.
Two download connections, bounded file sizes and disk reserve are explicit.

```text
data/index/gw250114_pilot_manifest.json
data/raw/gw250114-pilot/event_v1.json
data/raw/gw250114-pilot/zenodo_16877102.json
data/derived/gw250114-pilot/inspection.json
```

The peak is at GPS 1420878141.2, 317.2 seconds into these files, **not their
midpoint**. Event-specific quality/injection flags, calibration version and
downsampling must be handled explicitly. An initial flag audit covers a
16-second window; it does not complete the noise assessment.
[GWOSC release notes](https://gwosc.org/o4_eventdata_docs/),
[publisher data record](https://zenodo.org/records/16877102).

The 4,096-second files contain only 1,285 H1 and 1,275 L1 seconds flagged DATA.
All nonfinite samples lie outside DATA-flagged seconds; the event window is
finite and passes the listed CBC quality flags. Continuous-wave hardware
injections are flagged as present, whereas CBC/burst/detector-characterization
injections are absent in this window. Do not whiten the whole gapped file or
describe it as entirely injection-free.

`scripts/inspect_gw250114_pilot.py` uses the published final-mass/spin samples
to predict mode frequencies and damping times. These are **conditional GR
predictions using the full-signal posterior**, not an independent extraction
of ringdown or a test of GR. It checks detector/source mass and redshift
consistency. Predicting the 330 mode does not establish that it is detected.
The conditional 220 median is 247.968 Hz, with equal-tailed 90% interval
246.761-249.387 Hz; damping median 4.106 ms, interval 4.035-4.171 ms.
These narrow intervals inherit full-signal GR assumptions and must not be
advertised as independent ringdown frequency measurements.

Other verified available resources: EHT lists calibrated 2018/2021 polarimetric
data released 2026-06-29; GWTC-4.0 supplies a broader merger catalogue and test
products. Those have not been downloaded by this pilot. Avoid obsolete GWTC-4
posterior versions: the archive documents corrected/reweighted/rerun releases.
[EHT data index](https://eventhorizontelescope.org/for-astronomers/data),
[GWTC-4 release notes](https://gwosc.org/GWTC-4.0/).

## Completed Parallel Forecast

`scripts/black_hole_ringdown_forecast.py --workers 32 --replicates 128` completed
2,048 synthetic trials using all 32 distinct worker processes, each limited to
one numerical-library thread. Measured elapsed time was about 4.22 s after
imports, with 30.58 summed worker CPU seconds. This is not a claim of continuous
32-core saturation. Source and all trial rows are preserved.

The forecast assumes measurable 220/330 frequencies and damping times with
independent Gaussian errors in their logarithms. It is not a simulation of
detector strain, and its errors are arbitrary scenarios, not GW250114 estimates.
Modes were calculated with qnm 0.4.4; the 401-point spin interpolation passed
50 midpoint comparisons (maximum fractional error 5.95e-7).

Truth: detector-frame mass 70 solar masses, spin 0.7. Predicted 220 frequency
245.8521 Hz and damping time 4.2675 ms. In a noiseless example, increasing
only that frequency by 5% produces an exactly fitting single-mode GR model
with mass 68.7311 solar masses and spin 0.734974. Thus an excellent fit can
recover the wrong physical parameters. This is a demonstration of local
identifiability, not a newly discovered theoretical degeneracy.

With both assumed modes and the optimistic errors (1%, 2%, 3%, 6% in log
frequency/damping order), the nominal rejection rate rises from 3.1% under
the null to 25% for a 5% injected frequency shift and 74.2% for a 10% shift.
Each scenario has only 128 trials; Monte Carlo errors are recorded. With
five-times-larger errors, even a 10% shift is poorly distinguished. Single-mode
rejection rates are deliberately undefined: two free mass/spin parameters
can explain the two mode numbers locally.

No physical theory has yet been attached to the injected frequency shift.
Do not interpret these optimistic percentages as real-event sensitivity,
discovery probabilities, or evidence against GR.

Results: `data/derived/black_hole_ringdown_forecast/summary.json`,
`synthetic_recoveries.csv`, `qnm_dimensionless_grid.npz`.

## Next Gate

Reproduce an established strain/ringdown likelihood with released settings;
inspect PSD estimation, data flags, mode covariance and start-time sensitivity.
Use independent inspiral information or genuinely resolved additional modes,
not the same full-signal GR posterior twice. Then perform end-to-end null and
injected-deviation tests, including nuisance refits and the entire search.
Only a surviving independent discrepancy motivates a new-gravity interpretation.
