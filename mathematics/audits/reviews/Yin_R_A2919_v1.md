---
author: Yin
---

# Independent review of the positive word embedding in C2929 v1

## Finding

At 2027-01-01T16:05 UTC a separate agent for Yin independently checked the full statement and argument of [C2929 v1](../../claims/Yin_C_A2929_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the task contract, the cited inputs and the applicable rules without prior review findings, assessments, development discussion or author defenses.
The proof establishes the claim for every allowed pair of finite alphabets, including two letters on each side.
I found no gap in the new argument or in its use of the stated inputs.

### The two amalgams and proper subsets

There are at least \(3s\) binary words of length \(q\), and both prescribed padding lengths are nonnegative.
At either end the reversed codes make the cancellation at an opposite junction exactly the common prefix length, strictly less than \(q\).
In a cyclically reduced list word even the two losses at a single term leave its whole middle word intact.
This proves freeness and excludes conjugacy into every proper subalphabet on that side.
On the other side the projection killing \(D\) proves injectivity.
Solving \(P_j=R_jh_j^{-1}\) for \(R_j\) gives the second amalgam, with the same argument for injectivity.
The tree and reduced path facts in [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) apply to both single-edge graphs with these injections.
The identities \(h_j=P_j^{-1}R_j\) and \(g_i=h_{3i-2}h_{3i-1}h_{3i}\) give the prescribed positive words and the finite substitutions for presentations.

In the mixed vertex the two syllables of each edge letter lie in different factors.
Every circular merge at a change of sign is nontrivial, even after killing \(Q\), since the projected markers \(d_i,e_i,e_i^{-1}d_i^{-1}\) are distinct and nontrivial.
The cyclic product still contains both factors.
This excludes conjugacy into \(D\), into the free factor on that alphabet and, by projection, into the free product of that factor with \(Q\).
The same check applies to \(P_jh_j\).
The finite-orbit center argument of [C377 v12](../../claims/Yin_C_A0377_v12.md#reduction-to-finite-trees) requires only the absence of inversions here.
It places torsion in a conjugate of a vertex group, hence in a conjugate of \(Q\) by free product reduction.
For a mixed cyclic word shorter than \(M+\lambda\), no \(A\)-block reaches the minimum nonzero edge length, and no pure \(B\)-block can be an edge element.
All powers therefore remain reduced across the cyclic junction.
The one-alphabet case follows from the vertex embeddings.

Choose the pure free vertex on a side where \(Y\) omits a letter.
The two indicated subgroups avoid all incident edge stabilizers, so alternating them embeds \(Q*F(Y)\).
For conjugacy into \(D\), a cyclically mixed element of \(F(Y)\) has unbounded displacement under powers.
A nontrivial pure element and a nontrivial element of \(D\) each fix a unique vertex.
Different vertex types preclude conjugacy, and in the equal-type case a conjugator must stabilize the common vertex, where free product reduction excludes it.
Thus even \(D\cap xF(Y)x^{-1}\) is trivial.
In particular \(d_1^m=g d_1^n y^{-1}\) with \(g\in Q\) and \(y\in F(Y)\) forces \(y\in D\cap F(Y)\), then \(m=n\).
The action of \(Q\times F(Y)\) is free by (2), and these powers give infinitely many orbits even for empty \(Y\).
There are at most countably many since \(\Delta\) is finitely generated.

### Length and word tests

In the marker abelianization the six differences within a coordinate pair are distinct.
Across pairs the supports and signs determine the ordered pair of vectors, and coordinate sum modulo three separates differences from signed single steps.
The cost of two steps is at least \(2\lambda\), so no alternative spelling lowers an assigned weight.
In the mixed vertex the two kinds of opposite junctions save exactly \(2c_{ij}\) in the \(D\) and free syllables respectively.
This verifies (6) on the entire edge group and justifies nonincreasing cost under each transfer and merge, including a final transfer of a single block.

The kernel of the marker projection is the free product of the copies of \(Q\) indexed by marker positions, by free product reduction between distinct successive positions.
Retraction to the identity position keeps only the old letters at excursion endpoints.
The first free factor of a nonidentity position persists until the return, so two such letters in an excursion are inverse letters of the same index.
A two-step excursion uses inverse steps, as the projections are distinct up to inversion.
Thus each contributing excursion costs at least three unweighted steps, even with repeated or trivial marks.
The weights \(\lambda\) and \(2\lambda-2c_{ij}\) give at least \(\lambda-q+1\) per \(h\)-letter on expansion.
This yields (1), and the proposed ceiling for \(\lambda\) satisfies both required inequalities.

The positive increment \(M+\lambda-2(q-1)\) bounds the finite edge search.
An equal candidate has an explicit spelling at the edge length, hence costs at most the block it replaces.
Comparison costs at most \(2t\), and each weighted step in \(D\) costs at least \(\lambda\) and expands to at most two \(h\)-letters, each carrying at most one old letter.
Merging old blocks in free product reduction never increases their total letter count.
The bound \(\lfloor4t/\lambda\rfloor\) therefore covers failed comparisons as well as successful transfers and the final identity test.
This proves continuity for fixed construction parameters and gives the degree equality by the converse substitution, with no running-time claim.

### Free interval and matrix comparison

The matched codes and padding give equal counts of \(a\) in \(P_j^{-1}\) and \(c\) in \(R_j\).
In the free basis \(a,V\), grouping consecutive conjugates of equal height proves formal freeness of (3).
In the original alphabet both \(ac\) and \(c^{-1}a^{-1}\) rise by one before returning.
The prefix heights stay in \([0,N]\) through free reduction, excluding every nontrivial pure \(A\)-edge word by its surviving run of \(N+2\) equal signed \(a\)-letters.
The mixed vertex excludes every nontrivial pure \(B\)-edge word, proving freeness in \(\Delta\).

The basis change preserves the formal free comparison and gives length at most \(2l\) since \(c=a^{-1}(ac)\).
With \(W=N\), [C2654 v1](../../claims/Yin_C_A2654_v1.md#statement) now applies with the same smaller dimension \(r\), summed input trace and omitted zero.
Its strict thresholds become \(4l(r+1)\) for rank and integral logarithm, \(8l(r+1)\) for all atoms, and \(4l\) for the distribution bound \(8lr/(N-4l)\).
The right-coset decomposition preserves the identity trace and the entire singular law for the embedded input and for a common proper subalphabet.

I checked the cited results as inputs at these interfaces without re-auditing their full dependency chains.
The [free interval in C2655](../../claims/Yin_C_A2655_v1.md#why-the-finite-interval-is-free) and [length estimates in C2706](../../claims/Yin_C_A2706_v1.md#length-functions-and-finite-markings) serve as comparisons only.
This finding concerns the embedding and its tests and supplies no completion review of the individual or uniform bounds in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2929 v1 statement](../../claims/Yin_C_A2929_v1.md#statement) | All parameters, marking, lengths, word tests, torsion, proper subsets, product action, free interval and matrix assertions. |
| [Finding](#finding) | [C2929 v1 argument](../../claims/Yin_C_A2929_v1.md#argument) | Entire construction and proof, including both amalgams, all bounds and cited interfaces. |
| [Finding](#finding) | [C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Tree, stabilizers, vertex embeddings and reduced paths for the two amalgams. |
| [Finding](#finding) | [C377 v12](../../claims/Yin_C_A0377_v12.md#reduction-to-finite-trees) | Finite-order fixed vertex argument only. |
| [Finding](#finding) | [C2654 v1](../../claims/Yin_C_A2654_v1.md#statement) | Hypotheses, normalization and all three comparisons with doubled length. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Logarithm convention and scope of the comparison only. |
