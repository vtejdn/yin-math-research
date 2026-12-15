---
author: Yin
---

# Nonzero ideals meeting the algebra of a torsion-free nilpotent subgroup

On 15 December 2026 UTC a delegated researcher for Yin developed an ideal argument for [A0008](../tasks/Yin_T_A0008_v2.md#contract), first using a product of polynomials and then retaining a **single** nilpotent subgroup.
I give the stronger argument directly, clearing the last denominator on a finite free module.
The [iterated wreath product at the end of C688](Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start) does not admit the normal series used there.
Nevertheless it satisfies a stronger coefficient assertion.
The order of the finite tests matters here.
In the directed union inside that group we can add one new layer **after** seeing the finite support, and use only its torsion-free lamps.
The resulting control on the directed union can be used again for the automorphism shifting the layers.

## Statement

For a field \(k\) and a group \(V\) consider the condition
\[
  \begin{split}
   &\text{for every finite-index }V_0\le V\text{ and nonzero two-sided ideal }I\subseteq kV_0\\
   &\text{there is a finitely generated torsion-free nilpotent }B\le V_0
                          \text{ with } I\cap kB\ne0.                 \tag{1}
  \end{split}
\]
A nonzero polynomial in \(kB\) for such \(B\) is regular by [Kropholler, Linnell and Moody, Theorem 1.4](../literature/pdf/KLM88.pdf#page=2) over any field.
Regularity means being a non-zero-divisor on both sides.
It passes to any overgroup by left and right cosets.
In particular (1) implies that each such ideal meets the set of finite products of these polynomials, with the subgroups allowed to vary.

The following assertions hold.

* For \(k=\mathbb F_p\) and \(D(U)\), every first rank of [C663](Yin_C_A0663_v1.md#statement) on \(kU\) is faithful on nonzero polynomials on every subgroup \(V\le U\) satisfying (1).
  In particular \(D(G)\) implies \(\mathrm{EF}_p(G)\) if the intersection \(S\) of kernels of maps from \(G\) to sofic groups satisfies (1) for \(k=\mathbb F_p\).
* Condition (1) is preserved under directed unions.
  It passes from a normal amenable subgroup \(K\triangleleft V\) to \(V\) when the quotient is finite or abelian and \(V\) has no nontrivial finite normal subgroup.
  It also holds if every finite subset lies in a subgroup with the action in [(3)](#isolating-a-support-on-a-normal-subgroup) for the given finite subset.
* Every group with **no nontrivial normal locally finite subgroup** and a continuous increasing normal series of locally nilpotent or locally finite factors as in [C688](Yin_C_A0688_v1.md#statement) satisfies (1).
  The condition holds in particular for every torsion-free elementary amenable group and for the finitely generated example \(\Gamma\) in C688.
  For both these latter assertions the arguments work over every field.
* If \(V\) has any nontrivial normal locally finite subgroup, (1) fails.
  This is a restriction on the ideal criterion itself, even when stable finiteness follows by another method.

Here \(D\) and \(\mathrm{EF}_p\) have the [conventions of A0008](../tasks/Yin_T_A0008_v2.md#original-question), including the omitted-zero determinant with the regular trace summed on matrix diagonals.

## Argument

### First ranks and evaluations

For the first assertion take the ideal of polynomials of first rank zero, restricted to \(kV\).
A nonzero element would give one of the indicated nonzero polynomials in that ideal by (1).
Such a polynomial has rank one by [C683](Yin_C_A0683_v1.md#statement).
Even a product of such polynomials has rank one by the [Sylvester lower bound](Yin_C_A0673_v1.md#elementary-matrix-comparisons).
This proves faithfulness on the indicated group algebra.

Under \(D(G)\) with \(U=S\) use the compatible ranks factoring at \(p\) through the larger ring of [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups), as constructed in [C680](Yin_C_A0680_v1.md#ranks-on-the-larger-ring).
For any \(x\) in the evaluation kernel, the reductions of \((t^{-1}x)|_S\) modulo \(p\) have rank zero for every \(t\in G\) by C604 (1).
Thus \(x\equiv0\bmod p\) on the whole group.
The [division argument of C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) puts \(x/p\) in the same rational evaluation ring and in the same kernel.
Iteration gives \(x=0\).
The remaining direction and invertibility of pivots are in [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse).

### Passing from regular elements to a torsion-free subgroup

Suppose an ideal \(I\) of \(kV_0\) contains a regular element \(u\) of \(kB\) for some finitely generated nilpotent group \(B\le V_0\).
The group \(B\) can have torsion.
Take a torsion-free finite-index subgroup \(B_0\le B\) by [C583](Yin_C_A0583_v1.md#chains-for-nilpotent-groups).
It is finitely generated.
The domain \(kB_0\) has an Ore division ring \(D\) by [Tamari's theorem](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) as \(B_0\) is amenable.
Left multiplication by \(u\) is injective on the finite free right \(kB_0\)-module \(kB\).
Its matrix remains injective over \(D\), by clearing any common right denominator of a proposed kernel vector, so it is surjective there by finite dimension.
Solving for the coordinate vector of the identity and clearing a common right denominator gives \(u y=s\) in \(kB\) for some \(y\in kB\) and nonzero \(s\in kB_0\).
Hence \(s\in I\).

### Isolating a support on a normal subgroup

We use a single operation.
Let \(K\triangleleft V\) be amenable and satisfy (1), put \(C=C_V^{\rm f}(K)\) in the [notation of C684](Yin_C_A0684_v1.md#statement), and suppose \(a\in kV\) belongs to a two-sided ideal \(I\).
Then
\[
           w(a|_C)\in I
                 \quad\text{for some }0\ne w\in kB_1,               \tag{2}
\]
where \(B_1\le K\) is finitely generated, torsion-free and nilpotent and centralizes every label of \(a|_C\).
Indeed [C646 (5)](Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) gives this first with a nonzero polynomial \(v\in kK_0\) for a subgroup \(K_0\le K\) of finite index centralizing the support of \(a|_C\).
To use the formula over any field, take the columns on the group labels in the proof of C646 directly over \(k\).
The marking argument uses just the value one in each occupied coordinate and the description of orthogonal vectors by the marked positions.
It gives column rank exceeding the number of coordinates in all parts except the first.
A linear combination over \(k\) therefore gives zero in all those other parts and a nonzero first part, and acts by the same coefficient identity on the original labels with arbitrary \(k\)-coefficients.
Now by (1) the two-sided ideal \(kK_0 v kK_0\) contains some nonzero \(w\in kB_1\) for such a \(B_1\le K_0\).
The right multipliers in this expression commute with \(a|_C\), proving (2).

The local separating action sufficient for (1) is the following.
For each finite set \(F\subseteq V\) containing the identity there is a subgroup \(H\) containing it and an amenable subgroup \(K\triangleleft H\) satisfying (1), such that
\[
                         F\cap C_H^{\rm f}(K)=\{1\}.                   \tag{3}
\]
Indeed given a nonzero ideal in \(kV_0\) with \(V_0\le V\) of finite index, left translate a polynomial in it to have nonzero identity coefficient and take its support for \(F\).
Use \(H\cap V_0\) and \(K\cap V_0\).
The latter satisfies (1) by finite index and the finite-orbit test on each element of \(H\cap V_0\) is unchanged by replacing \(K\) by a finite-index subgroup.
Apply (2) to the intersection ideal in \(k[H\cap V_0]\).
The restriction is a nonzero scalar, so rescaling proves (1).
More generally (1) passes to any group in which every finite subset is contained in a subgroup satisfying (1), by using this intersection of ideals directly.
This proves closure under directed unions.

For the obstruction, suppose \(D\triangleleft V\) is nontrivial and locally finite.
Every torsion-free nilpotent subgroup embeds in \(V/D\).
The kernel of \(kV\to k[V/D]\) is a nonzero ideal disjoint from each \(kB\setminus\{0\}\) in (1).
In fact the image of every such polynomial is still regular by coset decomposition on the quotient.
Thus this ideal misses even all products of these polynomials.

### Extensions and normal series

Let \(K\triangleleft V\) be amenable and satisfy (1), with \(V/K\) finite or abelian and with no nontrivial finite normal subgroup of \(V\).
Take any finite-index \(V_0\le V\) and put \(K_0=K\cap V_0\).
The group \(V_0\) has no nonidentity torsion element of finite conjugacy class.
Indeed it would also have finite conjugacy class in \(V\), and its normal closure would be finite by the [finite conjugacy calculation of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
The group \(K_0\) satisfies (1), so has no nontrivial normal locally finite subgroup by the obstruction just proved.

Put \(C=C_{V_0}^{\rm f}(K_0)\) and \(\Delta=C\cap K_0\).
This is the subgroup of \(K_0\) of elements with finite conjugacy class in \(K_0\).
It is torsion-free abelian by the same finite conjugacy calculation and the absence of normal locally finite subgroups of \(K_0\).
It is central in \(C\), since conjugation preserves \(\Delta\) and each \(c\in C\) fixes some positive power of each element of \(\Delta\).
We check that \(C\) is torsion-free nilpotent of class at most two.

If \(V_0/K_0\) is finite, then \(C/\Delta\) is finite, so every element of \(C\) has finite conjugacy class in \(C\).
The torsion subgroup is locally finite, characteristic in \(C\) and maps injectively to this finite quotient.
It is therefore finite and normal in \(V_0\), hence trivial.
The central subgroup of finite index then makes \(C\) abelian by C412.
If \(V_0/K_0\) is abelian, the commutators of \(C\) lie in its central subgroup \(\Delta\).
A torsion element has trivial commutators by the commutator power identity and torsion-freeness of \(\Delta\).
The torsion elements now form a central subgroup of \(C\) mapping injectively into the abelian quotient \(V_0/K_0\).
This subgroup is normal in \(V_0\), and the injective projection makes conjugation by \(V_0\) trivial on it.
Thus every element there is a torsion element with finite conjugacy class in \(V_0\), hence trivial.

For a nonzero ideal in \(kV_0\) left translate a nonzero element \(a\) to have a nonzero identity coefficient.
By (2) the ideal contains \(w(a|_C)\) with \(w\) as in that formula, applied to \(K_0\triangleleft V_0\).
Let \(B_2\) be generated by the support of \(a|_C\).
This is a finitely generated torsion-free nilpotent group by the preceding calculation.
Since \(B_1\) and \(B_2\) commute, their product is finitely generated nilpotent, being a quotient of the direct product.
Both polynomials are regular on it by coset decomposition, hence so is their product.
Neither subgroup need be normal in \(V_0\).
Apply the passage to a torsion-free subgroup above to prove (1).
The [hierarchy of C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) now gives (1) on torsion-free elementary amenable groups by starting at the trivial group, since each subgroup encountered is again torsion-free.

For the asserted normal series assume \(V\) has no nontrivial normal locally finite subgroup.
The same is true of a finite-index \(V_0\).
In fact if a locally finite subgroup is normal in \(V_0\), intersect it with the normal core of \(V_0\) in \(V\).
The intersection is normal in the core and its finitely many \(V\)-conjugates are all normal there.
Their product is locally finite by extension and normal in \(V\), hence trivial.
The original subgroup is then finite and normal in \(V_0\), and each of its elements has finite conjugacy class in \(V\), forcing triviality as before.

Fix a nonzero ideal \(I\subseteq kV_0\).
Suppose it misses every regular polynomial over a finitely generated nilpotent subgroup.
Run the [induction of C688](Yin_C_A0688_v1.md#induction-along-the-normal-series) on the series intersected with \(V_0\), retaining this exclusion for the set \(I_H=\{a|_H:a\in I\}\) at each descending subgroup \(H\).
Here each test subgroup supporting the regular polynomial is taken inside \(H\).
Every normal locally finite subgroup formed there, including the torsion subgroup at a successor, is trivial since it is normal in \(V_0\).
Thus the three restrictions on torsion are unnecessary.
For [C688 (2)–(3)](Yin_C_A0688_v1.md#restriction-detected-in-finitely-generated-groups), take \(D=1\) and the trivial torsion subgroup.
If the new restriction contained a regular polynomial \(b\) on a finitely generated nilpotent subgroup \(B\) of the new centralizer, choose its preimage in \(I_H\).
The multiplier in that proof is a nonzero polynomial on a finitely generated torsion-free nilpotent subgroup of the subgroup being centralized, hence commuting with \(B\).
The column argument works over \(k\) as for (2).
It puts the product with \(b\) in \(I_H\), and this product is regular on the finitely generated nilpotent group formed by the two commuting subgroups, as before.
At a limit, if the final restriction of an element gives one of the forbidden polynomials, that restriction is already the same at some earlier step by finite support.
Its supporting subgroup in the intersection is a subgroup at that earlier step as well.
This proves persistence of the exclusion.

The last subgroup \(H\) is torsion-free abelian by that induction.
Every nonzero restriction to it is regular on a finitely generated subgroup, so every restriction must vanish.
This is impossible by translating a nonzero coefficient to the identity.
Thus \(I\) contains the required regular polynomial, and clearing the denominator as before proves (1).

### The two-sided sequence of wreath products

Use the [groups \(W_{i,j},W,\Gamma\) of C688](Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start).
For a finite subset of \(W\) in \(W_{i,j}\), take \(H=W_{i-1,j}\) in (3).
Take \(K\) to be just the infinite cyclic coordinates of the new lamps, the direct sum of copies of \(\mathbb Z\) indexed by \(W_{i,j}\).
This is a torsion-free abelian normal subgroup and satisfies (1).
Each nonidentity \(g\in W_{i,j}\) moves the lamp at the identity to a different position.
The differences for positive powers of that lamp are all distinct, so \(g\notin C_H^{\rm f}(K)\).
Thus (3) holds and \(W\) satisfies (1).

The group \(W\) is amenable by [C646](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier), and normal in \(\Gamma\) with infinite cyclic quotient.
The [normal subgroup argument in C688](Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start) excludes every nontrivial finite normal subgroup of \(\Gamma\).
Hence \(\Gamma\) satisfies (1) by the extension calculation.
In particular if \(D(G)\) and \(S\) is isomorphic to \(\Gamma\), then \(\mathrm{EF}_p(G)\) holds at every prime.
There is no assertion that this isomorphism occurs for a given group.

At a directed union earlier subgroups may have nontrivial normal locally finite subgroups even if the whole group has none.
Condition (1) fails on each such earlier subgroup.
In the example the choice of a new subgroup containing the particular finite test resolves that issue by (3).
The calculation gives no such choice for arbitrary elementary amenable groups.

## Current assessment

[Selected decision](#decision-reviewed-nilpotent-ideal-intersection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:30 |
| status | open |
| reason | The argument keeps both factors inside one finitely generated nilpotent group before clearing a denominator. The normal series, finite-index subgroups, arbitrary fields and implications for the first rank need review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonzero ideals, the operations preserving (1), the examples and the two consequences for first ranks and evaluations. |
| argument | [Argument](#argument) | Restricting coefficients with a multiplier, clearing one denominator and centralizing the successive factors. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Compatible rank families and their first ranks over a prime field. |
| dependency | [C683](Yin_C_A0683_v1.md#statement) | Full first rank of a regular element in the indicated elementary amenable subgroup. |
| dependency | [C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Full rank under products. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Restrictions of the evaluation kernel under translation. |
| dependency | [C680](Yin_C_A0680_v1.md#ranks-on-the-larger-ring) | Families on the larger ring containing the divided restrictions. |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Division in the evaluation kernel and [the other implication](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse). |
| dependency | [C583](Yin_C_A0583_v1.md#chains-for-nilpotent-groups) | Torsion-free subgroup of finite index in a finitely generated nilpotent group. |
| dependency | [Kropholler, Linnell and Moody](../literature/pdf/KLM88.pdf#page=2) | Theorem 1.4 for domains over a field. |
| dependency | [Tamari's theorem in Linnell](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Division ring of right fractions for amenable group algebras which are domains. |
| dependency | [C684](Yin_C_A0684_v1.md#statement) | Subgroup of elements centralizing a finite-index subgroup. |
| dependency | [C646](Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) | Isolation by columns and the [elementary amenable hierarchy](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier). |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | The subgroup of finite conjugacy classes, its torsion and the abelian quotient. |
| dependency | [C688](Yin_C_A0688_v1.md#induction-along-the-normal-series) | The normal series calculation, local restriction with the trivial torsion subgroup and [the iterated wreath product](Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start). |

### Decision reviewed-nilpotent-ideal-intersection

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:36 |
| status | proved |
| reason | The nonzero ideal meets the algebra of one finitely generated torsion-free nilpotent subgroup, even after finite-index restriction in all stated examples. Independent review confirms the arbitrary-field isolation, right denominator, normal series and evaluation implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonzero ideals, the operations preserving (1), the examples and the two consequences for first ranks and evaluations. |
| argument | [Argument](#argument) | Restricting coefficients with a multiplier, clearing one denominator and centralizing the successive factors. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Compatible rank families and their first ranks over a prime field. |
| dependency | [C683](Yin_C_A0683_v1.md#statement) | Full first rank of a regular element in the indicated elementary amenable subgroup. |
| dependency | [C673](Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Full rank under products. |
| dependency | [C604](Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Restrictions of the evaluation kernel under translation. |
| dependency | [C680](Yin_C_A0680_v1.md#ranks-on-the-larger-ring) | Families on the larger ring containing the divided restrictions. |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Division in the evaluation kernel and [the other implication](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse). |
| dependency | [C583](Yin_C_A0583_v1.md#chains-for-nilpotent-groups) | Torsion-free subgroup of finite index in a finitely generated nilpotent group. |
| dependency | [Kropholler, Linnell and Moody](../literature/pdf/KLM88.pdf#page=2) | Theorem 1.4 for domains over a field. |
| dependency | [Tamari's theorem in Linnell](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Division ring of right fractions for amenable group algebras which are domains. |
| dependency | [C684](Yin_C_A0684_v1.md#statement) | Subgroup of elements centralizing a finite-index subgroup. |
| dependency | [C646](Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) | Isolation by columns and the [elementary amenable hierarchy](Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier). |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | The subgroup of finite conjugacy classes, its torsion and the abelian quotient. |
| dependency | [C688](Yin_C_A0688_v1.md#induction-along-the-normal-series) | The normal series calculation, local restriction with the trivial torsion subgroup and [the iterated wreath product](Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start). |
| support | [Robinson](../literature/pdf/Rob96.pdf#page=459) | The group-theoretic inputs at the locations checked in [R641](../audits/reviews/Yin_R_A0641_v1.md#reuse-and-sources), including Dicman's lemma 14.5.7 and the structure of the subgroup of finite conjugacy classes. |
| review | [R641](../audits/reviews/Yin_R_A0641_v1.md#finding) | All four assertions, including the example, separation of finite supports and the field and rank hypotheses. |
