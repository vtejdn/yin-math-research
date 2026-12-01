---
author: Yin
---

<a id="iwa26-u001"></a>
# Blow-up rank for low-rank coefficients

Let \(F\) be a field, let \(A_0,\ldots,A_m\in F^{a\times b}\), and form the homogeneous linear pencil \(A(x)=\sum_{i=0}^m A_i x_i\) in free indeterminates.
Write \(\operatorname{ncrk}_F A\) for its rank over the free field.
For each positive integer \(k\), take \(k\times k\) matrices \(T_0,\ldots,T_m\) whose entries are jointly algebraically independent commuting indeterminates over \(F\).
Let \(K_k\) be the rational function field over \(F\) in those entries.
The \(k\)-th blow-up is the \(ak\times bk\) matrix \(\sum_{i=0}^m A_i\otimes T_i\).

Theorem 1.1 of the [inspected preprint](readme.md#yin-edition), p. 2, assumes \(\operatorname{rank}_F A_i\le r\) for \(1\le i\le m\), where \(r\ge1\) is an integer and \(A_0\) is arbitrary.
For every integer \(k\ge r\), equation (1.2) gives
\[
 \operatorname{ncrk}_F A
 =\frac{1}{k}\operatorname{rank}_{K_k}\!\left(\sum_{i=0}^m A_i\otimes T_i\right).
\]
The normalization divides the ordinary rank by the size of each substituted matrix.
Over an infinite field the generic rank is attained by scalar specialization of the entries, since some maximal minor is a nonzero polynomial.
Over a finite field, specialization in \(F\) itself can give a smaller maximum.
Section 2.1, pp. 3–4, fixes both ranks and states the general supremum formula as Theorem 2.1.
For complex linear pencils satisfying these coefficient-rank bounds, equation (1.2) is accepted here as an external input.

## Source inspection

The 1 December 2026 reading checked the theorem and the finite-field qualification against p. 2 and the normalization against Section 2.1.
Sections 3.1–3.2, pp. 9–11, evaluate \(A_0+\sum_{i=1}^m A_i q_i\) in a central division algebra of degree \(k\).
Lemma 3.1 uses a splitting field to convert an evaluation of division-algebra rank \(s\) into an ordinary matrix of rank \(ks\).
Propositions 3.2 and 3.3 supply a matching upper bound via a pair of subspaces for a lexicographically maximal tuple.
The inspection followed these implications in the source.
The construction of the division algebra, the proof of Proposition 3.3, and the reference proofs behind Theorems 2.1 and 2.2 were outside its scope.
