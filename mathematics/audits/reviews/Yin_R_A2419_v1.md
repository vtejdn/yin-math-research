---
author: Yin
---

# Recovering addition from simultaneous comparisons of triples

## Finding

At 2026-12-29T20:41 UTC I independently reviewed the entire statement and argument of C2448 v1, Git blob `f5439b92f1b76af8f75e542f696d9b5e35ae4fe0`, as an isolated agent for Yin outside proof development.
I worked from the fixed Claim, the ring comparison in the Task contract and the necessary mathematical inputs, without development discussion or prior review conclusions.
**The proof passes**, including its three sharpness examples.
The finding covers the ring comparison and its compatibility with C2346.
The remaining modules and completion of A0009 v6 are outside its scope.

### Recovery of the operations

In the forward direction, invariance of each closed orbit under all simultaneous translations puts the entire closed orbit of any lower triple inside it.
Testing the circle equation on all actual translates reads every coordinate of the proposed sum, and continuity extends the equation to the closure.
Conversely, transitivity sends a sum triple to a sum triple under every lower map.
Projection onto the first two slots takes each closed orbit onto the closed pair orbit for any third entry, by continuity and compactness.
In particular the pair \((x,L_bx)\) forces \(TL_b=L_bT\) since all translates stay in the closed graph.
Once \(eT\) is evaluation at \(a\), this gives \((Tx)(b)=x(ba)\).
The order \(T_aT_b=T_{ab}\) therefore recovers the original multiplication even for noncommuting factors.

For abstract data, the first separation embeds \(X\) into the product of circles before a group law is available.
Every candidate sum has the prescribed value in every coordinate, so existence supplies closure and separation gives uniqueness.
The finite cover argument with positive even multiples puts \(-a\) in the closure of the positive multiples of \(a\), including when a multiple is already zero.
This works for the compact image and for each nonempty closed \(P(v)\) in its third power.
Thus pointwise differences preserve the lower map condition, and transitivity gives composition and additivity.
The second assertion of axiom 1 makes \(T\mapsto eT\) injective.
Its image is now a separating subgroup of characters.

I checked the character argument in C2346 directly.
The normalized kernels concentrate at zero.
For each frequency nontrivial on the closed subgroup, averaging the approximating polynomial over translates by successive multiples of a suitable subgroup element kills that frequency in the limit while preserving the error bounds on both cosets.
Hence a missing point of the compact evaluation image would violate a finite integer relation.
Applying this first to the full character group and separating a nonzero quotient by the given subgroup rules out a proper separating subgroup.
Here divisibility of the circle extends a nonzero character from a cyclic subgroup.
Evaluation therefore gives both dual identifications, and axiom 3 restores exactly the original lower sets from the resulting actions.
This also recovers the triple comparison from the binary data of C2346.
The converse requires no ring-indexed coordinates or prescribed multiplication table.

### Maps and sharpness

For a sum triple in the source of an arrow, the circle equation holds on the image of its lower set, hence on the smaller target lower set.
This proves additivity in the required direction.
For the resulting dual unital additive map \(h:A\to B\), the projected inclusion at \((x,L_{h(u)}x)\) gives \(x(h(ua))=x(h(u)h(a))\) for every \(x\in\widehat{B_{\rm add}}\).
Characters separate these elements.
Conversely the intertwining identity for a ring map gives the triple inclusion by compactness, with equality for surjections.
For a proper image choose \(x\) vanishing there and \(b\) with \(x(b)\ne0\).
The triple \((x,0,0)\) maps to zero but \(e_X(fT_bx)=x(b)\ne0\), excluding equality.
Pullbacks compose, and differences of visible points recover every invisible point when \(e\ne0\).
For \(e=0\) separation gives a singleton, so the empty point set introduces no extra maps.

For the square-zero extension in (5), the image of \(v\mapsto(w_i(v))_i\) is the annihilator of the relations between the forms by finite-dimensional duality.
Thus pairs detect only equality and vanishing among the forms, whereas the indicated transposition moves the sum of two fixed forms.
The image of the faithful dual action of ring automorphisms is a proper subgroup of the finite automorphism group of either reduct, ruling out the asserted equivalence at smaller arity.
This bound concerns the simultaneous orbit construction with the indicated arrows.
Over \(\mathbb F_5\), inversion permutes the common multipliers including zero but sends \(2\) to \(3\).
In the infinite example \(\lambda(w_0)=0\) gives \(L^2=1\), so all finite lists retain exactly their relations.
Agreement with the identity on the dense finite sequences and disagreement on the constant one sequence rule out continuity.

### Source scope

I used the recorded checks of [Mun00](../literature/Mun00/readme.md#yin), Theorem 37.3, for compact products of circles and [Mor77](../literature/Mor77/readme.md#unaudited-discovery-overview), Chapter 5, Theorem 15, Corollary 1 and Theorem 16, for attribution of compact and discrete duality.
The compact subsemigroup step has a complete local proof but lacks a reference in the reviewed text.
For attribution I checked [Hernández Arzusa and Hofmann, Corollary 8, p. 3](https://arxiv.org/pdf/2008.10110v3#page=3) and the [publication record](https://doi.org/10.1007/s00233-021-10171-4).
Both subsemigroups here are compact, hence locally compact as required there.
The external proofs were not audited.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2448_v1.md#statement) | All axioms, both reconstructions, arrows, comparison with pairs and the three loss tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2448_v1.md#argument) | Entire proof, including both additions, orientation, naturality, surjectivity, zero ring and sharpness. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Intrinsic base ring recognition and functoriality under the exclusions in the contract. |
| [Finding](#finding) | [C2346 v1](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, graph argument, pair recognition, arrows and surjectivity used in C2448. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Product topology and compactness for arbitrary products of circles. |
| [Finding](#finding) | [Mor77](../literature/Mor77/readme.md#unaudited-discovery-overview) | Attribution of the compact and discrete duality facts proved in C2346. |
