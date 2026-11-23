# Mixed metric-electromagnetic weak-loop current

Date: 2026-09-24. Previous batch: progress in explicit curvature potential.
This batch computes a coupled second-variation component and compares its
divergence with a direct mixed-action expansion. It is not a physical flux.

## Defined problem

Use Cbar from `weak_loop_curvature_20260924.md`, with the common loop prefactor
removed, on flat metric eta and constant background F0. Let

    delta_1 g_ij = h_ij exp(p.x), delta_1 A_i=0
    delta_2 A_i = a_i exp(q.x), delta_2 g_ij=0
    f_ij = q_i a_j - q_j a_i
    C_cij = -delta_1 Gamma^e_ci F0_ej - delta_1 Gamma^e_cj F0_ie.

These are consistent local metric and potential jets, with f=d(delta A).
Real exponential derivatives avoid complex arithmetic; they are off-shell
algebraic probes, not propagating modes, dispersion relations or observations.
Flat constant F0 need not solve the full Einstein-Maxwell equations. The
off-shell identity being tested does not require it to do so.

The directly expanded mixed action coefficient B(p,q) is

    B = alpha R(h) * 2 F0.f
      + beta Ric(h)_ij * (F0^{ik} f^j_k + f^{ik} F0^j_k)
      + gamma R(h)_ijkl * (F0^{ij} f^{kl} + f^{ij} F0^{kl})
      - (partial_c f_ij) C^{cij}/15.

The last term is the mixed variation of -(nabla F)^2/30, not an optional
curvature-only approximation. R(h) is computed from the metric second jets.
No integration by parts is used to evaluate this mixed density.

The current is assembled independently from the boundary formula:

    omega^mu(h,a) = delta_a Theta^mu(h) - delta_h Theta^mu(a)
    delta_a Theta(h) = Theta_R[delta_a Z,h] + Theta_conn[T=partial f,h]
    delta_h Theta(a) = 2 (K[R(h),F0] + delta_h box F/15)^{mu b} a_b
                       - C^{mu ij} f_ij/15.

Here delta_h box F^{ij}=eta^{ic}eta^{jd}eta^{ab} partial_a C_bcd.
The original scalar density vanishes at this background, and its A first
variation is zero. Also Theta(A) vanishes at the base point, while delta_a
sqrt(|g|)=0. Thus the volume contributions to THIS mixed current vanish.
This is an explicit scope condition, not a reason to omit them for general
backgrounds. A nontrivial volume check remains necessary for the general case.

## Independent comparison within the implementation

Formal adjoints transfer derivatives between the two perturbations. For fixed
amplitude tensors h,a define the two bulk pairings by B(p,-p) and B(-q,q).
The expected Green identity is

    (p+q)_mu omega^mu = B(p,-p) - B(-q,q).

The bulk side is evaluated through direct scalar contractions without using
the Z or K coefficient helpers. Both sides share the linearized geometry
routine; this is a cross-check within our implementation, not external review
or a fully independent curved-space solver.

Inputs encoded before execution in `tests/test_weak_loop_mixed_current.py`:
F0_ij=(i-j)/3, h_ij=((i+1)(j+1)+delta_ij)/5,
p=(1,-2,3,1), a=(2,1,-1,3), q=(-1,3,2,-2).
Check Euclidean and Lorentzian signatures and q scaled by1 and2/3, exactly
with Fractions. Require zero identity residual and nonzero divergence in all
four cases. Further controls: pure-gauge a=q gives zero mixed action;
F0=0 gives zero mixed current. Removing nabla(delta Z) must fail in the
unscaled Lorentzian case.

## Results

Unscaled Lorentzian case, common exponential and loop prefactor removed:

    omega = (512/225, -6853/225, -5881/540, 9791/675)
    divergence = -1193/12
    photon bulk pairing = 1669/90
    metric bulk pairing = 21233/180
    residual = 0
    residual after curvature-gradient omission = 44783/1350.

All four cases pass exactly. The three new test methods and nine preceding
focused methods pass together in1.721seconds. No full project-suite claim.
Reproduce with `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_weak_loop_mixed_current tests.test_weak_loop_curvature tests.test_weak_loop_boundary tests.test_gradient_metric_connection tests.test_gradient_em_current -v`.
Code: `scripts/weak_loop_mixed_current.py`.

## Decision and remaining work

This verifies a nonzero mixed metric/photon part of the weak-loop current
against its action. It does not prove on-shell conservation, positive energy,
physical normalization, black-hole absorption or any novel physics. It does
not include the metric-metric or photon-photon blocks, a curved varying-F
background, or the all-field response. The weak-field check is calibration,
not a replacement for the original heavy-field-curvature objective.

Next meaningful calculation must move beyond constant-F flat probes: compare
the coupled second variation on a curved, varying-field background using
consistent metric/A jets and the nontrivial volume variation. Reuse these
controls, but do not add more exponential cases as a discovery search.
The full retained kernel, corrected background, constraints, order reduction,
EFT remainder and qualified observable remain outstanding. Production stays
NO-GO. No new sources/downloads/jobs; ledger4,375,978,153bytes unchanged.
