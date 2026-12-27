---
author: Yin
---

# Uniform actions and the two uses of shortening

<a id="gh19-u001"></a>
## The family and its limit groups

I checked [Definitions 2.3 and 2.8 and Remark 2.9](../../../literature/pdf/GH19--arxiv-v1.pdf#page=5), [Definition 3.3 and Theorem 3.7](../../../literature/pdf/GH19--arxiv-v1.pdf#page=8) and [the norm and Definition 4.2](../../../literature/pdf/GH19--arxiv-v1.pdf#page=12) in the [first preprint](readme.md#yin).
The family consists of groups with specified isometric actions on geodesic spaces.
The spaces must have a common thin-triangle constant.
For every \(\epsilon>0\) the same \(R_\epsilon,N_\epsilon\) must work throughout the family, so at most \(N_\epsilon\) elements move two given points each by at most \(\epsilon\) whenever the points are at distance at least \(R_\epsilon\).
At least one action must be non-elementary.
It suffices for that requirement to include a nonabelian free group acting on its tree, by the independent translations on axes of two different generators.

Fix a nonprincipal ultrafilter \(\omega\) on the natural numbers.
For a finitely generated source \(D\) with finite generating set \(S\), each map to a member has norm
\[
             \|\phi_i\|=\inf_{x\in X_i}\max_{s\in S}
                                       d_i(x,\phi_i(s)x).
\]
Divergence means that this tends to infinity along \(\omega\).
The limit map is the quotient of \(D\) by the elements killed on a set in \(\omega\), testing each element separately.
Factorization of \(\phi_i\) through the limit map on a set in \(\omega\) requires the inclusion of that entire kernel in \(\ker\phi_i\) there.
This is stronger than testing a finite part of the kernel at a time without uniformity.

### Two theorem statements

[Theorem B, pp. 3 and 33](../../../literature/pdf/GH19--arxiv-v1.pdf#page=33) states that for a uniformly acylindrically hyperbolic family, factorization through the limit map almost surely with respect to \(\omega\) for every nondivergent sequence from every finitely generated source implies equational noetherianity of the family.
By [Definition A and Theorem 3.7](../../../literature/pdf/GH19--arxiv-v1.pdf#page=9) this gives a common finite subsystem for each system of group equations without coefficients, and the same factorization property for arbitrary sequences.
[Theorem 3.12](../../../literature/pdf/GH19--arxiv-v1.pdf#page=10) gives termination of descending chains of proper epimorphisms of limit groups for such a family.

[Definition 5.28 and Theorem 5.29](../../../literature/pdf/GH19--arxiv-v1.pdf#page=28) concern a divergent sequence with **trivial** \(\omega\)-kernel on the source itself.
The finitely generated source must not split over a finite subgroup of order at most the specified \(2C\).
The theorem excludes shortness on a set in \(\omega\).
Shortness is minimality of the norm under precomposition by the indicated modular automorphisms.
In particular minimality under all automorphisms suffices.
For a noncyclic torsion-free freely indecomposable source there is no nontrivial splitting over any finite subgroup, since a splitting over the trivial group gives a free product or the cyclic case.
Merely knowing that each limiting kernel element dies eventually would not justify applying Theorem 5.29 directly on an arbitrary initial source.

I use these two inputs at statement and application depth.
I checked the passage from Theorem 6.8 and the shortening quotients to the formulation of Theorem B on p. 33 and the hypotheses of Theorem 5.29.
The proof of Theorem 5.29 on p. 28 is a sketch referring to earlier work for the detailed shortening arguments.
I did not reprove those arguments, audit the full structure theory of the limit groups or compare the journal text.
Neither result by itself gives uniformity for a rescaled sequence of Cayley graphs, nor does the factorization conclusion alone imply lifting through a specified free presentation.
