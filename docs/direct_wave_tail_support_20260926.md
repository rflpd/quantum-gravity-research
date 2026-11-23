# Tail Support and Trajectory Pilot

## Scope

Following the dense ISEM success, test whether the excluded region below gap
1e-5 can be represented reliably. This batch establishes window support and a
trajectory pilot only. No new physics, independent tail integral, complete
source or waveform is established. The preceding batch made concrete progress;
no repeated blocker exists. Heavy-field and frequency controls remain closed.

## Window support

The implemented late window is zero for tortoise coordinate rstar <= -75.
Solving the exact Kerr tortoise relation at 80 and 120 decimal digits, with the
same fixed binary64 spin input, places this boundary at gap
2.4910326848817368e-14 M. The two precision levels agree relatively to 5.618e-81.
The existing rounded-horizon production convention gives 2.491032684881749e-14.
This is a chosen numerical window boundary, not a physical horizon cutoff.
For this windowed model, contributions beyond the boundary vanish by definition;
that does not justify omitting any contribution inside its support.

## Radius-inversion failure retained

`data/derived/direct-wave-tail-support-pilot-v1/report.json` records eleven
gaps from 1e-5 to the boundary. Pinned KerrGeoPy radial inversion is compared to
the explicit-gap local quadrature track with unchanged absolute time/phi gates
1e-7 and 1e-8. The 1e-5 and 1e-6 cases pass; 1e-7 and smaller fail.

At 1e-7, time/phi differences are 7.386e-7 and 1.508e-7. At the boundary,
they reach about 1.984 M and 0.405 radians even though the radius residual is
3.175e-14 M. Radius residual alone is therefore insufficient to certify the
phase. Independently, adding the cutoff gap to the binary64 horizon and then
subtracting it loses about 0.166% of the gap. The pilot distinguishes that
roundoff diagnostic from the larger observed inversion/coordinate discrepancy;
it does not attribute every error to one operation.

Local track refinement (step .005/order32 to .0025/order48) changes time by at
most 5.685e-14, phi 7.106e-15 and proper time 1.422e-14. This alone is not an
independent accuracy proof.

## Log-gap alternative

`scripts/direct_wave_tail_loggap_track.py` integrates the Kerr geodesic equations
directly in u=log(gap), using a high-precision horizon and unfactored radial
potential. With b=L-aE, P=E(r^2+a^2)-aL, and Delta=gap(2sqrt(1-a^2)+gap):

```text
R = P^2 - Delta*(r^2+b^2)
dt/du = -[gap*a*b + (r^2+a^2)*P/(2sqrt(1-a^2)+gap)]/sqrt(R)
dphi/du = -[gap*b + a*P/(2sqrt(1-a^2)+gap)]/sqrt(R)
```

The anchor is the previously checked independent KerrGeoPy time and phi at gap
1e-5, not an offset fitted to the local track. The calculation inherits that
anchor's uncertainty. All eleven pilot points pass the original coordinate
gates. Largest time/phi differences are 3.797e-9 M and 7.649e-10 radians, almost
entirely the inherited anchor differences. Increment differences from the local
factored track are <=5.685e-14 and <=4.441e-15. Direct 60/90-digit quadratures
agree absolutely to 4.570e-59 (fixed precision gate 1e-45).

Both implementations share Kerr physics and physical inputs; the independent
quadrature does not use the local factored-potential coefficients. High-precision
gap relative to the exact horizon and local gap relative to the rounded horizon
are explicitly distinct conventions. Pilot agreement is not a rigorous bound
on a future dense grid, and does not validate the radial or source calculation.

## Reproduction and next work

```bash
.venv/bin/python scripts/direct_wave_tail_support_pilot.py
.venv/bin/python scripts/direct_wave_tail_loggap_track.py
```

Outputs refuse overwrite and record hashes. The failed inversion pilot is
preserved alongside the successful log-gap variant. All processes completed.

Next: inspect the pinned ISEM near-horizon P representation for explicit-gap
evaluation without forming binary64 r-rplus. Run a small radial/source pilot at
these same gaps, comparing stable normalization and unreduced high-precision
source assembly with the local regularized source, at two resolutions. Only
after that passes should dense tail integration proceed. Keep the negative
frequency cancellation-aware total error budget separate: passing component
gates is not full-signal validation.
