---
author: Yin
---
# Independent review of descent to the prime field in C2617

## Finding

At 2026-12-30T22:01 UTC an isolated agent working for Yin found the full statement and argument of [C2617 v1](../../claims/Yin_C_A2617_v1.md#statement) valid at their stated scope.
The reviewer took no part in proof development and received the fixed mathematics, designated inputs and review instructions without prior findings, development discussion or author defenses.
The reviewer checked the claim against the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), then inspected the relevant arguments of C2616, C747 and C2531 and the recorded Bass passages.
This is an obstruction for the specified idempotents and strings.
It supplies neither a string nor a decision of the determinant questions.

For arbitrary discrete \(H\), a compatible family of finite reductions gives coefficients tending to zero off finite sets, since only finitely many survive at each precision.
This verifies completeness even for uncountable \(H\).
Writing \(u=x^2-x\), the polynomial correction is \(-(2x-1)u\) and its new defect is \((4u-3)u^2\), including at two.
The two lifted composites in the projective corners each differ from the corner identity by a multiple of \(p\), so their geometric inverses give both a left and a right inverse of the lifted map.
This proves bijectivity on isomorphism classes.
Direct sum and base change respect reduction, giving the asserted natural inverse on \(K_0\).

The lattice \(M\) is the kernel of \(F\) on \(R^k\), hence closed and saturated, and clearing denominators gives \(M[1/p]=EB^k\).
For every permitted \(b\), a lift \(w\) from (2) satisfies \(w-Ew\in pR^k\), so \(Ew\) realizes its residue in \(M/pM\).
Saturation gives injectivity into \(A^k\), proving (3) independently of the chosen bound \(b\).
An integral \(E\) gives the summand \(ER^k\).
In the coherent case the admissible reductions of the parameters \((u,v)\) form the kernel of the finite matrix \((\bar C,\bar F)\).
Subtracting lifted right combinations leaves \(pDu'\) modulo \(p^{s+1}\), and \(F(pD)=p^{s+1}C\).
Thus the indicated generators suffice at every level, including the initial level when \(b=0\).
Coherence next gives a finite presentation of the image \(Z\) in \(A^k\), so the stated regularity supplies its finite projective resolution.

At each lifting step the source is a complete summand of a finite free module.
For fixed \(i\), corrections in \(p^m\widetilde P_i\) for \(m=0,1,\ldots\) sum to a preimage because the map is continuous and the target separated.
The kernel is closed because the target is separated and saturated because the target has no \(p\)-torsion.
If a lift maps to \(py\), subtracting \(p\) times a preimage of \(y\) gives a lift in the kernel.
This preserves all induction hypotheses and the final kernel lies in every power of \(p\) times its ambient projective, hence vanishes.
Central localization preserves exactness and successive splittings give the Euler sum with positive sign on \(P_0\).
Augmenting after lifting computes its dimension \(d\), including \(d=0\).
For every embedding into \(L\), the induced class still has augmentation zero and its localized trace is \(\mathrm t E-d\ne0\).
This detects infinite order even if distinct conjugacy classes merge in \(L\).
Rational generation by the free class would make augmentation injective after rationalization, a contradiction.
The [field case of C747 (ii)](../../claims/Yin_C_A0747_v1.md#free-products-and-field-coefficients) gives exactly this generation for \(L\in\mathcal C\) with \(k=\mathbb F_p\) and \(\Lambda=\mathbb Q\).

Summation along any fiber is contractive on \(c_0\) by the ultrametric inequality, so class sums and powering commute with passage from finite sums to limits.
Rectangular cyclicity makes the class vector additive on \(K_0\), hence the Euler sum makes every coordinate integral.
Modulo \(p^s\), distinct occurrences of nonnegative coefficients label rooted closed paths.
Every path in a rotation orbit of size less than \(p^s\) has period dividing \(p^{s-1}\), so the vertex at that cut agrees with the initial vertex.
Truncation gives a bijection from these paths to rooted closed paths of length \(p^{s-1}\) regardless of smaller periods.
Full orbits contribute zero and repetitions raise the label to the \(p\)-th power.
Idempotence identifies both powers modulo \(p^s\), also for \(s=1\) and \(p=2\).
For \(s>v_p(d-\mathrm t E)\) the finite support \(S\) of the reduction contains a nonidentity class.
Powering maps \(S\) onto a set containing \(S\), so it permutes \(S\) and a positive cycle length gives the required exponent \(a\).

For [C2616](../../claims/Yin_C_A2616_v1.md#statement) the inclusion \(B_\eta\subseteq B_0\) preserves the idempotent, augmentation and identity coefficient trace.
At \(\max(M,3)<j<h\), including the allowed images with \(X\ge0\), augmentation gives \(d=k\) and [the trace calculation](../../claims/Yin_C_A2616_v1.md#a-limit-with-exponential-decay) gives \(\mathrm t E=\mathrm t T<k\) for \(T\ne I\).
The limit of the powers is integral at every odd denominator prime.
At the denominator prime two the resolution of (2) remains a hypothesis.
Neither injectivity of \(X\) nor zero trace along the string is needed.

The source identification suffices for these uses.
The [Bass inspection](../literature/Bas76/Yin_U001.md#original-and-inspected-scope) locates the class trace and characteristic-\(p\) comparison in Sections 2, 5 and 7.
The matrix congruence at every precision is proved locally, with [C2531](../../claims/Yin_C_A2531_v1.md#powering-conjugacy-classes) providing the earlier odd-prime comparison.
The review uses the specified project results at their stated interfaces and does not re-audit their full upstream proofs, the original Bass paper or discovery searches.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2617 v1 statement](../../claims/Yin_C_A2617_v1.md#statement) | All hypotheses, both resolution criteria, both conclusions, overgroups and the scalar applications at the specified denominator primes. |
| [Finding](#finding) | [C2617 v1 argument](../../claims/Yin_C_A2617_v1.md#argument) | Whole proof including lifting, coherence, the Euler class, class traces, all power congruences and the applications of the stated inputs. |
