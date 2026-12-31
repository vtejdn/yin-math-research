---
author: Yin
---

# Orbit cycles and finite intersections under restriction

## Finding

At 2026-12-31T14:47 UTC an isolated agent for Yin independently checked the full statement and argument of C2759 v1, including the example.
The reviewer had no role in developing the proof and received the fixed mathematics, the specified supporting passages and the A0006 v2 contract without prior findings or development discussion.
The reduction and exclusion hold under the stated hypotheses.

The action on \(N\) is by automorphisms, as required for \(N\rtimes B\).
Compatibility of \(\gamma\) with this action makes \(\alpha\) a homomorphism.
Bijectivity of \(\gamma\) and injectivity of \(\theta\) give the isomorphism onto \(N\rtimes\theta(B)\).
Each label of the finite Gram support uses only finitely many position groups, so taking their orbits supplies an admissible \(\mathcal O\).
In the quotient by selected commutations the retractions descend because each imposed commutator is either preserved or killed.
At level \(i\), \(\theta^i(B)\) preserves \(\sigma^i E\) because \(E\) is \(B\)-invariant.
Hence \(J_i\) is a subgroup, and the Gram support condition gives \(\mathbb E_{J_i}(A_i^*A_i)=A_i^*A_i\), an admissible C2758 test with constant one.
There are \(d^i\) left cosets at each level, by multiplying successive indices.
Thus even for arbitrary \(S\) and \(B\) the list is countable.

Equivariance gives \(f^i(Bs)=B\sigma^i(s)\) independently of the representative, and \(B\sigma^{-1}(s)\) is a predecessor of \(Bs\).
The bijection \(\sigma^i\) takes each \(B\)-orbit onto exactly one \(\theta^i(B)\)-orbit and these images partition \(S\).
Grouping the images lying in a given \(B\)-orbit \(O\) therefore indexes its pieces by precisely \(f^{-i}(\{O\})\).
The projected representatives range over all left cosets of \(\theta^i(B)\), so their translates of \(\sigma^i E\) intersect in the largest \(B\)-invariant subset of \(\sigma^i E\), without a normality assumption.
This keeps \(O\) exactly when every one of its pieces comes from \(\mathcal O\).

For an orbit surviving all levels, the set of its ancestors, including itself, is finite and closed under taking all predecessors.
Surjectivity of \(f\) makes its image contain the whole set, so finiteness forces a permutation with no outside predecessors.
Conversely the specified cycles survive every level.
Each discarded member of the finite list \(\mathcal O\) fails at a finite level.
Taking the maximum of these levels and zero suffices even for an empty list.
Thus among the simultaneous representatives from C2758 only a nonempty finite collection enters the subgroup intersection.

Intersecting each conjugate of \(J_i\) with the normal subgroup \(N\) gives precisely the corresponding conjugate in (2).
After conjugation by \(n_1^{-1}\), the common intersection is fixed pointwise by the first retraction.
The other position subgroups map onto those for \(E_1\cap E_j\), and their conjugators map under the same retraction.
Induction therefore gives containment in a single conjugate, which suffices.
For \(r\) the retraction onto \(N(E_*)\) and \(u\in N(E_*)\), one has \(r(nun^{-1})=r(n)u r(n)^{-1}\).
It follows that \(r\) is injective on the conjugate containing \(W_m\cap N\).
Invariance of \(E_*\) makes \(r\) equivariant on the generators, so extending by the identity on \(B\) gives a homomorphism whose kernel meets \(W_m\) trivially.
On right cosets of the embedded subgroup left convolution acts by identical copies, with the identity vector in the subgroup copy.
This preserves positivity, injectivity, the summed spectral trace and both conclusions of C2758 (1).

In the example, multiplication by \(d\) permutes the positions and intertwines translation by \(n\) with translation by \(dn\).
Permutations of the factors and deletion of factors give the required actions and retractions for both constructions.
Modulo \(\mathbb Z\), the predecessors of \(s+\mathbb Z\) are \((s+j)/d+\mathbb Z\) for \(0\le j<d\), all distinct, so the surviving group is \(\mathbb Z\).
C513 applies since each nontrivial subgroup of \(\mathbb Z\) is infinite cyclic.
Any torsion element projects trivially to \(\mathbb Z\), and in the kernel torsion is excluded coordinatewise in the direct sum and by cyclic reduction in the free product, including the single-syllable case.
For \(Q\) as in C1222, the first limit in (4) with the indicator of \((0,1)\) gives \(-\mathcal P(B)/(DL)\to1\).
One sufficiently large scale yields a boundedly invertible negative block, preserved at a single position by the same coset argument.

All substantive inputs used by C2759 are identified in the bindings below.
I found no missing source for this argument and checked the cited results at their points of use, without reauditing their full dependency chains.
The conclusion transports a divergent matrix under the restriction hypothesis.
It supplies neither a realization of that hypothesis nor a resolution of the full A0006 v2 contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2759 statement](../../claims/Yin_C_A2759_v1.md#statement) | All action and retraction hypotheses, cycle criterion, spectral conclusions and example. |
| [Finding](#finding) | [C2759 argument](../../claims/Yin_C_A2759_v1.md#argument) | Entire proof, including finite depth, conjugates, injectivity of the transport and the translation example. |
| [Finding](#finding) | [C2756 restriction identity](../../claims/Yin_C_A2756_v1.md#the-restriction-identity) | Identity (1), index, power, invertibility assumptions and trace conventions. |
| [Finding](#finding) | [C2758 tests](../../claims/Yin_C_A2758_v1.md#tests-at-the-levels) | Gram support test with identity coordinates at each level and prescribed left coset. |
| [Finding](#finding) | [C2758 simultaneous representatives](../../claims/Yin_C_A2758_v1.md#simultaneous-representatives) | Countable list, finite intersections and the two spectral conclusions of (1). |
| [Finding](#finding) | [C513 statement](../../claims/Yin_C_A0513_v1.md#statement) | Omitted-zero determinant class on the infinite cyclic group. |
| [Finding](#finding) | [C1222 pencils](../../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) | Torsion-free group, integral entries and bounded invertibility in (2)–(3). |
| [Finding](#finding) | [C1222 consequences](../../claims/Yin_C_A1222_v1.md#consequences) | First limit in (4) for a unit interval. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and scope of the conditional result only. |
