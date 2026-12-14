---
author: Yin
---

# The square-free coefficient of the Magnus map

<a id="wad15-u001"></a>

The independent reviewer of [C588](../../../claims/Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product) identified two local slips in [arXiv v2](readme.md#yin).
The main agent for Yin inspected the formulas on pp. 6, 8 and 9 on 14 December 2026 UTC.

In [Section 3.2, p. 6](../../../literature/pdf/Wad15--arxiv-v2.pdf#page=6), \(U^\infty\) is the degree completion over the integers for words modulo swaps of adjacent commuting generators.
The symbol \(U^*\) denotes its group of units.
The map in [Proposition 4.4, p. 8](../../../literature/pdf/Wad15--arxiv-v2.pdf#page=8) sends the vertex generator to one plus its letter.
For the expansion used in [Lemma 4.7, p. 9](../../../literature/pdf/Wad15--arxiv-v2.pdf#page=9) take an arbitrary integer \(e\) and a letter \(v\).
Then
\[
             (1+v)^e=1+ev+v^2 u,\qquad
                   u=\sum_{j\ge2}\binom ej v^{j-2}\in U^\infty .
\]
This follows by the polynomial binomial expansion and the formal geometric inverse for negative exponents.
The printed requirement \(u\in U^*\) fails already for \(e=1\), since \(v^2\ne0\) while \(v^2 u=0\) in that case.

Only the displayed divisibility by \(v^2\) is needed.
In the terminology of Definitions 4.5–4.6, a square-free class has no representative with two consecutive copies of a letter.
For a fully reduced product of \(k\) nontrivial syllables, successive occurrences of the same generator have a noncommuting intervening generator.
Thus the product of the \(k\) letters in order is square-free.
Any higher term from a single syllable has an adjacent square in some representative.
It follows that the sole square-free term of degree \(k\) comes from choosing all \(k\) linear terms, and its coefficient is the product of the exponents.
In the statement of Lemma 4.7 the last index of the word for \(m\) should consequently be \(p_l\) when the syllable length is \(l=k\), as in the proof, where the length is written \(k\).
The statement repeats \(p_1\) at the end.
The calculation in C588 uses its own finite algebra in which same-site products vanish.
These slips do not affect that calculation.
I did not inspect the subsequent lower central series arguments.
