---
author: Yin
---

# Independent review of determinant class for graphs and actions on products of trees

## Finding

At 2026-12-23T02:16 UTC I independently reviewed for Yin the [C1347 v2 candidate](../../claims/Yin_C_A1347_v2.md#decision-initial) registered at 2026-12-23T02:06 UTC.
I worked in a separate agent context with no role in developing or repairing the proof.
I received the fixed claim, the applicable rules and review scope, access to the named mathematical dependencies and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for comparison.
I formed my findings from the candidate and supporting mathematics before consulting reviews of the unchanged dependencies.
I received no development discussion, author defense or previous review of this claim.

The argument proves all four conclusions.
I found no unresolved mathematical step or missing source at the scope used.
The result gives individual finiteness for integral square matrices in the indicated classes by restriction of coefficients, with exactly the omitted kernel and unnormalized trace of A0006.
There is no sign estimate, uniform lower bound or Task completion assessment here.

### Rank denominators and trace conventions

Rank and nullity sum to the input size and both generate groups containing \(1\).
If a positive integer clears all ranks, their additive group is a subgroup of its reciprocal lattice containing \(\mathbb Z\), hence equals \(d^{-1}\mathbb Z\) for the least such integer \(d\).
Thus the definition agrees with C399 v4, and \(d\) divides every positive common denominator.
A cyclic subgroup of order \(m>1\) gives an averaging projection in the group ring of trace \(1/m\).
This verifies the torsion-free condition in the initial stage of C399 v4.

For \(L\le G\), left convolution over \(L\) repeats on each right coset \(Lg\), and the identity vector reads the original spectral measure.
This gives denominator divisibility for subgroups and preserves the omitted logarithm.
In the opposite direction, if \([G:L]=m\), the decomposition into left cosets \(g_iL\) turns a matrix over \(\mathbb CG\) into one with both dimensions multiplied by \(m\) over \(\mathbb CL\).
A group element \(a\) contributes \(g_k^{-1}a g_i\) in block \((k,i)\) when \(a g_i L=g_k L\).
For each spectral projection of the absolute value, right translations equate the diagonal vector traces at all \(g_i\) with that at the identity in each original input.
Thus restriction multiplies the entire measure by \(m\), including its atom at zero.
It multiplies the omitted logarithm by \(m\) and gives \(d(G)\mid m d(L)\) for finite \(d(L)\), as in C399 v4 (4).
This checks the use of Luc22 with left convolution, singular and rectangular matrices, and no normality assumption.

### The two assertions at each stage

The class \(\mathcal R\) and the stages \(\mathcal B_\alpha\) are the ones in C399 v3 and v4 respectively.
In particular the structural implication in [the iteration](../../claims/Yin_C_A0399_v4.md#the-iteration) preserves the very same stage.
At stage zero the stabilizers embed into the given integral-rank group and inherit its rank agreement by restriction.
The graph rank result gives integer ranks, and the kernel acting freely on the tree is free, so extension closure and subgroup closure in \(\mathcal R\) give membership.
At a graph successor the preimages of vertex stabilizers act on the original tree and the restrictions are still injective on the relevant intersections.
Preimages likewise preserve a directed cover or finite index, and limit stages introduce no new groups.
The one-point tree gives subgroup closure even for a group of infinite denominator.

First establish determinant class at a stage for **all** its members of finite denominator.
At stage zero the exact sequence with trivial kernel and quotient \(G\in\mathcal R\) meets the integral-rank hypothesis of C1346 (1).
The kernel has finite logarithms by finite-dimensional singular values.
At a graph successor, every vertex embeds in the whole group, so each has finite denominator and both lower-stage conclusions.
In particular both inclusions at each edge, including the two ends of a loop, have logarithmic agreement.
In C1345 v2 the fixed complex group labels and coefficients belong to the constant regular rings.
Only finitely many paths occur per matrix, and the two incidence flags match the edge flags with the largest maximizers also at ties.
Thus the single-graph transfer applies.
In a directed union a single member contains all entries' supports, with the same spectral law.
For a finite-index subgroup in the previous stage the two trace calculations above give the requisite descent of finite denominator and ascent of determinant class.

Now fix \(H\le G\) at this stage and form the ray of copies \(\Omega\).
The fold \(f\) takes \(u g_i u^{-1}\) to \(f(u)g f(u)^{-1}\), hence is injective on every conjugate of a vertex group.
The stage property applies to the action of \(\Omega\) on its tree without inversions.
C399 v4 gives **rank** agreement for \(H\le G\) independently of the logarithmic assertion.
Consequently (2) there gives \(d(\Omega)=d(G)\), since the rank groups summed over the ray are identical.
Determinant class has just been established for all such groups at this stage, including \(\Omega\).

This verifies every hypothesis in the reverse implication of C1346 (3).
In particular C399 v4 (3) gives \(R_\Omega\cap U_H=R_H\) for the edge group.
At every parameter and for each allowed metric sequence over \(H\), finite permutations of copies preserve the ordered objective of C1344 and fix the largest maximizer.
Every word outside \(H\) has infinite orbit by moving its reduced syllables to disjoint copies, so square summability forces the Fourier support of each projection entry into \(H\).
The intersection then puts the maximizer over \(R_H\), and it remains largest on the intermediate lattice for \(G\).
This includes \(H=G\) and requires no approximation of metrics by earlier stages.
The argument establishes conclusion 1 without a circular use of agreement.

For conclusion 2 only the vertex hypotheses enter C1345 v2.
The vertex denominators may have no finite common multiple.
A locally indicable group belongs to \(\mathcal R\) and has integral ranks by C399 v3, conclusion 1, applied to the trivial kernel.
A group containing it with finite index \(m\) therefore belongs to the next stage and has denominator dividing \(m\).

### Global and local bounds on products

For \(\ell\) factors the kernel of the factor permutation has index dividing \(\ell!\).
Its tuple stabilizers inherit membership and denominator divisibility by subgroup closure.
After subdivision, the original vertices and the new midpoints are preserved as separate types, so no edge can be inverted.
If a tuple has \(r\) midpoint coordinates, its stabilizer \(S\) permutes the \(2^r\) old endpoint tuples.
The kernel \(K\) of this action lies in each corresponding old stabilizer.
Thus \(K\in\mathcal B\), \(d(K)\mid D\) and \([S:K]\mid (2^r)!\) for the original common positive multiple \(D\).
Finite-index ascent gives \(S\in\mathcal B\) and \(d(S)\mid D(2^\ell)!\), also for \(r=0\).

With neither inversions nor permutations, induction preserves a given common positive multiple.
For the product of no factors, the empty tuple has stabilizer the whole group.
At a first vertex the remaining tuple stabilizers are precisely the full tuple stabilizers over that vertex.
The induction gives membership and the same divisibility for each first-vertex stabilizer.
Their least stages have an ordinal supremum, and one-vertex graphs ensure monotonicity.
The tree presentation therefore puts the acting group in the next stage after that bound.
Every edge includes into vertex groups with rank agreement at all subgroups, so C399 v4 (2) gives the least common multiple of the vertex denominators, which divides the given multiple.
Finite index returns to \(G\) after the subdivision argument.
If the old stabilizers have orders at most \(M\), they belong to the hierarchy by finite index from the trivial group and their ranks are ordinary complex ranks divided by their orders.
For integral \(M\) one may take \(D=M!\).
No vertex degree bound or faithfulness of the action is used.

For conclusion 4 take the permutation kernel first and then the subgroup \(P\) preserving the two color classes of the first tree.
Connectedness makes the additional index at most two, also for a single vertex.
The first action now has no inversions and keeps the original vertices.
For each such \(x\), a stabilizer of a remaining tuple \(y\) inside \(P_x\) equals \(P\cap G_{(x,y)}\).
Its denominator divides the positive bound at \(x\), and it belongs to \(\mathcal B\).
Conclusion 3 on the remaining factors gives \(P_x\in\mathcal B\) with finite denominator, including the empty remaining product.
Conclusion 2 applies to the first tree presentation of \(P\) even if those denominators are unbounded.
Taking a common ordinal bound again gives membership, and both membership and determinant class pass to \(G\) by finite index.
The proof makes no inference of finite \(d(G)\) from the separate bounds.

### Source coverage

I checked [Diekert and Weiß, arXiv v3, pp. 25–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=25), in particular Remark 3.13(ii), the coset and incidence descriptions, Lemma 3.17 for infinite graphs, Theorem 3.19 and Corollary 3.20.
I used [Luc22 U1](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) for the corrected convention and Theorem 14.18(4) of arXiv v2 and [JZLA20 U1](../literature/JZLA20/Yin_U001.md#atiyah-proof) for arXiv v4, Corollary 6.2 and Proposition 6.5 with trivial kernel over \(\mathbb C\).
I accept these source inputs at the stated scopes without re-auditing the original proofs.

For the unchanged supporting arguments I checked the relevant coverage of [R1299](Yin_R_A1299_v1.md#finding), [R1300](Yin_R_A1300_v1.md#finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1297](Yin_R_A1297_v1.md#finding) and [R456](Yin_R_A0456_v1.md#finding).
I rely on those reviews for their original inputs only, including the analytic estimates behind the fixed graph result and the locally indicable quotient step of C1346.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1347_v2.md#decision-initial) | Open revision of 2026-12-23T02:06 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1347_v2.md#statement) | All four conclusions, complex coefficients, individual integral finiteness, and the two positive denominator hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1347_v2.md#argument) | Whole proof, both inductions, copies, arbitrary graphs, finite index, subdivision and the local version. |
| [Finding](#finding) | [C1345 v2](../../claims/Yin_C_A1345_v2.md#a-single-graph) | Arbitrary allowed metric sequences on fixed complex group lattices, incidence agreement and passage to the graph without a global denominator. |
| [Finding](#finding) | [C1346](../../claims/Yin_C_A1346_v1.md#statement) | Quotient class, (1) with trivial kernel, and the reverse direction of (3) for arbitrary finite denominator. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#statement) | Rank group convention, (2)–(4), the hierarchy and all-subgroup rank agreement. |
| [Finding](#finding) | [C399 v4 stage argument](../../claims/Yin_C_A0399_v4.md#the-iteration) | Same-stage closure for maps injective on vertex stabilizers and subgroup closure. |
| [Finding](#finding) | [C399 v4 subdivision](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Permutation kernel, endpoint tuples and induction on factors. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree actions, conjugate stabilizers, subgroup closure of the quotient class and ordinal bounds. |
| [Finding](#finding) | [C399 v3 ranks](../../claims/Yin_C_A0399_v3.md#conclusions) | Conclusion 1 with locally indicable quotient and trivial kernel. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup representations and traces for arbitrary groups and finite supports. |
| [Finding](#finding) | [Luc22 U1](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Finite-index restriction and finite group normalization. |
| [Finding](#finding) | [Diekert and Weiß](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31, tree and stabilizer descriptions for arbitrary actions without inversions. |
| [Finding](#finding) | [JZLA20 U1](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Locally indicable rank input over the full complex field. |
| [Finding](#finding) | [C1344](../../claims/Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Fixed regular projections, existence and invariance of the largest optimizer at every parameter. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Locally indicable quotient step of C1346 under the division and determinant hypotheses on the kernel. |
