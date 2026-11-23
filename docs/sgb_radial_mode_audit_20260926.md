# Radial Mode and Replay Attribution

## Question and Method

The previous batch made progress by locating derivative deterioration near the
horizon. This batch compares the retained radial22 original/replay pair with
the22->26 and26->30 refinement differences at the same12 corrected field probes.
Evaluation and subtraction use90digits, keeping saved binary64 coefficients
fixed. At x=.9991,u=.887, each second-derivative difference is split into changed
shared radial modes, added radial modes, and analytic boundary corrections.
No coefficient filtering or refitting is performed.

Runner: `scripts/sgb_radial_mode_audit.py`.
Report: `data/derived/sgb-radial-mode-audit-v1/report.json`.

## Replay Is Much Smaller Than Refinement

Maximum corrected original/replay22 differences in value,r,u,rr,ru,uu order:
[1.250e-14,3.303e-13,1.768e-13,4.649e-11,3.182e-12,2.784e-12].

Ratios of these maxima to22->26 differences range1.639e-5 to1.257e-4;
ratios to26->30 differences range1.212e-6 to1.805e-5. Thus this observed replay
variation is far too small to explain the refinement differences on these
probes. This is not a universal bound on numerical variability, and does not
clear the original failed fit replay.

## Changes Are Not Confined to Added Modes

Selected signed decompositions at x=.9991,u=.887 (physical fields H1..H4):

| Pair and quantity | Shared modes | Added modes | Total |
|---|---:|---:|---:|
| 22->26 H3 rr | -6.903e-7 | -7.646e-7 | -1.455e-6 |
| 22->26 H4 ru | -1.552e-7 | -3.898e-8 | -1.942e-7 |
| 26->30 H4 rr | 2.737e-6 | 8.570e-7 | 3.594e-6 |
| 26->30 H3 ru | -2.242e-6 | -3.829e-7 | -2.625e-6 |
| 26->30 H2 uu | -5.744e-7 | 1.425e-9 | -5.730e-7 |

Boundary corrections vanish for H3/H4 here. The H2 uu correction difference is
1.028e-12, negligible compared with its shared-mode term. Merely removing new
radial modes would leave substantial changes in already-present modes; it is
not supported as a cure by this decomposition. Attribution is algebraic and
does not establish the underlying cause of the changed fitted coefficients.

Mode sums reconstruct independently evaluated spectral derivatives and the
full corrected differences to within2.946e-90. Initial execution and numerical
`--verify` both pass. Tiny differences from the previous diagnostic numbers
reflect subtraction before conversion to binary64 rather than after it.

## Coverage Observation and Next Control

Inspection of the actual dense training cache shows radial x range
[0.010262352136580832,0.9897376478634192]. The largest derivative-difference
probe x=.9991 is beyond this training coverage, although boundary conditions
are imposed at the horizon. This makes insufficient near-horizon equation
coverage a testable hypothesis, not a confirmed explanation.

Next audit source/operator accuracy at proposed additional near-horizon
training layers before a fixed-degree matched fit with expanded coverage.
Keep existing holdouts out of training, freeze weights and boundary formulation,
and compare against all retained baseline outcomes. Do not infer a physical
signal from the numerical discrepancy. No metric qualification/new physics.
