---
author: Yin
---

# Independent review of finite orbits for affine actions with finitely many changed sites

## Finding

At 2026-12-14T01:33 UTC I independently reviewed for Yin the entire [C536 candidate](../../claims/Yin_C_A0536_v1.md#decision-initial) of 2026-12-14T01:30 UTC, unfiltered Git blob `0b46efadbceed21035f94f2b33a6d0f2364669fc`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator, hash and review scope without development dialogue, defenses or prior findings.
I formed my conclusions from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and Cornulier's original text before consulting [R474](Yin_R_A0474_v1.md#finding) and [R475](Yin_R_A0475_v1.md#finding).
I checked the relevant arguments in C531 and C532 directly.

**Verdict.** I found no mathematical gap in parts 1–3, including the index estimate (2) and the two applications to marked limits.
The finite orbit assertion holds for every action in the stated class under FW.
The equivalence allows the choice of site groups, actions and cocycle to vary.
It gives an obstruction to these cocycle constructions independently of strong Atiyah and leaves arbitrary rational corner representations and the determinant questions in A0006 open.

### The two estimates for commensurated sets

For a finite list in the kernel construction of C531, only finitely many membership coordinates vary, so tensor products of the two unit vectors give the required positive Gram matrix.
The maximum generator displacement tends to zero as \(t\downarrow0\).
In the orthogonal complement of the invariant vectors the Kazhdan inequality of C493 bounds the norm of the component of \(\xi_1\) by this maximum divided by \(\kappa\).
For one sufficiently small \(t>0\), twice this bound is less than one, so \(2-2\exp(-t|gM\triangle M|)<1\) for every \(g\).
Thus the associated affine orbit in real \(\ell^2(Y)\) is bounded.
The midpoint identity makes every sequence minimizing the enclosing radius Cauchy and gives a unique center \(v\), fixed by the affine action.
Removing the invariant component of \(v\) preserves the invariance of \(\mathbf1_M+v\) and gives
\[
 \kappa^2\|v\|_2^2\le\max_{s\in S}\|s v-v\|_2^2
                    =\max_{s\in S}|sM\triangle M|.
\]
Each mismatch at the strict threshold \(1/2\) costs at least \(1/4\) in the squared norm, giving (3).

For \(M^*=(G/G_0)\times M\) the induced action satisfies
\[
 |sM^*\triangle M^*|
 =\sum_{x\in G/G_0}|(s_{sx}^{-1}s s_x)M\triangle M|.
\]
The summands belong to disjoint target fibers, and the two shortest representatives have lengths at most \(q-1\).
The element acting on each copy therefore lies in \(G_0\) and has length at most \(2q-1\).
Restriction of an invariant correction to the root fiber is \(G_0\)-invariant and can only decrease the error.
Applying (3) gives (4), while FW alone gives a finite correction.

### The embedding and its image

Adjoining inverse translates of the supports of the images of every element at the exceptional sites gives a finite admissible block by inclusion and equality of finite orders as in C532.
On the complement \(A_s\) acts by the indicated site isomorphisms, so it increases support size by at most \(r\) on any configuration.
The composition rule for \(\pi\) gives the action on embeddings with the inverse on the right.
The original section loses and gains at most one point per exceptional site, so (3) bounds the number of altered fibers by \(m\).
Fiber cardinalities of the corrected set are constant along each orbit.
An orbit meeting the unchanged sites thus has singletons throughout.
For a changed site on such an orbit, a shortest path to an unchanged site visits at most \(m\) changed sites.
Reversing the path in (5) transports the entire original site group onto the corrected image since the site maps are onto.
Each of at most \(mD\) image elements therefore occupies at most \(1+mr\) sites, giving \(|F|\le a\).
Without uniform bounds, finiteness of the individual site groups still makes \(F\) finite.

The argument requires no invariance of \(F\) itself.
By (5) the sites involved in a noncommuting pair of distinct images form an invariant subset of \(F\), since every site outside \(F\) retains its own factor disjoint from all other images.
After removing these sites the remaining factors commute pairwise across sites, which suffices to define their product homomorphism even for nonabelian lamps.
Every kernel element vanishes outside \(F\) by projection onto each unchanged exterior coordinate.
Equivariance and transport of supports by \(P\) make the union of the kernel supports invariant.
Deleting that union kills the kernel while retaining all exterior factors.
Consequently \(B_{I\setminus F}\le U\) and \([B:U]\le\prod_{i\in F}|H_i|\).

### The affine orbit

The action on left cosets uses \(A_gU=U\) and requires no normality.
Its stabilizer at \(U\) consists of the \(g\) with \(c(g)\in U\), so the inverse of \(\Phi\) carries the cocycle law there to the law for \(P\).
Adding a letter on the left costs at most \(h+r\) sites for \(c\), and \(\Phi^{-1}\) changes only the coordinates in \(F\), giving (6).
In the action on site entries the left multiplier is at the target site, so composition multiplies the labels in the cocycle order.
The identity section acquires exactly two mismatches per nonidentity entry.
Equations (4) and (6) bound its correction by
\[
 8q\kappa^{-2}\big(a+(2q-1)(h+r)\big)\le l
\]
since \(1\le q\le b\).
Each nonsingleton or empty fiber costs at least one mismatch.
The remaining unique entries yield a finitely supported configuration fixed off this finite invariant set.
Filling its exceptional fibers arbitrarily bounds the \(G_0\)-orbit by the product of their orders.
The injective map \(\Phi\) intertwines the affine actions there, and \(q\) coset representatives cover the full orbit by translates, giving \(bD^l\) under (1).
For \(h=r=0\) the identity is already fixed and (2) gives one.

Any nontrivial torsion in a stabilizer would have a power of prime order in that stabilizer.
Conversely the kernel of the permutation action on the cosets of a torsion-free finite-index subgroup lies in that subgroup, so left translation on the finite image detects all nontrivial torsion.

### Marked limits

Let \(J\) be the union of site orbits meeting the marked blocks and translation supports.
The subgroup \(B_J\) is invariant under both actions, including inverses, and contains every cocycle value.
Any fixed point on this restricted direct sum is a fixed point in the original one.
There are countably many names and finitely many choices per table entry, including each whole exceptional block map because \(|B_{Z_s}|\le D^r\).
Eventual equality respects word translation, tables and labels, even when different lists name the same site.
For a fixed word and finitely many input sites, each step uses only the translates of the current sites, the finite blocks and the translation supports.
Hence evaluation and equality of the resulting configurations stabilize on the diagonal subsequence.
This transfers inverse identities, the cocycle law and every limit relator, including its action on the names of trivial factors.
For a word of length \(n\), only the union of the \(n\) inverse translates of the successive exceptional sets can have changed columns.
Thus the limit satisfies the finite-change hypothesis for every element.
If \(w\) represents an element of prime order \(p\), both \(w^p=1\) and \(w\ne1\) hold eventually.
A fixed configuration would transfer with these two conditions and contradict the chosen actions.
Empty lists give the same argument with only the identity configuration.

For C531 the ordered cycle equations on a torsion element need be solved only on finitely many finite cycles meeting its support, so a product fixed point would yield one in the direct sum.
Pure permutations preserve the bounded subgroup generated by all marked labels on each orbit, including inverse labels.
For C532 part 2 a fixed point \(x\) gives \(c(g)=xA_g(x)^{-1}\), hence the forbidden abelianized coboundary.
Site isomorphisms propagate the order bounds on the marked site groups throughout each retained orbit.
The inverse generator uses \(s Z_s\) and at most \(h+r\) translation sites.
Neither comparison assumes FW on the approximants or asserts that the stronger abelianized test follows from freeness on torsion.

### Source coverage

I checked Cornulier, arXiv:1302.5982v2, Definition 1.A.1 on pp. 1–2 and Section 4.F on pp. 27–28.
The candidate's link opens at Corollary 4.F.3 on p. 28.
The induction itself is [Proposition 4.F.2 on p. 27](../../literature/pdf/Cor16--arxiv-v2.pdf#page=27).
In its proof the error set in the inclusion for \(gfM=f'h_fM\) needs the translate \(f'(M\triangle h_fM)\), since it lies in the fiber of \(f'\).
The fiber identity above verifies the discrete case directly and accounts for the quantitative estimate in C536.
I found no unresolved source dependency in this scope and did not assess novelty or review the separate rational corner constructions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0536_v1.md#decision-initial) | Open proposal of 2026-12-14T01:30 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0536_v1.md#statement) | All three parts, the quantifiers on site groups, the index bound and both bounded families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0536_v1.md#argument) | Whole proof including (3)–(6), all discarded invariant subsets, the finite orbit and marked limits. |
| [Finding](#finding) | [C531](../../claims/Yin_C_A0531_v1.md#property-fw-and-torsion) | Positive kernel, invariant function and action on the identity section. |
| [Finding](#finding) | [C531 test](../../claims/Yin_C_A0531_v1.md#statement) | Ordered cycles, full product and finite support, and orbitwise bounds on marked labels. |
| [Finding](#finding) | [C532](../../claims/Yin_C_A0532_v1.md#statement) | Automorphisms, part 2 exclusion of (3) and precise marking bounds. |
| [Finding](#finding) | [Admissibility](../../claims/Yin_C_A0532_v1.md#correcting-the-action-by-a-finite-sum) | Finite block existence and image equality. |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#statement) | Maximum displacement convention on representations without invariant vectors. |
| [Finding](#finding) | [Cor16](../../literature/pdf/Cor16--arxiv-v2.pdf#page=2) | Definition 1.A.1 for discrete groups and commensurated subsets. |
| [Finding](#finding) | [Induction](../../literature/pdf/Cor16--arxiv-v2.pdf#page=27) | Section 4.F, Proposition 4.F.2, discrete finite-index induction and root restriction. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
