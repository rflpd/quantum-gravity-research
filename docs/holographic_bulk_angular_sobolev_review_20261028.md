# Angular Sobolev compact-interaction review

2026-10-28. Independent targeted review; no nested agents; only this file written.
Verdict: candidate ACCEPTED for the assembled compact matter vertex.
Live quota88% at17:38:39UTC; final guard87% at17:44:37UTC, above35% stop.
45-second watcher30335 confirmed17:38:46UTC; stopped17:44:37UTC.

## 1. Exact source identity and angular derivative bound: accepted

Use [OS1--7](holographic_bulk_optical_source_domain_20261026.md) and
[CF1--2](holographic_bulk_compact_fold_argument_20261026.md).
Write F=tau(z)f_c(x,y), P=(a^2-x^2-y^2-z^2)^2+4a^2 y^2. Then

```text
Q=sqrt(2pi)(Nz)^(5/2)F=sqrt(2pi)(2a)^(-5/2)P^(5/4)F,
dtheta dmu_opt=N^-3 dV_E=(2a)^3 P^(-3/2) dx dy dz,
|grad_opt Q|^2 <= N^2 |dQ|_gE^2=P/(4a^2)|grad_xyz Q|^2,
int dtheta ||Q||_2^2 = pi/(2a^2) int P |F|^2 dx dy dz,
int dtheta ||grad_opt Q||_2^2
 <= pi/(8a^4) int |P grad F+(5/4)F grad P|^2 dx dy dz.       (AS1)
```

The inequality discards only the nonnegative angular derivative from
the full Euclidean gradient. Chart exceptional sets have zero measure;
the cap gap excludes P=0 on nonzero source support. No lower-z factor
is dropped. The last integrand has polynomial weights multiplying F
and its first derivatives. Compact C1 tau and the bounded smooth cap
filter, including its derivative, reduce it to Gaussian moments.
Those moments are uniformly finite for the original bounded centers.
Thus J_c:=int dtheta ||Q_c,theta||_(H1(half))^2 is uniformly finite.
This is an integrated statement, not a uniform fixed-angle estimate.

## 2. Odd fractional source domain: accepted strictly below1/2

All rows have the same closed optical support C from OS3. In fixed
boundary charts its geometry is uniformly equivalent to a Euclidean
half rectangle. Odd extension E_o obeys, for0<s<1/2,
||E_o Q||_Hs <= C_(C,s)||Q||_H1(half). To see the boundary part directly,
integrating the opposite-side Gagliardo kernel bounds it by
C_s int_0^V v^(-2s)||Q(v,.)||_L2^2 dv. The one-dimensional H1 bound
controls sup_v ||Q(v,.)||_L2, and int_0^V v^(-2s)dv is finite.
Same-side differences are controlled by H1 and the compact geometry.
Elliptic spectral norms on the complete optical H2 therefore give

```text
A_c,s:=int dtheta ||(1+h^2)^(s/2)Q_c,theta||_2^2
       <= C_(C,s) J_c < infinity, h=sqrt(-Delta_opt-1/4)_D. (AS2)
```

The notation is the Dirichlet spectral norm, not a zero-trace condition
on Q for s<1/2. OS4--6's nonzero trace forbids the endpoint s=1/2.
The estimate consequently neither erases the original boundary trace
nor contradicts the infinite sharp moment in OS6.

## 3. Fractional Hardy step on a closed compact B: accepted

For u_>=exp(i epsilon r h)1_[1,infinity)(h)b(h)Q/(2h), where b is1
or the original SINGLE B/C multiplier, spectral calculus yields
||u_>||_(H_D^(1+s))+||partial_r u_>||_(H_D^s)
<=C_s ||Q||_(H_D^s), uniformly in r, signs and angular separation.
The bound uses sup_(p>=1)|b(p)|<infinity; the Bose infrared is separate.
The odd realization gives a local odd H^(1+s) extension of u_>.

Choose an even smooth cutoff equal to1 on a rectangle containing B
and all segments (lambda v,u),0<=lambda<=1, from B to the boundary.
In flat coordinates put U=cutoff*u_>, oddly extended, and g=partial_v U.
Then g is even, belongs to H^s(R2), and the trace U(0,u)=0 gives

```text
U(v,u)/v = int_0^1 g(lambda v,u) dlambda,
||g(lambda v,u)||_Hs(R2) <= lambda^(-1/2)||g||_Hs(R2),
||U/v||_Hs(R2) <= 2||g||_Hs(R2) <= C||U||_H^(1+s).   (AS3)
```

The dilation inequality follows by Fourier change of variables:
(1+lambda^2 xi_v^2+xi_u^2)^s <= (1+|xi|^2)^s. Smooth odd
approximation justifies the identity and limit. Local norm equivalence
transfers AS3 to g_opt. Both v*coth(v) and v*csch(v) are smooth bounded
multipliers near zero. Therefore all converted jets
partial_r u, partial_v u+coth(v)u/2, sech(v)partial_u u, and N*u
are locally H^s with the same bound, including where B touches v=0.

## 4. Low frequencies, minimal stress and angular assembly: accepted

[CA4--7](holographic_bulk_causal_fold_domain_review_20261026.md) and
CF10--12 retain the exact density O(p^2), covariance1/(2p), and single
Bose factor O(1/p). On a closed compact B the low kernel is C1 and odd,
so u_<(0,u)=0 and ||u_</v||_Linfty(B)<=C||Q||_2. All converted first
jets, including N*u_<, obey that local bound; the omitted band(0,mu)
gains O(mu). This uses the local kernel, never a global h^-2 Q vector.

Set p_s=2/(1-s), q_s=1/s. Local H^s embeds in L^p_s in dimension2;
see [Di Nezza--Palatucci--Valdinoci, Theorem6.7](https://www.math.stonybrook.edu/~bishop/classes/math638.F20/Sobolev-Hitchhikers-Guide.pdf).
The high jets from AS3 and bounded low jets therefore satisfy the same
L^p_s bound by ||Q||_(H_D^s). In the physical static frame the volume
N^3 dmu_opt cancels the two N^-3/2 derivative factors exactly; the
mass term is the product(N*u_A)(N*u_B). Since1/q_s+2/p_s=1,

```text
|V_H(t)(u_A(r),u_B(r))|
 <= C_(B,C,s)||H_hat(t)||_L^q_s(B)
                  ||Q_A||_(H_D^s)||Q_B||_(H_D^s),
|F_B[H]| <= C_(B,C,s) M_B,s(H) int |dJ(c)| A_c,s,
M_B,s(H)=int_R exp(-|t|)||H_hat(t)||_L^q_s(B)dt.        (AS4)
```

Here H_hat contains ALL static physical orthonormal components. Full
minimal trace, shift and m^2=-3/4 terms are bounded, not removed. CF4's
oriented integral and |W_theta(s)|<=C exp(-|s|) yield AS4 by integrating
|s|>=|t|; the original angular margin is unchanged. Cauchy--Schwarz
gives (int dtheta ||Q_c,theta||_(H_D^s))^2<=2pi A_c,s,
uniform in center, retaining both original angular triangles/banks.
This proves the proposed replacement of spatial C0 by L^(1/s), q_s>2.

## 5. Parent's Poincare bridge: exponent and endpoint checked

On B contained in[0,V]x[-U,U], A=cosh(v)cosh(u) is bounded,
D=A+cosh(t), J=(a/D)^3, and dT dx dz=J dt dmu_opt.
Thus J is comparable to exp(-3|t|), z<=C_B exp(-|t|), and the
Poincare-to-static frame boost is uniformly bounded (CG6--7, FD18).
For each regular-frame component m=z^(1/2)w, w in L^r(dT dx dz),
r=6/(3-2sigma)>2, and2<q<=r, finite optical volume and Holder give

```text
f(t)^r=int_B |w|^r J dmu_opt,
||H_hat(t)||_Lq(B)<=C_B exp((3/r-1/2)|t|) f(t),
int exp(-|t|)||H_hat(t)||_Lq(B)dt
 <=C_B int exp(-sigma|t|)f(t)dt <=C_(B,sigma)||w||_Lr. (AS5)
```

The last step uses Holder in t, since3/r-1/2=1-sigma and sigma>0.
Choose1/2-sigma/3<s<1/2, so2<q_s<r. AS4 then composes with the
existing flat H^sigma bound on w. The mapping covers v=0; no inverse
power of v is introduced by J or the boost. Bounded Poincare-frame
pieces also have finite M_B,s directly. This checks the bridge, not
the parent's separate identification of every metric piece with w.

## 6. Cutoff identification, contacts and parent disposition

High spectral cutoffs converge in the H_D^s source norm, hence in all
AS3 jet norms; AS2 dominates their actual angular/center integrals.
Low cutoffs converge locally with the O(mu) bound already stated.
For finite q_s, smooth interior metric tests are dense in M_B,s, so
AS4 extends the original assembled CF functional uniquely, including
boundary and time exhaustion. This invokes no complex-time metric,
boundary integration by parts, new zero-mode subtraction or contact.
Keep the original Wick factors, both branches, endpoint ordering,
reference/contact rows and normal Ward root/contact Z where present.
The separate [FD17 tail bound](holographic_bulk_finite_fold_domain_review_20261026.md)
is retained outside B; this review proves no additional tail theorem.

Read parent CS1--CS2 at17:43:30UTC: accepted, including center continuity;
112-line parent SHA256:4511594a1b4b7198d537a16fa2bf14b8fe0e215bcc3dd49883f686905225a178.
CS4's local domain means restriction of the inherited odd realization.
The primary paper's Lemma5.2 and Theorems6.5/6.7 were checked directly.
Three exact symbolic checks pass: source coefficient, absolute Poincare
Jacobian and time exponent. AS5 uses Fubini slices, not a Sobolev trace
at each t. Thus the compact-interaction regularity gap is closed once
the parent's stated metric-piece membership is supplied; no stronger
propagation regularity, entropy value or novelty claim follows.

Final receipt17:47UTC: completed source/stress/density read of parent CS1--5.
Parent SHA256:3a9f2d4b01b265d32da8314d0c98db51db7a66ef3daaadc66d910e8d9ef38637.
CS1--3, including compact response inequality(CS6): YES, accepted by AS1--4.
CS5 density/partition and limited scope: YES, using inherited tail continuity
and the separately reviewed metric membership; no critical gap in this scope.
Source proof covers actual same-center angular rows, both banks, s<1/2,
closed-boundary jets, Bose infrared and original regulator/contact ledger.
No full selected E/L or entropy approval. Fresh guard86% at17:46:49UTC;
resumed watcher48451 confirmed live17:45:24UTC and stopped before this receipt.
