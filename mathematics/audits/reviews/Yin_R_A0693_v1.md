---
author: Yin
---

# Independent review of modular factorizations on weighted walks and coset spaces

## Finding

At 2026-12-16T04:11 UTC I independently reviewed for Yin the entire [C742 v1 proposal](../../claims/Yin_C_A0742_v1.md#decision-initial) at Git blob `ffd92c6d62059a6a084668399d1b47a2842a9798`.
I worked in a separate agent context and took no part in developing the argument.
I formed my first findings from the fixed proposal, the relevant [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#original-question), the necessary upstream mathematics and the rules before consulting earlier independent findings and checking the source passages below.
No proposer dialogue, author defenses, strategy discussions or drafts entered this review.

All four assertions hold, including the separate unit weight version and the more general kernel test in the proof.
These applications of C741 and C740 assume a strict deficit, and separation by stable finiteness still requires the corresponding property on all powers of the base.
The result provides neither such a base nor an equivalence between the determinant and modular conditions in A0008.
This review makes no Task completion assessment.

### Walks and the rank obstruction

Reversal inverts the ordered product and negates the weight.
Concatenating two based walks with equal label after reversing the second therefore gives equality of their weights by (2).
Concatenation also gives additivity, so the character is defined on precisely the group of based closed labels.
Take the empty path at the root.
The walk to \(u\), across \(g\) and back from \(v\) has weight \(-s_u+n_g+s_v\), giving (4).
The resulting labels generate the entire based group since multiplying them along a based walk cancels all inserted path labels.
The same cancellation on integer potentials proves the converse.
Distinct labels at fixed endpoints remain distinct under diagonal changes, and reversing such a change on the two factors preserves the product up to outer conjugacy.
Deletion only removes possible walks.

On restriction of scalars each surviving entry of a coefficient matrix has its original group label and weight, and the identity coefficient at each diagonal position stays one.
Each component of size \(d_i\) gives \(a_0d_i\) scalar positions, with isolated vertices treated as singleton components.
The row-to-column orientation of the graph is opposite to the action of the matrix on columns.
The height of the output minus that of the input is \(\chi(b)+s_u-s_v=n_g>0\).
Thus the principal matrix over \(F\) is unitriangular even with ties, loops and repeated endpoints.
A submatrix cannot have larger Sylvester rank, by the product inequality applied to coordinate projections and inclusions.
Consequently [C739 (3)](../../claims/Yin_C_A0739_v1.md#statement) gives
\[
 |F|a_0d_i\le r(A_{E,F})\le |E|r(A)
\]
for the restricted component \(A\).
For image \(m\mathbb Z\) with \(m>0\), use \(N\) consecutive multiples of \(m\).
The finite shifts enlarge the interval by a bounded number of places.
For zero image the singleton gives equality of the two cardinalities.
The same rank must therefore be full on all the components, whereas the two restricted factors give upper bound \(a_0w\) on their sum.
The contradiction uses only the listed character kernels and the upper comparisons.
It meets the premise of [C741](../../claims/Yin_C_A0741_v1.md#statement) without integral bounds or finite generation of the kernels.

For unit weights, the support subgroups after conjugation are finitely generated and (4) supplies the actions of [C740 (5)](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action).
Writing \(q\) for the lamp generator and \(b\) for the edge label, that relation gives \(t_q b t_q^{-1}=q^{\chi(b)}b\) and \(bq=qb\).
The proposed diagonal change therefore multiplies every added term by \(q^{s_u+\chi(b)-s_v}=q\), even for a trivial character.
It fixes the separate identity matrix.
For each of the two generators the resulting difference factors through \(2w\) columns.
Doubling and adding the two products gives \(8w\) in the [pivot construction](../../claims/Yin_C_A0740_v1.md#the-deficient-pivot).
Restriction of scalars and the rank-one integral blocks yield size \(2a_0d\) and upper rank \(a_0(d+8w)\), strictly smaller for \(8w<d\).
The action, stabilizer argument, permanence properties and reuse for fixed orbit data are unchanged.
Both constructions retain the unnormalized matrix trace and the omitted-zero logarithm through C739, with a nonzero kernel despite identity reduction.

### Minimality and both factors

Left and right multiplication by elements of \(H\) preserve \(H\) and its complement separately, proving the bimodule identity in either order.
The closed walk normalization of a factor uses one diagonal per side and the opposite changes on the other factor.
The identity diagonal coefficient prevents an isolated outer position and excludes width zero.
An isolated inner position of either factor makes its entire product contribution zero, contradicting least width.
If a factor graph is disconnected, each component consequently has both kinds of positions.
The total ratio is the average of the component ratios weighted by their numbers of outer positions.
Choose a component with ratio at most the average.
It yields a smaller principal example, since the columns of \(V\) or the rows of \(U\) in it use only its inner positions.

The lexicographic minimum exists among triples of nonnegative integers because the original example is eligible.
Normalization permutes the group coefficients within each entry bijectively.
A loss upon projection would lower the last coordinate at fixed size and width.
After the first projection its based labels thus generate the current group.
The second normalization conjugates those labels by an element of this same group.
The second projection must retain every coefficient of the first factor, so its target contains this conjugate generating set and equals the current group.
A change of base vertex within either graph also conjugates by a label in this group.

### Finite compressions and the infimum

With the right module basis \(h_x\), the label for \(x\to y=gx\) under left multiplication is \(h_y^{-1}g h_x\).
This gives exact matrix multiplication by cancellation at intermediate positions, with only finitely many intermediate terms for each input.
The restricted columns of \(V\) use only \(N_V(S)\).
Each new edge still determines the original one from its endpoints and label.
In graph order the representative on the right of one label cancels the inverse representative on the left of the next, also for reversed traversals.
The final label of a closed walk is a conjugate of the original label.
For \(M^*=V^*U^*\) each new forward edge traverses the old edge backwards with the same traversal label but opposite signed weight.
Thus the old total weight is the negative of the new one for arbitrary walks.
This gives the second neighborhood test independently of the first.

For a finite set \(D\) of translations on \(X=G/H\), take the convex set of tuples \((g\mu-\mu)_{g\in D}\) for finitely supported probabilities \(\mu\), with the sum of the real \(\ell^1(X)\) norms.
If its closure omits zero, separation and a choice of sign give a functional uniformly positive there.
Evaluating it on the tuples for point masses yields \(\sum_{g\in D}(f_g(gx)-f_g(x))\ge c>0\) for all \(x\), with \(f_g\) bounded by continuity on the unit vectors.
The invariant mean gives zero on this sum, a contradiction.
For an approximating \(\mu\), the finite sets \(F_t=\{x:\mu(x)>t\}\) for \(t>0\) satisfy
\[
 \int_0^\infty |F_t|\,dt=1,\qquad
 \int_0^\infty\sum_{g\in D}|gF_t\triangle F_t|\,dt
 =\sum_{g\in D}\|g\mu-\mu\|_1 .
\]
Summing before selecting \(t\) gives one nonempty set controlling every translate simultaneously, with arbitrarily small relative error and no countability requirement.

The bound \(|N_V(S)|\le w|DF\cup F|\) with \(|S|=d|F|\) gives the claimed approximation from above.
The upper bound tends to \(w/d\) even if some intermediate rows are unused.
For finite index all intermediate positions may be kept, giving exactly that ratio.
The finitely many labels of the compressed matrix and both factors generate a finitely generated subgroup of \(H\) on which the same identities hold.
Over the trivial group a directed cycle would violate (2), so ordinary triangular rank excludes every strict deficit.
Applying the approximation to the regular action of an amenable group with error smaller than its putative deficit excludes such examples there as well.
Hence a violation on either side of (3) would give a forbidden subgroup example.
Inclusion makes the capped infimum for \(G\) at most that for \(H\).
Approximation for every strict deficit gives the reverse inequality when the former is below one, and the cap gives it directly otherwise.
All these operations preserve the unit weight restriction.

### Quotients

Lift each surviving term separately, using the reversed lift for a backward traversal.
A walk with trivial projected label then has label in the kernel.
Conjugating by a root path preserves kernel membership and adds zero net weight.
The assumed vanishing of the character gives weight zero, including for the two-edge walk comparing representatives of a merged term.
A diagonal edge mapped to one would itself have weight zero, which positivity excludes.
The homomorphism of group algebras therefore preserves the required form with the original factor dimensions.
Torsion in the kernel suffices since the character takes values in \(\mathbb Z\).
This is a one-way construction for the quotient.

### Review reuse and sources

I checked the independent relationships and bindings in [R655](Yin_R_A0655_v1.md#finding), [R690](Yin_R_A0690_v1.md#finding), [R691](Yin_R_A0691_v1.md#finding) and [R692](Yin_R_A0692_v1.md#finding).
Restoring the initial selectors and omitting subsequent decisions in memory reproduced the recorded proposal blobs of C704, C739, C740 and C741 respectively.
I reuse their unchanged coverage only for the comparisons, extension constructions, integral and spectral conclusions and their inputs as specified above.
[C704](../../claims/Yin_C_A0704_v1.md#ranks-on-the-stabilizers-and-leading-coefficients) uses the Følner condition as a definition and supplies a comparison for the limit argument.

I checked [Hung and Li, arXiv v4, Definition 2.7, p. 7](../../literature/pdf/HL23--arxiv-v4.pdf#page=7) for the rectangular rank axioms, reversing the common order if necessary to obtain the upper triangular convention.
I accept [Hörmander, Theorem 2.3.2, p. 28](../../literature/pdf/Hor89.pdf#page=36) for separation of the closed convex set from zero in the real normed space above.
Convexity puts all its functional values on the same side of zero.

For attribution, [Malnič and Zgrablić, Sections 2.4–2.5, Theorem 8](https://www.mdpi.com/2073-8994/16/3/375) give the local group normalization with spanning tree paths, group products in traversal order and inverse labels for reversals.
This identifies the tree case of the path calculation.
[Bartholdi, arXiv v1, Definitions 2.1–2.2, p. 8](https://arxiv.org/pdf/1705.04091v1#page=8), [Definition 3.1 and Lemma 3.6, pp. 18–19](https://arxiv.org/pdf/1705.04091v1#page=18) and [Theorem 3.23, pp. 24–25](https://arxiv.org/pdf/1705.04091v1#page=24) identify the invariant mean, Reiter and Følner criteria for a group action.
Use the right action \(x\cdot g=g^{-1}x\) and finite set \(D^{-1}\) to recover the left translates above.
The proposal proves the required implication directly.
I checked the indicated source statements and conventions without auditing the entire external proofs or assessing priority.
I found no remaining mathematical dependency or source identification issue at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C742 v1 proposal](../../claims/Yin_C_A0742_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0742_v1.md#statement) | All four assertions, both weight classes, dimensions, quantifiers and limitations. |
| [Finding](#finding) | [Walks](../../claims/Yin_C_A0742_v1.md#converting-the-walk-condition) | Characters, heights, orientation, rank contradiction and modified twist. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_A0742_v1.md#restricting-a-factor-and-its-group) | Bimodule projection, both graphs and simultaneous minimality. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_A0742_v1.md#a-finite-set-in-a-coset-action) | Both supports, inherited weights, amenability, approximation, finite index, finite generation and infimum. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_A0742_v1.md#mapping-through-a-torsion-kernel) | General kernel test, merging, positivity and torsion. |
| [Finding](#finding) | [C739 v1](../../claims/Yin_C_A0739_v1.md#statement) | Exact coset comparisons (3) and restrictions to the indicated subgroups. |
| [Finding](#finding) | [C740 action](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Formula (5), finitely generated subgroups and fixed orbit data. |
| [Finding](#finding) | [C740 pivot](../../claims/Yin_C_A0740_v1.md#the-deficient-pivot) | Modified (6), remaining rank calculation and consequences. |
| [Finding](#finding) | [C741 v1](../../claims/Yin_C_A0741_v1.md#statement) | Infeasibility with no extra bounds, relative presentation, permanence and deficient lift. |
| [Finding](#finding) | [C704 v1](../../claims/Yin_C_A0704_v1.md#ranks-on-the-stabilizers-and-leading-coefficients) | Cyclic and Følner comparisons only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, signs, powers, evaluation faithfulness and separation scope only. |
| [Finding](#finding) | [HL23](../../literature/pdf/HL23--arxiv-v4.pdf#page=7) | Definition 2.7 for the unital group ring. |
| [Finding](#finding) | [Hor89](../../literature/pdf/Hor89.pdf#page=36) | Theorem 2.3.2 for real separation. |
