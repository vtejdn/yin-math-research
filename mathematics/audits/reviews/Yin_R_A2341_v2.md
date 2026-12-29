---
author: Yin
---

# Recheck of the cyclic directions and the rank zero multiplier in C2371

## Finding

At 2026-12-29T16:04 UTC the isolated reviewer for Yin who performed the [first review](Yin_R_A2341_v1.md#finding) rechecked the [revised proposal](../../claims/Yin_C_A2371_v2.md#decision-initial) of 2026-12-29T16:02 UTC.
The reviewer participated in neither proof development nor repair.
I first reread the two objections and the unchanged checks in the first finding, then compared the fixed versions, read the whole revised argument and checked its uses of the six declared inputs.
No development discussion or author defense was supplied.
Both objections are resolved, and the complete argument supports the statement of C2371 v2.

### Recovery of directions

The [revised use of C2333](../../claims/Yin_C_A2371_v2.md#recovering-the-original-coefficients) allows the absorbed element to be a product of powers of several directions.
Telescoping cancels one factor for each one absorbed.
The surviving right factors use powers of input directions, and endpoint changes within the original abelian group preserve the required commutations.
After collecting double cosets, changes on the left lie in the abelian group \(N\) and those on the right lie in the current abelian lattice.
In (3) every absorbed nonidentity element belongs to \(N=\langle s\rangle\), so moving it through the endpoint gives an allowed conjugate of a nonzero power of \(s\).
This includes the first review's example \(s=uv\).
Finite-index splitting and integral rank reduction in C2332 and C2333 preserve the surviving powers and the length bound.
Direct division costs one extra factor, while division of \(s^j-1\) uses only an integral Laurent polynomial.
Each intermediate \((1-s)^jW\) lies in \(\mathcal A\) by stability under left translations.
Consequently iteration adds at most \(p\) factors and stays within the stated direction list, even when a surviving power is taken of a conjugate from an earlier step.

### The multiplier and the coset equation

At positive transverse ranks the [first review's checks](Yin_R_A2341_v1.md#checks-of-the-remaining-reasoning) of tensor division, splitting and lifting still apply.
At rank zero (5) now gives a finite list of left coefficients in \(R_N\).
The [new multiplier](../../claims/Yin_C_A2371_v2.md#removing-a-right-rank-with-an-ideal) \(B_0\) clears them all on the left, so \(B_0\sum_x f_x x\in\mathbb C G\) without moving any denominator through an endpoint.
Also \(B_0 E\in\mathcal E\) by linearity and left translation invariance.
Thus \(D_1 U\in\mathcal E\) for \(D_1=B_0D_0\), including the empty product case.
In the earlier example with \(D_0=1+2c\), the choice \(B_0=1-c\) gives \(D_1W=1+2c\).

The ring \(R\) is a domain and each nonzero element is invertible in \(U_N\) by the argument on a finite-dimensional torus in the statement.
Conjugation by \(s\) preserves \(R\), so the product \(D_*\) of the conjugates of \(D_1\) is also nonzero.
Removing the \(k\)-th factor from this product gives a left multiplier in \(R\) carrying \(s^k D_1 U\) to \(D_*s^k U\).
Consequently \(D_*(1-s)^p U\in\mathcal E\cap\mathcal A=\mathbb C G\).
Inverting \(D_*\) yields a finite coset expression for \((1-s)^p U\), whose individual components belong to \(\mathcal A\) by C2362.
For C2358 (4) take \(M=N\), \(Y=U\), \(D=D_1\) and all \(p\) phases equal to one.
The required tail follows from \(D_1 U\in\mathcal E\), and no nonzero power of \(s\) lies in \(N\).
Hence \(U\) is an integer sum of translates of those components, proving the criterion after addition of the lifts.

### Consequences and scope

The statement, common cutoff, commuting case, shift identities, both ideal tests and group examples are unchanged.
I reuse the first finding's checks of these parts.
The two ideal tests supply a nonzero ideal satisfying (4) in every indicated localization, so the repaired criterion gives \(Z\in\mathcal A\) for the normalized pair.
Recovery by (3) places \((1-t)^qT\) in the fraction space with the original weights.
It also belongs to \(\mathcal E\), so (7) makes it finite.
Division by the one cyclic power permits a second use of (7) on \(T\).
Both original primitives then belong to \(\mathcal A\), and (3) on the original equations restores their individual bounds and directions.
The power and conjugation identities now justify the infinite orders used in C2333's word tests without a further structural hypothesis on the receiving group.

The revised attribution to C2333 matches the actual intersection procedure.
I found no missing substantive source at the checked interfaces.
The earlier statement serves for comparison only.
This review accepts the fixed dependency results at their stated scopes and does not audit their full proof chains or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2371_v2.md#decision-initial) | Revised proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2371_v2.md#statement) | Both alternatives, coefficient and direction bounds, word tests, examples and both auxiliary results. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2371_v2.md#argument) | Whole proof with both repairs and the affected deductions rechecked. |
| [Finding](#finding) | [Prior statement](../../claims/Yin_C_A2371_v1.md#statement) | Comparison of unchanged hypotheses and conclusions. |
| [Finding](#finding) | [First review](Yin_R_A2341_v1.md#finding) | Original objections and independent checks of unchanged portions only. |
| [Finding](#finding) | [C2362](../../claims/Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Common cutoff, individual coset components and transfer. |
| [Finding](#finding) | [C2348](../../claims/Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Weak endpoint with zero first products. |
| [Finding](#finding) | [C2355](../../claims/Yin_C_A2355_v1.md#decision-reviewed-commuting-primitive) | Double cosets, coefficient localizations, splitting and recombination. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Subgroup calculus and separation on adjoints. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Intersection products, length and integral reduction, positive word tests. |
| [Finding](#finding) | [C2358](../../claims/Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Cyclic powers with the new unit multiplier and its tail condition. |
