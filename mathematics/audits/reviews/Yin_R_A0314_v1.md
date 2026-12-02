---
author: Yin
---
# Independent review of the positive-characteristic shear obstruction

## Review context

Review performed at 2026-12-02T09:20 UTC for Yin by a separately assigned proof-review agent.
The fixed object is [L89 v1](../../ledger/Yin_L_A0089_v1.md), dated 2 December 2026 in its opening section and inspected in the working copy based on commit d6317f3717d9d93f373ab7741526a8f5e2deeb4b.
The review covers its complete statement and argument, all field and dimension hypotheses, the entire-group projective representation, its linearization and the precise source-application exclusion.
The reviewer did not participate in developing this argument and received no proof-development conversation, author explanation or previous conclusion about it.
No development draft or strategy discussion was read.

The [accepted C108 decision](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model), its complete representation argument and the [existing R145 finding](Yin_R_A0145_v1.md#whole-finding) were read.
The C105 presentation identification and normal-word input, and the C106 predecessor table, were checked at the actual scope used there.
The existing accepted normal-form certificates and C108 review are reused; this is not a new rerun of their finite computation or a new review of the congruence-quotient construction.
The retained MD26b original and its source unit were inspected at the passages described below.
No proof of the new paper's complete geometric constructions, domain theorems or Lean development is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Bounded question](../../ledger/Yin_L_A0089_v1.md#bounded-question-and-status) | Actual applicability question and development status. |
| [Whole finding](#whole-finding) | [Matrix lemma](../../ledger/Yin_L_A0089_v1.md#finite-dimensional-positive-characteristic-lemma) | Arbitrary positive-characteristic fields, every positive dimension, generalized eigenspaces, the explicit power bound, group consequence and characteristic-zero limit. |
| [Whole finding](#whole-finding) | [C108 entrance](../../ledger/Yin_L_A0089_v1.md#the-actual-c108-entrance) | Entire Gardam group, exact dimension and center, and faithful conjugation linearization. |
| [Whole finding](#whole-finding) | [Consequence](../../ledger/Yin_L_A0089_v1.md#consequence-for-proposition-b1-and-a0002) | Exclusion of every nonempty shear block in this actual group and all stated research limits. |
| [Whole finding](#whole-finding) | [C108 statement](../../claims/Yin_C_A0108_v1.md#statement) | The faithful whole-group projective representation, distinct from its normalized type-kernel lift. |
| [Whole finding](#whole-finding) | [Division ring and center](../../claims/Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) | The central field, dimension nine, center calculation and relation-respecting projective map. |
| [Whole finding](#whole-finding) | [Normal-word faithfulness](../../claims/Yin_C_A0108_v1.md#detecting-a-nonempty-normal-word-at-s1) | Exact full-group faithfulness interface and its accepted normal-word inputs, not merely a restricted subgroup representation. |
| [Whole finding](#whole-finding) | [Earlier C108 review](Yin_R_A0145_v1.md#whole-finding) | Reuse only of the preceding representation, center and normal-form evidence at its recorded scope. |
| [Whole finding](#whole-finding) | [Actual presentation](../../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation) | Identification of the two-generator Gardam group with the seven-triangle group used by C108. |
| [Whole finding](#whole-finding) | [Shear source interface](../literature/MD26b/Yin_U001.md#shear-rank) | Proposition B.1 in arXiv:2611.36189v1, pp. 24--25, especially positive block sizes and the actual infinite-order shear equations. |
| [Whole finding](#whole-finding) | [Finite-prime source scope](../literature/MD26b/Yin_U001.md#finite-primes) | Fixed actual dimensions and collected support bounds after amplification; no universal extraction from a zero-divisor witness. |
| [Whole finding](#whole-finding) | [Nonembedding comparison](../literature/MD26b/Yin_U001.md#linear-invisibility) | Reported source theorem scopes and domain-versus-division-embedding distinction only, without adopting their full existence proofs. |

## Whole finding

The complete argument and its stated exclusion are supported.
No mathematical gap was found in the uniform matrix-power bound, the passage from the actual C108 projective model to a faithful nine-dimensional representation, or the contradiction with Proposition B.1's shear hypothesis.
The conclusion excludes that exact group-element pattern in the actual Gardam group.
It neither invalidates Proposition B.1 nor rules out other rank mechanisms or arbitrary zero-divisor patterns.

### The matrix lemma over an arbitrary field

Scalar extension to an algebraic closure is injective on matrices, so an identity proved there descends to the original field.
Every eigenvalue of \(S\) is nonzero because \(S\) is invertible.
Commutation with \(S\) makes \(A,B\), and their inverses, preserve each generalized eigenspace.
Their restrictions are therefore automorphisms, and the conjugacy relation restricts to that same space.

Taking determinants cancels the determinant of the restricted \(A\) and then the nonzero determinant of the restricted \(B\).
On a generalized eigenspace of dimension \(d_\lambda\), the determinant of \(S\) is \(\lambda^{d_\lambda}\), even when the block is not semisimple.
Hence \(\lambda^{d_\lambda}=1\).
Every positive integer \(d_\lambda\le d\) divides \(m=\operatorname{lcm}(1,\ldots,d)\), so all eigenvalues of \(S^m\) are one.

The characteristic polynomial of \(S^m\) is \((x-1)^d\).
Cayley--Hamilton thus gives \(N^d=0\) for \(N=S^m-I\), without a diagonalizability assumption.
In characteristic \(p\), the commuting summands \(I,N\) satisfy
\[
 (I+N)^{p^r}=I+N^{p^r}
\]
by iterating the characteristic-\(p\) binomial identity.
The condition \(p^r\ge d\) makes the last nilpotent power zero.
This proves the exact exponent \(mp^r\) for every allowed \(r\); it is an upper bound and is not asserted minimal.
For \(d=1\), \(m=1\) and the permitted \(r=0\) case correctly gives \(S=I\).
The argument requires neither a finite or perfect field nor irreducibility of the representation.
It applies in particular to the infinite field \(\mathbb F_2(s)\).

A faithful group representation carries the displayed shear equations to these exact matrix equations.
The resulting finite-order identity for the matrix of \(s\) reflects back to \(s\), and torsion-freeness, when separately available, then makes \(s=1\).
The characteristic-zero caveat is correct: in \(\mathrm{GL}_3(\mathbb Q)\), take \(\gamma=I+e_{12}\), \(e=I+e_{23}\), and \(s=I+e_{13}\).
They have the stated relations while \(s^n=I+ne_{13}\ne I\) for every positive integer \(n\).
This checks exactly where the positive-characteristic conclusion ceases to apply.

### The representation concerns the entire actual Gardam group

C105's two presentation maps identify the specified two-generator group with the seven-triangle presentation used in C108.
C108 does not merely claim a representation of the type kernel.
Its map (1) sends every positive triangle generator into \(D^\times/K^\times\), verifies each triangle product as the central element \(1+s\), and treats every nonempty signed normal word.
The normalized lift into \(D^\times\) is a separate assertion for \(\ker d\) and is not used by L89.

The skew-polynomial coefficient basis \(\theta^iX^j\), \(0\le i,j<3\), has nine elements over \(\mathbb F_2[s]\).
Central localization gives a nine-dimensional domain over \(K=\mathbb F_2(s)\).
Nonzero left and right multiplication are injective linear maps on this finite-dimensional space and hence surjective, so it is a division ring.
In \(E(s)\)-coordinates, commutation with \(\theta\) eliminates the \(X\) and \(X^2\) components, and commutation with \(X\) restricts the remaining component to the Frobenius-fixed field \(\mathbb F_2(s)\).
Thus the center and dimension required by L89 are exactly those established in C108.

The accepted normal-form proof detects nonempty purely positive, purely negative and mixed runs after clearing inverse letters by central factors.
Their evaluations at \(s=1\) have rank two or one, whereas a central skew polynomial has scalar evaluation of rank zero or three.
The predecessor and cancellation conditions used for these three cases match the actual normal-word inputs.
This confirms the full-group faithfulness interface selected from the existing C108 proof and R145 review.
No finite quotient or normalized type-kernel lift is substituted for it.

For \(u\in D^\times\), conjugation on \(D\) is \(K\)-linear because \(K\) is central, and its inverse is conjugation by \(u^{-1}\).
Scalar representatives differing by \(K^\times\) give the same map.
Composition satisfies \(\operatorname{Ad}_u\operatorname{Ad}_v=\operatorname{Ad}_{uv}\).
Its kernel consists precisely of the elements commuting with all of \(D\), namely \(Z(D)^\times=K^\times\).
The quotient map is consequently faithful into \(\mathrm{GL}_K(D)\cong\mathrm{GL}_9(K)\).
Composing it with C108 gives an exact linear group representation of the whole \(\Gamma\), with no projective scalar ambiguity left in the shear equations.
It makes no assertion about a complex-linear group-algebra embedding into characteristic two.

### The exact Proposition B.1 requirement

The retained [MD26b original](../../literature/pdf/MD26b.pdf) identifies Mghirbi and Douglas, arXiv:2611.36189v1 of 26 November 2026, and has 27 pages.
The title and introductory theorem statements, Proposition B.1 and its proof on pp. 24--25, and the Theorem D statement on p. 21 were read for this bounded comparison.
Proposition B.1 explicitly has \(n_i\ge1\) and assumes actual group elements satisfying
\[
 [s_i,\gamma_i]=[s_i,e_{i,uv}]=1,\qquad
 \gamma_i e_{i,uv}\gamma_i^{-1}=s_i^{\delta_{uv}}e_{i,uv},
 \qquad \operatorname{ord}(s_i)=\infty.
\]
Every nonempty block therefore includes a diagonal \(e_{i,uu}\) and supplies exactly the triple needed by the matrix lemma.
Apply the faithful representation with \(A\) the image of \(\gamma_i\), \(B\) the image of \(e_{i,uu}\), and \(S\) the image of \(s_i\).
The lemma forces \(s_i\) to have finite order, contradicting this source hypothesis.
The contradiction already uses finite order and does not require an additional torsion-freeness proof for the Gardam group.
The exclusion concerns the presence of a nonempty shear block; it does not purport to obstruct an identity-only matrix with no shear requirement.

The source's hypotheses require centrality of \(s_i\) only relative to the indicated generators, not relative to the entire ambient group.
Those are exactly the commutations used by the matrix lemma.
No source hypothesis has been strengthened in order to obtain the exclusion.
The result rules out a tuple inside the specified actual Gardam group, rather than only a tuple visible in a finite quotient or on its type kernel.

The source proof confirms that the characteristic-zero conclusion uses the canonical regular action: infinite-order translations have no nonzero invariant square-summable vector, and their differences are invertible in the affiliated ring.
The diagonal shear produces equal-dimensional kernel modules, and central invertible differences separate any finite sum of them.
This is the actual rank mechanism cited by L89.
The present nonexistence conclusion depends only on the source's exact shear hypotheses, not on a new adoption or full audit of its main group constructions.

### Limits of the comparison

Proposition B.1's finite-prime conclusion fixes the factor dimensions, intermediate width and actual collected support bounds after any coefficient-field amplification.
The original statement does not extract such a factorization or its shear tuple from an arbitrary zero-divisor pair.
L89 correctly retains that missing bridge and does not conclude that this mechanism is unavailable in every torsion-free group.

The source's Theorems A and B explicitly declare their nonembedding examples to be domains over every field.
Theorem D declares its group diffuse, and the introduction records the unique-product implication behind its domain interpretation.
These are source statement comparisons, not a new independent proof of their geometric existence or diffuseness.
They justify the stated distinction between failure of division-ring embedding and a proposed complex zero-divisor example.
No Lean result or formal verification is adopted here.

The complete reviewed deduction excludes precisely the infinite-order central-commutator shear pattern in the faithful positive-characteristic Gardam model.
It supplies no further restriction on arbitrary finite supports, no invalidation of the source Proposition, and no completion of the original A0002 contract.
