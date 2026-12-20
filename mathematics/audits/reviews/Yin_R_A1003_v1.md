---
author: Yin
---

# Comparing tracial ranks after adjoining a free Haar unitary

## Finding

At 2026-12-20T22:10 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1044_v1.md#statement) and [argument](../../claims/Yin_C_A1044_v1.md#argument) of [C1044 v1 registered at 2026-12-20T22:07 UTC](../../claims/Yin_C_A1044_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and the human scope, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for comparison.
I formed my findings before consulting the reviews of the dependencies and received no earlier finding on C1044, development discussion or author defense.

The proof establishes all four equivalent tests, the additional comparison under (1), and the assertion without an extra generator under (1) on both sides.
I found no missing inference.
The tracial realization of a mixed product uses tracial markings for every participating rank.
The comparison with an arbitrary abstract rank uses greatest extensions.
This review concerns the rank and free product questions within A0009 and makes no Task completion assessment.

### Realization and grouping

For the single tree edge of C839, C981 gives the nullity of the stack of two blocks \(Z_i\) as
\[
 \max_{V\subseteq\mathbb C^n}
 \left(\dim V-\sum_{i=1}^2 r_i(Z_i B_V)\right)
\]
where the columns of \(B_V\) are a basis of \(V\).
Indeed \(B_V\) and the orthogonal projection onto \(V\) factor through each other by scalar matrices, so both give the same image rank in each vertex.
The summed edge trace is \(\dim V\).
Eliminating the scalar witnesses in C982 gives exactly these trials, including zero and the full space.
In the computation of C820 the auxiliary assignment columns have a unit triangular pivot, so both ranks of the complete system exceed their respective output matrix ranks by the same number of assignments.
This works for rectangular matrices and survives all relations in the represented images.
For a Haar unitary each nonzero Laurent polynomial vanishes on a set of circle measure zero, and diagonal reduction gives the fraction field rank on all matrices.

An expression using a subfamily has unchanged scalar trials and factor images in C982 (4).
The full greatest rank thus restricts to the greatest rank on each group of factors, and each extension of those grouped ranks still has the prescribed individual restrictions.
This proves grouping in both directions, including infinite groups of factors since the expressions are finite.
Simultaneous coefficient change is a ring automorphism fixing the rational images, transports greatestness and fixes the Laurent rank.
This proves the forward comparisons, including equality in the inequality of (2).
For the tuple application a common nonzero integer clears all coefficients of the finite sums of words and preserves matrix rank.

### The two copies and the scalar embedding

The kernel of \(T\to A\otimes_{\mathbb Q}\mathbb C\) is \((\ker\pi)\otimes_{\mathbb Q}\mathbb C\).
Every entry there has rank zero for either candidate by rational agreement and the product and sum bounds.
The entrywise bound gives descent for matrices without identifying the formal tensor product with its image under multiplication.
C1042 applies to the countable star subring \(A\) under (1).
The lifts have the prescribed rank on \(E\), and the pullback of their greatest extension is a competitor for \(\sigma\star\tau\).

For \(a\in D\), C1040 gives graph equations on every left module in either target.
Both coefficient maps factor through \(A\) on their respective sides.
Projecting the kernel of the joint system \(L\) onto the common input gives full dimension one, and its kernel there is the product of the two systems with zero input.
Their dimensions agree individually by the two restrictions in (2).
For \(W\) obtained by adding the output difference row, C982 (2) identifies the increment in rank with the rank of the difference of the two copies of \(a\).
The auxiliary witnesses need not be unique.
The comparison for \(W\) goes from the pullback of \(v\) through \(\sigma\star\tau\) to \(r\star r\).
Subtracting the common rank of \(L\) thus gives the claimed upper bound.

Normal trace-preserving inclusions preserve spectral projections, supports and relative inverses and extend isometrically for the rank metric.
For \(r(a-f)<\epsilon\) with \(f\in F\), the actual copies of \(f\) coincide, so the actual difference rank for \(a\) is at most \(2\epsilon\).
The two restrictions of \(v\) cost another \(2\epsilon\), forcing \(v(f_1-f_2)=0\).
In C1043 (4) the zero and full trials give zero nullity contribution and the vertical line gives \(-1\).
Thus the two nonnegative ranks at a common scalar \(c\) have sum arbitrarily close to zero.
Two distinct values with first rank below \(1/2\) would give rank below one for their nonzero scalar difference.
The common zero is therefore attained and unique.
Equality in the quotient by rank-zero elements gives a unital embedding \(\beta\) because the second scalar field embeds there.

The countable dense ring \(D\) meets disjoint balls of radius \(1/3\) about the elements of \(F\).
Hence \(F\) is countable and matching transcendence bases extends \(\beta\) to one automorphism \(\gamma\).
On \(\sum_i f_i\otimes z_i\) the two lifts give the scalar rank of \(\sum_i\beta(f_i)z_i\).
The twisted multiplication map gives its image under \(\gamma^{-1}\), with the same zero pattern.
The [uniqueness in C1034](../../claims/Yin_C_A1034_v1.md#description-of-the-closed-face) applies since C1024 gives a complete simple regular \(E\) with field center and [C1023](../../claims/Yin_C_A1023_v1.md#statement) gives uniqueness after extension of that field.
This identifies both ranks on all matrices simultaneously.

For the comparison without an extra generator, both actual closures have faithful ranks and are generated as star-regular rings by the indicated images.
JZ19 Theorem 6.3 therefore yields a rank isometry over \(R\) preserving the involution.
The inverse is also isometric, so extension to the completions identifies their centers.
Both instances of (1) are used to interpret this identification as a scalar embedding respecting conjugation on \(F\).
Using ordinary scalars on the second tensor factor gives a rank extending \(\sigma\), to which the same uniqueness argument applies.
Conversely any coefficient automorphism fixes the rational matrices.

### Countably many copies and the periodic substitution

The finite reduced products embed consistently by their trace laws.
On their union the left and right actions of each fixed element are bounded by its norm at a finite stage, since all later embeddings preserve that norm.
The commuting cyclic right action makes the vacuum separating, and separate weak continuity extends traciality.
The resulting vector state is normal.
The vertex inclusions are normal by faithfulness and preservation of the normal traces, so the copies of \(\pi(R)\) generate the copies of \(N\).
When \(N\ne\mathbb C\), freeness gives \(\operatorname{tr}(z_i^*y^*z_i y)=0\) and the two squared norms equal \(\|z\|_2^2\|y\|_2^2\) for the centered elements in the proof.
The displayed commutator estimate then forces the centered central element to vanish by taking \(y\to x\) with fixed nonzero \(\|z\|_2\).
The scalar case is already a factor.
C1024 applies because the bounded transforms of a central affiliated element commute with the generating image and the transform \((I+z^*z)^{-1}\) of such an element \(z\) is injective.

The finite words and rational combinations make \(R_\infty\) countable, and its complexification has the stated universal property.
Condition 4 supplies (2) for the two grouped ranks, including the individual rational restrictions by inserting an unused factor.
Restricting to one copy on each side preserves the common automorphism.

For \(n=dm\) the shift \(e_i\mapsto e_{i-1\bmod n}\) puts the \((i+j)\bmod d\) copy at diagonal position \(i\) for the \(j\)-th conjugate.
Dividing the expanded rank by \(n\) averages rotations which all preserve the greatest rank.
After a monomial shift the kernel dimension of each fixed nonzero polynomial in this cyclic shift is bounded by its degree via the gcd with \(t^n-1\).
A cluster point along the tails exists by compactness of the rank space, has Laurent restriction \(h\) by diagonal reduction and keeps the prescribed joint rank.
Greatestness gives the reverse inequality to that from conjugation.
Using \(d=b+c\) in condition 2 or \(d=\max(b,c)\) pairs in condition 3 gives condition 4 by restriction, since conjugation preserves the rational expressions.
With \(\tau=r\), condition 1 entails \(\sigma=r\), and the converse uses the identity automorphism.

### Sources

I found no outstanding source issue at these uses.
I compared the [JZ19 audit](../literature/JZ19/Yin_U001.md#epic-rank-linearization) with the journal edition at p. 480 and pp. 491–493.
Propositions 4.1 and 6.1 apply to \(A\to D\) before completion, and the definition in §6.2 and Theorem 6.3 permit noninjective structure maps from \(R\).
I used the existing source checks for the [regular ring criteria](../literature/BS24/Yin_U001.md#bs24-u001) and [transcendence bases](../literature/The26b/readme.md#yin-on-transcendence-degree).
I checked the cited arguments at the interfaces below without undertaking a new audit of all external proofs or unrelated parts of the dependencies.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1044_v1.md#statement) | All four tests, the fixed reference and tuple cases, (2) under (1), and the assertion for two tracial representations satisfying (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1044_v1.md#argument) | Whole proof, including nonfaithful representations, both grouped countable products, factoriality and every dependency use. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#statement) | Projected image dimensions, greatest extensions and scalar trials. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#statement) | Tracial construction for a scalar amalgam and its normal vertex embeddings. |
| [Finding](#finding) | [C981](../../claims/Yin_C_A0981_v1.md#the-two-extreme-optimizers) | Formula (3) on two vertices with one scalar tree edge. |
| [Finding](#finding) | [C820](../../claims/Yin_C_A0820_v1.md#analytic-rank-on-a-free-product) | Elimination from stacks to arbitrary matrices. |
| [Finding](#finding) | [C1043](../../claims/Yin_C_A1043_v1.md#argument) | Restriction, grouping, graph rank difference, scalar trials and cyclic substitution. |
| [Finding](#finding) | [C1042](../../claims/Yin_C_A1042_v1.md#statement) | Formal complex lifts, countable center and identification at an embedding. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#graphs-over-the-original-ring) | Finite projected graphs with unrestricted input on all target modules. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Propositions 4.1 and 6.1, the definition in §6.2 and Theorem 6.3 for both actual closures. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Regular rank completion and scalar center of a generating subring in a factor. |
