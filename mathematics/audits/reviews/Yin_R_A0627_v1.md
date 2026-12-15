---
author: Yin
---

# Independent review of the submodular height criterion

## Finding

At 2026-12-15T19:50 UTC I independently reviewed for Yin the entire [C676 v1 candidate](../../claims/Yin_C_A0676_v1.md#decision-initial) at Git blob `8d13a8d7477f86ae450d9e1e8cd6de678218b48f`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without the proposer's discussions, drafts, defenses or prior verdicts.
I formed my findings from the candidate, the [A0008 v2 question](../../tasks/Yin_T_A0008_v2.md#original-question) and the necessary mathematical inputs before consulting the earlier reviews identified below.

The proof establishes the equivalence of 1–3, (3)–(6), compactness, convexity, invariance and restriction with the stated quantifiers.
The determinant condition is on one arbitrary discrete group, with the sum of the canonical traces and zero omitted.
The criterion uses projections in the actual \(*\)-regular closure of \(\mathbb QG\) and retains the spectral costs in (1) and (2).
It supplies no implication from stable finiteness or \(p\)-adic evaluation faithfulness and establishes no direct-product permanence.
This review covers the Claim only.

### Real solutions of the finite systems

Under \(D(G)\), padding rectangular integral matrices with zeros gives determinant class, so C516 with \(K=\mathbb Q\) bounds both logarithmic tails on every finite matrix over \(R\).
In particular all right sides in (1) are real, even when the image needs closure.
Relative inverses give the required supports, and polar decomposition gives \(d(W)=d(K)+d(TW)\) for \(K=\ker(T|_W)\).
For addition the kernel is isometric to \(W\cap V\) by the normalized antidiagonal embedding, giving the dimension formula.

For a finite system write each equality in both directions.
The lower and upper bounds on one variable admit a common choice exactly when every lower bound is at most every upper bound, including the vacuous one-sided cases.
The positive scaling factors for the comparisons depend only on the variable coefficients.
They stay rational through elimination, even for irrational right sides.
Thus infeasibility gives, after clearing denominators, a nonnegative integral combination with zero left side and strictly negative right side.
The equalities all have zero cost, so at least one map inequality occurs.
Mapping the variables to the group completion kills the direct sum, permutation and zero relations.
Equality there permits a common stabilizing summand in the monoid, which in turn means equality after zero padding and a coordinate permutation.
This is exactly the hypothesis of C675 (2) for the repeated list of maps, contradicting the negative cost.
No cancellation law for the monoid is required.

For each demanded full space include its decomposition into copies of \(H^1\) before solving, with the zero-dimensional case covered by the zero relations.
Subtracting \(h(H^1)d\) preserves the homogeneous identities and every map inequality by the dimension formula.
This gives normalized signed solutions at every required finite scope.

### Complement symmetry and existence

Write \(V=TW\) and \(S=T^*|_{V^\perp}\), whose image lies in \(W^\perp\).
The orthogonal complement of the image of \(\Psi\) is \(W\cap\ker T=K\).
Its kernel is the graph of \(-S\) with the argument second.
On the complement of this graph inside \(W^\perp\oplus V^\perp\) the row has final Gram operator \(I+SS^*\) on \(W^\perp\).
The graph embedding has initial Gram operator \(I+S^*S\) on \(V^\perp\).
The two logarithmic traces agree since the nonzero singular laws of \(S,S^*\) agree and the extra identities give zero logarithm.
The other diagonal block is \(P_WT^*|_V\) onto \(W\ominus K\) in the sense of closed image.
It is the adjoint of the restriction to \(W\ominus K\), giving the term \(\mathcal P(TP_W)\).
These support isomorphisms satisfy the triangular rule of C675, proving (7) also when their inverses are unbounded.
All zero supports contribute zero.

The second-coordinate projection on the graph is inverse to its parametrization, so its logarithm is \(-g\).
Both this projection and the row are restrictions of integral matrices.
Their inequalities cancel the graph height and \(g\), giving (1) for the complementary assignment.
For each finite demand it suffices to add these two inequalities and the relevant equalities, including the complementary direct sums and permutations, to the signed system before averaging.
Double complementation then ensures symmetry without an infinite iteration.

Now take any two subspaces \(W,V\) in the same ambient space and put \(I=W\cap V\).
The antidiagonal map on \(I\) and its inverse projection have logarithms \(\pm d(I)\log(2)/2\), forcing equality for the height increment.
Addition on \(I\oplus I\) has logarithm \(d(I)\log(2)/2\) and its image is orthogonal to the sum of \(W\ominus I\) and \(V\ominus I\).
Addition on the latter two spaces is injective, and the identity diagonal blocks of its Gram operator give trace equal to the full initial dimension.
Integrating \(\log t\le t-1\) there proves (3) after cancellation.
Applying (3) to \(W,W^\perp\) gives \(2h(W)\ge0\).

C516 (3) for \(P_W\) gives an integral system \(D\) with output selector \(J\) whose image on \(\ker D\) has support \(P_W\).
Uniqueness of auxiliary coordinates is unnecessary.
The two inequalities for \(D,J\) cancel \(h(\ker D)\) and leave \(h(W)\) together with \(h(\operatorname{im}D)\) and \(h(\ker(J|_{\ker D}))\) on the left.
Nonnegativity at these spaces proves the asserted finite bound.
For each finite set of coordinates one can impose these bounds by adjoining the preceding finite demands, then keep just the requested coordinates and put zero elsewhere.
In particular each individual upper endpoint is nonnegative.
The closed affine constraints therefore have the finite intersection property in the product of compact intervals.
C650 gives compactness for this arbitrary index set, and the resulting intersection is convex.
Conversely (1) for a square integral matrix on the full domain forces its logarithm to be nonnegative, excluding \(-\infty\).

### Observations and increasing functions

In (7) replacing \(T,W\) by \(B^*,W^\perp\) gives the row in (5), with the other diagonal block contributing \(\mathcal P((1-P_W)B)\) by adjunction.
The inverse graph projection cancels the same cost as before.
For \(B=A_i^*\) one has \(Z_{i-1}^\perp+\operatorname{im}A_i^*=Z_i^\perp\) with closed sums.
The height increments telescope from zero, leaving the final height and the nonnegative kernel terms as the stronger lower bound in (6).

For \(M>1\), adding \(d\log M\) preserves (3).
In (4) increasing the required subspace shrinks the admissible set, and the endpoint values follow from nonnegativity and the full-space normalization.
The sum and intersection of two approximate minimizers give the submodular inequality with only the two approximation errors.
Separate choices give one direction of direct sum additivity.
In the other direction the first block projection on any admissible \(V\) is a contraction, so (1) bounds \(h(V)\) below by the sum of the two heights of its image and kernel.
They contain the respective required subspaces after deleting zero coordinates, and their dimensions add to \(d(V)\).

The dimension gained above \(V\) is the dimension of the closed image of \(D=(1-P_V)B\), by orthogonal projection away from \(V\).
After (5), \(\log(Mt)\le\log(1+M^2t^2)/2\) on \(t>0\) gives the first comparison, with no contribution at zero.
For \(V\supseteq W\) the order \(D^*D\le B^*(1-P_W)B\) gives the second comparison.
Indeed, for \(X=I+M^2D^*D\) and \(Y=I+M^2 B^*(1-P_W)B\), spectral calculus gives
\[
   \log Y-\log X=\int_0^\infty \big((X+sI)^{-1}-(Y+sI)^{-1}\big)\,ds.
\]
This integrand is positive and has norm \(O((1+s)^{-2})\).
The resulting bound is independent of \(V\), so taking infima proves (2) without attainment.

Conversely, using \(B\) and \(I_n\) successively in (2) charges exactly \((n-\operatorname{rk}B)\log(1+M^2)/2\) for the second step.
Subtracting \(n\log M\) leaves the asserted integral on \(t>0\) and a vanishing correction for the kernel.
Along an increasing unbounded sequence of allowed \(M\), the integrand decreases from a bounded function to \(\log t\).
Monotone convergence applied to the difference from the first integrand allows the limit \(-\infty\) in principle, which the nonnegative lower bound rules out.
No compatibility among the functions at different \(M\) is needed.

The signed coordinate permutations with group entries and their inverses are integral unitaries, giving both inequalities for height invariance and a bijection of superspaces in (4).
A constant group element on the diagonal realizes simultaneous inner conjugation on the projection.
On restriction to a subgroup, right cosets carry copies of its left regular representation, and the identity coset preserves the trace.
Thus spectral projections, relative inverses and all finite regular expressions embed compatibly, giving every height axiom for the subgroup.
This gives no general outer invariance.

### Sources and scope of reuse

I checked that restoring just the original decision selection and omitting the later decision reproduces the candidate blob recorded for each of [C675 in R626](Yin_R_A0626_v1.md#finding), [C516 in R459](Yin_R_A0459_v1.md#finding) and [C650 in R601](Yin_R_A0601_v1.md#finding).
I reuse their independent coverage only for the stabilized inequality and support calculus, the two tails and graph, and product compactness, respectively.
For C417 I checked the actual subgroup argument through [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and its coverage in [R359](Yin_R_A0359_v1.md#rank-filtrations).
The inclusion used here already holds before rank completion and for rational coefficients.

I checked [JZ19, pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), especially Propositions 3.2 and 3.4 and matrix regularity.
The general ring statements apply with the inherited positive definite involution.
The countable group convention in Section 3.2 causes no restriction, since each finite expression is supported in a finitely generated subgroup and the embeddings just checked preserve its evaluation.
I checked [HS07, author edition pp. 3–7](../../literature/pdf/HS07--author.pdf#page=3), Definition 2.1, Lemmas 2.3–2.4 and Proposition 2.5.
After polar identification, the determinant product applies on a nonzero finite corner with normalized trace.
Multiplication by the corner's original mass restores the sum trace.
This uses full support there, with both tails finite, and the correction to the logarithm on p. 6 recorded in [the source unit](../literature/HS07/Yin_U001.md#affiliated-logarithms).
That page also states operator monotonicity of \(\log(1+t)\) used above.
I accept these inputs at this scope without a new foundational audit of the affiliated algebra or the bounded determinant theorem.

The local elimination is Fourier–Motzkin elimination as in [Paffenholz, 19 February 2013, Theorem 1.6 and Remark 1.7](../../literature/pdf/Paf10.pdf#page=9).
I checked the elimination proof and [Proposition 1.15(2) and (1.9)](../../literature/pdf/Paf10.pdf#page=12).
Negating the multiplier in that Farkas alternative gives the desired signs, while the local denominator argument supplies integral multiplicities without assuming rational costs.
The stabilization criterion is the one for an abelian semigroup in [Hung and Li, arXiv v4, Section 2.1, p. 4](../../literature/pdf/HL23--arxiv-v4.pdf#page=4).
I checked the choice principle in [Hungerford, p. 13](../../literature/pdf/Hun74.pdf#page=39) and the compact product direction of [Kehle, Theorem 1.22](../../literature/pdf/Keh25.pdf#page=8) for nonempty compact intervals.
The proof of [BHV08, Lemma 1.4.1](../../literature/pdf/BHV08--draft-2007.pdf#page=52) uses the same compactness principle for disks.

For the motivating finite-dimensional comparison I checked [Poëls and Roy, arXiv:2109.14141v2, Section 2, p. 5, (2.1)–(2.3)](https://arxiv.org/pdf/2109.14141v2#page=5).
For rational subspaces of Euclidean space, taking logs of their covolume height gives complement symmetry and turns Schmidt's inequality into (3).
For an integral map the image of the input lattice lies in the full image lattice with finite index.
Projecting a basis extending a basis of the kernel lattice onto the complementary directions gives (1) with slack equal to the logarithm of this index.
This comparison supplies no premise for the general group proof.
These references supplement the attribution in the candidate at the indicated scope, without a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0676_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0676_v1.md#statement) | All quantifiers, equivalence, (3)–(6), compactness, convexity, invariance and restriction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0676_v1.md#argument) | Whole proof including (7), finite solvability, both limiting arguments and subgroup passage. |
| [Finding](#finding) | [C675 (2)](../../claims/Yin_C_A0675_v1.md#combining-several-subspaces) | Repeated rectangular maps with a common stabilizing summand and zero padding. |
| [Finding](#finding) | [C675 on supports](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Triangular and inverse logarithms on the original trace scale. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Both logarithmic tails for finite matrices over the actual regular closure under the determinant hypothesis. |
| [Finding](#finding) | [C516 (3)](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Integral graph equations and the selector realizing the prescribed subspace. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure, support projections and relative inverses on finite matrices. |
| [Finding](#finding) | [C650](../../claims/Yin_C_A0650_v1.md#choice-and-compactness) | Compactness of products of bounded closed intervals for arbitrary sets of coordinates. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Subgroup inclusion, spectral laws and relative inverses before rank completion. |
