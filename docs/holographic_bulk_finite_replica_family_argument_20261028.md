# Finite replica geodesic family through an infinity-normalized target chart

2026-10-28. Parent argument under independent embedding and source-domain
challenge. Original geodesic labels, radial weight, Gaussian/cap factors,
same-center pairs and fixed C0. This concerns the SCALAR prepared family;
metric-mixed responses, graviton cut, surface ledger and entropy remain open.

## FN1. Remove the moving coordinate pole by one common target isometry

The finite FG map and metric used below are equations3.10--3.11 of
[Chen--Kaplan--Sharma](https://arxiv.org/pdf/1905.00015v1), archived locally.
Their map is a local formula; the source-domain and injectivity arguments
are separate. Write zeta=x+i y, a=tan(pi/8), t=1/n, and keep the ORIGINAL
w(zeta)=log[(a+zeta)/(a-zeta)] with0<Im(w)<2pi on both gapped banks.
Set q_n=exp(tw), q0=exp(i pi t). The original boundary map is
f_n=a(q_n-1)/(q_n+1). Instead apply a single TARGET Mobius isometry
M_n(q)=a t(q+q0)/(q-q0) to every endpoint, obtaining

```text
h_n(zeta)=a t coth[t(w(zeta)-i pi)/2], h_1=zeta.       (FN1)
```

This is M_n composed with q_n, hence differs from f_n by one common
target H3 isometry. The scalar Green kernel on the transported global
normalizable domain is invariant under that isometry. Source labels,
weights and reference are not changed. No independent isometry is
chosen for each endpoint or reflected bank.

Use a slightly enlarged bank |y|>=g/2 and radial interval0<=z<=2R,
where g=tanh(.25)/2 and R=.4. For n in a small fixed neighborhood of1,
the only coth pole allowed by |Im(w-i pi)|<pi and t<2 is w=i pi,
which is the original point at infinity. At infinity, with eta=1/zeta,

```text
w-i pi=2a eta+(2a^3/3)eta^3+O(eta^5),
h_n=zeta+a^2(t^2-1)/(3zeta)+O((n-1)zeta^-3).          (FN2)
```

The expansion and its n derivatives are uniform near n=1. On the finite
part of each enlarged bank the denominators stay away from zero and
all maps are analytic. Compactification plus FN2 therefore gives, for
each needed finite k (at least through k=4),

```text
|partial_zeta^k(h_n-zeta)|<=C_k |n-1|(1+|zeta|)^(-1-k),
|partial_n^j partial_zeta^k(h_n-zeta)|<=C_(j,k)(1+|zeta|)^(-1-k),
                                                j=1,2. (FN3)
```

For k=0, subtract zeta before taking the first estimate. For k>=1,
differentiate that difference. The n derivatives of zeta are zero.
No assertion is made at the excluded branch points zeta=+/-a.

## FN2. Exact boundary-normal embedding and global source-bank injectivity

Put d_n=|h_n'|, k_n=h_n''/h_n', H_n=1+z^2|k_n|^2/4. The exact real
Euclidean Roberts map into Poincare H3 is

```text
U=z d_n/H_n,
Z=h_n-z^2 h_n' conjugate(k_n)/(2H_n),
Psi_n(z,x,y)=(U,Re Z,Im Z).                           (FN4)
```

It has FG radial metric g_zz=z^-2 and g_zi=0 with the original flat
leading boundary representative. Hence z is the declared defining
function and constant x,y curves are its boundary-normal geodesics.
The original scalar geodesic operator has fixed density in these
coordinates. The source domain is a region of the same smooth replica
geometry, reexpressed using the common target isometry.

FN3 gives uniform C1 closeness Psi_n-I=O(|n-1|) on each enlarged bank,
including z=0. The ratio U/z, its required coordinate/n derivatives,
and the flat Jacobian J_n=det(DPsi_n) extend smoothly and remain bounded
above and away from zero. Higher finite derivatives needed for J_n's
first n derivative are also controlled. Uniform horizontal displacement
is O(|n-1|), and U/z=1+O(|n-1|).

Each bank {0<=z<=2R, +/-y>=g/2} is convex. Choosing the C1 error below
1/4 proves a global lower Lipschitz bound on that bank by integrating
the derivative along the straight segment. Choosing the uniform
horizontal displacement below g/4 separates the images of the ORIGINAL
banks |y|>=g. Thus there are no self-intersections of the source embedding,
within a bank or between the two original banks. A smaller uniform
n interval may be used for the enlarged banks if a common inverse
neighborhood is needed. This is stronger than a nonzero local determinant.

The local FG metric bound from the geometry review is compatible with
this smaller interval; its larger numerical nonfocal interval is not
being asserted as the global injectivity interval. The new interval
exists by uniform estimates; its optimal endpoints are not computed.

## FN3. Exact transported flat scalar source

In Poincare H3 the original mass m^2=-3/4 Dirichlet covariance is
G_phi(X,Y)=sqrt(z_X z_Y) G_D(X,Y), where

```text
G_D(X,Y)=(1/(4pi))[1/|X-Y|-1/|X-Y_reflected|].        (FN5)
```

This is the existing scalar covariance, not a change to an improved
stress tensor. Write F_c(z,X)=tau(z)f_c(X), tau=-w', C=sqrt(2pi).
The original normal row is C int F_c psi d^3X, psi=phi/sqrt(z).
Under the finite embedding FN4 it becomes the SAME n=1 flat Dirichlet
field with transported source

```text
F_c,n(Y)=[F_c(X) sqrt(U(X)/z)/J_n(X)]_(X=Psi_n^-1(Y)). (FN6)
```

The family is extended by zero outside its source images. Work first
on the enlarged banks and radial interval: the original cap has a
strict lateral margin there, and tau and tau' vanish at the upper
support end. The bottom z=0 is preserved by U=z times a positive
smooth function. No moving-boundary delta occurs. The scalar covariance
of the actual finite geodesic row is exactly C^2 B_D(F_c,n,F_d,n).

The FN3--4 bounds and compact original centers imply a uniform Gaussian
envelope for F_c,n and its first n derivative, with support0<U<=2R.
Only tau and tau' are used. Horizontal inverse displacement is bounded,
so the Gaussian remains uniform in the target coordinates. Choose b>0
small enough and w_b(Y)=exp(-b|Y_parallel|^2) on that radial slab.
Then pointwise differentiation away from zero-measure joins and dominated
convergence give

```text
||(F_c,n-F_c,1)/(n-1)-dot F_c,1||_(L2/w_b) ->0,      (FN7)
```

where the norm is ||F/w_b||_2. The family and its first derivatives
are uniformly bounded in that norm. Center differences and their
finite-variation integration obey the same bounds. No second source
derivative or quadratic Taylor remainder is assumed from C2 w.

## FN4. A direct bounded covariance form and the actual derivative

For Y,Y' in the half-space, 0<=G_D(Y,Y')<=1/(4pi|Y-Y'|).
The kernel w_b(Y)G_D(Y,Y')w_b(Y') is bounded on L2 of the finite radial
slab by Schur's test: on |Y-Y'|<1 the integral of1/|Y-Y'| in3D is finite;
outside that ball use1/|Y-Y'|<=1 and the finite integral of w_b.
The same estimate holds with Y and Y' reversed. Consequently

```text
|B_D(F,G)|<=C_b ||F/w_b||_2 ||G/w_b||_2.              (FN8)
```

This elementary weighted estimate controls the entire unbounded
Gaussian source plane and the z=0 face; it is not a point-field
regularity claim or a global unweighted inverse-Laplacian bound.
Combining FN6--8 proves the actual finite-family covariance derivative

```text
dot C_cd=C^2[B_D(dot F_c,F_d)+B_D(F_c,dot F_d)].        (FN9)
```

There is now a common family and a dominated source topology, rather
than only a regulated first-variation insertion. Limits of original
source cutoffs and same-center quadratures are compatible with this
derivative. This theorem still requires the embedding assertions
FN1--4 to pass the separate independent challenge.

## FN5. Agreement with the original unwrapped first variation

At n=1 the normalized boundary velocity is
vhat=-zeta+(zeta^2-a^2)(w-i pi)/(2a). Its difference from GT2's original
velocity v=(zeta^2-a^2)w/(2a) is the quadratic Mobius generator

```text
k(zeta)=-zeta-i pi(zeta^2-a^2)/(2a).                  (FN10)
```

The bulk first displacement from FN4 is W^z=z sigmahat,
W^i=vhat^i-z^2 partial_i sigmahat/2, sigmahat=Re(vhat').
Differentiating FN6 yields

```text
dot F=-div(F W)+(W^z/(2z))F.                          (FN11)
```

This is exactly GT3's source coefficient with v,sigma replaced by
vhat,sigmahat. The difference is one common H3 Killing transformation.
Its two endpoint contributions to the full scalar covariance cancel
by the exact isometry invariance of G_phi. Thus FN9 agrees with GT5
in its ORIGINAL bank convention; the branch contribution has been
accounted for by a shared target isometry, not discarded by rewrapping.
Keep C0 fixed: the original quadratic-source expectation derivative
is dot C_cc/sqrt(2). No new preparation or normal ordering is introduced.

The scalar finite-family result does not establish metric-mixed source
jets, the full gravitational covariance/cut, selected E/L coefficient,
surface/current or counterterm ledger, or the missing-matter feasibility
comparison. Those remain obligations of the unchanged research goal.
