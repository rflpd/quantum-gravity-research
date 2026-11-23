# UNREVIEWED continuation: raw weighted optical density regularity

2026-10-28. Parent candidate for the next independent challenge. The window,
conditional density theorem and source-supported chart extension have scoped
reviews. This file is NOT an accepted completion of DT5. Do not infer a full
moving mean row, physical cut or entropy from this candidate.

The remaining DT4 input is base C1 regularity and a continuous strong secant
of K_raw,n=v D_raw,n in the FIXED n=1 source optical chart before Q_n is
applied. Use the404-checkpoint coefficients Czz_n,Czi_n and define the exact
reference preparation tensor P_eff,n,zz=-2Czz_n/z,
P_eff,n,zi=-Czi_n/z, P_eff,n,ij=0. This is a representation of the SAME
coordinate functional, not a new n-metric stress tensor.

## Proposed base-C1 proof

At n=1, put B0=Czz/z and Bi=Czi/z^2. MM8 gives

```text
B0=.5 int_z^R r Ar(r)dr+.5 partial_i int_z^R u Ti(u)du,
Bi=Ti(z), Ti(z)=int_z^R Ai(r)dr,
partial_z B0=-(z/2)[Ar(z)+partial_i Ti(z)],
partial_z Bi=-Ai(z).
```

The original leg q=C G_D F obeys q=O(z), q_z=O(1), and all required
horizontal derivatives of q/z are bounded: move those derivatives onto
the ORIGINAL horizontally smooth Gaussian F and use the integrable first
normal derivative of G_D. A first horizontal derivative of B0 needs
q_ijk/z and q_zi; the same kernel argument supplies them without a third
radial derivative of tau. Thus B0,Bi and their first derivatives should
have a common Gaussian envelope, with partial_z B0=O(z E) and
partial_z Bi=O(z E). P_eff,zi=-z Bi itself has an O(E) radial derivative.

At R all tails vanish to sufficient order because tau(R)=tau'(R)=0.
At R/2 tau and tau' are continuous; the displayed tail derivatives do
not generate a delta. At the lateral cap edges the original smooth cap
is flat. The base tensor should therefore have a C1 zero extension across
the exterior source-support boundaries, while keeping its actual bottom
trace. Check these statements against the exact tensor/frame conversion.

Let O_E be the orthogonal rotation from Poincare to Euclidean optical
orthonormal frames at n=1, and Pgeom=(a^2-x^2-y^2-z^2)^2+4a^2y^2.
The raw scalar-closed row density has the exact proposed relation

```text
K_raw,1=-(1/2) v N^3 P_hat,E
 =-(1/2)[v/sinh(v)] [Pgeom/(4a^2)]
                                  O_E P_eff,1 O_E^T.       (DR1)
```

Here the coordinate P_eff is multiplied by z^2 to become a Poincare-frame
tensor. The cancellation uses z=a sinh(v)/D and N=csch(v). This prevents
a spurious v^-1 singularity in K. Frame components can be computed from
(D/a)partial_theta p, (D/a)partial_v p and
(D/(a cosh(v)))partial_u p. Their derivatives should have only rational
coordinate-infinity losses, with no uncancelled boundary v pole away
from the infinity point. This must be explicitly checked, not inferred
from boundedness of the frame itself.

Near (v,u,theta)=(0,0,pi), the original bounded-z source is a parabolic
cusp in an inverted half-space chart. The density and its derivatives
carry a Gaussian in |X|, so finite polynomial inverse-chart losses should
give a C1 extension by zero at that point. Check the source cusp boundary,
the radial-tail zero extension, and ALL first frame/Jacobian derivatives;
do not replace them by the phrase "the Gaussian is flat" alone.

## Proposed directional secant and final assembly

The404-checkpoint provides Gaussian-weighted uniform secants of B0_n and
Bi_n, with continuous limiting derivative built from qdot's two horizontal
derivatives and first radial derivative. DR1 uses a FIXED reference chart
and frame. Its polynomial factors should therefore convert that result
to a uniform K_raw secant; the same infinity/cusp analysis should make
dot K_raw continuous. It need not make K_raw,n globally C1 in n away from1.

If these inputs pass, compose them with NC6--9's source-supported optical
chart extension and the accepted conditional DT4 theorem. Then the full
transported direct-mean density, including its angle/frame/geometric
placement, would have the cap pairing derivative in DT5. Preserve both
metric indices, the relative-cut lift, original word, fixed C0 and trace
centering. This still assumes the admitted transported reference kernel;
it does not construct the missing physical gravitational cut or complete
the state/action/surface/counterterm ledger.
