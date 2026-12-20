---
author: Yin
---

# An integral test for the entire coefficient orbit of a group rank

Two claims about complex ranks can be tested using only integral matrices after a free product.
The first is membership in the orbit of the canonical rank under changes of complex coefficients.
The second is equality with the canonical rank, by keeping one member of a pair fixed.
The competitors need no trace, regular realization or relation with the involution.

## Statement

### The tests

For a discrete group \(G\), write \(r_G\) for the canonical rank on \(\mathbb C G\) using left convolution and summed diagonal traces.
For normalized Sylvester matrix ranks on complex group rings denote their **greatest joint extension** to the complex group ring of the free product by \(\rho_1\star\cdots\star\rho_b\), with pointwise order on every matrix.
This exists by [C982](Yin_C_A0982_v1.md#the-extension) over \(\mathbb C\).
For a group \(J\), agreement on integral matrices means equality on all finite matrices over \(\mathbb ZJ\).

Let \(\sigma,\tau\) be any normalized Sylvester matrix ranks on \(\mathbb C G\).
The following conditions are equivalent.

1. For every countable subgroup \(J\le G\) there is one \(\gamma_J\in\operatorname{Aut}(\mathbb C)\) with
   \[
             \sigma(V)=\tau(V)=r_J(\gamma_J^{-1} V)
                       \qquad(V\text{ over }\mathbb C J),          \tag{1}
   \]
   acting on coefficients.
2. The rank \(\sigma\star\sigma\star\tau\star\tau\) agrees with \(r_{G*G*G*G}\) on integral matrices.
3. \(\sigma=\tau\), and \(\sigma\star r_{\mathbb Z}\) agrees with \(r_{G*\mathbb Z}\) on integral matrices.

In 1 it suffices to use finitely generated subgroups, allowing one automorphism for each subgroup.
Thus for a countable group the single extra free generator in 3 with \(\tau=\sigma\) tests whether the candidate is a coefficient conjugate of the original rank on **all** matrices simultaneously.
For arbitrary \(G\), taking \(\tau=r_G\) in 2 tests exactly whether \(\sigma=r_G\).
Condition 3 for \(\sigma\) guarantees that the set of its values equals that of \(r_G\), even at every fixed matrix shape and prescribed finite group support allowing arbitrary coefficients there.
In particular the least common rank denominators agree, including infinity.

### A pair for ICC groups

For an ICC group \(G\) condition 2 is also equivalent to
\[
           \sigma\star\tau=r_{G*G}\quad\text{on integral matrices}.  \tag{2}
\]
It is enough that both ranks agree with \(r_G\) on integral matrices of the factor and
\[
           \sigma\star\tau\le r_{G*G}\quad\text{on integral matrices}.       \tag{3}
\]
These statements do not assert that every rank agreeing on integral matrices of a single group passes the additional test.

## Argument

### Restriction and grouping

Agreement or inequality on integral matrices gives the same comparison on rational matrices by clearing one integer denominator.
All embeddings of subgroup rings preserve the canonical rank by the right coset decomposition of the regular representation.

The greatest extension restricts to the greatest extension for a subfamily and also when each factor ring is replaced by a complex subgroup ring.
Indeed, for a matrix expression over the smaller rings use its factor assignments and zero output constraints in [C982, (4)](Yin_C_A0982_v1.md#a-system-of-assignments).
All trials are complex scalar subspaces by Gaussian elimination.
Each factor value uses only its given matrix with the trial basis inserted, and is therefore unchanged on restriction.
An unused factor adds zero.
Grouping factors before applying \(\star\) gives the same answer.
For the full extension its restriction to each group of factors is greatest as just shown, while any competing extension of these grouped ranks still has the prescribed individual ranks.
This gives equality by the two greatestness assertions.

On canonical factors the greatest rank over \(\mathbb C\) is canonical by [C1026](Yin_C_A1026_v1.md#graph-rank).
Applying the same coefficient automorphism on every factor and the free product transports greatestness in both directions.
Moreover the canonical cyclic rank is unchanged under all coefficient automorphisms, since it is ordinary rank over the Laurent fraction field by Fourier transformation.
It follows by finite supports that 1, even just for finitely generated subgroups, implies 2 and 3, and implies (2).

### Forcing one scalar value on two ICC factors

First let \(G\) be countable ICC and assume agreement on the factors and (3).
Use \(R=\mathbb QG\), \(D\) its actual star-regular closure, \(E\) its rank closure and \(F=Z(E)\) as in [C1042](Yin_C_A1042_v1.md#the-space-of-lifts).
Then \(\sigma,\tau\) extend uniquely to \(\widehat\sigma,\widehat\tau\) on \(S=E\otimes_{\mathbb Q}\mathbb C\), with the original rank on \(E\).
Use the greatest rank \(v\) on \(S*_{\mathbb C}S\) extending these two ranks, over the second scalar copies.
Its pullback under the two maps from \(\mathbb CG\) is bounded by \(\sigma\star\tau\).

For \(a\in E\) denote its two images by \(a_1,a_2\).
A two-row computation as in [C1027](Yin_C_A1027_v1.md#two-copies-of-a-scalar) gives
\[
 v(a_1-a_2)
    =\min\left(1,\inf_{c\in\mathbb C}
               \big[\widehat\sigma(a-c)+\widehat\tau(a-c)\big]\right),
                                                                    \tag{4}
\]
where \(a-c\) in \(S\) means \(a\otimes 1-1\otimes c\).
Use the two rows \([a_i,-1]\) on the common plane.
For the nullity supremum of [C982, (3)](Yin_C_A0982_v1.md#the-extension) the zero and full trials both give zero.
A line spanned by \((1,c)\) gives one minus the bracket, and the remaining line gives \(-1\).
Eliminating the common unit entry from the stack gives one plus the left hand side of (4) for its rank.
This proves (4).

For \(a\in D\) write \(a'_1,a'_2\) for the actual copies in \(L^0(\mathcal N(G*G))\).
We claim
\[
                      v(a_1-a_2)\le r_{G*G}(a'_1-a'_2),            \tag{5}
\]
using also the affiliated rank on the right.
The inclusion of \(R\) into \(D\) is epic by [Jaikin-Zapirain, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
Use the two [finite graph systems from C1040](Yin_C_A1040_v1.md#graphs-over-the-original-ring) for \(a\), with one common input \(x\), separate outputs \(y_i\) and separate witnesses.
Call the system \(L\) and append \(y_1-y_2=0\) to obtain \(W\), both over \(\mathbb Q[G*G]\).
On every left module in either target the input is unrestricted and the output difference is the difference of the two indicated coefficients applied to \(x\).
Thus the rank increment from \(L\) to \(W\) is the corresponding difference rank by [C982, (2)](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
The rank of \(L\) is common to both targets.
Indeed its kernel dimension is one plus the two kernel dimensions on setting \(x=0\), by projection to the input.
Those two dimensions agree separately by the individual rational restrictions.
The comparison for \(W\) follows from the pullback bound and (3), proving (5).

For \(f\in F\), choose \(a\in D\) with \(r(a-f)<\epsilon\).
Since \(f\) acts by the same scalar in the two actual copies, the right side of (5) is at most \(2\epsilon\).
The two restrictions of \(v\) on \(E\) therefore give \(v(f_1-f_2)\le4\epsilon\), hence zero.
By (4) there is a **single** \(c=\beta(f)\) with
\[
                 \widehat\sigma(f-c)=\widehat\tau(f-c)=0 .
\]
In fact the bracket has infimum zero, and if two different \(c\)'s gave first rank less than \(1/2\), their nonzero scalar difference would have rank less than one.
An approximating sequence is therefore eventually constant.
In the faithful quotient for either rank the copies of \(f\) and \(\beta(f)\) agree.
The second copy of \(\mathbb C\) embeds in this quotient, so addition and multiplication give a unital field embedding \(\beta:F\hookrightarrow\mathbb C\).

Since \(F\) is countable by C1042, \(\beta\) extends to a coefficient automorphism \(\gamma\).
In both ranks the central tensor \(b=\sum f_i\otimes z_i\) acts in the faithful quotient by the scalar \(\sum\beta(f_i)z_i\).
The zero and one values for these tensors force the same residue rank by [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face).
By [C1042](Yin_C_A1042_v1.md#passing-to-the-two-scalar-fields) its restriction is \(r_G(\gamma^{-1}\cdot)\).
This proves (1) on the whole countable ICC group.

For an arbitrary ICC group any countable subgroup is contained in a countable ICC subgroup.
Starting with the given subgroup, adjoin countably many conjugators supplying distinct conjugates of each nonidentity element, generate a countable subgroup, and repeat countably many times.
The union has the required property.
Restriction of \(\star\) and of (3) then proves (1) on each initial subgroup.
Equality in (2) includes agreement on both factors, so the pair assertions follow once the general equivalences are proved.

### Four factors and one free generator

Suppose 2 holds and restrict first to a countable subgroup \(J\le G\).
If \(J\) is nontrivial and is not of order two, \(J*J\) is ICC.
Indeed a word is conjugate to a cyclically reduced one.
For a nonidentity syllable take arbitrary long conjugating words ending in the opposite factor.
For a cyclically reduced word of length at least two, its outer syllables are in opposite factors.
Choose the last syllable of the conjugator in the factor of the first syllable so their product is nonidentity, possible since the factor has more than two elements.
The other end then has no cancellation.
The conjugated lengths are unbounded in both cases.
Group the four factors into the two copies of \(J*J\).
The pair assertion just proved gives one automorphism for both grouped ranks and restriction gives (1) on \(J\).
For the trivial group this is automatic.
For order two the rational idempotents \((1\pm g)/2\) already have prescribed rank \(1/2\) by 2.
Over \(\mathbb C\) the two field components determine all ranks by elimination on each factor.
Explicitly, simultaneous independent invertible changes of rows and columns over the two components reduce any matrix to a diagonal with entries among zero, the two idempotents and the unit.
Thus (1) holds also in this case.

Finally assume 3 and let \(t\) generate the cyclic factor.
We check that the restriction of \(\sigma\star r_{\mathbb Z}\) to the free product of the four subgroups \(t^jGt^{-j}\), \(0\le j<4\), is the greatest extension of four copies of \(\sigma\).
They form a free product by the reduced words and their restrictions are \(\sigma\) by invariance under conjugation by units.
This gives one bound.
For the reverse use [the periodic substitution of C1027](Yin_C_A1027_v1.md#a-periodic-substitution-for-the-free-letter) with the greatest extension of four copies of \(\sigma\) in place of its rotating rank.
This extension is unchanged by cyclic permutation since it is greatest with the same four restrictions.
For \(n=4m\) send \(g\) to the diagonal with the four copies of \(g\) repeated in order and \(t\) to the cyclic shift \(e_i\mapsto e_{i-1\bmod n}\).
Divide expanded rank by \(n\).
The restriction to the four subgroups together is their greatest rank at each \(m\), since the diagonal entries give its cyclic rotations.
Every nonzero Laurent polynomial in the shift has normalized rank tending to one by the bounded degree kernel estimate of C1027.
Any cluster rank thus has the prescribed cyclic restriction by diagonal reduction, together with the prescribed restriction on the other factor.
The greatest extension dominates this cluster rank, giving the reverse bound.
Now 3 gives 2 with \(\tau=\sigma\).

All equivalences follow.
If the second rank is canonical, (1) forces the first to be equal to it.
The assertion on sets of values follows by choosing a countable subgroup containing the finite support and using that a field automorphism is bijective and preserves zero and nonzero coefficients.

## Current assessment

[Selected decision](#decision-reviewed-free-orbit-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:02 |
| status | open |
| reason | Check the integral comparison against arbitrary abstract competitors, including agreement on the two factor rings, the direction of the inequalities and the uniform automorphism on each countable subgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three equivalent conditions and their variants, the one-sided ICC case and the preservation of all sets of values at fixed finite matrix supports. |
| argument | [Argument](#argument) | Restriction and grouping of greatest extensions, the two-copy formula for abstract ranks, graph comparison at rational matrices, one common scalar embedding, the ICC reduction and periodic substitution. |
| dependency | [C982](Yin_C_A0982_v1.md#statement) | Existence of all greatest extensions, projected equations, trial formulas for stacks and computations. |
| dependency | [C1026](Yin_C_A1026_v1.md#graph-rank) | Greatestness for the canonical complex ranks of the free factors. |
| dependency | [C1042](Yin_C_A1042_v1.md#statement) | The completed regular ring for an ICC group, rank lifting, countability of the center and identification at an embedding. |
| dependency | [C1040](Yin_C_A1040_v1.md#graphs-over-the-original-ring) | Finite graph systems over the rational group ring. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual star-regular closure. |
| dependency | [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face) | Uniqueness given the zero and one scalar values. |
| dependency | [C1027](Yin_C_A1027_v1.md#argument) | The earlier two-row and cyclic substitution arguments applied now to arbitrary prescribed ranks and the greatest extensions. |

### Decision reviewed-free-orbit-test

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:05 |
| status | proved |
| reason | One scalar line must work for both copies of each element of the completed center. Restriction, grouping and the cyclic substitution then give a common automorphism on each countable subgroup, even for abstract candidates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three equivalent conditions and their variants, the one-sided ICC case and the preservation of all sets of values at fixed finite matrix supports. |
| argument | [Argument](#argument) | Restriction and grouping of greatest extensions, the two-copy formula for abstract ranks, graph comparison at rational matrices, one common scalar embedding, the ICC reduction and periodic substitution. |
| dependency | [C982](Yin_C_A0982_v1.md#statement) | Existence of all greatest extensions, projected equations, trial formulas for stacks and computations. |
| dependency | [C1026](Yin_C_A1026_v1.md#graph-rank) | Greatestness for the canonical complex ranks of the free factors. |
| dependency | [C1042](Yin_C_A1042_v1.md#statement) | The completed regular ring for an ICC group, rank lifting, countability of the center and identification at an embedding. |
| dependency | [C1040](Yin_C_A1040_v1.md#graphs-over-the-original-ring) | Finite graph systems over the rational group ring. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epimorphism for the actual star-regular closure. |
| dependency | [C1034](Yin_C_A1034_v1.md#description-of-the-closed-face) | Uniqueness given the zero and one scalar values. |
| dependency | [C1027](Yin_C_A1027_v1.md#argument) | The earlier two-row and cyclic substitution arguments applied now to arbitrary prescribed ranks and the greatest extensions. |
| review | [R1002](../audits/reviews/Yin_R_A1002_v1.md#finding) | All equivalences, individual rational restrictions for the one-sided case and preservation of the sets of ranks at every finite support. |
