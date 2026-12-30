---
author: Yin
---

# Review of the two-generator embedding and the fixed determinant tests in C2590

## Finding

At 2026-12-30T18:36 UTC I independently checked the entire statement and argument of [C2590 v1](../../claims/Yin_C_A2590_v1.md#statement) for Yin.
I was an isolated reviewing agent outside proof development.
I formed the finding from the fixed proof, the original contract, the listed mathematical inputs and the cited source passage without prior review conclusions or development discussion.
The argument establishes the stated embedding and both determinant reductions.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) still asks whether the individual and uniform lower bounds hold.

### The group and the marking

C2535 retains the nonhalting case of C590 with \(a,b_0\) renamed \(b,c\).
In particular \(w\) has infinite order, so neither generator is trivial and they are distinct.
The restriction of any map into a sofic group kills \(w\), hence \(u,v,z_j\) in each copy.
The two disjoint triples of conjugates of \(J\) give independent free factors by free product normal form.
In their free subgroup the expressions \(v^j u^k v^{-j}\), for \(j\ge0\) and \(k\ne0\), distinguish both indices and are distinct from nonzero powers of \(v\).
The \(r\)-exponent separates these words from powers of \(r,br,cr\), whose reduced forms distinguish their bases.

The residues on each side of (5) fill \(0,\ldots,M-1\), with \(4,3\) used by the single nonloop.
The projected last labels start at \(z_6\) and remain distinct even for repeated or trivial entries of the marking.
This also works for \(n=0\).
In a reduced edge word, vanishing of (6) forces a run at one loop, since a reversal at the nonloop is forbidden.
The surviving powers are nontrivial after projection, proving both edge injections.
The normal form and the action without inversions in C377 apply to this amalgam and to the vertex free products.
The center of the finite orbit hull gives a fixed vertex for each finite subgroup, leaving only \(Q\) as a possible source of nontrivial finite subgroups.

Rows one through four express \(u',u,v',v\) successively in \(a,d\) with length \(O(M)\).
All required conjugates then have length \(O(M^2)\).
The next two rows give \(a=d=1\) in sofic images, and the remaining rows recover \(r,br,cr\), their primed copies and each \(g_j\).
Thus the words are uniform in the marking size and index, giving the upper length estimate and effective elimination in both kinds of presentation.
The abelianization is trivial since finitely generated abelian groups are sofic.
Under either metric in C658 (1) the composite into the permutation ultraproduct is trivial, so the image lies in its abelian kernel and perfectness kills it.

### Length and word tests

The signed count has defect at most three because only one noncancelling merger can contribute.
The word \(u\) is cyclically reduced with signed count one, and two applications of the defect bound give the uniform error six under conjugation.
For powers of the three other labels the absolute \(r\)-exponent already gives their cost.
This verifies (4), including negative powers.

For (7) the coefficient one on input edge length is essential.
Appending a reduced piece deletes a suffix and a prefix and permits at most one surviving merger.
Keeping the sources of a merged syllable together until it disappears leaves an interval in each original piece, with mergers confined to its endpoints.
On an untouched group syllable the projected power determines the cost exactly.
For an untouched intervening cyclic syllable with untouched neighbors from that piece, the two residue changes in (6) agree modulo \(M\).
Their difference has absolute value at most four, even for the repeated loops, so \(M\ge12\) forces equality and leaves \(k\) unchanged.

At most four sources per piece remain to charge, including the neighbors of interval endpoints.
For an exceptional group syllable with \(m\ge1\) surviving sources, (4) adds at most \(6m+3(m-1)+6\le12m\) to their edge costs, counting an individual letter as having zero input cost since its \(F\) is at most one.
For a cyclic syllable the error is at most \(m+1\) by division by \(M\), also for a pure block or a missing outer residue.
The source sets are disjoint.
Thus \(p\le 2l+1\le3l\) gives, for example, \(C_0=144\) when \(l>0\), while \(l=0\) uses the triangle inequality alone.

Each pinch charges its individual letters once, leaving at most \(C_0N\) abstract letters at every stage.
Appending \(q^{-1}\) to a positive-length reduced loop cannot create a pinch at an interior vertex.
Hence a representative of \(q\in Q\) reduces to a single left vertex label, whose retraction uses at most one marked letter per row or unconsumed letter.
This proves the lower estimate independently of \(n\).
For membership, the leading residue and subsequent terminal residues specify the rows, including the direction at the nonloop.
Removing the known conjugator before taking the signed count recovers the exact candidate exponent.
Exact division at the ends and checking the rebuilt word in the original vertex handle pure powers and all letters lost under projection.
Rows and prescribed conjugators have vertex length \(O(M)\), so counts, even on a failed parse, and all expanded queries are polynomially bounded.
At most \(N\) pinches with polynomial scans suffice.
The fixed polynomial algorithm in \(J\) and the oracle in \(Q\) therefore give the stated time bound.
The queries on the actual run suffice for continuity, and the uniform substitution gives the reverse word reduction.

### Determinants

The subgroup inclusion preserves every Gram moment and the trace mass, hence the whole compactly supported singular measure including zero.
Injectivity on group labels preserves coefficient costs.
For each class C561 provides a finitely presented tester inside the new group, which in turn belongs to that class.
These inclusions give the two opposite infimum inequalities for every template.
At a fixed order and integer cost budget there are finitely many lists of nonzero coefficient matrices on separate variables, including the empty list for the zero matrix.
Identifying variables can only lower the cost, so this gives precisely the bounded-cost infimum before stabilization.

The off-diagonal entry of \(R\) contains the distinct nonidentity generators, since the nontrivial perfect amalgam cannot be cyclic.
The triangular factor has identity augmentation and bounded inverse.
Its inverse is unitarily conjugate to it and has opposite logarithmic trace by polar decomposition, giving zero for \(R\).
The four entries cost at most \(1,4,4,17\).
Direct sum thus preserves the omitted-zero logarithm even at minus infinity.

In C560 at \(t=2\) the kernel of \(S\) has trace one, giving one copy of the spectral measure of \(A^*A\).
The complementary summand has zero kernel and separately finite logarithm by C560 (3) and (5).
Appending \(R\) gives size \(2k+2\), cost at most \(8\cdot2^{64}L^2+26\), unchanged nullity and error at most \(80k\log(4L)\), with bounded invertibility preserved.
The sum of squares preserves positivity in every unitary representation and the augmentation is the identity.
For finitely presented inputs one keeps the full group before taking the product with \(\Gamma\), so C561 supplies the required embedding in the fixed tester.
For a divergent template infimum, one embedding of the old tester times \(\Gamma\) works along the entire sequence.
With the product order in C560 (4) fixed, both Gram terms remain positive at arbitrary substitutions, even when the substituted letters fail to commute with the extra letters.
The original word coefficient cost bounds all specialization costs, keeping the error bounded with fixed extra letters.
This requires neither attainment nor a fixed finitely presented host for every individual divergence.

### Source scope

I found the direct mathematical inputs adequately identified and applicable.
In [Rolli, arXiv v2, Proposition 4](../../literature/pdf/Rol13--arxiv-v2.pdf#page=7), take trivial real coefficients, the zero function on \(J\) and the alternating function on the cyclic factor supported at exponents \(-2,2\) with respective values \(1,-1\).
The displayed split sum is exactly \(\psi\).
I checked that definition and statement for attribution and verified the estimate directly.
C2588 supplies the earlier use of the count.
I checked the listed project results at their uses, without a new audit of their transitive proofs, the entire external paper or the background discovery searches.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2590_v1.md#statement) | All embedding, word problem, metric, determinant and template assertions in both classes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2590_v1.md#argument) | Whole proof, including both free lists, (4) through (7), the algorithms, the stabilizing matrix and all direct mathematical uses. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, lower-bound quantifiers and limits of the reduction. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#the-two-lists) | Free list argument for the altered residue pattern. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Both tester embeddings and unrestricted template infima in (2). |
| [Finding](#finding) | [C2535](../../claims/Yin_C_A2535_v1.md#conclusions) | Retained nonhalting family in part 3. |
| [Finding](#finding) | [C590](../../claims/Yin_C_A0590_v1.md#statement) | Fixed word, sofic detection, torsion, finite presentation and polynomial word algorithm. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced loops and vertex inclusions. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Vertex stabilizers and absence of inversions on the tree. |
| [Finding](#finding) | [C658](../../claims/Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group) | Abelian kernel for both metric ultraproducts with finite coordinate groups. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#statement) | Formula (1) at two, with the reducing summands, constants, positivity and augmentation. |
| [Finding](#finding) | [C2588](../../claims/Yin_C_A2588_v1.md#word-lengths-during-reduction) | Earlier signed count on the free product. |
| [Finding](#finding) | [Rolli](../../literature/pdf/Rol13--arxiv-v2.pdf#page=7) | Split sum and Proposition 4 with the trivial real action. |
