---
author: Yin
---

# Finitely presented simple non-hyperlinear higher Brin–Thompson groups

<a id="ss26-u001"></a>
## Property (T) and non-hyperlinearity at large dimension

The [version inspected](readme.md#yin) is arXiv:2610.09524v2 of 10 October 2026 by Roman Sauer and Eduard Schesler with Appendix A by Francesco Fournier-Facio.
The reading of 15 December 2026 UTC covered all 33 pages for statements, proof structure and dependencies.
The authors discuss AI assistance on pp. 4–5.
On 29 December 2026 UTC I checked the results and the group argument below for the rank approximation comparison in [A0009 v6](../../../tasks/Yin_T_A0009_v6.md#flexible-working-milestones).
There has been no independent local verification of all ingredients of the property (T) and non-hyperlinearity proofs.

### Group input

For all sufficiently large integers \(n\), the higher Brin–Thompson group \(nV\) is finitely presented, infinite, simple and non-hyperlinear.
I accept this statement from [Theorem 1.4 and the following paragraph, p. 4](../../../literature/pdf/SS26.pdf#page=4), also [Theorem A.1, p. 23](../../../literature/pdf/SS26.pdf#page=23).
The references for simplicity and type \(F_\infty\) in the paragraph are Brin and Fluch–Marschler–Witzel–Zaremsky respectively.
No numerical threshold for \(n\) is needed here.
The group acts by finite dyadic prefix replacements on \((\{0,1\}^{\mathbb N})^n\).
Swapping two disjoint first-coordinate cylinders and fixing the rest gives a nontrivial involution.
Permuting arbitrarily large finite partitions by such cylinders also makes infinitude immediate.

By the [hyperlinearity convention](../ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences), the group admits no injective homomorphism into the unitary group of a tracial matrix ultraproduct.
Since it is simple, every such homomorphism is trivial.
This last implication uses simplicity in addition to the statement of Corollary A.5.

### The two steps

[Theorem 1.1, p. 3](../../../literature/pdf/SS26.pdf#page=3) gives property (T) for \(nV\) at large \(n\).
Sections 2–4 develop the criterion using affine isometric actions and asymptotic orthogonality for families of involutions.
The [proof on p. 18](../../../literature/pdf/SS26.pdf#page=18) uses Lemmas 5.2 and 5.4 and Proposition 5.5 to apply Theorem 2.7.
Section 5.3 gives another application.
[Corollary 5.14, p. 23](../../../literature/pdf/SS26.pdf#page=23) applies Theorem 2.7 to \(\operatorname{EL}_n(R)\) for any finitely generated associative ring with identity and all sufficiently large \(n\).
It provides a separate large-size argument for a property (T) conclusion also covered by the universal lattice results of Ershov and Jaikin-Zapirain.

[Theorem A.4 and Corollary A.5, pp. 24–25](../../../literature/pdf/SS26.pdf#page=24) use [ALT26, Corollary D](../ALT26/Yin_U001.md#tracial-ultraproducts-and-the-group-consequences).
In the notation of A.6 let \(U_w\) prescribe the first-coordinate prefix \(w\).
Write \(G=nV\) and \(\Gamma=\operatorname{Fix}_G(U_1)\) for the pointwise stabilizer, a copy of \(G\) acting on \(U_0\).
Both have property (T) for the chosen \(n\).
The centralizer of \(\Gamma\) fixes \(U_0\) pointwise, by minimality on \(U_0\) and the trivial center of \(\Gamma\).
It is not normal, as one sees by swapping \(U_0\) and \(U_1\).

The remaining step is the generation of \(G\) by the elements \(t\) satisfying \(t\Gamma t^{-1}\subseteq\Gamma\).
The proof uses \(t_0,t_1\) which take \(U_{10},U_{11}\), respectively, onto \(U_1\) and enlarge \(U_1\).
The group they generate with \(\Gamma\) therefore contains both pointwise stabilizers of \(U_{10}\) and \(U_{11}\).
Conjugating by elements fixing \(U_{11}\) gives pointwise stabilizers of nonempty clopens inside \(U_{10}\).
For arbitrary \(g\) choose a small such clopen \(U'\) whose image misses one of \(U_{10},U_{11}\).
An element of the corresponding stabilizer can move \(gU'\) inside \(U_0\).
The resulting local action on \(U'\) can be matched by an element fixing \(U_{11}\).
After that correction the product fixes \(U'\), proving generation as on [p. 25](../../../literature/pdf/SS26.pdf#page=25).
Thus \(\Gamma\) is infranormal, and hyperlinearity would force its centralizer to be normal.

The [normalization of the represented relative commutant](../../../literature/pdf/Tho26.pdf#page=2) in this argument is the underlying theorem of Thom with the centralizer problem settled by ALT26.
For an alternative way to see the obstruction, take a nontrivial \(s\) supported in a proper subcylinder of \(U_1\) and conjugate it into \(U_0\) by \(g\).
Then \(s\) centralizes \(\Gamma\) and \(gsg^{-1}\) fails to commute with some \(r\in\Gamma\).
Normalization forces the commutator \([r,gsg^{-1}]\) to die under every tracial matrix ultraproduct representation.
The split extension and double in [Zen26](../Zen26/Yin_U001.md#zen26-u001) use the same normalization theorem with a different pair and give finitely generated torsion-free examples.
