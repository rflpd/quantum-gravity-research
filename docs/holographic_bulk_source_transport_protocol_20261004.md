# Interacting Source Transport Protocol

October4,2026. Prospective calculation of an actual source-induced order-G
tangent correction. The preceding primary diagnostic was progress. This
batch does not replace the physical selected diagram or full bulk sum.

## Fixed Conventions

Use the existing compact cylinder profile and Cayley map
w=i(z-1)/(z+1), z=exp(-tau+i phi), tau=s+1/2. Thus
Omega=2exp(-tau)/|1+exp(-tau+i phi)|^2. The leading plane source is
J_plane,0=Omega J_cyl,0. At interacting primary dimension D=3+GK,
holding that PLANE source fixed means J_cyl,G=Omega^(3-D)J_cyl,0.
K=-9/2 is the total fixed-EFT dimension shift. The extra cylinder
source tangent is -K log(Omega)J0, not a uniform rescaling.

Let M(E)=integral ds j exp(-E tau), M'(E)=-integral ds tau j exp(-E tau).
The exact Fourier-Laplace moments of log(Omega)J are

```text
L(E,0)=log(2) M(E)+M'(E),
L(E,l)=(-1)^abs(l) M(E+abs(l))/abs(l), l!=0.
```

Check these against direct source/angle quadrature for l=0,1,2,3,6 and
E=3,5,9. Require1e-8 relative agreement. These determine the actual
free physical pair correction -sqrt(2)c_a c_b[-K L(E,l_a+l_b)].
They do not supply the interacting Hamiltonian/dressing correction.

## Fisher Correction

With B[J,J]=Q[J], calculate B[J0,log(Omega)J0] at D=3. Use ALL angular
auxiliary Jacobi modes, with coefficients -2 c_pq L(D+p+q,p-q) times
the canonical radial mode, including both signs of nonzero angular spin.
Integrate the wedge angular weight analytically for each cosine mode.
Independently integrate the Poincare half-disc using the direct source
kernel and radial derivative. Require1e-6 relative agreement. Compare
radial orders96/128/192, source orders64/96 and radial/angular cutoffs
(16,16),(24,24),(32,32) independently. Require1e-6 changes; preserve failures.
Omitting nonzero angular modes must be explicitly reported, not presumed
harmless from the leading source's uniformity.

Evaluate a finite-dimension primary source with the exact transported weight
Omega^(3-D) in the direct kernel, including its angular derivative in the
energy. The central D difference at steps1e-3,5e-4 must agree to1e-5 with
partial_D Q_fixed_cylinder-2B. The latter uses the frozen independent
dimension derivative, not a fitted coefficient. Set a=tan(pi/8).

## Operator Map and Scope

For a specified OPE-projected composite at fixed plane mu=1, add the
known finite factor a1/2 times Q0. Read a1's rational interval from the
frozen full-EFT finite-OPE report, not an old formal VMFT value. Report
the transported primary and OPE conditional targets separately. Propagating
that input interval through floating quadrature is not a total certified
target interval. Varying mu while running the source must cancel as an
analytic control; holding it fixed instead changes the family.

Do not use the uniform-source boundary modular-energy formula at this
order: the transported family is no longer rotationally invariant.
Report relative entropy only unless the nonuniform boundary stress is
independently derived. The source correction is one identified matter-state
piece, not all missing matter diagrams or the affine-state map.

Obtain independent analytic review of the map, OPE scale transport, modes
and claim ceiling. Preserve exclusive reports, provenance and failures.
Up to12 numerical workers plus2 review workers, BLAS1.
