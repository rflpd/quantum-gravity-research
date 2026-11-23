# Central Gap And Shrinking Exclusion

## Experiment

Integrated the positive and negative half-bands separately, using open
Gauss8/16 nodes over magnitudes [epsilon,0.05] for epsilon=0,0.00125,0.000625.
No node was omega=0; the smallest sampled magnitude was 0.00026498. No static
coefficient was fabricated, and no fixed-m reality shortcut was applied.
144 jobs completed with 16 concurrent workers, 288 source arrays hash-verified.
All per-frequency source checks passed; maximum sampling change 8.037e-11.

The reference response contains negative [-0.3,-0.05] and positive [0.05,1.3],
excluding the unresolved/provisional upper [1.3,1.7] addition. Adding the
central estimate supplies numerical coverage across [-0.3,1.3], but is not
an analytic zero-frequency solution or a full infinite-band waveform.

## Baseline 60M Results

| Interval | Central addition / prior response | Gauss change / central addition |
| --- | --- | --- |
| 100..200M | 2.635e-8 | 2.101e-6 |
| 240..280M | 1.157e-8 | 0.0001874 |
| 280..320M | 5.913e-8 | 0.001382 |
| 320..400M | 2.171e-6 | 0.01132 |
| 0..400M | 2.855e-8 | 0.003264 |

The late central contribution is about 0.000217% of the previous response.
Its 1.132% quadrature change FAILS a 1% target relative to itself. Relative
to the previous total, that change is 2.458e-8. The 90M late central change
also exceeds 1% of the tiny addition. Do not hide these relative failures.
The largest tested quadrature change over any ramp/interval is 4.598e-7
relative to its corresponding previous total, within the additional 0.1%
impact budget used for small contributions. This is empirical, not rigorous.

## Exclusion Test

On baseline 320..400M, excluding magnitudes below 0.00125 changes the total
by 1.315e-13 relative; excluding below 0.000625 changes it by 4.314e-15.
The shrinking center therefore does not materially affect the tested response.
That finite evidence does not prove an analytic limit, bound a singular
contribution not represented by the model, or establish a strain limit.
It supports the current numerical treatment of this model's central band.

## Records And Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_central_gap.py
```

Immutable output `data/derived/direct-wave-central-gap-v1` retains all three
exclusion choices, both signs, both quadrature orders, source arrays and final
responses. 144 angular seed hashes, recorded dependencies and response hash
also verified. All commands exited zero; no jobs or downloads remain.

## Next

The central gap is not the dominant tested error source. Keep its qualified
estimate and address negative frequencies below -0.3, which have not been
integrated. Compare those additions against the same peak/late response
intervals and report both relative-to-addition and relative-to-total changes.
Physical waveform normalization, angular reconstruction, prehistory and an
independent physical comparison still remain. No new-physics result established.
