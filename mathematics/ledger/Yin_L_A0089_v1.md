---
author: Yin
---

# The shear hypothesis is unavailable in the positive-characteristic Gardam model

## Bounded question and status

The newly prepared [MD26b source unit](../audits/literature/MD26b/Yin_U001.md#shear-rank) identifies Proposition B.1 as a genuine canonical-regular-rank mechanism.
It requires actual group elements with an infinite-order central commutator.
The present short applicability argument checks that requirement against the existing faithful Gardam model before any search for shear words.
This applicability comparison was developed for Yin on 2 December 2026.
The complete fixed comparison was independently checked in [R314](../audits/reviews/Yin_R_A0314_v1.md#whole-finding).

## Finite-dimensional positive-characteristic lemma

Let \(d\ge1\), let \(k\) be a field of characteristic \(p>0\), and let \(A,B,S\in\mathrm{GL}_d(k)\) satisfy
\[
                  SA=AS,\qquad SB=BS,\qquad ABA^{-1}=SB.
\]
Then \(S\) has finite order.
More explicitly, with \(m=\operatorname{lcm}(1,\ldots,d)\) and any \(r\ge0\) such that \(p^r\ge d\), one has
\[
                              S^{mp^r}=I.
\]

Pass to an algebraic closure and decompose \(k^d\) after scalar extension into the generalized eigenspaces \(V_\lambda\) of \(S\).
Both \(A\) and \(B\) preserve each \(V_\lambda\), because they commute with \(S\).
If \(d_\lambda=\dim V_\lambda\), taking determinants of the last relation on that space gives
\[
 \det(B|_{V_\lambda})
   =\det(S|_{V_\lambda})\det(B|_{V_\lambda})
   =\lambda^{d_\lambda}\det(B|_{V_\lambda}).
\]
Invertibility of \(B\) gives \(\lambda^{d_\lambda}=1\), and \(d_\lambda\le d\) divides \(m\).
Thus \(S^m\) has every eigenvalue equal to one, so \(S^m=I+N\) with \(N^d=0\).
In characteristic \(p\), \((I+N)^{p^r}=I+N^{p^r}=I\), proving the claim.

Consequently, if a group \(G\) has a faithful finite-dimensional representation over a field of positive characteristic, any elements satisfying
\[
 [s,\gamma]=[s,e]=1,\qquad \gamma e\gamma^{-1}=se
\]
have \(s\) of finite order.
If \(G\) is torsion-free, this forces \(s=1\).
The statement does not concern arbitrary torsion-free groups or arbitrary faithful infinite-dimensional representations.
For example, the integral Heisenberg group has the same relations with an infinite-order central commutator; its usual unipotent matrix representation is in characteristic zero, where the final unipotent-power step fails.

## The actual C108 entrance

The selected [C108 v1 decision](../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) supplies a faithful homomorphism of the entire Gardam group
\[
                     \Gamma\hookrightarrow D^\times/K^\times,
 \qquad K=\mathbb F_2(s),\qquad \dim_K D=9,
 \qquad Z(D)=K.
\]
This is the projective representation of its Statement, not only the normalized lift of the type kernel.
The source's division-ring and center calculation and its normal-word faithfulness argument were reread for this use.
The separate congruence-quotient construction is not needed here.

Conjugation on the nine-dimensional \(K\)-vector space \(D\) defines
\[
 D^\times/K^\times\longrightarrow\mathrm{GL}_K(D),
              \qquad [u]\longmapsto(x\mapsto uxu^{-1}).
\]
It is well defined, and its kernel is trivial because an element commuting with every \(x\in D\) belongs to \(Z(D)^\times=K^\times\).
Composing with C108 therefore embeds the entire \(\Gamma\) faithfully in \(\mathrm{GL}_9(\mathbb F_2(s))\).
No assertion of linear injectivity of its complex group algebra into that matrix algebra is made or needed.

## Consequence for Proposition B.1 and A0002

For each block of Proposition B.1, even one diagonal entry requires
\[
 [s_i,\gamma_i]=[s_i,e_{i,uu}]=1,\qquad
 \gamma_i e_{i,uu}\gamma_i^{-1}=s_i e_{i,uu},
 \qquad\operatorname{ord}(s_i)=\infty.
\]
The preceding faithful representation and lemma rule this out inside the actual Gardam group.
Thus a search for this Proposition's shear tuple in that group cannot succeed.
This does not invalidate the Proposition or exclude its use in other torsion-free groups.
It also does not exclude other canonical-trace mechanisms for the Gardam group, or impose a restriction on arbitrary finite supports beyond the stated shear pattern.

The distinction changes the immediate allocation.
The source's full-rank theorem adds real group-basis information, but does not directly extend the completed Gardam Laurent theorem through a new family of shear words.
Its potential A0002 use is instead a verified structural test on an actual characteristic-transfer construction whose group does admit the required shears, with factor dimensions and collected supports controlled after any coefficient-field amplification.
The first missing bridge remains such an actual tuple and factorization; neither a general square-zero witness nor an arbitrary zero-product pair is shown to yield it.
The source's nonembedding examples are separately declared domains over every field, so their failure of division embeddings is not itself a complex zero-divisor candidate.
