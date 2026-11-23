# Actual Two Leg Slab: Next Prospective Experiment

October 9, 2026. Follow the fixed-response and response-jets results.
The latter's eps=.04 source derivative failure remains unresolved and
must be cited in the output. Choosing eps=.08 here is a fixed-regulator
development test, not removal of a failed case or a reduced final goal.

## Fields and Identity

Use A0=int_cap U_W:H[F] and R0=-int_D U_C^eps:H[q_A], exactly the accepted
cap and D=compact_pair.BOX. Let the observation slab V equal D, eps=.08.
No advanced window, scalar-only regulator, homogeneous replacement or
dropped source/observation face. Independently compute Q_A=L A0 and
Q_R=L R0 with the covariant tensor operator. Save values and first jets.

Evaluate the full five-term W current and the independent two volumes:

```text
I_A = int_V A0:Q_R, I_R = int_V R0:Q_A,
sum_all_6_observation_faces int W(A0,R0) = I_A-I_R.
```

Also evaluate int_D A0:H[q_A], retaining its previously verified value
as an independent exchange check. The directed lower time face is minus
the future-oriented initial current. On that same lower face compute
W(A0,H[q_A]) independently and their difference; do not assume the finite
initial mismatch vanishes. With k=3G/sqrt(2), physical current/G is
9/(64pi) times W and exchange/G is -9/(64pi) times its volume. The sourced
identity alone does not equate the initial current with the exchange;
terminal/lateral currents and the original kernel defect remain required.

## Controls

Start observation orders8 and12 with cap10/panel18/prepared96,
source integration28, probe1024 and step.001. At the same order12 nodes
independently change source integration to20, probe to768, and step to.002.
Retain nodewise field/first-jet/operator differences for both legs where
changed, normalized to the finer tensor norm (floor1e-20). Do not mask
an inaccurate operator behind a small integrated contraction. Compare
all individual face currents as well as the two volumes and their sum.
Track TT residuals on all observation nodes. Source/probe changes do not
change A0; the step change affects both legs. Existing cap controls are
grouped finite controls, not independent rigorous preparation bounds.

Require identity and integration/face changes <1e-4 on the common scale
max(abs(I_A),abs(I_R),abs(sum faces),1e-20); require independent nodewise
field/jet/operator changes <1e-4 and normalized TT residuals <1e-5.
Save all failures and separate gates. Two observation orders do not give
a rigorous error certificate. If they fail, diagnose rather than increase
orders without a new prospective decision. Check selected sample nodes
with the independently differentiated volume route already implemented.

Source and cap quadrature data can be prepared before worker creation
and shared read-only to avoid duplicate setup. Every replay must rebuild
them from the frozen inputs. Use up to32 workers without nested BLAS
threads. Retain actual node jets needed to reconstruct contractions and
currents, not only scalar error summaries. Full replay and bounded internal
review are required before accepting this finite identity.

No claim of eps=.04 qualification, cutoff removal, physical entropy,
complete same-order matter/surface/reference accounting, demonstrated
state map, unfitted full replica agreement or novelty follows from this
experiment. All full reconstruction requirements remain unchanged.
