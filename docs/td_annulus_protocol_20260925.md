# Fixed TD Annulus Feasibility Protocol

Use the nominal geometry from pinned rotational-CSL2402.13057v2 Table2:
height54um, density contrast19300kg/m3, radii13-23mm for120-fold pattern and
23.5-26mm for18-fold pattern. Half-duty alternating sectors, common axis and
uniform thickness are assumptions. This is the published idealized geometry,
not measured edge roughness, centering, asymmetry or atomic microstructure.
Fixed Gaussian sigma100um is a diagnostic choice, not a physical bound.

For density coefficients c_m=(1/2pi) integral rho(phi) exp(-im phi)dphi,
half-duty n-fold wedges have |c_m|=contrast/(pi*l) for m=l*n, l odd.
The zero mode has no rotational derivative. Define
A_m(k)=integral_inner^outer r dr J_m(kr), Z(kz)=h sinc(kz*h/2).
The Fourier transform mode is2pi*(-i)^m*c_m*A_m*Z. Azimuth integration,
the Coulomb4pi/k^2 kernel and both signs of m give

    I = 8pi sum_{m>0} m^2 |c_m|^2 integral k dk dkz
        exp(-sigma^2*(k^2+kz^2))/(k^2+kz^2) * A_m(k)^2 * Z(kz)^2.

For q=k*sigma,u=kz*sigma,x=r/sigma this becomes the implemented positive
integral with prefactor(8/pi)*contrast^2*n^2*sigma^3*h^2.
Odd multiples of18 and120 never coincide: they have different powers of2
in their factorizations. Thus their cross term vanishes in the ideal geometry
under the angular integration. This does not justify ignoring cross terms for
arbitrary imperfect shapes. Axisymmetric parts likewise have zero derivative.

Integrate q in[0,8] with384/768 Gauss nodes, radial x with96/160 nodes,
u in[0,9] with adaptive quadrature. Include odd pattern multiples through1500.
Require total order change<.1% and included contribution above mode1000<1e-5
of total. These are numerical diagnostics, not a rigorous bound on all omitted
modes. Inspect convergence before quoting the PSD. No sigma/geometry scan.

Compare one-sided2G*hbar*I with conditional8.386349200992e-31N^2m^2/Hz from
lee_noise_gate_20260925.md, only as a scale test. No measured-spectrum fit,
background subtraction, significance, confidence limit or discovery claim.
