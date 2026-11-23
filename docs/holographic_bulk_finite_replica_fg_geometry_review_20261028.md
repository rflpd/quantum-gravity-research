# Finite replica FG geometry on the original source banks

2026-10-28. Independent geometry sidecar; owns only this new file.
Started18:56:11UTC, parent checkpoint19:02, physics stop19:05; no agents.
RESULT: exact Schwarzian, FG metric and uniform nondegeneracy established.
Global embedding/injectivity and source-family limits belong to the parent.

## FG1. Schwarzian on the original unwrapped branches

Let zeta=x+i y, a=tan(pi/8), g=tanh(.25)/2, R=.4, and
w=log((a+zeta)/(a-zeta)) with ORIGINAL 0<Im(w)<2pi.
On each source bank |y|>=g take f_n=a tanh(w/(2n)), n>0.
For Schwarzian {f,zeta}=f'''/f'-(3/2)(f''/f')^2,

    w'=2a/(a^2-zeta^2),  {w,zeta}=2a^2/(a^2-zeta^2)^2,
    {a tanh(w/(2n)),w}=-1/(2n^2),
    S_n={f_n,zeta}=2a^2(1-n^-2)/(a^2-zeta^2)^2.       (FG1)

The chain rule gives the last equality. This is smooth in real n near1
and in both closed source banks. Its only finite coordinate singularities
are zeta=+a,-a, outside the gap. The formula is independent of adding
2pi i to w, because that changes f_n by a target Mobius transformation;
it does NOT make the original endpoint/bank labels interchangeable.

## FG2. Exact metric and its Euclidean reality convention

The primary normalization is Chen--Kaplan--Sharma,
[arXiv:1905.00015v1, equations3.10--3.11, printed pages19--20](https://arxiv.org/pdf/1905.00015v1#page=20).
Renaming their radial y to z and complex z to zeta, their map into
Poincare coordinates (Z,W) is, locally where f and f' are finite,

    D_f=4|f'|^2+z^2|f''|^2,
    Z=4z |f'|^3/D_f,
    W=f-2z^2(f')^2 conjugate(f'')/D_f.

Its pullback of (dZ^2+dW dbarW)/Z^2 gives exactly

    ds_n^2=(dz^2+dzeta dbarzeta)/z^2
      -(S_n dzeta^2+barS_n dbarzeta^2)/2
      +(z^2|S_n|^2/4) dzeta dbarzeta.                (FG2)

Here bar denotes actual complex conjugation AT THE SAME REAL POINT.
It is not a fresh evaluation on the opposite bank with another logarithm
branch. In particular the antiholomorphic factor in the real map must be
the conjugate of the chosen f_n, not an independently wrapped source map.

## FG3. Exact eigenvalues and a uniform all-tail bound

Write S_n=p+i q and k=z^2|S_n|/2. In real coordinates,

    z^2(g_n)_ij=(1+k^2)I+z^2[[-p,q],[q,p]],
    eigenvalues(z^2 g_ij)=(1-k)^2,(1+k)^2,
    det(g_n)=z^-6(1-k^2)^2.                           (FG3)

The cross term is +2q dx dy, so no complex-coordinate factor2 is missing.
For ALL x in R and |y|>=g,

    |a^2-zeta^2|^2=(x^2+y^2-a^2)^2+4a^2 y^2>=4a^2 g^2,
    k<=K(n):=R^2 |1-n^-2|/(4g^2).                     (FG4)

The lower bound is sharp here: g<a and x^2=a^2-g^2, |y|=g attains it.
Thus K(n)<1 throughout the explicit open interval

    (1+eta)^(-1/2)<n<(1-eta)^(-1/2),
    eta=4g^2/R^2=0.3749071949601377,
    0.8528316466626269<n<1.2648171624272986.             (FG5)

For example the CLOSED interval [.9,1.1] has K<=0.625670<1.
The strict bound includes z=R and the Gaussian tails; at z=0 it concerns
the smooth compactified metric z^2 g, not a finite physical g there.
The original RS5 moving-horizon/seam domain conditions must additionally
be intersected with this geometric interval; FG5 alone does not replace
them or declare that every such n is in one fixed original optical chart.

A convenient smaller geometric interval is [.99,1.01], where K<0.054158.
For comparison only, the inherited original-source rectangle satisfies
cosh(V)<=1+a/g, giving tanh(V)<=0.973618393; its source-angle gap is
theta_g=2 arctan(g/a), so 1-theta_g/(2pi)=0.908500312. The same smaller
interval lies above both bounds n>tanh(V) and n>1-theta_g/(2pi) needed
for the parent's fixed optical map/positive-sheet seam check. This is a
compatibility check, not a proof about the new finite geodesic embedding.

## FG4. Radial geodesics and precisely which caustic is excluded

Set t=log z. Then g_tt=1, g_ti=0, so constant-(x,y) curves parametrized
by t are unit-speed geodesics. Their two transverse label variations are
Jacobi fields. The Gram matrix is g_ij, whose strictly positive eigenvalues
in FG3 show that no nonzero linear combination vanishes for 0<z<=R.
Equivalently, putting M=[[p,-q],[-q,-p]] gives

    z^2 g_ij=(I-z^2 M/2)^2,
    det(I-z^2 M/2)=1-k^2>0.                            (FG6)

Thus the boundary-normal geodesic congruence has no LOCAL focal/rank-loss
point on this collar. This statement uses the boundary-labelled congruence,
not a claim about every possible Jacobi field from any interior surface.
Where the developing map is defined, its differential has full rank because
its pullback metric is positive definite. Distinct, non-neighboring geodesics
could still have the same image point. A locally invertible developing map
need not be globally injective on either bank or on their union; no global
one-to-one statement follows from FG3--6, even though each bank is simple.

## FG5. First metric derivative and the original residual PBH vector

At n=1, f_1=zeta, S_1=0, and differentiation at FIXED original labels gives

    dot f_1=-(a^2-zeta^2)w/(2a)=v^zeta,
    dot S_1=4a^2/(a^2-zeta^2)^2=(v^zeta)''',
    sigma=Re((v^zeta)')=-1+(xu-y theta)/a.

Hence sigma_xx=Re(dot S_1), sigma_xy=-Im(dot S_1),
sigma_yy=-Re(dot S_1), and the quadratic |S_n|^2 term has zero derivative:

    dot g_zz=dot g_zi=0,
    dot g_ij=-partial_i partial_j sigma.               (FG7)

This is exactly the PREVIOUS GT residual direction Lie_(V_res) g,
V_res^z=z sigma, V_res^i=v^i-z^2 partial_i sigma/2.
It is the FG-reexpressed replica variation, not the untransformed RS5
Lie_V g in its original optical coordinates; Lie_xi g is removed by the
original geodesic coordinate adjustment xi=V-V_res. No additional row
or source-density transport is to be added to a derivative already expressed
in those same labels. The residual direction is generally boundary charged.

## FG6. Moving Poincare pole versus a geometric singularity

Near n=1 the only tanh pole in the original w strip is w=i pi n. Thus

    zeta_p(n)=i a tan(pi n/2), n!=1,

which lies at large positive y for n<1 and large negative y for n>1,
and escapes to infinity as n->1. Those tails are part of the ORIGINAL
Gaussian source; the original f-based target Poincare chart cannot simply
ignore the pole. At the finite pole, however, w' is finite and nonzero and

    f_n(zeta)=2an/[w'(zeta_p)(zeta-zeta_p)]+O(1).

The target coordinate 1/f_n is regular with nonzero derivative there.
Schwarzian invariance under this target Mobius change, or directly FG1,
shows that the pole is not a singularity of the local FG metric. A Roberts
map in that regular target patch supplies the same local metric. This only
establishes local patch regularity; it supplies neither global injectivity
nor uniform estimates on the finite-n original source embedding at infinity.
Those are precisely the parent's distinct embedding/source-continuum work.

The parent's19:01 follow-up supplies a cleaner fixed target choice:
g_n=exp(w/n), f_n=M(g_n), M(t)=a(t-1)/(t+1), with M independent of n.
This identity also immediately gives {g_n,zeta}=S_n; the FG metric and
all bounds above are unchanged. Thus the f_n pole is not an obstruction
to choosing another fixed target chart. The parent's detailed finite-map
and covariance-tail estimates in that chart are outside this review;
target Mobius equivalence still does not itself prove global injectivity.

The lower original bank is not replaced by a negative-angle reflection.
Its w differs from conjugate(w_upper) by2pi i; the resulting target Mobius
change leaves S_n unchanged. Consequently the metric alone loses branch
placement information which remains essential for the embedded source and
for transported replica seams. RS5's full-domain prescription remains in
force. No physical cut, mixed attachment, determinant or entropy follows.

## Verification and exact read scope

An independent in-memory Sympy pullback checked all six metric components.
At a point, rotate/scale the target so f'=A>0 and set f''=b+i c,
f'''=d+i e with arbitrary real coefficients. Differentiate the displayed
Roberts formulas in z,x,y and compare their pullback to FG2, with
S=(d+i e)/A-(3/2)(b+i c)^2/A^2. Factored residuals for zz,zx,zy,xx,xy,yy
were all exactly0. No check script or report was written outside this file.
The Schwarzian chain rule, eigenvalues, sharp spatial bound and first-n
derivative were derived above; decimal interval values were evaluated
separately in memory. No numerical sampling substitutes for FG4.

Primary-source read: Chen--Kaplan--Sharma v1 PDF equations3.10--3.11 and
their Schwarzian definition, printed pages19--20 (PDF pages20--21), at
the exact linked version. The source supports the local map/metric formula;
the bank bound, interval, pole analysis and scope limits here are derived.
No physical-state conclusions from that paper are imported.

Frozen local reads:

- Previous geodesic review GT1--4; SHA256
  `3a428b60f365776018bd125d03f53c49f80bd2e7b74339dfa1558002b57f2660`.
- Replica right-sewing review RS5--6, with previous RS7--8 retained in scope;
  SHA256 `9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933`.
- Current checkpoint tops in AGENT_HANDOFF.md and docs/RESEARCH_STATE.md.

No parent's new embedding/source draft was read or approved by this sidecar.
The missing global injectivity, source-tail and finite-family derivative
proofs have not been silently replaced by the local nondegeneracy result.

Parent-archived primary PDF provenance, hashed at19:01:40UTC:
`data/derived/holographic-finite-replica-geometry-20261028/sources/1905.00015v1.pdf`,
SHA256 `dba9536e5776ac4e8bfb151535e2ba21beb58b8e7ddc40c2cae7c5da027e3d0c`.
The targeted equation reads above used the web-served exact v1 PDF; this
local receipt records the parent's archive, not an unperformed bytewise
comparison between the web response and local file.

FINAL/stable before19:02UTC. All core sections saved before the checkpoint.
Direct guards18:56:13 (75%),18:58:08 (74%),18:59:20 (74%),19:01:12 (74%):
all intervals below120seconds. The live45s watcher was confirmed and inspected
during work, and stopped19:01:40, exit130. Physics stopped at close; no
further edits after final notification. No other file was changed.
