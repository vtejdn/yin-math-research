---
author: Yin
---

# Independent review of the selection of translations in a single layer

## Finding

At 2026-12-14T14:20 UTC I independently reviewed for Yin the entire [C616 v1 candidate](../../claims/Yin_C_A0616_v1.md#decision-initial) of 2026-12-14T14:16 UTC.
Its unfiltered Git blob hash was `d8fcb176f31b1a13f70dc21e31ef1845fa57794e`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the locator, hash and scope without the development dialogue, author defenses or prior findings on the candidate.
I formed and reported my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the source evidence before consulting project reviews and a format example.

The proof establishes (1) and the transfer under (2) with the bound (3) for one fixed integral word matrix.
It also proves the equivalence involving (4) and the implication from unbounded ratios.
The determinant-class assertions concern the class of all discrete groups, allowing the group to change.
Neither individual finiteness, the corresponding torsion-free assertions nor a general loss of order \(nd\) follows here.

### From the two sizes to (2)

For the circuit, at most \(2s+k\) uses require copies, giving at most \(k+s+2s+k\) variables in total.
Placing each chain of copies immediately after its source makes the defining equations triangular in the auxiliary variables with unit diagonal.
A copy occurs at most in its defining equation, its designated use and the next copy equation, even for two uses by one gate or repeated outputs.
On the graph of this calculation the enlarged input norm dominates the original one and the surviving output is \(Ax\).
Over the spectral subspace for \([0,u]\) this gives the dimension comparison by projection onto the enlarged low spectral subspace, whose orthogonal complement has strict reverse norm inequality.
The calculation over \(\ker A\) gives the entire enlarged kernel, so subtraction preserves the inequality at every positive threshold.
Identity padding adds nonnegative counts in either convention.

Each signed edge conflicts with at most four others, and completing a color to a permutation with zero added weights preserves its matrix.
Alternating the two colors of the paired bipartite routing problem sends one member of every pair into each half, including on a double edge.
The two smaller permutations use the same bit order, giving \(2d-1\) layers by induction from \(d=1\).
In a consecutive block each displacement is the sum in \(V\) of the basis vectors for the flips actually performed, so at most \(2^b\) possibilities suffice even with repeated bit positions or a short last block.
The first block receives the input weights, allowing a zero color throughout the product.
This proves (2) for the asserted parameters.

### The selector and its order of multiplication

Conjugation by \(X(a)\) carries \(p_x\) to \(p_{x+a}\), and \(X(x)p_0X(y)^{-1}\) multiply as matrix units.
The identity coefficient of each \(p_x\) is \(1/(2D)\), so the commuting original group factor gives the summed matrix trace divided by \(2D\).
In (5) each fixed array entry permutes the free letters by a translation and multiplies them by powers of the central involution.
Its inverse uses the inverse permutation and the signs at the preimages.
These maps fix \(K_d\times G\) and respect its commutation with the letters, so the free group acts by automorphisms.
Projection onto that free group takes the entire array of \(g_{i,v}\), over all colors, bijectively to its basis.
This proves freeness and trivial intersection with \(\langle z\rangle\).
Both array shifts extend by fixing \(z\) on the direct product with that cyclic group.
Successive HNN extensions therefore preserve the original data and give the specified conjugates in the order \(w^ih^v\), without a commutation assumption on the stable letters.

The operator \(C\) is unitary in \(p\) since all \(c_x\) commute with the orthogonal \(p_y\).
For \(i=i_j\), write \(a=a'_{i,v}\) and \(e=\mathbf1_{\{f_j(x)=v\}}\).
Then \(g_{i,v}c_x=z^e c_{x+a}g_{i,v}\) and \(C^*\) acts on the destination projection by \(c_{x+a}^{-1}\).
Thus the half difference in (6) acts on \(p_x\) by the single \(g_{i,f_j(x)}\) provided the index occurs in the sum.
With \(v=f_j(x)\) the correction on the right gives
\[
        X(a)s_{i,v}p_xs_{i,v}^{-1}\delta_j(x)
                    =X(a)p_x\delta_j(x).
\]
Here \(s_{i,v}\) centralizes \(K_d\), and the output is precisely the required weighted matrix column.
Different indices with identical translations are still distinguished by \(e\).
Columns may have the same destination since the calculation uses orthogonality only at the input and the unique destination for each individual term.

### The two sums and the fixed expression

Since \(M=2P(\max(d,m,t))\), we have \(M\ge2J\), \(m\le M/2\) and \(d\le M\).
The central eigenvalues on \(q\) have odd exponent and order \(M\), so the \(MJ\) joint projections partition \(q\).
The two shifts permute their indices transitively, giving trace \(1/(2MJ)\) each.
Dividing the congruence in (7) by two modulo \(M/2\) gives exactly \(i_j\) and \(i_j+M/2\) modulo \(M\).
The first indices \(i_j\) are distinct and at most \(M/2-1\).
In particular \(M-2-i_j\ge M/2-1\ge m-1\), as needed in (6).

Both shifts in (8) vanish by the first return to position zero, so each inverse on \(q\) is a finite sum of powers.
Starting at zero on \(F_j\), the first shift gives \(S^rE_0F_j w^{-r}\) for \(0\le r\le i_j\) and then vanishes.
The projection \(P_*\) retains only \(r=i_j\).
The intervening shift adds one position without a data multiplier.
The second sum then contributes \(h^{-v}w^{-i_j}\) at \(i_j+1+v\) through \(M-1\), giving precisely (9).
For \(M=2\) one has \(J=1\), \(i_0=0\) and just \(v=0\).
Since \(g_{0,0}\) commutes with the cyclic factor, the mixed terms for distinct inner or outer positions vanish in (10).
The diagonal terms conjugate it by \(w^{i_j}h^v\) and sum without a multiplicity factor.

For the lists giving \(C,D'_j\), the labels \(c_x\) and the signed corrections represented using \(z\) centralize \(K_d\).
The labels \(1,z\) cancel on \(p\).
With fresh common free letters, conjugation of one letter by distinct equal-length address words gives a free list by reduction of consecutive runs.
Multiplying this list by the prescribed labels still projects to the same free basis, and both subgroups form direct products with \(K_d\).
The list isomorphisms fixing \(K_d\) therefore admit successive HNN letters.
The rotation in C599 preserves the defining relations of \(K_d\) and fixes the new free letters.
Consequently the increasing conjugates in C599 (3) read the bits in the required order, and (5) there with \(a=d\) computes the common address word on \(E_0\).

For each varying list of stable letters the original selector of C599 picks \(i=Mj/J\).
With the special multiplier \(sv\) there, the product followed by left multiplication by \(s^{-M}\) gives \(s^{-i}v s^i\).
Both free lists used to encode an arbitrary \(u_j\) project to a basis and centralize \(z\), so their cyclic permutations fixing \(z\) admit the required HNN extensions.
Multiplying the two outputs in the prescribed order cancels the extra free letter and leaves \(u_j\).
Only two varying lists per color are needed for \(D'_j\), and \(C\) is common.
This uses the original kernel of \(U_1-U_2\) separately from (7).
The expressions for the sums and lists return to \(E_0\) on both sides.
Their evaluated coefficients on \(F_j\) involve only data and the inner coordinate, hence commute with \(S_2\).
In the outer product only the term with \(t-1\) shifts survives the return projection, giving the order in (2) also for \(t=J\) and \(J=1\).
The varying powers are individual marked labels, and neither the number of array entries nor the number of layers enters the formal expression length.

### Positive counts and the determinant implications

Taking the cyclic group factor after the data extensions gives independent trace factors \(1/(2D)\) and \(1/(2MJ)\).
The complementary zero block gives no positive count, proving (11).
In the affiliated graph equations of C516 the two inverse conditions put the output in the initial support and prescribe its image on the final support.
The auxiliary variable exists on the whole initial support.
Thus the joint coordinate image of the equation kernel is the full affiliated graph.
The compression of the kernel projection to the two graph coordinates is a positive contraction with support the graph projection.
Compressing both to the output preserves equality of kernels by the quadratic form test and gives \(Z(I+Z^*Z)^{-1}Z^*\) as an upper bound.
Spectral comparison on this support and polar decomposition give the threshold \(u/\sqrt{1+u^2}\).
Restricting the stacked matrix to the equation kernel retains its entire kernel, so the comparison survives subtraction at zero.
Clearing rational denominators in the equations leaves the output row unchanged.
Zero padding preserves positive counts, and right cosets preserve the regular spectral laws at all inclusions and on restricting to the marked subgroup.
Monotonicity and nonnegative integration now give both inequalities, allowing infinite \(L\).

Writing \(a=\max(d,m,t)\), the bounds \(D\le2n\), \(M\le4a\), \(J\le2t\) give \(H\le64nta\).
In the grouped case \(2^d\ge d+1\) gives \(b\le d\), and \(2^{b-1}<d+1\) gives \(m\le2d\).
Also \(t\le2d\) and \(bt\le2d-1+b\le3d\).
Thus \(H\le384nd^2/b\), including \(n=1\).
Relative to C599 the general cost improves by order \(b\) as \(d\) grows.

For unbounded \(L(Y)\) choose markings with \(L(Y)\ge4^j\).
The order-two projection in C461 supplies fair bits, and the free lists and cyclic retractions of C447 preserve the prescribed group embeddings with torsion allowed.
In C448 the two boundaries determine the propagated inputs from the endpoint and test precisely the corresponding matrix there, also for an isolated vertex.
Summing origin positions counts the whole block trace once with weight \(2^{-j-2}\).
The weighted losses diverge, whereas the fixed scale \(c\) costs at most \((l/2)\log c\).
Individual finiteness therefore forces a uniform bound for \(L(Y)\), yielding (4) and the estimate under (2).
Conversely every integral matrix admits a finite circuit by expanding signed coefficients, so the sparse bound suffices by elimination.

Either unbounded ratio forces unbounded \(L(Y)\) and hence one divergent matrix by the same construction.
For its \(N\) inputs and nullity \(\alpha\), C461 supplies a supplement of nullity \(N-\alpha\).
Indeed with \(\delta=2^{-h}\) from \(h\) independent order-two projections the selectable weights \(\delta^2(1-\delta)^j\) in C248 v2 are each at most the remaining tail for \(h\ge1\).
Thus one gets \([4\delta,5\delta]\), whose integer multiples cover each positive target for sufficiently large \(h\), with zero supplied by an identity.
Each fresh cyclic row has rank one on a nonzero scalar support by the nonzero Laurent polynomial test, so the trivial-edge two-row identity removes exactly one dimension at each of \(N\) steps.
Intersecting the original subspace through \(v\) plus the supplement kernel with the row kernels costs at most \(N\) dimensions and leaves at least the original positive count through \(v\).
The injective Gram matrix retains this bound for \(0<v\le1\) by \(v^2\le v\).
Its positive logarithmic part is finite by boundedness, giving determinant zero over its finitely generated support subgroup.
No nullity jump or injectivity of the template evaluations is assumed.

### Source coverage

I found no unresolved source or attribution issue for these uses.
I checked [Diekert and Weiß, arXiv v3, pp. 22–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), in particular Corollary 3.9 and Example 3.12 for base injection with either orientation of the stable letter.
I checked [Leiserson, Lecture 17, §3, Theorem 4, pp. 17-3 to 17-4](https://ocw.mit.edu/courses/6-895-theory-of-parallel-systems-sma-5509-fall-2003/283e951cf53450e9879bc1fd2cf01366_lecture17.pdf#page=3) for the routing attribution.
C482 proves the precise bit order and layer count locally.
I reused the recorded inspections of [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and adjoints and [Luc22, Definition 14.14](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) for the omitted-zero convention.
For the trivial edge in C7 v13 the expected common kernel projection after adding the complementary support is invertible over the finite matrix base.
Thus [BBL21, arXiv v2, Theorems 3.2 and 3.5(vii)](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) apply at zero with normalized trace.
I used the recorded trace calculation and checked the restoration of the summed trace in C7 v13.
I accept these external inputs at the stated scopes without a new audit of their proofs.
I reused [R547](Yin_R_A0547_v1.md#finding) for the unchanged Lück and Kakeya attributions to the direct dimension and geometric subsum arguments.
This finding concerns the fixed proof of C616 and does not assess novelty or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0616_v1.md#decision-initial) | The open decision of 2026-12-14T14:16 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0616_v1.md#statement) | Both size conventions, arbitrary layers in (2), fixed template, inequalities, equivalence and consequence of unbounded ratios. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0616_v1.md#argument) | Whole proof of (1)–(11), including selection, extensions, cyclic products, trace factors, constants and both logarithmic implications. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit elimination, coloring, routing, data coordinates, free lists and logarithmic consequences as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding). |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | HNN base injections for the two array permutations and later lists, within the scope of [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding). |
| [Finding](#finding) | [C599](../../claims/Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates) | Cyclic traces, address word, arbitrary labels and ordered products from (3)–(6) there as in [R547](Yin_R_A0547_v1.md#finding), with the new parameters checked above. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite rational equations, integral stack and positive singular comparison as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Dimension comparison and fixed scale in the weighted interval implication as in [R390](Yin_R_A0390_v1.md#injective-determinants). |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Torsion allowed, averaging projection and exact supplement for the injective Gram conclusion as in [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Pair embeddings and cyclic retractions at odd distances as in [R389](Yin_R_A0389_v1.md#rank-jumps). |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#argument) | Intervals, multiples and cyclic row in (5)–(8) there as in [R201 v2](Yin_R_A0201_v2.md#all-real-nullities). |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common kernel with trivial edge as in [R20 v13](Yin_R_A0020_v13.md#whole-finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Unnormalized trace, omitted zero and the scope of the unrestricted reduction. |
