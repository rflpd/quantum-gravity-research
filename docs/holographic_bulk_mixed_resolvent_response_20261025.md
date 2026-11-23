# Mixed metric derivative of the assembled resolvent

2026-10-25, interval11. Parent analytic follow-up to OD16--18 of the
[domain review](holographic_bulk_ordered_replica_domain_review_20261025.md).
This is a finite/type-I noncommutative identity and a sufficient limit
criterion, not a proof of the actual gravitational estimate.

Keep the original normalized family rho(h), its original source tangent
X(h), and all endpoint/reference/sewing variations. At fixed v>0 write

```text
R=(rho+v)^-1,  b(v)=Tr X R X R,
a=R^(1/2) X R^(1/2),
y_i=R^(1/2) X_i R^(1/2), z_i=R^(1/2) rho_i R^(1/2),
w=R^(1/2) X_AB R^(1/2), t=R^(1/2) rho_AB R^(1/2).
```

A,B are independent metric derivative directions, with original
vertex slots attached before differentiation. They are not the source
strength lambda or the source-center labels. For Hermitian directions
all six displayed operator types are Hermitian. The exact identities
R_i=-R rho_i R and

```text
R_AB=R rho_A R rho_B R+R rho_B R rho_A R-R rho_AB R
```

give, using cyclicity only,

```text
b_AB(v)=2 Tr[ w a+y_A y_B-y_A{z_B,a}-y_B{z_A,a}
             -t a^2+(z_A z_B+z_B z_A)a^2+z_A a z_B a ].    (MR1)
```

No operator commutativity or derivative of a square root was assumed:
differentiate X R X R first and use R^(1/2) only afterward. The adjacent
and interleaved inverse-density responses are different noncommutative
terms. X_AB and rho_AB retain the original mixed normalization, row,
contact and state responses; they are not set to zero by declaring
the external interaction bookkeepers linear.

Let all norms below be at the same v. Schatten inequalities imply

```text
|b_AB(v)| <= 2 ||w||_HS ||a||_HS+2 ||y_A||_HS ||y_B||_HS
 +4 ||y_A||_HS ||z_B||_op ||a||_HS
 +4 ||y_B||_HS ||z_A||_op ||a||_HS
 +2 ||t||_op ||a||_HS^2
 +6 ||z_A||_op ||z_B||_op ||a||_HS^2 = M_AB(v).           (MR2)
```

The coefficient 6 is 4 from the two adjacent-z terms and 2 from the
interleaved term. This bound is sufficient, not necessary; actual
assembled cancellations could permit a weaker estimate.

To pass to the desired continuum/differentiation/replica limits, one
sufficient hypothesis is pointwise convergence plus a common integrable
majorant of v^r M_AB(v), locally uniform in the differentiation parameters
and common approximation, for 0<=r<=r0<1. Uniform integrability with
appropriate tail control is an alternative. Merely bounded L1 norms,
or a bound only at the reference parameter, is insufficient.

Under those hypotheses the assembled metric coefficient can be carried
through the positive resolvent and replica limit without first exposing
the inadmissible bare midpoint operator. Complex contour coefficients
are obtained by polarization of admissible real directions. This does
not establish boundedness of a selected Wick/graviton topology projection,
the metric-distribution contraction, or a real-fold/preparation split.
Those require their own assembled coefficient and uniform bounds.

The actual task is therefore explicit: derive X_A,X_B,X_AB and
rho_A,rho_B,rho_AB from the original action and preparation, with both
normal rows, fixed reference, conditional precision, gluing and basis
terms, and prove an appropriate version of MR2/OD18. The scalar C2
lambda-family alone is not that metric theorem. No numerical source
campaign or new source was used here.

Independent internal challenge: Kuhn, 2026-10-25 approximately
15:28 UTC, checked MR1 directly from R_AB and trace cyclicity, and
MR2 by Hilbert--Schmidt Holder bounds. The reviewer explicitly required
locally uniform domination or uniform integrability with tail control,
plus convergence; that qualification is included above. The reviewer
did not certify the actual gravitational bounds or channel projection.
This follow-up did not modify the previously frozen domain review.
