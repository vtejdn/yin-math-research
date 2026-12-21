---
author: Yin
---
# Descent of extensions from virtual retracts of right-angled Artin groups

## Finding

At 2026-12-21T22:48 UTC I checked the full statement and argument of C1174 v1 at Git blob `dc5ba62994b69ecb0e5a812eb4e85d6f49c5abdb` as an isolated Codex reviewer for Yin.
I had no part in developing the proof and formed my initial findings from the mathematics and its cited inputs before reading the assessment.
No prior review or proposer discussion was supplied.
The argument establishes the stated conclusions, including simultaneous descent and the finite extension version.
This finding concerns the claim alone.

The presentation (2) retains \(M\) by its map to \(E\) and gives the prescribed Artin presentation modulo \(M\).
Induction on \(B\) applies because restriction preserves the outer image condition and each quotient image is a subgroup of the original one.
The two lifts in (3) centralize \(M\), so their ratio lies in \(Z(M)\) and multiplication of lifts makes the ratio a homomorphism.
Conjugating by \(\alpha(e)\) or by \(e\) acts identically on these lifts since the conjugators differ by an element of \(M\).
This gives the required equivariance.
The abelian kernel over \(C/(L\cap C)\) makes \(C/J\) elementary amenable.
Induction on the link is legitimate even when \(C=B\), and \(r|_C=\mathrm{id}\) forces the discarded lifts over the link to be fixed pointwise.
Thus no torsion restriction on the center enters.

The permutation \(ub\mapsto\alpha'(u)b\) within each right coset implements the induced automorphism of \(E'_C\) while the left translations give a faithful action of \(E'_B\), preserving the embedded kernel.
The two maps for the semidirect product are inverse on generators, including when there is just one coset.
The separate quotient maps and the outer action put \(F/N\) in a finite product of elementary amenable groups.
Here \(N\) is normal in \(A'\), so \([N,N]\) is normal there as well.
The normal abelian subgroup \(N/[N,N]\) gives elementary amenability of \(F/[N,N]\), and Lemma 3.3 gives torsion-freeness.
Both properties pass to the extension by \(B'\).
Inner action over \(N\) gives surjectivity of \(W\to N\).
The central kernel and a lifted free basis give the direct product in (4), while \(f(W)\subseteq Z(f(M))\) for each map separately.
Consequently \([W,W]\) is normal in \(E'\), misses \(M\) and is killed by every map.
Its inverse image has base quotient \(A'/[N,N]\).

For finite index, the identity for \(h\) gives the displayed product and inverse.
Conjugation sends factor \(x\) to \(ax\) by \(e_x\), which gives the asserted outer image bound after removing coordinatewise inner actions.
The quotient of each prescribed image by \(f(M)^X\) embeds in the extension of \((f(E)/f(M))^X\) by the finite permutation group on \(X\).
The separate permutation map puts the projected subgroup in \(S\) even for an empty list.
Evaluation at the fixed coset is surjective over \(S\), so it preserves normality and detects any possible intersection with \(M\) through \(M^X\).
Restriction of the pullback along a retraction recovers the original extension, and the resulting base quotient embeds as claimed.

When \(S\) is normal of finite index in \(\Gamma\), the ratios of the conjugate lifts on \(J\) are central in \(M\) and multiplicative.
Their common kernel consists exactly of elements with a lift in \(\bigcap_i D_i\).
Thus \(J/J'\) is abelian, and the second application over \(S\) is available before taking the finite intersection of conjugates.
The resulting \(L\subseteq J'\) still has common lifts, and \(S/L\) embeds in a finite product of torsion-free elementary amenable groups.
Finite subgroups of \(\Gamma/L\) therefore inject into \(\Gamma/S\).
The fiber product criterion follows by adjusting a representative by an element of \(D\).
For a central extension the change of section gives exactly a coboundary, with no restriction on the orders of the phases.
The remaining torsion-free cases follow by taking \(M=1\) or by extension.

**Source coverage.**
I checked Schreve's arXiv v2, §3 on pp. 4–6 and Theorem 6.2 on p. 12, and Löh's September 2017 draft, Corollary 4.2.8 on printed p. 92.
The closure properties include finite products by extension.
Lemma 3.3 applies to the free group \(F\) and its normal subgroup \(N\), and the subgroup theorem supplies freeness of \(N\) without rank or index bounds.
Theorem 6.2 gives the required virtual retraction for compact special groups, and restricting to the vertices in finitely many generating words retains that retraction.
I accept these inputs at the stated scopes without a full audit of their underlying proofs.
The earlier surface calculation supplies context only.
I found no missing substantive dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1174_v1.md#statement) | All hypotheses and conclusions, including the finite list, central multiplier and finite extension clauses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1174_v1.md#argument) | Whole proof from the Artin induction through the finite-index, retract and common lift arguments. |
| [Finding](#finding) | [Sch14b](../../literature/pdf/Sch14b--arxiv-v2.pdf#page=5) | Elementary amenable closure on p. 4, Lemma 3.3 on p. 5 and Theorem 6.2 on p. 12, with their local hypotheses. |
| [Finding](#finding) | [Loh17](../../literature/pdf/Loh17--author.pdf#page=104) | Corollary 4.2.8 applied to the subgroup \(N\) of the free group \(F\). |
