# Fixed-integer forward-source Jacobi response: candidate

2026-10-30. Candidate for independent challenge, not a completed source-domain
theorem. Work on the smooth hyperbolic target and keep every original label,
bank, source weight and fixed subtraction C0. Metric tests are smooth and
compact in the target interior, with boundary representative held fixed.

## JF1. Covariance and affine labels

Write t=log r, T=log R, E(t,X) for the declared forward normal geodesic,
and v=partial_t E of unit hyperbolic length. Let

    alpha_c(t,X)=sqrt(2pi) exp(t/2) tau(exp(t)) f_c(X),
    L_c(Y)=integral dt dX alpha_c(t,X) G(Y,E(t,X)),
    I_c=integral dt dX alpha_c(t,X) L_c(E(t,X)).

This is the same original row after its admitted endpoint integration by
parts, since dr r^(-1/2)=exp(t/2)dt. The radial and tangential label measures
are fixed; there is no inverse Jacobian. The center-integrated preparation
uses the original center measure, not a chosen single center.

## JF2. Linearized geodesic equation

For a compact metric variation h, set Y_h=delta E at fixed labels. Its
vanishing incoming data in the unperturbed boundary neighborhood give

    D_t^2 Y_h + R(Y_h,v)v = -C_h(v,v),
    C_h(v,v) = (nabla_v h)^sharp(v) - (1/2) grad[h(v,v)].

The last gradient contracts the derivative of h with the two fixed v slots;
it does not differentiate an arbitrary extension of v off the curve.
In curvature -1, define the causal Jacobi propagator from u to t by

    A(t,u)=PT_(u->t) [(t-u) Pi_parallel(u)+sinh(t-u) Pi_perp(u)].
    Y_h(t,X)=-integral_(u<t) du A(t,u) C_h(v,v)(u,X).

No inverse of the degenerate boundary-label Jacobi matrix occurs here.
For the first scalar-closed transport variation define

    B_c(u,X)=integral_(u<t<T) dt alpha_c(t,X)
                    A(t,u)^* grad L_c(E(t,X)).

Then, whenever the stated integrations and differentiation are justified,

    delta I_c|transport = -2 integral du dX B_c.C_h(v,v)
      = integral du dX Q_c^(abc) nabla_a h_bc(E(u,X)),
    Q_c^(abc)=B_c^a v^b v^c-2 v^a B_c^(b v^c).

The factor2 retains BOTH scalar endpoints. For W=(I-C0)/sqrt(2), divide
by sqrt(2); delta C0=0. The covariance variation delta G remains separate
and must be added before a conclusion about the full metric source.

## JF3. A precise possible obstruction, not yet an actual-source result

At a regular fold, the target normal N is orthogonal to range D E and
therefore to v. The normal derivative slot is consequently

    N_a Q_c^(abc) = (N.B_c) v^b v^c.

If its summed leading fold coefficient is nonzero, pushforward produces
a term v_normal^(-1/2) paired with the normal derivative of h_vv.
Its distributional derivative is generically not H^-1, so continuity
on the proper metric H1 domain would fail unless OTHER terms cancel it.

Neither nonzero N.B_c nor absence of cancellation is proved by the scalar
source being nonzero. One must sum both fold branches and the original
center measure, retain all tensor components and delta G, and establish
regularity of the remaining coefficients. The scalar stress and geometric
Ward identities cannot simply be discarded. A single toy fold or one
center is not a counterexample for the original complete source.

The parent sends this identity and exact remaining coefficient to the
independent metric-dual review. Full smooth-mean differentiability is a
separate review; no physical reconstruction or entropy claim is made here.
