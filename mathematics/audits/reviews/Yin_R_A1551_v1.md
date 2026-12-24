---
author: Yin
---

# Independent review of bounded words for projection and central rank formulas

## Finding

At 2026-12-24T06:02 UTC I found the full statement and argument of [C1591 v1 through its initial decision](../../claims/Yin_C_A1591_v1.md#decision-initial) correct.
I performed this initial review for Yin as a separate agent outside proof development, reading the fixed submission and then its mathematical prerequisites at the invoked scope.
I received no proposer discussion, defense or earlier review of this submission.
The finding concerns this claim alone.

### The reduced tables

The gap on every nonzero scalar passes to the standard part, and the rank of any nonzero entry is a positive lower bound for the matrix rank.
In a shortest dependence at distinct labels the translated tuple has both zero and nonzero degrees.
Each degree class is proper, so a zero coefficient after collecting a class would give a shorter dependence after restoring the common word.
The coefficients left after collection use only kernel expressions and zero-degree tuple words, exactly the allowed scope of degree separation.
This proves the independence needed for the crossed product without imposing the quantitative separation test at distinct labels.

The gap bounds the length of a splitting of the kernel identity by \(B\).
In a minimal corner of real weight \(c>0\), replacing word lifts by corner lifts preserves compressed ranks by the two factorizations on the supporting projection.
The error for \(n\) columns after normalization is bounded by \(n|(P+S)\setminus P|/(c|P|)\).
The [transverse boxes and then the interval](../../claims/Yin_C_A1438_v1.md#boxes-in-the-ordered-image) use the same tuple throughout.
This supplies a cyclic direction for each nontrivial finitely generated subgroup of each stabilizer, as required for [integrality and maximality](../../claims/Yin_C_A0814_v1.md#statement).
The bordered rank argument and faithfulness give the division rings in the original table.
The assembly contains the generators and is closed under matrix relative inverses by semisimplicity, adjoint stability and positive definiteness.
Thus no lifting from another quotient is needed.

The maximality argument of C1588 applies on every subgroup and gives Hughes freeness for every cyclic direction.
Kernel zero tests identify differences, the action and the twisting factors.
Hence uniqueness identifies the division rings over the same crossed products and the assemblies with their expression values.
Matching image and kernel bases against the orthogonal diagonal projections of C822 gives conjugacy in the original matrix size.
The identities for the conjugating unit, both inverse products, projection, word validity and prescribed zero tests therefore hold on the entire retained fiber.
The failure sets are clopen in the full tables and have compact images on the retained coordinates.
This gives the finite neighborhoods and cover, and a finite forbidden-pattern certificate for that cover and its implications.
The search needs only finite truth tables and enumeration of syntax.

### Finite realization and the center

The finitely many flagged subgroups have finite images generating the abelianization of \(P_j\).
Adjoining a word already evaluated in \(P_j\) therefore detects membership from the flags inside \(W_j\).
Each failed adjacent comparison in (4) adds a word of \(F\) permanently, so the proposed number of trials suffices.
Conjugation places the required difference in \(P_{j+2h}\), and stability returns that tested difference to \(P_j\).
Only these finite normality tests are needed.
For a nontrivial tuple, finite abelianization of \(H\) would flag the entire enlarged generating set inside \(W_j\).
An epimorphism to the integers kills \(P_j\) and thus every tested relation, while some tuple degree must be nonzero.
For a trivial tuple only one degree is possible and the compression preserves rank by unit multiplication.

For (5), \(K\lhd H\) has cyclic quotient and the complex regular closure of \(H\) inherits the scalar bound.
The two products in C822 give mutual rank inequalities after cutting by \(b\) in \(M_G\).
Equivariance makes \(\mathbb E_K(b)\) central in \(M_H\), so the same reasoning works on each of its spectral cuts in \(M_H\).
For the common representative over \(R_K\), the two pairings agree by conditional expectation.
This proves (5) for every matrix needed, including the compressions.
The separation and compression arguments of C1589 use only centrality in \(M_H\) and membership in \(M_K\) of each cut \(q\) here.
Distinct degrees remain orthogonal after normalization and each discarded degree costs at most \(n\tau(q)\) for \(n\) columns.
Integration recovers the identity weight \(\tau(b)\).
Testing every central \(b\) gives the inequalities in the full center before evaluating any character, so no normality of a character is assumed.

### Output expressions and scope

The grid makes vanishing at a character equivalent to evaluation of the complementary central support.
The joins of C420 compute the partition on conjugates of flagged words.
The selected identities then hold in all character quotients, whose rank-zero ideals have zero intersection.
This verifies the patched inverse and projection, including the zero matrix case.
Conjugacy preserves the center-valued dimension, and a central scalar left support equals its own central support.
For a comparison product \(AgC\), right multiplication by the diagonal \(g^{-1}\) preserves the left support and left multiplication preserves the right support.
The two resulting expressions cost at most \(2(B-1)\) additional letters per step, also valid for \(B=1\).
The finite pass and the finite rational grid bound the total radius independently of the flags and coefficients.
Rational weights use only relative inverses of nonzero integers.
The computability assertion takes flags as data and requires neither their decision nor any effective choice of the degree maps.

I found no missing source input at the checked interfaces.
I used the existing source checks for [relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [Hughes uniqueness, Theorem 5.2](../literature/JZLA20/Yin_U001.md#key-induction), the latter for division rings generated by the crossed product with locally indicable stabilizer.
I checked applicability of the cited results without reauditing the original external proofs or implementing the finite search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1591_v1.md#statement) | All quantifiers, flagged word balls, unchanged matrix size, coefficient rings, central supports, rank levels, rank and uniform computability. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1591_v1.md#argument) | Whole proof including (3)–(6), finite selection, realization, comparison at every character, patching and radius accounting. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#statement) | Scalar convention in (1). |
| [Finding](#finding) | [C1582](../../claims/Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Conditions 1–4 with label separation removed, compression in the real rank corner and finite selection. |
| [Finding](#finding) | [C1587](../../claims/Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Ordinary syntax and ordered rank coordinates. |
| [Finding](#finding) | [C1588](../../claims/Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) | Assembly at faithful standard rank, maximality, uniqueness and identification from kernel data. |
| [Finding](#finding) | [C822](../../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent) | Character quotients, diagonal representatives, normal subgroup equivalence for (5) and finite abelianization. |
| [Finding](#finding) | [C420](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Grid, support joins and one-pass rank comparison for all required thresholds. |
| [Finding](#finding) | [C1589](../../claims/Yin_C_A1589_v1.md#decision-reviewed-projection-traces) | Separation and compression restricted to kernel projections central in the cyclic extension, including the boundary weight. |
