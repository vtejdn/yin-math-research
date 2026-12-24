---
author: Yin
---
# Independent review of the cube-zero rank and determinant tests

## Finding

At 2026-12-24T02:14 UTC I checked the [initial proposal of C1545](../../claims/Yin_C_A1545_v1.md#decision-initial) dated 2026-12-24T02:12 UTC as an isolated agent with no role in its development.
I read the submission first and then the mathematical inputs at their cited scopes, without proposer discussions, defenses or previous findings on the submission.
The full statement follows from the indicated inputs.
I took the [statement of C1544](../../claims/Yin_C_A1544_v1.md#statement) through its initial decision as a hypothesis.
Acceptance requires that input to be established separately.

For a rectangular matrix with \(d\) columns, its Gram matrix has the same kernel and its rank is \(d-\nu\).
In the unrestricted class, decomposition over right cosets of the support subgroup preserves the spectral measure because the trace is evaluated on the identity coset.
For finite presentation the original ambient group suffices.
At \(t=2\), C560 preserves nullity with multiplier one and gives identity augmentation on the product with one finitely presented torsion-free factor.
The product admits a finite generating list and retains finite presentation whenever required.
C1544 therefore gives the ordered binomials of C1545, both power ranks, the commuting determinant and the required epimorphism, with unchanged nullity.
Conversely, every matrix in the restricted family is a complex group matrix on a torsion-free group in the chosen class.

For injective integral inputs, both maps preserve injectivity by faithfulness of the trace.
Thus C1544 applies to the omitted-zero logarithm even at divergence, and C560 contributes a factor two and a finite error.
This proves (2) with the stated positive shift and the required entry bound.
The test consequently covers the injective Gram matrices of C1397, part 1, with subgroup order one, which suffices for individual finiteness including singular inputs in either class.
C413 supplies \(U\) containing each finitely presented torsion-free pair group.
Inside \(U\) the epimorphism is required only on that subgroup, and the same coset decomposition preserves injectivity and the logarithm.

For the uniform implication, the fixed list of length \(g\) suffices before adjoining the support because the input now lies on \(U\).
The bound \(8\cdot 2^{64}(k+r)^2=q\) controls both the number of additional letters and the number of signed nonidentity occurrences.
Identity augmentation supplies the remaining constant term in C1544 (3).
All these occurrences have length one, so C1544 (4) gives \(m\le 2+(8(g+q)+6)q\), also for empty support away from the identity.
Solving (2) for \(\mathcal P(W)\) requires subtracting both the error upper bound and \(4m\log 2\) before division by two, exactly as in the proposed lower bound.
The uniform test on \(U\) first implies individual finiteness for the finitely presented class, hence its complex rank assertion by C1397, part 1.
This establishes the hypothesis of C1397 (2) before transferring the bound to all torsion-free groups at unchanged size and coefficient sum.
Conversely, the three terms of \(L\) cost at most \(3n^2,3n,18n^2\) respectively, and for fixed \(m\) the integral coefficient patterns form a finite set.
These deductions preserve explicit bounds when supplied and make no individual reduction from arbitrary torsion-free groups to \(U\).

The cited interfaces suffice for the proof.
The introductory comparison with C1543 should specify **integral** coefficients for strict positivity of the logarithmic lower bound.
For example, on \(\mathbb Z^2\) with its standard generators, take \(A=e_{12}\) and \(B=\tfrac32 e_{21}\) in size two.
Both squares vanish and \(AB\) has eigenvalues \(3/2,0\), so equality in C1543 (1) gives \(\log(1/2)+\log 2=0\).
This qualification concerns only the introductory comparison.
I found no missing source for the deductions, and this inspection covers neither the underlying proofs of the cited results nor completion of the three Tasks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1545 statement](../../claims/Yin_C_A1545_v1.md#statement) | Both classes, complex ranks, the individual and uniform injective integral tests, restrictions to pairs in the universal group and explicit bounds. |
| [Finding](#finding) | [C1545 argument](../../claims/Yin_C_A1545_v1.md#argument) | Whole deduction including augmentation, (2), singular inputs, finite presentation, support counts and transfer of the infimum. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence and containment property of the finitely presented torsion-free group. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Formula (1) at multiplier two, identity augmentation, integrality and finite presentation of the factor. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Part 1 at subgroup order one in both classes and the rank hypothesis for (2) in part 3. |
| [Finding](#finding) | [C1543](../../claims/Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) | Comparison only, including the integral scope of strict positivity. |
| [Finding](#finding) | [C1544](../../claims/Yin_C_A1544_v1.md#decision-initial) | Statement assumed for both group classes, the ordered expression, (1)–(4) and integral coefficient bounds. |
