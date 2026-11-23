# Lensing as an independent timing discriminator

## Question and algebra

Could repeated images of one burst remove the arbitrary intrinsic lag that
prevents an unrestricted single-burst spline from identifying propagation?
For a pointlike source emitting the same identifiable feature, write

    t_A(E) = (1+z_s)*t_emit((1+z_s)*E) + T_A(E)
    t_B(E) = (1+z_s)*t_emit((1+z_s)*E) + T_B(E).

The image delay t_A(E)-t_B(E) cancels emission timing. Its high-minus-low
energy difference measures a chromatic DIFFERENTIAL path delay. This is not
the original unlensed cosmological propagation baseline. A lens/dispersion
model is needed to translate it to a physical parameter; none is fitted here.
Extended or energy-dependent source positions, microlensing, unequal image
distortions and time-variable propagation require separate nuisance modeling.

For unrelated bursts, a common propagation parameter alone does not provide
the same cancellation. In tau_b(E)=s_b(E)+A*K_b*q(E), the transformation
A->A+dA, s_b->s_b-dA*K_b*q leaves all mean curves unchanged if every s_b is
unrestricted. Known redshifts do not remove this freedom. A shared source prior
may constrain it, but the prior/selection assumptions then require validation.

## Primary evidence acquired

The idea is established, not ours:
https://academic.oup.com/mnras/article/396/2/946/1026964 (2009; web inspected).

Lan et al.2022, DOI10.3847/1538-4357/ac8df5, applies it prospectively to
GRB950830 and GRB200716C. The paper explicitly calls them candidates, with
unmeasured source/lens redshifts replaced by assumed values. It does not
provide a confirmed double-image GRB for our inference.
PDF415503bytes, SHA256
c653edb8967b6a570ae69cd554e5fb2142ea22b762cafc2d969172ed54fa74dd,
https://inspirehep.net/files/3e39b2a1b5be4d36813441d52efa60f3.

Ryczanowski et al., https://arxiv.org/html/2604.06311v1 (April7,2026), reports
17cluster-associated GRB candidates and no confirmed lensed-GRB discovery.
Its table1 comes from1336Swift/XRT bursts, with a2arcminute cluster cross-match.
Weak magnification or foreground association is not a measured pair of images.
That paper's status statement is dated evidence, not an exhaustive proof about
all observations through September2026.
HTML423794bytes, SHA256
96a70d19e5d20745a1410c229683108a64af1e6bb45efe56dc0226dda3ca1af6.
Both acquired sources/receipts: `data/raw/grb-lensing-source-v1/`.

## Local comparison

`scripts/grb_lensing_overlap.py` parses the structured table1, checks17unique
IDs, and compares against the32lag-release IDs. Exact-name overlap is ZERO.
Full source rows retained in `data/derived/grb-lensing-overlap-v1/report.json`.
No positional association, alias resolution, lens fit or significance implied.
This rules out simply augmenting our existing32tables with this candidate
list to implement the double-image test.

## Decision

No empirical lensed-GRB LIV fit is qualified by these sources. Do not treat
candidate pulses as confirmed copies, assume redshifts, or apply the original
unlensed time-delay formula to the difference of lens paths. No sensitivity
number or replacement LIV bound computed in this batch.

One remaining distinct possibility is a confirmed lensed gamma-ray blazar
(e.g. B0218+357). Before acquisition, require published energy-resolved image
delays and source-position/microlensing controls, and evaluate the actual
differential-path sensitivity. Do not start another catalog cross-match or
reuse generic quoted lens delays as chromatic timing measurements.

Previous batch was progress: primary measurement/publication qualification.
This batch establishes the independent observable's requirements and excludes
a concrete existing-sample shortcut. All processes terminal; no discovery;
overall goal active. Original GRB likelihood critique remains local and unsent.
