# Conditional String Phase Information in Reflected Packets

September 30, 2026. The [frozen protocol](cigar_packet_information_protocol_20260930.md)
has produced a quantitative, conditional constraint: after unknown overall
phase and travel time are removed, a coherent packet retains information
about the exact cigar phase, but reflection loss strongly limits it. Of
the three bands tested, the middle band carries the most information at
each of k=4,5,8. This is not a global optimization or a new-physics discovery.

The calculation assumes a passive Gaussian weak-probe channel around a
bosonic string background. Neither that embedding nor a stable global
string Hartle-Hawking state has been derived here. Those limitations are
more important than the numerical error bars below.

## Observable and Entanglement Boundary

The on-shell probe and reflection amplitude are specified in the protocol.
The outgoing excess mean is sqrt(N)*R(E)*f(E), while both incoming thermal
ports have occupation n(E)=1/[exp(2*pi*E)-1]. Their passive mixture retains
that same thermal occupation. N counts INCIDENT excess probe quanta.
It does not condition on photons or strings that successfully return.

For a local statistical change in the coefficient lambda of the exact
string phase, the nuisance-projected information per incident quantum is

```text
I_eff/N = 4 min_(a,b) integral dE W(E) [theta(E)-a-b*E]^2
W(E) = |f(E)|^2 |R(E)|^2 / [2*n(E)+1].
```

The statistical interpolation is not a family of crossing-consistent CFTs.
Removing the exact phase gives a comparison approximation, not another
consistent theory claimed as an alternative to string theory.

An ideal phase-tangent homodyne measurement has mean derivative
sqrt(2*N)*|R*f|*(theta,1,E) and variance n+1/2 at each frequency. Its
classical Fisher matrix therefore equals the displacement quantum Fisher
matrix used here. Projecting away the last two score functions gives the
displayed result. This identifies an ideal local readout, not a constructed
apparatus. It requires phase calibration and suitable packet-mode access.
Local oscillator energy, capture loss, timing resources and backreaction
are not charged to N. No finite detection significance has been computed.

The equilibrium thermal noise can be purified by entanglement with
unobserved modes, but the computation uses only the reduced output. It
does not reconstruct their entanglement or an interior geometry. The
connection established is between a string black-hole scattering model
and accessible quantum information under the stated channel assumptions.

## Numerical Results

Here I/N is dimensionless information about lambda, not fractional GR
deviation, and E is the source's dimensionless energy.

| k | Energy band | Reflected excess fraction | I/N |
| --- | --- | --- | --- |
| 4 | 0.1 to 0.5 | 0.572878 | 6.13996e-8 |
| 4 | 0.3 to 1.0 | 0.152658 | 7.02186e-7 |
| 4 | 0.8 to 1.8 | 0.00819355 | 3.58417e-7 |
| 5 | 0.1 to 0.5 | 0.547067 | 8.96123e-9 |
| 5 | 0.3 to 1.0 | 0.133216 | 9.69846e-8 |
| 5 | 0.8 to 1.8 | 0.00583001 | 4.67822e-8 |
| 8 | 0.1 to 0.5 | 0.515045 | 2.57240e-10 |
| 8 | 0.3 to 1.0 | 0.112123 | 2.53189e-9 |
| 8 | 0.8 to 1.8 | 0.00384302 | 1.07354e-9 |

Ignoring absorption exaggerates the high-band forecast by factors
191.483, 297.197 and 509.047 at k=4,5,8. Removing ALL thermal noise
exaggerates the low-band forecast by about 1.456. These are different
changes to the model and must not be conflated with a vacuum horizon input.
The audit separately retains the thermal incident covariance but sets the
horizon environment to vacuum; its optimistic factors are 1.10003,
1.04477 and 1.00214 in the three audited cases.

Flux, shell and equilibrium checks pass; maximum gamma-amplitude versus
hyperbolic flux discrepancy is 1.777e-14. The specified internal free-boson
sectors give total matter central charge 26 at the three main levels.
That check is necessary, not sufficient evidence for a stable vacuum.

All nine cases pass 128/256-node refinement, with maximum relative change
7.728e-14. Six focused tests pass. A separate 40-digit mpmath implementation
uses the raw log-gamma phase and moment-matrix subtraction, rather than the
primary series and weighted least-squares implementation. Its three cases
(k=4 low, k=5 middle, k=8 high) agree within 8.305e-14 relative. This
independently checks selected arithmetic, not the Gaussian physics.

The finite-Fock spectral SLD calculation verifies the thermal displacement
factor 4/(2*n+1). The largest cutoff-96 relative discrepancy is 5.552e-16;
at n=2, cutoff 48 has error 8.469e-8, retained as a truncation control.
A two-port unitary completion has maximum residual 2.221e-16. Existence
of that completion does not prove that real string dynamics selects it.

## Constraints and Challenges

With two frequency samples, two free affine phase parameters absorb the
entire signal: information is zero to roundoff. A three-frequency fixture
retains nonzero phase curvature. A fully frequency-dephased input is
phase-blind; its density matrix is unchanged. Randomizing only a common
global phase is NOT the same operation and was not claimed to remove all
relative-frequency information.

At fixed finite band, our conditional model gives I/N proportional to
k^-6 at large k after affine subtraction. The middle-band asymptotic
coefficient is 0.000215962743257356. Scaled finite-k coefficients approach
it with relative errors 10.6410%, 5.15773% and 2.53961% at k=80,160,320,
passing the predeclared 5% gate at 320. The high-k points are formal cigar
level continuations; the explicit free-boson internal completions above
were only supplied for k=4,5,8. This is not a forecast for astronomical GR.

An additional audit, scoped after the primary calculation, adds a receiver
phase nuisance with exactly the signal's frequency dependence. The middle
k=5 information drops from 9.69846e-8 to 9.010e-36 (numerical zero).
Analytically the degeneracy is exact. Thus the result is identifiable only
relative to independent instrument/source phase knowledge. The allowance
of arbitrary unknown dispersion invalidates the positive local information
claim; more samples alone cannot fix that degeneracy. No finite calibration
error tolerance or global hypothesis test has been established.

## Known Work and Remaining Physics

[Jafferis and Schneider](https://arxiv.org/abs/2104.07233v3) supply the exact
bosonic reflection factor, spectrum and Lorentzian continuation. Those
inputs and phase effects are not our discoveries. The earlier supersymmetric
phase convention cannot be substituted by changing k-2 to k without checking
the spectrum, physical vertex and operator map.

[Ganaie, arXiv:2608.18162v1](https://arxiv.org/abs/2608.18162v1), submitted
August 15, 2026, provides related calibrated Gaussian scattering-port work.
Selected passages of sections 4-6 and appendix F were read. It studies
control ordering in different black-hole backgrounds; its receiver and
backreaction analysis do not validate our cigar implementation. The bounded
literature check has not established novelty for our conditional information
formula or its large-k scaling. Treat this as a proposed model-specific
application of known estimation methods until a thorough comparison exists.

The main physical gaps are the Gaussian string-channel embedding, background
stability, extra inelastic channels, global state construction, finite-time
receiver and source calibration. A bosonic tachyonic background cannot be
assumed to support arbitrarily long equilibrium experiments. Total central
charge and an on-shell vertex are not substitutes for stability or a GSO
projection in a supersymmetric model.

## Decision and Next Batch

Do not scan more bands or refine the present information numbers. First
audit whether a stable supersymmetric cigar completion has a physical,
GSO-allowed probe sector supporting an analogous calculation. Derive its
mass shell and incoming/outgoing phase conventions from primary sources.
Do not assume the convenient massless bosonic probe survives that change.
A gapped probe can require an additional radial-origin phase nuisance
proportional to momentum, independent of the time-origin nuisance E.

In parallel conceptually, determine what weak-coupling quadratic dynamics
does and does not justify about the passive channel and thermal companion
input. Do not label a mathematical Stinespring completion a derivation from
string field theory. The next deliverable is a sourced physical acceptance
or rejection of that extension, including any thresholds or missing sectors,
before another sensitivity calculation. The full goal remains open.

## Reproduction

System python3 uses NumPy 1.26.4, SciPy 1.11.4 and mpmath 1.2.1.
No installation or astronomical download was needed. The new related-work
PDF is 825949 bytes; both source PDFs are hash checked by the calculations.
Both report verification commands completed with exact replay. The six new
packet tests and ten preceding worldsheet tests pass together (16 selected
tests, not the full research suite). All execution sessions are terminal;
there is no outstanding background calculation from this batch.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/cigar_packet_information.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_cigar_packet_information.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_cigar_packet_information.py -v
```

| Artifact | SHA-256 |
| --- | --- |
| data/derived/cigar-packet-information-v1/report.json | db6cced0a390dab366eecd5ec2092fde08ba7c514bc8a1746b58a18027a765ae |
| data/derived/cigar-packet-information-v1/audit_20260930.json | c703ac924edf3013d9dea0e72de208dbd77bec16b38b6542ae27812f1a5c3eb0 |
| scripts/cigar_packet_information.py | 05470eb21761611a00c7067cf4af19522482f83f6f96aedb1bfe146cda3ea1d6 |
| scripts/audit_cigar_packet_information.py | 47cef137cf258bd8e3e0c940e9ac46267ca1ca346699970ff11f0782950999a5 |
| docs/cigar_packet_information_protocol_20260930.md | fb791515f47e704c2d9fc45a5fcfe71ed04737437a38bd4169d15baf817ead49 |
| data/raw/cigar-packet-information-v1/2608.18162v1.pdf | 66658b8d5f20bd487d47984dc54224ee555ad363a6c6b5381dd0785d814bd8bf |

No observations, new particles, modified GR, interior reconstruction or
many-worlds evidence have been obtained in this batch.
