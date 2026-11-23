# Scalar cascade: generator domains and a weak source bound

2026-10-26. Completed bounded independent review; core saved at 12:41 UTC.
Only this file is edited. The original completed source, its Gaussian x
factor, all induced scalar boundary conditions and initial contacts remain.

**Core decision.** A cascade proof cannot assign an L2 or higher graph norm
to every double-divergence intermediate from N_beta and the admitted
zeroth-order forcing norm alone. The radial derivative loss is concrete,
including for sources with a fixed Gaussian x norm. Stronger actual
source structure can avoid it, but must be used before estimating each
scalar row separately. The following exact domain tests and weak pairing
make that requirement explicit.

## 1. Exact scalar power test

Normalize a scalar by u=z^-1/2 phi. With L0=-Box_scalar,

```text
(L0+m)phi=z^(5/2)(partial_T^2+K_nu)u,
K_nu=-partial_x^2-partial_z^2+(nu^2-1/4)/z^2,
nu^2=1+m.                                             (SD1)
```

Use the inherited Friedrichs scalar realization on L2(dx dz); nu is
1, 2 or sqrt(5). For a smooth radial cutoff equal to one at zero and
a smooth tangential coefficient b(x),

```text
K_nu[z^p b]=c_nu(p) z^(p-2)b-z^p b'',
c_nu(p)=nu^2-1/4-p(p-1),
K_nu^2[z^p b]=c_nu(p)c_nu(p-2) z^(p-4)b
             -2c_nu(p)z^(p-2)b''+z^p b''''.           (SD2)
```

These formulas are local near zero. A nonresonant power belongs to
D(K_nu) there if p>3/2 and to D(K_nu^2) if p>7/2, provided the stated
finite derivatives and fast/form boundary conditions hold. The strict
thresholds concern the actual nonzero coefficients in SD2. Fast indicial
p=1/2+nu and other cancellations must be tested, not discarded. Smooth
upper cutoffs add no lower-end obstruction. Local membership is not a
global upper-radial assertion.

In particular for the mass-four scalar, nu=sqrt(5), phi=b z^3 gives
u=b z^(5/2), c(p)=1 and c(p-2)=5. Thus

```text
u belongs locally to D(K_sqrt5),
K_sqrt5^2 u=5b z^(-3/2)+less singular terms,
u not in D(K_sqrt5^2) when b is nonzero.               (SD3)
```

Conversely phi in z^(4+eta)H_b^k H_x^m, eta>0, with sufficiently many
of the proved finite conormal/tangential orders, gives normalized
u in z^(7/2+eta). It is locally in D(K_nu^2). At eta=0 a generic
nonresonant fourth power has a logarithmically divergent K^2 norm;
the strict margin matters. These are graph-domain statements, not a
positive-time tensor theorem.

## 2. Rescaling different rows spends different powers

The actual scalar rows are VA2 and VA5 of
[the retained Ward cascade](holographic_bulk_retarded_value_action_review_20261026.md),
lines 43--140. One cannot apply SD3 to an unrescaled tensor component
and declare every row in D(K^2). For a tensor remainder with nominal
power s=4+eta and compatible time derivatives, the spatial power
bookkeeping gives the following sufficient local domains:

| Scalar row | Normalized leading power | Generic guaranteed domain |
| --- | --- | --- |
| chi, if its actual initial coefficient has power s | s-1/2 | D(K_sqrt5^2) |
| w_z, from a first derivative of the tensor | s-3/2 | D(K_2), not generically D(K_2^2) |
| z w_i | s-1/2 | D(K_2^2) |
| U/z^2 | s-5/2 | D(K_1), not generically D(K_1^2) |
| V_i/z | s-3/2 | D(K_1), not generically D(K_1^2) |
| A_ij | s-1/2 | D(K_1^2) |

Here 0<eta<sqrt(5)-2 is the existing radial-remainder margin. This table
does not certify the time-derivative data of every row: w and chi contain
time derivatives, and their initial derivatives require the full equation
and its actual forcing/contact jets. A tensor Cauchy value estimate alone
does not supply those higher jets. Any extra Ward cancellation can improve
a listed row, but has to be shown for that same assembled initial datum.

For example the unpeeled original U/z^2 has a forced z term. Its normalized
u is z^(1/2), outside the mass-zero scalar form domain. This agrees with
VA7's affine-domain caution, not with a freely chosen scalar fast trace.

Finite ordinary x derivatives do not repair a missing radial graph norm.
Even on a fixed compact interior radial interval, a(z)exp(inz)/n has a
bounded first-radial-derivative norm but K_nu^2 norm growing as n^3.
Multiplying by one fixed Gaussian in x preserves every fixed admitted
Gaussian x norm. This example challenges a general implication from
N_beta plus x regularity, not the much stronger proved actual conormal
source range.

## 3. Weak double-divergence source: no unproved L2 differentiation

Let P_tf t=J, and write the divided frame equation as Lq=F. Thus its
coordinate tensor source is J_ab=F_ab, while its frame source is z^2F.
Fixed trace projections only multiply by constant matrices in this
notation. The normalized chi source is
f_chi=z^-5/2 div div J. For a compact spacetime scalar test v, the exact
two integrations by parts give

```text
<f_chi,v>_(dT dx dz)
 = integral dV_g J^ab nabla_a nabla_b(z^(1/2)v)
 = integral dT dx dz z F_ab eta^ac eta^bd
                         nabla_c nabla_d(z^(1/2)v).    (SD4)
```

Hence for F_beta(F)=||z^(-1/2-beta)F||_L2(dx dz),

```text
|<f_chi,v>| <= ||F||_(L1_T F_beta)
   sup_T ||z^(beta+3/2) Hess(z^(1/2)v)||_L2(dx dz).     (SD5)
```

A fixed component-norm constant is understood. This is a constructive
continuous source functional on an explicit test space. It does not
assume div F or div div F belongs to L2. Both time derivatives in the
Hessian remain; derivatives of a step source include their root contacts.
For noncompact original sources SD5 extends by weighted convergence on
tests for which its right side is finite. Introducing a region window
and dropping its boundary terms would change SD4.

To compose with the scalar retarded solution, insert the SAME advanced
normalized scalar solution for v in SD4--SD5 and only then estimate the
Hessian. Subsequent inverse factors of VA5 can likewise be moved onto
the common final test. This specifies the missing composite norm rather
than an independent state or a requirement that each intermediate be L2.

The sufficient norm needed for a particular final test is therefore its
advanced composite Hessian in SD5, plus the corresponding initial-data
pairing. Neither the original weighted forcing bound nor scalar positivity
alone controls this test norm. Additional domain conclusions are recorded
below only after checking their actual data and boundary conditions.

## 4. The original chi datum really has the non-D(K^2) term

For the full original homogeneous cap, VA1 gives w=F(m)+d tau/6,
F(m)|Sigma=0 and nabla_n F(m)|Sigma=2kappa q. Since Box tau=4tau,

```text
chi|Sigma=-2kappa rho+(2/3)tau|Sigma,
rho=n^a n^b K_L,ab|Sigma.                              (SD6)
```

The sign is fixed by div F=-nabla_n F_n on this slice when F itself
vanishes; it is not the positive spatial contraction. The actual density
in [D19](holographic_bulk_actual_prepared_domain_review_20261025.md),
lines 399--411, is (3sqrt(2)/4)z^3 integral J l_c^2+O(z^5), nonzero
for the original nonzero positive full reflected source. The trace has
its different fast power z^Delta and then z^5, by RD10. Therefore the
z^3 coefficient in SD6 does not cancel. SD3 is an ACTUAL original
initial graph-domain obstruction to chi in D(K_sqrt5^2), not merely a
generic example. It does not exclude weaker value evolution or a
retained explicit affine lift. The full-J premise must not be applied
to an arbitrary selected bank.

## 5. What the proposed homogeneous peeled cascade would need

Write H_nu^s=D((1+K_nu)^(s/2)) for s>=0, with the dual scale below
zero. A dyadic proof of the proposed initial scalar membership is valid
when the actual scalar initial powers have been checked. On z~epsilon,
a conormal u of power p has localized H_nu^s norm at most a constant
times epsilon^(p+1/2-s). Integer graph powers follow by differentiating
the localized expression; intermediate s follow by the spectral
interpolation inequality. Summing the dyadic pieces converges with a
strict positive exponent. Thus chi_0 normalized of power 7/2+eta is
in H_sqrt5^(4+sigma), and chi_1 of power 5/2+eta is in
H_sqrt5^(3+sigma), for 0<sigma<eta, with sufficient finite conormal
and x orders. This proof uses cutoff graph norms, not a presumption
that arbitrary powers of the original unpeeled scalar are admissible.

The proposed cross-index multiplication estimate is the precise gate:

```text
||z^-3 u||_(H_2^sigma) <= C ||u||_(H_sqrt5^(3+sigma)),
                         0<sigma<sqrt(5)-2.            (SD7)
```

Its threshold passes a necessary fast-root test. A cutoff fast scalar
u~z^(sqrt(5)+1/2) maps to z^(sqrt(5)-5/2); this is in ordinary H^sigma
only for sigma<sqrt(5)-2. The endpoint is not supplied. A scalar
weighted-L2 Hardy inequality alone does NOT prove the positive
H_2^sigma target in SD7; a fractional derivative/product estimate or
an equivalent transplantation bound is additionally needed. This review
has not proved SD7, and does not mark the homogeneous remainder solved.

A primary literature search found the Hankel Pitt inequality with
weighted-L2 range 0<=s<nu+1 in the authors' preprint
[Pitt inequality and logarithmic uncertainty principle](https://recercat.cat/bitstream/handle/2072/377707/Pr1205MaRcAt.pdf?sequence=1),
section 1, equation (1.4). The search-rendered text states that range;
direct PDF retrieval returned 403. It is supporting evidence for the
scalar weight threshold, not a verified citation for SD7's different
positive target norm. No downloaded primary file is claimed.

The Duhamel time integration proposed after SD7 is sound with a needed
low-frequency repair: use B=1+K, and rewrite u_TT+B u=f+u=g. Exactly,

```text
integral_0^T B^-1/2 sin((T-s)sqrt(B))g(s) ds
 =B^-1[g(T)-cos(Tsqrt(B))g(0)
                  -integral_0^T cos((T-s)sqrt(B))g'(s) ds]. (SD8)
```

There is no illegal inverse K at zero. A base H^(1+sigma) wave estimate
with f in L1 H^sigma first controls u_T in H^sigma. If f_T is also
L1 H^sigma, SD8 then gives u in H^(2+sigma), u_T in H^(1+sigma),
with the stated compatible initial data. This applies to the proposed
w_z stage conditional on SD7 for chi and chi_T. For the z w_i stage,
the force -2partial_i u_z is already H^(1+sigma): time differentiation
uses u_z,T, and x differentiation uses the commuting x derivative.
The base wave estimate at that order suffices. No forcing derivative
is obtained merely by renaming it a smooth source.

The subsequent proposed dual weight split is algebraically correct:
z^-3=(z^(-2-sigma))(z^(-1+sigma)). If the corresponding scalar Hardy
bounds are supplied, it maps H_2^(2+sigma) to H_1^(-1+sigma).
Its two weight exponents lie strictly below the respective thresholds
3 and 2. This is distinct from SD7 and should not be conflated with it.
The argument concerns the homogeneous fully peeled tensor remainder;
it has not treated div div of the repaired inhomogeneous forcing by
an L2 estimate, nor justified the full set of original affine lifts.

## 6. The weaker flat tail criterion: exponents check

For v=(A/z^(1/2),V/z^(3/2),U/z^(5/2)) in a wedge with z<=a,
|q|<=C_a z^(1/2)|v|. The earlier exact tail bound therefore uses the
flat-volume weight K_tail=W z^-5/2. Set A0=cosh(v_opt)cosh(u_opt),
B0=cosh(t), D=A0+B0, and ||Lambda||<=2min(A0,B0). Using
z=a sinh(v_opt)/D and dV_g=cosh(v_opt)/sinh(v_opt)^3 dt dv_opt du_opt,
the parent's proposed flat weight integral has exactly the factors

```text
e^-pt sinh(v_opt)^(p/2) cosh(v_opt)^(1-3p)
 cosh(u_opt)^(-3p) D^(5p/2-3) ||Lambda||^(2p).           (SD9)
```

On B0<=A0 the time integral is bounded by C_p A0^(7p/2-3).
On B0>A0 its large-time exponent is 3p/2-3, giving the same bound
for p<2. The remaining factors are
sinh(v_opt)^(p/2)cosh(v_opt)^(p/2-2)cosh(u_opt)^(p/2-3).
They are integrable at v_opt=0, at both spatial tails, for every
0<p<2. Thus this proposed K_tail belongs to Lp of flat spacetime.
This checks the sufficient tail functional; it is not cap membership.

An actual flat spacetime H^sigma extension of v, sigma>0 sufficiently
small, would suffice: in three dimensions it gives L^q with
q=6/(3-2sigma)>2, whose conjugate p=6/(3+2sigma) is below two.
For a putative wave estimate it is enough to obtain compatible finite-time
L2_T H_D^sigma and H1_T H_D^(sigma-1) bounds. Their Fourier weights
control the full H^sigma spacetime norm for 0<sigma<1. At these low
orders H_nu^s and the ordinary Dirichlet scale H_D^s are equivalent
for |s|<=1: their positive forms are equivalent by the one-dimensional
Hardy inequality, followed by interpolation and duality. Use a common
odd spatial extension and a bounded time extension; do not assume that
a negative graph norm implies an unrelated unrestricted boundary trace.

This makes the parent's weaker target substantially more accessible
than a full physical-volume L6 theorem. SD7, the actual scalar Cauchy
jet assignment, and the inhomogeneous/affine assembly are still required.

## 7. Final parent receipt and scoped decision

Read all of [the scalar cascade argument](holographic_bulk_scalar_cascade_argument_20261026.md),
lines 1--170, SHA256:

```text
999a555fc996d6291d87b927b683f734deb46fa980c24f11e533d294a0a5d956
```

Accept SC1--SC4's exact weight exponents and sufficient tail criterion.
Independently substituting the homogeneous tensor equations into
div div t reproduces SC6: the apparent v_t,T/z terms cancel, the U_zz
coefficient is 3/2, U_z/z is -9/2, and U/z^2 is 4. It gives -U_0 z^3/2
for the unpeeled leading corner, agreeing with SD6. Thus SC5's local
homogeneous-remainder powers and its dyadic initial graph-norm proof
are accepted. This is a lower-end statement with sufficient differentiated
remainder norms, not an assertion of global upper-end graph norms or
the same result for an inhomogeneous error with unexamined forcing jets.

SC8 is correctly marked OPEN. The source-specific conclusions here do
not close it. The weak source functional SD4--SD5 and the low-frequency-
safe integration by parts SD8 identify what can be used without assuming
L2 double divergence. The actual affine initial chi fails D(K^2), but
its explicitly peeled homogeneous remainder can admit the stronger
graph class. These statements are compatible, not a contradiction.

Input receipts: the frozen retarded-value action review read here has
SHA256 cb5a54272aa66226e8fa4dbb0dcb98f4d9b5c48c2272858d4a98ce3a5163185c;
the initial-radial domain review has SHA256
f408eeff6ec42eaf83428c8e44d1f865b0e69fed5ce96eab42dad88d4cb31ddb.
The new action review's collar table was read as supporting context;
this is not a receipt endorsing every coefficient in that concurrently
developed file.

Operational closeout: fresh AGENTS and both checkpoints were read.
The dedicated 45-second watcher (session 84348, PID 2474036) was live
and inspected. Latest direct guard at 12:47:34 reported 48% remaining.
It is stopped at this checkpoint. Some drafting intervals exceeded the
separate two-minute direct-check cadence despite the live watcher; no
claim of perfect cadence is made. Only this owned review was edited;
no agents, new source data, numerical campaign or script file. The
primary PDF fetch failed with 403 as explicitly recorded above. No
actual retarded cap map, physical entropy or new physics is claimed.
