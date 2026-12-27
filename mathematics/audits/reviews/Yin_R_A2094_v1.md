---
author: Yin
---

# Lifting arbitrary solutions in the matching groups

## Finding

At 2026-12-27T19:51 UTC I independently reviewed for Yin the entire statement and argument of [Yin_C_A2125_v1, initial decision of 2026-12-27T19:49 UTC](../../claims/Yin_C_A2125_v1.md#decision-initial).
I worked in a separate context and took no part in proof development.
I formed my mathematical judgment from the fixed text, the relevant Task contracts, the necessary mathematical inputs and the primary source for the two theorems.
I had no drafts, development discussion, author defenses or prior verdict on this proof.
I then checked the selected decisions and review coverage of the direct dependencies and compared the source records with the uses here.

I find all four assertions and the probability conclusion proved.
The eventual lifting threshold is for one fixed finitely generated source and covers every homomorphism from it, even when the source has infinitely many defining relations.
This gives neither a simultaneous threshold for varying sources nor a section of each sampled presentation.
The proof makes no transfer of the full regular singular law to an individual sample and does not settle [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) or [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Events and factorization

The original law has a fixed nonabelian free group and a common positive constant in the lower bound \(\gamma L\) for the shortest nonempty reduced relation.
Ordinary thinness after division by \(L\), freeness of pairs, and the period estimates with the same \(\eta,E,\nu\) can be imposed together, including the characteristic-two event.
Each additional test uses an integer displacement bound or a finite list of words in finitely many variables and an integer bound on the number of factors.
At the \(j\)-th threshold only finitely many tests have been imposed, so the union bound gives the claimed choice with failure probability at most \(1/j\).
The number of imposed tests tends to infinity along every sequence of sizes in the statement.
Thus a finite system identified later using a sequence and an ultrafilter is still covered eventually.
C2124 applies to that sequence, including the whole geometric edges, with the free tree supplying a non-elementary action.

For a norm bounded by \(b\), choose a point at which the maximum displacement is at most \(b+1\).
Moving to a vertex at distance at most one gives a generator displacement bound \(b+3\).
Conjugating by the inverse of that vertex moves the test to the identity and preserves the kernel.
For the two ordinary Cayley graphs at one fixed index, finite vertex balls give both the required acylindricity counts and only finitely many possibilities for the conjugated generator tuple.
One target and tuple occur on an \(\omega\)-large set, giving equality of kernels there with \(K_\omega\).
Theorem B therefore gives a finite subsystem on \(F\) and on the fixed target without any claim of uniform ordinary geometry across indices.

For the modified family, either one target index or the free target occurs on an \(\omega\)-large set, or every finite set of indices is avoided on such a set.
In the first case finite reduction on that target gives (3).
In the second case let \(q:F(S)\to D\) send each letter to its specified generator and put \(R=q^{-1}(K_\omega)\).
Choose a finite \(R_0\subset R\) equivalent to \(R\) on \(F\).
Only the equations in \(R_0\) need to hold simultaneously at the coordinates before lifting, so finite intersection suffices.
Under nondivergence the vertex estimate gives at most \(m=\lceil b+3\rceil\) moves of C2123 (5) for each conjugated image.
C2123 gives one tuple in \(F\) projecting to the prescribed tuple after undoing the conjugation.
Its satisfaction of \(R_0\) forces all of \(R\) in \(F\).
It thus defines \(\psi_j:D/K_\omega\to F\) with \(\phi_j=\pi_{i(j)}\psi_j p\), where \(p:D\to D/K_\omega\) is the quotient.
This proves both (3) and lifting of the original maps on one \(\omega\)-large set.
Theorem B now gives part 1, so a finite reduction of \(R\) valid on the entire family gives (3) even for divergent sequences.

### The source for shortening

An algebraic ultraproduct realizes the quotient by \(K_\omega\) because its identity test is coordinate equality on an \(\omega\)-large set.
Conversely representatives of a finite generating tuple give coordinate maps from a finite rank free group.
An implication from finitely many relations to any one further relation passes to these subgroups by finite intersection.
For increasing kernels pulled back along a chain of epimorphisms, the finite subsystem for their union lies in one kernel.
The implication just checked then puts the entire union in that kernel, ruling out infinitely many proper steps.

A sequence of failures at increasing indices descends by (3) to a bad limit group, since any lift there would compose with the quotient to lift the original map.
Every \(\omega\)-large set of these indices is unbounded.
Termination allows a minimal such quotient \(P\).
For each fixed positive integer \(k\), the implication \(x^k=1\Rightarrow x=1\) passes to the ultraproduct, so \(P\) is torsion-free.
Free sources lift by choosing basis preimages.
In a nontrivial free product both factors are finitely generated retracts, proper quotients and subgroups of the same ultraproduct.
If neither were bad, the two eventual bounds could be combined and lifts would extend by the free product property.
Minimality excludes this splitting.
An HNN extension over the trivial subgroup is a free product with an infinite cyclic factor, including the cyclic case for trivial base.
Thus \(P\) has no nontrivial splitting over any finite subgroup.

On a unit edge an element preserving it has square fixing its endpoints and hence is trivial.
For a different image edge every path must leave and enter through endpoints, even if the edges share a vertex.
The four endpoint expressions are affine with integral intercepts and slopes in \(\{0,2,-2\}\).
Taking their minimum and then the maximum over generators leaves a piecewise affine function with breakpoints in \(\tfrac14\mathbb Z\).
Its minimum belongs to \(\tfrac12\mathbb Z_{\ge0}\), also for a constant piece.
This discrete set gives actual minima over edges and over all nonlifting maps to a given target.
No local finiteness of the modified graph is needed.

For the minimizing sequence, nondivergence contradicts the lifting conclusion above.
A nontrivial \(\omega\)-kernel would again give a proper bad limit quotient by (3).
Thus the divergent sequence has trivial \(\omega\)-kernel on \(P\) itself.
Theorem 5.29 applies with its finite splitting restriction satisfied for every size bound.
On an \(\omega\)-large set of indices there is a modular automorphism \(\alpha_j\) with \(\|\phi_j\alpha_j\|<\|\phi_j\|\).
A lift of \(\phi_j\alpha_j\) composed with \(\alpha_j^{-1}\) would lift \(\phi_j\).
Thus the shortened map is still nonlifting, contradicting minimality at that index.
This proves part 2 without a length bound on the original tuple.

### Logical consequences and source scope

For a fixed system \(W\subset F_d\), homomorphisms out of \(F_d/\langle\!\langle W\rangle\!\rangle\) encode exactly its solutions.
Failing samples in the chosen events at arbitrarily large sizes would yield a sequence contradicting part 2 for this one source.
For a finite conjunction a lifted tuple preserves every inequation by projection, and a fixed witness in \(F\) survives projection once its finitely many nontrivial reduced test words have length below \(\gamma L\).
Finite disjunction and negation give part 3.
For a finitely generated subgroup \(J\) of the stated ultraproduct, (3) on the free generators gives homomorphisms from \(J\) at an \(\omega\)-large set of coordinates.
For a given finite set the finitely many products \(x^{-1}y\) with distinct \(x,y\) in the set remain nontrivial together on another such set.
Intersecting with the cofinite range of part 2 for \(J\) gives a lift separating that set.
Convergence of markings makes the limiting word kernel equal to the ultrafilter kernel, including when a tuple generates its full target.

I found the source identifications adequate.
I used [R2075](Yin_R_A2075_v1.md#finding), [R2083](Yin_R_A2083_v1.md#finding), [R2092](Yin_R_A2092_v1.md#finding) and [R2093](Yin_R_A2093_v1.md#finding) at their recorded scopes for the four fixed inputs below, without repeating their full proofs.
I checked Groves and Hull, arXiv:1704.03491v1, [Theorem B](../../literature/pdf/GH19--arxiv-v1.pdf#page=3), [Definition 2.8 and Remark 2.9](../../literature/pdf/GH19--arxiv-v1.pdf#page=6), [Definition 3.3 and the family formulation on pp. 8–10](../../literature/pdf/GH19--arxiv-v1.pdf#page=8), [the norm and Definition 4.2 on pp. 12–13](../../literature/pdf/GH19--arxiv-v1.pdf#page=12) and [Definition 5.28 and Theorem 5.29](../../literature/pdf/GH19--arxiv-v1.pdf#page=28).
The family consists of pairs and the norm uses a maximum over the fixed generators and an infimum over all points.
I accept both theorems at statement and application depth.
I did not re-audit their proofs, including the detailed shortening arguments referred to in the sketch on p. 28.
Theorems 3.7 and 3.12 agree with the two finite subsystem arguments given locally.
The comparison with Kharlampovich and Sklinos concerns [the density model objective on p. 8](../../literature/pdf/KS24b--arxiv-v3.pdf#page=8) and [Definition 6.35](../../literature/pdf/KS24b--arxiv-v3.pdf#page=33).
No estimate or theorem for that model is used.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2125_v1.md#statement) | All four assertions, simultaneous events, unrestricted homomorphisms from each fixed finitely generated source and the probability conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2125_v1.md#argument) | Whole proof, both applications of Theorem B, (1)–(3), termination, minimal quotient, minimization and shortening, sentences and marked limits. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching law, fixed free presentation, linear lower bound on the shortest reduced relation and simultaneous events. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Ordinary hyperbolicity, uniform rescaled thinness, freeness of pairs, torsion-freeness and compatibility with characteristic two. |
| [Finding](#finding) | [C2123](../../claims/Yin_C_A2123_v1.md#decision-reviewed-short-powers) | Displacement and period hypotheses, lifting a fixed finite system at each fixed factor count, arbitrary exponents and common conjugation. |
| [Finding](#finding) | [C2124](../../claims/Yin_C_A2124_v1.md#decision-reviewed-uniform-actions) | Diagonal hypotheses, exact vertex moves, geometric edges, uniform hyperbolicity and acylindricity after adjoining the free tree. |
| [Finding](#finding) | [GH19 U001](../literature/GH19/Yin_U001.md#gh19-u001) | Groves and Hull v1, Definitions 2.8, 3.3, 4.2 and 5.28, Theorem B and Theorem 5.29 at statement and application depth. |
| [Finding](#finding) | [KS24b U001](../literature/KS24b/Yin_U001.md#ks24b-u001) | Comparison only with the density model problem of lifting prescribed solutions and its relation to universal sentences. |
