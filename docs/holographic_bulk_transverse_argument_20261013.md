# Transverse response and source-force transport

## Fixed-source geometry

Use the pure-AdS pullback and induced-wall prescription in the
[shear argument](holographic_bulk_shear_argument_20261013.md), with
sigma=cos(px), p>0, a=1+zeta^2*p^2/2. The graph displacement is
-zeta*sigma; the tangential map is t=(-a*sin(px)/p,0). At the wall,

    delta g0=diag(-zeta^2*p^2*sigma,2*sigma).

The leading boundary metric alone is diag(0,2*sigma). The difference
cannot be discarded before subtracting the heat divergences.
The pure-AdS pullback is extended smoothly into the interior by cutting
off its generator away from the wall collar. This need not preserve FG
gauge there. Equivalence of DN operators uses the pulled-back vacuum,
domain and interior conditions, not merely agreement of local metric jets.

All auxiliary structures of the old Euclidean-normal radial regulator
are pulled back together, including its defining function and the frozen
operator prefactor along normals. Reconstructing a new regulator from
the new FG coordinate would not be the same prescription. J and chi are
held as coordinate scalars in the new variables; they are consequently
transported in the old graph variables. No full geometry-following
vacuum subtraction is introduced.

## A finite-heat source-force identity

Let T=t.partial+(div t)/2 on half-densities. Then T is anti-Hermitian,
delta_t D=[T,D], and delta_t H=[T,H]. Since chi depends only on y,
[T,chi]=0. With S=chi H J H chi,

    delta_t S=[T,S]-chi H(t.partial J)H chi,
    delta_t F=Tr[T,SD]-F[t.partial J]=-F[t.partial J].

The trace identity is used for the localized, heat-smoothed operator
with compact smooth source, not for arbitrary unbounded operators.
One may insert compact trace cutoffs and then remove them using heat
decay and the order-one DN kernel. The corresponding boundary flux
vanishes. In the finite-matrix control cyclicity is exact.

At the flat reference, a single-source trace f0 depends on source y but
not x. Source integration by parts, with no compact-support boundary term,
then gives

    -integral t^x*(partial_x J)*f0
       =integral J*(partial_x t^x)*f0=-a*F_cos,
    F_cos=integral J(b)*cos(p*b_x)*f0(b_y) db.

The measure Jacobian is already included through div t. Adding another
Jacobian term would double count it. Thus

    delta F_transverse=delta F_graph-a*F_cos.

The same transport applies to Tr(S*Cct) before radial smearing is
removed. Its reference primitive cancels its own contact derivative
algebraically, not as an independent physical Ward test. Subsequent DN
UV subtractions and possible finite reference choices remain separate.

## Direct Fourier calculation

Write u=-zeta^2*p^2/2. The half-density Laplacian variation is

    delta Lbar=-2u*partial_x sigma partial_x
               -2sigma*partial_y^2-(u+1)*sigma_xx/2.

Here the first expression means the divergence-form composition
partial_x(sigma*partial_x), not multiplication by sigma_x alone.
For k-l=(+/-p,0), its coefficient per sigma_hat is

    2u*kx*lx+2ky^2+(u+1)*p^2/2.

The heat derivative uses the noncommuting divided difference from the
archived graph calculation. The DN coefficient is

    -zeta*(|k||l|-k.l)-(|k|+|l|)/2
       +a*(kx+lx)^2/[2*(|k|+|l|)].

The last term follows independently from [T,D]_kl=(|l|-|k|)T_kl,
T_kl=i(kx+lx)*t_hat(k-l)/2. Both heat legs and all three DN terms
are implemented directly, rather than defining the result as graph-aF.
The source-force identity is then a cross-check of the total.

## UV terms and ordered limits

On the unrestricted plane F_cos=J_cos/(8sqrt(pi)*ell^3) exactly.
Subtracting it from the graph result gives the divergent response per J_cos:

    (1-zeta^2*p^2/2)/(8sqrt(pi)*ell^3)
    -zeta*p^2/(16pi*ell^2)+p^2/(32sqrt(pi)*ell)
    -zeta*p^4/(128pi)*log(1/(mu*ell)).

The first coefficient equals the variation of the area primitive for
the actual induced metric. No coefficient is fitted. The plane finite
limit after heat removal remains

    -zeta*p^4/(256pi)*[log(16mu^2/p^2)-EulerGamma-3].

It includes a nonlocal p^4 log|p| term and a local scheme-dependent term,
not a new measured effect. Radial removal precedes heat removal at fixed
wall. The wall limit comes afterwards. A finite cylinder adds image
terms; its actual finite samples are not the unrestricted-plane limit.

## What this establishes

Reviewer Herschel independently confirmed the transport signs, induced
metric coefficient, source-force identity and UV terms. This transverse
channel is fixed by the graph response and tangential covariance. The
direct calculation is therefore a check of that consistency relation,
not a new independent physical boundary condition. A failure would have
falsified the implementation or prescription; agreement does not select
the homogeneous gravitational solution or establish primary matching.

The next question is whether this precisely transported response equals
the renormalized boundary derivative of the full source-dependent saddle.
The [plane distributional lemma](holographic_bulk_transverse_limits_20261013.md)
addresses the momentum/heat limit, not that action/domain identification.
The complete state, gravitational, surface and matter ledger remains open.
