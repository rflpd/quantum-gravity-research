# Moving the signed input and checking intervals

26 December 2026. E116–117 use the [E111 conventions](einstein_spin_cost_20261226.md)
and [E115 finite tests](einstein_spin_control_20261226.md). Conditional on the
same E28 response estimates, moving the allowed external input closer to
the low band reduces the required variation for the finite test by a
factor exceeding 22. The example fails positivity. Milestone 1 stays open.

## E116

Keep 166·10¹⁸ scalars at t=11/4, allow signed inputs at |J|≤2 in (4,9].
At u=4.001, spin two gives response below −721 for the frozen fixed-count
witness and spin zero below −756 for the free-band witness. The scalar
probe includes the direct X moment. The near-unit caps used on [6,9]
do not extend to the larger domain. These are single-column checks.

The 19 continuous packets, 6 slacks and 10 representing weights in
einstein_relocate.py solve 35 equations. See the [independent calculation](../scripts/review/e116/FIRST_VERDICT.md)
for the exact parameterization, signs, margins, direct scalar error,
and proof that an exact solution exists. The trial with half-width 10⁻⁵
and margin 10⁻⁶ gave a negative weight at X=128/200. Freeze half-width
10⁻⁶ and margin 10⁻⁹. The referee found an underestimated norm caused by
comparing overlapping interval balls. Taking the maximum of upper
endpoints yields a defect below 4.932·10⁻⁷. Both calculations pass.

The packet variation is below 2.921·10²⁷ versus a necessary 6.54·10²⁸
on [6,9] at the same count. This compares only the exterior signed input.
Separately the E108 weighted Gram gives band variation below 1.493·10³⁸.
With the external packets and fixed scalars added, the total is below
1.494·10³⁸. This is within the E109 tail budget for t≥37.

## E117

Test each spin j=0,1,2 on (3+i/20,3+(i+1)/20] for i=0,…,19. Report mass
per signed spin divided by the integral of dt/√(t²−j²) over the cell.
The [analytical review](einstein_cell_table_referee_20261226.txt) covers
the generator and direct terms. E116 has no direct inputs in these cells.
The reserved spin-one interval (3.14,3.16] passes with normalized mass
above 7·10²². The full set fails in 21 cells.

| Spin | Negative cell indices |
|---|---|
| 0 | 2, 5–9 |
| 1 | 1, 5–9 |
| 2 | 2–4, 10–15 |

Every sign is separated from zero. The example cannot describe a positive
spectrum. The reviews share upstream assumptions and are internal.

## Replay

Follow AGENTS.md before running. Use the pinned bootstrap environment with
assertions enabled. Run from the root with scripts on PYTHONPATH.

```bash
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_relocate.py
python scripts/review/e116/review.py --compare
python scripts/einstein_cell_replay.py
```

For the two longer checks, rerun the guard before each and monitor
the watcher. The table generation and norm took 143 and 133 user CPU
seconds respectively on the host. Check agreement of bounds if library
versions differ.

```bash
work=$(mktemp -d)
python scripts/einstein_cell_table.py "$work/cells.json"
cmp "$work/cells.json" data/derived/einstein/spin-cells.json
python scripts/einstein_relocate_norm.py
```

## Unverified E118–119 search seeds

cell-candidates.json records floating grid outputs only. For each lower
cutoff and band choice, the first 60 multipliers are ordered by 3i+j.
The last multiplies the threshold. Recheck signs and enclose the complete
response including the direct term on each side of every discontinuity.
For input inside its own cell add the reciprocal of its reference width,
halved for j>0. The t=3 retained tip has no direct term. The reserved
interval was excluded from fitting and is now exposed.

For the fixed count, the primal indices 0–782 select positive packets,
783–1565 negative packets and 1566+q a slack for cell q. Within either
sign the first 483 use 161 nodes per spin on (4,9] with z from −1 to 1
in steps of 1/80 and the E116 map. Use the right limit at 4. The next
300 use 100 nodes per spin with 5 per cell, u=3+(4i+m)/80, m=0,…,4.
Use limits inside the chosen cell. The scale is 10²⁶ and the cell margin
is 10⁻⁶ in scaled units. Replace points by continuous packets and enclose
the new system before claiming feasibility. Check a different observation
without refitting. No bound or feasibility conclusion from these seeds.
