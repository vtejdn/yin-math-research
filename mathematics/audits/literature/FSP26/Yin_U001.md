---
author: Yin
---

# FSP26: abstract division embeddings for graphs with strong-Atiyah vertices

<a id="fsp26-u001"></a>
## Source and accepted input

The inspected original is the [published journal edition](readme.md#journal-edition).
The exact result used is Corollary 3.12, printed p. 171 / PDF p. 19: if \(k\) is a subfield of \(\mathbb C\) and a graph of groups has torsion-free vertex groups satisfying the strong Atiyah conjecture over \(k\), then the group algebra of its fundamental group embeds in a division ring.
The corollary has no finite-edge-group, amenable-edge, relative-closedness, residual-finiteness, or compatible topological ambient-group hypothesis.
The present application uses \(k=\mathbb C\).

This established published corollary is accepted at those exact hypotheses.
The original statement and proof, together with the necessary definitions and intermediate proof mechanisms below, were read on 2 December 2026 during the research application.
This is source and applicability inspection, not an independent full-proof audit.
The cited external ring normal-form, semifir, and subgroup-division-closure theorems were not re-audited.

<a id="linnell-and-division-closure"></a>
## Division closures and the Linnell independence condition

Section 2.3, printed pp. 160--161 / PDF pp. 8--9, defines \(\operatorname{Div}(R,S)\) as the smallest subring of the fixed ambient ring \(S\) containing \(R\) and closed under inverses of those elements that are units of \(S\).
An embedding \(k*G\hookrightarrow D\) into a division ring is epic when its division closure is all of \(D\).
Here \(k*G\) denotes the specified crossed product; the ordinary group algebra is its untwisted case.

Definition 2.2(2) calls such an embedding Linnell when \(G\) is torsion-free and, for every subgroup \(H\le G\), each right transversal of \(H\) in \(G\) is left-linearly independent over \(\operatorname{Div}(k*H,D)\).
Left-linear independence means that every finite sum of distinct transversal elements with coefficients on the left has unique coefficients.
Remark 2.3 states that, for a torsion-free group satisfying complex strong Atiyah, the actual division closure
\[
                       D(G):=\operatorname{Div}(\mathbb C G,U(G))
\]
is a Linnell division ring.
These are the vertex objects in the complex-coefficient application.
An arbitrary abstract division-ring embedding is not silently assigned this stronger transversal property.

<a id="d-compatible-graphs"></a>
## The algebraic compatibility required before the corollary

For a fixed crossed product of the fundamental group, Definition 3.6 on printed p. 168 / PDF p. 16 calls a graph of torsion-free groups \(D\)-compatible when:

1. Each vertex crossed product embeds into a specified division ring \(D_v\).
2. For each incidence of an edge \(e\) at a vertex, the right coset representatives of its image subgroup are left-linearly independent over the division closure of its edge crossed product in \(D_v\).
3. The two edge division closures are isomorphic as division rings over the same abstract edge crossed product, with the two specified edge maps.

The first two conditions are not just injectivity of group maps.
The second is supplied by Linnell embeddings.
The third compares algebraic division closures with their edge identifications; it is not a topological closedness statement.
For the complex strong-Atiyah corollary, the source invokes the fact that the division closure of \(\mathbb C A\) inside \(D(B)\) is isomorphic to \(D(A)\) when \(A\le B\) and \(B\) is torsion-free with complex strong Atiyah.
The proof of Corollary 3.12 cites Proposition 4.6 of its reference [37] or Chapter 10 of [49] for this interface.

<a id="normal-form-and-semifir-chain"></a>
## The normal-form and semifir mechanism

Lemma 3.5, printed p. 168 / PDF p. 16, identifies the group crossed product with the corresponding graph of crossed-product rings.
Theorem 3.8, printed p. 169 / PDF p. 17, supplies ring normal forms for an amalgam or HNN extension when the incident rings are free as left modules over the edge ring with the specified bases.
It is quoted from the source's external references.

Proposition 3.9, printed pp. 169--170 / PDF pp. 17--18, uses the independent group transversals and these ring normal forms to embed the original crossed product into the fundamental ring of the compatible graph of division rings.
The finite-graph proof proceeds by induction on edges, retaining transversal independence at every vertex.
The source writes out the disconnecting-edge amalgam step and states that the HNN step is similar via Theorem 3.8(2); it does not print that HNN induction in full.
Its infinite-graph argument confines a hypothetical kernel element and a finite expression of its relations to a common finite subgraph.

Theorem 3.10, printed p. 170 / PDF p. 18, then proves that this graph-of-division-rings ring is a semifir: each finitely generated left or right ideal is free of unique rank.
For a finite graph it uses permanence of semifirs under amalgamation and HNN extension over division rings.
For an infinite graph it uses the directed colimit of the finite subgraphs.
The cited theorem that every semifir embeds in a division ring gives the final abstract embedding.
These ring-theoretic foundations are accepted through the published corollary, rather than represented as independently proved in this unit.

Corollary 3.12 applies this chain to the strong-Atiyah vertex division rings.
For \(k=\mathbb C\), all the group-algebra, subgroup-division-closure and coefficient conventions above match literally.
The more general subfield statement is retained as the exact published statement; this inspection does not reconstruct every coefficient-field foundation beyond the complex application.

<a id="abstract-versus-regular-rank"></a>
## What the conclusion does and does not identify

An injective map \(\mathbb C G\hookrightarrow E\) to a division ring makes \(\mathbb C G\) a ring without nonzero zero divisors.
It also supplies integer matrix ranks computed over \(E\).
Corollary 3.12 does not identify those ranks with the canonical von Neumann regular ranks of \(G\).
Its conclusion does not identify \(E\) with the actual division closure of \(\mathbb C G\) inside \(U(G)\), and does not prove that the latter closure is a division ring.

The paper separately discusses division-ring-induced Sylvester ranks in Section 2.5, printed p. 165 / PDF p. 13.
The existence of one such rank function is not an equality with every other rank function on the same group algebra.
A consumer requiring canonical regular-rank integrality or an actual affiliated-closure identification must supply that additional comparison.

For the scaling HNN application, the necessary local vertex premise is the already retained complex strong-Atiyah assertion for \(\Gamma(3)\).
The graph has one vertex and one infinite cyclic loop edge.
The two injective maps send its abstract generator to \(b\) and \(b^2\).
The full local application and the distinction from the unresolved canonical rank question belong to [L88 v2](../../../ledger/Yin_L_A0088_v2.md#abstract-division).
