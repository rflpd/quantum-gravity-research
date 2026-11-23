# Initial Ward charge and the original Einstein constraints

2026-10-25, interval6. Parent candidate, submitted for an independent
sign/domain challenge. This extracts one concrete consequence of the
[ordered source Ward calculation](holographic_bulk_ordered_source_ward_review_20261025.md).
It is not a full physical-leg construction. The root contribution is
kept separate from lateral, contact, regulator and boundary terms.

## 1. Fix the effective-vertex sign before interpreting its charge

For the original two-angle endpoint product let

```text
q_b(sigma;s)=n^a K_C,12,ab(sigma;s),
K_C,12,ab=i sqrt(2)[S_ab(W_>,+,W_<,+)-S_ab(W_>,-,W_<,-)],
rho=n^b q_b,       j_i=e_i^b q_b.
```

The complete ordered source variation retains the initial matter
functional Gamma_0[v]=-integral_Sigma dSigma v^b q_b. If its metric
vertex is written with the fixed convention

```text
Gamma[h]=-(1/2) integral_C dvol h_ab T_eff^ab,
```

then, after putting all interface and endpoint terms into distributions
or keeping their explicit remainder, integration by parts gives

```text
Gamma[Rv]=integral_C dvol v_b div(T_eff)^b,
div(T_eff)|root=-q delta_Sigma.                          (I1)
```

Here delta_Sigma is normalized by integral dvol delta_Sigma f
=integral_Sigma dSigma f. This assertion is about the root contribution
to a divergence. It is NOT the claim that an isolated globally admissible
symmetric source with only that divergence has been constructed; other
faces and compatibility conditions are still present.

Both scalar endpoints, both imaginary preparation segments, the real
trunk and the interlaced geodesic rows are necessary for (I1). Dropping
any of them is not the same original source. Fixed C0 has zero local
variation. The original endpoint/center measures and minus modular
weight integrate the entire identity; they do not alter its local
relative coefficients.

## 2. The causal vector jump fixes the root's initial jet

Use A=Box_vector-2 and C_A=A_R^-1-A_A^-1. The full harmonic Ward
identity and the response convention R_eff=-C_H T_eff/2 give, for
the matched real causal part,

```text
F R_eff=2kappa C_A div(T_eff),
F_root=-2kappa C_A(q delta_Sigma).                       (I2)
```

The ordered contour has to justify this SAME root combination; a
symbolic i0 replacement of individually displaced products is not
such a justification. Any finite-kernel or source Ward defect is
retained below. The vector kernel's canonical initial data are

```text
C_A|_(Sigma x Sigma)=0,
nabla_n C_A|_(Sigma x Sigma)=-I_vector delta_Sigma.      (I3)
```

The minus is essential: A is the NEGATIVE of the positive Euclidean
rough-vector operator A_v=-Box+2 used in the resolvent review. With
both vector indices lower, metric factors accompany (I3); its printed
identity has one source index raised. Consequently

```text
F_root|_Sigma=0,
nabla_n F_root|_Sigma=+2kappa q.                         (I4)
```

No derivative of q is added in the observation slot. On a projected
finite domain the right side is 2kappa times the projected q, with
the actual jump projector. Equality to the unprojected original q
requires the common regulator limit. The full vector-family review
fixes the normalization; this note does not rerun its free-mode test.

## 3. An initial Einstein-constraint match, not a spacetime equation

The accepted action identity is

```text
E R=E_H R+D F(R),
(D F)_ab=nabla_(a F_b)-g_ab nabla.F/2.
```

If a covector F vanishes on the whole initial slice, its tangential
derivatives vanish there. In a future-normal frame,

```text
nabla_a F_b=-n_a dot F_b,
n^a(D F)_ab=(1/2) dot F_b,
dot F_b=nabla_n F_b.                                   (I5)
```

Thus (I4) gives exactly

```text
n^a(D F_root)_ab=kappa q_b.                             (I6)
```

These are the original density and momentum sources: projecting on
n^b or e_i^b gives kappa rho and kappa j_i. Their Wick expressions
are those already used in the
[ADM constraint review](holographic_bulk_momentum_cut_review_20261025.md).
The coefficient is not fitted to that constraint solution. It follows
from the original half-vertex, the full kernel Ward coefficient, and
the sign of the vector causal jump.

For the actual completed leg, define F_rem=F(R_eff)-F_root and
H_ab=(E_H R_eff)_ab, including any observation contacts. The exact
remaining constraint test is

```text
n^a(E R_eff)_ab-kappa q_b
                  =n^a H_ab+n^a(D F_rem)_ab.             (I7)
```

Therefore an established zero right side would prove the INITIAL
constraints for this leg. The current calculation has not proved
that zero for the original full contour, edges and regulators.
Even such an initial match would not prove E R_eff=kappa K_C at
other times or fix the physical slicing, RT Poisson data, boundary
charges and transverse-traceless homogeneous data.

The distinction is useful: a nonzero normal derivative of F can
carry the required initial constraint source even when F itself
vanishes on the cut. Imposing both F and its derivative to be zero
before doing the source completion would remove this contribution.

## 4. Consequence for the explicit cut-current remainder

The gauge-fixing slice form is

```text
Omega_gf,r(M,R)=(1/(2kappa)) integral_r dSigma n_a
            [F_b(R) bar M^ab-F_b(M) bar R^ab].
```

If the continued complete-cap leg has F(M0)=0, then (I4) implies

```text
Omega_gf,r(M0,R_eff)
 =(1/(2kappa)) integral_r dSigma n_a bar M0^ab F_rem,b.   (I8)
```

This is a statement about the root's contribution to that current,
not a claim that the full gauge flux is zero. Lateral, ordered-contact,
kernel and regulator defects in F_rem still enter. If the cap Ward
identity has a defect, its second term must also remain.

The actual root q in (I7) and the explicit F_rem in (I8) connect the
source and constraint work to the
[original cut assignment](holographic_bulk_original_source_cut_assignment_20261025.md).
Neither equation removes its whole-slice defect, complementary flux,
RT current improvement or action-joint conversion. The remaining
global domain and common source limit must be supplied before any
zero-residual or entropy claim. No new numerical campaign was run.

## 5. Completed challenge: finite jumps and the explicit remainder

The completed [independent internal review, section9](holographic_bulk_ordered_source_ward_review_20261025.md)
accepts I1--I6, the continuum/root-reference I7, and the sign of I8.
It makes the finite-jump qualification of section2 explicit. If the
root uses the ACTUAL finite kernel, define

```text
B_Lambda=C_A,Lambda|_(Sigma x Sigma),
J_Lambda=-nabla_n C_A,Lambda|_(Sigma x Sigma),
T_Sigma[f]_b=(1/2)[n^a gamma_b^c nabla_c f_a
                         -n_b gamma^ac nabla_c f_a].
```

Then F_root|=-2kappa B_Lambda q and its normal derivative is
2kappa J_Lambda q. The exact finite replacement of I7 is

```text
n^a(E R_eff)_ab-kappa q_b
 =n^a H_ab+n^a(D F_rem)_ab
       +kappa(J_Lambda-I)q_b-2kappa T_Sigma[B_Lambda q]_b. (I9)
```

The quadratic original q need not lie in the finite jump projector's
range. I7 is exact only with its declared ideal local root reference,
or when these finite differences are included in F_rem. They must not
be dropped after defining the root with the actual finite kernel.
Likewise I8 retains -2kappa B_Lambda q if that finite root has a
nonzero equal-time value.

The review also gives a weak definition of the remaining source
functional. For a test eta, use v_eta=(C_A,C)^T eta on each matched
contour branch and its kernel Ward defect Delta_H,Lambda. Before
the initial state/edge completion,

```text
<eta,F R_eff>=2kappa[-<q,v_eta|_Sigma>
                   +Gamma_lat[v_eta]+Gamma_reg[v_eta]
                   +Gamma_mismatch[v_eta]]
                        -(1/2)<eta,Delta_H,Lambda T_eff>. (I10)
```

W10 specifies all three lateral integrals; W25 specifies the scalar
basis/projection defect; W21--W28 specify the source-weighted interface
and any path-window defect. Imaginary branches use the corresponding
continued vector kernel. When their common root matches I2, the last
four terms of I10 give F_rem in weak form, with any finite root-reference
difference assigned as just stated. For the physical sewn calculation
include its actual state/trace and gluing variation once. This is not
permission to append a second copy to an already fully sewn precision.

There is no derivative-delta in the telescoped scalar root itself:
its test depends on v at Sigma without derivatives of v. Derivatives
of v in joint, path-window or regulator terms can generate such
contacts in the remainder. Those are retained. This completed review
strengthens the component assignment without establishing the full
constraint, physical cut or source-continuum limit.
