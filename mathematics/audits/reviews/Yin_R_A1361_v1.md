---
author: Yin
---
# Sharp trace and rank denominators for central cyclic extensions

## Finding

At 2026-12-23T11:52 UTC I independently checked the full statement and argument of [C1404 through its initial decision](../../claims/Yin_C_A1404_v1.md#decision-initial), including the examples and cited interfaces.
I had no role in developing the proof.
I received the fixed proposal and access to its prerequisites in isolation, without development dialogue, defenses or prior findings on the submission.
The argument passes with [C1403](../../claims/Yin_C_A1403_v1.md#statement) as a stated input pending separate inspection.
This finding covers neither the proof of that input nor completion of a broader task.

### Geometry and the integral pairing

For \(2m\ge2\), the preliminary hyperbolization of the subdivided smooth triangulation has all five admissibility properties in [Lafont and Ruffoni, Corollary 2.8 and §3](../../literature/pdf/LR24.pdf#page=20).
The [construction preceding Corollary 1.1 of Bustamante, Reyes and Riolo](../../literature/pdf/BRR26.pdf#page=2) supplies the smooth cubulation and first degree-one stably tangential map.
Their [§3.5](../../literature/pdf/BRR26.pdf#page=19) keeps a principal congruence subgroup of the Charney–Davis type under the passage to a stably parallelizable cover.
This is the lattice choice in [§3.1 and Remark 3.3](../../literature/pdf/LR24.pdf#page=22), so [Theorem 5.15](../../literature/pdf/LR24.pdf#page=68) and [Lemma 2.7 and the preceding degree assertion](../../literature/pdf/BRR26.pdf#page=12) apply simultaneously.
The connected top tiles meet over shared faces, even if a face is disconnected.
Local negative curvature gives a contractible universal cover.
A prime order subgroup acting freely on this cover would have a finite-dimensional classifying space, contradicting the nonvanishing of its integral cohomology in every positive even degree.

On projective space the even-cell sequences give both freeness in cohomological K-theory and a lift of the relative top generator in K-homology.
In [Lück and Oliver, (5.4) and Theorem 5.5](../../literature/pdf/LO01b.pdf#page=15) the trivial group gives the ordinary rational character.
Thus \(z^m\) represents the top Bott class with coefficient one, while \(z^{m+1}=0\).
The graph embedding into \(M\times\mathbb R^{2N}\) has stably trivial normal bundle by (2), and increasing the Euclidean dimension realizes the required stabilization.
The oriented collapse pulls back the suspended top generator with coefficient one by tubular excision.
Its source has torsion-free reduced K-theory, so the character comparison is integral there.
Naturality of the pairing gives (3) without assuming freeness on \(Y\).

### Trace and ranks

Simple connectivity gives all lifts, and their ambiguity is exactly the central group of constant roots.
Every finite subgroup fixes the whole cover since the quotient is torsion-free.
The finite kernel changes the chosen word length by at most one, so the hyperbolic Cayley graph supplies the free vertex action for C1165 and C1403.
The averaged element in (4) is idempotent since \(T^d=1\), and its restriction is the normalized regular character.

The section tensor formula from C1173 uses the descended inner product and local frames, independently of the dimension of the base.
Compactly supported multipliers act compactly on the fiberwise section module by localization to sheets.
For C1171 (5) with trivial representation, the sum of \(b^2\) over distinct points of a fiber is \(1/d\).
Consequently the cutoff identifies the range isometrically with the descended invariant sections using the factor \(\sqrt d\).
For \(d>1\) the stabilizer character after tensoring is the \((j-1)\)-st power of the tautological character, leaving exactly \(j=1\).
This gives (5) with the inverse fractional power and just one factor \(1/d\).

For each \(p\mid d\) the successive coefficient valuations drop by \(v_p(d)+v_p(i+1)>0\) from \(i\) to \(i+1\).
The last pairing is one, so no earlier term cancels the minimum.
The upper bound excludes every other prime, and the unit trace then gives the full additive group in (1).
Each central character projection has squared norm \(1/d\) on the identity vector, so the finite-support rank is the mean of the twisted ranks.
They are integral by C1177 since the quotient is torsion-free virtually compact special and each central character gives a unitary multiplier.
The central average attains \(1/d\).

Adding a projection complement changes the desired trace by an integer.
The norm perturbation preserves the gap and hence the positive projection class along the path, and positive rescaling preserves that projection.
For support radius \(s>0\), truncation at order \(k\) gives radius at most \((2k+1)s\) and an \(\ell^2\) tail on each identity column bounded by a constant times \((1-c^2)^{k+1}\).
Summing successive shells works for \(e^{2\eta s}(1-c^2)<1\), as in [C1162 (1)](../../claims/Yin_C_A1162_v1.md#statement).
Radius zero or \(c=1\) gives finite support directly.
The projection realizes the denominator, whereas the gapped matrix itself has full rank.
For \(m=0\) the regular cyclic decomposition gives denominator \(d\), and for \(d=1\) the unit suffices in every dimension.
The dimension bound uses the same \(m\) for \(2m\) and \(2m+1\), and division by \(d=2\) gives the asserted ratio.

### Source scope

I checked the cited primary passages in BRR26 v2, LR24 v4 and the authors' copy of LO01b for the uses above.
I accept those inputs at that scope without a full audit of their proofs.
The [earlier trace application](../../literature/pdf/LR24.pdf#page=8) and [two-dimensional comparison](../../claims/Yin_C_A1173_v1.md#all-divisors-occur) supply context.
I found no missing source affecting the argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1404_v1.md#statement) | All parameters, model and group properties, trace groups, both rank denominators, gapped realization and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1404_v1.md#argument) | Entire construction, pairing, index computation, valuations, rank comparison and boundary cases, assuming C1403. |
| [Finding](#finding) | [BRR26](../literature/BRR26/readme.md#yin) | Theorem A, construction of Corollary 1.1, Lemma 2.7 and §3.5 for the compatible piece and maps. |
| [Finding](#finding) | [LR24](../literature/LR24/readme.md#yin) | Corollary 2.8, §3 and Theorem 5.15 for admissibility, lattice and group properties. |
| [Finding](#finding) | [LO01b](../literature/LO01b/readme.md#yin) | Ordinary rational character on the finite complexes and suspensions. |
| [Finding](#finding) | [C1403](../../claims/Yin_C_A1403_v1.md#statement) | Application only of idempotent uniqueness, index equality and both upper bounds. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Assembly surjectivity for the hyperbolic Cayley graph. |
| [Finding](#finding) | [C1171](../../claims/Yin_C_A1171_v1.md#decision-reviewed-character-test) | Full index cutoff formula (5) with trivial representation. |
| [Finding](#finding) | [C1173](../../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Descended tensor calculation in (6) and its dimension independence. |
| [Finding](#finding) | [C1177](../../claims/Yin_C_A1177_v1.md#decision-reviewed-special-twists) | Integrality for finite supports on the quotient at every character twist. |
