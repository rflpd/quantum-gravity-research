# Transported direct mean row: reviewed actual-source derivative

2026-10-28. The raw-density regularity gap is closed in its stated scope.
The original direct scalar-closed mean row has a geometric replica
derivative as a continuous functional of the SAME transported reference
metric field, including the actual cap. This combines source, interval/cut,
angle, time normalization, measure and both tensor-index transports.
It assumes the admitted free-product reference realization and does not
construct the physical gravitational cut or the full entropy correction.

The previous goal turn was progress: it froze the correct window, actual
moving chart and conditional density theorem in the413-file checkpoint.
This turn proves the remaining raw-density hypotheses and composes them.
The full goal remains ACTIVE and INCOMPLETE; no new physics is claimed.

## Actual source moments and the boundary/infinity argument

For the original coefficients put B0=Czz/z and Bi=Czi/z^2. The radial tails
give exact first derivatives

```text
partial_z B0=-(z/2)[Ar(z)+partial_i Ti(z)],
partial_z Bi=-Ai(z),
P_eff,zz=-2B0, P_eff,zi=-z Bi.
```

The original Gaussian supplies bounded horizontal derivatives of every
needed finite order. Moving THREE horizontal derivatives onto that source
before using the integrable first normal Green-kernel derivative controls
q_ijk/z; the same argument controls q_zi. The coefficients and their first
derivatives have common Gaussian bounds, uniformly in original centers.
The actual radial cutoff joins are C1 for these tail quantities; no radial
smoothing replacement or third weak derivative of tau is used.

The generally nonzero bottom derivative
partial_z P_eff,zi|_0=-Bi(0,X) is retained. The source is not zero-extended
through the bottom. At R the tails and their first derivatives vanish;
at R/2 they match; the original cap is flat at its lateral boundaries.

The frame orientation is now explicit. Let R have Poincare-component
COLUMNS of the optical orthonormal vectors. Then R^T R=I, det R=1,
and O_E=R^T is the Poincare-to-optical component map. Thus the raw weighted
density is exactly

```text
K_raw=v D_raw=-(1/2)[v/sinh(v)][a^2/D^2] R^T P_eff R,
D=cosh(v)cosh(u)+cos(theta).
```

This fixes the convention for the earlier candidate's O_E. Using its listed
columns directly as O_E would transpose the wrong way. The exact pairing
check detects that error, even though either orientation preserves norms.

Near the optical infinity point let d^2=v^2+u^2+(theta-pi)^2. The explicit
frame gives |partial R|<=C/d; the prefactor grows at most d^-4 and its
first derivative d^-5. On the original z<=R source cusp, |X|^2>=c/d^2.
Consequently

```text
|K_raw|<=C d^-4 exp(-c b/d^2),
|partial K_raw|<=C(d^-5+d^-6) exp(-c b/d^2).
```

The actual support joins permit a C1 zero extension at infinity and across
the exterior cusp boundary. Both value and first derivatives vanish at
that infinity point. At finite v=0, v/sinh(v) removes the apparent pole
and the original bottom trace remains. The404-checkpoint's uniform raw
coefficient secant converts in this FIXED chart to a continuous uniform
secant of K_raw; no convergence of its spatial derivatives is asserted.

## Assembled tensor transport and cap pairing

Let Q_n be the actual relative-cut optical map, v_n=v l_n, and
mathcal E(v)=csch(v)diag(1,1,cosh(v)). The exact relative matrix is
B_n=mathcal E(v_n) DQ_n mathcal E(v)^-1. It maps vector components under
pushforward; a covariant metric pulls back as B_n^T H_target B_n, and
its dual density pushes as B_n D_raw B_n^T. Unlike the base rotation R,
B_n is generally NOT orthogonal.

With V=dot Q_1, ell=V^v/v, Omega=dot B_1 and the optical measure divergence,
the final weighted density derivative is

```text
dot K=dot K_raw-V.partial K_0+(ell-div_mu V)K_0
                                      +Omega K_0+K_0 Omega^T.
```

Omega includes its symmetric metric response; Omega+Omega^T is the
orthonormal-frame Lie_V g_1. Its apparent coth(v)V^v factor is regular
because V^v=O(v). The reviewed source-supported chart extension controls
the inverse, frame and measure factors through infinity. Both metric
indices and the positive normal-ratio factor l_n/J_mu are retained.

The weighted density secant converges uniformly. With normalized real time
and the actual relative-cut angle, the modular window is the fixed gapped
W_1,theta. Its exponential time bound gives a functional remainder
o(1) N_EP(H) for the actual cap. No classical derivative of the rough metric
is used. Trace centering and its derivative remain; for the original
centered free reference metric this linear row's trace is zero at every n.
The variable-period physical-time formula is an equivalent representation,
not an extra thermal term to add to this transported result.

## Reviews and checks

The [assembly](holographic_bulk_transport_mean_row_argument_20261028.md)
has SHA256 `88a2cf5b05e380ca7bf03b5cb8f32a6b2f13222ce8d2560d11d76a5907a93ad0`.
The earlier candidate remains immutable at hash
`64cc87e756301ca1ca401f342752e948c84bbbddcfca40e5a73747b2bc318fe2`;
its UNREVIEWED label records its original status. This checkpoint supersedes
that status in the precise scopes below, with the explicit frame convention.
The parent read and accepts the complete complementary final reviews:

- [Moment review](holographic_bulk_raw_density_moment_review_20261028.md),
  SHA256 `b1c2f5cb4c6f65b54ffc04ea8fce87e1afa30006d8e386e80a8aa978fcafaeef`:
  original-coordinate C1 tails, continuous Gaussian secant and conditional
  mean functional. It does not independently prove the optical cusp step.
- [Optical-density review](holographic_bulk_raw_optical_density_review_20261028.md),
  SHA256 `7e398f26f2f464849012f531e8005cc222408d00dc96d66049121676d97f151a`:
  exact frame orientation, boundary/cusp C1, raw secant conversion and
  nonorthogonal weighted transport. Together with the moment proof and
  earlier chart theorem this supplies the required hypotheses, so the
  previous conditional direct-mean conclusion is now established internally.

[Eleven exact controls](../data/derived/holographic-transport-mean-row-20261028/checks-v1.json)
pass, including all frame components, finite weighted tensor transport,
symmetric metric response, adverse transpose/frame omissions, radial-tail
identities and the retained mixed bottom derivative. Run
`python scripts/holographic_bulk_transport_mean_row_checks.py`.
They support algebraic identities; the continuum claims use the proofs
and internal reviews. No external peer review or empirical result is claimed.

## Next physical obligation and full-goal limits

This is the DIRECT SCALAR-CLOSED row as a functional of one transported
reference metric field. It does not yet differentiate a prepared b-cap,
the uncontracted quantum row, all minimal-action insertions, normalized
state jets or constrained-cut contacts. It also does not establish the
full physical gravity/constraint/interface kernel assumed by the reference
construction. Original metric word order, source centers/banks, fixed C0
and normal contacts remain unchanged.

NEXT: assemble the first variation of the FULL conserved Euclidean prepared
source in ONE declared common chart, combining the minimal scalar stress
leg variation with the transported preparation tensor just obtained.
Derive and test the differentiated Ward identity before applying any
gravitational inverse. A useful regulated target is the fixed-metric
product-rule expression dot T=-2sqrt(2) S(L,dot L)+dot P, with all chart,
field, source and contact conventions verified rather than assumed.
Never apply the inverse separately to nonconserved P or a bare stress piece.

Then determine the domain needed to differentiate the actual prepared
b-cap response and pair it with this c-row. Check finite-family source
asymptotics before reusing old Gaussian/compact-Poincare bounds: the
moving common-cut Mobius identification changes where infinity lies.
A Gaussian tangent at n=1 alone does not prove uniform finite-family
control in that old source norm. The normalized target chart may preserve
a better source class, but its interval/cut transport must remain explicit.

Keep the state dictionary, physical sewing, selected E/L placement,
surface/current/counterterms and independent feasibility gate before
missing real-scalar matter. No fitted coefficient or full order-G entropy
value has been obtained. Completing this row does not complete the goal.

## Resource and integrity checkpoint

Allowance63% at19:58:55 and61% at20:11:24UTC. The30% weekly work reserve
and35% stopping threshold remain binding, including agents; unknown meter
means stop launching research. Parent and both reviewers kept direct
checks below120seconds in this batch; reviewer maxima were below90s and92s.
All monitors were confirmed and inspected. Agents and their monitors are
closed; the parent monitor was stopped at this checkpoint. Fresh guard
before resuming. No background research is implied after shutdown.

The [integrity receipt](../data/derived/holographic-bulk-transport-mean-row-audit-20261028/report-v1.json)
extends the413-file lineage and snapshots four continuation heads. Hash
integrity preserves evidence; it is not a physics or novelty oracle.
