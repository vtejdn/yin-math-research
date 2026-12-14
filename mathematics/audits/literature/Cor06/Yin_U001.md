---
author: Yin
---

# Free subgroups in the kernel of a finitely presented cover

<a id="cor06-u001"></a>

The researcher developing [C586](../../../claims/Yin_C_A0586_v1.md#the-original-groups-cannot-be-finitely-presented) identified a reversed conclusion in the first case of [Proposition 2.10, pp. 5–6](../../../literature/pdf/Cor06--arxiv-v2.pdf#page=5).
The independent reviewer and the main agent for Yin checked the relevant argument of [arXiv v2](readme.md#yin) on 14 December 2026 UTC.
The statement concerns an action of \(G\) on a nonempty \(X\) with finitely many orbits, a nontrivial lamp group \(W\) and an epimorphism from a finitely presented group to \(W^{(X)}\rtimes G\).
Here we check the case in which \(G\) has infinitely many orbits on \(X^2\).
The journal version and the other case of the proposition were not audited.

In the paragraph on [p. 6](../../../literature/pdf/Cor06--arxiv-v2.pdf#page=6) beginning with the hypothesis on the kernel of the graph product map, the contradiction should yield **containment** of a nonabelian free subgroup in the kernel.
The printed negation immediately after that contradiction reverses this conclusion.
The hypotheses on a decomposition in [Lemma 2.8, p. 5](../../../literature/pdf/Cor06--arxiv-v2.pdf#page=5) also merit care, since complement edges can go between different vertex orbits.
Here are the direct details of the inference needed there.

For a graph invariant under \(G\) with only finitely many edge orbits, the complement still has infinitely many unordered edge orbits.
If its vertex degrees were at most one, each of the finitely many vertex orbit representatives could account for at most one edge orbit, an impossibility.
One can use such a graph by imposing only the finitely many orbits of pair commutations used in the relations of the cover.
In detail, choose lifts of the finite generating tuple of the cover to \(W^{(X)}\rtimes G\) expressed as words in shifts and individual lamps.
The factors \(G,W\) are finitely generated, by projection for \(G\) and by the finitely many entries of those lamp configurations for \(W\).
Include also words in the covering generators mapping to the shifts and lamps of finite generating sets on orbit representatives.
In the complete graph product each required equality is witnessed by finitely many uses of the defining relations.
Retaining the finitely many orbits of commutations used in these witnesses gives a factorization **onto** the graph product extended by \(G\).
Its graph has a complement component with at least three vertices.
By the implication from (i) to (ii) in [Lemma 2.5, p. 4](../../../literature/pdf/Cor06--arxiv-v2.pdf#page=4), the kernel of the map from the graph product to the direct sum therefore contains a free pair.
The same pair lies in the kernel after adjoining \(G\), and any lifts to the cover of that pair generate a free subgroup in the kernel of the original epimorphism.
This checks the use of Lemma 2.5 at statement level and the finiteness of the graph constraints.
The argument in C586 constructs the free pair directly on two sites with infinite-order elements and treats additional HNN loops.
