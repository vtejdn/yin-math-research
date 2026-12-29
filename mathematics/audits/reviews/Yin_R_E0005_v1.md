---
author: Yin
---

# Independent review of the twelve-generator extension and its spatial comparisons

## Finding

At 2026-12-29T11:23 UTC I found the full statement of E5 v1 supported by its argument and the cited inputs at their stated scopes.
I reviewed the initial [statement](../../claims/Yin_C_E0005_v1.md#statement) and [argument](../../claims/Yin_C_E0005_v1.md#argument) in Git blob `673a689a7eba7bcfabaab792efb283bbdc5bb74f` as an isolated agent outside proof development.
I received the fixed mathematics and its dependencies without proposer discussion, author defenses or earlier findings on E5.

### The two embeddings and the finite ball

C1359 v2 applies with the free group of rank two as the group embedded in a quotient.
Any relation on lifts of its free pair would descend to that pair.
Conjugating one lift by distinct powers of the other gives free lists because successive distinct conjugators leave a nonzero intervening power after equal indices are grouped.
Projection onto \(P_1\) thus embeds the first edge image faithfully even for repeated or trivial old marks.
The second edge map is injective by the same freeness.
Normal form gives both vertex injections and shows that \(P_2\cap G\) lies in the kernel of this faithful projection on the edge.
Also \(P_1\cap G=1\).
Cyclic reduction first in the amalgam and then in the free product leaves finite-order elements conjugate into \(G\), since a reduced word with different end factors has reduced powers and each \(P_i\) is torsion-free.

For fixed marking size the old letters are the fixed words \(v_i u_i^{-1}\).
The projection of a first-vertex word determines at most one candidate edge word, independent of \(G\).
Equality to its lift involves finitely many old word tests, as does each later step of the limiting reduction.
Thus the entire finite reduction stabilizes, including negative membership tests.
The two presentations alone determine the required radius, independently of the size of the edge basis.
An injection preserving products within that ball fixes the identity by idempotence, respects inverses and realizes every relator by its prefix products.
C1359 forces every letter to the identity, contradicting the embedded nontrivial vertex groups.

### The solution and the estimates on the whole group

The right cosets carry copies of the old regular action.
The new Gram matrix is \(h^2W\operatorname{diag}(P,I,\ldots,I)W^*\), giving the asserted bounds and unchanged scalar corner.
The unitary and padding preserve injectivity of the square part.
Every row of \(J\) meets a padding column since its first entry has modulus strictly below one.
This puts each \(w_i\) in a separate matrix entry without cancellation.
A single nonzero coefficient at \(g\) gives sites \(g,w_i g\) in the solution support, whose quotients give every generator.
This works for each finite scale by E3 and for the comparison rows by their nonzero last column and invertible resolvent.

The residual is the old residual with zero padding.
For the solution, \(\widehat Z^*\widehat Z=h^{-2}Z^*Z\) preserves the normalized cap, and orthogonality of coordinate blocks gives (1) even at coincident sites.
The zero identity mass in E2 survives by the two trivial intersections above.
For a deletion set \(B\), each summand loses only the old mass on \(w_i^{-1}B\cap G\), a set of size at most \(|B|\).
This proves preservation of E2 (6) with its original constants.
Convexity preserves both the atom and convolution norm bounds, including the stronger solution atom bound of E4.
The scalar and residual probabilities simply extend by zero.
These are exactly the single-field inputs to E2 for coinciding or distinct distinguished sites, so its mixed products and rectangles allow all translations and reversals in the extension.

The fixed Walsh choice clears denominators with \(h=4\) throughout the marked family.
The order-\(p\) witness survives as a word, and absence of other prime torsion gives the same return test in the cyclic count of E3 (2).
The common Gram bounds and fixed words give its compact-scale approximations.
The scalar law preserves both spectral tails and the two-scale obstruction, and the column and residual norm identities preserve the normalization estimates.
Thus the large-scale bounds, product estimates and omission of a cycle edge in the pinned graph argument still apply.

### Simultaneous comparison

For each \(Q,B\) the choice of tolerance and auxiliary letters in E4 precedes the enlargement and works for all its filters.
Its widths are unchanged and the two largest slot values of \(m\) still give the same row and column bounds by Cauchy–Schwarz.
The permutation and remainder count therefore works on the enlarged label set, with the original integer lower count and mass-one bridge argument.

On the comparison side the rational rotations have nonzero first-column entries since all their sines and cosines are positive.
The successive rows may have separate denominators.
For each fixed admissible test the laws and eventual strict conditions are unchanged from E4.
The probability error is at most \(2(1-|J_{j,11}|^2)\) in \(\ell^1\), so the square-root error tends to zero in \(\ell^2\).
A second slot of square norm one controls each telescoping term in the edge error.
Finite windows stay in the cyclic subgroup.
For an unrestricted connected sum pinned at the identity, the old edge supports force every label into that subgroup.
For each non-loop error edge a spanning tree containing it bounds the corresponding telescoping term by the edge error's \(\ell^1\) norm.
A loop error costs at most its supremum.
This preserves the limit in E4 (4) for each fixed test along one sequence per model, without a uniform admissibility cutoff.

### Inputs and limits

I checked the cited A-series inputs at `7df3d200ba2ce02314453b23007da00848c63132`.
For the normal form I used the recorded source inspection of DW13, arXiv:1307.8297v3, pp. 22–25, for vertex injections and reduced amalgam words.
I found no missing source input in the extension.
For E3 I checked the [prime family](../../claims/Yin_C_A2179_v1.md#statement), [wreath profile](../../claims/Yin_C_A2170_v2.md#statement), [dyadic unitary](../../claims/Yin_C_A1693_v1.md#statement), [free-column inequalities](../../claims/Yin_C_A1699_v1.md#statement) and [cyclic count](../../claims/Yin_C_A2274_v1.md#passing-to-two-letters) at their uses.
I did not re-audit the original literature or all antecedent proofs.
This finding covers E5 only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E5 v1 statement](../../claims/Yin_C_E0005_v1.md#statement) | All markings, finite relations, support generation at every scale, the enlarged family and both comparisons. |
| [Finding](#finding) | [E5 v1 argument](../../claims/Yin_C_E0005_v1.md#argument) | Entire proof, including both edge maps, continuity, column identities, estimates and the perturbed integer limit. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) | Target class, fixed presentation, torsion-freeness, trivial images and a quotient containing a free pair. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | DW13 normal form at the two injective edge maps. |
| [Finding](#finding) | [E2 v1](../../claims/Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Caps, single-field estimates including deletions, and passage to arbitrary mixed products and rectangles. |
| [Finding](#finding) | [E3 v1](../../claims/Yin_C_E0003_v1.md#decision-reviewed-wreath-limit) | Marked template, torsion, spectral hypotheses, nonvanishing, all-scale convergence and excluded endpoints. |
| [Finding](#finding) | [E4 v1](../../claims/Yin_C_E0004_v1.md#decision-reviewed-fixed-filters) | Simultaneous choices, stronger atom bound, graph counts, fixed filters and convergence of the scalar comparison rows. |
| [Finding](#finding) | [E1 v2](../../claims/Yin_C_E0001_v2.md#counting-terms-with-a-remainder-outside-the-tree) | Permutation contraction and spanning tree estimates used in the two counts of E4. |
