# Full constrained radial modes for the actual cap preparation

## Scope and source

The existing radial Einstein construction extends to the actual
cap-filtered boundary legs when the full tensor and generalized spectral
weight are retained. This supplies a finite-wall constrained mode solver,
not the physical gravitational inverse or its global inverse transform.
It treats the FULL canonical stress. Do not add the earlier particular
scalar response to its output; that would double-count the trace sector.

Use Fourier transform fhat(k)=integral exp(-ik.X)f(X)d^2X. For each
boundary center b, f_b is the cap-filtered Gaussian and the scalar leg is

```text
L_b(z,X)=sqrt(2*pi*z) integral d^2k/(2*pi)^2
                         exp(ik.X-|k|z)*fhat_b(k).
W(P,u)=integral_caps J(b)*fhat_b(k)*fhat_b(-l) db
k=u+P/2, l=u-P/2.
```

The source integral and both reflected caps are already in W. Do not
multiply again by Jhat or by an extra reflection factor. The remaining
loop measure is d^2u/(2*pi)^2, followed by the external inverse transform
d^2P/(2*pi)^2. Neither integral is completed by this mode test.

The code integrates the ket plateau analytically:

```text
integral_-infinity^-d Gaussian(y-b_y) exp(-ik_y*y)dy
 = exp(-ik_y*b_y-ell^2*k_y^2/2)
   *Phi((-d-b_y)/ell+i*ell*k_y),
```

and integrates the finite cap transition separately. Reflection reverses
the y momentum, not the x momentum. Tests recover the existing actual
source Fourier transform at ell=0. The complex-CDF implementation is
validated at the stated finite momenta only; uniform large-momentum
stability and loop-tail estimates remain required for full inversion.

## Canonical stress and wall constraints

Orient the L axis along P, p=|P|>0. Set r=|k|, s=|l|, Q=r+s,
d=k.l, C=16*pi^2/sqrt(2), and suppress the loop measure. At G=1,

```text
Tij=-sqrt(2)*pi*z*W*exp(-Qz)*[
      k_i*l_j+k_j*l_i-delta_ij*(rs+d-Q/(2z)-1/(2z^2))]
Tzz=-sqrt(2)*pi*z*W*exp(-Qz)*[rs-d-Q/(2z)+1/z^2]
Tzi=-sqrt(2)*pi*i*W*exp(-Qz)*[P_i/2+z*(r*l_i-s*k_i)].
```

These are boundary-at-zero scalar legs. Reusing the old wall-shifted
formula requires E->W*exp(-Qw), not E->W. The radial exponential is
exp(-Qz), NOT exp(-Q(z-w)) with unchanged weight.

For compact tangential metric q=z^2*h and q(w)=0, its derivative Pi
is fixed by both wall constraints:

```text
tr Pi=-16*pi*w*Tzz
Pi_TT=-16*pi*TzL/(i*p)
Pi_LT=+16*pi*TzT/(i*p)
Pi_LL=tr Pi-Pi_TT.
```

These specify the finite-wall problem; they do not prove it is the
boundary/state prescription of the published mixed correlator.

## Exact radial solution with shear

Define B=I*(d-rs)-(k outer l+l outer k). The evolution equation and
solution are

```text
q''-q'/z=16*pi*(I tr Tij-Tij)
R(z)=-C*W*exp(-Qz)*[B*(2z/Q^2+2/Q^3)+I/Q]
C2=(Pi-R'(w))/(2w), C0=-w^2*C2-R(w)
q(z)=z^2*C2+C0+R(z).
```

An independent check integrates the forcing directly:

```text
q(z)=(z^2-w^2)*Pi/(2w)
     +integral_w^z (z^2/t-t)*16*pi*(I tr Tij(t)-Tij(t))/2 dt.
```

Writing u=(a,b) in the P-adapted frame,

```text
sigma=C*W*exp(-Qw)*[w*(1/2-2a^2/Q^2)-2a^2/Q^3]
C2_LL=p^2*sigma, C2_TT=C2_LT=0, C0_TT=-2*sigma
C0_LT=-4*C*W*exp(-Qw)*a*b*(w/Q^2+1/Q^3).
```

The growing transverse coefficients vanish mode by mode, but constant
shear generally does not. For the tested actual cap weights, reflection
u_T->-u_T changes W by relative 8.943e-5 to 4.901e-4. Therefore the
old even-weight angular cancellation is unavailable. This does not by
itself prove a nonzero integrated shear; the integral remains to be done.

## Evidence and reproduction

At P=(1,.7), ell=.16, w=.08 and the three frozen momentum pairs,
the maximum direct-radial discrepancy is 8.273e-15 on the coefficient
norm. Wall values vanish to recorded precision; unwanted growing
transverse components are below 1.508e-15 on that norm. Actual-source
refinement is below 8.556e-13, transition quadrature below 2.852e-16.
These are algebra/discretization checks, not physical error estimates.
Five gates and three focused tests pass.

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_radial.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_radial.py
```

Report: data/derived/holographic-bulk-cap-radial-v1/report.json
SHA256 98573b569a92086069576420d3054183a99a61b6a20b63cb6264cb574fa3c25b.
Full replay matches including five input hashes; no thresholds changed
after running. All command sessions finished.

Gibbs (01a135f9-e087-7c90-9717-c36509a712a6) independently checked
the stress, constraints, radial primitive and coefficient algebra,
including nonzero shear. The review confirmed the wall-exponential
conversion and cautioned that p=0 is a separate constraint problem.
This was internal review, not external validation or novelty assessment.

Next perform controlled loop integration with the cap weight and its
tails, then external inversion and the zero-momentum/global boundary
analysis. Only after those checks may this finite-wall family be compared
to the physical state/contour and actual modular surface prescription.
The full entropy ledger, missing matter contribution and unfitted replica
comparison remain incomplete.
