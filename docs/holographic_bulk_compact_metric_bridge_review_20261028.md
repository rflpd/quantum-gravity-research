# Compact geometric bridge review — 2026-10-28

Independent of the source/stress proof. Only this new file is owned;
previous reviews remain frozen. Parent checkpoint 17:46, stop 17:49 UTC.
Fresh quota 88% at 17:41:01; own watcher 25769 confirmed live and inspected.
No nested agents. Stop at <=35% or unknown; reserve remains 30%.

## 1. Jacobian, slices and weighted bound — ACCEPT

Let B=[0,V] times [-U,U], dmu=cosh(v)dv du, A=cosh(v)cosh(u),
D=A+cosh(t), and F(t,v,u)=a(sinh(t),cosh(v)sinh(u),sinh(v))/D.
The inherited CG6/OS1 metrics give dV_g=csch(v)^3 dt dmu and
z=a sinh(v)/D, so dT dx dz=z^3 dV_g=(a/D)^3 dt dmu=J dt dmu.
This is the FULL spacetime Jacobian, not a fixed-Poincare-T slice Jacobian.
For finite t it extends positively to v=0: J=(a/D)^3, with no v factor.
The coordinate boundary has measure zero; F is a smooth interior chart.
On B, D is uniformly comparable to exp(|t|), and FD18 bounds the full
metric frame conversion by 4A^2, uniformly in t and down to v=0.

Assume |q_bad|<=C_a z^(1/2)|vfield|; H_bad is its static-frame tensor.
Let w=Ext(vfield) in H^sigma(R^3), r=6/(3-2sigma), 0<sigma<sqrt(5)-2.
Define f(t)^r=int_B |w(F(t,X))|^r J(t,X)dmu(X). Change of variables
and Fubini give ||f||_Lr(dt)<=||w||_Lr(flat). This defines slices a.e.;
no Sobolev trace onto every fixed curved time slice is being asserted.
For 2<q<=r, weighted Holder gives
||H_bad(t)||_Lq(B) <= C_B sup_B[z^(1/2)J^(-1/r)] f(t)
                 <= C_B exp((3/r-1/2)|t|) f(t).
The finite factor mu(B)^(1/q-1/r) is understood (one when q=r).
The weight is a^(1/2-3/r)sinh(v)^(1/2)D^(3/r-1/2): it VANISHES
at v=0 and has no boundary singularity. The case q=r uses its supremum.
Thus M_q(H_bad):=int exp(-|t|)||H_bad(t)||_Lq(B)dt
<=C_B ||exp(-sigma|t|)||_L^(r') ||w||_Lr(flat)
<=C_(B,sigma) ||w||_Hsigma. Here 3/r=3/2-sigma and r'=r/(r-1).
The positive sigma margin is essential; this proof does not give sigma=0.
The estimate applies to compatible tensor differences as well as values.

## 2. The finite profile is bounded — ACCEPT

For N=10 and finite coefficient norms from the final assembly review,
Q_app is bounded in the Poincare frame on the whole finite wedge.
For 0<=T/z<=R, the finite profiles have bounded values, including the
front: every nonanalytic front power is positive (at least 1/2), with
finite logarithms. No bound on the first front derivative is asserted.
For T/z>=R write rho=z/T. BC4--5 express the n-th field as T^(3+n)
times a finite sum of rho^2, rho^3 log(rho), rho^(3+delta),
rho^4 log(rho), and O(rho^(4+delta)(1+|log rho|)^M).
All are bounded for 0<rho<=1/R; this also controls the T=z=0 corner.
BC7's repairs have the form T^(N+4+j)rho^m times finite logarithms,
j>=0, m in {3,4,4+delta,5}, supported at T/z>=2. They are bounded too.
Fixed smooth upper cutoffs preserve this conclusion. H_x^1 bounds for
each finite coefficient give uniform x values; the prior H_x^24 list
more than covers the at-most-N+3 derivatives entering these repairs.
The same estimate holds for coefficient differences, so Q_app converges
uniformly under that finite topology, not just in physical-volume L6.
The existing LC1 bounds give bounded gamma and full trace via H_x^1
embedding into L_x^infinity; the chiral a term is bounded by translation.
Thus q_good is bounded and continuous in the stated coefficient norms;
its bounded boost on B implies M_q(H_good)<=C_B||q_good||_Linfinity.

## 3. Both folds and density — ACCEPT

Use the original negative-fold time pullback and its prescribed tensor
signs. D,J and the positive component bounds depend only on |t|; hence
the same estimate holds on each half-line. This is an absolute norm
bound, not equality of signed fold values or deletion of their phases.
Smooth flat approximants to w converge in Hsigma and therefore in M_q
by section 1, although their restrictions to any particular slice need
not converge. For q_good use its uniform coefficient convergence.
The combined M_q limit agrees with the original tensor distribution on
compact interior tests. No boundary value of the low-regularity metric
is prescribed. In finite q, temporal truncation and cutoffs removing
v=0 converge by dominated convergence in the weighted Bochner norm;
interior space/time smoothing then gives compact smooth metric tests.
This supplies metric-test density. Actual source approximation still
uses the SAME compatible center quadratures and retained tensor contacts.

## 4. Exact parent CS4--5 and overlap — ACCEPT, source step separate

Read CS4--5 of compact_sobolev_argument at SHA256
`3a9f2d4b01b265d32da8314d0c98db51db7a66ef3daaadc66d910e8d9ef38637`.
Sections 1--3 above supply the detailed metric proof required there.
The exact weak sum is r_hom-D(LQ_app); the sign does not affect its norm.
Choose 1/r=1/2-sigma/3<s<1/2 and q=1/s, so 2<q<r as required.
CF13--14 alone do NOT prove the finite-q interaction estimate: they use
C0(B). The separate CS1--3 source/stress audit must establish CS6 in M_q,
including the closed-boundary Hardy factors and original spectral limits.
This review neither substitutes for that audit nor asserts its outcome.

For CS5's partition independence, the TD8 tail measure on a bounded
optical rectangle is e^(-|t|)sech(v)^2 cosh(u)^(-3)||Lambda||^2 dt dv du
against |m_P|. It is nonsingular at v=0. On such an overlap both boost
and inverse boost are bounded, so this weighted L1 norm is <=C_B M_q.
Hence smooth M_q approximation there also converges in the tail norm.
Farther out use weighted L1 truncation/density; together these give
common compact smooth approximants in the two partitioned norms.
No derivative of the metric appears in this minimal vertex, so a smooth
spatial partition introduces no extra vertex or boundary derivative row.
Agreement on the common core and these continuous extensions proves
partition independence. Keep the signed assembled contour functional:
FD17 bounds it AFTER the signed inner integration, not the absolute raw
unintegrated real-r stress. TD8 itself controls only the exterior tail.
Conditional on CS6, the metric bridge plus TD8 does establish the actual
assembled MATTER-VERTEX extension and source-preserving continuity.
It establishes no endpoint rows, whole E/L value or full entropy.

## 5. Final read scope and close

YES for the geometric CS4--5 bridge; no critical gap found in that scope.
Current-parent read scope: CS4--5 and the CS6 norm/extension paragraph,
not an independent audit of CS1--3. An earlier CS1--2 draft was read for
context only. Parent hash was rechecked unchanged at 17:46:42.
Targeted frozen inputs: CG6--7, OS1, FD17--19, original TD8, CF13--14,
CA10--11, BC4--8, finite-family domain section 5; prior profile and
assembly proofs reused. No new algebra run or external theorem imported.
Geometry was saved at 17:42:36; profile/density by 17:43:49, before the
17:46 partial checkpoint. The exact-parent audit was added at 17:46:07.
Direct guards stayed within two minutes in this batch; final quota 86%.
Final mathematical save UTC: 2026-10-28T17:47:12.264399+00:00
Own watcher 25769 stopped; exit 130 confirmed. Frozen inputs were not edited.
