---
author: Yin
---
# Vertex-injective maps of graphs of groups and the cost per crossing

## Finding

At 2026-12-22T21:25 UTC I independently reviewed the full [C1313 v1 statement](../../claims/Yin_C_A1313_v1.md#statement) and [argument](../../claims/Yin_C_A1313_v1.md#argument) under the [initial decision](../../claims/Yin_C_A1313_v1.md#decision-initial) of 2026-12-22T21:21 UTC for Yin.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed claim, its mathematical dependencies, the applicable rules and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed the initial finding without proposer discussion or earlier review conclusions on this claim, then reread the argument including its clarified final two sentences.

**Mathematical finding.**
The argument establishes (1), including sharpness, and the stated conclusions for separating nets and decreasing edge groups.
The common denominator gives eventual rank equality for each fixed test.
Transfer of determinant class also uses a finite logarithm for an image after that equality holds.
The clarification states precisely these two uses.
This review makes no Task completion assessment.

### Two realizations

In the [incidence placement](../../claims/Yin_C_A1287_v1.md#algebras-on-the-inputs), a centered edge factor joins opposite incidences of one edge and vanishes on the private inputs.
A nonzero diagonal compression of an alternating centered product containing an edge therefore follows a closed path of positive length.
At an immediate reversal the intervening centered vertex entry has zero expectation onto that incidence subgroup, also after multiplication on either side by edge coefficients.
The [reduced path rule](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) kills the vertex expectation and hence the base expectation.
The two incidences of a loop remain distinct.
As in [C1293](../../claims/Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra), this uses no commutant condition on the edge images.

In the target each vertex copy preserves the trace normally by the [right coset decomposition](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The same holds for each edge copy, since its embedding at either end is injective.
Conjugating a full edge block by \(\operatorname{diag}(I,\rho(u_e)^{-1}I)\) gives the correct second diagonal block by the edge relation.
This identifies the base on both sides, including the private scalars.
The matrix units keep the separate blocks disjoint even when subgroup images coincide.
Applying the group-ring homomorphism to each row Gram agrees with its individual normal copy.
No joint normal extension is used.

For [C1292 (1)–(2)](../../claims/Yin_C_A1292_v1.md#two-realizations), the two source Grams are positive and free over the base, and their sum is \(Z^*Z\).
The incidence projection \(e\) is central in the base and \(X_2 e=X_2\) for the target edge rows.
Thus \(F=e\) gives the actual image stack.
The summed trace gives \(\mathrm t(e)=n_0\), so the logarithmic cost is \(n_0\log(2)/2\), also zero for an empty incidence block.
Dividing the regularized estimate by the negative \(\log s\) as \(s\downarrow0\) gives the source nullity at most the target nullity.
Only at equality can the common kernel term be removed for the stated comparison of logarithms.
The additional selection hypotheses of C1292 are unused.

### Elimination and the sharp constant

Let the padded matrix have size \(q\) and rank \(r\) in the group under consideration.
Padding preserves the positive singular distribution.
The two diagonal blocks of \(Y^2\) have the same positive law by polar decomposition, and the nullity of \(Y\) is \(2(q-r)\).
On the \(h\) copies of \(\ker Y\), the shift leaves exactly one copy in its kernel and all its positive singular values are one.
On the complement, backward substitution gives injectivity even without a bounded inverse of the restriction of \(Y\).
The [bounded triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) with the inherited trace gives \(2h\mathcal P(B)\) for the chain, including the value \(-\infty\).

In the [path equations](../../claims/Yin_C_A1287_v1.md#two-inputs-per-traversal), a factorization \(DC\) over \(\mathbb C\) of width \(r_\alpha=\operatorname{rank}_{\mathbb C} A_\alpha\) uses \(2s_\alpha r_\alpha\) incidence inputs.
The adjoint uses \(C^*D^*\) with the same width and reversed crossings.
This gives \(4hb\) incidence inputs in all.
A reverse crossing row \(z-u_e^{-1}y\) has the same Gram as \(u_e z-y\).
The unit triangular pivot is taken in the original equations before this unitary row change.
Substitution from the last label back to the first recovers the path term, so the Schur complement is precisely the chain in both realizations.

The pivot is invertible and the two elimination shears in the [chain calculation](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) preserve nullity.
Thus (2) compares \(2(q-r_G)\) with \(2(q-r_P)\) in the required direction.
The shift occurs only in the original block, so each shear and its inverse have norm bounded independently of \(h\).
The pivot and both shears have ordinary logarithm zero by triangularity.
By [C726 (4)](../../claims/Yin_C_A0726_v1.md#changes-of-metric), each shear \(S\) costs at most
\(2(q-r)\log\max(1,\|S\|,\|S^{-1}\|)\).
These two-sided bounds preserve a negative infinite logarithm as well.
At equal ranks a finite target logarithm therefore forces a finite source logarithm and the loss is at most \(2hb\log 2+O(1)\) before division by \(2h\).
A negative infinite target gives the inequality immediately.
The argument includes zero rank and \(b=0\).

For \(1+t\) the cyclic trace has uniform circle law on \(t\), as its nonconstant Fourier moments vanish.
The zero is isolated with an integrable logarithmic singularity.
Rotation equates the averages for \(1+z\) and \(1-z\), while squaring preserves the circle law, so their sum equals either one and both vanish.
Both ranks are one and the target logarithm is \(\log 2\) at \(b=1\).

### Limits and source coverage

On a common spectral interval \([0,M]\) with \(M>0\), each polynomial trace of the Gram matrices is eventually exact by finite separation of the support together with the identity.
The polynomial \((1-x/M)^j\) majorizes the indicator of zero and decreases to it.
Taking the upper limit over the net first and then letting \(j\) tend to infinity bounds the target nullities from above by the source nullity.
The reverse inequality holds at every stage by (1).
The common lattice is closed and discrete, so the limit rank lies in it and equality holds on a tail depending on the test.
Only the original matrices need coefficients in \(k\), since the comparison with adjoints is over \(\mathbb C\).

For decreasing edge subgroups the intersection relations hold at every stage.
Each fixed incidence embedding preserves intersections by injectivity.
Every exclusion at a reversal in a reduced word thus holds on a tail, and finitely many tails suffice for the differences of a finite set.
The [normal form used in C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) then gives separation, with vertex injectivity covering words of length zero.
For an infinite graph the finitely many edges and the tree paths linking their vertices to the base lie in a finite connected subgraph.
Any purported reduction to the identity by presentation relations would already hold in such an enlarged finite subgraph, where the same reduced path test applies.

**Source finding.**
The cited inputs suffice at the scopes used.
I checked the [C1292 logarithm argument](../../claims/Yin_C_A1292_v1.md#logarithms-with-a-fixed-change-of-inputs) through [C1287 (3)](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) and the [C515 resolvent calculation](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
The recorded [BBL21 (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) applies to bounded selfadjoints over a general base after normalizing the trace.
At fixed \(s>0\), the positive resolvent is bounded below by \((\|T\|+s)^{-1}I\), allowing the norm limit and inversion of its expectations.
The [FK52 finite-tracial argument](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) supplies the derivative and bounded products, including products on the supports in C726.
The HS07 unit above supplies Proposition 2.24 with the corner weights restored to the summed trace.
The [DW13 v3 source account](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) identifies Proposition 3.7 and Corollary 3.9 on p. 23 and Remark 3.13(ii) on p. 25 for vertex inclusions and nonempty reduced loops.
I used these established inputs at their recorded statements and inspection depths without a new audit of the original source proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1313_v1.md#statement) | All graph and coefficient hypotheses, both comparisons, sharpness, separation, eventual equality and determinant class under the stated assumptions, including intersections. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1313_v1.md#argument) | Whole argument and cited inputs at use, including the individual normal copies, shared projection, singular chain, cost, net limits and reduced loops, with the final clarification on determinant class. |
