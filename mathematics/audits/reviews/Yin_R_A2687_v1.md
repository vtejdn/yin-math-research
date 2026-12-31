---
author: Yin
---

# Independent review of normal generation and the length estimate in C2703

## Finding

At 2026-12-31T08:15 UTC an isolated agent outside proof development checked the full statement and argument of C2703 v1 for Yin.
The initial inputs were the fixed mathematics, the dependency passages below, the A0006 v2 contract and the applicable rules.
The reviewer saw no earlier assessments of the claim, development discussion or author defenses.
All three assertions hold at the stated scope.

### Embeddings, presentations and normal generation

C2588 supplies the nonhalting group \(H\) with all the properties used here.
Changing its fixed finite marking costs a fixed substitution per letter.
The group \(D\) is the extension \(K\) of C1622 before adjoining the HNN letters.
The kernel of \(D\to A_5\) is a lattice of translations, and the computation of lattice coinvariants gives perfectness.
Torsion-freeness makes the cube of the chosen lift \(c\) a nonzero translation.
The normal closure of \(c\) surjects onto \(A_5\), leaving an abelian perfect quotient, hence a trivial one.
Identifying \(c\) with the central \(z\) in a quotient of the leaf therefore makes the image of \(D\) cyclic and perfect, killing both \(D\) and \(z\).
Enumeration of conjugate products thus terminates for every letter of this fixed leaf.
Replacing \(c^{-1}z\) by the fixed word \(p_0q_0\) multiplies the number of factors by at most its word length and preserves the conjugators.
The same bounds work in each copy, and \(S_0\) itself needs only empty conjugators.
Both copies of \(H\) map trivially under any homomorphism to a sofic group, so the whole image is trivial.

The \(u,t\) exponents of \(x,xt\) have determinant one, and \(c,z\) are independent in their direct product.
The alternating word \(p_0q_0\) has infinite order.
The tree presentation (G5) and reduced loop criterion of C377 therefore give the vertex embeddings even when several edge images at the center coincide.
Number the \(D\)-leaves from zero.
The substitutions \(u=c_0,\ t=c_0^{-1}z_0,\ g_i=c_i c_0^{-1}\) eliminate the generators of the central vertex uniformly.
These substitutions in the marked presentation and the finitely many added relations preserve finite and recursive presentability.
The list has \(|S_0|\) entries plus a fixed number per \(D\)-leaf.
In the associated tree the action preserves vertex types and has no inversions.
The center of the finite subtree spanned by a finite subgroup orbit gives a fixed vertex, using either endpoint for a central edge.
Applying this also to the free products excludes nontrivial finite subgroups in \(L\) and conjugates those in \(C_0\) into \(Q\) after their trivial projection to \(\langle t\rangle\).
The other leaves are torsion-free.

### Uniform bounds and word tests

The two signed counts \((\chi-\nu,\nu)\) send every listed \(x,xt\) to a unit coordinate vector.
The word \(x^{r-s}(xt)^s\) attains the resulting lower bound, including \(2|s|\) for \(t^s\), exactly the syllable length on the \(L\) side.
For \(l=3j+i\), \(0\le i<3\), the identity \(v(c^l)=jv(c^3)+v(c^i)\) gives the two-sided error bound
\[
 \left|\|v(c^l)\|/\lambda-|l|\right|
 \le \max_{0\le i<3}\big(\|v(c^i)\|/\lambda+i\big)=E .
\]
This includes negative powers and bounds the change in either direction at every rank two edge with \(l=r-s\).
The permutation action preserves the norm, so all three vertex weights are subadditive.
If \(M\) bounds the weights of the marked leaf letters and inverses, at most \(N\) pinches give total weight at most \((M+E)N\).
A reduced loop representing \(q\in Q\) cannot retain crossings since appending \(q^{-1}\) leaves all internal reduced pairs intact.
The retraction of \(C_0\) onto \(Q\) is contractive for the listed generators.
Together with \(g_i=c_i c_0^{-1}\), this gives (1) with \(C=\max\{2,M+E\}\), independent of \(Q,n\), including trivial and repeated marks.

Each successful transfer controls \(|r-s|+|s|\), hence also \(|r|\), or controls \(2|s|\) on the cyclic edge.
The total length of explicit substitutions is consequently quadratic at most.
For failed tests the counts in \(C_0\) and the syllable count in \(L\) are bounded by the current explicit length.
Actual comparisons use free product reduction, keeping syllables as words and testing triviality by the respective word algorithms.
In \(D\) each residue determines the required permutation and the nonzero vector \(v(c^3)\) determines at most one integral multiplier.
The coordinates have fixed denominators and grow at most linearly in the explicit length.
Scanning at most \(2N\) crossings after each pinch and testing the final label thus takes polynomial time and polynomial query lengths with the \(Q\) oracle, including the cost of indexing the leaves.

### Determinant scope

C2694 applies to the whole class with repetitions.
It allows the cyclic and virtually abelian factors and the free and finite direct products forming all vertices.
For the fixed extension, reduction modulo multiples of its finite-index translation lattice already gives finite quotients separating any prescribed finite set.
All trees are finite with injective incidences and free abelian edge groups of rank one or two.
C2695 therefore applies simultaneously to every finite list of the new groups and unchanged entries.
The singleton conclusion with constant coefficients gives the regular left convolution trace summed over the matrix diagonal, with zero omitted.
The lower bound zero is uniform on this enlarged class.
The argument assumes the product condition only for this last part and leaves the unrestricted and general torsion-free questions of A0006 v2 open here.

The project results were checked at their uses, including the graph normal form identified in C377 and the separate Bernoulli factors in C2586.
This review takes those results as inputs and does not independently audit their full chains or the underlying external editions.
The introductory comparison with C2589 supplies no proof step.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2703 v1 statement](../../claims/Yin_C_A2703_v1.md#statement) | All quantifiers, uniformity and the conditional product assertion. |
| [Finding](#finding) | [C2703 v1 argument](../../claims/Yin_C_A2703_v1.md#argument) | Whole proof, including presentation, finite subgroups, lengths, oracle complexity and determinant interfaces. |
| [Finding](#finding) | [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Tree convention (G5), vertex inclusions and nonempty reduced loops. |
| [Finding](#finding) | [C1622 v1 extension](../../claims/Yin_C_A1622_v1.md#an-explicit-torsion-free-extension-of-a-finite-perfect-group) | The group before the HNN extensions and its coordinate model. |
| [Finding](#finding) | [C2588 v1 statement](../../claims/Yin_C_A2588_v1.md#statement) | Fixed nonhalting instance and its word algorithm. |
| [Finding](#finding) | [C2588 v1 attachments](../../claims/Yin_C_A2588_v1.md#making-one-element-suffice-for-normal-generation) | Normal generation by the lift and the rank two identifications. |
| [Finding](#finding) | [C2588 v1 weights](../../claims/Yin_C_A2588_v1.md#word-lengths-during-reduction) | Translation bound and exponent tests on the attached vertices. |
| [Finding](#finding) | [C2586 v1 statement](../../claims/Yin_C_A2586_v1.md#statement) | Product condition (1) with independent labels in each entry. |
| [Finding](#finding) | [C2694 v1 closure](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Adding sofic factors and forming all required vertex groups. |
| [Finding](#finding) | [C2695 v1 simultaneous bound](../../claims/Yin_C_A2695_v1.md#simultaneous-determinant-bound) | Amenable edge hypothesis, simultaneous enlargement and regular sign. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Determinant convention and restricted scope only. |
