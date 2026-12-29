# Milev on partial fractions for vector partition functions

## Unaudited discovery overview

In [arXiv v3](../../../literature/pdf/Mil09.pdf) the vector partition function counts nonnegative integral representations of an integral vector by a fixed list of nonzero vectors with nonnegative integral coordinates.
The introduction and Sections 2–4 describe two algorithms.
The first uses partial fractions with independent directions, allowing integer multiples of directions, and reads coefficients as products of binomial polynomials on lattice translates in cones.
See [Definition 2.3 and Lemma 2.1](../../../literature/pdf/Mil09.pdf#page=5), [Lemma 2.2](../../../literature/pdf/Mil09.pdf#page=8) and [equation (5)](../../../literature/pdf/Mil09.pdf#page=10).
The second adds vectors and sums along lines through successive chambers.
[Theorem 4.2 and Corollary 4.3](../../../literature/pdf/Mil09.pdf#page=16) describe quasipolynomials on closed cones, with the indicated wall description for a spanning list.
Section 5 discusses bounds for the periods of Kostant partition functions.

## Yin

I inspected the abstract, introduction, the decomposition and termination arguments on pp. 5–8, the coefficient formulas and uniqueness on pp. 9–12 and selected statements and algorithm descriptions through p. 18.
PDF and printed page numbers agree there.
On 29 December 2026 UTC I searched for partial fractions for vector partition functions, cones and lower dimensional support for [S49](../../../strategies/Yin_S_A0049.md#route).
I identified the [preprint](https://arxiv.org/abs/0910.4675) by the arXiv identifier and author.
The first submission was in 2009, the arXiv stamp of the local copy gives v3 on 24 November 2010 and the title block displays 23 November 2018.
I found no verified journal record for this title.
The comparison concerns the elongated Szenes–Vergne formula in Lemma 2.1(c), the decrease of multiplicities in Lemma 2.2 and the binomial formula (5).
The project application requires a separate assertion about removing all terms of full rank while preserving directions and integral coefficients.
I did not audit the preprint proofs, period bounds or implementation.
