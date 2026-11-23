# Normalized replica embedding: global source-bank proof

2026-10-28. Independent review; only this file written; no nested agents.
Initial guard74% at19:06:50UTC; watcher6227 confirmed19:06:51UTC.
Claim proved below for a sufficiently small two-sided interval around n=1:
the normalized Roberts map is a smooth global embedding on BOTH original
closed source banks. No full gravity, physical-cut or entropy claim follows.

## 1. One target normalization for all original endpoints

Let w=log((a+zeta)/(a-zeta)) use ORIGINAL0<Im(w)<2pi; t=1/n,
q=exp(t w), q0=exp(i pi t), and M_n(q)=a t(q+q0)/(q-q0). Then

```text
h_n(zeta)=a t coth[t(w-i pi)/2], h_1(zeta)=zeta.          (NE1)
```

M_n has determinant -2a t q0, which is nonzero. Relative to the old
M(q)=a(q-1)/(q+1), M_n composed with M^-1 is ONE target Mobius map,
independent of endpoint, center and bank. Its H3 extension is an isometry.
The Roberts extensions consequently have the same FG pullback metric;
the original invariant Dirichlet scalar covariance is unchanged when
this SAME target isometry acts on every endpoint. Separate bank-dependent
normalizations would not have this property and are not being used.

On |Im zeta|>=g the original branch gives
|Im(w-i pi)|<=pi-gamma, gamma=2 atan(g/a)>0. If t<2, poles of coth
require w-i pi=2pi i k/t. Nonzero k are excluded by the strip bound.
The k=0 equation has no finite solution: exp(w)=-1 would imply a=-a.
Thus the only pole of h_n on the compactified bank is its pole at infinity.
Also h_n' is nonzero at every finite source point by differentiating NE1;
the branch points +/-a lie outside both banks.

## 2. Compactification gives uniform derivative bounds, not just asymptotics

With eta=1/zeta, both original branches have the SAME convergent germ

```text
s:=w-i pi=log[(1+a eta)/(1-a eta)]
          =2a eta+(2a^3/3)eta^3+O(eta^5),
h_n(1/eta)=eta^-1+[a^2(t^2-1)/3]eta+O(eta^3).           (NE2)
```

There is no constant term. The remainder after subtracting eta^-1 is
jointly analytic in eta and n near(0,1), vanishes at eta=0, and vanishes
identically at n=1. Its quotient by eta(n-1) has a removable singularity.
Cauchy bounds in a fixed eta disk and a fixed n neighborhood show, for
every FIXED finite k and j, uniformly on the exterior portions of both banks,

```text
|partial_zeta^k(h_n-zeta)|<=C_k |n-1|(1+|zeta|)^(-1-k),
|partial_n^j partial_zeta^k(h_n-zeta)|
 <=C_(j,k)(1+|zeta|)^(-1-k), j>=1.                     (NE3)
```

To cover the remaining finite points, enlarge each bank to |y|>g/2.
Its bounded portion is compact away from +/-a and from the excluded
coth poles. The same analytic n bounds and the identity at n=1 give
NE3 there by the fundamental theorem of calculus; the displayed spatial
weight is comparable to a constant on that portion. This proves the
UNIFORM all-tail bounds. No numerical sampling of Gaussian tails is used.
Only k<=3 is needed for the C1 embedding estimate; higher finite k are
available when derivatives of the inverse or source family are required.

## 3. Uniformly small Roberts perturbation on the complete collar

Put b_n=h_n''/h_n', d_n=1+z^2|b_n|^2/4. For0<=z<=R define

```text
U_n=z|h_n'|/d_n,
Z_n=h_n-z^2 h_n' conjugate(b_n)/(2d_n),
Psi_n(z,x,y)=(U_n,Re Z_n,Im Z_n).                       (NE4)
```

Complex conjugation is at the SAME original point and branch. NE3 gives
h_n'=1+O(epsilon (1+|X|)^-2), b_n=O(epsilon (1+|X|)^-3),
partial_X b_n=O(epsilon (1+|X|)^-4), epsilon=|n-1|. Shrink the
interval so |h_n'|>=3/4. Since d_n>=1, direct differentiation of NE4 gives

```text
|Z_n-zeta|<=C epsilon (1+|X|)^-1,
|U_n-z|<=C epsilon z(1+|X|)^-2,
sup_(D_+ union D_-) ||D Psi_n-I||<=C epsilon,
U_n/z extends smoothly and positively to z=0.           (NE5)
```

All constants depend only on a,g,R and the fixed n neighborhood.
The rational formulas and nonzero h_n' give bounded mixed n/spatial
derivatives of Psi_n-Id and U_n/z of every fixed finite order, including at z=0 and z=R.
There is no unbounded target-chart coefficient left in these estimates.

## 4. Global injectivity: convex-bank estimate plus separation

Each D_+={0<=z<=R,y>=g} and D_-={0<=z<=R,y<=-g} is convex in
the ORIGINAL real coordinates. Choose a fixed epsilon0>0 so NE5 gives
sup||D Psi_n-I||<1/4 and sup|Psi_n-Id|<g/2 for |n-1|<=epsilon0.
The existence of such epsilon0 follows from the uniform estimates;
this review does not assign an uncertified decimal interval.
For two points in the SAME bank integrate D(Psi_n-Id) on their segment:

```text
(3/4)|p-q|<=|Psi_n(p)-Psi_n(q)|<=(5/4)|p-q|.            (NE6)
```

This proves injectivity on each whole unbounded bank, not merely local
invertibility. Opposite-bank images have respectively Im Z_n>g/2 and
Im Z_n<-g/2, so they cannot collide. In fact |p-q|>=2g there and the
uniform displacement gives the GLOBAL union estimate

```text
(1/2)|p-q|<=|Psi_n(p)-Psi_n(q)|<=(3/2)|p-q|,
                         p,q in D_+ union D_-.         (NE7)
```

No path between opposite banks or global convexity of their union is
assumed. The scalar covariance may contain cross-bank endpoint pairs;
the SAME injective map and target isometry apply to those pairs too.

## 5. Jacobian, boundary regularity and smooth inverse

The singular values of D Psi_n lie in(3/4,5/4). The determinant retains
its positive n=1 orientation by continuity, hence the Euclidean Jacobian
J_n satisfies (3/4)^3<J_n<(5/4)^3 uniformly. Shrink epsilon0 once more
if needed so 3/4<U_n/z<5/4 on the closed collar. Thus U_n=0 precisely
at z=0; the defining-function factor has a uniformly positive extension.

The formulas extend smoothly to an open neighborhood of every boundary
or corner point using |y|>g/2 and allowing slightly negative z. Their
nonzero Jacobian gives local Ck inverses there. NE7 makes these inverses
agree globally on the image, including the original boundary faces.
It also gives properness onto that image: escaping sequences cannot
acquire finite image limits, since Psi_n-Id is uniformly bounded.
There is no claim that the image equals the original source collar.

Apply the parameter-dependent inverse function theorem to
(n,p)->(n,Psi_n(p)). The inverse is jointly smooth in n and image
coordinates on the family of images, with compatible boundary charts.
Uniform inverse derivatives of every fixed finite order follow from
NE5, the determinant lower bound, and differentiated inverse identities.
No local-to-global inversion or no-caustic implication is left unstated.

## 6. A fixed inverse neighborhood containing the moving source supports

The same proof applies with g replaced by g/2 and R by2R. For a concrete
coverage argument, extend NE4 to signed z in[-2R,2R]; U_n/z remains
positive, U_n is odd and Z_n even in z. Put r0=min(g/8,R/4) and
shrink the n interval until the displacement is<r0/2 and its derivative<1/4.
For any target Y with0<=U<=3R/2 and +/-Im Z>=3g/4, the closed ball
of radius r0 around Y stays in the corresponding signed enlarged bank.
The map X->Y-(Psi_n(X)-X) is a contraction of that ball into itself.
Its fixed point solves Psi_n(X)=Y, and U_n/z>0 forces z>=0.
Hence this FIXED target neighborhood lies in every enlarged-bank image.
The original source image lies in it too, since U_n<=5z/4 and its
horizontal displacement can be chosen<g/4. This proves the common-inverse
assertion used for source differentiation, including the z=0 face.

## 7. Parent FN1--2 and FN5: targeted disposition

Read parent at SHA256
3fa403fa688ac516d51322cff5ffde4e0047ea8804b14c93fe3f737d74ab63e0.
FN1--2 ACCEPTED for a sufficiently small uniform n interval, with the
global/common-inverse arguments above. No optimal numerical interval is
certified. Weighted source and covariance estimates FN3--4 are assigned
to the separate reviewer and are not certified by this geometry proof.

Differentiating NE1 at n=1 gives exactly

```text
vhat=-zeta+(zeta^2-a^2)(w-i pi)/(2a),
v=(zeta^2-a^2)w/(2a),
k=vhat-v=-zeta-i pi(zeta^2-a^2)/(2a),
sigma_k=Re(k')=-1+pi y/a.                              (NE8)
```

The bulk displacement from NE4 is W^z=z Re(vhat'),
W^i=vhat^i-z^2 partial_i Re(vhat')/2. The difference from the old
residual displacement is exactly K=-Dilation+pi K_E, an H3 Killing
field; equivalently Hess_X sigma_k=0 makes all its FG metric variations
zero. This uses the SAME unwrapped w, including the lower-bank2pi term.

Differentiating the parent's transported source coefficient algebraically
gives dot F=-div(F W)+(W^z/(2z))F, with the physical square-root factor
retained. Replacing W by the old residual changes this by the common
Killing source derivative. Its two contributions cancel in the complete
scalar covariance because (K_X+K_Y)G_phi=0. No single endpoint contribution
is separately set to zero. FN5 is ACCEPTED in this scalar scope; it does
not discard branch data, recenter C0, or identify a physical graviton cut.

Primary formula receipt: Chen--Kaplan--Sharma, arXiv:1905.00015v1,
equations3.10--3.11, read in the archived text at
`data/derived/holographic-finite-replica-geometry-20261028/sources/`.
The primary supports NE4 and its local FG metric; NE2--7 and the global
coverage proof are derived here. The frozen local geometry review was
read for its nonfocal/global distinction, not promoted to injectivity.

All core proofs and parent scope saved before19:14UTC. Initial direct
guard gap19:06:50--19:09:40 was170s, exceeding120s; subsequent direct
checks19:11:01,19:11:48 and19:13:28 were within120s. Watcher sampling
does not excuse the initial lapse. Latest allowance72%; reserve unchanged.
Owned watcher stopped19:14:35UTC; no further physics in this sidecar.
