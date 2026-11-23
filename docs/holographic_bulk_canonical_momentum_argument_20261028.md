# Canonical momentum rows for the fixed harmonic action

2026-10-28. Parent candidate for scoped review. This constructs explicit
quadratic action rows and their contact in the inherited auxiliary
Gaussian. It does not identify a positive physical gravitational cut.
The same EH/GHY, gauge fixing, source half vertex and corner convention
are retained. Use Euclidean coordinates (tau,z,x), g=z^-2 delta.

## CM1. Kinetic matrix and its phase-space completion

Write q_ab=z^2 h_ab in the orthonormal frame, with the six-vector order
(q00,qzz,qxx,sqrt(2)q0z,sqrt(2)q0x,sqrt(2)qzx). The trace vector is
t3=(1,1,1,0,0,0), S3=I-t3 t3^t/2, S3^-1=I-t3 t3^t.
From D_H=4kappa P0^-1 S3^-1, the quadratic configuration action is
I_H=integral h:S3 P0 h/(8kappa). Its time-kinetic part is

    I_kin=(1/2)int d tau dx dz (D_tau q)^t A(D_tau q),
    A=a0 S3,  a0=1/(4kappa z),
    D_tau q=partial_tau q+[omega,q],
    omega_z0=1/z, omega_0z=-1/z.                       (CM1)

All spatial, curvature and inherited boundary terms remain in the rest
of the action. In particular S3 has a negative trace eigenvalue; this is
not a positive metric probability covariance. At a common regulator use
the SAME declared Gaussian integration cycle in both representations:

    I_phase=int [pi^t A^-1 pi/2-i pi^t D_tau q]+I_rest.

Gaussian completion of the square gives conditional mean i A D_tau q
and conditional covariance A delta. Put M=A D_tau. With D the q-q kernel
of this same regulated action, its phase-space blocks are

    G_qq=D, G_piq=i M D, G_qpi=i D M^t,
    G_pipi=A delta-M D M^t.                           (CM2)

Transposes include the flat density pairing d tau dx dz and ordered
slots. The frame conversion and original invariant metric-source measure
are performed once before using these formulas. The delta is the full
spacetime delta in that pairing. Keep it before restricting time arguments
or continuing the contour. It is not an adjustable RT contact or an extra
contribution to be added again to an existing phase-space kernel.

For an oscillator, differentiating C(tau)=exp(-omega|tau|)/(2m omega)
produces partial_tau partial_tau' C=-omega^2 C+delta/m. CM2 cancels
that delta and gives the correct ordered momentum correlation m^2 omega^2 C.
Deleting its explicit m delta gives a different distribution.

## CM2. The ADM row is not the minimal harmonic momentum

Let beta_i=q0i, i=z,x, and tr2 denote spatial trace. At the time-symmetric
slice N=1/z, gamma_ij=z^-2 delta_ij, the geometric Euclidean ADM momentum
conjugate to qij (not to h_ij) is

    P_ADM,ij=a0(aij-delta_ij tr2 a),
    aij=partial_tau qij-partial_i beta_j-partial_j beta_i
                                      +2delta_ij beta_z/z. (CM3)

This follows directly from pi^ij=sqrt(gamma)(K^ij-K gamma^ij)/(2kappa)
and delta h_ij=z^-2 delta qij. Covariant spatial shift derivatives and
the density factor are essential. The background extrinsic curvature
is zero, so no first-order lapse variation multiplies a background K.

Let P select the three orthonormal spatial tensor slots, t2=(1,1,0),
S2=I-t2 t2^t, B=a0 S2 P. Then R=B A^-1=P+t2 e00^t. The remaining
spatial operator L is defined by Lq=B(a-D_tau q), whose matrix components are

    Lzz=2a0(partial_x beta_x-beta_z/z),
    Lxx=2a0 partial_z beta_z,
    Lzx=-a0(partial_z beta_x+partial_x beta_z+beta_x/z).

Thus R pi+i Lq has conditional mean i P_ADM, the Lorentzian ADM
momentum under tau=iT, and explicit momentum contact

    R A R^t=a0 S2.                                   (CM4)

This is an insertion row, NOT a canonical transformation of the whole
unreduced tuple: it has a bracket with q00 through pi00. Gauge fixing,
constraints and the actual action polarization must still be handled.
In particular it cannot replace the full action momentum in a Gaussian
sewing rule merely because its conditional mean is the ADM velocity.

## CM3. Original EH/GHY plus gauge-fixing face momentum

Use coordinate F_a=div(h)_a-partial_a tr(h)/2. In these frame variables,

    F0=(dot q00-dot qzz-dot qxx)/2+partial_z beta_z
                                      +partial_x beta_x-3beta_z/z,
    Fz=dot beta_z+partial_z qzz+partial_x qzx
                    -partial_z tr3(q)/2+(tr3(q)-3qzz)/z,
    Fx=dot beta_x+partial_z qzx+partial_x qxx
                                      -partial_x tr3(q)/2-3qzx/z.

The Euclidean J14 face potential supplies the gauge-fixing part. The
mechanical action momenta in symmetric-matrix notation are exactly

    p_act,00=a0 F0,
    p_act,0i=a0 Fi,
    p_act,ij=P_ADM,ij-a0 delta_ij F0.                 (CM5)

Here pi:q pairs off-diagonal entries twice; the six-vector uses sqrt(2).
These rows include normal variables. They are not ADM momentum alone.
They differ from p_min=Mq by a spatial differential operator Cq.

An explicit face functional producing that difference in the interior is

    B_Sigma[q]=int dx dz a0 {
      q00(partial_z beta_z+partial_x beta_x-beta_z/z)
     +(qzz-qxx)(partial_x beta_x-partial_z beta_z-beta_z/z)
     -2qzx(partial_z beta_x+partial_x beta_z+beta_x/z)}. (CM6)

Direct variation gives delta B_Sigma/delta q=Cq=p_act-p_min, with
off-diagonal factors interpreted as above. For compact spatial tests C
is formally symmetric. Hence pi_act=pi+i Cq is the corresponding complex
phase-space momentum shift, with conditional mean i p_act. This is the
explicit face-polarization conversion for the original smooth-face action,
not a change to the original global configuration covariance.

On a subregion, retain the boundary one-form in the variation:

    b_edge=oint a0 {[(q00-qzz+qxx)n_z-2qzx n_x]delta beta_z
                   +[(q00+qzz-qxx)n_x-2qzx n_z]delta beta_x} ds_flat,
    delta B_Sigma=int Cq:delta q+b_edge.              (CM7)

Normals and line measure here are the coordinate-plane Stokes convention.
Conversion to the physical RT frame must keep both factors. Dropping this
edge would falsely make an interior canonical shift a complete subregion
transformation. The original area/boost joint, ghost momenta and any moving
embedding data remain separate fixed-action entries. CM7 must be reconciled
with the inherited covariant-to-ADM improvements, not added as a new edge
oscillator or a second area/boost term.

## CM4. An explicit action-momentum observation kernel

Set S=M+C. The same Gaussian now gives the original face-action rows

    G_pact,q=i S D, G_q,pact=i D S^t,
    G_pact,pact=A delta-S D S^t.                      (CM8)

In particular the momentum-to-bulk-metric kernel in RS9a has the explicit
row i S_X D(X,Y), with the source and frame density conversion fixed by CM1.
For a cap source with half vertex j/2,

    <pi_act Q>_mean=(i/2)S D j,
    <q Q>_mean=D j/2.                                (CM9)

An insertion with its own momentum dependence uses the FULL blocks CM8,
including A delta. Equations CM8--9 identify the canonical row of this
auxiliary gauge-fixed action; they do not establish its BRST quotient,
the replica-selected physical right observable algebra, conformal cycle,
actual global quantum state or the surface term of the entropy.

The next comparison must keep the same action/domain, induced source,
normal/momentum constraints and CM7 at the artificial cut, then impose
the actual replica transmission and quotient. Compact interior equality
of configuration Hessians alone does not complete that comparison. No
full physical E/L coefficient or missing-matter calculation follows here.

## Inputs and verification scope

Harmonic resolvent R1--4; actual-prepared inverse D7; harmonic join J9--16;
edge phase space E1/E7; right sewing RS9--10a. The original sources are
not replaced. Independent coordinate and matrix checks plus a scoped
action review are required before promoting this candidate.
