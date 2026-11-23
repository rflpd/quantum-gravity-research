# Mixed null-shape premises: bounded literature and model review

2026-10-24. Internal model review, not external peer review or an originality
assessment. This file is the only requested output. No tests, numerical runs,
production changes, or frozen-file edits were made. No applicable AGENTS.md
was found in the workspace ancestry or docs directory.

The [mixed-wavepacket results](holographic_mixed_wavepacket_results_20261024.md)
and [October 4 entropy-shape review](holographic_bulk_entropy_shape_review_20261004.md)
were read first. The existing fixed-background AdS/flat-Dirichlet map and
canonical Ward calculation are inputs, not new results of this review.
The parent's subsequent constant-wedge simplification is the preferred
route. Its scalar convexity/secant and region-sandwich lemmas are not
rederived here.

**Decision.** Boundary-parallel, constant null translations of the flat
Dirichlet wedge do give a geometric half-sided modular inclusion (HSMI).
This avoids arbitrary-cut Markov and horizon-completeness assumptions.
However, the cited algebraic convexity theorems have a state-domain
hypothesis: neither normality, faithfulness of the affine mixture, finite
physical mean null energy, nor the previously constructed sandwiched L2/BKM
norm alone verifies that hypothesis for a standard-form representative.
Accordingly, the purely HSMI-based proof should retain the explicit domain
gate below. There is also a standard free-field QNEC route for this regular
vacuum/one-particle mixture, using reflection doubling of constant wedges;
it does not require an arbitrary-cut boundary theorem. These two levels of
justification should be distinguished.

**Model and geometry held fixed.** Work at order G^0 with the canonical free
real scalar net, the AdS vacuum, minimal metric coupling, m^2=-3/4,
Delta=3/2, standard reflecting boundary conditions, and a normalized smooth
one-particle preparation with fixed positive Euclidean gap (the stated
T>=1 family). The state is the affine functional
`rho_p=(1-p)omega+p rho_1`, with `0<=p<1`; it is not a Gaussian state at
finite p. Relative entropy means Araki relative entropy of restrictions
of these same normal functionals to the same local net.

Use the already established coordinates `g=z^-2 eta`, `phi=sqrt(z) psi_D`,
`P=t+x`, `U=t-x`, with z>0. Constant translations are constant in P:
`W_a={U<0,P>a,z>0}`. They preserve the physical Dirichlet wall. If the
parent describes a compact profile using `Y=log z`, `lambda=P/z`, its
flat displacement is `g_f(z)=z f(log z)`. Thus the appropriate sandwich
constant is `F=||g_f||_infinity`, rather than automatically `||f||_infinity`.
Compact Y support makes g_f bounded and supported away from z=0 and
z=infinity. Constant P translations themselves need not be compact in Y.

**What the primary algebraic convexity results actually assume.**

* [Ceyhan–Faulkner, 1812.04683v2](https://arxiv.org/html/1812.04683v2):
  Definition 1 and (7)–(13) specify the HSMI and its translation family.
  Theorem 1, (61)–(62), requires a vector with finite translation energy
  and finite relative entropy at an earlier cut. Lemma 3, (57)–(58),
  constructs a finite-energy natural-cone representative from such a
  vector; it does not start from an arbitrary mixed density functional
  with finite physical ensemble energy. Section 3.2, (87)–(91), gives
  the useful one-sided derivative inequality under its stated domain
  assumptions. Equation (91), with ordered cuts on one translation
  orbit, supplies the needed convexity. Complementary relative entropy
  need not be separately assumed in the final theorem.
* [Hollands–Longo, 2503.04651v2](https://arxiv.org/html/2503.04651v2):
  Theorem 6.1 proves convexity for `Phi=m' Omega`,
  `m' in M(b)'`, on `a>=b`. Theorem 6.3 extends this to
  `Phi=T' Omega`, with T' closed, densely defined and affiliated with
  `M(b)'`, and `Omega in Dom(T')`. It also provides a sufficient relative
  modular square-root domain condition. This final theorem does not
  require separately checking `Phi in Dom(P)`; the proof regulates states
  before removing its auxiliary regularity assumptions. The introduction
  expressly leaves the theorem for all vector states open. The bounded
  functional comparison in (45) is two-sided, not merely a lower bound.

Equation and theorem numbers here refer to the linked arXiv versions.
Theorems about the entropy of a vector in a *one-particle standard
subspace*, subsequently applied to coherent states, must not be substituted
for a theorem about this mixed Fock-space state. In particular,
[Ciolli–Longo–Ranallo–Ruzzi, 2107.06787](https://arxiv.org/abs/2107.06787)
advertises coherent-state applications after second quantization; its
one-particle convexity result does not by itself cover rho_p.

**Why constant-wedge HSMI is available here.** The following is a
model-specific application, not an assertion that the papers prove a
general boundary-QFT theorem. The Dirichlet theory is the odd one-particle
sector of the full flat massless scalar. Reflection `r:z->-z` preserves
each doubled constant wedge, its vacuum, its boosts and its translations
in P. For its real standard subspace H(W_a), the projections
`E_+=(1+r)/2`, `E_-=(1-r)/2` preserve H(W_a). Consequently it splits into
even and odd real standard subspaces. Bosonic second quantization gives
the corresponding tensor product, including the vacuum. Restriction to
the odd factor gives the ordinary geometric Dirichlet wedge algebra and
its boost modular group. This only uses wedge localization; it does not
identify any horizon current algebra with the bulk.

Boosts about P=a send a smaller translated wedge into itself for one sign
of modular time. The positive flat null-translation generator preserves
the odd sector, so its restriction is positive. Covariance and the boost
normalization identify its unitary group with the HSMI translations, up
to the conventional constant rescaling of a. Thus a fixed earlier wedge
`M(b)=A_D(W_b)` supplies the HSMI hypotheses for all a>=b. Reflection here
is a one-particle decomposition, not the fixed-point/orbifold algebra of
the full scalar.

**The mixed-state domain gate, stated operationally.** Choose b strictly
earlier than every constant cut used in the parent's secant argument.
One of the following suffices:

1. A single vector in the original standard representation implements
   `rho_p|M(b)` and has finite expectation of the HSMI generator P;
   together with finite `D_M(b)(rho_p||omega)`, use Ceyhan–Faulkner.
2. A single vector implementing that restriction has the form
   `T'_p Omega` with the affiliation and domain properties above; use
   Hollands–Longo. A bounded commutant representative is a stronger,
   sufficient special case.
3. Construct a common sequence of functionals satisfying one of those
   conditions and prove pointwise convergence of their relative
   entropies on the entire constant-cut interval. Pointwise convergence
   transfers convexity; norm convergence of the functionals and lower
   semicontinuity alone do not.

A representative on M(b) automatically implements the same functional
on every smaller algebra M(a). There is no need to choose and compare a
different purification at every a. Conversely, writing
`sqrt(1-p)|0>|0_aux>+sqrt(p)|1_v>|1_aux>` does not directly meet the
published HSMI hypotheses: the product reference vacuum is not cyclic
for `M(b) tensor 1` in the enlarged Hilbert space. An amplification would
need its own standard reference and energy-domain argument. This is a
representation issue, not a prohibition on mixed states.

The [wavepacket domain review](holographic_mixed_wavepacket_review_20261024.md)
constructs the positive sandwiched L2 vector X with physical embedding
`rho_1=h^(1/4) X h^(1/4)` and hence a finite BKM coefficient. It explicitly
avoids claiming an uncut affiliated excitation operator. That result
should not silently be promoted to either item 1 or item 2. Likewise
`rho_p >= (1-p)omega` proves local faithfulness for p<1 but supplies no
upper domination by omega.

For a concrete distinction between norms, consider an auxiliary type-I
example with `sigma_n proportional to exp(-n)` and a normalized vector
`|v_n|^2 proportional to exp(-3n/4)`. The sandwiched L2 norm of
`sigma^(-1/4)|v><v|sigma^(-1/4)` is finite, whereas
`<v|sigma^(-1)|v>` diverges. For
`rho=(1-p)sigma+p|v><v|`, `Tr(rho^2 sigma^(-1))` diverges for p>0.
In the usual Hilbert–Schmidt standard representation this is the
square-root relative-modular norm appearing in the sufficient condition
of Theorem 6.3. This example disproves a general implication from the
sandwiched norm to that sufficient condition. It does not prove that the
actual AdS mixture fails the broader affiliated-operator criterion.

**A separate, regular free-field justification for constant-cut
convexity.** If the parent uses the established free-field QNEC in its
usual continuum entropy formulation, the mixed-state issue can instead
be addressed at that level. [Bousso–Fisher–Koeller–Leichenauer–Wall,
1509.02542v2](https://arxiv.org/html/1509.02542v2) separates diagonal and
off-diagonal shape variations in (3), states the diagonal QNEC in
(4)–(5), and starts section 3.1 from a density matrix on pencil plus an
unrestricted auxiliary quantum system, (6). It is not limited to coherent
states or globally pure states. Its small parameter is transverse pencil
area at fixed state, not the parent's mixing probability. The introduction
includes AdS horizons, but does not spell out this reflecting boundary
algebra.

For constant wedges only, extend the actual Dirichlet mixed state to
`rho_p^full=omega_even tensor rho_p^odd`. The wedge factorization above
and additivity of relative entropy give the exact identity

```text
D_Afull(W_a)(rho_p^full || omega_full)
    = D_AD(W_a)(rho_p || omega_D).                         (R1)
```

The extension is still a vacuum/one-particle mixture of the full free
scalar. Smooth Dirichlet data extend oddly across z=0; the stated gapped
preparation is in this regular Fock class. Thus the flat free-field QNEC,
SSA, and the canonical vacuum null modular expression can be applied to
the full theory before using (R1). This avoids applying a curved-space or
boundary QNEC on trust. The source's finite flux and the removal of a
transverse cutoff remain the ordinary regularity requirements; there is
no independent wall oscillator to add. This is a valid use of the
published free-field entropy proof under its continuum null-quantization
prescription. It is not a proof that an arbitrary normal state satisfies
the stronger abstract algebraic theorem, nor a new proof of that
paper's entropy-limit assumptions.

**What was learned about the original arbitrary-cut route.**
[Casini–Teste–Torroba, 1703.10656v2](https://arxiv.org/html/1703.10656v2)
gives the half-sided local null modular expression (1.5), its
inclusion–exclusion identity (1.9), the Markov characterization (7.2),
and relative-entropy superadditivity (7.30)–(7.31). Their flat-space
result is not automatically a theorem for a field with a physical wall.
With compatible canonical scalar stress, QNEC controls the diagonal
relative-entropy Hessian; SSA and vacuum Markov control the off-diagonal
sign for nonnegative profiles. A sign-changing profile cannot be handled
by that sign argument alone. The parent's constant-wedge sandwich removes
this restriction without asserting convexity along a signed-profile path.

[Morinelli–Tanimoto–Wegener, 2107.00039v1](https://arxiv.org/html/2107.00039v1)
provides the missing full-flat geometric statement: Theorem 3.12 gives
`H(N_C)=H(N_C'')` for continuous C. Proposition 3.11, (17), decomposes
the null-cut subspace into current half-lines; Theorem 4.3, (19), gives
the modular generator; Corollary 4.4 supplies HSMI for ordered cuts.
Remark 3.5 includes the massless case. Lemma 3.6 requires null smearing
functions to have zero integral along each generator. This excludes
inadmissible undifferentiated null-field smearings, not physical
finite-norm modes by fiat. Their explicit second-derivative calculation
and Corollary 5.4 concern coherent states, not the present mixture.

For the original route, the even extension of a smooth flat cut supported
away from z=0 is reflection invariant. Its full standard subspace and
modular group therefore admit the same parity decomposition. Combining
this with the causal-completion theorem is a promising precise way to
identify the Dirichlet geometric cut algebra. It is unnecessary for the
preferred constant-wedge argument, and this review does not promote a
general reflecting-boundary null-cut theorem to a separate established
result. In particular a full modular generator `-log Delta` must not be
confused with a separately regulated one-sided entanglement Hamiltonian.

The older [Wall horizon analysis, 1105.3445v4](https://arxiv.org/html/1105.3445v4)
is useful for diagnosing assumptions: (29) is its cut-dependent boost
energy; (54) is the minimal null stress. Sections 3.2–3.4 and (67)–(70)
explain why the differentiated field is the appropriate null observable
and why missing endpoint information is a global issue. Its section 3
starts with m^2>=0. Directly importing that entire verification for the
negative AdS mass would skip both the stability and boundary questions.
The fixed-background flat massless theory and constant-wedge construction
avoid that import. No periodic transverse regulator, distributional
zero-mode sector, alternate quantization, or extra boundary field is
being included.

**Minimal stress and the scalar contact remain fixed.** With unit AdS
radius, the same wave equation is also obtained from a massless scalar
with xi=1/8, but its metric stress is different. The existing local review
(12)–(14) fixes, with vacuum subtraction understood,

```text
T_conf - T_min = xi (g Box - nabla nabla - 2g) :phi^2:,
T_conf,lambda lambda = T_min,lambda lambda
                      - xi partial_lambda^2 :phi^2:,

K_can[C] = 2pi integral dY integral_C^infinity d lambda
                      (lambda-C) T_min,lambda lambda
         = 2pi integral dY integral_C^infinity d lambda
                      (lambda-C) T_conf,lambda lambda
           + 2pi xi integral dY :phi^2:(C,Y).              (R2)
```

The second equality requires the corresponding state-dependent endpoint
terms at infinity to vanish. In the established map,
`T_min,lambda lambda=z^3 T_flat,PP`; the fixed-background equivalence
does not replace the minimal metric variation by an improved one.
[Herzog–Nishioka, 1610.02261v2, (5)](https://arxiv.org/html/1610.02261v2)
explicitly includes the positive `2pi xi phi^2` modular boundary term
with improved stress. Thus even the second cut derivative of (R2)
contains the contact derivative if the improved representation is used.
Using improved stress alone changes the claimed entropy relation.

For constant-wedge relative-entropy convexity the HSMI generator can be
defined without choosing a local stress representation at all. For the
subsequent physical first-law shape coefficient, the canonical minimal
prescription and its contact bookkeeping are still essential. Arbitrarily
adding a state-dependent surface operator to entropy while holding K
fixed would no longer describe the same relative entropy. The old
vacuum-to-pair one-third example is a useful warning, not a numerical
factor to transfer to the parent's one-particle wavepacket force.

**Relation to the existing Ward result and final scope.** At the affine
one-particle tangent,
`delta W(X,X')=v(X)v*(X')+v*(X)v(X')`. Normal-ordered moments of degree
four or higher vanish in a one-particle state, so the variation of an
even vacuum Wick moment contains precisely one delta-W insertion. This
supports extending the October 4 state-dependent TT estimate (9) and
the `epsilon log(1/epsilon)` cut estimate (10) to this tangent, with
smoothness supplied by the same preparation gap. It addresses the
canonical sequential shape derivative of the first-law coefficient.
It does not prove state/shape interchange at finite p. It also does not
make rho_p Gaussian.

The parent may therefore use the following bounded conclusion: **given
constant-wedge relative-entropy convexity in one of the precise senses
above, the already proposed common larger-wedge BKM bound and geometric
isotony apply to signed compact profiles without any arbitrary-cut
Markov or horizon-algebra completeness premise.** The BKM transfer to
that larger wedge, with its persistent source angular gap, remains the
parent's input rather than an assertion independently proved here.

Convexity and a finite-difference bound control one-sided slopes or
limsup difference quotients. They do not alone prove that an ordinary
shape derivative exists at each fixed p. If that derivative exists, its
relative-entropy remainder has the parent's O(p^2) bound; otherwise the
one-sided formulation should be retained. No differentiability theorem
for arbitrary regulators, brick-wall implementation, moving physical
boundary, simultaneous metric/state limit, noncompact profile limit,
or final mixed QES/order-G conclusion is supplied by this review. The
parent's explicit force and primary-limit formula were not recalculated.
