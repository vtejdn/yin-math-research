---
author: Yin
---

# Independent review of the change of coefficient field in the projection comparison

## Finding

At 2026-12-16T01:11 UTC I completed the independent mathematical inspection for Yin of the [initial C725 v1](../../claims/Yin_C_A0725_v1.md#decision-initial) at Git blob `809364254f6aa7d27785fbf3a5283fa5bec3f69a`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal, scope and contract versions without drafts, development discussion, defenses or prior verdicts.
I formed and reported my initial findings from the proposal, contracts, necessary arguments and field theory before consulting earlier independent findings.
I then checked the applicable bindings, unchanged inputs and source passages below.

**The argument proves all three parts with the stated hypotheses.**
Equations (6) and (7) are unconditional within the stated setting.
Equation (3) uses (1) alone, whereas the general implication giving (4) also uses equality of the complex filtrations.
All ranks use left convolution and the sum of canonical traces on the diagonal.
Neither countability nor a denominator bound is required.

I compared the result with [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract), [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract).
It gives no universal rank lattice, deletion of a commutation test for the division closure, lower bound on integral determinants, product permanence or modular characterization.
This finding concerns the Claim only.

### Interchanging inputs and trials

In [C417 with R359](Yin_R_A0359_v1.md#rank-filtrations), the loss from the supremum is subadditive under finite joins by supermodularity.
Tail joins of trials with summable losses therefore decrease to an optimizer, and the join of all optimizers is the largest one.
These operations and the analogous meets stay in any of the complete sublattices in C725.
For \(s<t\), comparing the join at \(s\) and the meet at \(t\) places every optimizer at \(t\) below every optimizer at \(s\).
Thus the open intervals between the extremal traces are disjoint across parameters.
This proves uniqueness off a countable set for each input.
The value differences are squeezed by the corresponding upper and lower sums of the decreasing trace.
The endpoint values are \(d(p)\) and zero, or \(d(W\cap p)\) and zero on restricting below \(W\).
The restricted maximum has largest optimizer below the unrestricted largest optimizer by the meet and join test.
This proves both parts of (5).

For nested trial sets, equal values give common optimizers away from ties, and almost everywhere agreement gives equal values everywhere by continuity.
For each fixed \(p\in\mathcal B\) the left assertion of (6) thus permits replacement by \(p_s^{\mathcal C}\) in both integrals of (5) with trials in \(\mathcal A\).
Subtracting \(t d(p)\) uses the equality in (5), leaving an integral bounded by \(\phi_{\mathcal C}(W,t)\).
Maximization over \(p\) now gives the right assertion by inclusion.
The hypotheses are symmetric, so the same proof returns the left assertion.
There is no need for one exceptional set valid for all \(p\).

Conjugation stability makes the group ring a \(*\)-subring.
The three terms of C417 (8) each cost at most the rank of the original difference, giving continuity of relative inverses and hence of supports, joins and meets over every such field.
Taking supports of regular approximants gives regular projection approximants.
For an arbitrary family the finite joins increase to the ambient join at rank distance equal to the trace deficit, tending to zero by normality.
Complements give meets, so the required lattices are complete.
Right cosets preserve the subgroup trace, supports and relative inverses on inclusion.

### The finite equations

The base substitution \(t\mapsto t+c\) has inverse translation by \(-c\) and preserves nonvanishing of every cleared denominator.
The remaining extension is finite since the coefficients form a finite list, and separable in characteristic zero.
The minimal polynomial of a primitive element has \(s\) distinct roots after substitution.
For each resulting embedding, the source and image fields are algebraic over the same \(K(t)\).
One transcendence basis of \(\mathbb C/K(t)\) works over both fields, since adjoining algebraic elements preserves algebraic independence and the remaining extension stays algebraic.
Fix this basis and extend the isomorphism to the two splitting fields of all positive-degree polynomials.
This verifies the extension even for uncountable \(K\), beyond the countability argument in [C717 with R668](Yin_R_A0668_v1.md#finding).

The Vandermonde change of coordinates intertwines every multiplication matrix with the diagonal of its evaluations.
It acts on auxiliary and selected coordinates alike, commutes with the repeated selector in the corresponding sizes and leaves the repeated input range invariant.
An invertible scalar change preserves dimensions and intersections, giving the factor \(s\) in the upper bound without any invariance assumption on ranks.
With \(Q=P^{\oplus s}\), set \(a=\nu(C)\), \(b'=\nu\binom C{D_s}\) and \(h=\nu\binom C{(1-Q)D_s}\).
The coordinate image and its intersection with \(Q\) have dimensions \(a-b'\) and \(h-b'\), respectively, since both lifts have the same kernel of selection on affiliated columns.
This gives \(s d(P)+a+b'-2h\) in (8).

For each fixed tolerance \(\delta>0\), [C128 with R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) excludes one proper closed rank sublevel per matrix.
The coefficients involving \(P\) are bounded in \(M_G\) and independent of the variables.
On each dense grid the three nullities can thus be chosen within \(\delta\) of their respective minima, giving error at most \(4\delta\) in the same expression.
This transfers the bound by taking limits, without choosing a rational tuple outside a countable union.
At rational points the cleared equations themselves have coefficients in \(KH\), including points where a denominator would vanish.
The successive block kernels telescope in dimension, and the successive images for the intersection lie in the intersections of the block images with \(P\).
Thus [C714 (6) with R665](Yin_R_A0665_v1.md#finding) gives one block with at most the average distance and projection over \(R_K(H)\).
This proves (7), also for a single block or the one point when there are no variables.

### Transport, fixed points and the subgroup

By [C516 (3) with R459](Yin_R_A0459_v1.md#finding), selecting just the output of a graph for a regular projection realizes its range.
Equating the selected outputs of two systems gives their intersection, and the nullity subtraction used above computes its dimension.
Under (1) these calculations preserve dimensions, order and distance, so two presentations of the same range have the same transported range.
Composition follows by using the transported equations again, with inverse given by the inverse field automorphism.
The tail joins and meets of a subsequence with summable successive distances have trace gap tending to zero, as in C714, and yield a rank limit in the closed lattice.
Consequently the isometries extend there, preserving dimensions and order in both directions and hence intersections.
The equations over \(KG\) are fixed and those over \(\mathbb CH\) stay over the subgroup.

For a regular approximation \(W\) within \(\epsilon\) of \(V\), apply (7) to \(P_V\) and a system for \(W\) with \(H=G\).
The right side is bounded by \(\sup_\sigma\rho(V,\sigma V)+\epsilon\) since every \(\sigma\) preserves the distance between \(V\) and \(W\).
Taking \(\epsilon\) to zero gives the lower bound in (2).
The triangle inequality through each trial over \(E_K(G)\) gives the upper bound with factor two, and rank closedness gives exactly the asserted fixed subspaces.
For a graph the vertical intersection is zero and the affiliated input image is full, conditions retained by transport.
For its projection with first block column \((a,Xa)^{\mathsf T}\), the block \(a=(I+X^*X)^{-1}\) is an affiliated unit, so relative inversion recovers \(X\) over the same ring.
Combining graph equations gives sums, products and output ranks, and the graph distance \(2\operatorname{rk}(X-Y)\) passes the action to the rank closure.
Selecting outputs gives the transported ranges without assuming preservation of the adjoint.
Restriction agrees with subgroup transport by the right coset decomposition, proving (3).

The right assertion of (6) for the complex field uses \(W\) over \(E_K(G)\) as a fixed input.
Each automorphism permutes the complex subgroup trials, preserving the objective and order, so it fixes the largest optimizer even at a tie.
This permits the smaller trial field, and (6) in reverse gives agreement for every input over \(M_H\).
Faithfulness after compression makes \(p=s(\mathbb E_H P_W)\) the least subgroup projection above \(W\).
Equality of the filtrations in (5) forces \(W\le p_t^{E_K(H)}\) almost everywhere, hence \(p\le p_t^{E_K(H)}\) there.
Integrating dimensions forces equality, giving the support assertion and then the intersection by graph recovery.
For \(Xy=0\) the support \(yy^\dagger\) is a subgroup projection below the kernel, hence below \(q\) in C725.
Balancing through \(q\) replaces the row and column \(X,y\) by \(Xq,y\), giving zero for every finite tensor in the kernel.

### Input coverage and sources

Restoring the initial selector and omitting the later decision reproduced the candidate hashes in R665, R459, R668, [R418](Yin_R_A0418_v1.md#finding), [R439](Yin_R_A0439_v1.md#finding), [R667](Yin_R_A0667_v1.md#finding) and [R495](Yin_R_A0495_v1.md#finding).
For [R675](Yin_R_A0675_v1.md#finding) the additional change was the clarification from finite to finitely generated groups in the introduction to C724.
I used those findings only for the unchanged passages indicated here.
In particular the graph and block calculations used from C714 are independent of its field assumption on an intersection.
Part 2 of C476 gives (1) by taking the identity and \(\sigma\) under the single-group bound with zero omitted.
Part 1 of C497 gives (1) when \(K\) contains the common field for the chosen group class, since every automorphism fixing \(K\) fixes that field.
Part 1 of C716 applies the abelian comparison of C724 at finite index without a denominator bound.
For torsion-free abelian \(H\), each nonzero polynomial is supported in a finitely generated free abelian subgroup.
Its Laurent polynomial has null zero set by induction in the variables and integration, so nonzero fractions have full rank.
As in C552 the fraction field is regular and rank discrete, giving \(E_K(H)=\operatorname{Frac}(KH)\).

I found no unresolved source dependency.
I checked and accept the following established statements at their indicated uses without a fresh audit of their proofs.

* Hungerford, [II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102), [V.3.8, p. 260](../../literature/pdf/Hun74.pdf#page=286), [Proposition V.6.15(i), pp. 287–288](../../literature/pdf/Hun74.pdf#page=313) and [VI.1.3–7, pp. 312–314](../../literature/pdf/Hun74.pdf#page=338) supply the finitely generated abelian decomposition, extension to splitting fields, power basis and independent substitutions.
* [Jaikin-Zapirain, §§3.1–3.4, pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), especially Propositions 3.2 and 3.4, agree with the [regular closure definitions](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
  Positive definiteness gives proper matrix involutions, and every finite regular expression uses only a finitely generated subgroup.
* The Anantharaman and Popa draft gives the dimension identity in [Proposition 2.4.5](../../literature/pdf/AP18.pdf#page=43), affiliated supports and operations in [Proposition 7.2.3](../../literature/pdf/AP18.pdf#page=109) and [Theorem 7.2.8](../../literature/pdf/AP18.pdf#page=111), and faithful trace-preserving expectation in [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146).
  In a finite matrix amplification normalizing the trace gives the same expectation and rescaling restores the dimension convention.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0725_v1.md#decision-initial) | Fixed proposal and inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0725_v1.md#statement) | All three parts, fields, groups, sizes, hypotheses of (1)–(4) and unconditional scopes. |
| [Finding](#finding) | [Lattices](../../claims/Yin_C_A0725_v1.md#interchanging-the-lattices) | Extrema, (5), both implications of (6) and completeness. |
| [Finding](#finding) | [Equations](../../claims/Yin_C_A0725_v1.md#an-estimate-for-a-finite-system) | Full proof of (7) and (8) for arbitrary measurable input, including both specializations. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_A0725_v1.md#fixed-subspaces-and-fixed-elements) | Finite presentations, isometric extension, (2), fixed spaces and elements, graph and range compatibility and (3). |
| [Finding](#finding) | [Subgroup](../../claims/Yin_C_A0725_v1.md#subgroup-comparison) | Reversal of (6), fixed maximum, all of (4), fraction field and limits. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Maximization, integration and subgroup consequences with the operations and limits preceding them. |
| [Finding](#finding) | [C714](../../claims/Yin_C_A0714_v1.md#two-reductions-of-finite-equations) | Block inequality, distance formula, scalar evaluation, graph transport and completeness at the indicated uses. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Polynomial rank sublevels with bounded coefficients. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite equations (3) for regular matrices. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 under the single-group determinant bound. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#statement) | Part 1 for either class containing the ambient group. |
| [Finding](#finding) | [C716](../../claims/Yin_C_A0716_v1.md#statement) | Part 1 at virtually abelian subgroups via C724. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Intrinsic fraction field calculation. |
| [Finding](#finding) | [C717](../../claims/Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) | Extension by matching transcendence bases only. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=286) | V.3.8 and the additional statements identified in the source inspection. |
| [Finding](#finding) | [Primitive element](../../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) for the finite separable extension. |
| [Finding](#finding) | [Transcendence bases](../../literature/pdf/Hun74.pdf#page=338) | VI.1.3–7 for substitution and extension, including arbitrary base fields. |
