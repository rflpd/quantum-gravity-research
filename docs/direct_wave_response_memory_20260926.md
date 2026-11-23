# Startup Response Memory Control

## Limited Model

Used the already reconstructed spin-0.7 rational response table, with all 24
poles in the lower half plane. For G(omega)=sum g_j/(omega-p_j) and inverse
transform exp(-i omega u)/(2pi), the causal impulse response is
`-i Theta(u) sum g_j exp(-i p_j u)`.

Synthetic compact drives are `(ramp_D(t)-ramp_60(t))*exp(-0.3 i t)` for
D=30,90. Both vanish from t=90 onward. They are NOT the physical integrated
Teukolsky source. Their clock is a model convolution clock, not an identified
mapping from the plunge's source coordinate time to observer retarded time.

Integrated each modal amplitude to t=90 using Gauss orders 64/128 on intervals
split at 30,60,90, and independently evolved modal ODEs
`z_j'=-i p_j z_j-i g_j drive`. Propagated the resulting free response analytically.

## Results

- Modal ODE/convolution relative differences: <=1.084e-12.
- Gauss refinement relative differences: <=9.393e-13.
- Both startup differences leave nonzero responses at t=90.
- Triangle-inequality envelopes `sum |z_j(90)| exp(Im(p_j)*(u-90))` bound
  the corresponding computed responses at every sampled late time.
- Envelopes fall below one millionth of their own t=90 values at model times
  260.9 and 251.3 respectively (0.1M sampling). These are NOT physical
  plunge contamination limits, observational thresholds, or safe fit start times.
- Slowest retained damping is 0.080793/M, fixed by the input table.

## Consequence For Strategy

Early-source disturbances can leave later ringing even when the source
difference is zero. More importantly, if a desired signal and startup error
both contain the same dominant pole, their late terms are A exp(-ipu) and
B exp(-ipu); their ratio B/A does not decrease with time. Absolute decay alone
cannot guarantee an increasingly clean relative signal. Do not extrapolate
the envelope times above into a promise of a startup-safe physical interval.

Next compare actual startup-difference spectra and complete physical signals
under matched inverse-transform bandwidth/sampling, or use a physically
specified prehistory to fix excitation. Existing raw source coefficients
already include radial response normalization: multiplying them by this G
again would double-count response. The synthetic drive is only a control.
No physical waveform or new-physics conclusion has been established.

## Reproduction And Provenance

```sh
timeout 60s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_response_memory.py
```

Immutable output `data/derived/direct-wave-response-memory-v1` contains two
mode/response/envelope arrays and a report with conventions, model parameters,
source-table and script hashes. All recorded hashes independently verified.
Process exit zero. No new data, downloads, or running jobs. Rounded table
precision and finite-pole truncation remain limitations even though numerical
integration agreement is much tighter.
