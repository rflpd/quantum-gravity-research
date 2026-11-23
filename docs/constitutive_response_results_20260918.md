# A background-only action misses a tested response channel

## Finding and scope

We independently confirmed a scope gap in using the new strong-field Love
calculation as a full Dirac-loop prediction. A magnetic background has
P=F dual(F)=0, but its radial electric perturbation does not. Removing the
P dependence before varying misses a quadratic response term. This is
known QED physics, not a new force, GR violation, instability or discovery.
The restricted S=F^2 theory is mathematically meaningful; its results must
not be silently promoted to those of the full two-invariant Dirac action.

The full parallel response was derived from the retained proper-time
action and checked by two independent numerical representations:

```
chi = abs(q B)/m^2; lambda = (e q)^2/(12 pi^2)
delta dielectric_parallel = lambda J(chi)
J = integral exp(-t) [chi*t*coth(chi*t)-1] dt/t
  = log(a)-digamma(a)-chi, a=1/(2chi).
```

This uses the magnetic limit after the second electric variation, with
charge/vacuum subtractions retained. It is the real susceptibility at
E=0, not a pair-production rate at nonzero electric field. The derivative
of the action restricted to S alone gives a different, negative correction
`-3 lambda (2H+chi H')/2`, where H is the earlier magnetic function.

At weak field the two-invariant quartic action gives full correction
`lambda chi^2/3`, versus `-2 lambda chi^2/15` when the P^2 operator is
omitted. The ratio is-2.5. Both results were checked by varying the
quartic polynomial; an antisymmetric-tensor test also verifies that
delta P is nonzero in this channel despite P_background=0.

At strong field, J approaches `chi-log(2chi)+EulerGamma`, not just a
logarithm. Thus a small action correction does not guarantee a small
fluctuation-operator correction.

| chi | Full correction/lambda | S-only correction/lambda |
| --- | --- | --- |
| 0.01 | 0.00003333200025 | -0.00001333219078 |
| 1 | 0.2703628455 | -0.08910045248 |
| 100 | 95.27070354 | -2.895245042 |
| 10000 | 9990.673646 | -7.419943677 |

The two previous background-screen passes, g0.3/1,eta0.5,chi10000, have
parallel dielectric corrections7.5920 and84.3556. Both fail the additional
declared0.1 small-response screen. All12 earlier recipes fail it; the
original ledger is preserved, not retroactively rewritten. A large positive
correction does NOT establish a ghost. It shows that perturbing the Maxwell
fluctuation operator by a small correction is inadequate in that channel.
A reorganized one-loop calculation might still be controlled; that requires
separate higher-loop, derivative and background checks.

## Independent literature check

The retained [Bastianelli et al. Eq.1.1](https://arxiv.org/abs/0812.4849v1)
supplies the full proper-time action. [Noumi and Wong Eq.1](https://arxiv.org/abs/2601.20962v2)
keeps the two quartic invariants separately. [Barbosa et al. Eqs.4.15-4.25
and4.50](https://arxiv.org/abs/2602.00349v2) display the restricted response
and the relevant magnetic-background, even-electromagnetic sector.
PDF equation numbers are used throughout; HTML uses different numbering.

An independent previously retained source, [Nomura and Yoshida
2111.06273v2 Eq.14](https://arxiv.org/abs/2111.06273v2), explicitly includes
L_GG in the same type-I magnetic-background master potential. This
corroborates the missing channel's relevance to BH perturbations, not just
a flat-space toy. Their definitions are Fcal=F_canonical^2/4,
Gcal=F_canonical dual(F_canonical)/4 and action R/(16piG)-L.
No numerical Love matrix or full master-system reproduction was made here;
there is no author-confirmed error or independent replication of the whole
new paper. Do not describe this as refuting that paper's restricted theory.

## Verification

Primary ledger:
`data/derived/strong-field-love-v1/constitutive_20260918T204308377475Z.json`,
SHA256`348989b6e9029db3d5bfc1079721a615c7b58acf74d147191928e780e4472b7f`,
11,543 bytes,4 actual workers,2.180018s. Exact scientific replay2.228125s
excludes timestamp, elapsed time and worker timing fields only.
Maximum integral/differentiation relative error3.451e-42. The quartic
finite-difference control loses precision at chi10000 but remains within
1.212e-35, below the frozen1e-30 threshold. Strong-field subleading
coefficient-0.82243698 matches the specified asymptotic tolerance.

Eleven new tests pass2.336s; all358 main tests pass64.322s. Separate
native/ringdown suites were not rerun. Full-suite receipt is
`data/verification/discovery_constitutive_full_tests_20260918.log`.
Source receipt revalidation passes offline. No extra acquisition beyond the
preceding two PDFs; cumulative2,179,819,443 bytes. No science/test failure,
installs, observations, author-code execution, fits, QNM solves, paid work,
outreach or deletion. The broader research goal remains ACTIVE.

NEXT: [full two-invariant magnetic master-system gate](full_nled_response_next_gate_20260918.md).
Do not reuse the two earlier necessary-screen passes as a validity claim.
