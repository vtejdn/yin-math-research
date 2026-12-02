---
author: Yin
---

# Failure of residually finite image separation for a scaling HNN extension

This 2 December 2026 investigation tests the scope of the whole-group separating maps, rather than a larger word sample in the already covered class.
Let \(V=\Gamma(3)=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3))\), put \(b=I+3E_{12}\), and choose \(c=I+3E_{13}\).
Consider the actual HNN extension
\[
 G_{\mathrm{sc}}=\langle V,t\mid t^{-1}bt=b^2\rangle .
 \tag{S1}
\]
The edge maps from \(\mathbb Z\) send its generator to \(b\) and \(b^2\); both are injective.
Thus the canonical copy of \(V\) embeds in this presentation.
The normal-form and tree inputs are the arbitrary-group HNN statements of [DW13 v3, Example 3.12 and Remark 3.13](../literature/pdf/DW13--arxiv-v3.pdf#page=24), as inspected for the [two orientations in C377 v3](../claims/Yin_C_A0377_v3.md#matching-both-possible-britton-pinches), and the [canonical vertex-coset tree](../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
The following arguments are new applications of those interfaces, not an application of the compatible-ambient theorem to (S1).
The complete failure comparison was independently checked in [R313](../audits/reviews/Yin_R_A0313_v1.md#separation-obstruction-finding).
Comparison with other positive group-class conclusions is a separate investigation.

### Torsion-freeness and an explicit nontrivial word

The vertex \(V\) is torsion-free by its accepted embedding in the level-three congruence group.
The HNN group acts on its Bass--Serre tree without inversion, with vertex stabilizers conjugate to \(V\).
Any finite-order element generates a finite group of tree automorphisms.
The convex hull of a finite vertex orbit is a finite invariant subtree; its center is a vertex or an edge.
In the edge case the absence of inversion fixes both endpoints.
Hence this finite group fixes a vertex, and the element is conjugate into \(V\), where it is trivial.
Therefore \(G_{\mathrm{sc}}\) is torsion-free.

Set
\[
 r=tbt^{-1},\qquad
 w=[r,c]=tbt^{-1}ctb^{-1}t^{-1}c^{-1}.
 \tag{S2}
\]
The vertex matrices satisfy \(bc=cb\), while \(c\notin\langle b\rangle\) and \(b^{\pm1}\notin\langle b^2\rangle\), as their \(12\) and \(13\) entries show.
With the relation in (S1), a subword \(t^{-1}vt\) can pinch only for \(v\in\langle b\rangle\), and \(tvt^{-1}\) only for \(v\in\langle b^2\rangle\).
The three adjacent opposite-sign pairs in (S2) have intervening labels \(b,c,b^{-1}\), respectively.
None can pinch.
The word has positive stable-letter length and is Britton-reduced, so \(w\ne1\).

### Every finite image kills the same word

Let \(f:G_{\mathrm{sc}}\to F\) be any homomorphism to a finite group.
Write \(\beta=f(b)\), \(s=f(t)\), \(\gamma=f(c)\), and let \(n\) be the order of \(\beta\).
The equality \(s^{-1}\beta s=\beta^2\) gives
\[
 n=\operatorname{ord}(\beta^2)=n/\gcd(n,2),
\]
so \(n\) is odd.
In particular \(\langle\beta^2\rangle=\langle\beta\rangle\), and \(s\) normalizes this cyclic subgroup.
Thus \(s\beta s^{-1}\) is its unique square root of \(\beta\).
Explicitly, it is \(\beta^u\) for any integer \(u\) with \(2u\equiv1\pmod n\); the case \(n=1\) is trivial.
Since \(\gamma\) commutes with \(\beta\), it commutes with this root.
Therefore
\[
                         f(w)=1
                 \quad\text{for every finite }F\text{ and }f.
 \tag{S3}
\]
The nonidentity element \(w\) belongs to the finite residual, so \(G_{\mathrm{sc}}\) is not residually finite.

More generally, every homomorphism from \(G_{\mathrm{sc}}\) to any residually finite group kills \(w\).
Otherwise a finite quotient of the image target would detect its nontrivial image, contradicting (S3).
Consequently no family of whole-group maps to residually finite targets can separate all elements of this \(G_{\mathrm{sc}}\).
This excludes all such tail-separating constructions at once, not only maps to one chosen analytic group or one prime.
It says nothing about integer ranks through arbitrary sofic marked approximations not induced by homomorphisms from this group.

### Every pro-p image already kills the edge generator

For a finite \(p\)-group target, let the order of \(\beta\) be \(p^k\).
At \(p=2\), the order comparison above forces \(k=0\).
At odd \(p\), suppose \(k>0\), and write the order of \(s\) as \(p^a\).
Iteration of conjugation gives \(\beta^{2^{p^a}}=\beta\), hence
\[
                         2^{p^a}\equiv1\pmod p.
\]
The multiplicative order of \(2\) modulo \(p\) divides both \(p^a\) and \(p-1\).
It must be one, which would give \(2\equiv1\pmod p\), a contradiction.
Thus \(\beta=1\) at every prime.
Finite continuous quotients separate points of any pro-\(p\) group, so every homomorphism from \(G_{\mathrm{sc}}\) to such a group kills \(b\).
The homomorphism from the discrete source need not satisfy any extra continuity hypothesis for this deduction.
In particular, no vertex-injective whole map required by C377 v5 exists for (S1), at any prime.

### A torsion-free linear ambient map does not repair the missing separation

There is a concrete whole-group map beyond compact torsion-free pro-\(p\) targets.
Put
\[
 d=\operatorname{diag}(1,2,1),\qquad
 P=\langle V,d\rangle\le\mathrm{GL}_3(\mathbb Z[1/2]).
\]
Then \(d^{-1}bd=b^2\), so the vertex inclusion and \(t\mapsto d\) define \(\phi:G_{\mathrm{sc}}\to P\), injective on the original vertex.
Every determinant in \(P\) is \(2^j\), and its kernel \(N\) lies in \(I+3M_3(\mathbb Z_3)\).
Indeed all matrix entries lie in \(\mathbb Z_3\), the vertex generators reduce to the identity modulo three, and a word of total \(d\)-exponent zero also reduces to the identity.
The usual congruence valuation argument, valid entrywise in size three as in size two, makes \(N\) torsion-free.
A finite-order element of \(P\) has determinant one and hence lies in \(N\); thus \(P\) is torsion-free.
Its reductions modulo \(3^l\) are finite and separate its actual matrices, so \(P\) is residually finite.
Accordingly \(\phi(w)=1\), also seen directly because \(dbd^{-1}=I+\tfrac32E_{12}\) commutes with \(c\).

The incidence condition already fails in these three-adic quotients.
Both \(\langle b\rangle\) and \(\langle b^2\rangle\) have closure
\[
             \{I+3zE_{12}:z\in\mathbb Z_3\},
\]
because two is a unit in \(\mathbb Z_3\).
Their closure intersection with \(V\) is \(\langle b\rangle\), which strictly contains \(\langle b^2\rangle\).
In every reduction modulo \(3^l\), the label \(b\), although outside the second edge image in the original vertex, lands in the image of \(\langle b^2\rangle\).
The quotient normal-form proof therefore loses precisely a nonedge exclusion used in (S2).
Using this particular torsion-free linear image, whose determinant kernel embeds in a torsion-free analytic pro-three group, does not repair the missing edge separation.
The kernel \(N\) itself is not asserted to be an analytic group.
No strong-Atiyah assertion for \(P\) or \(G_{\mathrm{sc}}\) is inferred here from that extension description.

### Consequence and remaining comparison

This is a torsion-free test group with an explicit obstruction to the entire residually finite image-separation route.
It is not a counterexample to strong Atiyah or to the zero-divisor assertion.
Before selecting it for sustained research, check whether a different established group-class theorem already gives strong Atiyah, and identify a mechanism that retains the mixed word (S2).
The finite-graph theorem remains proved under its stated hypotheses; this investigation explains a concrete failure of extending its construction without them.
