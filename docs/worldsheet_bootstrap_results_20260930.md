# Worldsheet Bootstrap and Reflection Map

September 30, 2026. The [frozen protocol](worldsheet_bootstrap_protocol_20260930.md)
passed. The integral-evaluated three-point coefficient satisfies both
degenerate-field shift relations with explicit normalization. A periodic
modification that passes one relation fails the other at the selected
generic parameters. This is a known CFT consistency benchmark, not new
physics and not a constraint on arbitrary states of that CFT.

## Executed Checks

There are eight coefficient-shift settings, each evaluated at 30 and 45
decimal digits. Maximum relative shift discrepancy is 3.716e-29, and the
normalization-independent comparison between momentum triples differs by
at most 3.735e-29. Precision refinement changes ratios by at most 3.653e-29.
Five focused tests pass. Symmetry and continuation controls pass, including
a point outside the defining integral's original convergence strip.

Upsilon was evaluated by a geometrically summed double lattice with a
finite subtraction, NOT by the tested shift recurrences. Changing the
subtracted set changes the outside-strip result by 1.521e-36, far below
the frozen 1e-16 threshold. This is independent evaluation of the identity's
two sides, not independent validation of the underlying string model.

The nonfactorized, symmetric trial multiplier in the protocol preserves
the b-shift to roundoff. Its inverse-b shift relative discrepancies are
0.0391876 and 0.0204068 at b=0.8, and 0.0434999 and 0.0285616 at
b=2^(-1/4). At b=1/sqrt(3), the inverse shift is three times b; both
relations therefore leave it unchanged, as the test confirms. This does
not establish full crossing or a physical alternative at the rational level.

## Normalization Is Part of the Result

For the literal integral-normalized coefficient in the protocol,

```text
C(a+b,c,d)/C(a,c,d) = b^(-2*b^2) G_b
C(a+1/b,c,d)/C(a,c,d) = b^2 G_(1/b).
```

Omitting these algebraically derived constants gives relative discrepancies
between 0.277704 and 0.36, not quantum-gravity deviations. The constants
were derived before execution, not fitted. Ratios of the relation evaluated
at different triples cancel them and provide an additional check.

The printed nu symbols in equations surrounding 64 cannot simply all be
set equal to one while retaining the printed integral normalization. Full
reconciliation of their coupling conventions remains open; this run tests
the explicit mathematical coefficient and the two momentum-dependent
constraints, with its constants stated. The typeset source page 14 was
visually checked against the extracted formulas. Do not silently repair
the source or claim a discrepancy is new physics.

## Reflection Extraction Contract

The following algebra and settings were recorded after the shift run but
before the separate reflection calculation. They are not retroactively
part of the frozen shift protocol.

Let a be the first momentum and define

```text
u = 2*a-b, z=b*u, X=(a+c-d)/b, Y=(a+d-c)/b
r_C = C(a,c,d)/C(b-a,c,d).
```

Using U(Q-x)=U(x) together with the two shift identities gives

```text
r_C = b^(2-2*z) gamma(z) gamma(X) gamma(Y) / gamma(u/b)
F_from_C = b^(2-2*z) gamma(X) gamma(Y) /
           [z*gamma(u/b)*r_C]
         = Gamma(1-z)/Gamma(1+z).
```

The last equality is the proposed extraction check, evaluated with C from
the independent integral and ordinary gamma factors from mpmath. It holds
in this explicit normalization and away from poles; analytic continuation
is needed at singular arguments. This is a reflection coefficient identity,
not an independently executed worldsheet moduli or position-space integral.

Choose b=0.8 and 2^(-1/4), a=b*(1/2+0.15i), and spectator pairs (c,d)
from the two triples in the protocol. Work at 40 digits. Require relative
agreement with F and spectator independence below 1e-16; check |F|=1 on
this Euclidean continuum. Preserve any failures. No scan or fitted phases.

For mapping to the bosonic cigar use J=a/b, j_T=-J,
k_cigar=2+1/b^2, and t_T=-1/b^2 as in Teschner section 4.4. Then
t_T^(-1)*j_T*(j_T+1)=-J*(J-1)/(k_cigar-2) and
t_T^(-1)*(2*j_T+1)=(2*J-1)/(k_cigar-2)=z.
This matches the nonperturbative gamma factor in equation 2.25 of
[Stringy ER=EPR](https://arxiv.org/abs/2104.07233v3), with nu=1.
The source's earlier sign conventions for t must not be mixed blindly
with section 4.4. Calibrate by the conformal weight as above. The complete
coset reflection amplitude has other gamma factors and operator-basis
normalizations; F alone is not that full amplitude.

## Reflection Result

All four reflection extraction cases pass. Maximum relative difference
from the direct gamma ratio is 1.960e-37. Changing the spectator momenta
changes the extracted result by at most 6.087e-38. Casimir and gamma
argument mappings agree at the working precision. For the chosen
J=1/2+0.15i, the factors are approximately 0.97674448+0.21440666i at
k_cigar=3.5625 and 0.97194923+0.23519074i at k_cigar=2+sqrt(2).
Their unit modulus is a Euclidean-continuum check, not a claim that
Lorentzian black-hole reflection loses no flux.

The audit uses the same integral implementation but a different relation
and new momentum fixtures. It is not a second implementation of Upsilon
or an independently proved CFT. No full position-space reflection integral
or coset Fourier transform has been executed.

Reflection report: `data/derived/worldsheet-bootstrap-v1/reflection_map_20260930.json`,
SHA-256 `5534e6b22d78a4389b6e0e52c599e9f9725a16ff736b07530203bbe7cf8aedb3`.
Audit script SHA-256:
`701d3b01ec9a1e0395078b8bd81135833948f75003669b40cccaa91a767d54d0`.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_worldsheet_reflection_map.py --verify
```

## Physical Interpretation

These checks constrain a proposed change to THEORY DATA when the operator
normalizations and degenerate OPE inputs are held fixed. They do not rule
out states formed by applying a unitary to one side of a TFD. Arbitrary
state phases can leave the theory's OPE coefficients unchanged. Conversely,
a field redefinition changes coefficient conventions and external operators
together; testing only one side of that transformation would be misleading.

Do not conclude that bootstrap fixes a purification, proves a smooth
horizon, or supplies evidence for many-worlds. A full state/observable map
is still needed to connect the tested reflection factor to horizon
correlations. This distinction changes the next physical calculation.

## Next Physical Calculation

Close numerical refinement of these bootstrap identities. Move to a
finite-band scattering experiment defined within the bosonic cigar model,
not an assumed phase deformation of the HH state. Before a sensitivity
calculation, derive the full reflected channel with the n -> iE continuation,
incoming/outgoing flux conventions, on-shell condition and specified
internal CFT state. Include the unobserved horizon channel: selecting only
reflected events must not hide a small success probability. Thermal HH
background noise cannot silently be replaced by vacuum loss.

The question is whether the string-sensitive phase is distinguishable
from the same model's perturbative reflection result using finite packets,
after removing unknown overall phase and relative travel time as nuisance
parameters. A residual phase curvature by itself is not a detector model.
Use a calibrated coherent or ancilla-assisted probe and calculate the
accessible information or distinguishability per INCIDENT probe. Check an
incoherent energy mixture as a phase-blind control. The comparison without
the exact string factor is an approximation diagnostic, not a new
crossing-consistent alternate CFT.

The next batch must either specify a defensible channel and its physical
observable, or identify exactly why the available scattering amplitudes
are insufficient. Do not replace missing channel/state physics with more
gamma-function precision. A full derivation of Lorentzian worldsheet state
preparation is not claimed by this proposal.

Preliminary prior-art screening on September 30, abstract-level only:

- [Stringy Horizons and UV/IR Mixing](https://arxiv.org/abs/1506.07323v1)
  already studies the exact cigar reflection factor and its time-domain
  interpretation. A stringy time delay alone is not novel.
- [Fisher Information of a Black Hole Spacetime](https://arxiv.org/abs/2207.12226)
  studies detector-based metrology in AdS and BTZ, rather than establishing
  our proposed cigar reflection protocol.
- [Order-Sensitive Quantum Distinguishability in Hawking Greybody Scattering](https://arxiv.org/abs/2608.18162v1),
  submitted August 15, 2026, is directly relevant recent work on calibrated
  phase-sensitive control, attenuation and black-hole quantum channels.
  Its full methods and assumptions must be read before any novelty claim.
- [Quantum Fisher information matrix and multiparameter estimation](https://arxiv.org/abs/1907.08037)
  is a methods reference for nuisance parameters and attainability, not
  independent gravitational evidence.

These references have not been archived in this batch and their results
have not been reproduced. This search does not establish novelty or exhaust
the literature. The active research objective remains incomplete.

## Provenance

Source: [Teschner, hep-th/9712256v2](https://arxiv.org/pdf/hep-th/9712256v2),
archived as `data/raw/worldsheet-bootstrap-v1/9712256v2.pdf`, 297497 bytes,
SHA-256 `9939add0a5823a432fdcd0c6a36e033780365304e4a628d052cbb52e7ade2cfc`.
Receipt includes retrieval time and exact URL. No packages installed.
Both the bootstrap and reflection reports were replayed exactly with their
verify commands. The combined `test_worldsheet*.py` selection passes all
10 tests (five from this bootstrap batch and five from the earlier
reconstruction gate). This is not a run of the entire research test suite.
All calculation and verification processes exited successfully; no job is
left running. Free disk remains approximately 102 GiB.

Bootstrap report: `data/derived/worldsheet-bootstrap-v1/report.json`, SHA-256
`addc32a421736d8d02c6ea61ee4a28ead85829fe57be2ab353df85bfd43c8b02`.
Script: `scripts/worldsheet_bootstrap_control.py`, SHA-256
`9498876271c90bd18695f4098e2ef86bfece803505266182cba50efcf41790f5`.
Frozen protocol SHA-256:
`ace04155468ee2e6928db01ed127a477f0f25cdb12a612455d9bbb34326cd334`.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/worldsheet_bootstrap_control.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_worldsheet_bootstrap_control.py -v
```
