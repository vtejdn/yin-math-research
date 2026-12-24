---
author: Yin
---

# Linear rank errors and simultaneous logarithmic bounds

## Finding

At 2026-12-24T05:36 UTC I independently reviewed the full statement and argument of [C1587 v1 through its initial decision](../../claims/Yin_C_A1587_v1.md#decision-initial) for Yin.
I was a separate agent with no role in the proof's development.
I received the fixed proposal, access to the mathematical prerequisites at their invoked scope and the applicable rules.
I consulted no development discussion, author defense or prior verdict on this submission.
The argument establishes (2)–(5) and the asserted effectiveness.
I found no required correction.

### Realization and the two quotients

The graph in [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) uses only the original kernel words, their adjoints and polynomial coefficients.
Its input selector gives the threshold \((1+\exp(2s))^{-1/2}<\exp(-s)\), so integration for \(0<s<u\) gives (6) with no term for a zero singular value.
For (7) the epimorphism onto the integers chosen for each nontrivial tuple subgroup in an actual instance realizes every strict downward shift as a positive integer drop.
The action fixes the kernel coefficients and the corner projection.
With the restricted trace, the constant term after division by \(u\) is \(r(p)t\le t\), and the defects use \(r(p)\) as the identity rank.
C1585 allows singular inversion inputs and a constant independent of all shifts.

The inequalities \(ne<1\) for all positive integers preserve the rational scale modulo \(P_e\).
The entrywise rank bound and the rank bound on changes of \(k\) allow both functions to descend, and the sum of squares inequality preserves positive definiteness.
In particular (8) identifies precisely the kernel expressions killed by this quotient, even when \(e=0\).
Every kernel projection lifts as \(bb^\dagger\), and relative inversion commutes with the quotient by its defining equations.
Consequently (7) applies even to calculations whose inversions first become successful in the quotient.

The real standard part retains rank at least \(\delta\) on every surviving nonzero kernel element.
This gives finite length and preserves separation of distinct labels.
In the orbit corner the [two changes of compression lifts](../../claims/Yin_C_A1439_v1.md#corners-of-a-formal-table) preserve rank because the coefficients have both supports under \(p\).
The [box limits](../../claims/Yin_C_A1438_v1.md#boxes-in-the-ordered-image) use the same tuple in the transverse compression, with fixed positive normalizer \(s(p)\).
They give C814's cyclic identity on each nontrivial finitely generated subgroup, hence integrality and maximality on every subgroup.
Bordering gives integrality in the division closure, where a nonzero scalar then has both supports full.
The coefficients in the division ring generated at degree zero lift using relative inverses.
Each nonzero such coefficient times a homogeneous unit has real rank \(s(p)\), so separation at distinct degrees gives left independence.

Thus C1586 applies in the nonzero stably finite corner of \(\bar V\).
For successful inversions and a unit final center, (7) forces both support complements of the boundary to have zero ordered rank, so the boundary is a unit.
The resulting embedding is a section by division generation.
Reassembly is closed under adjoints and [matrix relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions), and elimination gives (9) in the ordered rank itself.

### Bounds and finite selection

The arithmetic estimates make the elements with cost in \(P\) a subring containing \(B\).
In each embedded division ring all required successful inputs and the nonzero final center have zero defect.
The second bound of (7) therefore supplies precisely the inverse implication of C1586, consequence 1.
Matrix assembly includes \(X^\dagger\) as well as \(X\).
Lifting the bound from \(P\) adds at most an integer multiple of \(e\), yielding (10) even if \(\bar t=0\).

The retained bits on differences determine the kernel ring and the twist factors, so C1581 identifies the division rings over the same crossed products.
This fixes the projection expressions and integer coefficients on each fiber.
For \(\delta>1/2\) no complementary nonzero kernel projections can coexist.
In this case the single division ring gives common scalar formulas on the fiber, with every inversion input of full rank there modulo \(P_e\).
At each table some common integer multiple of \(e\) thus bounds the finitely many errors in (3) and (11).
The increasing finite-coordinate bounds admit a uniform multiplier on a compact fiber, and projection of the closed failure set separates it from a neighborhood in the retained coordinates.
In the union of lists for (10), summing over the used tests includes the whole list for any matching neighborhood.
Thus the rule selecting formulas can ignore \(u\).

The [output selector in the graph equations](../../claims/Yin_C_A1577_v1.md#tests-without-relative-inverses) gives exactly the rank increment of the stacked matrix.
Checking word validity separately suffices even if additional pairs become usable.
Finite forbidden patterns certify all implications by compactness, including inconsistency in the empty case.
The constants in (7) and the graph conversions are effective, so the dovetailed finite search terminates under the promised enumeration.
Outside the small error range the zero formula suffices since the two clipped tails together are at most \(u r(X)\).

The threshold identity for (4) allows splitting a level set and taking limits at zero and at full discarded mass, including \(r(X)=0\).
For (5), a nonnegative difference below \(1/(2d)\) is nearest to zero and hence at most \(2\eta\).
Equality at the midpoint already meets the gap.
Enlarging the constant to absorb both twice the error coefficient and the maximum sum of absolute rank coefficients preserves the integral bounds by monotonicity.

### Source scope

The cited results supply the required interfaces at the indicated versions.
I found no missing source for a substantive step in this argument.
I checked their applicability and the adaptations above, without a fresh audit of the full prerequisite proofs or their original external sources.
This finding covers C1587 only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1587 statement](../../claims/Yin_C_A1587_v1.md#statement) | All hypotheses, uniform rule, bounds (2)–(5), examples and effectiveness. |
| [Finding](#finding) | [C1587 argument](../../claims/Yin_C_A1587_v1.md#argument) | Whole proof from the enlarged tables through finite extraction and both variants. |
| [Finding](#finding) | [C1585](../../claims/Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Arithmetic, rank perturbation and both circle bounds with restricted traces and degree-independent constants. |
| [Finding](#finding) | [C1586](../../claims/Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) | Both calculation implications, independence and subgroup hypotheses. |
| [Finding](#finding) | [C1582](../../claims/Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Conditions 1–4, realization, two ranks, compression, reassembly, finite selection and graph tests. |
| [Finding](#finding) | [C1583](../../claims/Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) | Scalar formulas in the single division block. |
| [Finding](#finding) | [C1580](../../claims/Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Class definition and subgroup closure for the stabilizer. |
| [Finding](#finding) | [C1581](../../claims/Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) | Uniqueness from maximality on every subgroup. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#matrix-units-on-an-orbit) | Orbit matrix units and homogeneous units of the corner. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#statement) | Cyclic rank hypothesis, integrality, maximality and bordered rank calculation. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Input graph comparison at positive thresholds and its clipped integral. |
| [Finding](#finding) | [C1584](../../claims/Yin_C_A1584_v1.md#decision-reviewed-residual-series) | Effective compact families and examples with the actual local indicability requirement retained. |
