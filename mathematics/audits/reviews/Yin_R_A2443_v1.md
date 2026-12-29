---
author: Yin
---

# Sharp logarithmic loss and rank cuts for products free over a common algebra

## Finding

At 2026-12-29T22:39 UTC an isolated agent for Yin independently checked the whole [initial proposal of C2471 v1](../../claims/Yin_C_A2471_v1.md#decision-initial).
The reviewer had no part in proof development and received the proposal and its necessary inputs without development discussion or prior findings.
After flagging an ambiguity in “subalgebras”, the reviewer reread the statement specifying von Neumann subalgebras and the accompanying argument.
The proof establishes (1)–(4) with that convention, including the simultaneous projection, sharp constants and torsion assertions.

The distinction matters for both (1) and (3).
In \(M_2(\mathbb C)\) with normalized trace, two copies of the same non-selfadjoint algebra \(\operatorname{span}\{1,e_{12}\}\) satisfy the scalar alternating centered word test since every centered factor is a multiple of \(e_{12}\).
Taking \(X_1=X_2=e_{12}\) and \(s=1/2\) gives \(\Phi_s=0\) and cut minimum \(1/2\), yet the product is zero.
This weaker interpretation would allow the Gram operators and support projections to lie outside the free algebras.

### Simultaneous compression

The product inequality applies to every metric trial, including zero determinant, and star moments with the base determine each bounded singular law.
The top spectral cut realizes the maximum of the corner logarithm after splitting a possible atom.
When \(\Phi_s\) is finite, comparability of any two metrics makes each maximizing projection admissible at every trial.
Along (5), \(V^*DV\le1\) follows from \(VV^*=A\), so the displayed second derivative is nonnegative by cyclicity of the trace.
The regularized logarithms decrease to the corner logarithm, and the inverse path gives convexity for each compression defining \(g\).

The successive weighted interpolations give one \(K\) independent of the projection.
Maximizing there bounds every weighted supremum below by \(\Phi_s\).
Direct sums preserve the prescribed trace \(s\) and mix the finite corner values linearly.
Separation from the open upper orthant would give a nonnegative normal and hence a weighted supremum at most \(\Phi_s-\delta\).
In the moment limit, bounded commuting left and right actions give a separating trace vector, and the original moments give a normal embedding by C1299.
The regularizations are continuous on this compact space since the norms are uniformly bounded for each fixed metric.
Thus upper semicontinuity gives a single law satisfying all the closed inequalities, even for an uncountable base.
Amalgamation preserves the old joint law since the expectations restrict correctly and centered words determine mixed moments.
At \(s=0\) the zero projection works, and at \(\Phi_s=-\infty\) compression suffices.

### Loss and extremizers

The inputs \(e^{2t}R^*pR,CC^*\) of C1816 (3) are positive in the respective free algebras.
Inverting the outer trial gives the two multipliers \(H^{1/2}\) and \(H^{-1/2}\) of (2).
The scalar trial in C1816 (1) costs \(b_d(s)\) for each term, with the endpoint suprema obtained by limits.
Since \(r(pRC)\le s\), after subtracting \(2st\) the integral is over \((0,s)\) and decreases from a bounded integrand for \(t\ge0\).
Its limit is \(2F_s(pRC)\), even at a logarithmic divergence.
Division by two leaves one entropy loss.
Grouping reduced words preserves freeness, and the next metric multiplies the first factor of the remaining product within its own algebra.
Induction from the one-factor identity therefore adds exactly one allowance per interface.

For scalar base the Haar conjugation realizes the required free pair.
C691 (1)–(3) give rank \(s\) and logarithm \(-d h(s/d)/2\) for each adjacent pair map.
The supports match, so the finite logarithms add by the corner identification in C2452.
Repeating a single projection gives the same individual laws and zero logarithm at \(s\), realizing the entire gain.
Identities give upper equality, and the zero and full projections cover the endpoints.

### Ranks and group operators

Faithfulness gives \(k\le e\) since \((1-e)k(1-e)\) has zero expectation.
The intersection of \(a\wedge e\) and \(b\wedge e\) is \(k\) with full expected support in \(e\mathcal B e\), and centering there agrees with the original expectation.
C7 v13 (3) therefore gives the stated cut equality for \(e\ne0\), with \(k=0\) when \(e=0\).
Splitting the identity gives the reverse bound for every cut in any coupling.
Recursion with \((1-e_1)X_2\) retains the next cut term and attains the full minimum.
Polar identification preserves the nonzero singular data, including the metric terms and cut ranks, with zeros padded to the middle trace.
Free product normal forms give scalar freeness before matrix amplification, where centering is entrywise.
The repeated scalar unitary commutes with the numerical base, preserving the first Gram law.
Cyclic reduction excludes torsion in the free product for torsion-free \(G\), and a torsion element in the wreath product must then lie in the torsion-free lamp kernel.

### Sources and limits

The reviewer checked the direct project inputs at their invoked interfaces and the external statements against the cited pages.
The external results apply at the scopes below.
No missing source was found for these uses.
The review does not re-audit the source proofs or the full proofs of the input Claims and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2471_v1.md#statement) | All quantifiers and conclusions (1)–(4) for free von Neumann subalgebras, rectangular and group cases included. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2471_v1.md#argument) | Whole proof, boundary cases and sharpness. |
| [Finding](#finding) | [C565](../../claims/Yin_C_A0565_v1.md#singular-values-and-brown-projections) | Product inequality (8) and contraction comparison. |
| [Finding](#finding) | [FK86](../../literature/pdf/FK86.pdf#page=19) | Printed p. 286, diffuse tensor extension and Theorem 4.2(ii) under (5) for bounded operators. |
| [Finding](#finding) | [C1299](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) | Normal realization, tracial amalgamation and preservation of the old moments. |
| [Finding](#finding) | [GY19](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A, pp. 30 and 32, normal inclusions and compatible expectations over an arbitrary common base. |
| [Finding](#finding) | [C1816](../../claims/Yin_C_A1816_v1.md#decision-reviewed-general-base) | Formulas (1) and (3) including singular positive inputs and arbitrary finite trace mass. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#projections) | Formulas (1)–(3) with scalar base and trace fraction \(s/d\). |
| [Finding](#finding) | [C2452](../../claims/Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) | Composition between matching supports with finite logarithmic tails. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Author edition p. 7, Propositions 2.5–2.6 in normalized finite corners with trace rescaled. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Formula (3) for the meet in the expectation support corner. |
| [Finding](#finding) | [C1821](../../claims/Yin_C_A1821_v1.md#statement) | Scalar smoothing comparison only. |
| [Finding](#finding) | [C2470](../../claims/Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Small-width repeated-lamp rank comparison only. |
