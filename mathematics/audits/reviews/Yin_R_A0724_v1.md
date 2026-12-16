---
author: Yin
---

# Independent review of dyadic projective classes after one idempotent relation

## Single relation

At 2026-12-16T11:53 UTC I reached this finding for Yin on the whole [initial candidate](../../claims/Yin_C_A0772_v1.md#decision-initial), Git blob `d8575773556931e4cabe26b6e73abe0a07f54777`.
I was a separate reviewing agent with no part in proof development.
I received the fixed candidate and the review assignment, read the relevant contracts and reconstructed the argument without proposer dialogue, development summaries, defenses or prior verdicts.
I reported initial findings before consulting the independent reviews of earlier inputs cited below.
I find all three assertions proved at the stated scopes, including the conditional hypotheses in part 2 and the change of trace in part 3.

### Evaluation and projectives

For each finite tracial algebra used here, the [affiliated rank rules](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) apply with unnormalized matrix trace.
The generalized inverse identifies the right column image of \(X\) with the module of its left support via \(XX^\dagger\).
An isomorphism of summands and its inverse extend by zero on the complements, so each defining idempotent factors through the other.
The inequality \(\operatorname{rk}(AB)\le\min(\operatorname{rk}A,\operatorname{rk}B)\) extends to rectangular matrices by padding with zeros.
This proves invariance on projective classes, and the splitting into the images of \(E\) and \(1-E\) gives rank sum \(n\) without selfadjointness.

The upper right block of the inverse product denominator in (2) is \(Q_1^{-1}C_1P_2Q_2^{-1}\).
With the indicated factors this supplies the cross term in the correct order.
The diagonal blocks are units after evaluation, so the triangular denominator belongs to \(\Sigma\).
Adjoints preserve \(\Sigma\), and the two inverse identities define the adjoint on the formal generators.
Elimination of \(Q\) gives \(A+PQ^{-1}C\) with the plus sign.
If its evaluated value is a square unit, the entire bordered matrix belongs to \(\Sigma\), proving the unit test already over \(B\).
This implies inverse closure of \(\theta(B)\).
In the opposite direction the leading Gram blocks of an evaluated denominator have zero kernel since the corresponding initial columns are injective.
Each scalar pivot is a unit by elimination of the preceding invertible block.
The argument uses only operations in a ring closed under adjoints and inversion of actual units and so works also over \(\mathbb Q\).
It follows that \(\theta(B)=D\).

For \(x\in J\), every \(1-yx\) passes the unit test, which excludes omission of \(x\) by any maximal left ideal.
The test for matrix invertibility passes to \(B/L\) by lifting entries and evaluating in \(D\).
For each surjection, the two lifted corner maps \(x,y\) have composites invertible on the respective summands since the extensions by the identity on the complements are invertible.
The resulting left and right inverses of \(x\) agree.
Equality after group completion requires only a common finite free stabilization, obtained by adding a complement to the common projective summand downstairs.
That free summand lifts, proving both injections without presuming that every projective lifts.
The inclusion of the intermediate group in \(K_0(D)\) identifies the same subgroup coming from \(K_0(B)\), hence induces an injection on the cokernels.

### Limits and the canonical hypotheses

For \(Z\) with \(n\) columns, \(1-Z_j^*Z_j/c\) is a positive contraction by the coefficient bound.
Its power traces dominate the nullity, and for each fixed exponent the traces converge by expansion in finitely many words.
Taking the upper limit of nullities and then the infimum over exponents gives the limit nullity as an upper bound by normality.
Subtracting from \(n\) gives exactly (4).
A fixed full square denominator consequently has full rank eventually, since the approximating ranks are integers.
Each needed identity in the presented ring belongs to the ideal of defining relations by a finite sum of products.
The finitely many additional inverse symbols and word identities in that sum are valid on a common tail.
No single stage needs to invert the whole set \(\Sigma\).

Applying (3) and (4) to a bordered expression subtracts a fixed denominator size.
In particular \(\liminf_j\operatorname{rk}E_j\ge\operatorname{rk}\theta(E)\), and the same inequality holds for the complements.
The two ranks sum to \(n\) on that tail and for the limiting idempotent, so both sequences converge to the corresponding ranks.
The approximating ranks are integers by (3), which proves integrality on projectives and their differences.

In the [full](../../tasks/Yin_T_A0001_v1.md#contract) and [finitely presented](../../tasks/Yin_T_A0004_v1.md#contract) questions, rank and nullity add to the number of columns.
For each finite initial list of true relators, closure under normal subgroup operations and extraction of positive integral roots is enumerable and gives a torsion-free quotient.
It maps onto \(H\), preserving every required inequality, and each equality holds eventually.
No effective enumeration for \(H\) itself is needed.
I used the [embedding check](Yin_R_A0355_v1.md#conjugacy-orbit) of Chiodo, arXiv v4, Proposition 3.8 and Theorem 3.9, which includes these recursively presented groups.
Restriction to a subgroup decomposes left convolution over right cosets, preserving kernel traces, supports and actual inverses.
This supplies integral ranks under \(\mathsf A_{\rm fp}\) and the required sequence for every marking.
Under \(\mathsf A\) the actual complex closure is a division ring by Lück and Linnell, arXiv v3, Theorem 2.3(3), with the [trace and action conventions checked here](Yin_R_A0201_v2.md#all-real-nullities).
Every nonzero element of the smaller rational closure is then an affiliated unit and has its inverse in that closure.
Over either division ring the unit generates \(K_0(D)\), so \(T(J)\) and all its indicated subgroups vanish.

### The relation, its powers and the rank losses

The [range theorem review](Yin_R_A0201_v2.md#all-real-nullities) covers reduction from a complex failure of arbitrary rank, the scalar compression and the complementary-rank projection formula.
Its countable prescription applied to \(\{1/2\}\) gives a projection in the actual scalar division closure of \(\mathbb QG\) for one finitely generated torsion-free \(G\), allowing a change of group.
Free product normal form and the shift quotient with torsion-free base preserve torsion-freeness in \(W\).
The generators at zero and the shift suffice.
Subgroup inclusion preserves all inverses of the expression for the projection.
The unit test lifts them inductively and averaging with the adjoint keeps the coefficients rational.

For \(q=1-\pi\), freeness of the Haar letter gives freeness of \(q\) and \(\rho(v)^*q\rho(v)\) by expanding centered alternating words.
The [free projection review](Yin_R_A0325_v1.md#whole-finding) applies also with \(v^{-1}\) and this complementary projection.
A positive meet would have invertible scalar expectation and trace \(1/2+1/2-1=0\).
Thus \(z\) has right support \(q\), and its left support is \(\pi\) by inclusion and equal trace.
The two summands of \((z+z^*)^2\) have complementary supports.
This proves invertibility in \(U\), hence invertibility of \(b\) in \(B\).

Modulo \(I\), \(b\) interchanges \(e\) and \(1-e\) by conjugation, as does its inverse.
This verifies both off-diagonal products in (5).
The two-sided ideal contains every shifted defect, while the scalar operations, including inversion of units, preserve commutation between distinct sites.
The tensor product maps are unital into a nonzero quotient and the full matrix algebras are simple.
The next pair of equivalent summands therefore gives (6) with \(q_0=1\).
It makes \(m/2^n\mapsto m[q_n]\) well defined, and integers die in the cokernel.
The induced rank modulo integers recovers \(m/2^n+\mathbb Z\), proving injectivity and exact orders.
In particular a formal idempotent lifting the half projection, or even any preimage of its class, would contradict integrality.

For the cubic \(f\), one has \(f(X)-X=(1-2X)(X^2-X)\) and
\[
 f(X)^2-f(X)=(X^2-X)^2(4X^2-4X-3).
\]
Thus each iteration doubles the guaranteed ideal exponent and all subsequent iterates agree modulo the attained power.
Their evaluation is unchanged, so replacing \(a\) by each iterate in \(b\) again gives a unit whose inverse reduces compatibly.
This yields compatible classes for all \(l\ge1\).

Applying (4) to the borders of \(a\) and \(1-a\) gives a lower bound of \(1/2\) on each scalar rank limit inferior.
Both scalar ranks are integral by (3) and at most one.
Thus both scalars are units, and so is their negative product \(d\), by the transferred identities.
At the limit \(d\) vanishes.
Each border adds exactly its denominator size to the rank and the number of columns, giving nullities \(1/2,1/2,1\) after clearing rational coefficients.
These same fixed matrices work for every sequence in part 2 at the chosen marking.

### The comparison trace

For \(m>R\) the law gives zero moments for nonzero exponents of absolute value at most \(R\), and moment \(1/2\) at \(m\).
After moving shifts to the right, the sum of lamp word lengths cannot increase.
A nonempty reduced lamp word of length at most \(R\) therefore has trace zero by freeness.
The product trace and orthogonality of distinct shift exponents give the claimed ball test.
The Haar component makes the Laurent representation injective.
The centered-word argument in the [faithfulness review](Yin_R_A0325_v1.md#whole-finding) needs only faithful factor inner products and freeness.
Tensoring finitely many such embeddings preserves injectivity by the product inner product, and the shift grading separates the remaining coefficients.

For \(x=1-u^m\) the atomic part contributes the entire half kernel and normality identifies the left kernel as well.
The free conjugate meet is zero, so \(C=[x,vx][x,vx]^*\) is an affiliated unit.
The row kernel contains \(\operatorname{diag}(\pi,\pi)\) with the full kernel trace one.
Polar decomposition gives its projection as \(1-[x,vx]^*C^{-1}[x,vx]\), proving (7).
This lift can use \(v\) because the evaluated projection belongs to \(W^*(u)\) and hence is free from \(v\).

The exceptional value of the inverse Cayley transform has zero measure by the choice of \(\lambda\).
Truncation and the stated Fourier approximation give convergence in measure, and the uniformly bounded Cayley images then converge in \(L^2\).
Telescoping applies to words including inverse letters.
The representations respect all wreath relations since translates belong to commuting sites.
Every nontrivial finitely generated subgroup of the ambient group has a cyclic quotient of infinite order, either from the shift or from a nontrivial free-factor image in the base.
In the latter case a reduced closed walk contains a cycle, including the loop and parallel-edge cases, and the signed edge count takes value one by conjugating a circuit to the base vertex.
I accept [Jaikin-Zapirain and López-Álvarez, arXiv v4, Corollary 6.2](../literature/JZLA20/Yin_U001.md#atiyah-proof) at this locally indicable group with its canonical trace.
The ambient division ring contains the approximating unitaries since the trigonometric polynomials lie in the complex group ring and the Cayley denominators are units.
Elimination there proves integrality for either coefficient field, so the preceding argument applies to the represented limit.
The choice of limit trace may depend on the prescribed radius.

### Source checks and scope

I checked the candidate's [formal localization](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures), [scalar closure](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) and [projective group](../literature/KLS17/Yin_U001.md#theorem-37-three-verified-formulations-and-the-unresolved-g-theory-branch) conventions.
Only the projective definition from the last source is used.
I directly checked Cohn's 2006 edition, [p. 416, (7)–(8) and Proposition 7.1.5](../../literature/pdf/Coh06.pdf#page=440) for stable block elimination and [pp. 422–423, (1) and Theorem 7.2.4](../../literature/pdf/Coh06.pdf#page=446) for the presentation by two-sided inverse relations.
The conclusion about the radical uses the candidate's unit test and requires no field hypothesis on \(D\).

For attribution I checked Weibel's [author edition](https://sites.math.rutgers.edu/~weibel/Kbook.html) at [Chapter I, Exercise 1.12, p. 5](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.I.pdf#page=5), [Exercises 2.1–2.2, p. 13](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.I.pdf#page=13) and [Chapter II, §2, pp. 5–7](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.II.pdf#page=5).
These cover radical ideals, projective reduction, stable isomorphism and nilpotent lifting.
Reduction of a right module \(P\) modulo \(L\) means \(P/PL\).
Lemma II.2.2 applies to \(I/I^l\) in \(B/I^l\), with no nilpotence assumption on \(I\) in \(B\).
[Exercise I.1.13(e)](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.I.pdf#page=6) and [Exercise II.2.12](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.II.pdf#page=16) concern the related factorial matrix union.
The candidate proves the required lifting and the injectivity into the larger cokernels directly.
The sources suffice for the inspected uses.
I relied on existing reviews at the indicated unchanged inputs and did not independently re-audit all original external proofs.

The [earlier localization comparison](../../claims/Yin_C_A0424_v1.md#universal-matrix-localization) concerns the map into the formal localization.
Here the map starts there.
The [deletion question](../../tasks/Yin_T_A0003_v3.md#contract) concerns equality of the actual complex division and regular closures, with a separate power series lifting criterion.
The [independent rank jump finding](Yin_R_A0389_v1.md#rank-jumps) covers the implication from \(\mathsf A_{\rm fp}\) and failure of \(\mathsf A\) to failure of complete deletion on some group.
The half projection itself belongs to the division closure, so its failure to lift to \(B\) gives no such witness on \(W\).
This review establishes the obstruction and comparison at their stated scopes and leaves the three Task questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Single relation](#single-relation) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Single relation](#single-relation) | [Statement](../../claims/Yin_C_A0772_v1.md#statement) | All quantifiers of parts 1–3, the two fields, the hypotheses on traces, groups and ideals, and the sequences of matrices and representations. |
| [Single relation](#single-relation) | [Argument](../../claims/Yin_C_A0772_v1.md#argument) | Entire argument (1)–(7), including rank transfer, both quotient maps, matrix units, all powers, three rank losses and the comparison construction. |
| [Single relation](#single-relation) | [Scope](../../claims/Yin_C_A0772_v1.md#scope-of-the-obstruction) | Comparisons with localization, complete deletion and power series lifts, and limits of the noncanonical example. |
| [Single relation](#single-relation) | [Affiliated domains](../../claims/Yin_C_A0001_v2.md#actual-realizations-and-affiliated-domains) | Closed operations, generalized inverse, rank under units and invertibility in a finite trace. |
| [Single relation](#single-relation) | [Column modules](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Algebraic column image as the module of the left support. |
| [Single relation](#single-relation) | [Gram elimination](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Leading Gram units and inversion of scalar pivots, with the field and representation hypotheses rechecked. |
| [Single relation](#single-relation) | [Marked approximation](../../claims/Yin_C_A0413_v1.md#a-dominating-integer-rank) | Recursive approximants on any finite marking, eventual word tests and lower semicontinuity of rank. |
| [Single relation](#single-relation) | [Embedding](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal torsion-free quotient and embedding of each recursively presented group by Chiodo. |
| [Single relation](#single-relation) | [Subgroups](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Preservation of the group trace, actual inverses and regular ranks by right cosets. |
| [Single relation](#single-relation) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Theorem 2.3(3) for the actual complex division closure under strong Atiyah. |
| [Single relation](#single-relation) | [Half projection](../../claims/Yin_C_A0248_v2.md#exact-projections-and-matrix-units) | Prescribing trace one half in a rational scalar closure from arbitrary complex failure. |
| [Single relation](#single-relation) | [Free meet](../../claims/Yin_C_A0389_v1.md#freeness-of-the-two-kernel-projections) | Complementary half traces and conjugation by either Haar letter. |
| [Single relation](#single-relation) | [Gram corner](../../claims/Yin_C_A0389_v1.md#one-actual-affiliated-inverse-recovers-the-missing-atom) | Full row support and exact projection for the atom of the power. |
| [Single relation](#single-relation) | [Free product](../../claims/Yin_C_A0389_v1.md#the-abstract-free-group-algebra-nevertheless-embeds-faithfully) | Centered-word orthogonality with the changed atomic law. |
| [Single relation](#single-relation) | [Ambient division ring](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 for the canonical ambient locally indicable group of the approximations. |
| [Single relation](#single-relation) | [Preceding map](../../claims/Yin_C_A0424_v1.md#universal-matrix-localization) | Comparison of the two maps on projective groups only. |
| [Single relation](#single-relation) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Meaning of complete deletion in the two actual closures. |
| [Single relation](#single-relation) | [Power series](../../claims/Yin_C_A0147_v1.md#statement) | Distinct problem of lifting under the constant coefficient map. |
| [Single relation](#single-relation) | [Rank jumps](../../claims/Yin_C_A0447_v1.md#statement) | Implication (1) for complete deletion under the two hypotheses of part 2. |
