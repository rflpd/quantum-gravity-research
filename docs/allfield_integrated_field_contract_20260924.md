# Integrated explicit field-response contract

Use generic invertible Euclidean F,D,H,R,V from allfield_matrix_response.fixture.
Hold raw D,H,R and the metric fixed. Integrate K(F +/- epsilon V) with
exp(-t)/t^3, then form the central field difference. Include every retained
operator, determinant, and existing curvature subtraction; no loop prefactor.

Before execution:50digits,t panels[0,.01,.1,1,5,20,60]. Four settings
(t order,u order,epsilon): (16,16,1e-4),(24,16,1e-4),(24,16,5e-5),
(24,24,5e-5). Separate plus/minus panel jobs, plus60..90 tail at fine settings:
50 tasks,32 single-native-thread workers.100GiB disk reserve,1MiB output budget,
no downloads/installations/deletions. Retain source/contract hashes and values;
refuse overwrite. Preserve any failures without changing tolerances.

Require separate t-order,u-order,epsilon changes<1e-6 normalized by
max(1,|fine response|); tail<1e-18 and imaginary<1e-30 on that scale.
This is convergence of one integrated raw C_F direction, not a mathematical
proof that variation commutes with an improper integral. Finite sums commute
with finite differences automatically, so their agreement is NOT an independent
physics test. Do not report a complete integrated current from this result.
