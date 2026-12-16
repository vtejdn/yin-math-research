---
author: Yin
---

# Measurable patterns, resonance chambers and rank denominators

## Finding

At 2026-12-16T15:35 UTC an isolated Codex reviewer for Yin checked the entire [initial claim](../../claims/Yin_C_A0799_v1.md#decision-initial) at Git blob `d3d32459d9fed8b5410550281d65b01624a82904`.
The reviewer had no role in developing the proof and received the fixed input, the review scope and the applicable requirements without proposer discussion or prior verdicts.
The reviewer reported first findings on the argument before consulting the assessments and review bindings of its dependencies.
The statement and proof are sound, with (3) an implication from the indicated estimate and both group tests sufficient at their stated scopes.
The review leaves the universal deletion question in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

### The boundary and the count

For general \(K\), the character argument applies to the compact abelian quotient \(K/aK\).
Each character pulls back to a character with finite image on the connected group \(K\), hence is trivial.
I checked and accept [Tao, 245C Notes 2, Theorem 21](https://terrytao.wordpress.com/2009/04/06/the-fourier-transform/#planch) at statement level in the retained 2009 lecture.
Completeness of the characters forces that quotient to be a point, since two disjoint nonempty open sets would have positive Haar measure.
Thus every nonzero restricted row gives a Haar marginal.
This makes the union bound by translation differences valid at each fixed parameter, even at a common support point that could be exceptional for a disintegration specified only almost everywhere.
The displayed integral over the remaining variables provides the needed continuous version.
A positive value there persists on an open set of positive measure in each color, giving one additional extension beyond the one counted on deletion.
Restricting to representatives of parallel rows can only decrease either pattern count.
The chamber splitting bijection agrees with [Stanley, Lemma 2.1, p. 404](../../literature/pdf/Sta07--PCMI.pdf#page=16), including the empty arrangement in dimension zero.

Every intersection is inherited from deletion or comes from the restriction, so the same recurrence gives at least as many chambers as distinct intersections.
Given the invertible first block, a support of size \(s\) admits at most \(2^s\) coefficient lists by an invertible minor.
The two-bit bound and the two single-value antichain bounds apply independently in each unused column.
The small supports cost \(2^{O(\sqrt n\log n)}(3/4)^l=o(1)\), and the remaining lists cost at most \(2^{m+l\log C-(l/4)\log n}=2^{-n/2+o(n)}\).
Each successful span specifies its rows up to order, so the loss of \(\log(m!)\) is negligible in (2).

The arc argument preserves a finite list of witnesses away from every boundary.
Lifts sharing an offset cannot occur together at one point, including the two sides in a single coordinate.
Consequently every dependence at a proposed vertex imposes a genuine condition on distinct offsets that can be avoided.
At most \(2^n\) cells meet a simple vertex and each solution on the torus has at most \(2^n\) representatives in the closed box.
The lattice index is \(|\det D|\), and applying [Hadamard's inequality, Meckes, p. 58](../../literature/pdf/Mec19.pdf#page=58) to the transpose agrees with the local row orthogonalization.
The factor \(\binom Mn\) contributes at most \(n^2-n\log n+O(n)\) to the logarithm, proving (4) with the determinant bound and settling the optimal leading coefficient.

### Sources and the sharper implication

I checked the cited original passages for their uses here.
[Gutekunst, Mészáros and Petersen, arXiv v2, pp. 3–5 and §5](../../literature/pdf/GMP21--arxiv-v2.pdf#page=3) use rank \(n\) for the restriction of the rank \(n+1\) threshold arrangement.
Their Theorem 1 already gives the order of the lower bound in (2).
The local argument proves it independently.
[Baldi and Vershynin, arXiv v3, Theorem 4.2 and §§5–6](../../literature/pdf/BV19--arxiv-v3.pdf#page=11) supply a method comparison for the two batches of coordinates.
The estimate \(P(n^{0.01})\le C'n^{-1/8}\) in §6.1, Step 3, p. 15 fails even by \(P(s)\ge1/(s+1)\) from their definition on p. 13, taking \(n=s^{100}\).
This source issue has no bearing on the calculation above, where the long supports have size at least \(\sqrt n\).

In [Xie, arXiv v2, §§2.1 and 2.3](../../literature/pdf/Xie26--arxiv-v2.pdf#page=6), Lemma 2 includes the ambient intersection and assumes at least as many hyperplanes as dimensions.
The local recurrence proves the needed bound even for smaller deletions.
Equation (18) sums over \(2^n-1\) restricted arrangements, excluding one normal.
Sign changes carry each to the all-positive restriction and elimination gives precisely the nonempty subset forms.
Dividing by \(2^n-1\) uses \(n\binom{2^n-1}{n}=(2^n-1)\binom{2^n-2}{n-1}\).
I verified this conditional deduction without accepting the random span estimate as an input to any unconditional conclusion or auditing its proof.

### Direct powers

I checked the cited project arguments at the interfaces below, using their selected results without reopening the full proofs of their own dependencies.
The discrete abelian [Fourier representation](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) sends left translations to multiplication by the corresponding characters.
The joint images of finite lists of characters in the connectedness argument are tori since their frequency groups are free by [Hungerford, Theorem II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) and character integration gives full Haar image on a basis.
A Fourier coefficient involving the first coordinate forces a positive measure family of nonconstant sections.
For fixed \(n\), removing the exceptional sections for every globally null pattern still leaves such a section.
The [subgroup embeddings](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserve supports, trace and relative inverses over each specified field, hence rank limits.
The orthogonal products are formed before taking sections, so the coefficient field and the other \(m-1\) positions are preserved.

Centrality forces Fourier support in the product of the finite-conjugacy subgroups, which are abelian by the torsion-free argument in C399.
At finite denominator, C399 (8) with the identity cut gives the trace gap also for \(kG\), since nullity is the number of columns minus rank.
The gap applies to the support of a difference, making the regular closure rank closed.
Summing the nonzero traces proves (5), with infinite denominators automatic and the fixed shift harmless.
Under the first test C789, part 1, applies with \(k=\mathbb Q\) and bounded complex nilpotence, and clearing rational denominators preserves ranks.
Under the second test restriction to the first factor gives finite complex denominator, hence finite nilpotence index, and the count applies directly at \(m=1\).
In both cases absence of a nontrivial complex central projection gives the single block and equality of the actual closures by C789.
For the same affiliated \(u\), C131 gives membership in the regular closure, and the constant graph lift in C174 then has contraction probability one.
No scalar integrality assumption enters this deduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0799_v1.md#statement) | All hypotheses, (1)–(5), the two sufficient tests and the strict lift conclusion. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_A0799_v1.md#counting-patterns-at-a-common-boundary) | Haar marginals, continuous conditional probabilities, parallel forms and chamber recurrence. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_A0799_v1.md#size-of-the-count) | Complete cube and arc estimates and the implication from Xie (18). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_A0799_v1.md#diagonal-copies-and-the-denominator) | All sections, embeddings, product projections, denominators and group tests. |
| [Finding](#finding) | [C455](../../claims/Yin_C_A0455_v1.md#projections-on-direct-powers) | Fourier conventions, diagonal pullbacks, the linked single-value antichain argument and comparison with (16). |
| [Finding](#finding) | [C789](../../claims/Yin_C_A0789_v1.md#decision-reviewed-integral-detection) | Part 1, the single-block conclusion and the selection of sections in part 2. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Formula (8) for a regular closure, finite denominator and the finite-conjugacy subgroup argument. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The finite-rank equation implies membership in the actual regular closure. |
| [Finding](#finding) | [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Membership in the division closure gives a lift passing the strict test. |
| [Finding](#finding) | [Stanley](../../literature/pdf/Sta07--PCMI.pdf#page=16) | Real region recurrence in Lemma 2.1. |
| [Finding](#finding) | [Baldi and Vershynin](../../literature/pdf/BV19--arxiv-v3.pdf#page=11) | Theorem 4.2 and the method of §§5–6, including the limitation on p. 15. |
| [Finding](#finding) | [Gutekunst, Mészáros and Petersen](../../literature/pdf/GMP21--arxiv-v2.pdf#page=3) | Resonance restriction, indexing and Theorem 1 as attribution. |
| [Finding](#finding) | [Xie](../../literature/pdf/Xie26--arxiv-v2.pdf#page=7) | Lemma 2 and the precise conditional premise (18). |
| [Finding](#finding) | [Tao](../../literature/pdf/Tao09/fourier-transform-20090406.html#planch) | Theorem 21 for the compact abelian quotient by the multiplication image. |
| [Finding](#finding) | [Meckes](../../literature/pdf/Mec19.pdf#page=58) | Determinant bound preceding Theorem 6.14, applied to the transpose. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for a finitely generated group of frequencies without torsion. |
