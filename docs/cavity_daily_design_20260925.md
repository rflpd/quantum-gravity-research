# Daily-envelope discrimination gate

Previous batch acquired disjoint windows without fitting their measurements.
This batch uses their validity masks and timestamps only. No holdout frequency
amplitudes, spectra, or measured noise were inspected.

The [existing scalar search](https://arxiv.org/html/2312.13723v2), Eqs11-12,
already motivates sidereal modulation and reports averaging the geometric
factor for its short cavity segment. A daily-modulation proposal is therefore
not itself novel. Reference64 points to a public GPS-analysis repository;
its contents have not been inspected and must not be assumed to reproduce
the cavity analysis.

## Defined calculation

Evaluate envelope spans [1,cos(2*pi*t/P),sin(2*pi*t/P)] for declared periods
P=86164.0905s and86400s on all64547valid timestamps. These are constant-period
approximations, not an Earth-orientation calculation. Span652000s. Orthonormal
bases Q_sid,Q_solar give R=Q_sid-Q_solar Q_solar^T Q_sid. Squared singular
values bound the fraction of any sidereal-envelope energy remaining after
its best solar-envelope approximation, with equal sample weights.

Result: approximately0,0.0004690,0.00558084. The zero direction is the shared
constant. Thus every tested sidereal envelope has a solar-envelope least-squares
approximation retaining at least99.4419%of its sampled squared norm. The
periods accumulate only0.129817rad of relative phase over the time span.
Identical-period null and time-origin-invariance controls pass.

## Scope and decision

This is NOT a physical scalar likelihood: no carrier, geographical baseline,
colored-noise weighting, instrumental auxiliary channels, or finite coherence
was included. Multiplication by a carrier changes the metric and can change
the bound. Known geometric phase/amplitude relations restrict the sidereal
family; a measured environmental channel could restrict the solar rival.
Conversely, a flexible solar envelope is a nuisance hypothesis, not evidence
that such an artifact occurred. No statistical detection threshold follows.

Close the proposed standalone daily-envelope discovery claim on these windows.
Do not scan holdout spectra under the assumption that sidereal-looking variation
automatically distinguishes dark matter. This is a discrimination warning, not
a universal no-go for the experiment or all geometry-informed reanalyses.

Reopening requires an externally justified nuisance restriction, a calibrated
carrier-weighted physical response with demonstrated discrimination, or an
independent baseline/channel. Prior-art and full noise/coverage checks remain.
Until then retain the cavity work as an auditable control and the holdout
amplitudes unused. Do not expand into more generic envelope variants.

Next inspect the cited author repository read-only for actual geometry and
channel definitions before deciding whether such new information is available;
do not assume its GPS label guarantees cavity inputs. No code execution or
larger data acquisition is justified merely by finding a repository link.

Code scripts/cavity_daily_design.py; receipt data/derived/cavity-daily-design-v1/
checks.json pins all four source hashes and script. No discovery or live jobs.
