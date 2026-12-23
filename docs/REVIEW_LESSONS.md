# Physics review lessons

For the coordinating lead. Keep this answer key out of isolated review
briefs. Learning here means improving the workflow, evidence and retained
tests. We have no evidence of a change to the underlying model weights.

## Team and feedback

* The **lead** sets a falsifiable claim, checks overlap, freezes inputs
  and evaluates evidence against the best competing explanation.
* An **independent referee** receives the neutral claim and permitted
  inputs. Use the certificate skill. Return the first verdict, an explicit
  counterexample or a complete check, missing assumptions and exposure.
* A **literature reviewer** is useful if prior work could invalidate
  the premise or make the result redundant. Ask for primary sources
  and which hypotheses match. A separate **verification specialist**
  is useful for a different implementation or physical derivation.
  Use these assignments on demand. Multiple agents using the same
  method supply a shared line of evidence.

After a consequential miss, record the failed claim, keep a failing
example and a valid control, change the relevant skill, and replay.
Use fresh examples for transfer. Record the model and skill version when
known, task difficulty, cost limit and first verdict before feedback.
Measure missed invalid cases / invalid cases, rejected valid cases /
valid cases, and inconclusive cases / total separately. Require a
checkable reason for a correct answer. Compare like tasks under the
same budget. A copied answer or exposure to the key disqualifies a
blind score. Never treat a higher pass rate alone as improvement.

## 23 December 2026 — sign checks between samples

The P = 80 candidate appeared positive on the first mesh. It failed
at (Δ,J) = (10.04,10), where F < −0.0055. The old criterion could miss
intervals. Require coverage of continuous dimensions and a separate
tail argument, plus an independent sign check of the normalized vacuum.

Initial referee 1 rejected the coarse candidate with that point. Referee
2 independently found a valid normalization for the refined candidate
and checked the continuous endpoint. They saw optimizer metadata. Their
reviews are evidence for the claim, excluded from the anonymous score.
The lead checked the counterexample and a conservative normalization
separately. See the [pilot](finite_spin_pilot_20261223.md).

Updated both the triage and certificate workflows. A neutral packet
contains only the question, assumptions, observable, convention,
requested output and coefficient strings. The lead keeps the original
file and hash. For future candidates use a neutral path and fresh context.

```sh
python scripts/modular_spin_review_case.py INPUT.json > "$work/case.json"
```

### First transfer check

One fresh reviewer, same-skill trial, 40 CPU seconds budget. The two
cases share a base polynomial. They are a regression pair going forward.
The reviewer received neither prior results nor solver status. No
comparison cohort exists. The individual model version was not logged.

| Case | Construction held by lead | First response | Decision |
| --- | --- | --- | --- |
| A | Add 0.00005 to the first thermal coefficient, multiply all by 7 | Invalid, F(9,0) ≈ −0.00481682218 despite positive vacuum | Correct rejection |
| B | Multiply every original coefficient by 3 | Valid after scaling by 1/300, checked intervals and tail | Correct acceptance |

The lead separately reproduced both signs and checked B using the
original continuous bound (scaling by 3/300 leaves ample slack).
Missed invalid cases 0/1, rejected valid cases 0/1, inconclusive 0/2.
This is a baseline, insufficient to measure a trend or prove learning.

Packet SHA256 values in A,B order

    42734553b8c72abf7b365ce9654f8e507cf82e7b2aa264b4f6474dac0b959413
    929362171f98e8d2322d5990c313153c6f5172d8965e35c6b5a279b20ac7f3e6

Replay with python scripts/modular_spin_review_drill.py in the repo,
passing an existing scratch directory as its only argument. For future
measures use new cases, avoid fixed label order and include an incorrect
vacuum or a bad tail. Give feedback after saving first responses.
