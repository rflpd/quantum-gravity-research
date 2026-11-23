# Local Einstein forms, surviving time jets and boundary orientation

Use(t,z,x), g=z^-2 diag(-1,1,1), epsilon_tzx=-z^-3, G=1. Generators
are contravariant. In particular the lower-integral formula Cz(zF_z-I)/2
is gamma^z, not gamma_z. The metric is h_comp=q_comp/z^2, not q_comp.

For fixed upper generator v,

    Q_a=-epsilon_abc nabla^b v^c/(16pi)
    theta_ba=epsilon_cba (nabla_d h^cd-nabla^c tr h)/(16pi)
    k_v=delta_g Q_v-i_v theta.

The volume, inverse metric and connection variations give

    deltaQ_a=-epsilon_abc/(16pi)*[
        tr(h)*nabla^b v^c/2-h^bd*nabla_d v^c
        +g^bd*deltaGamma^c_de*v^e]
    deltaGamma^c_de=g^cf*(nabla_d h_ef+nabla_e h_df-nabla_f h_de)/2.

The potential contraction is v^b theta_ba, NOT v^b theta_ab. Numerical
validation differentiates a separately reconstructed Q of g+epsilon h,
including its determinant, inverse and Christoffels, at fixed v.

At RT, K=0 but its derivatives do not vanish. If A^a_b=partial_b K^a,
zeta=[K,gamma], B=Lie_K h_comp, their surface values/first derivatives
are obtained by differentiating BEFORE restriction:

    zeta^a=-gamma^b A^a_b
    partial_d zeta^a=A^b_d partial_b gamma^a
        -partial_d gamma^b A^a_b-gamma^b partial_d partial_b K^a
    B_ab=h_comp,cb A^c_a+h_comp,ac A^c_b
    partial_d B_ab=A^c_d partial_c h_comp,ab
        +partial_d h_comp,cb A^c_a+h_comp,cb partial_d A^c_a
        +partial_d h_comp,ac A^c_b+h_comp,ac partial_d A^c_b.

Thus full spacetime first jets of the two metric perturbations and gamma
suffice; their scalar definitions need derivatives through order3.
Terms K times higher derivatives vanish only AFTER differentiation.
Reflection gives gamma^t=0 but partial_t gamma^t generally nonzero.
Scalar continuation obeys F_tt=-F_E,etaeta, and similarly for I,D.
Mixed B_ti can be nonzero even though K itself is zero on RT.

## Independent calibration

For unit T=z partial_t, outward normal n and tangent u=dX/dY,
epsilon(T,n,u)=-1, nabla_T K=-2pi n, nabla_n K=-2pi T, nabla_u K=0.
Therefore Q_K(u)=1/4, and for any smooth h

    k_K(h)(u)=h(u,u)/8=delta(ds)/(4 dY).

This calibration does not impose a vacuum homogeneous equation or radial
gauge and tests the local orientation and factor1/(16pi).

## Full-boundary identity versus positive-Y RT forms

Use the repository convention omega_P(A,B)=delta_B theta(A)-delta_A theta(B).
For a sourced linearized solution h, its gauge identity is
omega_P(h,Lie_v g)=-d k_v(h)-M_v[h], M_v[h]=v_b T_h^ab epsilon_a.
Let H=h+Lie_gamma g, zeta=[K,gamma], B=Lie_K H. Bilinearity gives

    Omega_P(H,Lie_K H)-Omega_P(h,Lie_K h)
      =integral_boundarySigma [-k_zeta(h)+k_gamma(B)]
        -integral_Sigma M_zeta[h]+integral_Sigma M_gamma[B].

This is an ORIENTED FULL-BOUNDARY identity, not an instruction to add
the two displayed positive-Y numerical RT integrals with those signs.
For the interior wedge z^2+x^2<=R^2 and slice orientation
i_T epsilon=-z^-2 dz wedge dx, the induced outward RT boundary runs
in DECREASING Y. Consequently its contribution, written with increasing
Y integration, is integral [k_zeta(h)-k_gamma(B)]. Other boundaries,
cutoff transitions and matter-source integrals remain separate.

Evaluate source-dependent gamma,zeta first, then freeze upper components
inside delta_g Q. If using a total field-dependent variation instead,
the adjusted form subtracts Q_(delta v). The corresponding embedding
change -gamma has the opposite matter shape sign to the previously
reported +gamma geometric pairing. Neither is an extra freely adjustable
term; no cancellation can be claimed without the full matching identity.

Read-only internal reviewer James,01a1357b-294d-7100-889b-8a8baa5d05b3,
confirmed the charge formula, first-jet reduction, calibration and full
boundary identity; identified the induced RT orientation and corrected
the earlier time-parity wording. No reviewer numerics or external review.
These formulas do not establish the physical mixed inverse or full entropy.
