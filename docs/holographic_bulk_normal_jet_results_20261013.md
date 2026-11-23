# A missing off-shell first variation

October13,2026. This is a concrete obstruction to using the old graph-only
subtractions as a complete differentiable gravity/matter functional. It
does not invalidate the restricted pure-AdS results, demonstrate a physical
anomaly, or establish new physics. See the frozen
[protocol](holographic_bulk_normal_jet_protocol_20261013.md).

## Probe and independent solution

Keep the wall and its induced metric fixed. Vary the bulk metric by

    ds^2=z^-2[dz^2+exp(2epsilon*a(z))*(dx^2+dy^2)],
    a(z)=kappa*(z-zeta)*exp[-beta*(z-zeta)].

Here a(zeta)=0 but a'(zeta)=kappa, so delta K=-2zeta*kappa. This is an
allowed smooth off-shell normal-jet probe, not another diffeomorphism of
AdS. Keep the original minimally coupled real scalar with m^2=-3/4.
With phi=sqrt(z)*psi and its scalar boundary counterterm, the exact
renormalized scalar action has radial terms

    (1/2) integral [exp(2epsilon*a)*psi_z^2
                   +|grad_xy psi|^2-epsilon*a'*exp(2epsilon*a)*psi^2/z].

Its first variation is integral[a*psi_z^2-a'*psi^2/(2z)]. For a boundary
mode of radius r, the Born DN variation is

    d(r)=integral_0^infinity ds exp(-2r*s)
            [2*kappa*s*exp(-beta*s)*r^2
             -kappa*(1-beta*s)*exp(-beta*s)/(zeta+s)]
        =kappa*[2r^2/q^2-(1+beta*zeta)*exp(q*zeta)*E1(q*zeta)+beta/q],
    q=2r+beta.

The exact finite-warp scalar equation is independently solved with
psi(0)=1 and a decaying Robin condition at the distant endpoint:

    psi''=-2epsilon*a'*psi'
            +(r^2*exp(-2epsilon*a)-epsilon*a'/z)*psi.

The wall DN is -psi'(0). Boundary heat, measure and O_zeta normalization
are unchanged. The radial contact coefficient is the inverse radial
kinetic density; its declared primitive is subtracted before the finite
DN trace. It is not identified with the residual DN divergence below.

## What the old subtraction misses

The high-momentum expansion is

    d(r)=kappa/2+c1/r+c2/r^2+O(r^-3),
    c1=-kappa*(beta+1/zeta)/2,
    c2=kappa*(3beta^2/8+beta/(2zeta)+1/(4zeta^2)).

The heat trace per unit source mass thus contains

    F'=kappa/(8pi*ell^2)
         -kappa*(beta+1/zeta)/(8sqrt(pi)*ell)
         +c2/(2pi)*log(1/ell)+O(1).

The old K counterterm cancels the first term. The old intrinsic curvature
and tangential-Laplacian counterterms have zero variation in this uniform,
fixed-induced-metric probe. They cannot cancel the remaining inverse-heat
or logarithmic divergence. Passing every pure-AdS shape test would not
have revealed this missing information.

For this metric delta R_bulk=8zeta*kappa+8zeta^2*beta*kappa. One additional
divergence representative consistent with the inverse-heat coefficient is

    Fdiv_add=-integral sqrt(g0)*J*(R_bulk+6)/(64sqrt(pi)*zeta^2*ell).

It vanishes on every pure-AdS metric. This identifies a term to test,
not a unique nonlinear action. It does NOT finish the subtraction: c2
is nonzero. Algebraically, in this uniform family,

    c2=delta[2*(R_bulk+6)+n.partial R_bulk]/(32*zeta^3), n=-zeta*partial_z.

This suggests another linear curvature-jet representative for the log
coefficient. It has not been established for general metric probes, and
no finite term is fitted or inferred from an entropy target.

The minimally coupled and conformally coupled theories coincide on exact
AdS but not on this probe. Replacing fixed m^2 by R_bulk/8 adds a DN term
delta R_bulk/(16*zeta^2*r)+O(r^-2), canceling c1. That would change the
off-shell theory and is not an admissible repair for the fixed objective.

## Verification

All3 production gates, fresh full replay, and3 focused tests pass.
All6 immediate provenance hashes match. Report:
`data/derived/holographic-bulk-normal-jet-v1/report.json`.
SHA256: `e752dea5997da9fd38b105799d612639212fb5ff11257c378179ab3396dd456a`.

At zeta=.04,beta3,kappa1, the predicted inverse-heat coefficient is
-1.9746635424171473. The leading-subtracted trace times ell approaches:

| ell | Scaled residual |
| --- | --- |
| .001 | -1.85857287500 |
| .0003 | -1.92877052969 |
| .0001 | -1.95594594963 |
| .00003 | -1.96791796131 |
| .00001 | -1.97207061999 |

The finest discrepancy is .1313%, decreasing monotonically. This is a
verified nonzero divergence coefficient, not a finite continuum result.
Independent radial quadrature differs from the closed Born expression by
at most8.89e-16 on the four tested momenta. The finite-warp BVP derivative
differs by at most2.74e-9 on the three finest-step controls. Solver success
and grid sizes are saved. These are numerical comparisons, not rigorous
certificates of all BVP/domain errors.

Read-only reviewer Herschel checked the formula, ODE, code and saved
results and found no blocking error; it independently identified the
remaining log term. The reviewer did not rerun production. Full suite
not rerun; historical failures preserved. Reviewer closed, jobs terminal.

## Next decisive check

Subtract the newly identified linear off-shell divergences, including the
logarithm, and separate the finite variation into the canonical bulk stress
pairing and any boundary-supported normal-jet contribution. Test whether
the declared fixed-boundary variational principle is differentiable, or
specify the required linear boundary completion/canonical transformation.
Do not demand an arbitrary full nonlinear completion as a prerequisite.

The demonstrated obstruction is the old functional's divergent first
variation, NOT a finite failure of stationarity after proper subtraction.
The conformal boundary target, physical homogeneous-mode selection and
the selected modular/QES contribution remain separate unfinished tasks.

Replay: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/holographic_bulk_normal_jet.py --verify`
