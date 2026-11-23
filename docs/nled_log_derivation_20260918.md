# Complete quartic-NLED logarithm and normalization

Scope: ell2, type-I coupled static master fields in the local electromagnetic
action `R/(2kappa^2)-L`, `L=Fcal-alpha Fcal^2-beta Gcal^2`. This is not the
complete gravitational EFT. The [frozen contract](nled_log_contract_20260918.md)
and [results](nled_log_results_20260918.md) fix the checks and limitations.

## Exact coefficient

Normalize radii by the classical outer radius Rplus. Define

```text
eta=kappa^2 Qm^2/(2Rplus^2), mu=1+eta
a=alpha Qm^2/(2Rplus^4), b=beta Qm^2/(2Rplus^4).
```

The computational choice kappa=Rplus=1 gives a=alpha eta,b=beta eta;
that equality must NOT be used when restoring arbitrary kappa. With x=1/r,
the background and constitutive coefficients are

```text
f=1-mu x+eta x^2-a eta x^6/5
A=1-2a x^4, E=1+(4b-2a)x^4, Lbar=eta x^4-a eta x^8.
```

The compact two-invariant potential and the expanded expression in
[Nomura/Yoshida](https://arxiv.org/abs/2111.06273v2), Eqs12-14, give the same
first-order variation in a,b:

```text
dV6 = [[0,0],[0,20a-24b]]
dV7 = [[0,-4sqrt(eta)a],[-4sqrt(eta)a,-24mu a]]
dV8 = [[-(8/5)a eta,0],[0,20a eta]]
dV = dV6/r^6+dV7/r^7+dV8/r^8.
```

These coefficient matrices are checked by differentiating both full
potential forms at x=0 to75-digit precision, and independently by varying
a common amplitude at finite x. Nonlinear terms in a,b begin later and do
not affect this first log. Neither fact permits extending a weak quartic
truncation through a strong-field horizon.

Write T=[[0,4sqrt(eta)],[4sqrt(eta),3mu]]. The RN regular source begins
`Psi0=r^3 I-(T/4)r^2+...`. In the perturbed solution let

```text
Psi1=U/r+[Clog log(r/L)+Kfinite(L)]/r^2+...
-4U=dV6
-T U-5Clog=-dV6 T/4+dV7.
```

The resulting COMPLETE logarithmic matrix is

```text
Clog = [[0, (24/5)sqrt(eta)(a-b)],
        [(24/5)sqrt(eta)(a-b), (18/5)mu(3a-2b)]].
```

This is a model log coefficient in a fixed canonical source basis, not the
entire tidal response. Its gg entry vanishes, but no conclusion about the
finite gg coefficient follows from that zero.

## Independent Green residue

The full exact RN matrix normalized to leading r^3 I is
`Psi0=r^3 I-(T/4)r^2+eta T/4-eta^2 I/r`. Linearizing the radial operator
and integrating its cross-Wronskian by parts gives the bulk density

```text
G(r)=Psi0^T dV Psi0+df Psi0'^T Psi0', df=-a eta/(5r^6).
```

Its r^-1 coefficient equals -5Clog. All powers of G are retained with
exact rational arithmetic, including the kinetic/background term. The
latter begins at r^-2 and therefore cannot contribute to this residue.
It must NOT be omitted in a future finite-response calculation. Eight
independent quadratures of G on2..10, using the differentiated full
potential rather than the coefficient table in the integrand, match its
exact power/log antiderivative. This integral is a control, not a Love
constant: neither the horizon surface term nor a finite subtraction was
computed in this batch.

## Published restricted limit

[Barbosa/Fichet/de Souza2602.00349v2](https://arxiv.org/abs/2602.00349v2)
uses a noncanonical field F_nc=e F_c and the correction c2(F_nc^2)^2.
Hence alpha=16e^4 c2, beta=0 and Qm=Q. With its mass convention,
mu=kappa^2 M/Rplus. Its magnetic electromagnetic master has the opposite
sign, represented by S=diag(1,-1). Eq3.8 defines betaK=-dK/dlog(L), so

```text
betaK_paper = -S Clog S
           = kappa e^4 Q^2 c2/(5Rplus^5)
             * [[0,96sqrt(2)Q],[96sqrt(2)Q,-432kappa M]].
```

This matches its Eq5.13 exactly with no fitted factor. Twelve rational
normalization/charge cases include nonunit kappa and Rplus. Three extremal
comparisons also recover AppE EqE.10 after changing to its ELECTRIC
restricted case. That is a coefficient/duality calibration, not an extremal
near-horizon solve or a claim that full Dirac electrodynamics has the same
restricted electric-magnetic relationship.

## Full Dirac and controls

The known Dirac quartic relation is b=7a/4. In the same source convention:

```text
Clog_Dirac = [[0,-(18/5)sqrt(eta)a],
              [-(18/5)sqrt(eta)a,-(9/5)mu a]]
Clog_Dirac_ha / Clog_Sonly_ha = -3/4
Clog_Dirac_aa / Clog_Sonly_aa = -1/6.
```

The gg ratio is undefined, since both entries are zero. These ratios also
hold after the SAME conversion to the paper's magnetic beta convention.
For the quartic Born-Infeld relation b=a, the mixed log vanishes. A pure
beta operator changes this tidal log despite not changing the magnetic
background. These are consequences of the known two-invariant action;
a priority claim has not been established.

The sign reversal concerns these logarithmic coefficients, not the total
tidal response, kinetic energy, unitarity or stability. The restricted
published theory remains a legitimate theory; the comparison does not
justify attributing an author-confirmed error to it.

Finally `Kfinite(L2)-Kfinite(L1)=Clog log(L2/L1)` in this convention.
Absolute finite constants, full worldline normalization, curvature/derivative
corrections, higher loops, lifetime and sensitivity require further work.
