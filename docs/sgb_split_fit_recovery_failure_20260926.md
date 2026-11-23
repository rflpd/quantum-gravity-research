# Initial Split-Fit Recovery Failure

The first invocation of `scripts/sgb_split_design_fit.py` completed its
binary64 least-squares solve but failed inside parameter recovery:
`assert strings[0]==strings[1]` comparing80/100-digit evaluations serialized
to70significant digits. No fit report or solve-vector artifact was written
by that first script, because writes occurred after recovery. Its original
script is retained unchanged. The lost intermediate solution cannot be
claimed to have been reproduced exactly.

The v2 script saves solve vectors before recovery, retains all80-digit
disagreements, and requires100/120-digit agreement at the same70saved
digits. This increases working precision, not a relaxation of the output
comparison. Cancellation with nonterminating solution/column divisions is
a plausible explanation to test, not a physical anomaly.

The full matrix reconstruction remains a separate live verification task.
No metric or physical claim is justified by this failed first attempt.
