---
author: Yin
---

# Integral tests on two free factors and convergence of complex ranks

## Finding

At 2026-12-20T20:59 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1029_v1.md#statement) and [argument](../../claims/Yin_C_A1029_v1.md#argument) of C1029 v1 [registered at 2026-12-20T20:56 UTC](../../claims/Yin_C_A1029_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and human scope, with access to the named mathematical inputs and relevant Task contracts.
I received no proposer discussion, defense or earlier review of this claim.
I checked the required implication of [C1028 v1 as registered at 2026-12-20T20:54 UTC](../../claims/Yin_C_A1028_v1.md#decision-initial) directly, independently of its pending review.
After forming my findings I compared the earlier reviews of the other inputs at the uses below.

**Mathematical conclusion.**
The argument establishes the five equivalent conditions for marked groups, the field and singleton consequences, the group and class assertions and all the stated conclusions for tracial models.
I found no unresolved mathematical step.
The spatial tests give sufficient conditions at the indicated limits.
The comparison concerns ranks of the same word matrices and assumes no restriction on rank denominators.

### The rank over the limiting field

A unitary tuple gives a unital representation of the free group algebra \(\mathbb C D\).
The trace of the image projection with summed matrix trace gives a normalized Sylvester rank, possibly with nontrivial kernel on this algebra.
The map \(\mathbb C D\to\mathbb C G\) induced by the limiting marking commutes with every coefficient automorphism, since coefficients on equal group elements are added.
Thus C1025 (1) gives the invariance required by C1028 as soon as the algebraic closure \(a\) of \(k\) in \(\mathbb C\) contains \(F(G)\).

I checked the [separable comparison](../../claims/Yin_C_A1028_v1.md#no-comparison-on-separable-algebraic-extensions) for \(R=kD\).
For two ordered ranks agreeing on \(R\), a matrix over \(aD\) involves only a finite separable extension \(M/k\).
Over its finite normal closure the regular representation of \(M\) splits by the embeddings since the primitive element has distinct roots.
The sum of ranks of the conjugate blocks equals the rank of the restriction of scalars over \(R\).
The two sums agree and all terms are ordered, so the original blocks have equal rank.
This gives equality over \(aD\) without any assumption about the action of automorphisms on the larger rank.

In [the order argument](../../claims/Yin_C_A1028_v1.md#invariance-and-order), [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) gives closed complex sublevels for both ranks.
The filtration proof there uses the triangular and product inequalities and applies also to nonfaithful ranks.
For the invariant rank, the unique reduced bases of equations in each degree have coefficients fixed by every automorphism over \(a\), hence in \(a\) by [the fixed-field argument](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition).
Its sublevel at \(D(z)\) therefore contains \(V_z\).
The \(a\)-points of \(V_z\) are dense even for complex equations.
Expanding a polynomial nonzero somewhere on \(V_z\) in an \(a\)-basis of the span of its coefficients gives a component over \(a\) nonzero at \(z\).
Inverting this component in \(a[z]\) and taking a maximal ideal gives an \(a\)-point by [The26b, Tag 00FV](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
The original polynomial is nonzero there by independence.
A dominating rank agreeing over \(aD\) thus has the whole locus in its sublevel at the invariant rank's value, and equality follows at \(z\).
Every complex word matrix is a specialization of this kind.
This proves the maximality needed here independently of the general description of the retraction in C1028.

For each fixed rectangle the unitary letters give a common norm bound.
The powers in C1029 decrease to the kernel projection by spectral calculus, with trace tending to nullity by normality.
The resulting supremum of moment expressions gives the correct lower bound on every cluster rank.
The closed rank axioms lie in the compact product of intervals bounded by the matrix sizes.
One may take convergent subnets, so no sequential compactness of the entire space is necessary.
Agreement on \(kD\) and maximality then force convergence.
Taking \(k=F(G)\) proves \(2\Rightarrow1\), and restriction gives the converse.
For \(k=\mathbb Q\) clearing a common nonzero denominator preserves rank, giving the integral test when \(F(G)\) is algebraic.
The trivial group has field \(\mathbb Q\) by ordinary matrix ranks and C1025 (1).
In a marked sequence tending to that group, the finitely many generators are eventually all trivial.
The tracial case uses the field argument without assuming such eventual equality.

### Fixed expressions and the singleton

For nontrivial \(G\), C1025 gives \(F(G*G)=F(G)\) and (3) puts every such scalar in the actual rational star-regular closure on \(G*G\), including the case of two order-two factors.
If \(w\) survives in \(G\), it survives in all sufficiently late \(G_i\).
In the alternating product of the second factor and its conjugate by \(w(G_i)\), each conjugating syllable is separated from the next by a nonidentity syllable of the second factor.
This embeds the same marked \(G*G\) by fixed words, also at the limit.
The [right coset representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserves supports and relative inverses and fixes scalars.

In C837 the equations \(y=X^*w\) and \(X^*(Xy-v)=0\) put \(y\) on the initial support and specify \(Xy\) on the final support.
They give precisely \(X^\dagger v\) on affiliated columns, with witnesses for every input.
The construction with both adjoints uses only rational word matrices for these expressions.
For the resulting system \(S\) and output \(C\), the rank increase on appending \(C\) is the dimension of \(C(\ker S)\), regardless of witness multiplicity.
Both ranks converge after clearing denominators.
Since the outputs for the required coefficients are actual scalars, this proves \(3\Rightarrow2\).
The same reasoning applies to a fixed \(G*G\) in the spatial or tracial free product by the normal trace-preserving inclusions.

Failure of a fixed complex test despite convergence of the original integral tests forces a transcendental \(\lambda\in F(G)\) by the algebraic case.
Using its actual expression on \(G*G\), the stacked pencil of C1024 has rank \(r(S)+r(\lambda-z)\).
This is \(r(S)\) at \(\lambda\) and \(r(S)+1\) elsewhere.
The sublevel survives multiplication by a nonzero common denominator and uses no factor assumption.

For ICC \(G\), C1025 gives the rank closure description on \(G\) alone.
Choose approximants in the fixed spatial factor with sum of rank errors over coefficient occurrences below \(\epsilon\).
The rank difference of each resulting matrix from the original is at most \(\epsilon\) by the sum and product inequalities and the product trace.
C837 gives convergence for the fixed substituted matrix even when its coefficients are unbounded and nonscalar.
The original discrepancy consequently has upper limit at most \(2\epsilon\).
The approximants stay fixed during this limit.

### Moving pairs and the uniform comparison

For each fixed affine pencil in generators and inverses, moment convergence gives convergence of the trace of \((I+L^*L)^{-1}\) by polynomial approximation on a common bounded interval.
Together with condition 1 this meets both tests of C972 at every size.
The prescribed adjoints are available, so [C958](../../claims/Yin_C_A0958_v1.md#a-uniform-test) gives the graph comparisons and uniform ranks for fixed word templates.
Equivalently one can take the support words as the tuple and scale each affine pencil by an arbitrary positive scalar.
Letting that scalar increase to infinity at each index recovers nullity with discrepancy bounded by the uniform slope discrepancy.
This yields 5 and its graph and slope formulation, while fixed coefficients recover 1.

For \(4\Rightarrow3\) the upper bound \(b+\epsilon\) for one test holds for every \(j>i\) once \(i\) is sufficiently large.
With \(i\) fixed, reduced word evaluation needs only finitely many factor tests, so the moment limit is the mixed product.
Its rank is bounded by the lower limit in \(j\), hence by \(b+\epsilon\).
The lower limit in \(i\) is at least \(b\) by the same semicontinuity.
For spatial pairs the word trace factors into the two traces, so both limiting steps apply and supply the fixed spatial test for ICC \(G\).
No repeated index is required.

For \(1\Rightarrow4\), splitting the formal words and stacking the two rows in C515 adds identical identity blocks in every evaluation.
The two matrix algebras are free over the amplified scalar algebra by reduced words and entrywise expansion.
In (10) the maximum is over scalar projections of the same input size at every pair.
Indeed the dimension formula bounds every defect by the common nullity, with equality at the support of the expectation of the common kernel projection by [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel).
The expectation of the enlarged meet is invertible by finite dimensionality, also for zero common kernel.
Each \(L_h p\) has fixed shape and support as \(p\) varies.
The absolute difference of the maxima is bounded by the sum of the two uniform rank errors from 5 at \(i,j\).
This tends to zero uniformly for \(j>i\) as \(i\) increases.
The summed trace and equal rank shifts give the asserted convergence for the original rectangle.

The free product presentation combines the two finite presentations when available.
A finite subgroup fixes a vertex of the free product tree by taking the center of the finite subtree spanned by an orbit and using absence of inversions.
Conjugacy into a factor proves both the common multiple and torsion-free assertions.
For continuity in a class, the tested sequence and limit already belong to it.
Binary closure places the mixed products and their limit in the class at twice the marking length.
Continuity there gives 3 and thus 1, with the reverse implication by restriction.
The word-ball metric permits the sequential test in this subspace.

### Source coverage and limits

I found no unresolved source issue at these uses.
I compared [R981](Yin_R_A0981_v1.md#polynomial-sublevels), [R983](Yin_R_A0983_v1.md#descent-eigenvalues-and-the-reverse-test) and [R984](Yin_R_A0984_v1.md#finding) for closedness, singleton tests and field recovery, [R791](Yin_R_A0791_v1.md#regular-expressions-and-sources) and [R930](Yin_R_A0930_v1.md#finding) for the systems and uniformity, and [R458](Yin_R_A0458_v1.md#finding) and [R400](Yin_R_A0400_v1.md#general-approximation) for the cut and fixed-copy arguments.
The [BS15b source note](../literature/BS15b/readme.md#yin) addresses the attribution raised in R930.
I accepted the recorded external statements at their checked scopes, including [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [BBL21, Theorem 3.5(vii)](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) and [CK14, (1.5)–(1.7)](../literature/CK14/Yin_U001.md#ck14-u001), without re-auditing the original proofs.
This finding concerns rank convergence within [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It gives no general rank lattice, division-closure or determinant conclusion and makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1029_v1.md#statement) | All five conditions, field and singleton consequences, group properties, class continuity, unitary models and one-sided product tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1029_v1.md#argument) | Whole argument including scalar recovery, maximality, both product limits, uniform maxima and degenerate cases. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#the-case-of-complex-scalars) | Invariance implies maximality over the free word ring, checked directly using separable comparison and closed sublevels. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#statement) | Automorphisms, field of the free product, actual rational expressions, ICC rank closure and finite subgroups. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#a-single-exceptional-point) | Pencil for a scalar already in the actual closure, without a center hypothesis. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#a-pointwise-criterion) | Fixed slopes and ranks at the actual limit, uniform ranks and graph comparisons with inverse letters. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Word splitting and formula (10) for two rows over the trivial edge. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Rational systems for the output ranks of exact and approximate coefficient expressions. |
| [Finding](#finding) | [C458](../../claims/Yin_C_A0458_v1.md#passing-to-fixed-copies) | Moment semicontinuity, distinct indices and passage to one fixed spatial copy. |
