---
author: Yin
---
# Arithmetic bounds for ordered block selections in C1540

## Finding

At 2026-12-24T01:58 UTC I independently checked the full statement and argument of [C1540 v1 as submitted](../../claims/Yin_C_A1540_v1.md#decision-initial) dated 2026-12-24T01:55 UTC.
I had no role in the proof development and received the proposal in isolation, then read the mathematical inputs at their uses.
I saw no development discussion, author defense or earlier review of this submission.
The deduction is valid assuming [C1539 v1 (1)–(3)](../../claims/Yin_C_A1539_v1.md#statement).
I took those assertions as hypotheses at the initial decision, without reviewing their proof.
The other cited results were checked for applicability at the indicated interfaces.
This finding covers neither the underlying proofs as a chain nor completion of a Task.

### The two copies and the reference ranks

Testing the trace formula [C1533 (5)](../../claims/Yin_C_A1533_v1.md#commuting-copies) against all of \(M\) gives the product conditional expectation for the \(2b\) coordinates.
Taking adjoints leaves the individual generated algebras unchanged.
In each central corner the absolute values of an operator and its adjoint have the same tracial distribution, so the scalar parameter is conjugated.
Conjugating polynomial coefficients preserves the monic tests including their value zero at a root, the additional tests with exceptional value \(\log|w|\) at a nonzero root, and the unused weight at infinity.

Tensoring with the Haar factor preserves the conditional product formula by testing against elementary tensors.
For a central projection \(p\) of \(M_0\) the partial trace \(h\) over that factor belongs to \(Z(M)\) and has the same trace as \(p\).
For a fixed scalar parameter let \(X\) be the logarithm in the original copy.
Its positive part is bounded and the whole-trace test bounds its integral below, so \(X\) is integrable.
Thus \(\tau(p(X\otimes1))=\tau(hX)\) by truncation, and uniform approximation of \(h\) by nonnegative spectral sums transfers the unnormalized test to \(p\).
Iteration of [C1515](../../claims/Yin_C_A1515_v1.md#integrality-of-the-sections) supplies the group hypothesis over \(H\times\mathbb Z^b\).

Product Haar measure gives zero mass to proper polynomial zero sets by induction on the coordinates using a nonzero coefficient in the last variable.
Consequently C1512 at \(u\) and C1530 at \(T\) give the same maximum rank for each row or column prefix, since coordinate restriction preserves the coefficient ring.
C1539 (1) now gives the same \(\gamma\) for the two evaluations and full selected rank \(r\).
At rank zero both omitted logarithms and the weights vanish.

### The two rank comparisons and the logarithmic limit

For \(r>0\), \(e=V^*V\) and \(f=VV^*\), the identity \(B=eBf\) implies \((BV)(BV)^*=BB^*\), also for sections with diagonal copies of \(V\).
The arithmetic estimate applies to the sections of \(B\) before multiplication by \(V\).
The outside factors use only Gaussian integer group coefficients with inverse Haar powers, and the coordinate projections are integral.
The degrees paired at coordinate \(i\) sum to at most \((2m+1)d_i\).
The section rank is at most \(nr\), giving (2) with the stated sign since costs are nonnegative.

For both the sections and the separate specialization at \(x=1\), C1530 gives the scalar maximum in \(z,w\) at the doubled tuple.
C1512 bounds the rank at the dependent pair \(u,u^*\) by this maximum because the pair is central in the coefficient algebra.
The formal variable \(x\) stays unchanged in the reflected factor, so C1539 (3) at \(A_0\) gives (3) of C1540.
At \(x=1\) the reference product times \(V\) is \(|A_0|^{2m+3}\), of rank \(r\).
The corner bound forces the same rank for \(D(1)\).

In C1514 (1) the trace mass is \(r\), the section limsup is at least \(-r(2m+1)c\), and the limiting deficiency is at most \((2m+1)\gamma\).
Multiplication by \(\log s\le0\) gives the lower bound (4), including \(s=1\) and the constant polynomial case.
For fixed \(m,s\), bounded positive part and (4) force full corner rank almost everywhere on the circle.
The inner factors have rank \(r\) because the scalings are invertible.
After removing diagonal unitary phases, the reflected factor is \((R(s)P(T')K(s))^*\), so its positive singular law matches that of the other inner factors.
The [product inequality](../../claims/Yin_C_A1523_v1.md#products-of-equal-rank) applies since each consecutive subproduct must have rank \(r\).
Its upper bound on (4) forces both omitted logarithms on the right to be finite.
Division by \(2m+1\) removes the fixed outside contribution in the limit for each \(s\).
C1539 (2) then yields the claimed bound on \(EAF\), including nonnegativity at zero cost.
No exchange of the two limits is required.

The cited project results account for the substantive inputs to this deduction.
I found no missing source identification at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1540 statement](../../claims/Yin_C_A1540_v1.md#statement) | All ordered coordinate partitions, ranks, both logarithmic bounds and the zero-cost consequence. |
| [Finding](#finding) | [C1540 argument](../../claims/Yin_C_A1540_v1.md#argument) | Complete deduction from the cited inputs, with C1539 assumed. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Haar evaluation of each prefix and rank domination for the dependent pair at both uses. |
| [Finding](#finding) | [C1514](../../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Application of (1) to the corner with its inherited trace and bounded section deficiency. |
| [Finding](#finding) | [C1515](../../claims/Yin_C_A1515_v1.md#decision-reviewed-square-test) | Iteration of cyclic permanence for the reference group. |
| [Finding](#finding) | [C1523](../../claims/Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Application of the equal-rank product bound to the circle evaluations. |
| [Finding](#finding) | [C1530](../../claims/Yin_C_A1530_v1.md#decision-reviewed-central-tests) | Conditional products, reflected tests, enlarged center, degree costs and ranks. |
| [Finding](#finding) | [C1533](../../claims/Yin_C_A1533_v1.md#decision-reviewed-central-ranks) | Joint trace and conditional independence of the two commuting copies. |
| [Finding](#finding) | [C1539](../../claims/Yin_C_A1539_v1.md#decision-initial) | Application of (1)–(3) as hypotheses for the ranks, weights, section bound and exact limit. |
