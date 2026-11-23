# Ordered component derivative and physical-kernel comparison

2026-10-28. This extends checkpoint454. The previous turn was progress:
it froze the local replica cap and direct-mean derivative. This turn adds
moving-source transport, the minimal-action derivative, normalized mean
exchange and a compact constraint diagnostic. Full goal ACTIVE/incomplete.
No physical entropy coefficient, novelty or unification is claimed.

## Controlled auxiliary component

The new source review proves, for the actual normalized optical map chi_n,

    Q_n(chi_n q)=Q0(q) sqrt[N(v)/N(v_n)]/J_opt,n,
    dot Q=-div_omega(V Q0)+(1/2)coth(v)V^v Q0.

The original source has ordinary optical H2 regularity, including its
angular variable, because its radial weight has two bounded weak
derivatives. Parameter-dependent composition is strong C1 from H2 to H1.
Thus Q_n is strongly C1 in X_s=L2_alpha H_D^s for each s<1/2. The
nonzero bottom trace forbids silently strengthening that threshold. The
source remains away from the angular seam; the escaping exterior
Poincare y=0 intersection is near angle pi, not at the modular seam.

The original assembled minimal-action form is bounded trilinearly in
metric/source/source slots, with metric norm M_(1/s)+N_tail. The completed
cap secants converge in that norm as well as N_EP. Consequently

    A_min(n)=int dJ(c) B_(H_b,n)(Q_c,n,Q_c,n),
    dot A_min=int dJ(c) [B_(dot H_b)(Q_c,Q_c)
                     +B_(H_b)(dot Q_c,Q_c)
                     +B_(H_b)(Q_c,dot Q_c)].

Add the separately tagged direct-row variation from checkpoint454 once:

    dot A_row=(dot M_c)[H_b]+M_c[dot H_b].

This differentiates the SUM OF THESE SPECIFIED COMPONENTS in the same
admitted auxiliary reference. It does not identify a real trunk with an
internal preparation term, alter the scalar contractions or original
center measure, or construct the physical constrained state. The two
ordered angular triangles are fixed in the transported description.
Differentiating an isolated thermal multiplier at coincident angles would
require unavailable regularity; the assembled bilinear form avoids that
unjustified operation. Its existing contacts and both Wick assignments stay.

## Normalization and two explicit qualifications

At a faithful finite labelled Gaussian contour, the connected two-source
coefficient decomposes into E_g[C_bc(h)^2]+Cov_g(m_b(h),m_c(h)), where
m_b=(C_bb(h)-C0_bb)/sqrt(2). The scalar determinant stays in E_g.
The order-G mean covariance is m_b1 D_W m_c1, even when m_b0(n) is
nonzero. Scalar second metric derivatives, measure tilt and tadpoles
cancel from this mean covariance after normalized subtraction. They
remain in the crossed/line part; the full missing-matter term is not zero.
The half vertices give the ordered unmodularized coefficient
<K_b,D_W K_c>/4, with K=-T including preparation exactly once per source.

The frozen parent requires these explicit qualifications from its review:

1. In crossed/line terms at finite n, use C_base,bc(n)=C_bc(n,h=0),
   not the frozen normal-ordering reference C0_bc. The parent's C0 in
   that sentence denotes only the n=1 base. Its replica derivative must
   differentiate C_base where appropriate.
2. Ordered kernel slots cannot be exchanged using Euclidean reciprocity.
   For <K_b,D_W K_c>, the field paired with K_c is explicitly
   H_b(Y)=int K_b(X)D_W(X,Y)/2, or D_W^t K_b/2 in column notation.
   The parent's shorthand D_W K_b is valid only with this inherited
   slot convention. No transpose is a new metric-order reversal.

The three-term derivative includes both source variations AND dot D_W.
A constant transported auxiliary inverse does not set the physical
constrained covariance derivative to zero. OA2--3 are finite algebra;
they do not independently prove a continuum topology projection.

## A concrete constraint test and the remaining physical assertion

For compact smooth f on H3 define

    J[f]=Hess f-g Box f+2gf,  div J=0,
    tr J=2(-Box+3)f,       E(gf)=-J[f]/2,
    (D_H/2)J[f]=-2kappa(gf-Hess G4 f).

The harmonic correction is a proper gauge change; the sourced response
itself is not pure gauge. For compact conserved T the exact saturation is

    <J[f],D_H T/2>=-2kappa<f,tr T>,
    <J[f],D_H J[g]>=-8kappa<f,(-Box+3)g>.

Its unreflected quadratic form is negative for positive kappa, but it
vanishes for disjoint supports. In particular the reflected-bank pairing
is null. This sector therefore supplies no negative-norm physical-state
counterexample. Its gauge-invariant observable is an equation-of-motion
observable: <J[f],h>=-2<f,tr(Eh)>. It vanishes on free Einstein fields
but retains the matter constraint and time-ordering contacts when sourced.
This diagnostic does not replace the actual noncompact preparation.

The review also gives the exact full auxiliary saturation target:

    <J_E,D_H J_L>=4kappa<J_E,U_TT J_L>
      -2kappa<Theta J_E,G3 Theta J_L>
      +8kappa<div J_E,A_v^-2 div J_L>,
    Theta J=tr J-G4 Hess^dagger J.

Windowing a conserved source produces div(wJ)=(dw).J; bank/root/endpoint
terms cannot be dropped. The actual homogeneous harmonic cap also has
the previously proved nonzero constraint root. Only the completed sourced
field cancels it; a charged free-mode sum alone is insufficient.

NEXT: derive the action-selected canonical constraint/gauge/edge reduction
for the SAME observables and global vacuum at one common regulator,
including both configuration and momentum observation rows. Compare its
source-saturated Schur expression with the displayed full covariant target,
retaining induced sources and instantaneous/contact blocks. A singular
lapse block requires constrained reduction, not an invented inverse.
If it gives the same harmonic Schwinger--Dyson equation in the complete-H3
domain, auxiliary uniqueness identifies the Euclidean response. That
observable/action/domain assertion must be proved, then continued with
the original ordering and surface current. No adjustable edge covariance
or vacuum bisolution is licensed by the remaining gap.

Keep the state dictionary, actual published source, surface identity,
counterterms and independently challenged missing-matter feasibility in
the full objective. This checkpoint does not justify a fitted residual or
substitution of the affine mixture for the pure double-trace preparation.

## Evidence, scopes and resource checkpoint

- Parent argument, OA1--4:
  `e52f93bb8fc0e927e3f5037080fc58affd8856787314d7b37d060996a77e26af`.
- Source review, MS1--7:
  `9f191882d76260578d8068534d63c30e6331a6992cd7bced24a3d303493f3cbd`.
  Proves source transport, accepts OA1 and the composed derivative in
  their admitted auxiliary domains; does not audit OA2--3 or physical cut.
- Physical-cut review, PC1--5:
  `7ca90aded5ac20b3dd24c9a366bf7928ab857461f64857fa2ae4d2ed322e02e6`.
  Derives the constraint diagnostic and canonical comparison target;
  accepts OA2--3 with the two qualifications above; does not audit OA1.
- Ten finite Gaussian controls and seven coordinate controls pass. The
  latter derive curvature variation from connection variation and test
  every tensor component. Neither set verifies inverse domains,
  reflection positivity of the whole theory, or physical entropy.

These are complementary internal reviews, not external peer review. The
integrity audit preserves the evidence; hashes do not prove physics.
The whole original goal remains active and incomplete.

Fresh live allowance was45% at21:22:09UTC and42% at21:34:20UTC. The user
requires30% weekly reserve; stop physics at35% or unknown, including agents.
All parent direct-check intervals during this batch were below120seconds.
Reviewer maxima were108 and approximately95seconds. Both agents are closed,
all calculations terminal, and all monitors stopped. Parent watcher73533
was inspected through21:33:04 and intentionally stopped then (exit130).
Fresh guard before resuming; do not use this historical meter as permission.
