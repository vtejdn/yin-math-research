---
author: Yin
---

# Division and determinant class under the two incidence tests

## Finding

At 2026-12-22T21:27 UTC I independently reviewed for Yin the entire [C1314 v1 candidate](../../claims/Yin_C_A1314_v1.md#decision-initial) registered at 2026-12-22T21:24 UTC.
I worked in a separate agent context and took no part in proof development.
For this initial review I received the candidate locator and scope, with no proposer dialogue, defense or earlier finding on C1314.
I read the statement, argument, [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and necessary mathematical inputs, consulting earlier findings only for the supporting claims.
After forming my findings I reread the candidate with the division assumption on \(P\) repeated in the uniform assertion.

I find the argument valid for both individual conclusions over every conjugation-stable \(k\subseteq\mathbb C\) and for the uniform comparison over \(\mathbb Q\) or \(\mathbb C\) with the division property over the chosen field.
The comparison retains both the traversal and quotient bounds and permits infinite losses.
This review makes no completion assessment for A0006.

### Incidences and the twist

In [C1287](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) a centered edge block crosses between the two distinct incidences, even for a loop.
Returning immediately across that edge forces the intervening centered vertex entry to have zero expectation on that incidence group.
Thus [the reduced path rule](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) gives vanishing in the base.
For an infinite graph any alleged group relation uses only finitely many relators, whose vertices can be connected by finitely many tree paths.
The finite graph test therefore suffices, with separate normality extending it to the von Neumann algebras.
No restriction on edge groups from the determinant estimate in C1287 enters.
In the second placement the terminal diagonal is conjugated by \(p_e^{-1}\), giving the terminal embedding.
Multiplying a reverse crossing row by the forward unitary preserves its Gram.
Both individual embeddings preserve the common unit and summed trace, and \(e\) is central in the base.

Projection from the common quotient to each component shows that the new preimage in (1) is contained in the old one and still contains \(A\).
For finite index the action on \(P/A\) has kernel contained in the stabilizer \(A\), so the assertion also covers nonnormal \(A\).
The stated basis permutation changes left multiplication by \(g\) on the second coordinate into simultaneous left multiplication by \(\theta(g)\) and \(g\).
This gives a normal embedding preserving the trace with the factor \(1/q\).

Writing \(H=\theta(A)\), the masks commute with left \(H\) and are permuted both by left translation by \(\theta(S)\) and by arbitrary right translations.
Indeed the former centralizes \(H\) and the latter commutes with the entire left action.
Moving a mask past \(\Phi(t)\) for \(t\in S\) therefore gives another allowed mask.
Products, adjoints, block supports and the norm bound follow, and the repeated diagonal form gives commutation with the full twisted base.

### The least maximizer

The proof of C1292 (6) uses only the bounded rectangular maps on \(\ker L_1\) and the distinct free generators.
For the kernel projection \(K\), the projection \(R\) onto the image complement in the amplified coefficient span and the free partial trace \(E_0\), its commutator calculation gives \(E_0(R)L_2u_j E_0(K)=0\).
The range of \(E_0(K)\) is dense in \(W\), so \(E_0(R)\) kills \(V\) and vanishes by its support there, giving \(R=0\) by faithfulness.
The restricted image thus has the full dimension of the span of the coefficient images, and equality for any trial forces its amplification to contain the kernel.
This verifies (2) and minimality without assuming that the full commutant of \(\mathcal U\) lies in the twisted base.

Every finitely generated subgroup of \(P\times\mathbb F_\infty\) with finite abelianization lies in \(P\), since a nontrivial image in the free group would map onto \(\mathbb Z\) by [the free tree action criterion](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
Thus C513 part 1 gives division even without determinant class, and part 2 supplies determinant class under its additional hypothesis.
Conjugation stability makes \(D\) closed under adjoints.
A column basis \(B\) over \(D\) has a left inverse, so \(B^*B\) is invertible and \(B(B^*B)^{-1}B^*\) has summed trace equal to the column count by polar decomposition.
This applies to the kernel and to concatenated bases after selecting independent columns.
The free conjugate join is the amplification of the least maximizer since its slices on the free group factor are central and hence scalar by the infinite nonidentity conjugacy classes.
Finite joins attain this join by the discrete trace lattice and faithfulness.
The same reasoning applies to the ranges of \(uP_W\) and \(1-e\) defining \(p\).

An addition enlarges the closed image span strictly at the old least maximizer.
If \(\alpha\) stays fixed the new least maximizer must strictly contain the old one.
Immediately before each addition \(1\le q\alpha\le qd(W)\le nq\), since for \(\alpha=0\) the zero trial is least.
Counting these pairs gives the stated bound, including the empty list when \(e=0\).
At (3) the entire family has the same maximum and least maximizer.
Right translations intertwine the rows and permute the family, so they fix this \(W\) even though they need not fix the selected list.
Consequently \(U\) is invariant under those translations and reduces \(\mathcal U\) by product and adjoint closure.
The inclusion of \(e\) gives \(W\subseteq U\), and (3) gives \(L_2U=V\) with closed images.

### Projection recovery and the two traces

The condition \(\theta(h)b=a\) is equivalent to preservation of the partition indexed by \(\theta(y)^{-1}b\), using \(y=1\) for necessity.
The corresponding block algebra contains the masks, twisted entries and free translations.
It contains the kernel projections, conjugates, range projections and joins used above by functional calculus and strong closure.
This verifies (4) for \(p\) itself since the free amplification is constant.
Simultaneous right translation takes \((a,b)\) to \((ab^{-1},1)\), in this order even for nonabelian \(Q\).
In column one the Fourier supports for different rows are disjoint, so twisting their finite sum recovers each entry.
Injectivity gives a projection \(p_0\), and the sum preserves membership in \(D\) after adjoining the free factor.

The private block is the identity and the separate incidence projections remove cross terms.
Within a block use \(f=1\) for commutation with \(\Phi(s)\) and \(s=1,\ f=\mathbf1_H\) to restrict column one to \(H\).
The former forces the recovered coefficients to be constant on \(S\)-orbits and hence zero on infinite orbits.
The latter and (4) restrict their support to \(\theta^{-1}(H)\).
By (1) the subgroup expectation onto \(\mathcal N(A)\) fixes the entry.

Now \(d(U)-\operatorname{rk}(L_1p)\ge d(W)\) and \(\operatorname{rk}(L_2p)=d(V)\).
Untwisting preserves these ranks, and compression of the individual Grams transfers them to the graph realization.
Intersecting the two kernels within the corresponding base projection gives the last bound in (5).
C1292 (1) gives the reverse inequality since \(F=eFe\) commutes with the base.
All three terms in the third line of (5) are integral by elimination over \(D\) with the original summed trace after free amplification.
No identification of \(D\cap\mathcal N(P)\) with a smaller division closure is required.

C1292 (2) now cancels the equal zero atoms.
The logarithm of \(Y_F\) with normalized quotient trace is \(1/q\) times the summed logarithm, whereas \(e\) still has trace \(n_0\), giving exactly (6) since \(\|F\|\le l\).
Permutations and masks keep \(Y_F\) over the given group ring.
The unit triangular pivot and both shears have ordinary logarithm zero by [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The [C726 metric estimate](../../claims/Yin_C_A0726_v1.md#changes-of-metric) bounds the shear errors even with a kernel, with polynomial norm bounds from the finite inverse pivot expansion.
Padding preserves the original rank and positive singular law.
In C1191 (7) the [graph equations](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) stay over \(kG\), so integral ranks force every nonzero scalar division expression to have rank one and hence be an [affiliated unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
Elimination gives the converse.

### Uniformity and source scope

Bounded traversal counts and quotient sizes bound the product size and list length.
Enumerating all incidence patterns, permutations, masks and summand choices gives a finite computable overestimate using at most one \(S\)-label per summand.
The original rows avoid conjugated scalar parameters.
C1271 (1) applies over the two stated fields by the integral ranks on the product.
Each included tuple generates a subgroup projecting trivially to the free group as above.
Deleting free letters thus preserves its entire matrix and the logarithm by subgroup inclusion.
Adding all remaining projected losses and taking the union of the polynomial lists only increases the bound.
The height absorbs the fixed selection and elimination costs, and \(1/q\le1\) on the nonnegative loss term.
This establishes computability of the lists and constants with existential label choices.

I found the source coverage adequate at these uses.
I checked the cited interfaces and used [R1244](Yin_R_A1244_v1.md#finding), [R1243](Yin_R_A1243_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding) and [R1222](Yin_R_A1222_v1.md#finding) at their unchanged scopes.
For C1292 the [regularized identity](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) uses [BBL21 (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) at a strict interior point and [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on bounded invertibles.
At fixed \(s>0\) the resolvent expectation is bounded below by \((\|T\|+s)^{-1}I\) on the negative-axis limit after the sign change, so the argument also applies over this general base.
I relied on the recorded external checks without a fresh review of the original source proofs or the full inductions behind C513 and C1271.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1314_v1.md#statement) | All claims including finite index, the two field scopes and both uniformity parameters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1314_v1.md#argument) | Whole argument through (2)–(6), both symmetries, the original trace and the polynomial tests. |
| [Finding](#finding) | [C1293 placements](../../claims/Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | Vertex and incidence placements with compatible transporters. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs) | Free pair over the incidence base, allowing loops and infinite graphs. |
| [Finding](#finding) | [C1293 rows](../../claims/Yin_C_A1293_v1.md#the-two-row-matrices) | Path equations, individual Grams, padding and the elimination bound (6). |
| [Finding](#finding) | [C1292 comparison](../../claims/Yin_C_A1292_v1.md#two-realizations) | (1)–(2) with the normalized quotient factor and central incidence projection. |
| [Finding](#finding) | [C1292 rank](../../claims/Yin_C_A1292_v1.md#rank-with-free-group-coefficients) | (6) and minimality for arbitrary finite lists. |
| [Finding](#finding) | [C1292 subspaces](../../claims/Yin_C_A1292_v1.md#checking-the-two-dimensions) | Conjugate joins, column bases and the lattice after normalization. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Parts 1 and 2 for the product with the free group. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) | (7) for division expressions over a conjugation-stable field. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#statement) | (1) for the integral polynomial descriptions and included subgroup tests. |
| [Finding](#finding) | [C1293 uniformity](../../claims/Yin_C_A1293_v1.md#uniform-comparison) | (4), admissible labels and reduction to tests in the ambient group. |
