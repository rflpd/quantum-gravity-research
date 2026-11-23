# Curved Heavy-Field Evidence Gate

The three retained primary papers were converted to text locally and checked
for the equations/concepts that determine whether they can supply the missing
black-hole response.

## Result

All declared source markers were found. The sources provide:

- local large-mass renormalized stress tensors from DeWitt--Schwinger/Gilkey--
  DeWitt coefficients;
- functional metric variation and reduced-order semiclassical background
  backreaction;
- Schwarzschild and Reissner--Nordstrom specializations, plus a Kerr--Newman
  local tensor inventory.

They do **not** provide the required causal finite-mass response
`delta<T_ab(x)>/delta g_cd(x')` for gravitational perturbations on a specified
black-hole quantum state. One source explicitly omits the quantum state in its
large-mass RSET, another treats particle creation as a nonlocal effect outside
the local approximation, and the Kerr--Newman paper presents QNM use as a
future application rather than a computed shift.

This is a meaningful route selection: we can use these sources to audit local
heavy-field background corrections and their conservation/scaling, but must
keep the physical QNM correction null until a retarded kernel is supplied.
No new physics claim is made.

The first source-controlled calculation now transcribes the Schwarzschild
`m^-2` RSET from Eqs. (7)--(9) of 0901.2746v1. Its exact conservation residual
is `0`, and its horizon condition `T^t_t(2)-T^r_r(2)` is also `0` for arbitrary
`xi`. The source's surface-gravity numerator is `-37` at minimal coupling and
`-9` at conformal coupling, so both published corrections are negative in
that control. This validates a local background-source branch only.

## Reproducibility

```bash
python3 scripts/audit_curved_heavy_kernel_sources.py
python3 scripts/audit_curved_heavy_kernel_evidence.py --run
```

The evidence JSON records every PDF hash, marker phrase and extracted-text
line location. The acquisition ledger is in
`data/derived/curved-heavy-kernel-v1/`.

Pinned PDF hashes:

```text
matyjasek_tryniecki_0901.2746v1.pdf
97aaa1dd8bbf5ad88264d579ddb3b9f78b48349561f7926e2baf7ee1e634395e
belokogne_folacci_1404.7422v3.pdf
44733180614fbf03e5adef07f5d47452162f3f920fc42ee351d108e9daf6213c
taylor_hiscock_anderson_gr-qc_9911119v1.pdf
e132f72265c296865f9b385d6445ea910cea29a2f2c92d9e95ded988e619d2d7
```

Evidence report: `data/derived/curved-heavy-kernel-v1/evidence.json`, SHA256
`4102770db8e76fa8d239357fb9d23b164cf3563e09159aa2c036bad8997b619b`.
Evidence script SHA256:
`26d29178c56ed49917af4a520cbc912de0b7744f348e35b61d6ab87e564b02a0`.
Local RSET control: `data/derived/matyjasek-rset-v1/report.json`, SHA256
`c9a3f90cf7f7acd764ca0be11cd4f76ede2936d00c53feff8c275d71ea6ae684`.
