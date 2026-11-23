# Cubic Axial Operator And Null Direction

## Outcome

Implemented the previously omitted dimension-six axial master operator,
including its metric backreaction, frequency weight, Liouville transformation
and horizon displacement. Four exact tests pass. No cubic eigenfrequency
was solved in this batch, and no new physics is claimed.

Source: de Rham, Francfort and Zhang,
[2005.13923v3](https://arxiv.org/abs/2005.13923v3), Eqs. (2.7)-(2.11),
(2.23)-(2.24) and (B.6). The retained PDF SHA256 is
`d9e3f8b3c11464121343157907dc04bed89f2dfa6f3f0239660581abb98c01c4`.
The corresponding local text and primary HTML were compared. No new source
file was downloaded. Here rg is the GR Schwarzschild radius, not the heavy
particle mass or geometric black-hole mass; rg=2*M_BH.

## Required Null Test

With only d58 nonzero, the original master-equation frequency weight is one.
For unit d58 define `q(r)=3*rg^6/r^5` and `rho=r+epsilon*q(r)`.
Let f be the GR radial speed, s1 its original first-order correction, U0
the GR potential and U1 its original first-order correction. Symbolically:

```
s1 + f*q' - q*f' = 0
U1 - q*U0' = 0.
```

Thus rewriting the master equation in rho gives the GR speed and potential
to first order, with unchanged asymptotic time normalization. The displaced
horizon maps back to rg and q vanishes at infinity. Its QNM frequency shift
must vanish within the retained approximation. This coordinate equivalence
is a statement about the master equation, not an identification of all matter
couplings or a replacement for the paper's metric-frame field redefinition.
Using the opposite q sign leaves a nonzero speed residual.

## Physical Direction And Horizon

The exact operator identity is
`O_d10 = O_d9/2 - 3*O_d58/2`, checked separately for both metric functions,
frequency weight, original axial potential and both transformed, shifted
operator coefficients. Hence, once the removable direction is accounted for,
the physical axial response depends on `d9+d10/2`. This does not assign
particle-loop Wilson coefficients or evaluate a frequency.

The source horizon displacement is
`h=-rg*(3*d58+10*d9+d10/2)` per unit epsilon. Changing to `r=R+epsilon*h`
holds the horizon at R=rg; the metric functions, transformed speed and
transformed potential vanish there through first order. The physical d9
frequency weight and potential remain nonzero and must not be discarded.

## Reproduction

```
python3 scripts/cubic_axial_operator_control.py
python3 -m unittest discover -s tests -p 'test_cubic_axial_operator_control.py' -v
```

The generated report records expressions, source hash, code hash and exact
residuals: `data/derived/cubic-axial-operator-control-v1/report.json`.
The full test suite was not rerun. No observational fit, new download,
package installation or deletion occurred.

Next: adapt the existing numerical boundary/matching machinery to this
operator and require the d58 null response before trusting a d9 derivative.
Keep the source epsilon normalization explicit and do not combine cubic and
quartic coefficients until their action and mass conventions are matched.
The quartic printed-coefficient discrepancy remains unresolved and separate.
