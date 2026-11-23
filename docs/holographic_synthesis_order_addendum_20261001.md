# Finite gravity order challenge

October1,2026. Added after inspecting1611.02959v1, before executing the
synthesis controls. This is an audit-driven addition to the fixed protocol,
not a changed tolerance after a failed run. Its purpose is to challenge
the scope of the O(R^9) scalar entropy bound at finite Newton constant.

Known stress exchange in2D, with <T(z)T(0)>=c/(2z^4), gives for a locally
smooth state the leading contribution

```text
D_stress = ell^4/(30c) [delta<T>^2+delta<Tbar>^2] + higher radius terms.
```

The coefficient is consistent with1611.02959v1 section3.2 and Eq5.16:
equal constant chiral shifts h give h^2 ell^4/(15c). Local insertion at the
interval center is sufficient at leading radius order. The two chiral
sectors have no mixed vacuum two-point function. This is an application
of the known coefficient, not a new stress-sector result.

Using the already normalized quench stresses, ell=2R, Delta=3/2,
c=3/(2G), alpha=1 and P_plus/minus=(center+/-time)^2+1 gives

```text
D_stress_leading = (16/5) G R^4 (P_plus^(-4)+P_minus^(-4)),
D_scalar_leading = (1024/35) R^6/(P_plus P_minus)^3,
D_stress_leading/D_scalar_leading
 = (7/64) (G/R^2) (P_minus^3/P_plus+P_plus^3/P_minus).
```

Before using this diagnostic, independently recover1/(30c) per chirality
by expanding the exact thermal interval formula
DeltaS=(c/3)log[sinh(pi ell/beta)/(pi ell/beta)] and the vacuum modular
energy c pi^2 ell^2/(18 beta^2). Check the quartic coefficient symbolically;
check the next remainder's sixth-power scaling at ell/beta=.04,.02,.01
using60-digit arithmetic, ratio within[60,68]. This thermal check validates
normalization, not a new quench entropy calculation. Require symbolic
agreement of the quench ratio and central centered limit7G/(32R^2).

For the existing nine physical rows report the Newton constant at which
the LEADING stress contribution equals the LEADING scalar contribution.
Also report equality with the scalar envelope evaluation. Both are
diagnostics, not a proven upper bound on all higher-G corrections. No
numerical G is selected for an unspecified microscopic CFT. A finite-G
full-entropy certificate remains false regardless of these comparisons.

Consequences to audit: the scalar-leading hierarchy requires roughly
G<<R^2 with the displayed geometry factor. Keeping omitted gravity below
an O(R^9) error target instead requires roughly G<<R^5. These are different
requirements; smaller R at fixed G is not an unlimited accuracy strategy.
