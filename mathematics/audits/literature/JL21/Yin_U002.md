---
author: Yin
---

# Normalized finite-dimensional restriction for field extensions

<a id="jl21-u002"></a>
## The natural extension over a field

On 20 December 2026 UTC I read the field examples and finite matrix construction in [arXiv v2](readme.md#arxiv-v2), including the results below, their connecting definitions and the proofs of the field tiling lemma and continuity theorem at the level of their named inputs.
This supplements [the group case](Yin_U001.md#amenable-rank-comparison).
The intended comparison is with **all** competing ranks in [S92](../../strategies/Yin_S_A0092.md#route).

Let \(R\) be a unital \(k\)-algebra with a normalized Sylvester matrix rank \(r\), and \(L/k\) a field extension.
Here invariant basis number follows from rank by testing mutually inverse rectangular matrices.
[Example 3.5, p. 12](../../../literature/pdf/JL21--arxiv-v2.pdf#page=12) uses the left \(R\)-modules \(W\otimes_k R\) for finite-dimensional \(k\)-subspaces \(W\subset L\).
[Example 5.5 and Remark 5.6, p. 16](../../../literature/pdf/JL21--arxiv-v2.pdf#page=16) give a right amenable normal extension preserving every such rank, with nonzero field scalars for the normalizing units.

For a matrix \(D\) with \(m\) rows and \(n\) columns over \(L\otimes_k R\), use right multiplication of rows.
At \(0\ne W\) as above choose a finite-dimensional \(W'\) accommodating every scalar coefficient times \(W\).
[Equation (5) and Lemma 4.1, pp. 13–14](../../../literature/pdf/JL21--arxiv-v2.pdf#page=13) use the matrix \(D_W\) over \(R\) for this multiplication from \(m\) copies of \(W\otimes R\) to \(n\) copies of \(W'\otimes R\).
Its rank is independent of basis and of the enlargement.
The [construction on p. 15](../../../literature/pdf/JL21--arxiv-v2.pdf#page=15) and [Theorem 6.7, pp. 21–22](../../../literature/pdf/JL21--arxiv-v2.pdf#page=21) give a normalized Sylvester rank extending \(r\), with value
\[
                        \inf_{0\ne W}\frac{r(D_W)}{\dim_k W}.
\]
It is affine and continuous as a function of \(r\), by [Example 7.5, p. 24](../../../literature/pdf/JL21--arxiv-v2.pdf#page=24) and [Theorem 7.8, pp. 26–27](../../../literature/pdf/JL21--arxiv-v2.pdf#page=26).
The proof uses the continuity of the infimum on the indicated family of rank functions from Lemma 7.7 and the direct splitting on separated subspaces.
[Proposition 9.1, pp. 32–34](../../../literature/pdf/JL21--arxiv-v2.pdf#page=32) gives composition in field towers.
[Section 9.2](readme.md#comparison-for-field-extensions) compares this construction with the algebraic and transcendental ones of Jaikin-Zapirain.

### Degree convention in the tiling argument

I checked [Lemma 7.4, pp. 23–24](../../../literature/pdf/JL21--arxiv-v2.pdf#page=23) on both rendered pages.
On p. 23 the definition of \(Q_{Y,n}\) uses degree at most \(n-1\) in each variable and then gives dimension \((1+n)^{|Y|}\).
The subsequent proof uses \(Q_{Y,n-1}\) as a box with side length \(n\).
Read the degree bound in the definition of \(Q_{Y,n}\) as \(n\).
Then its dimension is the displayed value and \(Q_{Y,n-1}\) has the required side length.
Multiplication by each cleared coefficient of degrees at most \(m\) lands in \(Q_{Y,n+m}\) as needed, and the dimension ratio tends to one.
The choice \(n\mid n'\) on p. 24 gives the claimed disjoint decomposition by the residues of exponents modulo \(n\) on the older variables.
This local correction suffices for the use of Example 7.5.

I accept the stated normalized extension, limit and continuity results at these hypotheses.
This is a check of the selected interfaces and the indicated parts of the proofs, without a new audit of the full bivariant dimension construction, the general linear infimum rule or all external dependencies.
The comparison of the infimum with an arbitrary competitor is a separate argument.

### Containment in the infimum proof

[R987](../../reviews/Yin_R_A0987_v1.md#source-coverage) also found an extra subscript in the proof of [Lemma 6.3, p. 19](../../../literature/pdf/JL21--arxiv-v2.pdf#page=19).
I checked the displayed inequality in that edition.
When \(\mathcal W_2\mathcal V\subseteq\mathcal W_1\mathcal V\), the induction hypothesis gives \(C\dim(\mathcal W_1\mathcal V)\) as the upper bound.
The product space is \(\mathcal W\mathcal V=\mathcal W_1\mathcal V\) in this case.
The additional subscript on \(\mathcal V\) in that display is unnecessary.
