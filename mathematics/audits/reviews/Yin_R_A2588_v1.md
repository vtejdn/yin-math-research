---
author: Yin
---
# Finite translates, logarithmic divergence and the torsion-free tests

## Finding

On 2026-12-30T21:06 UTC an isolated agent for Yin independently reviewed the full [statement](../../claims/Yin_C_A2608_v1.md#statement) and [argument](../../claims/Yin_C_A2608_v1.md#argument) of C2608 v1.
The reviewer had no part in developing the proof and checked the fixed mathematics and its direct inputs against the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without consulting development discussions, author defenses or earlier review findings.
The argument establishes all four parts, including the simultaneous assertions for one example and the two different scopes of the torsion-free tests.
The torsion-free alternatives in the contract remain open.

### The tree and the sparse matrix

In the deterministic part of [C1417](../../claims/Yin_C_A1417_v1.md#traces-and-the-part-on-the-tree), the adjacency estimate charges each nonroot vertex at most \(\sqrt3+3/\sqrt3\) and the root \(4/\sqrt3\).
Thus the boundary is onto, and polar decomposition gives trace one each for its kernel and its initial space.
On the former, \(H\) contributes \(2\mathcal P(T)\) by the product trace.
On the latter the trace after amplification is \(m\) and the spectrum lies in \([4-2\sqrt3,r^2+8]\), giving exactly the finite error interval in (1) even at divergence.

At the last occupied level each child sees one parent coefficient with a unit sign, including in characteristic two.
The new level therefore splits over the right group ring into the image of the preceding level under the leading part of \(H\) and the retained coordinates, by projection onto one omitted child per parent and coordinate.
Induction from all four root edges gives a basis on each level.
Finite descent proves freeness, and the leading term of a monic polynomial cannot cancel.
Right translation onto each right coset intertwines left multiplication by \(H\), proving its finite-column injectivity in the overgroup and preserving its regular spectral law.

The [copy construction](../../claims/Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) uses exactly \(h\) copies and \(h\) partial sums.
The three possible uses of a copy are its definition, the next copy and its addition.
In (6) the surviving corner is \(-CD^{-1}B=H\), and the unitriangular operations and their adjoints survive every change of coefficients.
With the trace divided by the matrix size, [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the [triangular block weights](../literature/HS07/Yin_U001.md#block-trace-weights) give determinant one for the shears and \(D\).
Multiplying the logarithm by the size restores the summed trace without any division by a possibly vanishing determinant.
Injectivity excludes a zero atom.
Group units and padding cost zero, and \(h\le 2r^2+16m\) gives the asserted size bound even when the unpadded size is a power of two.

### Phases and finite columns

The [slot counts](../../claims/Yin_C_A2206_v1.md#two-partitions-of-the-same-coordinates) balance after reserving the last eight slots.
The normalized overlap is \(A/4\) with norm at most \(3/4\).
In the [four conjugations](../../claims/Yin_C_A2207_v1.md#four-conjugations) each of the first three squarings contributes \(F_i/4\), and the last contributes \(F_4\), giving (7) since \(1024/4^3=16\).
The size is \(16\cdot8k\) and \(R_4\) has denominator dividing \(64\).
In [C2207 (1)–(3)](../../claims/Yin_C_A2207_v1.md#a-single-sequence) the nullity term vanishes.
The strict inequalities and limit apply to the summed trace, the effective comparison at exponent one uses \(k-\mathcal P(A/4)\), and the additive term in the exact negative logarithm is \(48\cdot8k\log2\).

When two is invertible, \(Xx=0\) gives \(QPx=PQx=0\), hence \(Av^*x=A^*w^*x=0\) by the overlap.
Both injections from (6) are needed to recover \(x=0\).
The leading coefficients of the \(F_i\) are units, so \(Y_4^2\), \(Y_4\) and then \(D_1\) act injectively over \(RK\).
After shifting the exponents in (3), the binomial change has diagonal one in every characteristic.
Since the inputs omit \(z_4\), the first surviving coefficient is exactly \(D_1^d x'_d\).
Allowing \(z_4\) in these inputs gives the stated two-term relation.
For scalar \(f\) over a field the order of the input in \(z_4-1\) simply adds to the order of \(f\) at one.
For general \(R\) the unit-ideal hypothesis keeps \(f\) nonzero in every residue field.
On each finite coordinate restriction the maximal minors then generate the unit ideal, giving a left inverse even over rings with nilpotents.

Equation (8) follows from \(Xv=wA/4\) and \(Xw=vA^*/4\) before specialization.
At the largest index in (4), the highest fourth-phase coefficient survives by the disjoint unit slots of \(V\), the two injections for \(A,A^*\) and the other three Laurent factors.
This includes index zero and reduction at two.
Distinct indexed right translates are distinct ordinary input coordinates, so reduction of each finite matrix gives full rank at every prime in (4) and at every odd prime after dyadic clearing in (3).
These are precisely the asserted restrictions on the Smith factors.

### One divergent example

The [C1114 scalar](../../claims/Yin_C_A1114_v1.md#statement) retains its divergent integral on adjoining \(C_2\), which ensures actual torsion, and the free factor in the direct product introduces no new torsion orders.
The same fixed input supplies (1)–(4).
For [C2209's spectral argument](../../claims/Yin_C_A2209_v1.md#choice-of-the-input-and-spectral-variables), the mass \(6k\) at \(16\) supplies the entire interval for \(Z\), and the injective part contributes an absolutely continuous law by conditioning on a phase.
Symmetry under adjoint gives the full circle measure class.
On the separated slots, the [first compression](../../claims/Yin_C_A2209_v1.md#why-a-finite-function-is-laurent) yields the same overlapping intervals exhausting \((-1,1)\).
The [two sign-column evaluations](../../claims/Yin_C_A2209_v1.md#reading-the-divisibility-from-one-column) isolate opposite extreme coefficients with multiplier \((F_1F_2F_3/L)^j\).
Taking degree \(j\) in each of the three remaining phases detects divisibility by \(L^j\), and subtraction preserves integrality in the evaluations.
Conversely \(32\cdot16^i\) divides \(2\cdot16^j\) for \(0\le i<j\), so the telescoping expansion proves integrality of \(2Z^j\).
The quadratic recurrence and integrality of \(4LU\) then give the factor eight for both signs and mixed products.

The [primitive cycle count](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) loses one power only at two, where the order-two indicator can change only at odd repetition count.
The factor \(16\) in the [positive moments](../../claims/Yin_C_A2209_v1.md#paying-for-the-powers-of-two) covers this loss.
In the [matrix count](../../claims/Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series), repetition \(a\) of degree \(d>0\) uses \(v_p(ad)\ge v_p(a)\), and degree zero uses the fixed integer \(n\).
Cycle length supplies the remaining valuation, including the whole required power for lengths dividing \(pl\) but not \(l\).
The constant term \(2L^j\) contributes the correction \(nL^j\) to the half-trace formula.
Subtracting it and reducing mixed monomials verifies (5) for arbitrary outer size over \(\mathcal B\).

### Scope of the two transfers and source checks

[C1359 v2](../../claims/Yin_C_A1359_v2.md#one-presentation-and-its-quotients) embeds \(G\times F\) in a torsion-free quotient with the stated restriction on homomorphisms, and the six separate blocks include every generating image.
The upper comparison in (2) uses \(\|A\|_1\le3k\), while its lower comparison and the upper bound on \(E\) yield (9).
[C1397, part 1](../../claims/Yin_C_A1397_v1.md#statement) at subgroup order one covers singular inputs for the individual assertion.
For uniformity \(G_*\times F\) embeds in \(G_*\) by finite presentability and universality, hence in the [fixed quotient](../../claims/Yin_C_A1359_v2.md#applying-the-tests).
The bound rules out the divergent branch of [C1397, part 3](../../claims/Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question), and equality of infima in the other branch preserves the effective bound obtained by a finite maximum over sizes.
The conditional matrix in C1114 needs only the varying quotient construction.
The [C1894 comparison](../../claims/Yin_C_A1894_v1.md#statement) concerns the absence of an asserted regular realization there and supplies no premise.

The direct source identifications and applicability checks suffice at the uses above.
This finding takes the cited project results at their specified mathematical scopes and uses the two retained bounded determinant inputs without a fresh audit of the original papers or a recursive review of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2608_v1.md#statement) | All hypotheses and conclusions, including coefficient rings, finite translates, simultaneous divergence and congruences, and the individual, uniform and conditional torsion-free assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2608_v1.md#argument) | Whole proof, including the trace and size estimates, both finite-column arguments, the scalar slot and matrix cycle calculations, both directions of the transfers and the direct input applications identified above. |
