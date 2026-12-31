---
author: Yin
---

# Independent review of intersections of finite coset covers

## Finding

At 2026-12-31T21:45 UTC an isolated agent who had taken no part in developing the proof independently checked the full statement and argument of C2822 v1 for Yin.
The agent received the fixed mathematical text, the inputs identified below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior findings or development discussions.
All three assertions follow under the stated hypotheses.
This review covers the algebraic claim alone and gives no determinant bound or Task completion finding.

**Restriction and expansion.**
By [C1432 (2)](../../claims/Yin_C_A1432_v1.md#multiplication-in-the-locally-indicable-case) with the second subgroup trivial, distinct \(H\)-right cosets give independent left \(D_H\)-spaces.
The first subgroup trivial gives the corresponding independence on the other side.
In [C1435 (4)](../../claims/Yin_C_A1435_v1.md#intersecting-the-spans-with-a-smaller-division-ring) the tensor comparison over \(D_{H\cap P}\) uses a left basis of \(D_P\) for the right cover and a right basis for the left cover.
Two representatives in \(P\) satisfy \(Ha=Hb\) exactly when \(ab^{-1}\in H\cap P\), and \(aH=bH\) exactly when \(a^{-1}b\in H\cap P\).
Hence restricting the full span and deleting the excluded cosets gives precisely the required restricted presentation, even when the restricted cover is empty.

The descent uses a finitely generated \(P\), so Hughes freeness gives independence of the powers of a degree-one lift over \(D_N\) in [C1431 (1)](../../claims/Yin_C_A1431_v1.md#statement).
Even for a larger \(P\), a putative dependence uses only finitely many labels from \(N\) in expressions for its coefficients, and these labels together with the lift generate a finitely generated subgroup to which the same test applies.
For \(B\le P\) with nonzero degree image, the lift of its positive generator normalizes \(D_{B\cap N}\).
The skew Laurent ring on this lift contains \(R_B\), has independent degrees and generates \(D_B\) by fractions.
Its series expansion agrees with the ambient one by uniqueness of the inverse.
When \(B\le N\) all terms have degree zero.
Thus each homogeneous term retains each restricted cover separately, which gives (3) for the full intersection without choosing a finite subfamily.

**Reconstruction.**
The [left denominator argument of C1430](../../claims/Yin_C_A1430_v1.md#detecting-a-nonzero-class-with-finite-denominators) gives \(fy=b\).
For \(h\) larger than every degree of \(b\) and at least \(c\), the projected equation has coefficients \(w^{-h}f_iw^h\in E\) on the left.
The invertible coefficient at \(a\) solves for shift \(h-a\), with all other shifts nonnegative and strictly smaller.
This includes a monomial denominator, when the large shifts vanish.
The identity \(t^{-m}y=(t^{-m}w^{md})w^{-md}y\) has its first factor in \(E\), so projection preserves the finite left \(E\)-span bound.

Finitely many degree coordinates separate this span because each new detecting coordinate strictly decreases the kernel dimension.
The restriction of this injection to the left \(E_0\)-span of the tails is \(E_0\)-linear.
In each selected degree its image lies in a left \(E_0\)-space of dimension at most the number of representatives, since \(t^{-m}Y=Y\) and each representative allows at most one exponent.
This proves finite dimensionality over \(E_0\) even if \(E\) has infinite dimension over \(E_0\).
The resulting left relation gives a nonzero \(p\in D_K\) by distinct degrees, and \(py\) is a finite sum of negative terms in \(Y\) by the Laurent lower bound.
Left multiplication by \(p^{-1}\) preserves \(Y\).
For \(\chi(K)=0\) the representatives already bound the set of possible degrees.
In the opposite ring inversion of labels takes \(aK\) to \(Ka^{-1}\), and \((-\chi)(g^{-1})=\chi(g)\) preserves the lower bound and every projected degree.

**Descent and consequences.**
Right translation sends \(aH\) to \((ag)(g^{-1}Hg)\) and \(Ha\) to \(Hag\).
Conjugation of the corresponding division rings and the inverse translation give equality of the translated sets \(S\).
The [tree and restriction rules of C1431](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) preserve the tree sum under this normalization and restriction to \(P\).
The trivial group case follows from coset independence and the presence of at least two nonzero summands.
Otherwise the [homogeneous term bound](../../claims/Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) gives a strict decrease whenever a summand disappears or a surviving expression has a formal label of another degree.
Equality would put every generating label in one degree, necessarily zero because one label is the identity, contradicting surjectivity.
The smaller relations still use \(S\) in the original group, so (3) puts their required common labels inside the proposed cover intersected with \(P\).
Minimality and reconstruction therefore apply in that order.

Taking \(x,-x\) gives the cover criterion, including the empty cover test for zero.
Independence of cosets and of the group components within each coset prevents loss of any ordinary support label.
Membership in all the spaces implies containment of \(S(x)\) in every label set, so one application of the criterion suffices whenever their intersection has the prescribed finite cover.
The reverse inclusion uses \(K\le H_i\) for each \(i\).
This also gives the arbitrary subgroup intersection formula, with \(D_L=D\) for the empty family.
Each nonempty pairwise coset intersection has a common representative and subgroup \(H\cap J\), giving the finite direct sum in (2) and its left counterpart.

The cited local inputs supply the required statements and conventions.
I checked their indicated uses and the specified arguments for restriction, complexity and denominators, taking C1432 (2) as given.
This finding does not extend to an independent audit of those earlier claims or their external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2822_v1.md#statement) | All hypotheses and assertions 1–3, including arbitrary intersections and both coset conventions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2822_v1.md#argument) | Entire proof, including restriction, homogeneous expansions, reconstruction over the smaller division ring, descent and all consequences. |
