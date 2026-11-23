# Collar-Supported Weyl Covariance and Cutoff Control

## Decision

The radial operator can be supported entirely inside the FG collar, so
its local Weyl variation no longer requires an unproved deep-interior
extension of the polynomial PBH vector. The uncut exponential formula
is retained only as an analytic comparator. The actual compact weight
and its transported weights are recomputed, including normalization.

This resolves that particular extension obstruction. It does not identify
the full local counterterm prescription, compute an actual-source curved
response, select a gravitational state, or complete the entropy objective.

## Computed result

Use the fixed C2 quintic cutoff and normalized w_e,R in the protocol.
The bilinears are evaluated from the contact plus direct/image kernel,
with ordered triangular integration to avoid the absolute-value cusp.
At R=.4, the relative compact-versus-uncut differences are

| e | Difference |
| --- | ---: |
| .08 | 1.60576e-2 |
| .04 | 5.01242e-4 |
| .02 | 7.96029e-7 |
| .01 | 5.19252e-12 |

The last value is comparable to numerical refinement/roundoff; it is not
a certified cutoff-error measurement. Across both radii and all widths,
maximum40->64 refinement is5.431e-12 relative. All five gates and two
original tests pass. Full replay matches four hashes and numerical output.
Three supplemental tests check analytic-bound consistency, radial norm
differences and the contact response. No production failures occurred.

Report: `data/derived/holographic-bulk-collar-smear-transport-v1/report.json`.
SHA256: 56d3d120969740cf58225a2dd292f5beb82379028207f81413abda53220d550a.
Supplemental bounds and tests are separate from these frozen report inputs.

## Contact response is not covariance contact

Let b=zw'+w/2 and d=integral_z^R s w(s)ds+z^2w/2. The report's
`contact` field is2pi integral w^2, the contact in C[w,w]. It is NOT
the contact contribution to the Weyl response. The latter is

    4pi integral w b +2pi |Q|^2 integral w d
      =2pi |Q|^2 integral w d,

because integral wb=[z w^2]/2=0. For an uncut exponential,
integral wd=7e/8, giving7pi e |Q|^2/4. This is proportional to the
linear boundary curvature, delta R_Q=2|Q|^2 sigma_Q. It is a local
contribution in this decomposition, not the entire variation of a
finite-heat/contact counterterm. Do not subtract or discard it without
the same-regulator action prescription, even though it vanishes at fixed
momentum as e->0.

## Analytic cutoff bound

Extend the compact weights by zero above R. Put r=R/2, a=r/e,
tau=exp(-a), Z>=1-tau. The uncut norms are

    W=||w||=1/sqrt(2e), B=||b||=1/sqrt(8e), D=||d||=e^(3/2)sqrt(33)/4.

The cutoff has |kappa'|<=15/(4R). The following bounds hold for the
compact-minus-uncut L2 differences:

    dw=2tau W/(1-tau),
    db=tau/(1-tau) [sqrt((a^2/2+1/8)/e)+B
                    +15/(4R)*sqrt(e(a^2/2+a/2+1/4))],
    dd=tau/(1-tau) [sqrt(r)(r+e)
                    +e^(3/2)(sqrt(P4(a))+sqrt(33)/4)],
    P4(a)=(2a^4+12a^3+34a^2+50a+33)/16.

For b, use b_compact=(kappa b+z kappa' w)/Z. For d, subtract the
positive removed tail; below r it is bounded by(r+e)tau, and above r
by d itself. These estimates include normalization and the outside-R
tails, not just differences on a finite sampled interval.

The Dirichlet covariance bilinear has cosine-transform multiplier
2pi p^2/(p^2+K^2), hence operator norm<=2pi uniformly in K. Define

    beta0=4pi[dw(B+db)+W db],
    beta2=2pi[dw(D+dd)+W dd].

For q=k+Q the covariance-response difference obeys

    |delta C_diff(q,k)|<=beta0+beta2(|Q.q|+|Q.k|).

This is an analytic inequality, not an empirical fit. The numerical helper
evaluates its constants in ordinary floating point, not outward interval
arithmetic; displayed decimals are approximate evaluations of the bound.

## Actual-source trace control

For the positive source operator S=sum_caps integral J|f_b><f_b| with
f_b=chi G_ell, let M0=Tr S and M2=sum_caps integral J||grad f_b||^2.
Positivity gives |S(k,q)|<=sqrt(S(k,k)S(q,q)); Cauchy-Schwarz controls
the momentum integral. For Lj=integral d^2Q/(2pi)^2 |Q|^j|sigma_hat(Q)|,

    |Tr(S delta C_diff)|
      <=beta0 M0 L0+beta2[2sqrt(M0 M2)L1+M0 L2].

The reviewer showed the final M0 L2 term can be omitted by bounding the
two dot products separately. The implementation retains the looser valid
bound above. For a unit-peak Gaussian Weyl probe of radius L,
L0=1,L1=sqrt(pi/2)/L,L2=2/L^2. The actual source mass and cap derivative
bound give

    M0<=M/(4pi ell^2),
    M2<=M/(2pi ell^2)[ell^-2+(16/GAP)^2].

Using the previously certified both-cap mass upper0.06366747292040159
from `holographic-bulk-cap-mass-certificate-v1/report.json`, ell=.16,
L=.5 and R=.4, the bound helper gives

| e | Bound on trace difference | Bound on its W1 covariance piece |
| --- | ---: | ---: |
| .01 | 8.25460e-6 | 5.83689e-6 |
| .005 | 5.35754e-14 | 3.78835e-14 |

These control compact versus formal-exponential covariance variation only.
They do NOT bound either covariance's distance to the primary-law limit,
heat-operator variation, numerical quadrature error, or total entropy error.
The source-integrated comparison holds at fixed positive ell,L,GAP,R;
it is not a simultaneous radial/heat regulator-removal theorem.

## Review and next gate

Internal reviewer Carson independently checked the compact construction,
ordered kernel integral, normalization, norm bounds, contact coefficient,
and source-weighted trace inequality. Both original tests and report gates
were independently run. This is internal AI review, not external validation.

NEXT contract the controlled compact covariance response with the actual
source for a curved boundary probe, combine its explicit heat and endpoint
variation, and retain the curvature-local contact term and reference data.
The comparison bound permits the exponential expression as a computational
surrogate only within its declared error and scope, not as a globally
selected metric. The actual gravitational boundary solve with trace plus
TT response, modular surface term and missing matter contribution remains.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_collar_smear_transport.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_collar_smear_transport.py'
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_collar_smear_bounds.py'
