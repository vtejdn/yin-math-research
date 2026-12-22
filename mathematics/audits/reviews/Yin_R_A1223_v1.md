---
author: Yin
---

# Independent review of the congruence test for loss of rank

## Finding

At 2026-12-22T13:22 UTC I reviewed the full [statement](../../claims/Yin_C_A1272_v1.md#statement) and [argument](../../claims/Yin_C_A1272_v1.md#argument) of C1272 v1 for Yin as [registered at 2026-12-22T13:18 UTC](../../claims/Yin_C_A1272_v1.md#decision-initial).
I worked in a separate Codex context outside proof development.
I received the fixed claim, the applicable rules and human scope, with access to the named inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I formed my initial findings from the claim and the mathematical inputs before consulting the reviews of the dependencies cited below.
I received no proposer discussion, defense or earlier review of C1272.

The argument proves (2)–(5) under (1) and the conditional conclusion (6).
I found no unresolved mathematical step.
The test requires a fixed positive rank gap.
It provides neither a family violating the bounds nor a single divergent torsion-free evaluation.
This review makes no Task completion judgment.

### Uniform comparison and a common polynomial

Condition 4 of [C1029](../../claims/Yin_C_A1029_v1.md#marked-groups) is exactly (1).
The upper bound for a fixed integral matrix holds for every \(j>i\) once \(i\) is sufficiently large.
Lower semicontinuity first with \(i\) fixed and then as \(i\) tends to infinity gives the comparison with the second factor fixed at \(G\).
The recovery of the limiting coefficient field and the passage to uniform ranks in [R988](Yin_R_A0988_v1.md#finding) apply to this marked limit without an assumption on membership in the family or on rank denominators.

For [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the equations \(y=A^*w\) and \(A^*(Ay-v)=0\) put \(y\) on the initial support and specify \(Ay\) on the final support.
They give precisely \(A^\dagger v\) with witnesses on affiliated columns, even at singular specializations.
Using a shared input and separate witnesses for each coefficient gives all outputs of \(X(z)\).
The kernel of \(C\) on \(\ker S\) is the kernel of the stack, giving the rank difference as checked in [R791](Yin_R_A0791_v1.md#finding).
Both word matrices have fixed dimensions and support bounds.
Their two uniform errors from condition 5 of C1029 bound the error in (7) for every \(z\), with no bound on its coordinates.

The affiliated algebra is a complex unital algebra with normalized scalar rank and summed matrix rank.
The variables are central and occur polynomially, so [C1022 (2)](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) applies without the simplicity hypotheses of its first assertion.
I checked the interpolation inequality with [R981](Yin_R_A0981_v1.md#polynomial-sublevels).
The filtration gives a triangular compression with copies of the matrix at the chosen point on the diagonal, whereas evaluation at a basis of point functionals bounds the rank from above by the sublevel times the larger polynomial space dimension.
A strict excess would force exponential growth in a filtration of polynomial growth.

Noetherianity gives finite equations at each grid level.
At an algebraic tuple, the expansion in a basis over \(\overline{\mathbb Q}\) vanishes exactly when every component vanishes.
The determinant for each nonzero component \(f\) is nonzero because multiplication by \(f\) is injective over the polynomial ring and remains so over the rational function field.
At an algebraic zero the row of basis elements annihilates this multiplication matrix.
At a rational point where \(f\) is nonzero the specialized multiplication is by a field unit.
Clearing denominators thus preserves every required zero and separates that rational point.
A whole-space sublevel needs no separating equation, and an empty sublevel allows the constant one.

When the error in (7) is less than \(\delta/4\), every eligible \(x\) satisfies \(r_G(X(x))<r_G(X(y))-\delta/2\).
A single grid level between these ranks works simultaneously for the entire low set, and one component nonzero at \(y\) suffices for that level.
For an empty low set the constant one works.
The finite union is independent of \(y\) on this tail.
Choosing one counterexample for each initial segment of the countable polynomial list would give a subsequence of markings with all word relations eventually stabilized.
Its finite list is contained in every sufficiently long segment, contradicting the chosen failures.
This proves the family quantifier.

### Divisibility, eigenvalues and residuals

For the fixed \(s,y\), the same \(b\) gives \(b(y)/q\in\overline{\mathbb Z}_{(q)}\) for each successful \(q\).
Clearing a denominator prime to \(q\) gives a rational algebraic integer and hence an integer.
This proves divisibility by the full modulus, including all prime powers.
The least common multiple divides \(|b(y)|\), bounded by \(C(2+\|y\|_\infty)^D\) for the maximum total degree \(D\) and the maximum sum \(C\) of absolute values of coefficients over the finite list.

For (4) the rank at zero equals the square size.
At \(a/\lambda\) for nonzero algebraic \(\lambda\), scalar multiplication identifies the rank deficit with the stated kernel dimension.
Writing \(c=b(0)\ne0\) and \(l=\deg b\), the equation has leading term \(c\lambda^l\) and coefficients of \(\lambda^{l-j}\) integral over \(\mathbb Z\) in \(\mathbb Q(a_1,\ldots,a_p)\) for \(1\le j\le l\).
After scaling, the coefficients for \(c\lambda\) acquire factors \(c^{j-1}\).
The finite module argument proves transitivity of integrality and the original polynomial bounds the relative degree by \(l\).
The finite product and maximum in the claim therefore work for every weight tuple, including the trivial conclusion at \(\lambda=0\).
For rational \(\lambda\), integrality of \(N\lambda\) makes it an integer, so the reduced denominator divides \(N\).
For a bounded number of occupied pairs at fixed size there are only finitely many entry placements, using a fresh letter per pair and zero coefficients for unused slots.
The same conclusion holds under (1) for these markings.

In (5) the base vector contains precisely the given coefficients and zeros.
Changing only the last coordinates by \(-q\) times the coefficients of \(T\) keeps the required congruence and gives the prescribed second stack.
The lower bound for the first stack remains necessary when \(Y-qT=MV\), which gives the second bound by factorization through \(V\).
An error of at most \(\epsilon\) there leaves the fixed gap \(\delta-\epsilon\).
The least common multiple concerns one marking and one base vector, including any extra letters used to represent long sums.
For each nonidentity \(u\) in a torsion-free group, invariance along infinite orbits gives zero kernel for \(1-u\) and its adjoint.
The affiliated inverse therefore gives the stated telescoping identity, with no interchange of different factors.

### Fixed matrix and logarithm

Failure of uniform control forces failure of (1) for a single integral test.
Reduced words give marked convergence along the pairs, and the Gram matrix has the same kernel as the test.
If the input width is \(n\), the positive square matrix has size \(n\) and its spectral measure has mass \(n\).
The square of the sum of absolute values of the original formal coefficients bounds its norm, even when letters coincide after evaluation.
Fixed moments converge by stabilization of the word traces, giving weak convergence on a common compact interval.
Lower semicontinuity of the positive mass forces a positive rank excess on a subsequence.

For each fixed \(0<t<1\), the continuous cutoff at zero captures at least the limiting kernel mass in the limit.
Subtracting the actual kernel mass leaves at least \(\eta/2\) in \((0,t]\) eventually.
For a common norm bound \(M\ge1\) the omitted-zero logarithm of the Gram matrix is then at most \(n\log M+(\eta/2)\log t\).
Taking the upper limit before sending \(t\) to zero proves (6).
With integral rational ranks in the pair groups, [C815 part 3](../../claims/Yin_C_A0815_v1.md#statement) and [R768](Yin_R_A0768_v1.md#fixed-minor-and-logarithmic-loss) apply to this convergent sequence over \(\mathbb Q\).
They supply a further subsequence and a fixed integral square minor of an auxiliary matrix on the stated word subgroups.
This minor is injective in the approximants and singular at the limit, with no integrality assumption at the limit.
The reduced word criterion preserves torsion-freeness of the pairs.
Their fixed template has bounded coefficient sum, so this conditional conclusion would violate the corresponding uniform bound in A0006.

### Source coverage

I found no unresolved source issue at these uses.
I reused the [relative inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [affiliated Sylvester rank](../literature/JZLA20/Yin_U001.md#rank-and-closures) at the scopes above.
For the polynomial ring in finitely many variables over \(\mathbb C\), [F0091](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) cites The26b Section 10.31, with the exact finite type lemma identified as Tag 00FO in [R981](Yin_R_A0981_v1.md#source-coverage).
For uniform polynomial approximation I used the recorded [VV16, Theorem 3](../literature/VV16/Yin_U001.md#original-source-and-inspection) in one variable after rescaling the compact interval and extending continuously by endpoint values.
The integral approximation error is at most \(n\) times the uniform error.
I accepted these established inputs at statement and applicability depth without re-auditing their original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1272_v1.md#statement) | Full statement (1)–(6), including the common polynomial, all rank and size quantifiers, and the conditional torsion-free and injective conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1272_v1.md#argument) | Whole argument from the uniform rank comparison through algebraic separation, divisibility, specialization and logarithmic loss. |
| [Finding](#finding) | [C1029](../../claims/Yin_C_A1029_v1.md#decision-reviewed-two-factor-tests) | Condition 4 implies condition 5 for separate free factors and all complex coefficients on fixed supports. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite equations on affiliated columns and the rank of the projected solution space in (1). |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Part (2) for commuting central variables over the complex affiliated algebra. |
| [Finding](#finding) | [F0091](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity of a polynomial ring of finite type over a field. |
| [Finding](#finding) | [C815](../../claims/Yin_C_A0815_v1.md#statement) | Part 3 for the pair groups under integrality of their rational ranks, with no assumption at the limit. |
