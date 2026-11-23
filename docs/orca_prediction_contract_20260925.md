# ORCA Prediction Contract

Previous turn: progress (ROOT integrity verified). This batch acquired the
versioned reader archive and original methods, and located a usable flux copy.
No fit, probability calculation, or anomaly claim.

## Pinned Inputs

`scripts/orca_prediction_sources.py` exited zero, with per-source outcomes:

- Zenodo v1.0.0 archive, 259186 bytes, published MD5 verified;
  SHA256 `78f15114935122d8629ccc7591a686e36e107affe79edaafd0265e3e951af32c`.
- Original Honda HTTPS host timed out once; no payload, no blind retry.
- https://arxiv.org/pdf/2408.07015v2 , 2669807 bytes, SHA256
  `818bdd6d3a435c51734cd8e2a5b21dd08fec752f34ad66550838aafd8b573668`.

Stored under `data/raw/orca-prediction-sources-v1/` with receipts, PDF text,
and extracted archive. Upstream code was inspected, not executed.

`scripts/orca_flux_mirror.py` acquired two content-addressed GitHub blobs,
verified against their Git blob SHA1, with local SHA256 receipts under
`data/raw/orca-flux-mirror-v1/`:

- `frj-nu-20-01-000.d`, 115780 bytes, SHA256
  `e9397af19d58514600e646b14c6449ac2bdea972476dda6d288db375b52131fa`.
- `NuFlux.jl`, 10535 bytes, SHA256
  `b445ae6006810123d5e92ccbba367c1ada366334f0efed521d2c33f0a3278279`.

The filename matches the reader default. Header explicitly gives flux units
(m^2 sec sr GeV)^-1. Original-host byte equivalence is not verified.

## Calculation Requirements

In archive `KM3NeT-KM3OpenOsc.jl-9c7a955/src/root/osc_opendata.jl`:

- Lines167ff: MC_scaling defaults to1.
- Lines253ff: compute PREM path at detector depth2 with20 samples;
  oscillation probabilities distinguish neutrinos/antineutrinos. Initial e/mu
  fluxes are interpolated linearly in cosine and log-energy, using log-flux.
- Lines309-310: new_W=W*flux_probability_weight*MC_scaling;
  new_WE=WE*flux_probability_weight^2*MC_scaling^2.
  No extra time factor appears in this caller. Do not multiply by exposure
  again by guesswork; dimensional interpretation still needs a rate check.
- Reader docstring explicitly warns that bin-centre probabilities differ from
  energy-bin averaging where oscillations are rapid.

The paper (section4, extracted text742-745) uses flux at bin centres BUT
oscillation probabilities averaged over energy bins. Thus the demonstration
reader is not itself an exact implementation of the published fit.

Paper table3 fixed values are theta12=33.44deg, theta13=8.57deg,
dm21=7.42e-5eV^2, deltaCP=197deg. Reader defaults use different NuFit values.
Use paper values for its baseline, not reader defaults unnoticed.

Paper section4.2 provides many nuisance transformations analytically:
global/class/NC/tau/muon/high-energy normalizations; angular/spectral flux
shape with conserved flux integral; flavor and charge ratios; energy-scale
shift in true detector-response energy. Section4.1 supplies Barlow-Beeston
light treatment of MC statistics. Do not declare all nuisance information
missing merely because it is not a separate ROOT branch. Energy-scale
interpolation/boundary conventions and flux normalization measure still need
qualification before an independent reproduction can be claimed.

Paper states the100-1000GeV reconstructed bin is used only for showers.
Carry that selection into any likelihood instead of treating all900 stored
cells as fitted observations. Downward reconstructed cells are empty padding.

## Version Caution

Zenodo tag is v1.0.0 but bundled Project.toml says0.1.11. Notebook embeds
Neurthino1.0.1 tree `cf4e0911547cb085265c56ac615ca0868063dfb5` and NuFlux0.1.6
tree `17dc1e55e06f11d5a380fbadea8bb07c1fe8ad7f`.
GitHub NuFlux v0.1.6 tree resolved to
`917dcf686a7342f9707042e10eeb0e337d566014`, which differs from the notebook
manifest. The downloaded blobs are pinned individually; NOT a verified
identical dependency environment. Resolve before claiming upstream replay.

## Next Bounded Batch

Parse the flux with tests for flavor/sign/direction mapping and interpolation,
then compute a no-oscillation rate diagnostic through the actual response.
This checks normalization without fitting data or selecting a deviation.
In parallel logically (not untracked background work), qualify a pinned Earth
propagation implementation and energy averaging. No free normalization
tuning to force agreement. Preserve rate differences as diagnostics, not
evidence of newphysics. All jobs terminal; research goal remains unresolved.
