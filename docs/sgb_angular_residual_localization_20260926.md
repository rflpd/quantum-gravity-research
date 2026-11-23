# Residual Growth Localization

For every one of18 angular-validation points, evaluate the fresh linear
operator on the saved angular34-minus30 native jet difference, grouped
into value,r,u,rr,ru,uu contributions. The common scalar source cancels.
Both90/110 contribution vectors agree at40 digits. Their sum matches the
saved signed residual change with worst closure9.009e-34, below the1e-20
check allowing for40-digit saved-jet rounding. Full replay passes exactly.

## Radial Coverage

Training compact-radius range is [.010262352136580832,.9987]. Validation
x=.0017 and.9991 lie outside that range. Other validation x values are
inside its bounding interval, not necessarily locally well sampled in
both coordinates. Region maxima across all sampled components:

| Region | Angular26 | Angular30 | Angular34 |
| --- | --- | --- | --- |
| Below training x | 6.72351e-7 | 1.86751e-7 | 1.96367e-7 |
| Within training x range | 3.78286e-7 | 2.85494e-8 | 4.18857e-8 |
| Above training x | 4.13375e-7 | 2.95213e-7 | 4.27598e-7 |

The largest residuals occur outside the training radial interval. Interior
growth persists, so extrapolation is not a complete explanation or proven
cause. This categorization describes this finite validation set only.

## Signed Cancellation

At x=.9991,u=.9983, the largest angular34 residual is component(1,2).
Contributions to its angular34-minus30 change include:

- Value: +1.123234676e-5.
- Angular derivative u: -1.130415505e-5.
- Radial derivative r: -3.982095126e-8.
- Mixed derivative ru: -2.075535609e-8.

The large opposing terms nearly cancel. At x=.9991,u=.173, value and
u-derivative contributions are about+1.15248e-4 and-1.14309e-4.
This explains why small field differences alone are a poor proxy for
equation-error improvement. The contributions are coordinate-dependent,
correlated parts of a single field change, not independently adjustable
physical mechanisms or new interactions.

## Artifacts

Script: `scripts/sgb_angular_residual_localization.py`.
Report: `data/derived/sgb-angular-residual-localization-v1/report.json`,
with both precision decompositions, signed contributions, component and
regional locations, closure checks and source/input hashes.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_residual_localization.py --verify
```

This completed successfully. No fit or input was changed.

## Next Controlled Experiment

Prepare a radial-coverage control at fixedn26,L30. Before building or
fitting, freeze a deterministic multiscale grid extending toward smallx
and1-x, preserve per-component weights, map, cutoff and arithmetic, and
reserve new validation points not used to select the added grid. Keep
existing probes as regression controls. Adding rows changes the effective
least-squares objective even with fixed component weights; disclose that
and compare interior as well as exterior errors. Require the established
replay/accuracy gates and evaluate all outcomes, not just edge maxima.
Do not infer that coverage will fix the issue in advance. No qualified
metric, ringdown prediction or new physics in this batch.
