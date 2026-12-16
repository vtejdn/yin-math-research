---
author: Yin
---

# Independent review of the quadratic trace estimate and multiplier obstruction in C760

## Finding

At 2026-12-16T07:04 UTC I found all three parts of [C760 v1](../../claims/Yin_C_A0760_v1.md#statement) proved at Git blob `7fb22e983f4017d83512cbb44982b2b5b4b071ef`.
I reviewed for Yin in a separate isolated agent context and took no part in development or repair.
I formed and reported my initial conclusions from the fixed proposal, [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) at blob `0b4f0ddc4166a18c0e0e02f47cbf94636ff7c7f9`, the applicable rules and necessary mathematical and source inputs before comparing the independent findings on those inputs.
I received no development dialogue, working draft, proposed verdict or author defense.
I identified an additional attribution for the scalar incidence estimate, checked below, which the proposal proves directly.
There is no unresolved mathematical premise for the stated conclusions.

The field and omissions are fixed throughout each approximation test.
The normalized matrix trace here measures unitary approximation.
No lower bound or counterexample for the determinant with the summed matrix trace of A0007 follows.
In particular, the tests leave open arbitrary sequences in increasing dimension with no path, action or coefficient restrictions.
This finding makes no Task completion assessment.

### The two tuples and the gap

The directions are distinct because their first coordinate is one.
In the grids the direction of a marked line specifies the first coordinate of the point, so there is at most one mark on a given middle edge.
The translation at each marked point also uses each row and column only once.
The single-point subset satisfies the same three restrictions, including when empty.

Each edge occurs \(q\) times in the full triangle sum, by varying the other index at \(z\) or the point on the fixed line.
There are \(q^2\) lines per direction, giving degrees \(2q,2q^3,2q^3\) at the three vertex types.
The two-sided actions preserve both norms, and differentiation with right translation to the identity gives \(L\) on skew-adjoint entries for identical tuples.
In \(DL\) only \((V-UW)k_v\) remains.
Since \(UW(X)=r_{S'}V(X)r_S^*\), expanding at the two identity factors and taking the Hilbert sum proves (11).

In \(PP^*-LL^*\) the same-type blocks cancel and the three cross blocks from \(y\) to \(x\), \(w\) to \(x\) and \(w\) to \(y\) at their common vertices are respectively
\[
             -I/q,\qquad U/q^3,\qquad -VW^*/q^3 .
\]
Thus only the latter two comparisons need the incidence estimate.
For each fixed row or fixed column the middle edges correspond bijectively to all lines.
After the changes of coordinates in C760 the two differences are the nonconstant scalar incidence block and its negative, tensored with the identity.
On characters \(TT^*\) has eigenvalue equal to the fraction of directions on which the character is trivial on the entire additive line through zero.
Three such directions span \(k^3\), forcing a trivial character even over a nonprime field.
The two selfadjoint off-diagonal pairs therefore cost at most \(2\sqrt{2/q}\) together.
The omitted forms need no compatibility of the three actions, since their absolute values are at most \((\|x\|+\|y\|+\|w\|)^2\le3(\|x\|^2+\|y\|^2+\|w\|^2)\).
Disjointness on edges gives the remaining \(3/q\), so \(\delta_q<1\).

For (13) the added block from \(w\) to \(y\) is \((UW-V)W^*/q\) at each retained incidence.
Its adjoint has the same error estimate by the identity \(A^*-B^*=A^*(B-A)B^*\) for unitary actions.
This yields (14) with an operator norm on the input, without assuming that the relations have small operator norm errors.
For exact equations the positive lower bound gives an inverse on the whole Hilbert edge space.
In the decomposition of a kernel vector using this inverse, the \(D^*D\) term is orthogonal to the kernel and the \(LL^*\) term lies in it.
This proves (15) without a closure.
The skew-adjoint part commutes with the maps for conjugation actions.
In (16) the full \(B\)-labels also kill the omitted differential on the range of \(L\).
On its orthogonal complement \(L^*\) vanishes, and the same three-term bound on the disjoint omitted triples gives the stated factor \(3/(q(1-\delta_q))\).
Complexification preserves real norms, while a phase residual modulo integers need not be the residual of a real lift.

### Iteration and path scales

The weighted adjoint makes \(M\) the average of the identity and the mean neighboring transport, so it preserves entrywise contractions.
For \(a=Lf\) the two errors in testing (13) cost at most \(q^{-1}\eta^2+C_q\eta\|a\|_2\).
Absorbing half the gap and using \(\|L\|^2\le2\) gives (17).
For exact Hilbert space actions both errors vanish for every vector, with no operator norm assumption.
Starting at the identity gives initial discrepancy \(h\) by right unitary invariance.
The geometric sum of the discrepancies bounds the total displacement up to step \(j\) by \(C_q(h+j\eta)\).
The first step with \(\theta^jh\le\eta\) satisfies \(j\eta=O_q(h)\) for \(\eta>0\), including \(j=0\) when \(h\le\eta\).
For zero error the geometric tail is summable.
The resulting contraction at \(z\) intertwines the marked products up to \(C_q\eta\) by traversing the three edges.
Cyclicity leaves a trace error bounded by \(\|r'-r\|_2\|I-f_z\|_2\), which is \(O_q(h^2)\) because the three unitary differences telescope.
This proves (9).

At step size \(\sqrt\varepsilon\) there are at most \(1+L/\sqrt\varepsilon\) pieces with \(O_q(\varepsilon)\) trace error each.
For a common Hölder constant the squared distances sum to \(O(n^{1-2\alpha})\), so taking vanishing errors first at each fixed \(n\) gives the claimed obstruction for \(\alpha>1/2\).
The unitary norm identity converts separation from the identity at one endpoint and convergence to it at the other into trace separation.
Repeated copies preserve the averages.
Moving one of \(N_0\) copies at a time bounds the speed by \(O_q(\sqrt{N_0})\) and the squared displacement over intervals of length at least \(1/N_0\) by \(O_q(|\Delta t|)\).
The single moving block adds at most \(O_q(1/N_0)\) to the squared error.
The sum of the individual endpoint distances is \(\sqrt{N_0}\) times the original distance, giving the matching length scale when the endpoints are separated.

For fixed \(l\) the angular estimate gives \(O_l(\varepsilon)\) rounding error at each tuple.
The intertwiner has operator norm at most one, and telescoping the character averages costs only a constant depending on \(l\).
Thus the rounded spectral projections differ in normalized Hilbert–Schmidt norm by \(O_{q,l}(h+\varepsilon)\).
Their trace difference is bounded by the squared norm since the trace of the product is at most either individual trace.
On steps of length at most \(\varepsilon\) this costs \(O_{q,l}(\varepsilon^2)\) per step.
Only the two endpoints incur a linear rounding error, proving the stronger length bound.
Taking \(N_0\) comparable to the inverse squared error scale in the single-copy interpolation also controls the power relation on the moving block.
This sharpness statement presupposes such endpoints.

### The group and the action

The square-zero tensor factors of [C753](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) give the same left increment on each line and thus \(LX=R\) everywhere.
The leading-degree argument for the full boundary map detects an occupied tensor when the row and column sums vanish, since two occupied rows each supply two independent column vectors.
A competing coefficient at the same line symbol would require a higher degree.
The omitted summand therefore injects after dividing out the retained boundaries, and the lifted triangle has precisely that additive component.
The augmentation pushout of [C759](../../claims/Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity) retains its cyclic summand because the defining graph intersects that summand trivially.

For a surviving defect the one-point pullbacks translate the matching \(v=u+t_*\) onto the required matching at each grid point.
The product detects every required position, with more than twice as many such positions as the width \(q^3\).
For the binary grid transitivity gives simultaneous detection with ratio \(16\).
For the degree-four grid \(\beta K\cap C=\{0\}\) forces the three input coordinates to vanish successively, reducing to the one-point test over \(K\).
The sofic rank bound in C759 counts each nonidentity survivor with weight at least \(1/2\), since the kernel dimension of \(I-\sigma\) is the number of cycles of the permutation \(\sigma\) over any field.
These contradictions precede the projective restrictions in C759.
In particular its (5)–(8) supply no extra assumptions here.

In the connected graph vertex multipliers normalize a spanning tree by recursion, conjugating each triangle at its point.
For the resulting group a repeated almost invariant unit vector is displaced by the exact iteration by at most \(C_q\|Lf\|_2\), and the number of edges is fixed.
Small enough generator displacement therefore gives a nonzero invariant vector because all vertex values coincide on the tree.
For an affine action the translation equation is \(Da=0\) on retained triangles, so (15) gives one common fixed point by the same tree identities.
The signed edge cocycle has squared norm equal to the tree distance by cancellation.
The midpoint of a diameter pair of a bounded vertex orbit uniquely minimizes the covering radius, and an invariant edge gives fixed vertices without inversions.
For the column test, bi-invariance propagates vanishing errors to every fixed product of conjugates of relators and inverses.
For coefficient actions without inversions and with sofic vertex stabilizers, the finite marking and property \((T)\) now meet [C708](../../claims/Yin_C_A0708_v1.md#passing-to-a-vertex), which would give a detecting sofic image.
For a single omission the pushout and normalization witness exact order \(l\) after imposing centrality and the power relation.
This quotient inherits property \((T)\) and its marked subgroup is normal, finitely generated, killed in every sofic image and covered by the finitely presented \(C_l\) required in the second test of C708.

### The two copies and compact operators

The paths through \(z=0\) identify all row and column vertices by identity labels.
Thus \(L_{z,u}^{-1}R_{z,v}\) belongs to the based loop group.
As \(z\) varies, the common left cosets include the identity coset and are permuted by every common line increment, whose inverse uses \(-c\).
These increments generate \(B\) by spanning the directions and multiplying along one row or column.
Consequently the index is at most \(q^3\) at every base vertex.
A finite orbit of a nonempty finite set under a finite-index subgroup would produce a finite invariant union of sites under \(B\).
The independent mean-zero summands on nonempty finite sets must therefore vanish in any transported vector, by summability along each loop orbit.

The indicator-controlled swaps are compatible trace-preserving involutions on finite sets of sites and commute with site permutations.
For a tensor on \(b\) sites the selection event has probability at most \(b/m\), yielding convergence on fixed vectors by density.
The coefficient law on the identity vector and the full \(B\)-relation imply the exact transport law for the comparison actions.
Iteration from the identity gives invariant contractions tending to the identity in \(L^2\).
The involution \(F\mapsto s(F^*)\) exchanges the two multiplier roles after taking adjoints, so it commutes with the transports and fixes the polar parts of the limits.
The initial support uses only the first embedding by the loop argument, and the final support is its swapped copy.
Right multiplication of \(I-F_\nu\) by the complement of the initial support gives that complement, so its \(L^2\)-norm tends to zero.

Each color has the required marginal indicator law and the earlier swaps take place on disjoint sites from that color.
The resulting partial isometries have matching successive supports, with the same \(\pi_\nu\) at every stage.
Multiplying with the last factor on the left cancels the intermediate multipliers and gives (21) without adding \(m\) errors.
At the two endpoints the loop argument removes the color variable.
These arguments also apply when one or both underlying algebras are scalar.

The squared block weight \(t_r/d_r^2\) in (22) times the sum of the normalized matrix units times their adjoints gives \(z_r\), even when this block unit is not central in the ambient algebra.
The left norm follows by cyclicity and the right norm by adjoints.
Block permutations preserve dimension and trace, and approximation by \(c_0\in\mathcal C_j\) bounds the commutator by \(2\|c-c_0\|_2\).
The rank-one functional represented by \(x^*\) gives the correct linear dependence on \(x\).
The right rule uses \(K_{x,y}L_b=K_{xb,y}\) and \(R_jL_cL_{c'}=R_jL_{cc'}\), whereas the left rule needs \(L_{c'}L_cR_j\).
This explains the two isometries even for noncommuting coefficients.
The normal left and opposite right actions extend both rules from algebraic tensors.
The two maps agree asymptotically at every fixed vector by density and the isometry bounds.

For fixed \(m\) one may switch maps before and after the right multiplication in (21) with errors tending to zero as \(j\) increases.
The exact iteration for conjugation then yields (23).
Each positive eigenspace of \(H_{\nu,j}H_{\nu,j}^*\) is finite-dimensional, and the edge transports identify all spaces for the same eigenvalue.
The resulting tuple generates a finitely generated complex linear group, so a nonidentity mark would survive in a finite group by Malcev's theorem.
The positive eigenspaces span the closure of the range since a nonzero compact positive restriction to their complement would attain a positive eigenvalue.
It follows that \((L_r-I)H_{z,j}=0\).
The isometry now forces \(\iota_m(r-I)G_z=0\) for this fixed \(m\), hence \((r-I)\pi_z=0\) by the final support.
Only then is \(m\) sent to infinity, with \(\|r-I\|_2\le2\|I-\pi_z\|_2\).
The full label relation also places the crossed product word in the coefficient algebra.
Invariant finite levels of the inverse limit and the stated tensor products with trivial actions meet the density hypothesis.

### Bounded ranks and finite levels

For a path projection \(P\) at \(z\), the conjugation error is at most \(2|(r-I)P|_j\) by adjoints.
Replacing \(r\) by \(r^*\) leaves the latter norm unchanged.
At fixed iteration length the factors in \(DL\) and in both cross blocks of \(FL\) only extend the transported paths by finitely many steps.
Thus (24) suffices for the error terms of (17) after rescaling, with the same gap.
The norms of the initial projections are one at each vertex and the number of vertices is fixed.
Taking successively later tails for each fixed number of steps gives the three estimates simultaneously along a slowly growing number of steps.
In particular \(G_j\) has vanishing transport error and stays within \(C_q|L\pi_j|_j+o(1)\) of \(\pi_j\).

The trace bound leaves at most \(4R(q^3+2q)\) eigenvalues at least \(1/4\) over all vertices.
A common gap inside \([1/3,2/3]\) therefore has positive width depending only on \(q,R\).
The overlap formula in the two spectral bases controls the transport of \(Q\) with this gap, and the inverse of \(G\) on the selected subspace costs at most three.
On the original projection and its complement separately, the two cutoff distances give \(|Q-\pi|_j\le3|G-\pi|_j\) without any dependence on the gap.
Bounded \(R\) converts the vanishing errors to ordinary Hilbert–Schmidt errors and hence forces eventual rank equality on all edges.
After subselection at a fixed positive rank at most \(3R\), leakage in either direction vanishes.
Compression and telescoping therefore give a limiting unitary tuple with exact retained relations and allow the marked identity on it to be transferred back.
Zero common rank is automatic.
The subsequence argument gives convergence on the whole sequence.
The only surviving cost is at most \(2|Q-\pi|_j\), explaining why the constant in (25) is independent of \(R\).

In (26) the rank \(d|B_k|\) refers to the action on \(\mathbb C^d\)-valued functions.
If (20) is realized on matrix-valued functions in the trace representation, left multiplication and translation act identically on each of the \(d\) columns, so one column gives the same normalized norms.
For fixed \(k,d\) the fibre projection and all its transports have diagonal block \((|B_k|/|B_j|)I_d\) at every site.
For any multiplier \(b\), taking the trace of \(b^*b\) against that diagonal and dividing by \(d|B_k|\) gives precisely the squared normalized multiplier norm.
All triangle words are multipliers, proving (24) and identifying the left side of (25).
Translations preserve the fibres as a partition and the fibre averages commute with the projection.
Applying the same norm formula to the residual multiplier and its adjoint bounds the commutator by twice the residual norm.
A vertex multiplication change conjugates the triangle and leaves the translation label intact.
Applying (26) on a subsequence realizing the lower limit yields the claimed necessity for each fixed level, without a uniform assertion for growing ranks.
If the coefficients converge in \(L^2\) on the inverse limit, density of finite-level functions and contractivity of \(I-E_k\) make the right side arbitrarily small by choosing a sufficiently large fixed \(k\).

### Source checks and prior coverage

After my initial assessment I checked the arrangements and bindings of [R711](Yin_R_A0711_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding), [R659](Yin_R_A0659_v1.md#finding) and [R476](Yin_R_A0476_v1.md#finding).
Restoring the initial selectors and omitting the later decisions in memory reproduced the recorded proposal blobs of C759, C753, C708 and C533 respectively.
I reused their unchanged independent coverage for the sofic rank test and grids, the polynomial matrices and lifts, the column and normal subgroup tests, and the comparison of support and color arguments at the interfaces checked above.
The adaptation to full tensor factors and the two successive limits were checked here.
I used [BS15](../literature/BS15/Yin_U001.md#bs15-u001) at the permutation-trace scope checked in R711.
I checked and accept [Nica, arXiv:1306.2385v1, p. 1](../../literature/pdf/Nic13--arxiv-v1.pdf#page=1) and the [finite residue field argument on p. 7](../../literature/pdf/Nic13--arxiv-v1.pdf#page=7) for each fixed finite-dimensional image, without rechecking the commutative algebra lemma.

I checked the 23 February 2007 draft of Bekka, de la Harpe and Valette on [pp. 89–90](../../literature/pdf/BHV08--draft-2007.pdf#page=95) for the signed path construction and bounded orbits, and on [p. 229](../../literature/pdf/BHV08--draft-2007.pdf#page=235), [pp. 250–251](../../literature/pdf/BHV08--draft-2007.pdf#page=256) and [p. 254](../../literature/pdf/BHV08--draft-2007.pdf#page=260) for the attribution and hypotheses of the link criteria.
The direct comparison above handles parallel edges and two different tuples.
I checked Popa, arXiv:math/0512646v8, [p. 21](../../literature/pdf/Pop07--arxiv-v8.pdf#page=21) and [pp. 32–33](../../literature/pdf/Pop07--arxiv-v8.pdf#page=32) for the invariant tensor argument, the property \((T)\) convention and the comparison representation followed by polar decomposition.
These are method comparisons, with no superrigidity theorem or simplicial action criterion assumed.

The proposal omits an attribution for the scalar incidence bound.
I verified it in Cioabă, Lazebnik and Li, [On the Spectrum of Wenger Graphs, arXiv:1402.3341v1, p. 1](https://arxiv.org/pdf/1402.3341v1#page=1) and [Theorem 2.1 (2), pp. 4–6](https://arxiv.org/pdf/1402.3341v1#page=4).
For \(z=(x,y,w)\) use their line \([x,y,w]\) and for \(i(z,t)\) their point \((t,tx-y,ty-w)\).
The last two quantities are constant along the line and specify it for fixed \(t\).
Their two adjacency equations are exactly incidence, so \(qT\) is the transposed incidence block for \(W_2(q)\).
Here \(2\le q-1\), and dividing the nontrivial spectral bound \(\sqrt{2q}\) by \(q\) gives \(\sqrt{2/q}\).
This identifies a result proved directly in C760 and uses no multiplicity formula.
I returned the attribution for inclusion with the source records.
I found no other outstanding source issue in the inspected uses and made no assessment of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C760 proposal](../../claims/Yin_C_A0760_v1.md#decision-initial) | Fixed input and all declared mathematical obligations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0760_v1.md#statement) | The three assertions with the stated omission patterns and restrictions. |
| [Finding](#finding) | [Two tuples](../../claims/Yin_C_A0760_v1.md#changes-along-paths-of-arbitrary-unitary-tuples) | Fixed q, one omission per edge, (9) and the dimension-free constants. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_A0760_v1.md#linear-maps-for-two-tuples) | Hilbert sums, degree weights, derivative and (10)–(11). |
| [Finding](#finding) | [Edge gap](../../claims/Yin_C_A0760_v1.md#the-estimate-on-the-edge-space) | Signs, incidence spectrum, deletions and (12)–(14) for inexact relations. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_A0760_v1.md#the-exact-kernel-and-the-additive-test) | (15)–(16), infinite-dimensional range and real lifts. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_A0760_v1.md#approximate-intertwining-at-the-vertices) | (17)–(19), stopping rule and trace comparison (9). |
| [Finding](#finding) | [Paths](../../claims/Yin_C_A0760_v1.md#subdivision-and-stabilization) | Subdivision, Hölder exponents, errors and lengths after diagonal repetition. |
| [Finding](#finding) | [Finite order](../../claims/Yin_C_A0760_v1.md#paths-that-also-keep-a-finite-order-relation) | Rounding, character projections, endpoint costs and conditional sharpness. |
| [Finding](#finding) | [Group](../../claims/Yin_C_A0760_v1.md#the-group-after-normalization-at-the-vertices) | Survival, sofic exclusion, property (T), fixed points, columns and prime central order. |
| [Finding](#finding) | [Tensor hypotheses](../../claims/Yin_C_A0760_v1.md#multipliers-over-independent-tensor-factors-and-finite-dimensional-invariant-algebras) | All assumptions of (20), scalar factors, profinite and crossed product applications. |
| [Finding](#finding) | [Loops](../../claims/Yin_C_A0760_v1.md#loop-labels-and-independent-coordinates) | Actual loop index and auxiliary mean-zero summands. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_A0760_v1.md#intertwining-two-independent-copies) | Independent swaps, polar supports, colors and (21). |
| [Finding](#finding) | [Compact operators](../../claims/Yin_C_A0760_v1.md#compact-operators-from-the-finite-dimensional-invariant-algebras) | (22)–(23), both isometries, spectral subspaces and iterated limits proving (20). |
| [Finding](#finding) | [Bounded ranks](../../claims/Yin_C_A0760_v1.md#a-necessary-estimate-on-the-actual-finite-quotients) | Hypotheses and proof of (24)–(25), common cutoff, subsequences and constants. |
| [Finding](#finding) | [Finite levels](../../claims/Yin_C_A0760_v1.md#coefficients-over-a-tower-of-finite-groups) | Statement and proof of (26), ranks, vertex changes and lower limits. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0760_v1.md#sources-and-scope) | Methods, checked inputs and additional attribution above. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Question, normalizations and limits of the application only. |
| [Finding](#finding) | [C759 matching](../../claims/Yin_C_A0759_v1.md#triangle-relations-and-restriction-of-the-indices) | Incidence, pullback and the translation matching. |
| [Finding](#finding) | [C759 grids](../../claims/Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity) | Both grids, survival and the central pushout. |
| [Finding](#finding) | [C759 rank](../../claims/Yin_C_A0759_v1.md#the-exact-weight-for-the-diagonal-test) | Sofic inequality and permutation cycles only. |
| [Finding](#finding) | [C753 labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | All triangle products and line increments. |
| [Finding](#finding) | [C753 degree](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | Full boundary injectivity over the integers. |
| [Finding](#finding) | [C753 lifts](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Additive component of the triangle. |
| [Finding](#finding) | [C708 vertex](../../claims/Yin_C_A0708_v1.md#passing-to-a-vertex) | Column metric with varying coefficient groups and sofic vertex stabilizers. |
| [Finding](#finding) | [C708 normal](../../claims/Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel) | Prime-order central subgroup and the coefficient family for this presentation. |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of the generated finite-dimensional images. |
| [Finding](#finding) | [C533 support](../../claims/Yin_C_A0533_v1.md#an-intertwiner-for-sparse-characters) | Invariant support by orthogonality. |
| [Finding](#finding) | [C533 colors](../../claims/Yin_C_A0533_v1.md#combining-the-characters-and-recovering-an-orbit) | Matched partial isometries by random colors. |
| [Finding](#finding) | [Links](../../literature/pdf/BHV08--draft-2007.pdf#page=235) | Chapter 5 attribution and criteria in Example 5.5.1 and Theorems 5.5.2 and 5.5.4. |
| [Finding](#finding) | [Trees](../../literature/pdf/BHV08--draft-2007.pdf#page=95) | Lemma 2.3.2 and Proposition 2.3.3, signed paths and the fixed point argument. |
| [Finding](#finding) | [Popa](../../literature/pdf/Pop07--arxiv-v8.pdf#page=32) | Definition 4.1 and the method of Lemma 4.2, with the comparison on p. 21. |
| [Finding](#finding) | [Wenger spectrum](../../literature/pdf/CLL14--arxiv-v1.pdf#page=4) | Theorem 2.1 (2) for the nontrivial scalar incidence norm only. |
