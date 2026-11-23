# Full position-space metric: periodic-box pilot

## What was computed

The full cap-source metric was reconstructed at w=.08, z=.2, ell=.16,
G=1, at X=(0,0),(.375,.375). This is a finite periodic-box approximation
to the prescribed radial family, not a certified whole-plane value or
physical mixed correlator. The calculation includes every canonical
stress component and the constrained wall slope. No separate scalar
metric contribution is added.

Each source-center cap profile is Fourier transformed independently.
At depth t, its scalar and derivatives use

```text
L=sqrt(2*pi*t)*ifft(F*exp(-rho*t))
L_z: multiplier (1/(2*t)-rho)
L_x,L_y: multipliers i*k_x,i*k_y.
```

The canonical bilinears are formed BEFORE source summation. Reflection
adds the bra with minus signs only for T_zy and T_xy. Radial source
values at observation points are evaluated spectrally, not interpolated
from nearest grid values. The radial metric is reconstructed as

```text
q(z,X)=(z^2-w^2)*Pi(X)/(2*w)
 +integral_w^z (z^2/t-t)*16*pi*(I tr Tij(t,X)-Tij(t,X))/2 dt.
h=q/z^2.
```

## Wall slope and Fourier normalization

For a=-16*pi*w*Tzz, and nonzero external momentum P,

```text
Pi_ij(P)=a(P)*P_i*P_j/p^2
 +16*pi/(i*p^2)*[P_i*Tzj+P_j*Tzi-delta_ij*P_k*Tzk].
```

On the zero mode, the separately derived spectral formula is retained:

```text
Pi_hat(0)=C/D^2 * sum_u W0(u)*exp(-2*w*rho)
                       *[I-2*w*u outer u/rho]
W0=sum_caps J*dx^4*|F|^2, C=16*pi^2/sqrt(2).
Pi_FFT[0]=Pi_hat(0)/dx^2.
```

Here D is the box width. At u=0 use u_i*u_j/rho=0; do not delete the
internal scalar zero frequency. The resulting trace agrees with the
integrated canonical Tzz by Parseval. Wall constraints are checked
AFTER reconstruction of the real slope field. These checks are algebraic
normalization tests, not independent validation of all bulk equations
after spectral discretization.

## Preserved failure and grid correction

The first run failed its predeclared grid criterion: relative change
2.1453%, above 1%. Its report is unchanged:

```text
data/derived/holographic-bulk-cap-position-v1/report.json
SHA256 e3f396fc5f6138c1525f4df955f1a8b083cf12c4106b2a555362baf01fbb8fac.
```

The original script and tests are archived there as script.failed-grid.py
and tests.failed-grid.py, matching the original report's input hashes.
The original protocol is also unchanged. Live script/tests now belong
to v2; running the archived original verifier against live paths would
reject those changed provenance hashes. Do not describe v1 as passing.

Internal review identified an additional even-grid Nyquist issue:
removing scalar Nyquist lines alone does not ensure a consistent external
tensor derivative after forming products. V2 uses centered ODD grids,
spectral point evaluation, coordinate reflection (N-1-j)%N and frequency
reflection (-j)%N. These are deliberately different maps. The wall
constraint test now checks the real reconstructed field rather than
only the pre-inverse Fourier coefficients. All acceptance thresholds
were retained, and the revised configuration was frozen before rerunning.

## Numerical values and error diagnostics

For the v2 fine run (N=255, halfwidth6, source16x32, radial12), the
metric entries in order xx,xy,yy are

```text
X=(0,0):       (0.02809659655, approximately0, 0.02973905572)
X=(.375,.375): (0.18884784571, 0.03939685515, 0.03415121085).
```

Relative changes in the combined two-point Frobenius norm:

```text
grid189->255:       0.00294657
larger box, same dx:0.00329303
source16->24:       0.0000934249
radial8->12:        7.292e-9.
```

The grid change at the origin alone is 0.6724%; the box change there
is 1.2277%. At the second point these are 0.2674% and 0.2232%.
Thus the passing aggregate pilot criterion does NOT establish 1%
accuracy at every point, let alone a rigorous whole-plane error bound.
Wall residuals are below 6.686e-15; zero-trace mismatches below 6.823e-16.

The box comparison preserves dx by taking N=341 and halfwidth=6*341/255.
It changes the periodic images independently of grid resolution. Nearly
containing the boundary Gaussian does not eliminate those images after
bulk propagation. Even the internal constant scalar mode contributes
a term proportional to (z-w)*I/D^4 in q. A fixed-box solution must not
be presented as spatially decaying on the whole plane.

## Review and reproduction

Leibniz (01a1360f-7cde-7ee3-9c08-2450bd9d0dc2) independently reviewed
the FFT conventions, canonical stress, reflection, wall inversion, zero
mode and radial sign. The review supplied the Nyquist warning and
emphasized the nondecaying periodic constant-mode contribution. It also
performed separate odd-grid zero-trace spot checks. This is internal
review, not external expert validation or physical state selection.

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_position.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_position.py
```

V2 report: data/derived/holographic-bulk-cap-position-v2/report.json
SHA256 c7cb73f2d90eb4b79c7354ae74fb9855d7299b369d6ca1492b6e127aed831bc0.
Six pilot gates and three focused tests pass; five input hashes retained.
Full v2 replay matches. All 59 tests matching test_holographic_bulk_cap_*.py
pass; this is not the full project suite. All jobs finished. The retained
v1 failed report remains a failure, not part of this passing replay.

Next reduce and independently control periodic-image error on a fixed
observation region, then compare the resulting family to global boundary,
gauge and physical state requirements. The actual modular surface and
full quantum entropy have not been computed by this pilot.
