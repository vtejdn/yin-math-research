---
author: Yin
---

# Compatible HNN extensions in a three-adic analytic ambient group

This version addresses one associated edge map implemented inside the ambient analytic group.
The [compatible-amalgam theorem](Yin_C_A0377_v2.md#decision-reviewed-compatible-amalgams) remains separately accepted; it is not a premise of this proof.
The [independent whole review](../audits/reviews/Yin_R_A0304_v3.md#compatible-hnn-finding) supports the new HNN embedding and its exact dependency interfaces.

## Statement

Let \(P\) be a torsion-free compact three-adic analytic pro-three group, and let \(A\le P\) be a finitely generated abstract subgroup.
Let \(H_0,H_1\le A\), and assume
\[
 A\cap\overline{H_i}^{\,P}=H_i\quad(i=0,1).                     \tag{H1}
\]
Suppose a specified element \(p\in P\) satisfies \(p^{-1}H_0p=H_1\), and set \(\theta(h)=p^{-1}hp\).
Form
\[
 \Gamma=\langle A,t\mid t^{-1}ht=\theta(h),\ h\in H_0\rangle.   \tag{H2}
\]
Then \(\Gamma\) is torsion-free and has complex strong Atiyah: for every \(m,n\ge1\) and \(M\in M_{m,n}(\mathbb C\Gamma)\), acting by left convolution,
\[
 (\operatorname{Tr}_n\otimes\tau_\Gamma)(p_{\ker M})
                 \in\{0,1,\ldots,n\},\qquad \operatorname{Tr}_n(I_n)=n.
\]

More precisely, there is an injective homomorphism of \(\Gamma\) into the covered double \(W*_L W\) constructed below.
Restriction of that double's image sequence gives homomorphisms from \(\Gamma\) into torsion-free compact three-adic analytic pro-three groups, detecting every nonidentity element at every sufficiently large level.
Their discrete image groups have complex strong Atiyah and are sofic.
For every fixed finite complex matrix over \(\Gamma\), the regular ranks of its images are eventually equal to its integer regular rank.

Neither associated subgroup needs to be finitely generated.
Both relative-closedness assumptions and the specified ambient implementation of the entire edge isomorphism are hypotheses.
This is not a claim for arbitrary HNN extensions or finite graphs of groups.

## Argument

### Matching both possible Britton pinches

Put
\[
 V=\langle A,p\rangle\le P,\qquad C=\overline{H_0}^{\,P},
 \qquad K=V\cap C.
\]
Then \(V\) is finitely generated.
The inclusions \(H_0\le K\subset C\), with \(C\) closed, give \(C\subseteq\overline K^{\,P}\subseteq C\).
Hence \(\overline K^{\,P}=C\) and \(V\cap\overline K^{\,P}=K\).
The crucial intersections are
\[
                   A\cap K=H_0,\qquad
                   A\cap p^{-1}Kp=H_1.                         \tag{H3}
\]
The second follows because \(p\in V\) and conjugation by \(p\) is a homeomorphism of \(P\):
\[
 p^{-1}Kp=V\cap p^{-1}Cp
        =V\cap\overline{H_1}^{\,P},
\]
to which (H1) applies.

Form the centralizer extension
\[
              E=\langle V,z\mid z^{-1}kz=k,\ k\in K\rangle.
\]
The map on the base \(A\hookrightarrow V\), together with \(t\mapsto zp\), defines a homomorphism \(\Gamma\to E\), since
\[
                  (zp)^{-1}h(zp)=p^{-1}hp\qquad(h\in H_0).
\]
It is injective by a complete Britton-reduction check.
For a reduced word with positive stable-letter length, the two possible adjacent opposite-sign patterns transform as
\[
 t^{-1}at\longmapsto p^{-1}z^{-1}azp,
 \qquad
 tat^{-1}\longmapsto z(pap^{-1})z^{-1}.                          \tag{H4}
\]
The first can pinch in \(E\) exactly when \(a\in K\), which for \(a\in A\) is exactly \(a\in H_0\).
The second can pinch exactly when \(pap^{-1}\in K\), equivalently \(a\in H_1\) by (H3).
Those are precisely the two pinches forbidden in the original reduced word.
Adjacent equal-sign stable letters remain equal-sign stable letters and introduce no opposite-sign pinch.
After collecting the surrounding vertex coefficients, the resulting word has the same nonempty sign sequence and is Britton-reduced in \(E\).
It is nonidentity.
A nonidentity word with stable-letter length zero lies in \(A\) and remains nonidentity in \(V\).
Thus \(\Gamma\hookrightarrow E\).
The HNN normal-form input is [DW13, v3, Example 3.12 and Remark 3.13](../literature/pdf/DW13--arxiv-v3.pdf#page=24), printed/PDF pp. 24--25, read directly for the two reductions used here.

### Embedding the centralizer extension in a covered double

The group presentation of \(E\) gives
\[
                              E\cong V*_K(K\times\mathbb Z).   \tag{H5}
\]
The second vertex contains the stable generator \(z=(1,1)\) commuting with the identified copy of \(K\), and these are exactly the additional relations in its HNN presentation.

Now use the enlarged ambient group and its finitely generated subgroup
\[
 \widetilde P=P\times(\mathbb Z_3,+),\qquad
 W=V\times\mathbb Z\le\widetilde P,
 \qquad L=K\times\{0\}.
\]
The ambient group is again torsion-free, compact, three-adic analytic and pro-three.
The embedding of \(\mathbb Z\) in the second coordinate is injective.
Since \(\overline K^{\,P}=C\),
\[
        \overline L^{\,\widetilde P}=C\times\{0\},\qquad
        W\cap\overline L^{\,\widetilde P}=K\times\{0\}=L.       \tag{H6}
\]
Therefore the [accepted C377 v1 theorem](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) applies to \(D=W*_L W\).

Embed the first vertex of (H5) as \(V\times\{0\}\) in the first copy of \(W\), and the second as \(K\times\mathbb Z\) in the second copy.
Both intersect the corresponding edge \(L\) in exactly their copy of \(K\).
Every nonedge syllable therefore remains nonedge in \(D\), proving injectivity by the amalgam normal form.
Combining the embeddings gives
\[
                     \Gamma\hookrightarrow E\hookrightarrow D.
                                                                    \tag{H7}
\]
No finite-generation assumption on \(K\) was used: the two covering vertices are the finitely generated group \(W\), not \(K\times\mathbb Z\).

The group \(D\) has complex strong Atiyah by C377 v1, so subgroup induction gives integer regular ranks for every finite complex matrix over \(\Gamma\).
It also makes \(\Gamma\) torsion-free and supplies a separating sequence of covered analytic image groups by restriction of the sequence for \(D\).
For a fixed matrix, its rank over the subgroup equals its rank over the containing group by the right-coset decomposition of left convolution, both before and after each image map.
The eventual integer-rank equality from C377 v1 therefore restricts to this same sequence on \(\Gamma\).
The original complex coefficients stay fixed, and the rank comparison is the ordinary complex regular one.
This deduction uses C377 v1 directly and does not rely on the compatible-amalgam extension in v2 or on the Kaluzhnin--Krasner construction.

### What this does and does not extend

The argument handles a complete HNN normal form of arbitrary finite length with arbitrary vertex elements, not a bounded word sample.
Both relative-closedness conditions in (H1) are used, one for each orientation of the stable letter in (H4).
The source and target edge isomorphism must be the actual conjugation by the specified element of the common ambient group.
Without that data, (H2) has no justified map \(t\mapsto zp\) in this proof.

This establishes a complete candidate for one compatible HNN edge; no general theorem for finite graphs of groups is asserted here.
Iterating the conclusion alone is insufficient: after one step the resulting group is known to satisfy strong Atiyah, but it has not been embedded in one compact analytic ambient group with the relative-closedness data needed for another step.
A larger finite-graph argument would have to preserve all edge embeddings and all finite normal-form exclusions simultaneously, rather than reuse only the conclusion that an intermediate group has integer ranks.
That is a separate remaining scope, and no additional graph expansion was carried out in this bounded investigation.

## Normal-form source

The original normal-form input is [DW13, arXiv:1307.8297v3](../literature/pdf/DW13--arxiv-v3.pdf#page=22), printed/PDF pp. 22--25.
Proposition 3.3, the vertex-injection and spanning-tree conventions, Examples 3.11--3.12 and Remark 3.13 give the amalgam and HNN reduced-word statements used here.
The displayed rewriting rules and necessary graph conventions were inspected for these uses.
The two orientations of the HNN relation are checked explicitly in (H4), rather than inferred from a one-sided subgroup condition.
The usual normal-form theorem is accepted at this established scope, without a full audit of DW13.

The other mathematical input is the accepted complete theorem in C377 v1, including its whole-group maps, discrete image-group properties and eventual complex regular ranks.
Its JZ19 source qualifications and independent-review limits remain those of that fixed version.
The present proof supplies the new embeddings and all hypothesis substitutions.
It asserts neither universal-localization injectivity nor exact Tor vanishing, and does not complete the original [A0001 contract](../tasks/Yin_T_A0001_v1.md#contract).

## Assessment history

### Decision candidate-compatible-hnn

| Field | Value |
| --- | --- |
| date | 2026-12-02T07:30 |
| status | open |
| reason | The complete two-orientation Britton argument, centralizer-extension embedding and analytic-double hypothesis matching await independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One HNN edge implemented by an ambient conjugator, both relatively closed associated subgroups, torsion-freeness, all complex matrix ranks and the restricted separating sequence. |
| argument | [Argument](#argument) | Exact intersection equalities, both Britton pinches, the centralizer-extension presentation, embedding in the covered double and regular-rank inheritance. |
| dependency | [Accepted analytic-double theorem](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Complete v1 theorem for the explicitly constructed finitely generated W and relatively closed L in the enlarged analytic ambient group. |
| support | [Normal-form source](#normal-form-source) | DW13 v3 amalgam and HNN normal forms at the precise orientations and source depth stated here. |

### Decision reviewed-compatible-hnn

| Field | Value |
| --- | --- |
| date | 2026-12-02T07:37 |
| status | proved |
| reason | Independent whole-proof review verifies both Britton orientations, the centralizer-extension embedding, all analytic-double hypotheses and the complete unnormalized complex-rank inheritance. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire specified compatible HNN class, torsion-freeness, all finite complex matrices and the restricted separating sequence. |
| argument | [Argument](#argument) | Closure and conjugation identities, all reduced stable-letter patterns, both embeddings and the levelwise and limiting subgroup-rank comparisons. |
| dependency | [Accepted analytic-double theorem](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Complete v1 theorem for the explicitly constructed W and L in P times the additive three-adic group, including the image sequence and eventual integer ranks. |
| support | [Normal-form source](#normal-form-source) | DW13 v3 normal forms at both oriented HNN pinches and the exact amalgam interfaces. |
| review | [Independent compatible-HNN finding](../audits/reviews/Yin_R_A0304_v3.md#compatible-hnn-finding) | Whole statement and argument, exact v1 dependency, source conventions and original-Task limits, with prior evidence reused only at its recorded scope. |

## Current assessment

[Selected decision](#decision-reviewed-compatible-hnn)
