---
author: Yin
---

# Matching site groups around any number of cycles

For A0006 v2 on S42, the structure in [C2698](Yin_C_A2698_v1.md#structure-and-determinant) permits a further application of the free factor argument in [C2697](Yin_C_A2697_v1.md#statement).
It covers cycles with trivial transport even when the matched groups are nonsofic.

## Statement

Let \(\mathcal C\) consist of countable groups satisfying [C2586 (1)](Yin_C_A2586_v1.md#statement) for every finite nonempty list of members with repetitions.
This means MDC for the product of the separate Bernoulli orbit relations on independent uniform labels.
Allow the preliminary enlargement of [C2694](Yin_C_A2694_v1.md#closure-under-graph-actions), including countable sofic groups and graph products.

Use the countable graph of groups of [C2698](Yin_C_A2698_v1.md#graphs-at-the-vertices-and-edges) with the following assumptions.

* The vertex position groups \(P_v\) belong to the class, and the edge position groups \(B_e\) are trivial.
* At each individual incidence, all matched sites have the same position in that vertex group.
  Different incidences may use different positions, including at the two ends of a loop.
  The matched subsets must still be identified by an isomorphism of their induced graphs, with a group isomorphism for each pair.
* On each component of the graph of types \(\Delta\), assume either that the site group is finitely generated residually finite, or that it belongs to the class and the group of automorphisms given by composites around loops at one chosen type is amenable.
  The condition is independent of the chosen type by transport along a path.

There is no bound on cycles in \(\Delta\).
All such fundamental groups can be adjoined to \(\mathcal C\) preserving the product condition on all finite lists.
Thus \(\mathcal P_G(T)\ge0\) for every finite integral group-ring matrix on each such group \(G\), with left convolution, regular trace summed on matrix diagonals and zero omitted.
This gives a common bound for both questions of A0006 on the indicated class.

In particular take at each vertex any countable graph product of groups from the class and match arbitrary induced subgraphs at the two ends of each edge.
The conclusion holds if all matching isomorphisms use the identity in fixed identifications of the groups with their respective type models, regardless of how often the same site is used.
This includes direct sums of countable groups, using ordinary coordinate copies of the groups at the incidences.

## Argument

### Changing the position of each matched subset

Use the groupoid of paths in [C695](Yin_C_A0695_v1.md#argument) and the presentations in [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).
Use the edge orientation of C695.
For an oriented edge \(e:v\to w\), let \(x\in P_v,\ y\in P_w\) be the two specified positions, using identities for empty matches.
Write \(b\) for any element of the induced product at the initial identity position and \(b'\) for its counterpart at the final identity position.
The relation in the original groupoid reads
\[
                        e x b x^{-1} e^{-1}=y b' y^{-1}.
\]
Thus \(y^{-1} e x\) conjugates \(b\) to \(b'\).

In the groupoid using the same matches at identity positions, map the new directed edge to \(y^{-1} e x\) in the old groupoid and leave the vertex groups unchanged.
For the opposite orientation use its inverse.
The inverse map sends \(e\) to \(y\) times the new edge times \(x^{-1}\).
These maps respect all relations since there are no other edge group generators.
They identify the loop groups at a common base vertex.
This change precedes choosing a maximal tree, so tree relations do not constrain the \(x,y\).
Invariance of the original site graphs under shifts ensures that the translated matches still identify induced graphs.
The graph of types and its isomorphisms are unchanged.

### Finite restrictions of the matches

Retain finitely many matched pairs in all, keeping the underlying graph, all site groups and all vertex group relations.
An edge with no remaining pair has trivial group.
These are again matches of induced graphs.
Use the same maximal tree throughout.
By C2698 the position group is
\[
                    P=U*F,\qquad U=*_{v}P_v,
\]
with \(F\) free on the edges off the tree.
The graph of types for the retained data has finitely many edges and may also have isolated vertices.
By (1) of C2698 every label now belongs to \(F\).
Hence all the stabilizers at the representatives specified there are finitely generated subgroups of \(F\).

At each resulting site the stabilizer action is given by the inverse transports around the retained loops.
The image is amenable in the second case of the hypothesis, since after conjugating along a path it is a subgroup of the original amenable image.
In the first case C2697 allows arbitrary actions.
The free product \(U\) is in the preliminary enlargement by the edgeless graph operation.
Consequently C2697 gives the product hypothesis simultaneously for all the groups with finitely many matches, including unchanged entries of the class.

### Returning to all relations

In the common maximal tree presentations use as alphabet the vertex groups and the stable letters.
Each edge relation is generated by those at the separate matched sites, since they generate the induced product.
A word equal to the identity for the full group has a finite derivation using only finitely many such pairs.
A nonidentity word is nonidentity for every restriction since the full group is a quotient.
For a finite list of word tests choose finite restrictions retaining the needed pairs at each entry.
The Bernoulli actions of those restricted groups give exact fixed point probabilities for these words and satisfy MDC on their product.
This uses just the finite tests of [C2694 (2)](Yin_C_A2694_v1.md#a-test-on-probability-spaces), which now give the product conclusion and the regular sign.
No injective direct system is needed.

For the last assertion take all vertex positions trivial.
In the fixed identifications every composite around a loop is the identity.
A complete graph on the coordinates gives their restricted direct product, since all its elements use only finitely many sites.

## Current assessment

[Selected decision](#decision-reviewed-cycle-matches)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous determinant bound with arbitrarily many cycle relations, including graphs matching coordinate groups repeatedly. |
| argument | [Argument](#argument) | Change of path generators, restrictions of the matched pairs, stabilizers inside the free factor and the finite word criterion. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations of graphs of groups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Groupoid convention for directed edges. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Products of Bernoulli orbit relations. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by graph products and sofic groups, and the criterion on finite lists. |
| dependency | [C2697](Yin_C_A2697_v1.md#decision-reviewed-free-factor) | Finitely generated stabilizers in a free factor, with amenable transport image or finitely generated residually finite site groups. |
| dependency | [C2698](Yin_C_A2698_v1.md#decision-reviewed-site-assembly) | Structure of the semidirect product, labels and stabilizer actions without a cycle bound. |

### Decision reviewed-cycle-matches

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:52 |
| status | proved |
| reason | Changing the path generators before choosing the maximal tree puts the stabilizers in the free factor for every finite restriction of the matches. All identity tests then pass to the full group by finite derivations, and nonidentities survive in each restriction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous determinant bound with arbitrarily many cycle relations, including graphs matching coordinate groups repeatedly. |
| argument | [Argument](#argument) | Change of path generators, restrictions of the matched pairs, stabilizers inside the free factor and the finite word criterion. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations of graphs of groups. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Groupoid convention for directed edges. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Products of Bernoulli orbit relations. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by graph products and sofic groups, and the criterion on finite lists. |
| dependency | [C2697](Yin_C_A2697_v1.md#decision-reviewed-free-factor) | Finitely generated stabilizers in a free factor, with amenable transport image or finitely generated residually finite site groups. |
| dependency | [C2698](Yin_C_A2698_v1.md#decision-reviewed-site-assembly) | Structure of the semidirect product, labels and stabilizer actions without a cycle bound. |
| review | [R2683](../audits/reviews/Yin_R_A2683_v1.md#finding) | Independent review of the statement and argument, including repeated use of sites, the transport hypotheses and countable graphs. |
