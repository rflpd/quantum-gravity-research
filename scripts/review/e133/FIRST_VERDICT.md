# E133 isolated first verdict

**Conditional pass.** Write c=πa, p=2π, T=B(1/2) exp(−8c). For each sign separately at every integer j≥168, let Q be the number of primary copies in the open window divided by exp(2cD)/D. My uniform bounds are

    5505.68 − 3827.59 T < Q < 537402826 + 6127787 T.

In particular **5500 < Q < 538000000** suffices if B(1/2) ≤ 10^54, since exp(8c)>2×10^57. The permitted section names the E4 diagonal estimate without specifying its value. I have not independently verified that input. A sufficient alternative if the spectrum has t≥1/8 for all primaries follows from diagonal S. With P the primary sum, P(.5,.5) ≤ 2 exp(4c) + 2 exp(−3π/8) P(.5,.5), hence P(.5,.5)<10^30. This extra gap is not inferred from E48.

## Reconstruction

Use E48 positivity, t≥|J|, integer modes, reduced partition function and S transformation. For Fourier coordinate u, the direct vacuum exp(c(l+y))(1−exp(−pl))(1−exp(−py)) has only modes 0,±1. At fixed spin the smaller shifted weight is v=δ/2. Thus M(R)=D exp(−cD) C_j(R) equals the sum over copies of D exp(−2cD) exp(−π(R+d)δ), since pj=cD². Swap chiral labels for negative spin.

For l=s²z, z=1−isw, y=R+iu, u=s³w, the dual Jacobian gives D s³/s=1 after removing √z√y. Exactly c/l−ipju−cD=−cw²/z. Conjugation gives twice the real half integral. Both dual null factors have modulus ≤2. On |w|≤2 the discarded left exponential has modulus ≤exp(−pD/(1+4/D)), giving E48's 2A error by length four. On 2≤|w|≤√D use w²/2≤Re(w²/z) and integrate the two Gaussian tails using w/2≥1. Beyond √D use D/2 and total length ≤D^(3/2).

For the dual primary error Re(1/l)≥1/L and Re(1/y)≥1/H. Positivity and real S bound the sum by √(LH)[exp(c(L+H))+B(1/2)] since L,H≥1/2 and the real vacuum is positive. Multiply by D exp(−cD)√(D/R) and use L≤GD to recover E48. The exponential rates c/2, c(1−G), c exceed the respective logarithmic polynomial derivatives 3/(2D), 2/D, 2/D at and above eight. D/(1+4/D) increases. All errors therefore cover the join through infinity.

## Interval test

With a₁=exp(−πh/12), b=exp(−2πh), the filtered moment is (a₁+b)M₁−a₁bM₀−M₂. Outside the open window every term is nonpositive, including zeros at both boundaries. Inside, maximize x^n(a₁−x)(x−b) with n=6+d/h at the strip's smallest d since x<1. The larger root of (n+2)x²−(n+1)(a₁+b)x+na₁b=0 is the sole interior maximum. Divide the filtered lower bound by that peak. For the upper bound multiply M₀ by exp(2π(R₀+d)) at the strip's largest d.

Independent 100-bit Arb rectangles cover s from 0 through 1/√8 and w from 0 through 2 including edges. Absolute errors enter with unsigned coefficients. At 32×1024 I get Q>5272.17−3817.79T and Q<539603638+6127787T. At 64×4096 the filtered moment exceeds 116.5648−74.9924T and M₀<3011.523+34.234T. Taking extrema after stripwise conversion gives the headline bounds. Replay from project root with the supplied PYTHONPATH using

    python -c 'from scripts.review.e133.review import main; main(64,4096)'

Only the quota rules and tools, review instructions, neutral brief, E48 section and python-flint were used. E48's formulas are shared inputs. No linked derivations, author code, other project research or external sources were consulted. No claim of existence of a physical spectrum or of distinct dimensions.
