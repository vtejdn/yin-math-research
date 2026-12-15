---
author: Yin
---
# Chakraborty and Flores on twisted group von Neumann algebras

<a id="cf26-u001"></a>
## Congruence reduction and amenable edge groups

[ArXiv v1](readme.md#yin) was read on 15 December 2026 UTC, with the applications below checked against the statements and proof mechanisms on pp. 3–4, 13–15 and 21–23.
This inspection does not certify the full proof chain or the external algebraic K-theory calculations.
Pages 23–24 discuss the authors' use of AI.

### Which twists and which covers

[Definition 2.1, p. 4](../../../literature/pdf/CF26.pdf#page=4) calls a countable discrete group cocycle-hyperlinear when all its circle-valued twists give Connes-embeddable group von Neumann algebras with their canonical traces.
This requires more than the trivial twist.
[Theorem A, p. 3](../../../literature/pdf/CF26.pdf#page=3) and §3 use an action with treeable orbit relation and almost everywhere amenable stabilizers.
[Theorem B](../../../literature/pdf/CF26.pdf#page=3), [Theorem 4.4 and Corollary 4.5](../../../literature/pdf/CF26.pdf#page=15) concern \(\operatorname{SL}_n(\mathbb Z)\), \(\operatorname{GL}_n(\mathbb Z)\), \(\operatorname{PSL}_n(\mathbb Z)\) and central extensions, with \(n\ge2\).
For \(n=2\) Theorem 4.4 uses treeability.
Proposition 5.10 as invoked in the proof of Corollary 4.5 assumes a perfect quotient, so that invocation alone does not supply the rank-two central extension case.
An extension of a virtually free group by a central subgroup has a finite-index subgroup which is the product of that central subgroup with a free group, by lifting a free basis.
This separates the rank-two issue from congruence reduction.

For \(n\ge3\), [Proposition 4.1 and Corollary 4.2, pp. 13–14](../../../literature/pdf/CF26.pdf#page=13) give the isomorphism on integral second homology induced by reduction modulo four and the resulting inflation isomorphism on \(H^2(-,\mathbb T)\).
The proof uses the stable Steinberg kernel in ranks at least five and van der Kallen's calculations for ranks three and four.
The stable argument uses the extension \(\operatorname{St}_n(A)\to E_n(A)\) with its \(K_2\) kernel, as in Proposition 2.4.
One should not use the literal equality of the Steinberg and elementary groups printed on p. 13.
[Lemma 4.3, pp. 14–15](../../../literature/pdf/CF26.pdf#page=14) sends a twisted generator to the tensor product of its finite-quotient twisted generator and its untwisted regular generator.
The second factor gives the correct trace and the first implements the multiplier.

A consequence for [S22](../../../strategies/Yin_S_A0022.md#verified-inputs-and-current-obstructions) uses the **homology** statement.
For a finite central kernel \(A\) and \(n\ge3\), both groups in the reduction are perfect.
The natural universal coefficient isomorphism \(H^2(-,A)=\operatorname{Hom}(H_2(-,\mathbb Z),A)\) identifies inflation with precomposition by reduction on homology.
Thus each such extension of \(\operatorname{SL}_n(\mathbb Z)\) is a pullback of a finite extension and embeds in the product of a residually finite group and a finite group.
For \(n=2\) the finite-index product argument already gives residual finiteness.
In fact the core of any finite-index subgroup of this product is still of finite index in the whole extension.
No reduction modulo four in rank two, residual finiteness of arbitrary central extensions, or classification of possible counterexamples follows from this argument.

### Amalgamated products and HNN extensions

Under cocycle-hyperlinearity at the vertices and amenability at the common subgroup, [Lemma 5.13, Proposition 5.14 and Corollary 5.15, p. 21](../../../literature/pdf/CF26.pdf#page=21) treat amalgamated products via reduced words, trace-preserving conditional expectation and the cited Brown–Dykema–Jung Corollary 4.5.
For \(\Gamma=\operatorname{HNN}(G,H,\nu)\) with \(H\le G\) and \(\nu:H\to G\) injective, [Proposition 5.16, p. 22](../../../literature/pdf/CF26.pdf#page=22) identifies the twisted algebra with an HNN extension.
Its vertex algebra is \(M=L_{\omega|_G}(G)\), its edge algebra is \(P=L_{\omega|_H}(H)\), and conjugation by the stable unitary gives the second embedding of \(P\) in \(M\).
The trace is fixed on the vertex and vanishes on reduced words.
[Corollary 5.17, p. 23](../../../literature/pdf/CF26.pdf#page=23) cites Fima–Freslon, Corollary 6.10, to obtain cocycle-hyperlinearity from a cocycle-hyperlinear base and amenable edge.
Use the vertex and edge of Proposition 5.16 in that argument, since the prose on p. 23 interchanges several algebra labels.

For ordinary hyperlinearity one can run the operator-algebra argument with the trivial twist alone.
For the finite-edge version needed in [A0007](../../../tasks/Yin_T_A0007_v4.md#contract), the [Ueda matrix construction](../Ued08/Yin_U001.md#ued08-u001) gives a separate route via finite-dimensional amalgamation.
In either argument subgroup restriction supplies the converse.
In the [JZ26 application](../JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters), a determinant violation can already be tested before adjoining stable letters by [C644](../../../claims/Yin_C_A0644_v1.md#statement).
