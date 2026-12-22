---
author: Yin
---

# Independent review of the diagonal classes on all nonempty subsets

## Finding

At 2026-12-22T19:35 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A1301_v1.md#statement) and [argument](../../claims/Yin_C_A1301_v1.md#argument) of C1301 v1 as registered at 2026-12-22T19:32 UTC.
I worked in a separate agent context and took no part in developing the proof.
For this initial review I received the fixed claim, its mathematical dependencies, the applicable rules and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed the finding without proposer discussion, defenses or prior findings on C1301.

**Mathematical finding.**
The argument establishes (1), both assertions of one-sided linear independence, and the permutation consequences under the stated assumptions.
For a general block the omitted set in (1) is a whole selected block.
For singleton blocks this means omitting one position.

### Orders and their realizations

I checked [C1290](../../claims/Yin_C_A1290_v1.md#evaluations-on-products) and [C1280](../../claims/Yin_C_A1280_v1.md#evaluations-and-the-common-leading-scale) with the full product list here.
The graph rank formula [C1191 (7)](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions) passes integrality to regular expressions.
In particular nonzero scalar values in the rank limit have full support along the ultrafilter.
The border inversion in [C1239](../../claims/Yin_C_A1239_v1.md#localization-and-first-tor) gives the surjection onto the division closure and makes every element outside its kernel a unit.
Unit pivots lift invertibility from the residue, so each evaluation on the localization reduces to the standard copy of this division closure.
This uses only the algebraic part of C1239.
On a test without rank loss the first alternative of C1191 identifies the evaluation directly.
If the singleton radical vanished under evaluation on \(P\), the evaluation would factor through the division ring and preserve all polynomial ranks by elimination, contradicting the hypothesis.

Removing duplicate markings leaves \(P\), \(G\), or the paired marking \(H\), including when a copy of \(H\) was already present.
The disjoint coordinate lists make the subgroup a product of the resulting marked groups.
Coset decomposition preserves the singular laws, and repeating each assigned type realizes every smaller test.
Hence diagonal and coordinate maps preserve the minima, including infinity.
The product inequality raises the order strictly on multiplying a class at positive order by the radical.
This gives the diagonal actions and the quotient by the two-sided ideal in (1).

At a fixed order one common \(t_j\) works throughout.
By [C1191](../../claims/Yin_C_A1191_v1.md#realizing-the-residue-and-the-other-degrees) the shifted logarithmic center is bounded at equality, and the deviation bound gives an invertible limit with integrable absolute logarithm.
Higher order gives zero in measure, also for zero in the rank limit since scaling preserves rank.
Thus equality (3) survives scaling and passage to simultaneous limits by [C1191, Taking limits](../../claims/Yin_C_A1191_v1.md#taking-limits).

### The two comparisons

Marked convergence gives the same normal trace-preserving copy of \(\mathcal N(K)\) on each side of [C1299 (1)](../../claims/Yin_C_A1299_v1.md#statement).
For fixed \(m\) choose the embeddings once for the whole cube.
In testing any disjoint nonempty \(S_i\), the unused positions and the extra constant position remain assigned to block one throughout.
The left side therefore depends only on the union of the switched sets.
For a term omitting block \(i\), switching that block leaves the scaled middle sequence identical on the complement of \(S_i\).
C1299 identifies that **full** ultraproduct, including the fixed factors, while reduction places the two outside limits among the operators affiliated with the common standard subalgebra.
Their ordered product thus cancels with the opposite sign in (4), even for unbounded factors.
This also works for \(i=1\) and for unions smaller than the full set.

The additional \(K\) ensures that every nonempty subset has the same diagonal marking \(Q'\), for every \(m\).
The empty value is zero and the common singular law has finite logarithmic moment, since the limit is either zero or has integrable absolute logarithm.
For \(h=1\) the difference itself kills each nonempty value.
For \(h\ge2\) all disjoint tests of [C1300 (2)](../../claims/Yin_C_A1300_v1.md#statement) hold with \(d=h-1\) at arbitrarily large sizes.
Its degree reduction applies to the affiliated sums and permits the ambient algebra to vary.
Thus the paired limit vanishes.
Without the extra \(K\), at size \(h\) with singleton sets, every nonempty proper subset still gives \(Q'\).
Only the full subset can contribute, and its coefficient is \(+1\).
Its marking \(Q\) attains \(\gamma\), contradicting vanishing.
This covers \(h=1\) and also allows \(Q'=Q\).

### Independence and permutations

In a finite dependence, maximality by inclusion leaves just the selected term after projection in (1).
Every support meeting fewer than \(r\) blocks misses a selected block when the selected subset has size at least \(r\).
The denominator absorbs both outside multipliers, and a nonzero division ring coefficient acts invertibly on either side.
This proves the two independence statements separately.

By [C1290](../../claims/Yin_C_A1290_v1.md#independence-and-translations), a finite expression for generation lifts with all coefficients and the higher order error to an equality on some finite enlargement.
Permutations preserve the support bound and the order.
Among \(r+1\) disjoint copies every middle term supported on at most \(r\) positions misses a whole copy, contradicting (1).
At a least finite order the square of the radical maps to zero in the corresponding graded quotient.
The resulting surjection from the conormal bimodule respects permutations and support bounds.
A finite list generating the radical up to permutations would itself yield a minimum, since a finite order occurs and products with outside factors cannot lower orders.
Its images would generate the conormal bimodule, which is impossible.

### Applicability and sources

For the conditional application, failure of a fixed integral template's uniform lower bound gives unbounded negative logarithmic moments since its positive part is bounded.
[C1193](../../claims/Yin_C_A1193_v1.md#when-the-bound-controls-determinants) then gives the scalar and integrality hypotheses under its distance bound, and rank loss after extraction at convergent markings.
Marked limits, subgroups and finite products preserve torsion-freeness, covering every test used here.
This checks the implication only and leaves the lower-bound question open.

I found the source coverage adequate at these uses.
I checked the simultaneous inclusions and degree bound in [C1299](../../claims/Yin_C_A1299_v1.md#argument) and [C1300](../../claims/Yin_C_A1300_v1.md#argument), including the use of [C1279](../../claims/Yin_C_A1279_v1.md#argument) for tensor inclusions, spectral cuts and phase averages.
I accept the tracial projection and amalgamated product inputs at the inspected scopes of [AP18, §9.1](../literature/AP18/readme.md#expectation-as-orthogonal-projection) and [GY19, arXiv v1, Appendix A](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra).
The bases are unital tracial subalgebras, with faithful normal trace-preserving expectations as required.
I reused these source checks without a fresh audit of the original proofs.
This finding covers C1301 and its interfaces, without a completion assessment for A0006.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1301_v1.md#statement) | All assumptions, conditional consequence for A0006, injections for every positive order, independence and permutation assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1301_v1.md#argument) | Full proof including the order tests, both comparisons, common law, disjoint differences, support quotients and direct limit. |
