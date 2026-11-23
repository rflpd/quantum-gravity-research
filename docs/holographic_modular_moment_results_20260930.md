# Physical spectral remainder envelope

September30,2026. SAME active quantum-extension goal. The previous turn
made progress by deriving a noncommuting finite-matrix bound. This turn
computes its controlling modular moment from the physical scalar spectrum,
not from arbitrary oscillator amplitudes. The continuum entropy transfer
and novelty requirements remain unproved; the goal is NOT complete.

## Result and its scope

The [frozen protocol](holographic_modular_moment_protocol_20260930.md)
derives the finite-state inequality

```text
|D-D2| <= M3 <= (1/2) K4^(3/4),
K4=Tr[(sigma^(-3/8) delta sigma^(-3/8))^4].
```

It uses standard Araki-Lieb-Thirring and Holder inequalities. The physical
scalar calculation expresses K4 as60 explicitly specified Wick pairings
of thermal two-point functions at modular quarter-period separations.
Every pair has a closed Fourier-Laplace evaluation. Exact subtraction of
internal contractions removes the vacuum trace contribution while retaining
the full state normalization. No fixed-frequency small-radius expansion
is used to normalize the state.

The resulting MODULAR MOMENT expression has an analytic uniform envelope
proportional to R^9 for0<R<=.08 at the tested time/center settings. This is
an unfitted algebraic estimate. It is not yet licensed as a bound on full
continuum D: that needs the operator-domain and limit identifications in
the [conditional transfer note](holographic_entropy_continuum_transfer_20260930.md).

| Time | Center | Radius | Half K4 to power3/4 | Ratio to existing D2 |
| --- | --- | --- | --- | --- |
| .5 | .7 | .08 | 1.660285e-7 | .352595 |
| .5 | .7 | .04 | 2.901349e-10 | .039532 |
| .5 | .7 | .02 | 5.521198e-13 | .004817 |
| 1.5 | .7 | .08 | 3.845664e-10 | .043769 |
| 1.5 | .7 | .04 | 7.206204e-13 | .005275 |
| 1.5 | .7 | .02 | 1.393288e-15 | .000653 |

The reflection center=-.7 at time.5 repeats the first three results; it
is a symmetry control, not new physical information. The last column is
a CONDITIONAL error diagnostic, not an observed entropy error or an
empirical measurement. Uniform envelope constants multiplying R^9 are
9940.72720542 and12.94705380 for the two distinct geometries. Those looser
constants cover the whole radius interval analytically, not just samples.

## Verification

Eight fixed gates pass. All105 eight-slot pairings were enumerated, with
60 surviving exact centering. The zero-angle limit S4=1796 agrees with
an independent graph count:516 from two double-pairs and1280 from
four-cycles. Direct physical spectral quadrature agrees with all9 closed
cross contractions to7.173e-8 relative or better across two fixed grids.
This is a cross-check; the analytic strip condition supplies convergence,
not the finite quadrature cutoff.

Independent thermal matrix traces match the finite-mode Wick expression
to9.835e-10 at occupation8 and6.662e-16 at occupation12. The entire bound
chain M3<=Tr|W3|^3/2<=K4^(3/4)/2 passes both controls. Their F amplitudes
remain arbitrary algebra checks; the PHYSICAL contractions above use the
gamma-function spectrum and measure dw dk/(2pi)^2 from1805.08782v3.

Twenty-three entropy tests and65 holographic tests pass in separate fresh
invocations. No tests establish an infinite-dimensional theorem.

## Retained replay defect

The original CLI replay failed with

```text
AssertionError: Type changed at /normalization
```

Its strict `type(a)==type(b)` check compared a deserialized Python float
to a fresh NumPy float64. There are64 such scalar paths. The frozen source
and report are unchanged. The separate `audit_modular_moment_replay.py`
round-trips the fresh result through the same JSON representation, then
uses the ORIGINAL structural and numerical comparison. It passes.
Regression tests reproduce the original failure and verify that this
canonicalization still rejects a changed physical value.

This was a validation-code defect, not a discovered physical discrepancy.
Future protocols must test serialize/deserialize replay with actual NumPy
outputs before freezing, rather than testing only Python float examples.
The audit receipt replay is exact; floating calculations are checked with
declared tolerances, not advertised as bitwise deterministic.

## Sources and frontier comparison

Three source PDFs were archived,958533bytes total, with byte/hash receipts:

- [Audenaert math/0701129v2](https://arxiv.org/pdf/math/0701129v2): Theorem1
  supplies the standard positive trace inequality; its PDF and text were
  read. Clean extraction.
- [Jencova1609.08462v4](https://arxiv.org/abs/1609.08462v4): section2.2
  identifies the state-relative Lp norm, and Proposition3.12 proves its
  contractivity under state maps. Relevant local text was read. Clean
  extraction. These are existing results, not our discoveries.
- [D'Angelo2609.07277v1](https://arxiv.org/abs/2609.07277v1), submitted
  September7,2026: abstract and introduction were read locally. It studies
  entropy bounds for equilibrium-state perturbations through stochastic
  positivity and renormalization. Its stated Minkowski massive-field,
  perturbed-KMS setup does not automatically cover our non-Gaussian AdS
  one-particle quench. It is a relevant frontier comparison, not authority
  for our missing theorem. Extraction retained the warning
  `Syntax Warning: Mismatch between font type and embedded font file`.
  The paper has not yet received a full theorem-by-theorem applicability audit.

Hiai1805.02050v1 Theorem4.1(iv)-(v) was separately read in versioned HTML
for the transfer note; PDF not archived in this batch. An initial guessed
v2 HTML returned404. The arXiv landing page established that v1 is the
available version, and that version was then read. No nonexistent version
is used as evidence. Search snippets were not used to establish the theorem.

## Provenance

Report: data/derived/holographic-modular-moment-v1/report.json
SHA256:6b0007ab9d367c4db16746ab3e462a1a03269b0e988b75438e8ed25010bb9b6b

Main code SHA256:
86d59ea10e221bb53cf29fb8a100184d6ebcae930c227ad6df5ca0b1e21f9333

Protocol SHA256:
9c381b1bcde690ac6b0531928b99ea156fd648a54eb1fff8084d1c02848d33ec

Source code SHA256:
123d9af515811eb9f5f96652dac7ddf4fcb8467c18b00ec25dcaed85b80f4c91

Source receipts: data/raw/holographic-modular-moment-v1/*.json.
Replay receipt: data/derived/holographic-modular-moment-v1/replay-audit.json.
SHA256:31256dd9383a9d7000c35de83898325217c7ae08a4acb2f5645c91b0c7dbb723
The receipt replay is EXACT and the canonical numerical replay passes.
All batch processes are terminal.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_modular_moment_replay.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
```

## Next action

Qualify the continuum transfer hypotheses, particularly whether the
centered modular Wick calculation is the actual L4 norm of the physical
normal-state difference. Use a shared observable algebra and consistent
state restrictions. Do not add another toy/grid campaign in place of that
proof. Then identify the continuum Hessian with the already computed D2,
and only then assess the entropy/geometric error statement and novelty.
No external replication, review, new physics, or final-theory claim.
