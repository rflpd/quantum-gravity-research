# Tangential corner descendants: original Cauchy jets and reflecting selection

2026-10-26. Bounded independent action review. Core saved before the 12:03
checkpoint. Only this file is edited. Original source, preparation term,
half-vertex, kappa, boundary realization and retained Cauchy contacts remain.

**The first tangential descendant and its proposed initial data are correct
for the retained u0 tower. That tower is not the complete actual initial
data beyond this order.** An independent Euclidean normal derivative and
the order-five stress coefficients already prevent that identification.
Reflection selects an inhomogeneous descendant after its lower-order
forcing has been selected; it does not supply missing initial source jets.

## 1. Which initial data are actually supplied by the source

Use the frozen six-component order (a,b,V_T,V_x,T_b,U), q=z^2 h,
P=z^2 L, E_H=SP/2. In the actual preparation gap write

```text
u(y,x)=3 kappa A(y,x), A=sqrt(2) integral_J l(y,x)^2,
u0(x)=u(0,x),
M_E=(1/2)D_H,E K_E, P_E M_E=2 kappa S^-1 K_E.           (TA1)
```

The integral denotes the unchanged center/source bilinear, when present;
it is not the square of its center integral. The complete inverse includes
P once, although P vanishes locally in this strip. Wick pullback is
y=iT, q_Tz=i q_yz, q_Tx=i q_yx, partial_T=i partial_y.
The full reflected source makes u even in y. The forced coefficients
already established in the initial-radial review give the following part
of the value and ordinary time derivative, with all a,c,gamma branches
and their actual first jets kept separately:

```text
q0[u] = z^3 (0,0,0,0,-u0,u0)
      + z^4 (0,0,0,u0'/2,0,0) + order-five terms,
q1[u] = z^4 (0,0,-u_yy(0,x)/2,0,0,0)
                                      + higher terms.          (TA2)
```

In particular the displayed velocity is not zero merely because q_Tz is
zero on the reflected cut. Its two factors of i give the minus sign.
Reflection gives u_y=0; it gives no identity u_yy=-u_xx or u_yy=0.
The boundary coefficient l is not harmonic in (y,x): its Laplacian drives
the next radial scalar coefficient. Thus u_yy is an actual independent
coefficient for purposes of an x-derivative tower. No new source has been
chosen by exhibiting it.

## 2. First descendant and its front coefficient

For the retained tower q=sum_n z^(3+n) u0^(n)(x) f_n(r), r=T/z,
direct substitution in the full operator gives

```text
M_s=(1-r^2) partial_r^2+[(2s-3)r I+B_T]partial_r
                                      +C-s(s-2)I,
M_(3+n) f_n=-B_x f_(n-1)+f_(n-2).                     (TA3)
```

Take f_0 to be the previously selected three-component tracefree corner
solution (a0,v0,u0_model), with unit initial scalar coefficient; its
u0_model is distinct from the function u0(x) in TA1. At n=1 only (b,V_x)
is populated, and the equations and initial data are

```text
B_T,odd=[[0,2],[2,0]], C_odd=diag(0,3),
M_4 (b1,vx1)=(-2 v0, 2 a0-3 u0_model),
(b1,vx1)(0)=(0,1/2), (b1,vx1)'(0)=(0,0),
(b1,vx1)''(0)=(0,-1/2), b1'''(0)=1.                  (TA4)
```

These are the correct coefficients of the retained order-four value;
the velocity in TA2 first enters at the next tower scaling and is not
contradicted by TA4. It cannot subsequently be set to zero as actual data.
At the initial slice F_x= -partial_T b+partial_x a+
partial_z V_x-3V_x/z-partial_x U/2. The two order-z^3 terms from
V_x=z^4 u0'/2 and U=z^3 u0 cancel exactly. This verifies why the
coefficient 1/2 is required, without imposing F=0 at positive time.

The parent's additional pre-front calculation is correct. Put d=1-r.
If f0_sing=c_* (1/2,-1,1)d^(1/2), then its odd forcing is
2c_*(1,-1)d^(1/2). On this eigenvector B_T,odd has eigenvalue -2;
the M4 indicial multiplier at p=3/2 is
p[2p-7-(-2)]=-3. Therefore

```text
(b1,vx1)_first_nonanalytic
       =-(2/3)c_* (1,-1)(1-r)^(3/2).                  (TA5)
```

The homogeneous fractional exponents are 5/2 and 9/2. Consequently no
logarithm resonates with this first forced 3/2 term. Analytic terms and
higher fractional/logarithmic terms remain. This statement uses the same
c_* proved for the MODEL f0; it is not a front coefficient of the complete
actual cap. The first derivative of this forced term is bounded at the
front, unlike that of the retained f0 square-root term.

## 3. A concrete obstruction to assigning zero higher initial data

There is also a value obstruction, not only the velocity in TA2. The exact
closed trace equation gives the actual forced order-five trace

```text
tr q_E = gamma z^Delta + (4 kappa/11) B z^5 + ...,
B=(sqrt(2)/2) integral_J [l Delta_E l-|d_E l|^2],
Delta=1+sqrt(5).                                      (TA6)
```

The original fast gamma and its descendants are separate. B is a distinct
source bilinear, not a fixed multiple of partial_x^2 A. The tracefree u0
tower remains tracefree under TA3 if assigned tracefree initial data; it
therefore cannot reproduce TA6. This is an explicit missing coefficient,
not a general appeal to an unspecified domain. Even within the tracefree
part, the order-five tensor stress contains l_i l_j, as derived below.
One may consistently study the tower with chosen zero higher jets as a
subproblem, provided the difference from TA2 and TA6 is retained as actual
initial remainder/peeling data. It cannot be called the complete source
continuation or used to delete those pieces.

## 4. Reflecting selection for the inhomogeneous first descendant

First fix the selected f0 on both sides of r=1. The forcing in TA4 is then
fixed distributionally. Choose an inhomogeneous real continuation of the
pre-front f1 with that forcing. Its forced 3/2 term is continuous and has
continuous first derivative; no independent front delta is inserted.
All continuations differ by the two one-sided homogeneous fractional
solutions g1,g2 with leading powers 5/2,9/2. The analytic jump matrix is
7I+B_T,odd, with determinant 45, so there is no analytic step freedom.

Let L_- extract the excluded radial A/b power zero and V_x power minus
one, including subtraction of their forced descendants in the coupled
inhomogeneous expansion. If f1_part is the chosen particular continuation,

```text
M_ij=(L_- g_j)_i,
f1_ref=f1_part+sum_j c_j g_j,
c=-M^-1 L_- f1_part.                                 (TA7)
```

The homogeneous 2 by 2 connection matrix is invertible by the same
Laplace/Euclidean form argument as the frozen corner review. For a
combination g with both slow traces zero, z^4 theta(T-z)g(T/z) is a
zero-data homogeneous solution. The fast infinity powers are 2 for b
and 1 for V_x; its Laplace transform is z^5 integral_1^infinity
exp(-pzr)g(r)dr, with fast lower powers z^2,z^3, a harmless O(z^5)
finite-r contribution, and exponential upper decay. Finite logarithmic
descendants stay in the inherited radial form domain. The Euclidean
fiber gap forces it to vanish. This proves uniqueness of TA7 when the
inhomogeneous reference has the asserted polyhomogeneous continuation.

The inhomogeneous slow trace is not obtained by independently discarding
every large power of each component: forced descendants of selected f0
must first be included. At higher n the same construction requires the
already-selected lower-order forcing and the ACTUAL assigned Cauchy jets.
No convergence of the infinite tangential series, weighted residual bound,
or full prepared-cap propagation theorem follows from this finite ODE
prescription.

## 5. Explicit next source coefficients and the radial Ward test

The following coefficient calculation makes the missing source information
more precise. Let J=2 kappa S^-1 K_E, with Euclidean frame components,
and let J_A5,J_T5,J_U5 denote its order-five tangential tracefree,
tangential trace and radial entries. The minimal scalar stress, including
its mass term, gives

```text
J_A5,ij=2 kappa sqrt(2) integral_J
                  [l_i l_j-delta_ij |d l|^2/2],
J_T5=kappa sqrt(2) integral_J [l Delta_E l+2|d l|^2],
J_U5=-3 kappa sqrt(2) integral_J l Delta_E l,
3 J_T5-J_U5=Delta_E u.                                (TA8)
```

For example K_ij,5=sqrt(2)[l_i l_j-delta_ij(9lb+|dl|^2)/2],
K_zz,5=sqrt(2)[6lb-|dl|^2/2], with b=-Delta_E l/6 inside
each original bilinear. This derives TA8 directly with the original
normalization. There is no extra half-vertex.

After the separately retained homogeneous families have been subtracted,
the forced metric coefficient equations at this integer power are

```text
A_5,ij=[2 partial_i partial_j u-delta_ij Delta_E u-J_A5,ij]/15,
T_5=(3 Delta_E u-J_T5)/11,
U_5=(-3 Delta_E u-J_U5)/11,
T_5+U_5=(4 kappa/11) B.                              (TA9)
```

These are coefficient identities from the full coupled equations; an
independent order-five tensor remainder estimate is not claimed here.
The trace coefficient itself already has the proved RD10 remainder.
The differentiated order-four mixed coefficient used in TA2 is proved
by RD9. Both suffice to reject zero higher jets as a description of the
complete actual data. TA9 also exhibits the additional tracefree source
tensor l_i l_j, rather than concealing it inside a generic remainder.

At the Lorentzian cut the radial Ward expression is
F_z=-partial_T V_T+partial_x V_x+(U_z-T_b,z)/2+(T_b-2U)/z.
The forced order-z^4 coefficient, using TA2 and TA9, is exactly

```text
[F_z]_4=(u_yy+u_xx+U_5-3T_5)/2=0.                   (TA10)
```

The last equality is TA8. If the actual V_T velocity in TA2 is omitted
while the other actual coefficients are kept, the defect is
-u_yy/2. Thus the claimed independent velocity has a concrete constraint
test. Its omission cannot be repaired by merely selecting a different
post-front homogeneous branch: those branches have zero initial data.
This test concerns initial F=0, not the incorrect stronger condition
normal F=0; the original stress-forced normal Ward root is retained.

## 6. Parent hierarchy receipt and bounded conclusion

Read [the tangential corner argument](holographic_bulk_tangential_corner_argument_20261026.md),
all sections TC1--TC5, all displayed equations TC1--TC6, and the
inherited-evidence paragraph, SHA256

```text
1a4ced55eb571c839ab1e3644a0ea1c81c80ebce8de6cdebd6dc4be289481116
```

The full tracefree matrices, exact finite-sum residual, first descendant
and leading fractional coefficient are accepted. The all-order lowest
nonanalytic recurrence also checks. For even n=2m the forcing of first
fractional order is E_(m-1)e_- and the multiplier is -m(2m+1).
For odd n=2m+1 both forcing terms contribute, giving
2E_m+O_(m-1); the multiplier is -(m+1)(2m+3). Consequently

```text
E_m=(-1)^m 2^m c_*/(2m+1)!,
O_m=-2 E_m/(2m+3).                                    (TA11)
```

For m>=1, O_(m-1)=2m E_m, proving the odd recurrence directly.
All these forced exponents precede the corresponding homogeneous
fractional exponents, so analytic initial-data additions cannot change
them and no leading logarithmic resonance occurs. This verifies a
formal local coefficient theorem, not convergence of a derivative series.
The parent's formal sinc has a hyperbolic Fourier multiplier for real
spatial frequency, as it states; no bounded-propagator conclusion follows.

The finite-N residual warning is also correctly conditional. The fast
radial tangential branch is still z^2 at fixed positive T, so extra
powers of z in front of f_n(T/z) do not themselves improve its forcing
weight. No nonzero particular coefficient of that residual was established
for the actual full source by this review.

No parent correction is needed for this hashed version, with its explicit
qualification that the higher initial jets and other families remain.
The distinction is stronger than just retaining a,c,gamma: TA2, TA6 and
TA8 also require further locally forced source coefficients. The fixed
Euclidean preparation, scalar-Hessian contact Z, original charged sector
and action/interface terms are not altered by this model decomposition.

The completed results are TA2's actual mixed first jet, TA4--TA5's first
descendant and wavefront coefficient, TA7's reflecting selection for its
inhomogeneous ODE, and the explicit higher-source/Ward ledger TA8--TA10.
The full cap remainder, convergence or replacement of the tangential
series, and actual physical fold/entropy identification remain unproved.
The domain sidecar's evolving repair calculation is not given a final
cross-review receipt here.

## Verification and operational receipt

AGENTS.md and both checkpoint files were read. The first live quota check
at 11:56:13 UTC reported 55%, and dedicated 45-second monitor session
55926 was started and confirmed live. Further direct checks at 11:56:54,
11:57:56 and 12:01:52 reported 55%,55%,54%; subsequent monitor readings
remained valid and above the 35% stop. The composition interval between
11:57:56 and 12:01:52, and the interval to the next direct check at
12:04:19, exceeded the separate two-minute guard cadence even though
the monitor kept checking; this is not described as full cadence compliance.

A small exact symbolic calculation verified both TA4 jets, the TA5
indicial multiplier, the analytic-jump determinant, TA9's trace, and the
TA10 Ward cancellation. No numerical ODE, new source run, parent test
rerun, new script, other-file edit, or agent was used.

Final guard at 12:05:15 UTC reported 54%. The monitor's last reading at
12:04:48 also reported 54%; the dedicated monitor was stopped at the
checkpoint and its process exited. Eleven equation labels are unique,
code fences balanced, the local link resolves, and the parent hash above
was verified unchanged. The reported eight parent checks were not rerun.
This review is complete; no reviewer process remains.
