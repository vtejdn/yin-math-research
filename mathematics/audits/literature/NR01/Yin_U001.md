---
author: Yin
---

# Universal localization and its first self-Tor group

<a id="nr01-u001"></a>
## Source statement and conventions

Use [NR01, arXiv v1](readme.md#arxiv-v1), pp. 2--3 and 24--25.
The source takes rings to be associative and unital, and uses left modules unless a different side is specified.
Its universal localization generalizes the [matrix-localization convention already retained from Lin06](../Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) to morphisms between finitely generated projective modules.

Let \(Q\) be a ring and let \(\sigma\) be a collection of morphisms \(s:P_s\to Q_s\) between finitely generated projective left \(Q\)-modules.
A ring homomorphism \(Q\to T\) is \(\sigma\)-inverting when every map
\[
                 T\otimes_QP_s\longrightarrow T\otimes_QQ_s
\]
is an isomorphism.
The universal localization \(Q\to S=\sigma^{-1}Q\) is initial among such homomorphisms.
The source uses \(R\) for the base ring; here the subscript distinguishes the target module \(Q_s\) from the base ring \(Q\).
Inverting square matrices is the special case of morphisms between finite free modules.
For a square matrix, the left-module and right-module presentations both require its two-sided matrix inverse, so the convention is compatible with the right-module presentation in Rei06.

<a id="first-tor-vanishing"></a>
## Corollary 3.27

For every such universal localization, Corollary 3.27 on p. 25 asserts
\[
 S\otimes_QS\xrightarrow{\mathrm{multiplication}}S
      \text{ is an isomorphism},
 \qquad
                       \operatorname{Tor}^{Q}_1(S,S)=0.
\]
The first tensor factor and first Tor argument are right \(Q\)-modules; the second factors are left \(Q\)-modules.
There is no injectivity, Ore, hereditary-ring or flatness assumption on \(Q\to S\) in this assertion.
The result applies directly to a universal localization at square matrices.

Proposition 3.26 on pp. 24--25 first treats a right \(Q\)-module \(M\) for which \(M\otimes_Qs\) is invertible for every \(s\in\sigma\).
It gives \(M\to M\otimes_QS\) as an isomorphism and \(\operatorname{Tor}^{Q}_1(M,S)=0\).
Its proof uses a spectral sequence for a derived tensor with the localization object: the terms in bidegrees \((0,0)\) and \((-1,0)\) have no incoming or outgoing differential and are identified with the corresponding terms of \(M\).
The corollary substitutes \(M=S\); the multiplication map is inverse to the displayed unit-induced map.
This proof passage was read, but its derived-category construction and Proposition 3.24 were not independently audited.
Corollary 3.27 is accepted as an established external input at its stated scope.
Remark 3.28 attributes the first-Tor result to Schofield, p. 58; that book proof was not inspected here.

<a id="higher-tor-boundary"></a>
## Higher Tor is a separate premise

Definition 0.1 on p. 3 calls a ring map \(Q\to S\) stably flat when multiplication \(S\otimes_QS\to S\) is an isomorphism and \(\operatorname{Tor}^{Q}_i(S,S)=0\) for every \(i\ge1\).
Remark 0.2 distinguishes this condition from the corollary's one-degree vanishing.
The source explicitly notes that universal localizations can have nonzero higher Tor.
No such higher vanishing, exactness of arbitrary scalar extension, or injection of \(Q\) into \(S\) follows from the inspected corollary.
The scoped reading is of these definitions, statements and selected proof steps, not a complete proof audit of NR01.
