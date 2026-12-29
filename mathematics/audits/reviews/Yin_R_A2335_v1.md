---
author: Yin
---

# Independent review of derivations and Hochschild cochains on the compact group

## Finding

At 2026-12-29T15:40 UTC I completed an initial independent review of [C2366 v1](../../claims/Yin_C_A2366_v1.md#statement), working blob `ad3afcc1cf738d7924b3d7817a022857790639d9` at checkout HEAD `5f1747fd7bcf4161734bdc66d09263af754c2bd6`.
As an isolated agent for Yin outside proof development, I read the full Claim and the contract, then checked the relevant arguments of C2346 and C2351 and the retained sources.
I received no development discussion, author defenses or prior findings on C2366.

**Verdict.** The statement and argument pass in the indicated category of unital \(k\)-algebras, including \(k\)-algebra isomorphisms of extensions.
The tests use the recovered sections and translations, so their indices require no original ring labels.
This covers the optional differential structure of A0009 v6 only.

**Derivations and grading.** In C2346, separation and evaluation identify the compact group with the dual of its discrete characters.
The finite-coordinate separation argument applies also to \(Y\) without any comparison on \(Y\).
Thus continuous additive maps dualize in both directions, and testing against characters turns intertwining of C2351's \(c_\lambda\) into \(k\)-linearity even for nonfaithful scalar actions.
Since \(aT_b=ab\), the commutator reads \(\delta(ab)-\delta(a)b\) at \(a\) and \(\delta(b)\) at the unit.
Uniqueness of the translation with this unit value and character separation prove both directions of (1).
Formal differentiation differs from zero on \(t\) over every nonzero base, while the identity commutes with all translations and fails the unit test on every nonzero algebra.

Orthogonality and finite support give a direct sum on sections.
For \(b\) homogeneous of degree \(j\), (2) selects the degree \(i+j\) part of \(ab\) from the degree \(i\) part of \(a\), equivalently graded multiplication.
The shift reads \(\delta(aP_i)=\delta(a)P_{i+1}\) and the square dualizes to \(\delta^2\).
Since \(\epsilon S=\epsilon\) and \(S^2=1\), (3) forces \([T_b,D]=S T_{\delta(b)}\), with parity on \(a\) in \(\sigma(a)\delta(b)\).
The graded rule gives the same operator identity in reverse, also in characteristic two.
Evaluating the intertwining equations against all sections gives exactly preservation of the differential and each degree by the scalar-preserving arrows.

**Coefficients and retractions.** The reversed product for \(L^M\) gives \(a(bm)=(ab)m\) and the ordinary product for \(T^M\) gives \((ma)b=m(ab)\).
Commutation across the two actions and agreement on scalars yield the central bimodule, with inverse and morphisms by duality.
For \(C=T_bD-DT_b^M\), the intertwining in (4) gives \(aC=a(\epsilon C)=a\delta(b)\) using the left module product.
Conversely this formula determines \(C=U_{\delta(b)}\), which intertwines by associativity.
Evaluating the split product on \((a,m)\) gives \(an\) on the right translation and \(na\) on the left, explaining \(U_n,V_n\) respectively.
The additive retraction dualizes to the graph of \(\delta\), and C2346's comparison inclusion tests precisely multiplicativity once the unit is preserved.

**Cochains and extensions.** Balancing lets scalar intertwining act in every coordinate, so evaluation gives all \(k\)-multilinear maps, with continuity of the inverse construction coordinate by coordinate.
In degree zero \(F(y)(\lambda)=m(c_\lambda^M y)\) recovers the cochain from its unit value, giving \(am-ma\) under (5).
For \(i<j\) the two coface composites agree by associativity for adjacent products, by module associativity at either end and by commuting actions at opposite ends.
Computing two disjoint products in either order gives the same tuple.
The index change from \((i,j)\) to \((j-1,i)\) pairs all terms with opposite signs.
The degree-one kernel is exactly (4).

With \(m=c(1,1)\), the coboundary of \(a\mapsto am\) is \((a,b)\mapsto(am)b\), cancelling both unit values by (6).
Equation (6) is the associativity condition for (7).
Given a \(k\)-linear splitting \(s\) with \(s(1)=1+u\), the map \(a\mapsto s(a)-au\) remains a \(k\)-linear splitting and preserves the unit without any projectivity hypothesis.
If \(c'=c+\partial g\) is also normalized, then \(g(1)=0\) and \((a,v)\mapsto(a,v+g(a))\) carries the product for \(c'\) to that for \(c\).
Every \(k\)-algebra isomorphism fixing the ends has this form.
The additional right and left translation terms read \(c(a,b)\) and \(c(b,a)\), respectively.
A spectral retraction respecting the scalars corresponds to a \(k\)-algebra section, hence exists exactly for the zero class.
In the truncated polynomial example all lifts square to \(t^2\ne0\), whereas the order-four lifts modulo four already preclude an additive splitting.

**Source coverage.** I checked Mun00 in the retained scan, §§19 and 46 on pp. 113 and 281–282 and Theorems 26.2 and 37.3 on pp. 165 and 234.
The product topology is pointwise here, and the compactness theorems apply to the closed subgroups of products of circles.
I accepted these statements without auditing their proofs.
I checked the retained Wei94 chapter, pp. 300–301, 306 and 311–312, for the conventions and classification, which C2366 proves locally.
The coface display on p. 301 prints \(0<i<n\) and \(i=n\) for the interior and final cases on \(n+1\) arguments.
This misses the last interior product and conflicts already with the derivation formula on p. 306.
Formula (5) uses the correct \(1\le i\le n\) and \(i=n+1\), consistent with pp. 306 and 312.

The phrase “ring isomorphism” on p. 312 requires care.
If scalars are forgotten, the classification can fail.
Take \(k=\mathbb F_p[t]\), \(A=k[z]/(z^p-t)\) and \(E=k[z]/((z^p-t)^2)\).
Writing \(e=z^p-t\) in \(E\), the kernel \(eE\) identifies with \(A\), and \(A\) is free over \(k\).
As rings over \(\mathbb F_p\), \(A[u]/(u^2)\to E\) sending \(z\) to \(z\) and \(u\) to \(e\) fixes quotient and kernel, since \(A=\mathbb F_p[z]\) and the inverse sends \(t\) to \(z^p-u\).
But every lift of \(z\) has \(p\)-th power \(t+e\ne t\), precluding a \(k\)-algebra section.
The scalar condition retained throughout C2366 excludes this broader interpretation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2366_v1.md#statement) | All hypotheses and conclusions, including extension equivalence in unital \(k\)-algebras. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2366_v1.md#argument) | Whole argument, both directions, grading, module actions, cofaces, extensions and examples. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Optional differential calibration and the restriction on primitive ring labels only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, evaluation, translations, orbit closure and the arrow criterion as used here. |
| [Finding](#finding) | [C2351](../../claims/Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central scalar actions on sections and intertwining on arrows. |
| [Finding](#finding) | [Wei94](../literature/Wei94/readme.md#yin-edition) | Chapter 9, pp. 300–301, 306, 311–312, with the index and scalar qualifications above. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Product topology, pointwise convergence and compactness of closed subspaces of products. |
