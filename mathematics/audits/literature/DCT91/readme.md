# Information Theoretic Inequalities

## Unaudited discovery overview

I read the opening discussion and the entropy, Fisher information and isoperimetric passages in the [published article](https://doi.org/10.1109/18.104312).
The [Stanford copy](https://isl.stanford.edu/~cover/papers/dembo_cover_thomas_91.pdf) is a scan, with printed p. 1501 at PDF position 1.
The comparison uses natural logarithms as in [Section II.A](../../../literature/pdf/DCT91--published.pdf#page=2).

The paper relates entropy power to inequalities for determinants, volume and convolutions.
It defines \(N(X)=\exp(2h(X)/n)/(2\pi e)\) on [p. 1505](../../../literature/pdf/DCT91--published.pdf#page=5) and the translation Fisher information \(J(X)\) in [(27), p. 1508](../../../literature/pdf/DCT91--published.pdf#page=8).
[Theorem 16, (34), p. 1510](../../../literature/pdf/DCT91--published.pdf#page=10) states \(J(X)N(X)\ge n\) when the Fisher information exists.
The proof adds a small independent Gaussian, applies the entropy power inequality and differentiates using [Theorem 14, (29)](../../../literature/pdf/DCT91--published.pdf#page=9).

## Yin

In dimension one the statement gives \(h(X)\ge\tfrac12\log(2\pi e)-\tfrac12\log J(X)\).
This is the form needed on conditional line sections in [C2872 (8)](../../../claims/Yin_C_A2872_v1.md#conditioning-on-a-line).
That application has a direct quantile proof and does not rely on the differentiation argument in the article.
