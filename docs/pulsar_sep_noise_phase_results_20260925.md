# Analytic noise phase control

## Source-level derivation

Released `Fittriple-compute.cpp:343-383` maps quadrupole7 to phi3 in
the RN_PL noise delay. For the staged eight-element quadrupole vector,
the third-harmonic delay in microseconds is

    d3(t) = A1 * 3^(-gamma) * sin(3*f*t + phi3).
    d[d3]/d(relative shift) = A1 * 3^(-gamma) * scale7 * cos(3*f*t + phi3).
    d3(phi3+s)-d3(phi3) = 2*A1*3^(-gamma)*sin(s/2)*cos(3*f*t+phi3+s/2).

Here t is the barycentric relative arrival time in days, f is an angular
frequency as used by the code (no extra 2*pi), and s is the native radian
phase shift. The harmonic amplitude is 0.183987059953 microseconds.

The separate delay-domain diagnostic uses the existing BAT samples and
normalized inverse-error weights. It does NOT replay emission-time or
spin-phase arithmetic and is not a replacement full residual derivative.
It performs no fit and does not alter the failed qualification.

## Result

At exactly the previously frozen steps, +/-1 and +/-0.5 native scales:

| Diagnostic | Full timing batch | Analytic delay domain |
| --- | ---: | ---: |
| Derivative disagreement | 1.069068% | 0.000579112% |
| Even/odd at h=1 | 0.929782% | 0.355295% |
| Even/odd at h=0.5 | 1.721151% | 0.177647% |

The delay-only small-step signal norm is 0.0301795, close to the timing
batch's 0.0301874, but similar norms do not establish matching vectors.
Sinusoidal delay curvature alone does not reproduce the failed timing
screen. This localizes a question in the downstream timing calculation;
it is not a detection of unmodeled astrophysics or proof of a specific bug.

For oman, `Parameters.cpp:983-984` converts the value from degrees to
radians but retains its scale in native units. The native +/-1 step is
0.0257762075 radians, about 1.477 degrees, not 0.0258 degrees. Lines
1852-1871 use oman+delta_oman for the inner orbit and oman for the outer
orbit. Finite rotation curvature is therefore a plausible explanation
for its asymmetry, but no full timing derivative has yet established it.

## Next bounded experiment

Capture the unperturbed exact native pre-noise emission times, BATs,
spin coefficients, spin period and weights on the current Boost 1.55
baseline. Require byte-identical residuals before using instrumentation.
Replay only the third-harmonic phase perturbations at the SAME four shifts,
using stable delay differences and independent high-precision spin algebra.
For a change deltaT in emission time, the spin-phase change is exactly

    deltaPhase = (fspin/D + fspin1*T/D^2)*deltaT
                 + 0.5*fspin1*deltaT^2/D^2.

Retain the phase-zero term and actual weighted centering as implemented;
do not assume cancellation unless actual normalization proves it.
Validate both centered vectors and derivatives against native outputs.
This avoids subtracting large absolute phases in the independent replay.
Freeze the capture/replay protocol before execution. Do not substitute
the older Boost 1.83 phase capture as an exact current baseline.

Artifacts: `data/derived/pulsar-sep-noise-phase-diagnostic-v1/checks.json`,
`scripts/pulsar_sep_noise_phase_diagnostic.py`. Source/input hashes retained.
Two targeted tests passed: trig identity and saved-result replay.
No evaluator processes launched; no full nuisance projection or constraint.
