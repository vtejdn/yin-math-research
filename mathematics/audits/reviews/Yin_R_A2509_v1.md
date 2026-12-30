---
author: Yin
---

# Divisibility and image bounds for scalar Gram multipliers

## Finding

At 2026-12-30T10:10 UTC an isolated agent independent of proof development reviewed the whole statement and argument of C2531 v1.
The agent received the fixed mathematics, its specified inputs and the review instructions, with no development discussion, author defense or prior verdict on this proof.
I find the assertions proved at the stated scope, including the conditional implication for torsion-free groups.
Existence of the proposed strings and completion of A0006 remain open in this argument.

### Signed steps

For nonzero selfadjoint \(B\), faithfulness excludes a zero power.
The coefficient valuations of the powers are superadditive and the operator norm bounds every entry on group basis vectors.
Clearing denominators thus gives both bounds in (6) and a finite limiting rate.
The two factorizations with one extra power of the Gram matrix give opposite rate inequalities, since the two outside factors cost only a fixed valuation independent of the exponent.
At \(1\le j\le m<n\), selfadjointness of \(X_j\) gives commutation with \(T_j,T_j^*\), hence \(PQ=QP=X_j^2\).
Both factors are nonzero.
The character on the support subgroup preserves the valuations and exchanges the two signs, so the Gram rate comparison gives \(u(Q)=u(P)\).
Consequently \(2u(X_j)\ge 2u(P)=2u(X_{j-1})+2d\).
With \(q_0=q^2\) the denominator terms in (6) cancel and leave \(2\log_p(qL)\).
If \(X_i=0\) for \(i\le n-2\), the next matrix is \(I\), contradicting its sign at the identity.
This accounts for \(m=n-2\), including \(n=2\), without imposing a sign or selfadjoint square at the terminal index.

### Integral images and infinite strings

An image preserves (1) and cannot increase the coefficient bound.
In C2529 the odd trace argument applies to each integral image with positive \(I-T^2\).
The skew part pairs the two singular laws on its support, while discreteness of the odd traces and polynomial density give symmetry away from the endpoints on its kernel.
This gives equal laws off \(\ker X_i\) even when the image trace changes.
On \(\ker X_i\) the two complementary idempotents give a bounded direct sum, with rank \(m_{i+1}-m_i\) for \(A_i\).
The injective restrictions extended by the identity satisfy the multiplicativity hypotheses in C513, including for logarithm \(-\infty\).
The extension adds zero to the logarithm.
Scaling the Gram matrix contributes \((k-m_{i+1})\log c\) before halving, giving (8) with the summed trace.

Under \(D(H)\) all terms are finite and the endpoint and kernel bounds together cost at most \(2k\log L\).
If \(A_i\ne0\), the first \(i\) ranks from level one are each at least \(1/L^2\) by nesting and the integral sum of squares.
Thus \(i\le M\), also after restarting on an interval.
The trivial group satisfies \(D\) since the product of the nonzero squared singular values of an integer matrix of positive rank is a positive integer by the characteristic polynomial.

With zero traces the dimensions double at each step and boundedness forces every kernel to vanish.
Iteration then bounds each logarithm above by \(k\log L+rk\log(c)/2\) for every \(r\ge1\).
For arbitrarily long torsion-free strings with the stated uniform bounds one can fix the size on a subsequence and stabilize the integral arrays and word equalities level by level.
Clearing the fixed scalar denominator makes (1) a finite coefficient test at each level.
Eventual word equality preserves torsion-freeness by testing each power and its base.
Restricting a single \(A_j\) to its support subgroup preserves injectivity and the logarithm by right cosets, and lifting the finitely many labels gives one fixed template for the second question.

### Arithmetic conclusions

The two Gram laws agree by the zero trace case of C2529 and equality of the laws for adjoints.
For \(p=2\), the bound \(v_2(Q_i^2)\ge1\) gives \(v_2(Q_i^4)\ge2\).
Using commutation, the successive lower bounds for \(X_i^2,X_i^4,X_i^8\) are \(1,4,10\) from levels \(1,2,3\) respectively.
Hence \(P_j^{8l}\) has valuation at least \(18l\) from level four, whereas augmentation bounds the valuation of \(Q_j^{8l}\) by \(16l\) for \(j>M\).
For odd \(p\) the corresponding bounds are \(8l\) and zero.
The linear gap persists on dividing by \(8l\) and taking limits, excluding the sign character.

The identity \(T_j^2=(T_j^*)^2\) gives \(NQ=PN\).
Removing the common \(p\)-power from \(Q^{8l}\) leaves a primitive column modulo \(p\), and moving \(N\) through the power supplies (5).
Expansion uses \(16l\) factors of coefficient sum at most \(k+K\).
A nonzero finitely supported kernel vector would yield a nonzero integral one by rational elimination.
The relations \(NT_j=-T_j^*N\) and \(NT_j^*=-T_jN\) show that \(\ker N\) reduces \(T_j\).
There \(T_j\) is a selfadjoint contraction with no endpoint atoms by injectivity of \(X_j\).
Its powers tend strongly to zero there, so integrality forces eventual vanishing on that vector and selfadjointness gives vanishing after one application.
Then the integral \(X_{j-1}=cP\) acts by \(c\) on the vector, contradicting discreteness under iteration.

In the stated images C2529 gives constant odd traces \(e\), with \(e=k\) forcing full kernel for \(I-T\).
Thus \(s=1+v_p(k-e)\) is defined.
The square congruence gives \(T^{2p}=I\bmod p\), and successive binomial lifts give (9) for odd \(p\).
The nonidentity class sum \(k-e\) survives modulo \(p^s\).
For paths of lengths \(p^{s+1}\) and \(p^s\), full rotation orbits vanish modulo \(p^s\).
Shorter orbits consist of repetitions, counted once per based shorter path with unchanged sign.
The first calculation gives invariance under the power map, which therefore permutes the finite support since each surviving coordinate has a predecessor there.
The second gives a representative that is a \(p\)-th power and bounds the support size, hence the cycle length, by \(K^{p^{s-1}}\), including \(s=1\).

### Sources and limits

The cited C513 passage supplies the determinant theorem for the extended bounded injective factors.
The [Bass trace convention](../literature/Bas76/Yin_U001.md#universal-trace-convention) and [power operation](../literature/Bas76/Yin_U001.md#scalar-nilpotents-and-actual-application-boundary) match the attribution.
The prime-power calculation is proved locally.
I found no missing source input in the argument and did not re-audit the original literature or assess the background search.
C2074, C2182, C2194 and C2216 serve only for comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2531 statement](../../claims/Yin_C_A2531_v1.md#statement) | All hypotheses, quantifiers, bounds, images and conditional consequences. |
| [Finding](#finding) | [C2531 argument](../../claims/Yin_C_A2531_v1.md#argument) | Whole proof, including the dyadic estimates, finite support kernel test and class congruences. |
| [Finding](#finding) | [C2529 statement](../../claims/Yin_C_A2529_v1.md#statement) | Single integral square and two singular laws. |
| [Finding](#finding) | [C2529 argument](../../claims/Yin_C_A2529_v1.md#argument) | Odd traces, kernel splitting, corner extension, finite string limit and subgroup restriction as used here. |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ordinary determinant multiplicativity and the injective omitted-zero convention. |
| [Finding](#finding) | [C2074 scalar comparison](../../claims/Yin_C_A2074_v1.md#why-a-scalar-selfadjoint-substitute-fails) | Scalar \(1/8\) and the selfadjoint special case. |
| [Finding](#finding) | [C2182](../../claims/Yin_C_A2182_v1.md#statement) | Comparison with the three conditional moments. |
| [Finding](#finding) | [C2194](../../claims/Yin_C_A2194_v1.md#statement) | Comparison with rational moment and rank hypotheses. |
| [Finding](#finding) | [C2216](../../claims/Yin_C_A2216_v1.md#statement) | Comparison with finite conditional laws. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the conditional counterexample to both torsion-free bounds. |
