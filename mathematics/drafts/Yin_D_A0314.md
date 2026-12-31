---
author: Yin
---

# Can the coset transfer work for unbounded free group coefficients?

On 31 December 2026 UTC I continued A0006 v2 on S49.
The square summability used in D312 and D313 can be lost when inverting even a simple group binomial.
Use the following argument without taking any Fourier coefficients of unbounded operators.

## From the actual equality to a support condition

Suppose \(F\le G\) is finitely generated free, \(x\in D_F\), and
\[
                       x\in\sum_{j=1}^m g_j U_{H_j}.
\]
On \(W=\mathbb Z^{(I)}\rtimes G\) with \(I=\bigsqcup G/H_j\), put \(t_j,s_j\) the lamps at \(g_jH_j,H_j\).
This is a commuting, infinite order version of the lamps in C1928.
The maps \(T_j X=t_j X s_j^{-1}\) commute, and \(T_j\) fixes \(g_j U_{H_j}\).
Therefore \(\prod(1-T_j)x=0\) in the affiliated algebra.
All terms belong to the division closure over the subgroup with quotient \(F\) instead of \(G\).

Use the embedding of this last division ring into Malcev–Neumann series over a two-sided ordering of \(F\), with coefficient field the ordinary rational functions of the commuting lamps and the specified permutation action.
Only the free quotient and abelian kernel enter.
The series of \(x\) has scalar coefficients, by uniqueness on the embedded free group.
Each coefficient at \(w\) satisfies
\[
                   \widehat x(w)\prod_j(1-t_j(w\cdot s_j)^{-1})=0 .
\]
Thus the formal support lies in the union of the intersections \(g_j H_j\cap F\).

## From formal support to actual pieces

For the forward assertion one can use the Connes operator of Lauve and Reutenauer, or directly project the space of well-ordered series onto words ending in a specified letter.
Every group element acts by left multiplication with finite-rank commutator with that projection, by looking at the finitely many cancellations which change the last letter.
This property passes to inverses in the skew field.
The rectangular blocks used in C2743 therefore give a recognizable series on reduced words.

Use C2742 and transfer each piece to a finitely generated part of the corresponding subgroup of \(F\), keeping injectivity on its nonzero words.
Its group support is still well ordered up to a left translation.
Use a minimal linear representation of the recoded word series.
Every matrix coefficient is a finite linear combination of shifts by fixed prefixes and suffixes.
Consequently the images of their supports are well ordered and have a uniform finite bound on the number of contributing words, since the nonzero words before the shift have distinct labels.
The formal sum of matrix products times their labels is thus defined in the subgroup skew field.
Telescoping gives the inverse of the finite matrix \(I-\sum_s M_s\rho(s)\), so elimination gives division rationality on that subgroup.
The original element is the sum of those pieces in the formal division ring, hence also for the actual affiliated operators.
This would allow one arbitrary remaining coset and all other summands arbitrary free rational elements, with no boundedness hypothesis, in the relation transfer of D313.
