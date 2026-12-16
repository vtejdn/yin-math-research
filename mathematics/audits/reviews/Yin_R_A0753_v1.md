---
author: Yin
---

# Independent review of affine actions and two-color descent at equality

## Finding

At 2026-12-16T16:00 UTC I completed an independent mathematical review for Yin of [C801 v1](../../claims/Yin_C_A0801_v1.md#decision-initial), Git blob `441184c05bad8cb9a3378d0c169c8a9431d0842b`.
I was a separate reviewing agent with no role in developing the proof.
I received the fixed candidate and the scope of the assignment without development discussions or defenses.
I examined the statement, proof and necessary project arguments and sent my first findings before consulting assessments or earlier reviews.
I then checked the selected inputs and source passages and compared the rank transfer with the relevant part of [R398](Yin_R_A0398_v1.md#elementary-actions).

The proof establishes all three assertions and the direct two-color criterion at their stated scopes.
Neither descent alone rules out a minimal rectangle in the [amenable zero-divisor problem](../../tasks/Yin_T_A0002_v2.md#contract).
In particular a smaller factor can have an annihilator outside the opposite support.

### The cocycle and the two spans

In [C795](../../claims/Yin_C_A0795_v1.md#two-lists-of-differences) the normalized spectral lists have a common Gram limit for all translates, since the subgroup is countable and each weight is positive.
The norm of \(\mathcal L^*\) applied to each normalized list pair is at most \(\sqrt s\) before the common rescaling.
At equality the variance inequalities force \(w=0\), and the [pair equations](../../claims/Yin_C_A0795_v1.md#when-every-product-occurs-twice) give \(u=v=1/2\), the swaps and a common positive squared length \(S/2\).
Realification and a common rescaling thus preserve all four zero sums.
For every word, the rescaled coboundary is a fixed sum of translates of \(X_i^s-X_1^s\) and \(D_1^s-D_j^s\), with inverses handled by the cocycle identity.
Two words for the same element give exactly the same vector before taking the limit.
Consequently the limit gives a well-defined cocycle without requiring convergence of the rescaled middle vectors.
The identity \(b(b_j)=Y_j-V_jD_1\) gives the product formula.
A fixed point \(z\) would realize the unit lists as \(\mathcal L(X_1+z,z,z-D_1)\), although the lists are orthogonal to the range of \(\mathcal L\).

Surjectivity onto \(W_X\) for one row gives equality of the two finite dimensions, hence surjectivity for every row.
The identity row identifies the spans.
The [two coset decompositions in C103](../../claims/Yin_C_A0103_v1.md#the-symmetric-supporting-subgroup) apply by minimality, so each side generates \(H\).
Invariance under all \(U_i\) therefore gives invariance under \(H\), and the differences generating the cocycle lie in the common span.
For the reversed table the four lists in order \(X',D',P',Y'\) are \(D,X,Y,P\) with cocycle \(-b\), verifying the column assertions.

### The stabilizer and the permutation action

The homogeneous matrices give a finitely generated linear group over \(\mathbb R\), viewed as discrete.
An invariant mean descends to this image, excluding a free subgroup of rank two by subgroup amenability and the two disjoint pairs of initial-letter sets, each of total mass one.
The linear group theorem therefore gives virtual solvability, and the normal core gives an elementary amenable quotient of \(H\).
All finite-subgroup preimages are amenable, including those that might be infinitely generated.
If the complex group algebra of each preimage were a domain, [C1 v2](../../claims/Yin_C_A0001_v2.md#passage-beyond-finite-generation) would give integral matrix ranks on each.
Taking the kernel of the affine action as the normal subgroup in [C456 (3)](../../claims/Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) then gives integral ranks on \(H\), whereas \(0<\dim_H\ker\alpha<1\) follows from \(\beta\ne0\), \(\alpha\ne0\) and faithful trace.
The exceptional preimage fixes a finite-orbit barycenter for the corresponding finite subgroup.
Its nonzero zero product persists in the stabilizer, whose index is infinite since any finite \(H\)-orbit would have a fixed barycenter.

With equal side lengths a full row has precisely one repeated neighbor.
Its vector equals the omitted row vector by the two zero sums \((R_AX)_i=0\) and \(\sum_h X_h=0\).
Thus one multiset bijection suffices for equal cardinalities of the distinct value sets, making every row map a bijection of those sets.
The identity row identifies them, and the action on the spanning set is faithful for the linear image.
The affine image is infinite with abelian translation kernel of finite index.
On each matched pair, orbit indicators on the two lists exchange values, so after separate normalization they define a real grading.
The [finite grading of C103](../../claims/Yin_C_A0103_v1.md#the-normalized-coefficient-algebra-and-a-finite-basis) forces both indicators to be constant.
As both lists exhaust the same set, it is a single orbit.

### The two-color criterion

Condition (4) makes \(p_i=y_j\) invariant under matching, and when this equality holds the row color is unchanged.
Pair cancellation gives (5), and a constant \(p\) would yield a proper nonzero column restriction annihilated by \(\alpha\).
All four single-color factors are therefore nonzero.
If both sides contain a unit, equal unit colors force the other column factor to be a unit as well, since a nonunit has a nonzero right annihilator by C1 v2.
For opposite unit colors the multiplication order gives \(A_{s,-}=-A_{s,+}B_+B_-^{-1}\).
Left cancellation by \(A_+\) in the affiliated algebra gives \((1-B_+B_-^{-1})\beta=0\).
Each row-color restriction would then annihilate \(\beta\) in the embedded group ring, contradicting minimality.
Hence one side consists of two nonunits, and finite-support extraction for them and their adjoints gives annihilators on both sides.
This argument uses neither equal cardinalities nor the spectral hypothesis once the coloring is given.
In the permutation case \(U_i\) preserves equality of parts in both directions, giving (4), and the smaller support is at most \(m/2\).

### Source scope

I checked the original statements and their applicability and accepted the established inputs without a new audit of their proofs.
[Breuillard and Gelander, arXiv:math/0611829v1, Theorem 1.1, pp. 1–2](../../literature/pdf/BG08--arxiv-v1.pdf#page=1) applies to a symmetric generating set containing the identity.
In the 2007 draft of [BHV08, Corollaries G.3.4–5, p. 457](../../literature/pdf/BHV08--draft-2007.pdf#page=463), all required subgroups are closed in the discrete topology.
[Proposition G.2.2(i) and Example G.2.4(ii), pp. 451–452](../../literature/pdf/BHV08--draft-2007.pdf#page=457) also identify the quotient and free-group facts proved locally.
I checked the spectral inputs in [BHV08, Theorem G.5.1, p. 466](../../literature/pdf/BHV08--draft-2007.pdf#page=472) and [AP18, §2.2, pp. 31–32](../../literature/pdf/AP18.pdf#page=37).
For C1 v2 I checked the [finite window estimate](../../claims/Yin_C_A0001_v1.md#matrix-boundary-estimate), [affiliated invertibility and rank calculus](../literature/MSY23/Yin_U004.md#msy23-u004) and [column descent](../../claims/Yin_C_A0001_v2.md#finite-column-descent).
For C456 I reused R398 on the unchanged induction and checked the denominator-one comparison in [LS07, arXiv v5, pp. 6–8](../../literature/pdf/LS07--arxiv-v5.pdf#page=6).
The actual transfer uses C456 (3), so it needs no separate assumption on the division closure.
I found no unresolved mathematical or source input for these deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0801_v1.md#statement) | All three conclusions with their separate hypotheses, the reversed cases and the direct coloring assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0801_v1.md#argument) | Entire proof from the Gram limit through the stabilizer, permutation and two-color arguments, including (1)–(5). |
| [Finding](#finding) | [C795](../../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | Translated lists, equality conditions, swap identities and zero sums. |
| [Finding](#finding) | [C103](../../claims/Yin_C_A0103_v1.md#decision-minimal-support-degree) | Generation on both sides and finiteness of the normalized grading for a minimal complex rectangle. |
| [Finding](#finding) | [BG08](../../literature/pdf/BG08--arxiv-v1.pdf#page=1) | Theorem 1.1 for the finitely generated linear image in homogeneous coordinates. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=463) | Corollary G.3.4 on closed subgroups applied to discrete groups. |
| [Finding](#finding) | [C1 v2](../../claims/Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Domain criterion, amenable subgroup passage and finite annihilators of nonzero nonunits and their adjoints. |
| [Finding](#finding) | [C456](../../claims/Yin_C_A0456_v1.md#decision-reviewed-elementary-actions) | Formula (3) at denominator one for the elementary amenable affine image. |
