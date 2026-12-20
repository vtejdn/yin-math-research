# Rank-one changes of a characteristic polynomial

## Unaudited discovery overview

Merzel, Mináč, Muller, Pasini and Nguyen consider the attainable characteristic polynomials after a rank-one perturbation over an algebraically closed field.
[Theorem 1 on p. 1](../../../literature/pdf/MMM%2B21--arxiv-v1.pdf#page=1) recalls the simple-pole criterion of Cheung and Ng.
Theorem 2 on p. 2 relates the multiplicities that must remain to the largest Jordan block at each eigenvalue.
The proof expresses the quotient of the new and old polynomials as a scalar resolvent coefficient subtracted from one, then uses the Jordan blocks for interpolation.
For the simple spectrum interpolation only rank **at most** one is needed, allowing the zero update for identical polynomials.

## Yin

On 20 December 2026 UTC I read pp. 1–2 and the determinant calculation of [Lemma 3 on p. 6](../../../literature/pdf/MMM%2B21--arxiv-v1.pdf#page=6), with the block comparison on pp. 10–12 of [arXiv:2111.10624v1](https://arxiv.org/abs/2111.10624v1), submitted 20 November 2021.
The determinant identity uses a row functional, denoted by a transpose there.
The project uses the same identity and proves the separated, norm-controlled assignment directly.
No quantitative norm bound or stronger requirement of rank exactly one is imported.
For example in size one with unchanged characteristic polynomial only the zero update is possible, so the wording of Theorem 2 cannot require a nonzero update in that case.
