---
author: Yin
---

# Independent review of the lifted marker formulas in C1906 v1

## Finding

My review of [C1906 v1](../../claims/Yin_C_A1906_v1.md#decision-initial) at 2026-12-26T04:42 UTC identifies a gap in the proof of (13) in the proposal dated 2026-12-26T04:39 UTC.
I reviewed the entire statement and argument as an isolated agent for Yin, with no role in their development.
I formed my finding from the fixed formulas, the relevant Task contract and the mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, author defense or prior verdict on the candidate.

### The missing inverse calculation

In the [column calculation](../../claims/Yin_C_A1906_v1.md#the-column-shift), the vanishing of \(p_1[0]\) forces \(Q_1[0]=0\).
In (3) the multiplier in \(U_1\) is \(1-Q_1\), so the constant evaluation is
\[
               U_1[0]=1-V_1 C_1,\qquad
               C_1=\sigma\big(a'_0 Z+a'_1(1-Z)\big).
\]
Every letter of \(C_1\) has \(\rho\)-height zero.
Even with independent lifts, augmentation of this group-ring expression gives \(1\) for \(C_1\) and \(0\) for \(U_1[0]\), ruling out the asserted value \(U_1[0]=1\).
The adjoint expression has the same defect.
The zero factors on either side of the inverse in \(W_1[0]\) do not license evaluating the inverse or dropping its auxiliary equation.
Consequently v1 does not justify the unit hypothesis of (11) at these nodes or their contribution to (13).

The needed estimate is a lower bound of zero for the full logarithm of each such constant pivot, including the reversed products in the adjoint expressions.
The row height from \(V_1\) on the \(\rho\)-kernel is available for this purpose.
It maps a lift of \(V_1\) to one and vanishes on the letters of \(C_1\).
Thus C513 (2) applies with constant coefficient one in this additional height, using the negative height for the reversed signed products.
This identifies a way to resolve the gap.
The finding concerns v1 alone and supplies no independent acceptance of a repair.

### Checks of the other steps

The two reference words for \(2B\) have distinct images by (1), also after inversion.
Their lifted ratio and the lifts of \(u_{00}\) and \(z\) have infinite order, so the circle means give the stated logarithms, including the cost \(-\log 2\) of each factor of \(1/2\).
In (9) at most one word of \(2Q_0\) can be trivial.
In that case \(1-Q_0\) is half a difference with a nontrivial word.
Otherwise each \(1-\operatorname{Re}u=|1-u|^2/2\) has logarithm \(-\log 2\).
Concavity on the regularized segment gives the same lower bound for the mean.
Removing its positive square roots leaves a factor \(1+iH'\) with absolute value at least one.
Upper semicontinuity under norm convergence gives (9) in the required direction.

The construction in C347 adds identity pivots for intermediate outputs and the entire preceding system for an inversion.
Shear elimination therefore counts the logarithm of each inverse argument exactly once in (10), using summed trace.
For (11) the polynomial systems specialize entrywise before elimination.
Starting with the innermost inverse arguments, C513 (2) lifts invertibility of each constant system and its auxiliary block to the actual system.
This proves (11) subject to the specified constant units.
No assertion about a constant coefficient map on arbitrary affiliated inverses is needed.

In (12), \(D=(1-T_-)t\) gives the displayed order of multiplication and preserves the pivot logarithm whenever \(D\) is a unit.
The constant \(-T_-t\) costs at most \(2\log 2\) by (9) and the \(p_{00}\) calculation, with the same law in the subgroup.
The two central column letters have total degree zero even for distinct lifts.
The explicit positive \(t\) then kills the constant of every copy of \(p_1\), including those in the adjoint.
The occurrence \(U_0=1-T_+\) has constant one.
The constant \(J_1\) is \(1-V_1\) of logarithm zero, and \(J_0\) has the claimed lower bound by its own shift height, with signs reversed for adjoints.

Subject to the missing \(U_1\) step, the read labels vanish and each remaining selector is \((1-z)^{-1}=-(1-w)^{-1}w\) for \(w=z^{-1}\) at that occurrence.
In the preimage of the indicated direct product the negative \(z\)-height is defined independently of the discarded stable letters.
In a term containing the one allowed \(z'\), the factor \(wXz'=(wXw^{-1})(wz')\) lies in the logarithmic ring of the height kernel, even when \(X\) uses address inverses.
Other terms retain positive degree.
The inverse arguments \(1-w\) have logarithm zero at both evaluations.
The vanishing of \(P,Q\) gives (14), whose nonidentity terms have positive \(S\)-height even with entrywise lifts.
This gives the claimed lower bound for \(B_*\).

Taking the actual Gram product after lifting ensures that the specialized output is again a Gram product.
For a vector in the stack's spectral space up to \(s\), projection to the first block bounds the norm of its \(B_*\)-image by \(s\) times the input norm.
The first block agrees there with the closed operator \(B_*\) by closure from the common domain.
Projection onto the corresponding low spectral space of \(|B_*|\) is therefore injective on that input space.
Polar decomposition gives the trace comparison, and clipped logarithms give the factor of two for the Gram product.
This includes the empty choice of tests.
With (13) justified, the distinct scalar inverse equations give \(N_B+2N_1\le M\), so scaling adds enough logarithm for (8).
Counting absolute coefficients before collecting words gives the uniform norm bound for fixed formulas and denominator.

### Scope of the inputs

I checked C513 (2) and the matrix logarithm conventions against [R456](Yin_R_A0456_v1.md#finding), and checked the algebraic construction of C347 directly.
Only the latter's equations are used, independently of its bounded sofic Brown measure statement.
I compared the C491 instructions and C1114 stack with [R433](Yin_R_A0433_v1.md#finding) and [R1068](Yin_R_A1068_v1.md#finding).
The first lists use subtraction and division by two for the scaled indicators, with the extra \(h_z\) in the permutation update.
The second lists read labels and their adjoints on the reference corner, with one left selector per instruction type.
The HNN embeddings preserve the original address and cyclic subgroup.
Combining the adjacent shifts \(S^{-T}S\) gives the specified single label on the reference group.
The modified upper left entry, five blocks of size three and four optional tests agree with the indicated template for the \(C_2\) choice.
The reviewed reference estimates do not establish any inverse calculation for arbitrary lifts.

For an injective \(Y\) satisfying (8), integration on \((0,e^{-t}]\) bounds \(t\) times its spectral mass by \(M\log^+(qC_*)-\ell(Y)\).
At \(t=cP_j\) the reference bound C1114 (6) would force growth at least proportional to \(P_j^{9\cdot10^{-10}}/(1+\log P_j)^{C_1}\), which diverges.
I found no other obstruction to the conditional argument.
This review covers neither arbitrary lifts after collecting coefficients nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1906_v1.md#decision-initial) | Fixed proposal of 2026-12-26T04:39 UTC and its four direct inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1906_v1.md#statement) | All reference and lift hypotheses, formulas, optional rows, estimates, trace convention and tail comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1906_v1.md#argument) | Entire proof through (14), including the false constant evaluation of the second power pivot and its consequences. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Matrix logarithmic ring, subgroup laws, units, shears and polynomial inequality (2) with logarithmic coefficients. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Auxiliary equations for sums, products and inversions, without spectral or sofic assumptions. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Address formula, instruction types and order, time permutations, two shifts, selectors and matrix entries. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Reference group embeddings, modified stack and tests, Gram linearization and pre-interval estimate (6). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, coefficient norm and the scope of the two lower-bound questions. |
