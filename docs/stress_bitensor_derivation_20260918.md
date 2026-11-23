# Full Separated Tensor and Gravitational Projection

This extends the [separated shear derivation](separated_response_derivation_20260918.md).
It is a known-QFT consistency calculation, not a new theory. Minimal real
scalar, the same explicitly chosen plane-wave light-front state, real
Brinkmann coordinates, no coincident or null arguments. The contract and
five settings were frozen before the first calculation; this exposition
was completed after inspecting the first ledger. It is not a blind test.

## Full Wick Tensor

Use W=<phi(x)phi(x')>, A_a=partial_a W, B_c'=partial_c' W,
Q_ac'=partial_a partial_c' W and

    T_ab=partial_a phi partial_b phi
         -g_ab[(partial phi)^2+m^2 phi^2]/2.

The connected two-point function N_abcd=<T_ab(x)T_cd(x')>_connected is

    N_abcd = Q_ac Q_bd+Q_ad Q_bc
      -g_ab [g^ef Q_ec Q_fd + m^2 B_c B_d]
      -g'_cd [g'^ef Q_ae Q_bf + m^2 A_a A_b]
      +(g_ab g'_cd/2) [g^ef g'^gh Q_eg Q_fh
                        +m^2 g^ef A_e A_f
                        +m^2 g'^gh B_g B_h +m^4 W^2].

Every primed metric and derivative belongs at the source. The factor1/2
in the final line follows from the two Wick contractions and the two
stress-trace factors1/2. It is not a fitted normalization. Deterministic
local renormalization additions to T cancel out of this connected
separated product; local variation/contact terms in linear response still
have to be treated separately. No subtraction of W before its Wick square.

Conservation follows at separated points by applying the field equation
to div(T)_b=(Box-m^2)phi partial_b phi and performing Wick contractions.
The numerical check differentiates the *whole* four-index expression,
including the endpoint metrics, then adds both connection terms. It is
not a test of a restricted shear component or a flat partial divergence.

## Analytic Field Jet

Let U=u-u', V=v-v', X_i=x_i, Y_i=x_i'. Use the previous a_i,b_i,d_i,D_i,R
with z=2UV+sum[D_i(X_i^2+Y_i^2)-2d_i X_i Y_i]. Write l_i=d_i'/d_i and
L=sum(l_i)/2. Then

    l_i'= -1/U^2+1/a_i^2
    d_i''=d_i(l_i^2+l_i')
    D_i''=-2/a_i^2+2U b_i/a_i^3
    R''=R[L^2+sum(l_i')/2].

Derivatives are with respect to U. Define

    z_u=2V+sum[D_i'(X_i^2+Y_i^2)-2d_i' X_iY_i]
    z_v=2U, z_i=2D_i X_i-2d_i Y_i
    z_u'=-z_u, z_v'=-2U, z_i'=2D_i Y_i-2d_i X_i.

The mixed second derivatives are

    z_uu'=-sum[D_i''(X_i^2+Y_i^2)-2d_i'' X_iY_i]
    z_uv'=z_vu'=-2
    z_ui'=2D_i'Y_i-2d_i'X_i
    z_iu'=-2D_i'X_i+2d_i'Y_i
    z_ij'=-2d_i delta_ij,

with the remaining entries zero. Since W=R F(z),

    A_a=R_a F+R F' z_a, B_c=R_c' F+R F' z_c'
    Q_ac=R_ac' F+(R_a z_c'+R_c' z_a)F'
         +R[F'' z_a z_c'+F' z_ac'].

Here R_a=R' delta_a^u, R_c'=-R' delta_c'^u',
R_ac'=-R'' delta_a^u delta_c'^u'. The future/past Wightman boundary
choice is retained, including in F derivatives. Four selected mixed
entries are independently differentiated from the scalar biscalar.

For g_uu=-sum H_i x_i^2, the nonzero connection entries are
Gamma^i_uu=H_i x_i and Gamma^v_ui=Gamma^v_iu=-H_i x_i. The two endpoint
Ward identities are

    g^ae[partial_e N_abcd-Gamma^f_ea N_fbcd-Gamma^f_eb N_afcd]=0

and the corresponding expression with primed c,d indices. Four-point
centered stencils use h and h/2; truncation is O(h^4), not a formally
rigorous bound. Halving the step should reduce a truncation-dominated
residual by about16. All256 tensor components enter, with64 divergence
components per endpoint. The scaled residual denominator is
max(1,max|N|,max|partial N|) at that setting, not an observational error bar.

## Legitimate Mode Transformation

The previous Rosen mode was checked against the vacuum tensor equation
and Lorenz condition. Let E_i''=-H_i E_i, E_i(0)=1,E_i'(0)=0,
f_i=E_i'/E_i and A=(E_1 E_2)^(-1/2). For each traceless screen P,

    x_i=E_i X_i, v=V-sum E_i E_i' X_i^2/2,
    V=v+sum f_i x_i^2/2.

Transform the contravariant tensor, not just its transverse block.
The Brinkmann mode, including phase exp(i omega V), is

    h^ij = A P_ij
    h^vi=h^iv = -A sum_j f_j x_j P_ji
    h^vv = A sum_ij f_i x_i P_ij f_j x_j
           -i A sum_i P_ii f_i / omega
    h^ua = 0.

All right-hand sides above multiply exp(i omega V). The Jacobian checks
recover the Rosen metric and agree with transforming the original tensor.
The trace and Lorenz condition are checked independently at both events.
Dropping the last, purely longitudinal term violates Lorenz gauge for
the plus mode here; it is identically absent for the aligned cross mode.
No expectation of a false failure in that symmetry-protected channel.
This verifies a coordinate transformation of the existing solution, not
a new independently solved global black-hole tensor mode.

## Causal Projection Order

For Hermitian stress components in a real coordinate basis, the retarded
tensor at separated future timelike points is C_abcd=-2 Im N_abcd.
Its complex-mode projection is

    h_obs^* C h_source = h_obs^* [-2 Im N] h_source.

It is NOT -2 Im(h_obs^* N h_source). The second expression conjugates
the carrier phases as well as N when forming its imaginary part, and
therefore mixes the symmetric fluctuation correlation into a spurious
causal answer. In massless timelike and spacelike controls the actual
unrestricted componentwise commutator is zero before any causal mask;
the wrong ordering can still give a nonzero answer.

The correctly projected quantity can itself be complex because the test
modes are complex. Its imaginary part is not an absorption rate. A real
metric perturbation is obtained by the appropriate real mode combination.
The bilinear here is the full tensor contraction, with no1/4 included;
coupling each stress to an external h through delta S=integral h:T/2
introduces the corresponding action factors when defining a response.
Neither a pointwise contraction nor its phase is a ringdown correction.

## Independent Flat Spectral Map

In Minkowski vacuum, Fourier transforming the product of two positive
frequency Wightman measures gives two-particle on-shell phase space.
This step is analytic; the code performs the remaining angular integrals,
not an arbitrary numerical Fourier transform of the singular point kernel.
In the pair rest frame let p^2=s/4-m^2 and beta=sqrt(1-4m^2/s). The full
stress matrix element is

    M_ab=-(p_a q_b+q_a p_b)+eta_ab(p dot q-m^2).

For O_P=P:T/2, with P:P=2, its contraction is P_ij p_i p_j. Consequently

    angular_mean |<0|O_P|p,q>|^2 = 4p^4/15
    total_phase_space=beta/(8pi), identical_state_factor=1/2!
    W_O=beta p^4/(60pi)
    Im C_O,R=W_O/2
    C_T,R=4 C_O,R/(P:P)=2 C_O,R
    rho_T=Im C_T,R/pi=s^2 beta^5/(960pi^2).

The last equality agrees with the already pinned Anderson-Molina-Paris-
Mottola spectral result, https://arxiv.org/abs/gr-qc/0209075v1 . The
angular calculation uses both polarizations and two sphere rules. The
closed pair cut is zero at/below4m^2. A timelike off-shell cut is not
decay of an on-shell flat massless graviton, whose s=0 cut is closed.

The nonzero massless spectral density does NOT contradict a zero
strictly-timelike separated massless commutator. Its light-cone-supported
distributions contribute to the full Fourier transform. Removing them
and Fourier transforming only the interior would give the wrong answer.

## Remaining Operator Work

The full separated tensor and legitimate external modes are now explicit.
What is still missing is their causal *spacetime integral*, including a
controlled extension at coincidence/light-cone surfaces, local metric
variation terms and a renormalization prescription. Conservation tested
at nonsingular points does not establish those distributional terms.
State selection here does not determine a Schwarzschild Unruh state.

The next analytic route is the positive-p_v mode representation: Fourier
transform v' at external omega>0 before taking numerical limits. Derive
which Wightman commutator term survives, then do the transverse Gaussian
integral with the full transformed mode. This should give a separated
u,u' response kernel and an explicitly regulated coincidence limit.
It must recover the flat threshold and local coefficients already checked,
with no fitted factor and no unchecked Feynman-to-retarded substitution.
This route remains proposed, not executed or validated by the current batch.

Hu-Roura-Verdaguer, https://arxiv.org/abs/gr-qc/0402029v1 , selected Eq.12
and Appendix B, was read as a method lead. Its noise kernel and a causal
susceptibility are distinct objects. The printed Appendix-B normalization
was not reconciled here and is not an additional agreement claim. No
publisher comparison or author-error claim. The source PDF was already
retained; no new data or author code was acquired.
