---
author: Yin
---

# Independent review of the common vertex and the obstruction to virtual retractions

## Finding

At 2026-12-31T08:37 UTC an isolated agent outside proof development independently checked the entire statement and argument of C2707 v1.
The inputs were the mathematical text, the specified fixed mathematical dependencies, the A0006 v2 contract and the applicable rules.
The reviewer received no development discussion, author defense or prior findings.
The argument establishes both constructions, including their simultaneous product conclusion and the example.

### Incidences and twists

In the prescribed construction each vertex receives a copy of the complete graph product on all incidences, hence the same restricted direct product.
Each coordinate at that vertex participates in at most one match, even for a loop.
With trivial position groups, the matched singletons are induced subgraphs and the types form disjoint pairs and isolated vertices.
If the initial and final twists are \(\alpha,\beta\), the map between the corresponding untwisted copies is \(\beta\alpha^{-1}\).
It becomes the identity in the identifications given by the two twisted maps.
Thus C2699 applies for every choice, without altering the common vertex or requiring residual finiteness.

For the single embedding, left translation preserves the Cayley graph with edges \(p,ps\) and has trivial site stabilizers, as required for C2694.
The identity site embeds by retraction in the graph product and inclusion into the extension.
Conjugating the finitely many commutators at \(1,s\) supplies exactly the edge commutations at \(p,ps\).
The translated copies respect the position action, giving the inverse to the map from the stated presentation.
There is just one type per vertex and one matched orbit per edge, so C2698 uses the original graph and its precise cycle bound.
The position group is the free product of the copies of \(H_*\) and the free group off the tree.
The possible transport around the single cycle is unrestricted.
Inverting stable letters reconciles the convention of C2698 with (G5) of C377.
Neither the graph nor its twists enter the construction of this marked vertex.

### Embeddings and the joint product condition

Each root attachment has injective cyclic maps by the infinite order of \(c\) and \(z^2\).
Extending a maximal tree by the new leaves introduces exactly the private root relations at each vertex.
One can thus attach the leaves to the old fundamental group, where the old elements still have their orders by vertex injectivity.
This works also for countably many leaves and for multiple roots of an element identified across vertices.
C2695 applies to these new cyclic edges.
The original, possibly nonamenable, edge groups have already been handled by C2699 or C2698.

The same generating list and distinct nonempty binary codes give one copy of the three-generator group of C2706 at every vertex, with the original edge injections composed with the embedding.
Even the trivial input permits an identity mark.
The graph assertion applies to the whole family, including one-vertex graphs for the individual groups.
For \(J_0\), C2704 permits one trivial mark and embeds the infinite seed \(H_*\).
To see joint applicability with arbitrary unchanged groups, include their finitely generated subgroups as further marked inputs with the trivial marked input.
C2704 retains the inputs together with the outputs, and directed unions in the separate entries recover the unchanged groups by C2586.

After adjoining private free letters \(r\), each of the four attaching words has \(r\)-exponent one in its vertex.
At each new leaf, the alternating product of two nonidentity syllables has powers of length twice the exponent for positive exponents.
Both cyclic maps are therefore injective, and the same tree argument permits C2695 again.
At every stage C2694 supplies the required free products and graph products.
These operations preserve mixed lists with repetitions throughout, so the two constructions and all twists can be used together.
Constant translations in the essentially free Bernoulli action have the regular trace on every group element, hence the same Gram moments and singular law with summed matrix trace.
Omitting zero gives the stated common lower bound zero for both questions on these groups only.

### Group properties and retractions

The embedded leaves ensure nontriviality.
Four generators before the last attachments and at most four per leaf give the bound twenty.
Every sofic image kills the eight copies of \(J_0\), hence \(r,ar,br,tr\) and all the generators.
Killing the vertices in the maximal tree presentation leaves precisely the free generators off the tree.
In particular the double has trivial sofic images.
Torsion-freeness for torsion-free inputs follows from C2698, C2706 and cyclic shortening, since a cyclically reduced loop of positive length has reduced positive powers.
Finite data give finite presentations by the finite direct product or Cayley graph presentation, the finite-list construction and finitely many relations on generators per edge.
For the single embedding the vertex needs at most one root even on an infinite graph.

For any finite index subgroup \(D\), the action on \(G/D\) kills all vertices, so all their conjugates lie in its kernel inside \(D\).
The untwisted coordinate element \(c\) remains in the same edge image under every precomposition.
For every conjugate of that image, \(D\) contains the corresponding conjugate of \(z\).
A retraction would send it to a square root of the conjugate of \(c\) in the edge image, contradicting injectivity and the choice of \(c\).
This argument needs no normality of \(D\) and works for all selected edges simultaneously.

Finally C2694 allows \(H_* * H_*\) after enlargement.
The factors give finite presentation, torsion-freeness and triviality of every sofic image by C2588 and free product normal form.
Amenability would make the identity map a nontrivial sofic image by the Følner test in C2697.
The two-syllable product cannot be a square, since a square root would have asymptotic syllable length one per power, whereas cyclic shortening gives zero or an even integer at least two.

### Source scope

The stated inputs cover the direct uses checked here.
C377 identifies DW13 v3, Proposition 3.7 and Corollary 3.9 on p. 23 and Remark 3.13(ii) on p. 25 for vertex inclusions and reduced loops.
The cyclic attachments are verified in C2707 itself, so the reference to C2589 serves as attribution.
This review uses the fixed dependency results at their indicated scopes and does not independently audit their full chains, the original literature or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2707 statement](../../claims/Yin_C_A2707_v1.md#statement) | All quantifiers, both constructions, simultaneous bounds and example. |
| [Finding](#finding) | [C2707 argument](../../claims/Yin_C_A2707_v1.md#argument) | Entire proof and direct applications of the fixed inputs. |
| [Finding](#finding) | [C377 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Convention (G5), vertex inclusions and reduced loops. |
| [Finding](#finding) | [C2586 statement](../../claims/Yin_C_A2586_v1.md#statement) | Product condition, separate subgroups and directed unions. |
| [Finding](#finding) | [C2588 statement](../../claims/Yin_C_A2588_v1.md#statement) | Seed properties and simultaneous choice of the family. |
| [Finding](#finding) | [C2694 closure](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Graph action, sofic groups, free products and iterated joint closure. |
| [Finding](#finding) | [C2695 simultaneous bound](../../claims/Yin_C_A2695_v1.md#simultaneous-determinant-bound) | Countable cyclic attachments and mixed lists. |
| [Finding](#finding) | [C2697 permutation test](../../claims/Yin_C_A2697_v1.md#keeping-the-other-factor-unchanged) | Soficity of countable amenable groups. |
| [Finding](#finding) | [C2698 structure and determinant](../../claims/Yin_C_A2698_v1.md#structure-and-determinant) | One matched site per edge, cycle condition, torsion and joint closure. |
| [Finding](#finding) | [C2699 statement](../../claims/Yin_C_A2699_v1.md#statement) | Distinct incidence coordinates and trivial loop transports. |
| [Finding](#finding) | [C2704 statement](../../claims/Yin_C_A2704_v1.md#statement) | Trivial marked input, embedded seed and joint product conclusion. |
| [Finding](#finding) | [C2706 three generators](../../claims/Yin_C_A2706_v1.md#three-generators-and-graphs) | Vertex embeddings, finite lists, torsion and simultaneous graph replacement. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and the two restricted lower bounds only. |
