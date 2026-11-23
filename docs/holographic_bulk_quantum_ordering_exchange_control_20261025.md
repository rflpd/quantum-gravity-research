# Quantum metric ordering can change the selected exchange channel

2026-10-25, interval11. Parent analytic control for independent challenge.
This tests a proposed shortcut in the ordered-replica calculation. It
is not a replacement for the original minimally coupled AdS3 scalar,
a fit, a source campaign, or a computed value of its integrated E/L term.

## 1. The shortcut being tested

At a fixed commuting background a Gaussian four-field word is a sum
of three Wick pairings. Swapping endpoints belonging to different
original source pairs can appear to change only crossed pairings.
It is tempting to conclude that the source-pair exchange diagram
remains unchanged, so the interlacing corrections in the original
replica word could be ignored for the selected graviton contribution.

This inference loses the quantum metric commutator. With a first
metric response of a scalar insertion written as

```text
delta Phi_i=integral h_A F_i^A,
```

where F is linear in the free scalar and includes its interaction and
direct source-row responses in their actual positions, the exact
uncoupled operator identity is

```text
[h_A F_i^A,h_B F_j^B]
 =[h_A,h_B]F_i^A F_j^B+h_B h_A[F_i^A,F_j^B].             (Q1)
```

The first term is absent if h is treated as a shared classical history.
Its same-pair Wick projection with the two unswapped scalar partners
can contribute to the original s-channel. A single swapped endpoint
requires its partial rows, not a presumed full K_E vertex. All actual
normal/geodesic paths, ordering contacts, half-vertices and E/fold
labels must still be carried through the calculation.

## 2. A finite-mode control which isolates that term

Use two independent canonical scalar modes (q_a,p_a),(q_b,p_b) and
one metric oscillator (h,p_h), with [q_j,p_k]=i delta_jk and [h,p_h]=i.
The perturbative interaction is

```text
H0=(p_a^2+omega_a^2 q_a^2+p_b^2+omega_b^2 q_b^2
                         +p_h^2+Omega^2 h^2)/2,
V=(g/2)h(q_a^2+q_b^2).                                  (Q2)
```

This is a finite-mode perturbative diagnostic, with expectations in
the uncoupled vacuum. Only its finite-order Dyson coefficients are
used; no interacting ground-state or stability theorem for this
cubic Hamiltonian is asserted. Two normal modes are not a second
scalar flavor in the target research. Its simplified vertex is not
claimed to be the original AdS3 overlap matrix.

There is no free a/b cross covariance and no h q_a q_b vertex.
Consequently the connected one-metric exchange with external pairs
(a,a) and (b,b) has only that same-pair channel. A correction in this
control cannot be explained as a crossed-channel contribution.

For a complex oriented evolution parameter z, the first-order field
response is exactly

```text
delta q_a(z)=-g integral_0^z du S_a(z-u)h0(u)q_a0(u),
S_a(s)=sin(omega_a s)/omega_a,                            (Q3)
```

and similarly for b. These are finite-mode entire functions and
oriented integrals; no field-theory KMS-domain conclusion follows.
Free metric evolution gives

```text
[h0(u),h0(v)]=-i sin[Omega(u-v)]/Omega.
```

Because the free scalar modes commute, Q1 reduces to

```text
[delta q_a(z1),delta q_b(z2)]
 =g^2 integral_0^z1 du integral_0^z2 dv
     S_a(z1-u)S_b(z2-v)[h0(u),h0(v)]q_a0(u)q_b0(v).
                                                               (Q4)
```

There is precisely ONE interaction on each scalar leg. Take z1=-i tau
on an imaginary preparation leg and z2=t on a real leg. Q4 is then
an explicit mixed E/L exchange term in this control, not a sum of
two same-leg interactions being relabelled by their final locations.

## 3. Exact coefficient and its nonzero leading term

Define the entire forced-oscillator function, with its removable
resonant limits understood,

```text
F_omega(z;k)=integral_0^z du S_omega(z-u)exp(-i k u)
 =[exp(-i k z)-cos(omega z)+(i k/omega)sin(omega z)]
                                               /(omega^2-k^2).
                                                               (Q5)
```

It obeys F''+omega^2 F=exp(-ikz), F(0)=F'(0)=0. Taking the vacuum
expectation of Q4 with spectator q_a(0)q_b(0) gives

```text
M(z1,z2)=-(g^2/(8 Omega omega_a omega_b)) {
 F_a(z1;omega_a-Omega) F_b(z2;omega_b+Omega)
 -F_a(z1;omega_a+Omega) F_b(z2;omega_b-Omega) }.
                                                               (Q6)
```

The coefficient follows from the two free scalar contractions
exp(-i omega_a u)/(2omega_a), exp(-i omega_b v)/(2omega_b)
and the metric commutator. It has not been calibrated to a target.
Its first nonzero total-degree term is

```text
[delta q_a(z1),delta q_b(z2)]
 =-i g^2(z1^3 z2^2-z1^2 z2^3)q_a q_b/12+degree>=6,
M(-i tau,t)=g^2(tau^3 t^2-i tau^2 t^3)/(48 omega_a omega_b)
                                                    +degree>=6.
                                                               (Q7)
```

Thus the mixed exchange changes under this operator swap even though
the free scalar cross contractions vanish. Its complex value is an
ordered analytic correlator, not a probability or an entropy.

An independent equal-time commutator check follows from the exact
Heisenberg equations q_a''=-omega_a^2 q_a-g h q_a and
h''=-Omega^2 h-g(q_a^2+q_b^2)/2. On their canonical polynomial core,

```text
[q_a^(n)(0),q_b(0)]=0, n=0,...,4,
[q_a^(5)(0),q_b(0)]=-i g^2 q_a q_b,
[q_a''(0),q_b'''(0)]=+i g^2 q_a q_b,
[q_a'''(0),q_b''(0)]=-i g^2 q_a q_b.                    (Q8)
```

The last two identities give precisely the (2,3) and (3,2) mixed
coefficients of Q7. The other second-order same-leg responses have
their own placements and cannot be silently added to this mixed
coefficient. This is a falsification of the GENERAL shortcut, not a
claim that the target source's fully assembled correction is nonzero.

## 4. Consequence for the original research

The [new channel review](holographic_bulk_ordering_channel_correction_review_20261025.md)
must carry Q1's quantum metric term with the original endpoint rows,
source-pair labels and the real/imaginary branch attachments. The
finite-mode control cannot supply their actual spacetime values or
continuum limit. In particular the original right algebra, constrained
metric kernel and surface ledger are not replaced by this oscillator.

The admissible conclusion is narrower and useful: fixed-classical-
background Wick reordering alone is insufficient to prove that the
original ordering correction is outside the selected s-channel or
outside a mixed E/L placement. The needed operator and contour
derivatives must be computed rather than discarded on that argument.

Status: parent analytic candidate, pending independent coefficient
challenge and reproducible exact canonical checks.
