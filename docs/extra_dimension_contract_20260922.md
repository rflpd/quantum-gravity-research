# Compact-Dimension Response Contract

2026-09-22. User approved steps1-5 of `extra_dimension_next_steps_20260922.md`.
Frozen before numerical execution. One scalar-circle model; no gravity discovery.
Scope includes evidence mapping, not an unapproved full apparatus reconstruction.

## Model And Units

Natural units hbar=c=1, signature (+----), y~y+2*pi*R, R>0. Flat prescribed
Minkowski4 x S1 background; no dynamics of the radius or metric are derived.

    S = integral d4x dy [ (partial_M Phi partial^M Phi - m0^2 Phi^2)/2 + J Phi ]
    Phi = phi0/sqrt(2*pi*R)
          + sum_(n>=1) [phi_cn cos(n*y/R)+phi_sn sin(n*y/R)]/sqrt(pi*R)
    m_n^2 = m0^2 + n^2/R^2

Phi has mass dimension3/2; normalized 4D fields have dimension1. A static point
source J=Q delta3(x-x_s) f(y) has [Q]=mass^(-1/2) for integral f dy=1.
Its zero-mode charge g0=Q/sqrt(2*pi*R) is dimensionless. Source and detector
have identical profiles, either f=delta_periodic(y) at y=0 or f=1/(2*pi*R).
Localized sources couple to cosine modes by sqrt(2)*g0, sine modes vanish;
uniform profiles couple only to the zero mode. No unobserved profile is fitted.

Numerical class: massless bulk scalar m0=0, static exchange, separated point
sources, weak linear coupling. Scalar Green function, not spacetime curvature:

    V_scalar(r) = -g01*g02/(4*pi*r) * F(x), x=r/R
    F_point(x) = 1 + 2 sum_(n>=1) exp(-n*x) = coth(x/2)
    F_uniform(x) = 1
    D(x) = F_point(x)-1 = 2/(exp(x)-1)

At r>>R only the zero mode survives; at r<<R, F~2R/r, hence scalar potential
scales as1/r^2 rather than1/r. This is known dimensional crossover, not a new
law. An independent image-space Green function gives

    F(x) = 2*x sum_(k in Z) 1/[x^2+(2*pi*k)^2].

Retaining images |k|<=K underestimates F by at most x/(pi^2*K), using the
integral bound on sum_(k>K) 1/k^2. Use K=10000 solely as an independent bounded
check, not as precision production machinery.

## Matched Models And Fixed Observable

Observable is the scalar static potential after division by its independently
known zero-mode normalization. We are not treating it as a directly measured
force or torque. Three separations are r0,2r0,3r0. The same zero-mode coefficient
is used in all models. Required long-distance normalization is an imported
calibration; later uncertainty budgets must include it.

- Zero mode only: F=1, fits the long-distance calibration.
- One additional4D scalar: F_1(r)=1+a exp(-r/lambda), a>0,lambda>0. Fit only
  excesses D1,D2 at the first two separations. No fit at the third separation.
- Finite KK-spaced4D tower: F_N=1+2 sum_(n=1..N) exp(-n*x).
- Complete4D mode tower: exactly identical to the circle theory at this level.

Let q=exp(-r0/R). Then Dj=2*q^j/(1-q^j). The matched one-mode parameters and
held-out prediction are

    u=D2/D1=q/(1+q), lambda/r0=-1/log(u), a=D1^2/D2
    D3_single=D2^2/D1
    (D3-D3_single)/D3 = q/(1+q)^2

Each feature independently infers R/r0 = j/log(1+2/Dj), j=1,2, which must
agree in the frozen point-source circle model; the third is a held-out check.
Amplitude2 is imposed by this source profile and normalization, not arbitrary.
At large x the first KK mode approximates the entire excess increasingly well.

The discriminator T=log(D1)+log(D3)-2*log(D2) is zero for a single positive
exponential and equals log[(1+q)^2/(1+q+q^2)] for the circle. Positive T is NOT
circle-specific: any positive mixture of exponentials has Dj log-convex by
Cauchy-Schwarz. A positive T can reject one mode, not identify extra dimensions.

## Error And Finite Resolution Contract

For each synthetic center Dj, assume independent deterministic relative error
intervals [Dj*(1-eps), Dj*(1+eps)] with eps=0.01. These are NOT experimental
errors or a Gaussian sigma. The total T interval half-width is
B_eps=2*log[(1+eps)/(1-eps)]. If T>B_eps, these synthetic intervals admit no
single-exponential model (ignoring no additional nuisance terms). The threshold
eps_critical=tanh(T/4). If actual data centers themselves fluctuate over these
bounds, uniform rejection for every realization requires T>2*B_eps; do not
confuse this stronger claim with fixed-center compatibility.

Spatial bandwidth is the specified three separations, not a time-frequency
band. Uncertain separations/calibration are not included in the synthetic1%
errors. For a known absolute x error <=h<x, monotonicity gives the exact response
interval [F(x+h),F(x-h)]; no claim about lab reach without these calibrations.

The exact scalar potential tail is

    F-F_N = 2*q^(N+1)/(1-q).

Choose the smallest N giving this tail <=1e-12 at each smallest x. This also
bounds every r>=r0. A finite ordinary4D tower can therefore approximate the
circle arbitrarily well over this domain: finite precision is not dimensional
identification. State truncation accuracy separately from model/calibration error.

Actual force differs from potential. In units of g01*g02/(4*pi*r^2), its
inward magnitude is H=F-x*F'=1+2*q/(1-q)+2*x*q/(1-q)^2. Its finite-mode tail is
2*q^(N+1)*[1/(1-q)+x*((N+1)/(1-q)+q/(1-q)^2)]. A torque or vector-force template
must integrate this over the actual geometry before comparison with data.

## Frozen Cases And Verification

24 primary responses: x0 in {0.5,1,2,4}, j in {1,2,3}, source profile in
{point,uniform}. All other checks reuse these cases; no random seeds, searches,
fits beyond the two-feature algebra or additional theory families.
Tolerance1e-12 plus floating-point roundoff for exact/series checks. Image-space
comparison uses its explicit slower tail bound. Check normalized source modes,
tail inequalities, positive response, low-energy behavior, force derivative,
first-two-point matching, radius recovery, held-out gap, uncertainty bound,
complete-tower equivalence, and invalid inputs. Do not execute closed benchmarks.

## Step5: Evidence Map, Not An Automatic Fit

If the restricted discriminator is valid, specify an explicit scalar-matter
coupling and map its mode sum into a published apparatus likelihood. A4D
Einstein weak-field baseline plus a mass-coupled scalar sector on a prescribed
circle is a phenomenological low-energy comparison; it is not a full dynamical
5D gravity theory, a stabilization mechanism or proof of string theory.
Use current original experiment papers; do not equate a single-Yukawa exclusion
curve to the likelihood for a sum of Yukawas. Verify availability of calibrated
force/torque data, templates, geometry/nuisance covariance and selections.
If essential data are unavailable or sensitivity is inappropriate, record the
specific limitation and do not invent a posterior or claim a new bound.

## Resources And Sources

One worker/native thread. <=4 additional primary full texts,24 small cases,
50MiB new retained files and100GiB free disk floor. No installs, author-code
execution, bulk observational downloads, contact or spending. Approved step5
permits inspecting published data products within these limits. Source/cache
search precedes fetching; sources retained with URL/version and SHA256 receipts.
Counted acquisition before this batch:2,213,979,527bytes.

Initial reading set: Han/Lykken/Zhang hep-ph/9811350v4, Lee et al.2002.11761v1,
Venugopalan et al.Scientific Reports16,5180(2026), DOI10.1038/s41598-026-35656-6.
One full-text slot reserved for relevant supplementary material. Bauman/Dienes
loops/regulators are not needed for this free static calculation. No fourth
unrelated reading batch. Record published facts separately from local derivation.
