# Nondegenerate reference diagnostic: separate follow-up

The first heat-reference report failed its fixed/moving reference gates:
its chosen periodic perturbation had fixed-reference derivative about
-1.96e-17, failing the declared discriminating-target threshold1e-6.
Relative errors divided by that near-zero value are meaningless. Preserve
that report, code and protocol unchanged; this is not repaired evidence.

For a new diagnostic add .2 times the identity to that same metric
perturbation, leaving J and the heat scale unchanged. This constant metric
component has delta L=-.2 L at the flat base; since -L is nonnegative,
delta H and delta C give a nonzero positive variation of Tr(AC), hence
a nonzero negative fixed-reference target. The prior nonconstant variation
has zero target but remains present to test noncommuting terms.

Use the same Gaussian formulas and equal central metric/coupling steps
.001,.0005. Target magnitude >1e-6; fine fixed-reference relative error
and moving-reference normalized residual <1e-4. Covariance tangent error
<1e-6. Save a different report with fresh full replay. This finite matrix
test establishes the reference distinction only, not the physical choice.
