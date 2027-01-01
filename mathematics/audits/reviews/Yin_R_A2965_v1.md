---
author: Yin
---

# Simultaneous weighted approximation and powers of one integral scalar

## Finding

At 2027-01-01T22:36 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2974 v1](../../claims/Yin_C_A2974_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules without prior verdicts or development discussions.
The argument establishes both assertions, including the three approximation classes and both choices of limit.

**Uniformity for a fixed invertible input.**
With the scale fixed as in [C2966](../../claims/Yin_C_A2966_v1.md#the-two-differences), let \(a=\|X^{-1}\|^{-1}>0\).
Then \(\|K_n-X\|\le(1-a/c^2)^{2n}\), and both regular matrices and all compressions have lower bound \(aI\).
For finite \(q\), [rounding in C2968](../../claims/Yin_C_A2968_v1.md#passing-the-bound-to-all-approximate-assignments) gives \(\delta=\|B-U^*A_0U\|_{2,D}\le2R(\xi+\|L-U\|_{2,D})=o(1)\).
The normalized half trace log of the single average changes by at most \(\delta/(2a)\).
For each tensor position [C2961 (8)](../../claims/Yin_C_A2961_v1.md#shifted-real-volumes) gives the same bound before division by \(N\), since the interpolated sum dominates \(aI\otimes Q\) with the weight included in \(Q\), even when \(Q=0\).
After replacement the relative log singular variable has mean zero and absolute value at most \(\log(R/a)/2\).
The [constant-path estimate in C2972](../../claims/Yin_C_A2972_v1.md#tensor-mixtures-with-arbitrary-correlations) thus costs at most \(\log(R/a)/(4\sqrt N)\) for every weight, independently of the order of the rounded unitary.
This proves (3) with no relation between the two limits and covers the endpoints.

**The two tails.**
By [positive congruence](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction), the small weight uses \(S^*S\).
Conjugating the complementary mixture by \(W\) replaces \(W\) by \(W^*\), hence \(S\) by \(S^{-1}\).
The two corrections to each positive part in (4) are subtracted from one another and each lies in \([0,h]\) for \(h=(\log 2)/2\).
The product bound following [C1312 (4)](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) applies to arbitrary matching factors, so division by \(D\) gives (5) for \((e^{-x}S)^{q-1}=e^{-(q-1)x}S^{-1}\), including \(q=2\).
Thus the second ordinary gain minus \(q-1\) times the first is at most \(qh+o(1)\).

**The scalar.**
Infinite order makes the \(k=2q\) cosets distinct, and the coordinate subgroup is free abelian of rank \(k\) with [product Haar law](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups).
Under \(s^{-1}u_i s=u_{i-1}\) the almost surely unique maximizing index advances by one.
At threshold \(lt\) the positive excess vanishes for the ideal levels.
For the inverse the law is reflected, and the excess above \((q-1)lt\) is \((k-q)lt\) on the wraparound event of probability \(1/k\) and zero elsewhere.
Each factor in the [binomial construction](../../claims/Yin_C_A2968_v1.md#scalar-tests-in-a-fixed-group) has denominator dividing \(8^d\), and the parenthesis lies between \(1\) and \(1+\sum_i(b^i-1)\).
Bounded convergence therefore permits one odd \(d\) at fixed \(b,k\) for all positive integer powers.
The common scalar cancels, and the two translated log errors together cost at most \(lt/(8q)\) in \(L^1\).
The regular difference is consequently at least \(lt/2-lt/8-qh\ge lt/4\).
Subtracting the ordinary bound and dividing by the sum \(q\) of the absolute coefficients yields (2) along every sequence before taking the infimum.
The two weights stay fixed throughout each such limit.
The bound \(Y\ge I\) gives the required join and nonnegative omitted logarithm, and any torsion element for torsion-free \(H\) would lie in the torsion-free kernel.

**Extrema and scope.**
The coefficient norm of the scalar is a fixed \(C>1\) depending only on \(q\), since its coordinates generate a copy of \(\mathbb Z^k\).
The integer part of \(\log M/\log C\) respects both budgets and gives a lower bound with slope \(t/(4q\log C)>0\) up to an additive constant.
For \(q>1\), choose \(N\ge n\) at each \(n\) large enough that \(\log(R/\kappa_n)/\sqrt N\) tends to zero.
Apply [C2973 (2)](../../claims/Yin_C_A2973_v1.md#finite-order-greater-than-one) for finite order or [C2972 (3)](../../claims/Yin_C_A2972_v1.md#all-binary-tensor-mixtures) for infinite order through \(N_0=N\) with vanishing tolerance.
The limiting upper bound is \((\log(1+M^2)+(5/2)\log 2)/q\) for finite order under either budget and zero for infinite order.
These constructions meet the strongest restrictions simultaneously at all weights even for singular inputs.
For \(0<a\le1/2\), the volume of each single average changes by at most \(-\log(2a)/2\) on \([a,1-a]\) relative to its midpoint value.
The [midpoint construction of C2967](../../claims/Yin_C_A2967_v1.md#pairing-and-interpolation) allows the same choice of large tensor order before dyadic transfer, giving a limiting upper bound \(\gamma_q-\log(2a)\) there.

For \(q=1\), the [C1222 examples](../../claims/Yin_C_A1222_v1.md#consequences) have norm at most three by their row and column restrictions.
The [C2951 shear](../../claims/Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear) adds at most one to the norm and doubles the size while preserving the logarithm for these invertibles.
The commutator with the free generator has infinite order for \(s\ne e\), so the join proof still applies with the given \(H\), preserving torsion-freeness when applicable.
The midpoint limit in [C2966 (3)](../../claims/Yin_C_A2966_v1.md#tables-forcing-the-identity) is consequently unbounded across these inputs even for unrestricted assignments.

**Source coverage.**
The cited fixed results supply the hypotheses and estimates used here.
I found no missing source for a new step of C2974.
I checked upstream applicability at the cited passages, taking the upstream results as inputs without independently auditing their entire proofs or the original external literature.
This finding concerns approximation error and supplies no completion verdict on either determinant question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2974 v1 statement](../../claims/Yin_C_A2974_v1.md#statement) | All orders, budgets, comparison classes, limits, compact intervals and the two weights for each power. |
| [Finding](#finding) | [C2974 v1 argument](../../claims/Yin_C_A2974_v1.md#argument) | Whole argument and applicability of the cited inputs at the stated scope. |
