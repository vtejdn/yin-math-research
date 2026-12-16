---
author: Yin
---

# Strict scaling for neighboring maps and subgroup induction

This working comparison concerns the scope of the strict scaling argument when the action at the other vertex has stabilizers.
For the established induction theorem use [C666](../claims/Yin_C_A0666_v1.md#statement).

On 15 December 2026 UTC the delegated researcher for Yin proved a strict inequality for the scaled incidence matrices in the free subgroup case of [C666 (30)](../claims/Yin_C_A0666_v1.md#extension-of-a-module-embedded-over-the-subgroup).
I am testing its scope for the [comparison of induced modules](../strategies/Yin_S_A0002.md#comparing-supports-after-localization) in [A0005](../tasks/Yin_T_A0005_v1.md#contract) when the second tree admits nontrivial point stabilizers.
Use \(K,T,P,D\) from [C666](../claims/Yin_C_A0666_v1.md#statement), and \(P_L=\mathbb CL\) for a nontrivial finitely generated subgroup \(L\) acting freely on this tree.
Let \(N\) be a finitely presented left \(P_L\)-module embedded in a \(D_L\)-module.
The case with nontrivial point stabilizers would require a replacement for the next argument.
Compare the [neighboring map criterion](Yin_D_A0088.md#strict-expansion-and-finite-presentations) on locally finite trees.
The numbers (24)–(26), (28) and (30) are from C666 and (23), (27) and (29) from the [scalar diagram comparison](../claims/Yin_C_A0667_v1.md#statement).
Here (31) denotes a different inequality.

### An alternative for a freely acting subgroup

Here we record a strict version of the scaling used in (29), giving a second proof of (30) when \(H=L\) is as in (23) and \(P(H)=P_L\).

Take the [strict presentation of C435](../claims/Yin_C_A0435_v1.md#finding-strict-presentations) on the locally finite axis hull of \(L\), again using the left-module version.
Its edge maps are injective, and the sum of the dimensions of the neighboring images of any nonzero collection of edge subspaces is at least \(1+\varepsilon\) times the sum of their dimensions for some \(\varepsilon>0\).
These sums are on the finite orbit diagram under \(L\).
Let \(n,m\) be the total edge and vertex dimensions.
For \(n=0\) the module is free and (30) follows from \(P\subseteq D\).
Suppose \(n>0\), and choose positive integers \(a>b\) with \(a/b<1+\varepsilon\), so \(bm>an\).
We claim that changes of bases and a common nonzero scalar factor on the row incidence matrices give
\[
  \sum_{x\sim y} C_{xy}C_{xy}^*=I_{V_y},
             \qquad
  \sum_{y\sim x} C_{xy}^* C_{xy}\le (b/a) I_{W_x^{\rm sc}} .         \tag{31}
\]

Work first with the column convention.
Use one matrix supported on the two indicated blocks for each occurrence of an incidence.
Take \(a\) copies of the input and \(b\) copies of the output, including each such matrix separately from each input copy to each output copy.
Add an input space of dimension \(bm-an\), with all the individual matrix units from this extra space to the whole output included separately.
This gives a square family of size \(bm\ge2\).
Every subspace with nonzero projection to the extra space has full span of images.
For a nonzero subspace with zero such projection, take the projections to the original input blocks on all copies and sum them over copies within each block.
If the sum of these resulting block dimensions is \(k\), the original subspace has dimension at most \(ak\).
Its image span has dimension at least \(b(1+\varepsilon)k>ak\) by strict expansion and the separate matrices.
The full input spans the whole output.

The corresponding positive map is indecomposable by the same range test as in C655.
Apply [Gurvits, Theorem 4.7 with the checked normalization](../audits/literature/Gur04/Yin_U003.md#exact-statement).
Its unique determinant-one positive minimizer is block diagonal, with equal blocks for corresponding copies.
Indeed the positive map is unchanged by independent scalar phases on the input blocks and by permutation of the input copies.
The positive image of the minimizer is block diagonal with equal blocks on corresponding output copies by the separate incidence maps and matrix units.
The doubly stochastic scaling thus uses the same changes of bases on the original blocks throughout the copies.
On the original input blocks each sum in the adjoint identity repeats \(b\) times.
On the output blocks each original sum in the other identity repeats \(a\) times, with the additional contribution from the extra space positive.
Transposing back to rows and multiplying the original matrices by \(\sqrt b\) gives (31).
The common factor is absorbed by the change of bases at the black spaces.

Set \(M:=P\otimes_{P_L}N\).
Use (27) for the scaled strict presentation.
Its incidences are injective by the same coset argument, without an omission requirement.
The differential in (24) extends to an injection over \(D\) by first extending the original presentation over \(D_L\), where it is injective by C435.
Thus \(\operatorname{Tor}_1^P(D,M)=0\).
The kernel \(Z\) of \(M\to D\otimes_P M\) belongs to \(\mathcal E_P\).
Indeed its tensor and first Tor vanish by the unit argument using heredity and stable flatness of \(P\to D\), and it is finitely presented by the hereditary finiteness observation of C640.

Embed the minimal diagram of \(Z\) into this diagram by (28).
For the projections \(p_e,q_v\) onto its spaces, (31) replaces the first identity in (29) by the upper bound \((b/a) I_{W_v}\), while the second identity is unchanged.
As \(\iota_{e,v}(p_e) C_{e,v}(1-q_v)=0\), the trace comparison now gives
\[
 \begin{aligned}
       \sum_e\tau_e(p_e)
          &=\sum_{(e,v)}\|\iota_{e,v}(p_e)C_{e,v}q_v\|_2^2\\
          &\le\sum_{(e,v)}\|C_{e,v}q_v\|_2^2
          \le(b/a)\sum_v\tau_v(q_v).
 \end{aligned}
\]
The outside dimension sums are equal before the factor \(b/a\), by (26) for \(Z\).
They must vanish, proving \(Z=0\) and (30).
Pass to right modules by the group anti-involution of [C655](../claims/Yin_C_A0655_v1.md#scaling-a-simple-presentation), which preserves every stabilizer closure and hence \(P\).
