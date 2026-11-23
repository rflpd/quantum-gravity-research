# Finite tangential truncation: boundary subtraction review

2026-10-26. Independent boundary-only review; partial checkpoint saved
at 13:21 UTC. This new file is the sole owned research artifact. No
nested agents or changes to frozen inputs. The graph-norm time estimate
and characteristic-front regularity are assigned to other reviewers.

**Provisional result.** Conditional on existence of the selected finite
profiles with the original Cauchy jets and their differentiated infinity
expansions, the exact finite residual can be repaired by finitely many
zero-Cauchy terms of radial powers 3, 4, 4+delta, and 5. The necessary
forcing powers are 1, 2, 2+delta, and 3; delta=sqrt(5)-2. The mixed
power-3 correction is resonant and must contain log(z/T). The first
uncancelled boundary exponent is at least 3+delta. This is not yet a
construction of the selected profiles through N=10 or a full-cap claim.

The calculation uses TC1--TC5 of
[the tangential argument](holographic_bulk_tangential_corner_argument_20261026.md),
[the integer repair](holographic_bulk_tangential_corner_domain_review_20261026.md),
[the fractional repair](holographic_bulk_retarded_value_argument_20261026.md),
and the exact force-injection ledger FM12 in
[the multiplier domain review](holographic_bulk_fractional_multiplier_domain_review_20261026.md).

For l=log(z/T), write d_T^*=partial_T-T^-1 partial_l and

```text
J_m=C-m(m-2)I+(2-2m)partial_l-partial_l^2,
K=B_t d_T^*+B_x partial_x,
H=(d_T^*)^2-partial_x^2.
L[z^m P(l,T,x)]=z^(m-2)J_m P+z^(m-1)K P+z^m H P.
```

If the exact truncation forcing is
R=z R_1+z^2 R_2(l)+z^(2+delta)R_delta+z^3 R_3(l)+R_>,
the intended finite recursion is

```text
J_3 P_3=-R_1,
J_4 P_4=-R_2-K P_3,
J_(4+delta) P_(4+delta)=-R_delta,
J_5 P_5=-R_3-K P_4-H P_3.
p=theta(T/z)[z^3 P_3+z^4 P_4+z^(4+delta)P_(4+delta)+z^5 P_5].
```

Here theta=0 for T/z<=2 and theta=1 for T/z>=3. It leaves the
front T=z untouched. The pending sections will make the finite profile
expansion, polynomial inverses, joint small-time bounds, slow traces,
and exact conditional scope explicit. Higher actual source jets are
not assumed to vanish.

## Stopped checkpoint: algebra derived before cutoff

Saved after the deadline on explicit parent instruction; no further physics
was undertaken for this save. This is a partial review, not a finished
profile-existence or propagation proof. The formulas below supersede the
pending-formulas paragraph above.

Put t=log r and I_m=C-m(m-2)I. Conditional on the selected finite
reflecting profiles and their differentiated regular-singular expansions,
write A_n in the tangential block, B_n(t) in the mixed block, and D_n in
the scalar block. With negative-index coefficients zero, the expansion is

```text
f_n=r^(n+1) A_n+r^n B_n(t)+r^(n-delta)D_n
                          +r^(n-1) C_n(t)+O_con(r^(n-1-delta)log^M r),
B_n(t)=b_n t+c_n,
b_n=(-B_x A_(n-1)-(n+1)B_t A_n)/4,
(I_4+6 partial_t-partial_t^2)C_n
 =-B_x B_(n-1)+A_(n-2)-B_t(n B_n+partial_t B_n)-n(n+1)A_n.
```

The constants A_n,c_n,D_n are connection coefficients of the selected
profiles, not freely fitted source data. C_n is affine: if its displayed
right side is S_1 t+S_0, its coefficients are I_4^-1 S_1 and
I_4^-1(S_0-6 I_4^-1 S_1). This includes the inhomogeneous mixed resonance.
It follows by writing the infinity indicial polynomial as
C-(3+n-k)(1+n-k)I. The scalar leading root has no integer resonance.
No numerical connection coefficient or nonvanishing claim is needed.

For the exact TC3 residual, with l=log(z/T), the coefficients to remove are

```text
R_1=T^(N+1) U^(N+1) B_x A_N,
R_2= T^N U^(N+1)[B_x B_N(-l)-A_(N-1)]
                                      -T^(N+1)U^(N+2) A_N,
R_delta=T^(N-delta) U^(N+1) B_x D_N,
R_3=T^(N-1)U^(N+1)[B_x C_N(-l)-B_(N-1)(-l)]
                                      -T^N U^(N+2)B_N(-l).
```

Thus all forcing powers at most 3 are exactly 1,2,2+delta,3, with
possible affine logarithms. The remainder starts at 3+delta, allowing
finite logarithms and the stipulated finite conormal derivatives.
Use the J,K,H recursion already saved above. Its explicit solutions are

```text
P_3=l R_1/4,
P_(4+delta)=R_delta/(2 Delta),   Delta=3+delta,
S_4=R_2+K P_3,                 S_5=R_3+K P_4+H P_3.
For m=4,5, write S_m=S_mL l+S_m0 and set
P_mL=-I_m^-1 S_mL,
P_m0=I_m^-1[(2m-2)P_mL-S_m0],
P_m=P_mL l+P_m0.
```

The mixed indicial factor at 4+delta is -2 Delta; I_4 and I_5 are
invertible in every slot. The power-3 mixed resonance is inverted by
one logarithm. Hence no forcing power through 3 remains where theta=1.
The theta commutator is supported on 1/3<=z/T<=1/2, away from the front.

For m=3,4,5 the derived coefficient scaling is

```text
P_m=sum_(j=0)^(m-3) T^(N+4-m+j) U^(N+1+j) p_mj(l),
P_(4+delta)=T^(N-delta) U^(N+1) times a fixed mixed vector.
```

The p_mj are affine polynomials. Consequently the corrected residual
on the corner region has finitely many terms
T^(N+2+j)U^(N+1+j)G_j(z/T), j<=4, with boundary power at least
3+delta. This agrees with the parent's proposed bound
T^(N-1-sigma) for the exact injection norm, provided the other front
and graph-domain hypotheses are supplied. Since sigma<delta, the
boundary margin is strict. This review does not reprove that graph bound.

The correction has size T^(N+4) on z comparable to T and first
derivatives of size T^(N+3), with additional higher-time-degree terms.
Its base energy norm is O(T^(N+3)); the dimensionless integrals converge
because its smallest radial power is 3, with only logarithms. It is
identically zero near T=0 for each fixed z>0, so adds no Cauchy value,
velocity, or initial connection contact. The cutoff avoids T=z. Its
mixed z^3 log, order-4, order-5 and mixed z^(4+delta) terms introduce
none of the excluded slow traces z^0, z^-1, z^(1-sqrt(5)). This statement
does not assert membership of each correction in the stronger scalar
graph spaces. The original Ward root and contact Z remain in the full sum.

For independent coefficient functions F_n(x,r), replace the hierarchy
by M_(3+n)F_n=-B_x partial_x F_(n-1)+partial_x^2 F_(n-2).
The exact residual is
z^(N+2)(B_x partial_x F_N-partial_x^2 F_(N-1))
-z^(N+3)partial_x^2 F_N. The same coefficient recursion applies with
B_x A_(n-1) replaced by B_x partial_x A_(n-1), and A_(n-2) by
partial_x^2 A_(n-2), and similarly for B coefficients. In the residual
ledger replace U^(N+1)B_x X_N by B_x partial_x X_N,
U^(N+1)X_(N-1) by partial_x^2 X_(N-1), and U^(N+2)X_N by
partial_x^2 X_N. The time powers and indicial inversions do not change.
This permits independent actual initial coefficient families. In
particular the n=2 order-z^4 velocity containing -u_yy/2 is retained;
reflection does not make it vanish. The a,c,gamma, trace and other
source families remain separate.

The same powers give local L6(dV) for the explicit repaired field,
assuming bounded front values and the stated finite spatial coefficient
norms. A correction T^b rho^m log^k rho has volume integral proportional
to integral T^(6b-2)rho^(6m-3)log^(6k)rho dT d rho; here b>=N+4,m>=3.
The profile's worst boundary term is z^2 T^(n+1) times finite logs.
Combining this with a separately proved retarded forcing estimate and
common-kernel uniqueness would yield the selected initial family's
TD8 statement. It is not a full-cap or physical entropy result.

## Receipt, omissions, and stop

Parent FP3--FP4 was read at SHA256
54a2899ffaac5fcc564879a3ae39592e0852e4aa446278dceb6c173b223e16fd.
No boundary-scaling correction was identified. Its later parent-reported
clarifications were received, and the updated file hash was independently
observed as
1b25c24384907e5a5e9699d695e9d9d55e424c9a32b5c3f043cba9256ebaf500.
This records the exact read/observation distinction; the updated version
was not fully reread. Eight exact local algebra checks passed: infinity
indicial identity, mixed support/root, fractional factor, and the two
invertible affine inversions. No ODE fit or source campaign was run.

Remaining gaps in THIS review: a written finite-profile existence and
front-matching proof, a full differentiated remainder proof, independent
verification of the front review, and the complete common-domain passage.
The parent reports a completed front review; it was not read before
stopping and is not certified here. No new derivation or review after
the stop is claimed. The substantive file save missed the requested
13:34 deadline; only its original 49-line partial existed then.

A dedicated 45-second watcher was started as session 82754, duration850.
It was confirmed live and inspected. Direct quota checks included
13:19:41 (42%), 13:22:39 (42%), 13:23:53 (42%), 13:25:33 (41%), and
13:32:26 (40%). Some direct-check/inspection gaps exceeded two minutes;
watcher activity does not cure that missed cadence. Research is stopped
on the parent's deadline instruction. Only this research document was
written; mandatory quota tools also update their normal meter snapshot.
No nested agents or frozen research-file edits were made.
