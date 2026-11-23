# Independent Mack normalization and regulated Polyakov limit review

October 1, 2026. Independent analytic review of the parent reconstruction.
External dimension D=3/2 is fixed, the scalar two-point function is one,
and c=3/(2G). This is a controlled tree-level EFT calculation. It does not
establish a finite-G completion, empirical effect, or novelty.

## Decision and scope

GO: the physical-pole, monic-Mack prescription has a conserved d-to-2 limit
as a channelwise inverse Mellin transform for every fixed positive u,v.
The limit is locally uniform on the positive quadrant. It consists of a
fixed-contour inverse plus an explicitly retained m=0 residue. Its finite
three-channel crossing sum is therefore also well defined. Sections 6-8
prove this assertion, rather than only convergence of a meromorphic pole
sum on compact sets.

The exact-d=2 Ward-residue construction in the parent protocol is the same
limit provided it includes that m=0 prescription and the half-cyclic
assembly. An unspecified inverse contour, a pointwise limit of the
unprojected conformal partial wave, or dropping the evanescent trace term
inside the narrowing residue contour is NO-GO.

This review establishes the dimensional-limit component. It does not
independently certify the parent's scalar finite-part projection or its
numerical interval arithmetic. The parent can cite and hash this review
when updating its dimensional-limit status; this reviewer has not modified
the parent script, protocol, report, or baseline action.

## 1. Sources and independent inputs

- Sleight and Taronna, [1912.07998v2](https://arxiv.org/abs/1912.07998v2):
  (1.6), (1.8), (1.14), (1.16), (1.20), Appendix A and Appendix C.
  Local PDF/text are in `data/{raw,derived}/holographic-polyakov-audit-v1`.
- Sleight and Taronna, [1804.09334v2](https://arxiv.org/abs/1804.09334v2):
  (3.8)-(3.10) give the missing monic prefactor and finite Mack sum;
  (3.7), (3.11)-(3.13) explain partial-wave poles and normalization.
  Version v2, dated April 5, 2019, was checked on the arXiv version page.
- The d=2 normalization input is the Ward block
  `G D^2/3 [k(z)+k(zbar)]`, with `k(z)=z^2 2F1(2,2;4;z)`.

The pole construction below does not borrow the old 1404 exchange
amplitude or fit the old K, a1, or invariant. A previous convention search
incidentally displayed old-amplitude expressions; they were not inputs to
the Mack sum, residue normalization, or bounds. Comparison to the parent's
old-amplitude contact difference is explicitly downstream of construction.

The new archive wrapper is `scripts/holographic_mack_sources.py`. It uses
the existing exclusive-create, 8 MiB-capped PDF/text/receipt pattern.
The archived pinned URL is `https://arxiv.org/pdf/1804.09334v2`:

```text
PDF bytes: 3817514
PDF SHA256: 5f900d3f1ff5a8deaa7776d161e7cce93ef8df4292d527414b873bfd1d5bbc35
text SHA256: 862dc0b7b97979283801826be77d9655da4a04feeda854991696d51c7d84bcc1
raw directory: data/raw/holographic-mack-audit-v1
derived directory: data/derived/holographic-mack-audit-v1
```

## 2. Generic spin-two Mack polynomial

Write tau for exchanged twist, t for the direct-channel Mellin variable,
and s for the other Mellin variable. Equal external dimensions cancel from
the Mack polynomial. Let `(x)_n` denote the rising factorial and define

```text
a=tau/2, b=(-d+tau+2)/2,
c_0=1, c_1=-1/d,
n=2-2k, M(r)=n!/(r1! r2! r3! r4!).
```

For k=0,1 and r1+r2+r3+r4=n, the literal finite sum is

```text
P_raw(s,t) = sum_{k,r} c_k ((tau-t)/2)_k ((d-4-t-tau)/2)_k
  * (b)_{k+r1+r2} (b)_{k+r3+r4}
    /[(a)_{k+r1+r3} (a)_{k+r2+r4}]
  * (-1)^(r1+r4) M(r)/2^n
  * ((s+t)/2)_{r1} (-s/2)_{r2} (-s/2)_{r3} ((s+t)/2)_{r4}.
```

There are ten k=0 terms and one k=1 term. The parenthetical factorial
notation in the source is the multinomial coefficient M(r). Exact symbolic
summation gives

```text
[s^2] P_raw = (tau+1)(d-tau-3)(d-tau-2)/[tau^2(tau+2)].
N_2 = 16 (tau/2)_2^2 /[(d-3-tau)_2 (tau+1)_2]
    = tau^2(tau+2)/[(tau+1)(d-tau-3)(d-tau-2)].
P_{tau,2} = N_2 P_raw.
```

The N_2 prefactor is explicitly present in 1804 (3.8) and absent from the
displayed sum in 1912 (A.3). Thus the latter displayed sum, read literally,
does not have its stated unit leading coefficient. The equal-external
Pochhammer ratios in (A.5) need no shadow-twist reinterpretation or shift.
At conservation they vanish before multiplication by the singular N_2;
using that formal zero as a physical residue is incorrect.

For a manageable generic closed formula set

```text
H = 4d(tau+1)(d-tau-3),
A = d^2(tau+1)-d(tau+1)(tau+4)+(tau+2)^2,
B = 2[d^2(tau+1)-d(tau^2+6tau+6)+2(tau+2)^2],
C = -d^2 tau(tau+2)+2d tau(tau+2)(tau+3)
    -tau(tau+2)^2(tau+4).
P_{tau,2}(s,t) = s(s+t)+(A t^2+B t+C)/H.
```

These are rational identities first evaluated at generic parameters and
then continued after cancellation. In particular,

```text
P_{tau,2}(s,tau)=s(s+tau)+tau^2(tau+2)/[4(tau+1)],
P_{d-2,2}(s,t)=s(s+t)+(d-2)t(t+2)/[4(d-1)].
```

Both checks follow from the generic finite sum. The first also gives the
monic continuous Hahn polynomial on the leading pole. Near (d,tau)=(2,0),
the reduced generic expression has no parameter pole: d, tau+1, and
d-tau-3 stay nonzero. Thus the apparent singularity at conservation is
removable, including near d=2. Section 6 uses the conserved path explicitly.

## 3. Residues and literal normalization

For equal external dimension D, write

```text
B_tau=(tau+1)(tau+2) Gamma(tau+4)/[16 Gamma(2+tau/2)^4],
F_CPW(s,t)= B_tau/Gamma(d/2-2-tau)
  * Gamma((tau-t)/2) Gamma((d-4-t-tau)/2)
  /Gamma(D-t/2)^2 * P_{tau,2}(s,t).
```

Use the ordinary complex-variable residue with respect to t. Then

```text
Res_{t=tau+2m} Gamma((tau-t)/2)=-2(-1)^m/m!,
(-1)^m Gamma(A-m)/Gamma(A)=1/(1-A)_m,
1/Gamma(x-m)^2=(1-x)_m^2/Gamma(x)^2.
```

The physical pole residue, prior to a physical OPE multiplier, is

```text
R_m(s)=-2 B_tau/Gamma(D-tau/2)^2
 * (1-D+tau/2)_m^2/[m!(3+tau-d/2)_m]
 * P_{tau,2}(s,tau+2m).
```

This fixes the factor and sign without relying on inconsistent shorthand
residue conventions elsewhere in the sources. In particular, the scalar
exchange example 1912 (3.19) has the corresponding denominator/sign.

For d=2+epsilon, tau=epsilon, put

```text
t_m=epsilon+2m,
c_epsilon=epsilon/[4(1+epsilon)],
B_d=d(d-1) Gamma(d+2)/[16 Gamma(1+d/2)^4],
w_m(d)=(d/2-D)_m^2/[m!(1+d/2)_m],
P_epsilon(s,t)=s(s+t)+c_epsilon t(t+2).
R_m^{(d)}(s)=-2 B_d/Gamma(D-epsilon/2)^2
             * w_m(d) P_epsilon(s,t_m).
```

Let a_d be the physical stress-block coefficient in this monic convention.
Only boundedness and continuity of a_d/G at d=2 are needed below. The d=2
Ward condition fixes a_2/G=4D^2/3=3. One can construct the limit with the
constant continuation a_d/G=3; any actual finite-d Ward normalization with
that limit gives exactly the same result. No derivative of a_d enters the
limit of the complete channel. This is a limit statement, not a claim that
the constant continuation is the physical Ward coefficient at every d.

At d=2 the resulting physical residues are

```text
Q_m(s)/G=A_0 w_m s(s+2m),
A_0=-18/pi=-2D^2/Gamma(D)^2,
w_m=(-1/2)_m^2/[m!(m+1)!].
```

## 4. Mellin dictionary and inversion sign

The reduced correlator convention is

```text
I[M](u,v)=integral ds dt/(4pi i)^2 u^(t/2) v^(-(s+t)/2)
 * Gamma(-s/2)^2 Gamma((s+t)/2)^2 Gamma(D-t/2)^2 M(s,t).
S=t, T=s+2D, U=2D-s-t, S+T+U=4D.
alpha=-s/2, beta=(s+t)/2, gamma=D-t/2,
alpha+beta+gamma=D.
```

The transformed measure is d alpha d beta/(2pi i)^2 with upward contours;
there is no further Jacobian multiplier. The capital U here is a Mellin
variable, while lowercase u is a cross-ratio.

Moving an upward t contour rightwards over a simple pole gives
`I_left=I_right-(1/2) integral ds/(4pi i) Res_t(integrand)`.
The -1/2 and the -2 in the Gamma residue are both essential. The leading
lightcone term of the unit monic block is (1-v)^2/4. Consequently matching
the physical Ward coefficient D^2/3 requires multiplier 4D^2/3 at order G,
not D^2/3. Section 7 proves the full leading-residue formula.

## 5. Projection before the physical-shadow collision

At conserved twist the two CPW pole strings are

```text
physical: t=epsilon+2m,
shadow:   t=-2+2n.
```

They collide when epsilon tends to zero and n=m+1. The CPW prefactor
`1/Gamma(-1-epsilon/2)` is O(epsilon). Away from the colliding poles the
unprojected CPW tends to zero. Its physical and shadow principal parts
cannot be substituted for the physical exchange amplitude after that
limit. The Polyakov prescription takes the physical residues at generic
parameters first, excluding the shadow string; those residues have the
finite limits in section 3. This also avoids assigning the residue of a
merged CPW pole to just one of its two constituents.

## 6. Global fixed-contour dominated convergence

Fix 0<=epsilon<=epsilon_* with epsilon_*=1/4 and D=3/2. Define the direct
symmetrized channel amplitude at order G by

```text
E_epsilon(s,t)=A_epsilon sum_{m>=0} w_m(d)
 * [P_epsilon(s,t_m)+P_epsilon(-s-t,t_m)]/[2(t-t_m)],
A_epsilon=-2(a_d/G) B_d/Gamma(D-epsilon/2)^2.
```

The unsymmetrized direct channel obeys the same bounds. Symmetrization is
needed for the identical-field assembly. On a pole t=t_m the two numerator
polynomials agree, so symmetrization preserves the physical residue.

Take the fixed contour

```text
alpha=1/4+i x, beta=1/4+i y, x,y real,
s=-1/2-2i x, t=1+2i(x+y), gamma=1-i(x+y).
```

Thus Re(t)=1 and Re(s)=-1/2 as requested; Im(s),Im(t) are not constrained
to one frequency. The pole separation is uniform in both frequencies:

```text
|t-t_0| >= 1-epsilon >= 3/4,
|t-t_m| >= 2m+epsilon-1 >= m,  m>=1.
```

In particular a conservative horizontal gap 1/2 is valid. The first
excited pole is 2+epsilon>2 for epsilon>0. Crucially these estimates hold
also when |Im(t)| is large; a condition m>|t| is unnecessary.

Uniform Gamma-ratio asymptotics on the compact epsilon interval give

```text
w_m(d)= Gamma(m-1/2+epsilon/2)^2 Gamma(2+epsilon/2)
       /[Gamma(-1/2+epsilon/2)^2 Gamma(m+1) Gamma(m+2+epsilon/2)]
       <= C m^(-4+epsilon_*/2),  m>=1.
```

All Gamma arguments in the parameter-only prefactor stay away from its
poles. Finitely many m can be absorbed into C. This is the uniform version
of the more precise asymptotic O(m^(-4+epsilon/2)). A_epsilon is uniformly
bounded by its continuity assumption.

Put F=1+|x|+|y|. Since s=-2alpha and -s-t=-2beta, the two numerators obey

```text
|P_epsilon(s,t_m)|+|P_epsilon(-s-t,t_m)|
 <= C [F^2+(m+1)F+epsilon(m+1)^2].
```

Combining with the denominator bounds proves, for all frequencies,

```text
|E_epsilon(s,t)| <= C F^2.
```

For example, the large-m terms are dominated by constant multiples of
`F^2 m^(-5+epsilon_*/2)+F m^(-4+epsilon_*/2)
 +epsilon_* m^(-3+epsilon_*/2)`, all summable. It follows first that the
pole series converges absolutely and its limit can be passed through the
sum pointwise on this contour. In particular its evanescent trace part
vanishes there as O(epsilon), with a frequency-polynomial majorant.

The Mellin weight itself is independent of epsilon on this contour.
Standard fixed-real-part Gamma estimates, also bounded on compact
frequency intervals, give the explicit form of an integrable majorant:

```text
|Gamma(alpha)^2 Gamma(beta)^2 Gamma(gamma)^2|
 <= C (1+|x+y|) exp[-pi(|x|+|y|+|x+y|)].
|u^(alpha+beta) v^(-beta)|=u^(1/2) v^(-1/4),  u,v>0.
|full integrand| <= C u^(1/2) v^(-1/4) F^3
                    exp[-pi(|x|+|y|)].
```

The right-hand side is integrable on R^2, independent of epsilon. Tonelli
applied to the absolute majorants justifies sum/integral interchange;
dominated convergence then proves

```text
J_epsilon(u,v):=I_fixed[E_epsilon](u,v)
lim_{epsilon->0+} J_epsilon(u,v)=I_fixed[E_0](u,v)=J_0(u,v)
```

for every fixed positive u,v, with no small-u restriction. The convergence
is uniform on compact subsets of the positive quadrant: the kernel's
modulus is bounded uniformly there and the amplitude is independent of
u,v. Any fixed number of derivatives in log u and log v merely adds
frequency powers, which remain integrable. Small complex neighborhoods
of positive u,v are likewise controlled by the exponential margin.

This is a full two-frequency inverse-transform result, not merely compact
meromorphic convergence. It does not assert uniformity as u or v approaches
zero or infinity, nor a finite-G error bound.

## 7. The complete shrinking m=0 residue

For epsilon>0 the original direct-channel contour can be taken with
Re(t)=epsilon/2 and Re(s)=-epsilon/4. Move t to Re(t)=1, crossing only
t=epsilon, then move s within the Gamma strip to Re(s)=-1/2. No Gamma
poles are crossed: initially -Re(t)<Re(s)<0, and during the second move
-1<Re(s)<0. The contour deformation is justified by the same exponential
Gamma decay for each fixed epsilon>0. Bounds on the narrowing original
contour need not be uniform in epsilon.

The resulting physical channel is

```text
F_epsilon(u,v)=J_epsilon(u,v)+H_epsilon(u,v),
H_epsilon= (a_d/G) B_d u^(epsilon/2)
 * integral ds/(4pi i) Gamma(-s/2)^2 Gamma((s+epsilon)/2)^2
   v^(-(s+epsilon)/2) P_epsilon(s,epsilon).
```

The external Gamma factors cancel against those in the pole residue.
The residue contour is -epsilon<Re(s)<0. Here the two terms of P must be
combined before taking the limit.

For a direct derivation put h=epsilon/2, a=-s/2, b=h-a. The pole polynomial
is `4a^2-4ha+h^2(2h+2)/(2h+1)`. Barnes' first lemma gives

```text
integral da/(2pi i) Gamma(a)^2 Gamma(h-a)^2 (h-a)_n
 = Gamma(h+n)^2 Gamma(h)^2/Gamma(2h+n).
```

Expand `v^(-b)=(1-(1-v))^(-b)` around v=1, apply this identity to the
quadratic polynomial, and cancel the n=0,1 coefficients. For n>=2 the
coefficient, including B_d, is

```text
(1/4) (h+2)_{n-2}^2/[(2h+4)_{n-2}(n-2)!].
```

Consequently the exact complete residue is

```text
H_epsilon(u,v)=(a_d/G)/4 * u^(epsilon/2)(1-v)^2
 * 2F1(2+epsilon/2,2+epsilon/2;4+epsilon;1-v).
```

The derivation initially holds near v=1. Euler's integral extends the
identity to all v>0: its denominator `1-(1-v)y` is bounded below by
min(1,v)>0 on 0<=y<=1. For h near zero, the numerator endpoint powers in
this hypergeometric integral are near y(1-y); an epsilon-independent
integrable bound follows. This also proves local uniform convergence in
positive u,v. Therefore

```text
lim H_epsilon(u,v)=H_0(v)=D^2/3 (1-v)^2 2F1(2,2;4;1-v)
                             =D^2/3 k(1-v).
lim F_epsilon(u,v)=J_0(u,v)+H_0(v),  for every fixed u,v>0.
```

This is the promised full channelwise regulated inverse limit. Both the
fixed-contour integral and the complete residue have been controlled.

The evanescent term is not separately negligible on the residue contour.
For unit multiplier, its exact contribution is

```text
u^(epsilon/2) * 4(epsilon+1)(epsilon+3)/[epsilon(epsilon+2)]
 * 2F1(epsilon/2,epsilon/2;epsilon;1-v)
 =6/epsilon+5+3log(u)-(3/2)log(v)+O(epsilon).
```

The prefactor follows by reducing
`B_d * epsilon^2(epsilon+2)/[4(epsilon+1)]
 * Gamma(epsilon/2)^4/Gamma(epsilon)`.
The first hypergeometric correction is `-(epsilon/4)log(v)`.
The other Mack term cancels the divergence and combines with these finite
nonconstant pieces to give H_0. Thus there are finite nonconstant pieces
in a split singular calculation, but no additional free nonconstant term
in the limit of the complete amplitude plus its prescribed residue.

## 8. Three-channel assembly and contact freedom

The full identical-field prescription is half the three cyclic blocks.
Equivalently it is the sum of the three symmetrized direct channels used
above. At epsilon=0, in capital Mellin variables,

```text
M_P/G=(A_0/2) sum_m w_m sum_cyclic
 [P_m(T-3)+P_m(U-3)]/(S-2m),
P_m(x)=x(x+2m), S+T+U=6.
```

At generic epsilon the same statement uses P_epsilon and t_m. The precise
on-shell/off-shell algebra is

```text
[P_epsilon(s,t_m)+P_epsilon(-s-t,t_m)]/2
 =P_epsilon(s,t)+(t-t_m)[t/2-c_epsilon(t+t_m+2)].
```

Since both sum w_m and sum t_m w_m converge uniformly near epsilon=0,
the extra trace-dependent polynomial in this identity vanishes in the
limit. In the full channel sum every linear polynomial in the chosen
channel variable reduces using S+T+U=6 to a constant.

In position space the three-channel expression can be defined directly as

```text
F_epsilon(u,v)
 +u^D F_epsilon(1/u,v/u)
 +(u/v)^D F_epsilon(v,u).
```

All transformed arguments are positive when u,v are positive. Sections
6-7 therefore permit the limit through this finite crossing sum. This
definition carries the necessary crossed residues automatically. There
is no common original straight contour placing all three leading physical
poles to its right: S+T+U=6 forbids Re(S),Re(T),Re(U)<epsilon near zero.
Do not replace the channelwise prescription by such a contour.

The limiting algebra gives

```text
[P_m(T-3)+P_m(U-3)]/2
 =-(T-3)(U-3)+S(S-2m)/2,
W=sum_m w_m=2F1(-1/2,-1/2;2;1)=32/(9pi),
sum_m m w_m=4/(9pi),
M_P/G=(18/pi) sum_m w_m sum_cyclic (T-3)(U-3)/(S-2m)
      -192/pi^2.
```

The last constant is fixed by this rewriting of the cyclic prescription.
It is not a constant chosen to match a scalar observable. The parent's
downstream difference 24/pi^2 from its old minimal amplitude is compatible
with this result, conditional on its separate old-amplitude formula.

Within the stated exchange/contact degree bound ell-1=1, a fully symmetric
polynomial is a+b(S+T+U), hence constant at fixed D. Even regulator-dependent
coefficients cannot create a nonconstant symmetric degree-one limit.
The uniformly convergent pole sum rules out an extra finite nonconstant
term from its evanescent trace tail. Neither fact excludes higher-derivative
contacts outside the specified degree class, or identifies the Polyakov
Regge prescription with a canonical minimal action.

## 9. Parent code review and acceptance boundary

Inspected `scripts/holographic_polyakov_reconstruction.py` and
`docs/holographic_polyakov_protocol_20261001.md` as they stood during this
review. No error was found in the weight recurrence, half-cyclic assembly,
finite-sum on-shell/off-shell identity, or retained weight-sum tail.
The source-normalization omission and shrinking-contour danger above are
the material analytic findings; both are resolved by the explicit proof.

One low-impact API defect was reproduced and subsequently fixed by the
parent: `reduced_amplitude`, unlike `cyclic_amplitude`, did not reject
nonfinite Mellin variables. At the time
of review it returned `(nan+nanj)` for S=nan,T=1, whereas the cyclic helper
raised `ValueError('Finite Mellin variables required')`. This does not
affect the finite, nonreal points used by build(). The parent added both
nonfinite-input and explicit pole validation to the reduced helper. The
updated negative cases passed on final review. These parent-owned files
were not edited by this reviewer.

The dimensional-limit flag may be upgraded on the strength of sections
2-8, but the report should include the hash of this proof and the new
1804 source receipt. Merely flipping the boolean would lose the evidence
connecting a fixed-d=2 numerical script to the regulated construction.
The present proof does not justify upgrading numerical-rounding, finite-G,
independent-integration-algorithm, minimal-action, or community-novelty flags.

The parent's K_P, a_P and invariant expressions are outside this review's
independent scalar-projection task. Hard-coded values in algebra() are not
themselves a derivation of those projections. The retained challenge is to
check the finite scalar residue and derivative terms from the completed
inverse, with its stress subtraction, against the parent's separate proof.

### Updated parent regulator implementation

The parent subsequently added `mack_check`, `regulated_pinch`, and
`regulated_cyclic`, plus focused reconstruction tests. This reviewer read
the updated implementations. The raw finite-composition sum and its monic
normalization agree with section 2. In `regulated_cyclic`, H=d/2 and the
weight recurrence

```text
w_m/w_{m-1}=(H-D+m-1)^2/[m(H+m)]
```

agree with section 3. The polynomial uses t_m=epsilon+2m, retains its
trace term, and has the correct half-cyclic coefficient and Gamma factors.
The function's `tau` local variable denotes this pole location, rather
than just the exchanged twist; this is harmless but worth distinguishing.

`regulated_pinch` uses h=epsilon/2. With
`f(v)=2F1(h,h;2h;1-v)`, its differential Barnes numerator is

```text
4v^2 f''(v)+4(1+h)v f'(v)+2h^2(h+1)/(2h+1) f(v).
```

This follows from the polynomial in section 7 and b=-v*d/dv. The coded
hypergeometric first and second derivatives are correct. The omitted-trace
negative control changes this complete numerator and therefore must fail;
it is not an alternative conserved limit.

Both functions use the constant regulator continuation a_d/G=4D^2/3=3.
This is valid for the limit proved here. It must not be described as the
physical finite-d Ward coefficient or a finite-d Einstein amplitude.
For any other bounded continuous normalization with the same endpoint,
the complete inverse changes by a scalar factor tending to one. Sections
6-7 prove that the complete inverse stays finite, so there is no residual
normalization-derivative term. Performing that argument on either singular
piece of the split pinch instead would be invalid.

No blocking regulator-code defect was found. The reduced-helper API finding
was resolved before finalization. The implementation's shrinking-pinch
tests include epsilon=0.4, beyond the epsilon<=1/4 interval chosen for the
uniform estimate; this is not a problem, since the exact residue identity
holds there and the dimensional-limit proof needs only a neighborhood of
zero. Finite-count convergence checks support the implementation but do
not replace the infinite-sum and full-frequency proof in section 6.

On final inspection, `projection_algebra` explicitly assembles K and a
from its computed direct A and A', the crossed beta-integral formulas,
and b_polyakov rather than only returning hard-coded totals. The contact
normalization and algebraic assembly are consistent with section 8. The
revised direct-projection/contact-ratio test and expanded invalid-domain
test both passed (two targeted reruns, 0.387 seconds). This closes the API
finding and the implementation-assembly concern; the independent analytic
crossed-residue review remains the other reviewer's responsibility.

## 10. Verification and reproduction

The review used in-memory exact SymPy calculations of all eleven generic
Mack terms, the monic coefficient, conserved and leading-pole reductions,
Barnes moments, and cyclic polynomial identities. It used no code edits in
the parent modules and no low-spin coefficient fit. The global dominated
convergence and complete-residue arguments above are analytic proofs;
floating quadrature is not their justification. A separate exact check
reconstructed the generic polynomial coefficients A,B,C from the eleven
terms, and verified the Barnes-series coefficients n=0 through n=6.

All 11 parent reconstruction tests that do not require a frozen report
passed in this review (1.489 seconds). The report-replay/perturbation test
was deliberately excluded because report freezing belongs to the parent
and had not been authorized as part of this review. The test run covered
the new regulated cyclic limit, complete pinch, missing-trace negative
control, generic Mack normalization, and existing projection checks.
Passing those projection checks is not an independent derivation of the
crossed scalar finite coefficient. The parent's retained earlier failure
was a structural SymPy comparison of `5-log(256)` with `5-8log(2)`; the
updated simplify-of-difference assertion correctly tests their equality.

A subsequent read-only call to the updated parent's build() also passed,
including all nine pinch rows and three regulated-amplitude rows. It wrote
no report. Its dimensional-limit flag remained False pending the parent's
integration of this proof and its hash.

The parent subsequently enabled the flag while arranging report hashes
for the argument and both reviews. Sections 2-8 qualify that upgrade for
the full channelwise tree-level inverse limit, with the scope stated here.
The report itself was not generated or replayed by this reviewer.

```sh
python3 -B scripts/holographic_mack_sources.py --fetch
python3 -B scripts/holographic_mack_sources.py
```

The fetch completed with exclusive creation, and subsequent receipt replay
checks PDF size, PDF SHA256 and extracted-text SHA256. The archive helper's
configuration is restored after each wrapper call. No external messages,
submissions, spending, or baseline changes were made. This workspace has
no .git repository at its root, so git status was unavailable; ownership
was maintained by creating only this review, the new archive wrapper, and
its dedicated source artifacts.

A documentation-only apply_patch attempt during the verification addendum
failed its expected-context check and changed no file. The corrected patch
was then applied. This did not affect the analytic checks or source archive.

Final handoff: all reviewer command sessions are terminal. This review and
the Mack-source wrapper are finalized for report hashing. No further edits
to these files will be made after the parent's report freeze in this task.
