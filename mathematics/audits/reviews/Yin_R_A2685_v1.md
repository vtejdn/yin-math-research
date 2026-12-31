---
author: Yin
---

# Prescribed coordinate subgroups in one two-generator vertex group

## Finding

At 2026-12-31T08:02 UTC an isolated agent for Yin independently checked the entire statement and argument of C2701 v1 and the uses of the inputs below.
The reviewer had no part in developing the proof and received the fixed mathematics and contract without prior findings or development discussions.
The argument establishes the stated conclusions.

For each factor occurrence in a finite vertex product, use its own coordinate identifications with the models \(A_\lambda\).
The product is still a restricted direct sum since the number of factors is finite.
If the chosen automorphisms at the two sites are \(\alpha,\beta\), the actual crossing is \(\beta\alpha^{-1}\) in the original coordinates and the identity in the chosen identifications.
Even on cycles the maps cancel because each reused site has one fixed identification.
Thus C2699 supplies the full finite graph hypothesis of C2700, including loops, repeated injections and different markings on identical factors.
Countably many incidences can instead be assigned distinct indices, including the two ends of each loop.
This permits independent twists at those incidences.

Fix a generating sequence of the countable direct sum before choosing any twists.
The inner commutator has value \(f_i(z)f_i(z-1)^{-1}\), hence equals the copy of \(q_i\) at zero.
The only ordered pair of designated outer positions with difference \(2^i-1\) is \((2^i,1)\), by parity.
The shifted second entry there is \(t\), and conjugating the commutator by \(b^{-2^i}\) moves its value to zero.
This also works for trivial or repeated letters.
The first countable subgroup therefore contains the inner copy of \(Q\), and the second contains that copy at the outer zero.
Both shifts have amenable position group \(\mathbb Z\).
The two applications of C2700 retain the prescribed maps without any further change of parameter, with the same \(U\) for every marking and countable connected graph.

For the second construction, first form the fundamental group of the graph with vertex groups \(U\), then take its free product with one infinite cyclic group per vertex.
Counting \(r_v\) gives exponent one on each of \(r_v,a_vr_v,b_vr_v\).
In each fresh \(H*H\) every nonzero power of the attaching word is a nonempty reduced word.
Thus all the added edge maps are injective.
Extending the original maximal tree by the attached trees gives exactly the relations of the graph with vertices \(W\) by (G5).
Only trivial or cyclic edges enter the new applications of C2695.
C2694 allows the cyclic groups, and the successive enlargements retain mixed finite lists with repetitions, including the original class and both kinds of fundamental groups.

Each \(W\) uses three generators together with six lists of length \(d\).
Every map to a sofic group kills all six copies of \(H\) by C2588, then the three attaching elements and hence \(r,a,b\).
Killing all vertex groups in (G5) leaves precisely the free generators off the tree.
When the listed groups are torsion-free, projection to each shift group reduces torsion to torsion in a product of torsion-free factors.
In every graph used here a cyclically reduced loop of positive edge length has reduced nonempty powers, so torsion would already occur in a vertex.

The determinant conclusion holds even without torsion-freeness.
In the singleton Bernoulli action each nonidentity translation fixes a null set by independence of two distinct uniform coordinates.
Thus the trace on constant group-ring coefficients extracts the identity coefficient, giving the regular singular measure with the diagonal traces summed and zero omitted in the logarithm.
The bound zero answers both contract questions on the stated classes only.

This review checks the direct mathematical applications and takes the cited input results at the scopes below.
It does not certify the full dependency chain for Task completion or independently verify external source attributions.
The explicit encoding is self-contained.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2701 statement](../../claims/Yin_C_A2701_v1.md#statement) | All quantifiers, both common vertices, graph groups and determinant conclusions. |
| [Finding](#finding) | [C2701 argument](../../claims/Yin_C_A2701_v1.md#argument) | Entire proof including the two embeddings, attachments and direct applications. |
| [Finding](#finding) | [C2586](../../claims/Yin_C_A2586_v1.md#statement) | Product condition (1), repetitions and singleton sign. |
| [Finding](#finding) | [C2699](../../claims/Yin_C_A2699_v1.md#statement) | Identity matches in fixed identifications on restricted direct sums. |
| [Finding](#finding) | [C2700 hypotheses](../../claims/Yin_C_A2700_v1.md#a-family-with-specified-injections) | All finite vertex products and allowed markings. |
| [Finding](#finding) | [C2700 enlargement](../../claims/Yin_C_A2700_v1.md#enlarging-the-vertices) | Two iterations at position zero and countable graphs. |
| [Finding](#finding) | [C2588](../../claims/Yin_C_A2588_v1.md#statement) | Family product condition, torsion-freeness and nonhalting case for sofic targets. |
| [Finding](#finding) | [C2589 word](../../claims/Yin_C_A2589_v1.md#the-attaching-word) | Infinite order of the eighth power. |
| [Finding](#finding) | [C2589 attachments](../../claims/Yin_C_A2589_v1.md#attaching-the-groups-and-checking-word-lengths) | Tree construction for two generators. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Vertex inclusion and reduced loops, with presentation (G5) in the same file. |
| [Finding](#finding) | [C2694](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Adjoining countable sofic groups and retaining the C2588 family. |
| [Finding](#finding) | [C2695](../../claims/Yin_C_A2695_v1.md#simultaneous-determinant-bound) | Countable trees with trivial or cyclic edges, iteration and torsion-freeness. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and restricted scope of the common bound for both questions. |
