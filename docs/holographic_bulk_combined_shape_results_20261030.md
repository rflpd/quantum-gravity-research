# Combined source pairing and the classical shape candidate

2026-10-30. This batch is progress: the regulated combined observation
has an explicit transposed-kernel formula, a compact-interior cancellation
and a smaller remaining boundary/gauge comparison. The full goal is active
and incomplete. Previously established cap-domain results are reused.

## Actual combined observation

For the original cap, with its slot first, M_b=D_(E,Sigma)^t K_E/2.
At the common regulator, R0=-C_H J_c/2 with J_c the original ordered,
windowed two-angle spine row. Define

 H_b(Y)=Omega_action,H,r(M_b,C_H(.,Y)).

Then Omega_action,H,r(M_b,R0)=-<J_c,H_b>/2 exactly. This combined test
retains volume, current improvements and the original joint once. The
physical form also subtracts the gauge-fixing current. Direct preparation
has its own original coefficient and placement; no universal spine factor
is assigned to a differently normalized completed functional.

For any extension Mcal of the initial data, the Lorentzian Green identity
in review C2 expresses H_min as Mcal plus the top jump, lateral flux,
cap-forcing integral and regulated-kernel defect. For the actual
homogeneous cap the forcing term vanishes; for its sourced Euclidean
continuation it does not. These fields cannot be interchanged.

For compact trunk tests strictly inside D(r), finite propagation makes
their initial causal jet vanish near RT. Thus the artificial edge term
vanishes exactly for those tests and the right minimal pairing equals
the whole-slice one. This does not set the physical limiting surface
term to zero. Original boundary-supported contact terms are invisible
to that compact test class and require their own comparison.

The explicit gauge correction is retained:

 Omega_gf(M,R0)=(2kappa)^-1 integral_r n_a
       [F_b(R0) bar M^ab-F_b(M) bar R0^ab].

Here F R0=2kappa C_A div J_c, with A=Box_vector-2 in the review's
Lorentzian convention. Windowing gives div(wK)=w div K+(dw)K;
for positive s the time faces are delta(t)-delta(t-s), with spatial
and outer faces as prescribed. Neither source conservation nor a proper
compensator removes these terms. The sourced compensator identity keeps
its volume term as well as any boundary charge.

## Which cap-domain work is already complete

The n=1 homogeneous cap belongs to X=Mq+Ntail+N_EP for the previously
assembled matter and direct-preparation functionals. This was established
in October28 work; the new review verifies the interface to the ordered
summed cap, rather than claiming a new regularity theorem.

Individual ket data use BOTH scalar/chiral initial jets and the unrestricted
integer hierarchy. The older reflection restriction tau1=0 is not imposed.
Compatible source-center partitions converge strongly in the finite data
norm and hence in X, keeping each source's two endpoints at the same center.
The two signed folds use their prescribed tensor pullbacks, not equal values.
Sharp metric-bank approximants establish distributional identification but
are not asserted to converge in that stronger norm.

X continuity licenses compact interior exhaustion of the assembled
functional acting on the homogeneous cap. It does not automatically
control the additional lateral, jump/source, edge or gauge-transposed tests
in H_b. Nor does it prove a separately selected spine limit or an arbitrary
simultaneous bank/spacetime-cutoff limit. The n=2 Euclidean mean theorem is
a different statement and supplies no shortcut through these distinctions.

NEXT physical calculation: evaluate the original common-regulator
boundary/window contact rows and the displayed gauge-current functional
on these SAME cap/source data. Compare their sum before taking separate
surface limits. Do not repeat generic cap membership or replace the
prepared source by a midpoint vector. Original state/observation matching,
selected physical volume plus surface, missing matter and full unfitted
entropy remain open.

## Classical shape: parent derivation, independent review pending

The new weighted-shape candidate uses E14's force
f_A=n_A^a(nabla_e M_ea-(1/2)nabla_a M_ee) and J=-D_ell^2+1.
The already proved weighted first jets give w f in L2. The explicit
kernel J^-1(ell,v)=exp(-|ell-v|)/2 maps this to w chi in H2 for
delta=1/4. For fixed anchors, the stationary classical length coefficient
is A2_shape=-(1/2)<f,J^-1 f>; its mixed Hessian is -<f1,J^-1 f2>.
The candidate includes common-heat continuity and weighted H1 fixed-anchor
exhaustion. It does NOT claim global H2 for a zero-extended Dirichlet solution.

Notation correction to the frozen candidate: its SH1 M=D_H K/2 is the
stripped O(G) mean. SH2's O(lambda G) sentence means the perturbation
lambda M. The shape area divided by4G is therefore O(lambda^2 G).
The quantum matter shape force, direct metric-area terms, second-order
metric, other prescribed anchors and full moving-cut data remain separate.
This is an auxiliary Euclidean classical result, not a QES or entropy value.

Parent performed an exact gauge control at11:31UTC. In a hyperbolic
normal plane ds^2=dr^2+cosh(r)^2 dx^2, pull back by
(r,x)->(r+epsilon u(x),x), with u compactly supported. On r=0,
g_xx=cosh(epsilon u)^2+epsilon^2 u'^2, h_xr=u', and
partial_r h_xx=2u. Thus f=u''-u, chi=-u. The fixed-curve length
coefficient is (u^2+u'^2)/2; the stationary shape density is
u(u''-u)/2. Their sum is (u u')'/2, which integrates to zero.
This checks the sign and factor under a pure coordinate change; it
does not independently prove the weighted actual-source theorem.

Reproduce the symbolic control with SymPy:

```python
import sympy as s
r,e,x=s.symbols('r e x', real=True)
u=s.Function('u')(x)
gxx=s.cosh(r+e*u)**2+e**2*s.diff(u,x)**2
hxx=s.diff(gxx,e).subs(e,0)
force=s.simplify(s.diff(u,x,2)-s.diff(hxx,r).subs(r,0)/2)
fixed=s.simplify(s.diff(s.sqrt(gxx.subs(r,0)),e,2).subs(e,0)/2)
assert force==s.diff(u,x,2)-u
assert s.simplify(fixed+u*force/2-s.diff(u*s.diff(u,x),x)/2)==0
```

Both assertions passed. The independent reviewer read the candidate but
explicitly did NOT complete its challenge. Keep that review pending.

## Frozen evidence and operations

- Combined sewing review, read mathematically in full by parent:
  `d910a65cb8c8375fd638e224ebbf7898683ce7e69a83241f0a6b618fe1f89969`.
- Actual cap interface review, including final scope and both-jet correction:
  `ee6336b69c6d14e26f623fb5a7364bf0d939f88af74de5a1df2bbd0186e2f72a`.
- Shape candidate, independently UNREVIEWED:
  `9b1757bb5c45317cecadafb13674e8b9ace4ce48f072efe4bddd3281780cf0b0`.

The reviews are internal model-assisted checks. Parent additionally read
the October28 compact-Sobolev result, final assembly, CA1--3, LT scope and
direct endpoint norm. Provenance checks certify files, not physical truth.

Both agents closed and their monitors terminated. They document cadence
uncertainty across compaction; the combined reviewer also records a133.326s
gap. Parent direct checks this batch stayed below120s; the live watcher1478
was repeatedly inspected through11:31:47 and then stopped with exit130.
Latest direct11:32:47UTC42%; reserve30%, stop35% or unknown. No numerical
production or owned process remains. All continuation requires a fresh
meter check. No full physical equality, entropy or new-physics claim.
