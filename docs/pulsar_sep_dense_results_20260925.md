# Timing Integrator Controls and Boost Compatibility

## Results

All controls retain the actual model parameters, timing grid, native precision,
force equations, Tempo2 library and calibration files. No fitting was done.

| Control | Max residual change vs baseline | Whitened difference vs publication | Chi-squared difference vs publication |
| --- | ---: | ---: | ---: |
| Bounds-order corrected original BS | 0 ns | 0.2346268 | -0.0934150 |
| Dense Dormand-Prince 5 | 6.82586 ns | 0.3102917 | +0.0070491 |
| BS with historical constructor settings | 1.06098 ns | 0.2339998 | -0.1051590 |

Frozen acceptance requires whitened norm <=8.029112705927762e-5 and absolute
chi-squared difference <=0.02. All fail reproduction. The Dormand-Prince
chi-squared passes its scalar gate while its residual vector agrees worse:
this is why chi-squared alone cannot select a correct reconstruction.
Ordered rows, pulse turns, errors and BAT coordinates remain unchanged.

## Bounds and Alternate Algorithm

Original AllTheories3Bodies.cpp checks tpos[tn] before tn<nt and tneg[tn]
before tn>=0 in the inner interpolation loops. At terminal indices this can
read out of bounds. The versioned control reverses the short-circuit operand
order; it does not change any numerical method. Its residual TSV is identical
to the frozen baseline. This does not prove the original code has no other
undefined behavior. Original archived source is untouched.

After that neutral control, one alternative uses Boost's established
make_dense_output with long-double runge_kutta_dopri5 at unchanged tolerances.
Only the two local stepper constructions and bounds-order checks differ.
Dense output evaluates the actual full grid without forcing steps at every
node. This is not the RKF78 algorithm from the sparse orbit experiment, and
it is not a certified reference. No second alternative is selected by fit.
The successful parent session was 58575; command timings are in its receipt.

## Concrete API Drift

The archived Nutimo README states that Boost 1.55.0 was used in all papers.
The actual call is `Stepper(tolint, tolint, 1., 1., true)`.

In the [Boost 1.55 primary source](https://raw.githubusercontent.com/boostorg/odeint/boost-1.55.0/include/boost/numeric/odeint/stepper/bulirsch_stoer_dense_out.hpp),
the fifth argument is control_interpolation. In installed Boost 1.83 it is
max_dt; control_interpolation is sixth and defaults to false. Therefore the
unchanged call in our original reconstruction sets max_dt=1 and disables
interpolation-error control. This also applies to the BS side of our prior
short/long orbit diagnostics. Their measured differences remain valid for
those settings, but do not validate the historical interpolation-controlled
configuration. No claim is made that the published run had this issue.

We froze both headers and the installed version header with SHA256 receipts
in `data/derived/pulsar-sep-boost-api-v1/`. Installed implementation hash:
`fac45dc7259a5c56a36bce8a0a3bf03fd1c928e8d61c59ecfc5cb08bf825f040`.
Historical implementation hash:
`5b85b3cde7bdd1bf013e6625d1a9c079fbaef8f69cf5d42966056e1ac9a96850`.

The evidence-led follow-up restores explicit historical settings using
`Stepper(tolint, tolint, 1., 1., value_type(0), true)` and the same neutral
bounds correction. This restores unlimited maximum step and interpolation
control, not the entire old implementation. Its 1.06 ns change does not
explain the full published-residual mismatch. Session 64358 completed.

## Provenance and Next Action

- `data/derived/pulsar-sep-dense-control-v1/`: two builds, logs, residuals,
  source patches, receipt and replayed comparison.
- `data/derived/pulsar-sep-boost-compat-v1/`: explicit historical-settings run.
- Scripts: `pulsar_sep_dense_control.py`, `pulsar_sep_dense_audit.py`,
  `pulsar_sep_boost_api_capture.py`, `pulsar_sep_boost_compat.py`,
  `pulsar_sep_boost_compat_audit.py` under `scripts/`.

Next: obtain and verify the documented Boost 1.55 headers, rebuild the relevant
core consistently against them, retain the bounds correction, and evaluate
once with unchanged inputs. Record the full build dependency difference.
Do not fit, sweep algorithms/tolerances, or relax gates. A header-only API
settings correction is insufficient to claim historical reproduction.
No new physics or certified error bound; full research objective remains active.

Verification: all 55 pulsar tests passed in 15.704 seconds (36318 terminal0).
This includes source-patch scope, receipt replay and the unchanged scientific
acceptance criteria. No processes from this batch remain active.
