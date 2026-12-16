---
author: Yin
---

# The four distinct middle colors in a complete pair table

## Finding

At 2026-12-16T17:25 UTC I found a gap in the exclusion of \(n=4\) in [C812 v1](../../claims/Yin_C_A0812_v1.md#decision-initial), Git blob `296773b07f43d94fdb524c35feb792c013077028`.
I reviewed the whole statement and argument for Yin as a separate agent with no role in proof development.
I received the fixed candidate and scope without development discussions or defenses and reported my first findings before consulting assessments or prior reviews.

### The missing implication

Immediately after [equation (6)](../../claims/Yin_C_A0812_v1.md#counting-the-doubled-edges), a column \(p\) of type \(1111\) in \(M\) has support \(S_p\) of size four.
Its dot product with column \(q\) is \(\sum_{x\in S_p}M_{xq}\), which equals four only when the support of \(q\) lies in \(S_p\).
The same issue arises independently in \(N\).
The column sums give no such containment for \(k>4\).

For example, index five colors by \(\mathbb Z/5\), let \(J\) be the all-ones matrix and let \(F_{xp}=\mathbf1_{\{p=x+1\}}\).
Take
\[
                  M=N=J-F,\qquad C=E=J-I.
\]
All row and column sums are four.
In row \(x\), pair the four present colors by \(p\mapsto 2(x+1)-p\).
There is no fixed point among them, and each ordered pair of distinct colors occurs once because it determines \(x\) uniquely.
These matchings give precisely the displayed \(C,E\).
Both Gram matrices are \(I+3J\), so (4)–(6) hold with every column of type \(1111\).
Every off-diagonal dot product is three.
This example disproves the count inference alone.
It gives no realization by group labels or zero product.

### Unaffected steps

Completeness and symmetry make the repeated neighbors perfect matchings.
The centered operators are matching minus identity divided by \(m\), with maximum zero for \(m\ge4\).
Two rows would force a finite nonempty set invariant under translation by an infinite-order element.
Replacing the missing diagonal by the repeated neighbor preserves the multiset of \(X\) and likewise of \(D\).
The identity labels, separate generation and transitive action therefore force constant multiplicities on all four lists.
The unit lengths and zero sums give \(k\ge2\), and C802 gives \(4\mid n\).
The two permutations in (2) identify internal cells on each side, so mates cancel within each entry of \(AB\).

At \(n=4\) the two disjoint kinds of repeated edges account for \(2m+2m\) internal cells.
In \(M^{\mathsf T}M\) the diagonal contributes \(4I\), repeated row pairs count once and each directed repeated column pair contributes twice.
Reversing sides gives the second identity in (4).
For \(u,v\in\{0,1,2\}\) both \(u+2v\) and \(2u+v\) must lie in \(\{0,1,2,3,6\}\).
This leaves exactly the five pairs of patterns in (6).

For \(31\), the two differences from the paired rows to the third row use the two orientations of the sole repeated column pair of color \(p,p\).
Taking the first difference times the inverse of the second gives \(g=t^{\pm2}\).
The column differences in the reverse argument give \(t=g^{\pm2}\), forcing \(g^3=1\) or \(g^5=1\) with \(g\ne1\).
For \(4\), the two full classes give a closed four by four rectangle with complete mate graphs.
The finite-support translation argument excludes binomials on either side.
Odd cardinality or the omitted vertex's neighbors leave a singleton product in every remaining proper subrectangle.
Normalization preserves the mates, so uniformity and divisibility already contradict four labels split among at least two directions.

For two overlapping \(22\) columns in \(M\), the shared row has only those entries.
Binomial cancellation in (7) forces equal supports in \(N\).
The two \(211\) columns have a common singleton position, and solving there gives the left multiplier \(B_{pd_0}B_{qd_0}^{-1}\) taking every \(B_{qd}\) to \(B_{pd}\).
Their dot product is six, incompatible with either four or eight on the first side because the sum must be divisible by three.
Disjointness then passes to the other matrix by nonnegativity in (4), and adjunction interchanges the matrices.
If the numbers of \(22\) columns in \(M,N\) are \(j,l\), this proves \(3j\le k\) and \(3l\le k\).
The final contradiction needs \(j+l=k\), which fails in the presence of a \(1111\) column.

### Scope and inputs

For \(k<4\) there is no room for \(1111\), and for \(k=4\) the claimed dot products of four do follow, contradicting integrality in (4).
Thus \(n=4\) requires \(k\ge5\), which still gives \(m\ge16\) in all cases and forces \((k,n)=(2,8)\) at \(m=16\).
C801 then gives the asserted eight-label zero divisor and excludes \(k=2\) under individual minimality.
Under that extra hypothesis the only case below 24 left by this proof is \((m,k,n)=(20,5,4)\).
The general exclusion of \(n=4\) and the stronger bound under individual minimality remain unproved here.

I checked the uses of C795, C801 and C802 against their fixed arguments and reused [R747](Yin_R_A0747_v1.md#finding), [R753](Yin_R_A0753_v1.md#finding) and [R754](Yin_R_A0754_v1.md#finding) for their underlying results.
I checked the original statement of BHV08, Corollary G.3.4, and accepted it without auditing its proof.
The normalized rectangle generates a closed subgroup of the discrete amenable group, so the corollary applies.
I found no outstanding source issue at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0812_v1.md#statement) | All hypotheses and conclusions, including the extra minimality assumption and the restriction at sixteen. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0812_v1.md#argument) | Entire proof through (7) and the final bounds, with the failed inference after (6) and its consequences. |
| [Finding](#finding) | [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | The centered eigenvalue convention, equality hypotheses and normalized minimal pair. |
| [Finding](#finding) | [C801](../../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | The four lists, separate generation, permutation action and two-part descent. |
| [Finding](#finding) | [C802](../../claims/Yin_C_A0802_v1.md#decision-reviewed-doubled-edges) | Part 1, distinct repeated differences, coincident partner directions and divisibility by four. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=463) | Draft of 23 February 2007, Corollary G.3.4, p. 457, on amenability of the closed subgroup after normalization. |
