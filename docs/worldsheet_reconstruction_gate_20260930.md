# Worldsheet Amplitude Reconstruction Gate

September 30, 2026. This follows the completed
[phase controls](horizon_phase_results_20260930.md). The question is whether
screening pole data and elementary consistency identities can uniquely
reconstruct the string-sensitive part of a reflection coefficient. This
is a mathematical identifiability test, not a new string theory or a
counterexample to the full FZZ duality.

## Source and Model Boundary

Use the archived bosonic source
[Stringy ER=EPR, version 3](https://arxiv.org/abs/2104.07233v3), specifically
equations 2.25, 4.2-4.5 and 4.32. The exact reflection coefficient contains
the factor below, with z=(2j-1)/(k-2). This is NOT the supersymmetric level
convention used in the preceding phase calculation. Screening residues
lie at z=N for positive integer N in the two-point example. The continuum
j=1/2+iP maps to imaginary z; no finite positive integer N is a generic
continuum state. At N=1, j=(k-1)/2 is a spectrum endpoint, not a generic
normalizable discrete state.

The full reflection coefficient contains additional gamma factors and
normalizations. We test ONLY this factor and this pole family. We do not
claim to preserve every residue of the complete coefficient, the complete
operator algebra, crossing symmetry, or BRST constraints.

## Frozen Counterexample and Checks

Before numerical execution define, for real epsilon=0.1,

```text
F(z) = Gamma(1-z)/Gamma(1+z)
C(z) = exp(epsilon*sin(2*pi*z))
F_epsilon(z) = C(z)*F(z).
```

C is entire and nowhere zero, equals one at every integer, obeys
C(-z)C(z)=1 and C(z+1)=C(z), and has unit modulus at z=i*y for real y.
Consequently F and F_epsilon have identical simple screening poles and
residues, the same zeros, reflection identity and unit-shift recurrence:

```text
Res(F,z=N) = (-1)^N/[(N-1)!*N!], N>=1
F(-z)*F(z)=1
F(z+1) = -F(z)/[z*(z+1)]
|F(i*y)|=|F_epsilon(i*y)|=1.
```

Nevertheless their relative phase on the continuum is
epsilon*sinh(2*pi*y), with nonzero curvature. It is not a single reference
time shift. A comparison of magnitudes, residues and one shift identity
therefore cannot select this phase.

Execute at 60 decimal digits using mpmath. Freeze pole indices 1..6,
symmetric residue steps 1e-5, 1e-7, 1e-9, continuum y=0.05,0.1,0.2,
and complex z=0.2+0.15i,-0.3+0.2i,0.37-0.11i. Require identity errors
below 1e-45, finest residue relative errors below 1e-14, and improvement
under residue refinement. Require nonzero continuum phase and phase
curvature. Include the epsilon=0 case. No fitted parameters, downloads,
additional packages or large parallel scan.

## What Can Resolve This Ambiguity

The factor C has extreme growth off the physical contour: at
z=1/4+i*y, log|C|=epsilon*cosh(2*pi*y). A physically justified growth
condition could exclude it. None is assumed here without derivation.
Alternatively, if a separately derived second shift imposed a real
incommensurate period on an analytic ambiguity factor, its two periods
would generate a dense real subgroup; continuity and analyticity would
force that factor to be constant. Normalization would then fix it.
This is a conditional mathematical argument, not a claim that we have
derived that second shift for this string theory. Rational levels require
care; two commensurate shifts alone are insufficient.

Do not use an arbitrary extra shift or a chosen growth bound as a fit
constraint just to select the desired answer. The next physical task is
to derive the applicable bootstrap or state-preparation condition and its
normalization in the SAME model. Known gamma formulas used as fitting
targets do not count as independently reconstructing the dual description.

## Results

All frozen checks pass; five focused unit tests pass and exact report replay
passes. The largest identity error is 1.888e-61; the maximum relative error
in the finest symmetric residue estimate is 7.882e-18. All 12 residue
sequences improve at both refinements. At y=0.1 the amplitudes have the
same modulus but differ by 0.06704839982471175 radians. Removing the
low-frequency linear contribution leaves 0.00421654675291589 radians.
That subtraction is a phase diagnostic, not a replacement ambiguity
factor that would continue to preserve the original residue normalization.

This establishes nonuniqueness under the listed checks, not under all
string-theory consistency conditions. The analytic construction covers
every positive integer screening pole; the numerical test checks six.
Different phases are compared in a fixed asymptotic basis, and are not
yet detector predictions. An arbitrary basis redefinition could move
phases into operators; the full observable map is still required.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/worldsheet_reconstruction_gate.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_worldsheet_reconstruction_gate.py -v
```

Report: `data/derived/worldsheet-reconstruction-v1/report.json`, SHA-256
`13f98a967e3623512397d714ce9ee54d526ab735d9fc0dadcb69645780e1700c`.
Script SHA-256:
`1f3bb054890b201e274362998d005faf4d3198afd8c73525d8c84145ca64880f`.
The report pins the archived source hash and records mpmath 1.2.1 with
60-digit working precision. It refuses to overwrite an existing report.

## Physical Next Step

Primary-source follow-up identified an established way to supply the missing
constraints: [Teschner, hep-th/9712256v2](https://arxiv.org/pdf/hep-th/9712256v2),
sections 4.2-4.6, derives three-point functional relations from crossing
with two degenerate fields and extracts the reflection amplitude in
equation 66. The source uses a different spin convention, with reflection
j -> -j-1. It must be mapped explicitly before comparing formulas.
This is known bootstrap machinery, not a novel direction claimed here.

The next bounded calculation is to implement both source-derived shift
relations for the three-point coefficient, test an independently evaluated
Upsilon representation, and reject a periodic ambiguity that passes only
one relation. Track b versus b^2 in the incommensurability argument:
periods b and 1/b have irrational ratio only when b^2 is irrational.
Do not infer generic uniqueness at rational b^2 from a floating-point scan.
Then map the derived two-point reflection factor into the cigar convention,
including its normalization and operator basis. This adds an interaction
consistency test; another phase-only toy scan would not.

The source was read online on September 30; it has not yet been added to
the local source archive. Archive that exact version with a hash before
using it as an executed calculation input. This batch required no new
download. Full Lorentzian state continuation and a distinct physical
prediction remain open; the approved goal remains active.
