---
author: Yin
---

# Exact tests on sets of calculated words in the matching groups

## Finding

At 2026-12-27T20:37 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A2133_v1.md#statement) and [argument](../../claims/Yin_C_A2133_v1.md#argument) of [C2133 v1, initial decision of 2026-12-27T20:34](../../claims/Yin_C_A2133_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant contracts and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior findings on this claim.
I then checked the selected decisions and review coverage of its inputs.

The proof establishes the full statement, including the finite tests and the separate column choices under their respective hypotheses.
It gives sufficient conditions for individual matrices in these samples.
It leaves open the universal questions of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### One lift for each tuple

Take \(p\ge3\) fixed, increasing it if necessary for a longer product test.
Use every description of each factor when forming the true equations.
Computing up to \(2p\) factors separately, inverting signed factors and comparing the products costs at most \(m=2p(k+2)+3\) operations, including the empty cases.
The words of the ball enter as constants in \(F\).
Consequently C2130 gives at most \(N(d,m)\) equations equivalent over \(F^d\), with at most \((2m+1)N(d,m)\) constant occurrences in total.
This is the bound needed before applying C2129.
Treating the whole ball as variables at this step would lose uniformity.

For a radius \(o(L)\) the selected occurrences can occupy a fixed list of short slots, padded by identities.
Use ordinary equations for products, inverses and final identities, and prescribe the computed values of all intermediate variables downstairs.
At a power step with trivial projected base force both base and output to be the identity.
Otherwise impose commutation.
The lifted base then has cyclic centralizer in \(F\) projecting injectively because its image contains the nontrivial projected base of infinite order.
Here the C2128 events retain the C2125 freeness of pairs, in particular torsion-freeness.
The lifted output and the intended power have the same projection in this centralizer, proving equality by induction even for zero, negative and nested exponents.
Only finitely many ordinary patterns remain, so C2129 (1) lifts every prescribed solution eventually with its exact short words.
This reasoning allows \(d=0\) or \(k=0\).

Failure for every fixed positive fraction would give failures at radii \(\lfloor L/j\rfloor\) on strictly increasing admissible sizes.
Extend these radii by zero at the other sizes to obtain a single sequence \(o(L)\) contradicting the preceding assertion.
Thus one fraction works eventually on the events for every tuple.
All true comparisons hold in the selected lift, and projecting rules out any new ones.
In particular descriptions agree, the identity lifts to the identity and the section is injective.
No matrix size or support count entered this choice.

### Products and the operator tests

For a reduced word in syllables, the Magnus coefficient obtained by taking one letter per syllable is the product of their nonzero exponents.
Omitting a syllable gives too few runs.
This proves injectivity over the integers for any finite basis, and multiplication on either side by a series with constant term one preserves the first nonzero homogeneous part of a difference.
Thus the indicated order is two-sided.
The least pair and the greatest pair each give a unique product at their respective extremes, distinct if either support has more than one element.
Their coefficients survive over any field.
The two-factor comparisons identify the entire partition of summands by product, so all cancellations agree downstairs.

Use the collected list of \(A\) and lift each of its labels once.
For a site \((j,x)\) in a column use \(\sigma(x)\).
The test \(gx=hy\) gives the precise equality in C2131 (1), and the diagonal identity site has the required normalization.
Consequently transported columns preserve the norm and the norm of their images, first for finite supports and then by truncation since the matrices act boundedly.
A nonzero lifted scalar has positive integer rank by C833 for Laurent words, hence rank one and zero kernel by faithfulness of the trace.
For \(E\) the admissible minimum in C2131 (3) is zero, giving equality of ranks and the stated conclusions in the actual \(D_G\).

In the full Gram expansion each possible output has the form \(g^{-1}h x\) or \(x\).
The three-factor comparison therefore verifies C2132 (1) before any cancellation, including pairs coming from the same site.
The lift keeps the coefficients, their field \(K\) and integrality when present.
For this fixed lift, a failure of the all-parameter criterion would confine the passing parameters to the roots of a nonzero polynomial over \(K\).
Both alternatives in part 2 exclude this.
C2132 gives equality of the singular measures of total mass \(b\), including zero, and all the stated rank, rationality and omitted-zero logarithm conclusions.
The zero matrix has mass \(b\) at zero and logarithm zero.

For part 3 write \(\eta_G(s)\) for C2131 (2).
Every allowed competitor has admissible support for the same lift, so \(\eta_G(s)\) is bounded above by (3) of C2133 and hence by \(f(s)\).
Finite truncations preserve the support restriction and converge in the quadratic form for fixed \(s\).
C2131 (6) gives \(\mathcal P_G(A)\ge-\int\eta_G\ge-\int f\), also for infinite cost.
At finite integral, C2131 (4) makes \(E\) admissible and the rank and rationality conclusions of part 1 follow.
The cost comparison needs no measurable choice of competitors.

### Finite tests and common labels

Use a distinct variable for each distinct group label of \(A\).
In the Gram test keep the full list indexed by pairs of terms, so that the graph of projected collisions is fixed before choosing any lifts.
Coincident lifted labels merely repeat identical moves.
For either graph a step contributes \(w'^{-1}w\) and the multiplier of a closed walk is the product in reverse traversal order, since the action is on the left.
Each multiplier gives a coefficient-free equation in the finitely many variables, even when the walks have unbounded lengths.
By part 1 of C2125, a finite subset suffices over \(F\).

The union of the sites of these finitely many walks across all columns is finite.
One test covering this union and all labels of \(A\) gives a lift satisfying the selected equations by cancellation of the starting site on the right, hence satisfying all the equations.
For an empty subsystem only the labels are needed.
Path independence now gives lifts on the entire support, starting at the identity at the distinguished site whenever present.
The site lifts need not arise from one tuple on the entire support.
This proves the finite relaxation for \(E\) and for one transcendental parameter.

When all labels of \(A\) have calculations on the short words alone, every tuple forces exactly those lifts.
A single walk uses finitely many sites in just one column, so the tuple can vary as stated while all multipliers still refer to the same lifted matrix.
This also keeps the lift fixed across infinitely many parameters in C2132 and across competitors and scales in C2131.
A bounded union of cyclic cosets uses at most two inputs per coset and one power and one product per element, on either side.
The support of a fixed polynomial in the letters fits in the short ball eventually.
Thus the two examples follow, without imposing any such support description on the characteristic-two examples of the original law.

### Sources and limits of reuse

I found no missing substantive source input.
I checked the event and equation interfaces against [R2097](Yin_R_A2097_v1.md#finding), [R2094](Yin_R_A2094_v1.md#finding), [R2099](Yin_R_A2099_v1.md#finding) and [R2098](Yin_R_A2098_v1.md#finding).
The order and scalar rank inputs are covered by [R513](Yin_R_A0513_v1.md#finding) and [R787](Yin_R_A0787_v1.md#finding), with the Magnus attribution recorded in [C376](../../claims/Yin_C_A0376_v1.md#a-nonzero-alternating-coefficient).
I used [R2100](Yin_R_A2100_v1.md#finding) and [R2101](Yin_R_A2101_v1.md#finding) at their checked scopes for the matrix theorems.
For the comparison only, [R2083](Yin_R_A2083_v1.md#finding) checks MD26, Corollary 5.3, on the same law.
I did not repeat the underlying literature audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2133_v1.md#statement) | All quantifiers, section and comparisons, scalar consequences, matrix tests (1)–(3), finite relaxations and column choices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2133_v1.md#argument) | Whole proof including free subsystem selection, exact short lifts, positive fraction, cancellations, support graphs, costs and examples. |
| [Finding](#finding) | [C2128](../../claims/Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | The common diagonal events of probability tending to one retaining the original group hypotheses. |
| [Finding](#finding) | [C2130](../../claims/Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | Part 1 over the free group with varying constants and the finite ordinary encodings of powers. |
| [Finding](#finding) | [C2129](../../claims/Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Exact short slots and simultaneous lifting of all solutions of each fixed ordinary pattern by (1). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | Magnus order calculation in the free group example, checked here for a finite basis. |
| [Finding](#finding) | [C2131](../../claims/Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Site lifts, scalar transport, kernel minimum, rank, rationality and the integral comparisons (1)–(6). |
| [Finding](#finding) | [C2132](../../claims/Yin_C_A2132_v1.md#decision-reviewed-resolvent-support) | Uncollected Gram terms, test (1), polynomial exclusion for a fixed lift and all matrix conclusions used in part 2. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free Laurent rank integrality and injectivity of nonzero scalars. |
| [Finding](#finding) | [C2125](../../claims/Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Part 1 for the finite selection of coefficient-free closed walk equations over the free group. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#inputs-and-scale) | Context of the original matching law and characteristic-two comparison only. |
