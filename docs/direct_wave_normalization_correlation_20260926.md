# Common-Normalization Correlation Audit

## Outcome

The scale of the negative-frequency N48 conservative-envelope failure is
accounted for by a common normalization discrepancy. An algebraically correlated
decomposition bounds the observed total disagreement below1e-8 at both negative
frequency resolutions. This is a diagnostic of saved results, not an unknown
error bound, a change to physical outputs, a replacement of the failed gate,
or a discovery. The previous aggregate batch and this audit made progress.

## Identity and provenance

Let I_j and L_j be the independently assembled and local segment integrals,
with common per-path Wronskians Wi and Wl. Set q=Wl/Wi using recorded solver
amplitudes, never a ratio fitted to the final source sum. Then, exactly:

```text
I - L = (q - 1)*L + sum_j (I_j - q*L_j)
```

The script verifies identical independent Wronskians across the saved startup,
exterior, near-horizon and tail arrays, and identical local startup/exterior
Wronskians. The checked inner producer uses that same local startup Wronskian.
Reports and arrays are hash-verified. The identity is evaluated at80digits
using exact conversions of the saved binary64 real/imaginary components.

Triangle inequality gives an envelope for observed disagreement:

```text
abs(I-L)/abs(L) <= abs(q-1) + sum_j abs(I_j-q*L_j)/abs(L)
```

It does NOT require treating the normalization discrepancy as independent for
every segment. The original sum_j abs(I_j-L_j)/abs(L) remains recorded unchanged.
Neither expression bounds errors shared by the two implementations or unknown
physical modeling errors.

## Measurements

| Negative-frequency metric | N32 | N48 |
| --- | ---: | ---: |
| Observed total disagreement | 3.671e-9 | 5.229e-9 |
| Common normalization contribution | 1.765e-12 | 3.211e-11 |
| Residual segment envelope | 4.049e-9 | 9.569e-9 |
| Correlated observed-discrepancy envelope | 4.051e-9 | 9.601e-9 |
| Original segment envelope | 1.154e-7 | 2.124e-6 |
| Normalization alone in original envelope | 1.172e-7 | 2.132e-6 |

Positive correlated envelopes are1.850e-10 and2.527e-10. Every diagnostic
correlated envelope is below1e-6, but original negative N48 gate remains false.
No thresholds in the original aggregate report were changed.

Identity closure is<=3.399e-82 (fixed1e-60 integrity gate), total replay absolute
error<=7.577e-17 (fixed1e-15), and the triangle inequality is checked. Original
rounding in saved integrals is retained. The surviving residuals are largest
in startup/exterior, at order1e-15 to1e-14 absolute; the inner residuals are much
smaller. Their correctness is not established solely by this decomposition.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_normalization_correlation_audit.py
```

Output `data/derived/direct-wave-normalization-correlation-v1` refuses overwrite
and hashes its inputs. All jobs are terminal; original failed report unchanged.

Next a bounded normalization-only control at two additional matching resolutions
(for example N64/80) and fixed physical inputs, checking both signs, warnings,
the independent Wronskian reference and matching residuals. Do not rerun every
source node merely to investigate a common amplitude. N32/N48 behavior is not
monotonic, so neither higher N nor agreement alone should be assumed correct.
Retain the correlated diagnostic alongside the original envelope and decide
from the normalization evidence whether a full source rerun is warranted.
This remains one windowed GR configuration at two frequencies; no waveform-wide
validation, observational anomaly, or quantum-gravity result is established.
