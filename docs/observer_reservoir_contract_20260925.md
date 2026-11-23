# Observer And Reservoir Contract

## Decision

The preceding cleanup turn verified storage records, not physics progress.
This batch read and retained two primary sources and excludes a direct use of
the 2013 gravitational-decoherence model as the missing observer transformation
rule for the Dirac model. Do not patch the jump operator or fit noise data yet.
The heavy-field prerequisite and ordinary-translation audit remain closed.
No new physics, independent validation or experimental constraint is claimed.

## Source Findings

[Martin-Martinez, Perche and Torres, 2006.12514v3](https://arxiv.org/html/2006.12514v3),
Secs. III-IV, Eqs. 15, 24-38: scalar interaction weight does not alone secure
foliation-independent evolution. Comparisons require matching initial/final
surfaces; spacelike interaction commutators control the time-ordering problem.
Pointlike detector results cannot automatically justify extended detector models.
This is a detector-model consistency requirement, not a derivation of the
Dirac entropic reservoir or a quantum-gravity signal.

[Anastopoulos and Hu, 1305.5231v3](https://arxiv.org/abs/1305.5231v3),
Sec. 3.2, printed p.12: after gauge fixing, the authors explicitly leave the
physical Lorentz transformation rule for the thermal-like environment unresolved.
Sec. 3.6, Eqs. 61-62: in their one-dimensional nonrelativistic limit, decoherence
is energy-basis dephasing. The noise parameter is not determined by Newton's
constant alone. These qualifications disallow treating that master equation
as a complete observer-covariant replacement for our Dirac jump.

Retained under `data/raw/observer-reservoir-sources-v1/`; `receipts.json` pins
versioned URLs, bytes, acquisition time and SHA256. Acquisition command:
`.venv/bin/python scripts/observer_reservoir_sources.py` (new output only).
PDF was read through `pdftotext -layout`; no source figures were used.

## Derived Clock-Rescaling Requirement

The following is our elementary change-of-variable calculation, not a new
physical law. Fix the same system, environment state, interaction and trajectory.
Only relabel time by t'=k*t with constant k>0. From d(rho)/dt=L(rho),

    L' = L/k; H' = H/k; lambda' = lambda/k

for a fixed dimensionless jump U in lambda*(U rho U^dagger-rho).
For a coupling A tensor B, hold A fixed and absorb the clock factor into
B'(t')=B(t'/k)/k. For a stationary bath correlation and its Fourier transform,

    C'(s') = C(s'/k)/k^2
    S'(omega') = S(k*omega')/k
    omega' = omega/k  =>  S'(omega') = S(omega)/k.

The spectral relation follows by substitution s'=k*s in the Fourier integral;
it is valid whenever the transform exists, or under a consistent distributional
prescription. Thus a rate derived from the same physical coupling rescales with
the clock. Holding the numerical bath spectrum fixed while rescaling the system
gap generally describes a different physical problem. Other conventions may
place the prefactor in A or the coupling strength, but must give the same L'.

This is a necessary clock-normalization check only. It neither treats arbitrary
boosts/foliations nor establishes that a Markov approximation commutes with those
operations. Rindler reanchoring in the previous audit additionally changes spatial
labels and the reference acceleration; a newly accelerated detector worldline
is not just this relabeling. No bath state is selected by this calculation.

## Requirements Before A New Physical Fit

Specify the physical field state and its correlation function; the observable
system/environment split; trajectory and clock; coupling, support and switching;
and the approximation errors in reduction to a master equation. Compare the
same events and observables under coordinate changes. A change of bath or
worldline must instead be classified as a different experiment. Symmetry alone
does not supply the unknown spectrum or a numerical decoherence prediction.

## Next Bounded Test

Search identified a directly relevant follow-up:
[Fahn, Giesel and Kobler, 2206.06397](https://arxiv.org/abs/2206.06397),
which constructs gravitational decoherence with relational observables, and
[Fahn and Giesel, 2409.12790](https://arxiv.org/abs/2409.12790), concerning the
one-particle sector and renormalisation. Only abstracts have been inspected;
neither is yet qualified as a solution to the clock-change question.

Next retain and read the first paper's clock choice and environmental state:
does it derive equivalence between different physical clocks, or construct a
gauge-invariant model for one specified clock? Then inspect the one-particle
follow-up only where needed to establish a controlled observable prediction.
Do not repeat known energy-dephasing tests or start a parameter sweep. A usable
outcome must either supply the missing transformation/observable contract or
identify a precise remaining assumption that prevents a physical comparison.
