---
author: Yin
---
# Independent review of positive parts for orderings and signed Berkovich points

## Finding

At 2026-12-22T07:38 UTC I found that the [argument of C1252 v1](../../claims/Yin_C_A1252_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1252_v1.md#statement) at Git blob `63546af7eda0019abbd289e94d8417b7a13b44dd`.
I reviewed the proof for Yin as a separate agent in an isolated context, without participating in its development.
I formed my initial findings from the calibration question, the fixed statement and proof, their mathematical inputs and the relevant source passages before reading assessments or prior review conclusions.
This finding concerns the commutative models in C1252 and gives no Task completion verdict.

### Matrix and source inputs

I checked the exact cases of [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) against [R1137 v2](Yin_R_A1137_v2.md#finding) and its [unchanged bilateral calculation](Yin_R_A1137_v1.md#exact-bilateral-recognition-over-arbitrary-unital-rings).
Restricting to the exact comparisons gives the [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) in either spectrum.
The [unmarked comparison](../../claims/Yin_C_A1059_v1.md#exact-constraints) works over any unital ring, and the [marked block argument](../../claims/Yin_C_A1068_v1.md#exact-observation) allows rectangular substitutions.
Splitting and coupling give the two differences in (14) from the same rank.
In [C1250](../../claims/Yin_C_A1250_v1.md#decision-reviewed-multiplicative-ranks) I checked the equivalent tests, elimination and minor formula with their coverage in [R1201](Yin_R_A1201_v1.md#finding).
In particular \(s_j\le d_j^{1/j}\) there controls continuity when the preceding minor maximum vanishes.

I checked the [comparisons and section of C1251](../../claims/Yin_C_A1251_v1.md#statement) directly and confirmed their coverage by [R1202](Yin_R_A1202_v1.md#finding) in the [selected decision](../../claims/Yin_C_A1251_v1.md#decision-reviewed-all-scales).
With empty backgrounds or fittings, the column value is the larger entry value.
Conversely the largest nonzero entry divides the compared scalar over the valuation ring, and when both entries vanish the scalar vanishes too.
These factorizations survive transposition and composition.
On \(B(A^+)\) the common monomial clearing the three denominators has positive value, even for repeated labels.
The component comparisons force the Gauss maximum, whose finite coordinate formulas and positive denominator ratios give continuity in both directions.
Thus (5) applies at every scale on the specified section.

I compared [JSY22, arXiv v2, pp. 3–5](../../literature/pdf/JSY22--arxiv-v2.pdf#page=3) with the source unit and C1252.
Page 3 gives the prime support, strict positivity subbasis and one-sided orderings.
Section 3 allows the trivial absolute value in Definition 3.3, which uses a real closed base, order compatibility and pointwise signed values.
Prescribing the signed constants in C1252 recovers exactly these conditions.
No classification of all orderings of the line or theorem about scheme analytification is needed.

### Positive parts and continuity

In the domain modulo the seminorm kernel at most one of \(p_a,p_{-a}\) is nonzero, and that element equals the image of \(a\) or \(-a\), respectively.
This forces \(p_0\) to vanish.
For two nonzero pairs exactly one of the four products survives and contributes to the prescribed sign by (2).
If either pair vanishes, both parts of the product vanish.
When both summands are negative, applying (5) to \(-(a+b)+b\) forces the negative part of \(a+b\) to dominate that of \(a\).
This proves the upper bound even in that case, and oddness gives the lower bound.

Conversely (1) gives the ultrametric inequality for the magnitude, and equal magnitudes together with the interval between zero and \(s(b)\) force \(s(a)=s(b)\) on a common coset.
The resulting substitution (6) respects (2) and determines every polynomial value in any lift.
It preserves boundedness in both directions without requiring \(A\to A^+\) to be injective.
Normalization excludes points on the zero ring.
On each of the finitely many closed sign regions for a polynomial its value is continuous, and the substitutions agree modulo the kernel on all overlaps.
The inverse uses differences of continuous coordinates.
The odd multiplicative twist on \(\mathbb Q^\times\) respects (2) but gives \(1\le0\) in (5) for two copies of \(-1\).

### Integers and the two directions

Clearing the unit block in the triangular test leaves \(-UV\), giving the stated lower bound for \(r(UV)\).
With \(U=aI_l\) this and the product bound give scalar action for ranks zero and one.
Projection and the dimension bound settle each two-entry test when an entry has rank one, and subadditivity settles the zero case.
Thus integer scalar ranks suffice for C1250, and ternary signs conversely give integer ranks by the minor formula.
Prime support makes products of strictly positive classes nonzero, and two strictly positive classes cannot sum to zero.
This verifies the ordering correspondence.
Positive real constants are invertible squares, so a quotient consisting of constants supplies precisely the asserted real character.

Discrete ternary coordinates give all three sign tests, whereas \(r(p_a)>0\) detects strict positivity alone.
At equal least degrees cancellation leaves magnitude at most \(q^m\), including at \(q=1\).
At \(q=1\) a polynomial with lowest term \(a_mT^m\) has sign \(\operatorname{sgn}(a_m)\) immediately to the right of zero and \((-1)^m\operatorname{sgn}(a_m)\) immediately to the left.
Each ordering has zero support, unlike a real evaluation whose kernel contains \(T-c\) for the value \(c\) of \(T\).
At each \(q>0\) in the stated range the two magnitudes agree on every ordinary minor and hence on both fitting differences, while the mark \(p_T\) separates them.
Both families tend coordinatewise to the sign at zero.
Every strict positivity neighborhood of that ordering contains both directions at \(q=1\), excluding a Hausdorff pointwise realization of the Harrison topology by separating real observations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1252_v1.md#statement) | All three conclusions for both spectra, all scales, base values, orderings, characters, topologies and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1252_v1.md#argument) | Whole proof including (5), the unique lift, continuity, omission of (3), integer scalar tests and the two directions. |
| [Finding](#finding) | [C1251 statement](../../claims/Yin_C_A1251_v1.md#statement) | Additional comparisons, localization, positive denominators, canonical section and pointwise topology on all scales. |
| [Finding](#finding) | [C1251 decision](../../claims/Yin_C_A1251_v1.md#decision-reviewed-all-scales) | Selected proof and independent coverage of those comparisons, ratios and section on the ring of positive parts. |
| [Finding](#finding) | [C1250](../../claims/Yin_C_A1250_v1.md#decision-reviewed-multiplicative-ranks) | Both matrix homeomorphisms, minor ratios and the equivalent tests in item 2. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Exact recognition in items 1 and 3, comparisons, splitting and both differences in (14). |
| [Finding](#finding) | [JSY22 orderings](../literature/JSY22/Yin_U001.md#real-spectrum) | Prime support, signs, Harrison subbasis and the one-sided examples on p. 3. |
| [Finding](#finding) | [JSY22 signed seminorms](../literature/JSY22/Yin_U001.md#signed-seminorms) | Base hypotheses in Section 3 and Definition 3.3 with its topology on pp. 4–5. |
