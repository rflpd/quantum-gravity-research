# Stress residue reconstruction and Polyakov comparison

October 1, 2026. Frozen before numerical amplitude or finite-coefficient
comparison. Continue the approved quantum-extension goal without changing
the baseline minimal Einstein-real-scalar action. This batch addresses
the independent-amplitude challenge in the
[previous results](holographic_lowspin_benchmark_results_20261001.md).

## Scope and unresolved limit

Use physical scalar dimension D=3/2, unit boundary two-point normalization,
c=3/(2G), leading connected tree coefficient F1, reflecting AdS3 boundary
conditions and the previously specified affine primary/vacuum mixture.
We test the correlator input, not a new entropy state or finite-G theory.

The [primary Polyakov prescription](https://arxiv.org/abs/1912.07998v2),
(1.16),(1.20), combines pole residues in three cyclic orderings and takes
half their sum for identical external fields. Appendix C bounds the
remaining fully symmetric spin-two contact ambiguity to a constant.
Its conserved d-to-2 specialization needs a separate limit audit; merely
substituting conserved twist into the printed Mack expression is unsafe.
The exact d=2 residue route below is NOT silently substituted as proof of
that dimensional-limit requirement. Both questions must retain their status.

## Independent input and frozen prediction

Start from the known Ward-normalized d=2 stress block, not the old bulk
exchange amplitude:

```text
T(u,v)=D^2/3 [k(z)+k(zbar)],
k(z)=z^2 2F1(2,2;4;z), u=z*zbar, v=(1-z)(1-zbar).
```

Independently derive its fixed-v expansion and Barnes inverse. Proposed
coefficients, to be challenged before acceptance, are

```text
T0(v)=D^2/3 k(1-v),
C_m(v)=-4D^2 Gamma(m)Gamma(m+1)/Gamma(2m+2)
       *2F1(m,m+1;2m+2;1-v), m>=1.
```

The proposed Mellin residues are

```text
Q_m(s)=A w_m s(s+2m),
A=-2D^2/Gamma(D)^2,
w_m=(1-D)_m^2/[m!(m+1)!].
```

The m=0 inverse requires its narrow pinching contour, not a discarded
zero-width strip. Reject normalization if the inverse residues fail to
reproduce the independent stress block. Check signs with the upward
dt/(4pi i) contour, whose rightward displacement contributes minus half
the t-residue. Finite scalar data must not set this normalization.

For S+T+U=4D define the identical-field cyclic candidate by

```text
M_P = (1/2) sum_m [Q_m(T-2D)(1/(S-2m)+1/(U-2m))
                 +Q_m(S-2D)(1/(U-2m)+1/(T-2m))
                 +Q_m(U-2D)(1/(T-2m)+1/(S-2m))].
```

Algebra predicts

```text
M_P=A sum_channels s(s+t) S_D(t)+2D A W,
S_D(t)=sum_m w_m/(t-2m), W=Gamma(2D)/Gamma(D+1)^2.
```

The proposed difference from the old minimal amplitude, AFTER independently
constructing this candidate, is a single constant

```text
M_P-M_min=2D(2-D)Gamma(2D-1)/Gamma(D)^4.
D=3/2: M_P-M_min=24/pi^2.
```

The old amplitude is a comparison target only, not an input used to
construct Q_m or set a contact. Predicted lowest-scalar coefficients are

```text
K_P=-21/4,
a_P=3/8+144L/pi-30log(2),
I_P=a_P-(5-8log(2))K_P=213/8+144L/pi-72log(2),
L=integral d alpha/(2pi i) Gamma(alpha)^2 Gamma(D-alpha)^2
                          alpha S_D(2alpha), D=3/2.
```

Derive the double/single scalar poles and constant-contact projection
directly. The expected I_P equals the local invariant, not the formal
VMFT invariant 9-72log(2). No measured or target coefficient may be fitted.
Reusing the previously checked Barnes functional or its rational integral
certificate is shared mathematical infrastructure, not an independent
integration algorithm. State this distinction in the result.

## Controls and rejection criteria

Use a finite set of positive u,v where the stress expansion converges,
compare increasing pole counts, and check the all-m formula analytically.
Use three nonreal Mellin points away from poles. Verify cyclic assembly,
permutations and the exact finite-sum contact identity; retain the omitted
weight-sum correction rather than pretending finite sums equal infinite
sums. Reject doubled/missing half cyclic normalization and omission of the
pinching stress term. No broad parameter grid or many-core precision sweep.

Require independent review of residues and continuation/contact logic.
If the d-to-2 limit is unqualified, keep it explicitly unqualified. A valid
fixed-d=2 construction may be retained as progress, not declared fulfillment
of the whole regulated benchmark. A prescription match is not a physical
action match, nor evidence for new physics or a previously unknown problem.
Archive reports exclusively and retain failed derivations and controls.
