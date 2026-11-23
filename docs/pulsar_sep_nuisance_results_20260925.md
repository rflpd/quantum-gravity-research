# Frozen nuisance batch: two directions unqualified

## Execution and integrity

The frozen 109-case batch completed in 104.626 seconds with up to 32
independent workers (one native thread each). All cases exited zero.
The zero-control residual file is byte-identical to the frozen Boost 1.55
baseline. The independent audit verifies all recorded output and input
hashes, the complete case set, native fitted-parameter mapping, native
shifts with a long-double rounding allowance, and unchanged unselected
fitted parameters. All 12,474 rows remain finite and preserve index, SAT,
frequency, pulse count, and positive errors. BAT changes are permitted by
the protocol; the largest recorded change is 1028.163 ns.

## Frozen screening outcome

25 of 27 columns pass the predeclared heuristic checks. Two fail:

| Parameter | Derivative disagreement | Even/odd at h=1 | Even/odd at h=0.5 |
| --- | ---: | ---: | ---: |
| oman | 0.014179% | 1.625476% | 0.812130% |
| quadrupole7 | 1.069068% | 0.929782% | 1.721151% |

The maxima were 1% for derivative disagreement and both even/odd ratios.
Both columns pass the small-step signal-norm minimum. The quadrupole7
name is an RN_PL noise-model alias, not an active physical quadrupole.
These checks are screening heuristics, not rigorous numerical error bounds.

No columns were dropped, no steps tuned, and no full nuisance projection
performed. No parameter constraint or new physics follows. The historical
published-residual reproduction still fails its frozen acceptance gates.
The raw SEP response cannot yet be interpreted as identifiable sensitivity.

## Reproduction and next action

- Frozen execution: `data/derived/pulsar-sep-nuisance-v1/checks.json`.
- Independent audit: `data/derived/pulsar-sep-nuisance-audit-v1/checks.json`.
- Audit implementation: `scripts/pulsar_sep_nuisance_audit.py`.
- Tests: `tests/test_pulsar_sep_nuisance_audit.py` include synthetic linear,
  zero, weak-signal, quadratic and cubic rejection controls and full replay.
- Run read-only replay through the tests; the audit CLI refuses to overwrite.

The first audit attempt completed numerical checks but failed while hashing
its own source because a string was passed to the Path-based digest helper.
It wrote no result directory. The corrected attempt completed successfully;
neither evaluator output nor frozen protocol was changed.

Verification: all 69 pulsar SEP regression tests passed in 29.962 seconds
(`.venv/bin/python -m unittest discover -s tests -p 'test_pulsar_sep*.py'`).
Passing regression tests includes correctly retaining the failed scientific
qualification; it does not convert that failure into acceptance.

Next inspect the exact RN_PL expression and the oman parameter mapping to
distinguish known curvature from numerical differentiation error. Where
possible derive an independently testable analytic noise response. Do not
repeatedly shrink steps to get a pass, drop difficult directions, relax the
criteria, or fit the historical residual mismatch. Any new experiment needs
a separate frozen protocol and independent validation. Preserve this failed
qualification as evidence. No evaluator workers remain running.
