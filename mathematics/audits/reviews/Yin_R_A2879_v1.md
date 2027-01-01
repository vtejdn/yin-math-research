---
author: Yin
---

# Independent review of the odd-size reduction and the Gram predecessor test

## Finding

At 2027-01-01T07:25 UTC an isolated agent for Yin independently checked the full statement and argument of C2890 v1.
The reviewer had no part in developing the proof and received the fixed mathematics and the specified inputs without prior findings or author defenses.
The argument establishes both the odd-size reduction and the conditional test, including the two placements in (3) and the uniformity asserted there.

### The spectral interval

The conjugation in C2532 v2 puts all entries of \(C'\) in the group ring of the three placed subgroups.
Thus the indicated domain of \(\theta\) suffices for the identity involving \(T\), even if it omits \(z\).
The obstruction applies to each candidate for which such a homomorphism exists.
Only the group-ring identity is transported.

In the construction with \(O(\ell)\) copies of the fixed negative block, each summand \((g_i-1)w_i\) of the shear row has coefficient sum at most \(2K\), and the column \(B_0e_s\) has a fixed bound from \(N\).
Identifying group labels cannot increase those bounds.
On the first fifteen coordinates the error after division by \(p\) is at most \(10^\ell/(200p)\) in placements \(1,0'\) and at most \(K10^\ell/p\) in placement \(0\).
The other blocks and shear add \(O((1+\ell)/p)\) uniformly.
Squaring in the Gram product gives error at most \(2(0.01)+0.01^2<0.021\) in the controlled placements.
In (4) the uncontrolled placement costs at most \(2(2+K)^2/a^2\) because its block row has norm \(\sqrt2/a\).
The other errors sum to less than \(0.084\), using \(0.021+\sqrt2/a\le0.03\) for large \(\ell\).
The tree estimate in C2532 v2 gives (3) in the original group by restriction to right cosets, including for the conjugated pair.

The segment in (4) stays in the real form with a common spectral gap at \(1/2\).
For successive projections of distance \(\eta<1\), both products of the intertwiner with its adjoint dominate \((1-\eta^2)I\) by the compression calculation in C1684.
The resulting real unitary identifies the upper corner with size fifteen.
The identity for \(T^2\) makes that corner reducing for \(T\).
Subtracting the adjoint square gives \(SL+LS=0\), so \(-L^2=S^2+(C'-I)\pi\ge(a^3/2-1)\pi\).
Normality of \(L\) gives the skew-adjoint polar unitary without any normality assumption on \(T\).

### Odd sizes and the scalar

Coefficientwise conjugation exchanges \(P_+\) and \(P_-\) and conjugates their traces, giving equal real traces \(n/2\).
For \(n=3\) the trace hypothesis of C1684 (1) holds at equality with \(\beta=1/2\).
Its column is independent of the projection, so the two compressions bound the selfadjoint \(if^*J_*f\) on both sides by \(\pm(1-2c_n)I\).
This yields the strict lower bound on \(h^*h\) and an orthogonal real second column.

I checked [HL00, Proposition 4.1, pp. 12–13](../../literature/pdf/HL00.pdf#page=12) against the rendered statement and proof.
The faithful group trace centers \(v_j^*s\) and \(t\), and their unital star algebras are free by reduced words and norm approximation.
The two isometries in the normalized proof are the first diagonal block and the adjoint of the second, giving the linear bound on powers used for (5).
I accept this proposition here, with a zero factor immediate.
The radius bound is at most \(1/\sqrt2\) even at the last completion, so the geometric inverse converges in the real algebra.
The two orders of expansion of the unitary identity use \(B^{-1}(B+B^*)(B^*)^{-1}=B^{-1}+(B^*)^{-1}\) and its counterpart with the inverses interchanged.
Since \(w^*u=B\), the completed column is \(v\).

The span of \(f,J_*f\) reduces \(J_*\) because \(J_*^2=-I\) and \(J_*^*=-J_*\).
The joint completion therefore leaves a free complement of size \(n-2\), with no completion needed at \(n=1\).
The trivial group cannot satisfy the odd-size hypothesis.
For any nontrivial \(\Delta\), the disjoint pairs of conjugate factors give infinite cyclic subgroups even for \(g\) of order two.
Reduced words in these subgroups and \(\Delta\) stay nontrivial by the [normal-form input of C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source).
Right cosets preserve the regular norms and real form, and cyclic reduction preserves the torsion-free conclusion for the free product.

On the same group, conjugation fixes \(-i(2e-1)\), and skew symmetrization contracts the error from a real rational approximation.
Error below \(1/2\) leaves a positive lower bound after clearing denominators.
Conversely the gap and normality of \(b\) give its real skew-adjoint polar unitary and hence (2).

### Source and scope limits

The specified inputs support the cited uses, including the contradiction between \(15/2\) and the unnormalized integer traces in C1163 (3) whenever that conclusion applies.
I checked the upstream results for these uses only and found no unresolved source issue at that scope.
This review establishes no existence of a torsion-free scalar example, converse to the predecessor test or resolution of the determinant bounds in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2890 v1 statement](../../claims/Yin_C_A2890_v1.md#statement) | All hypotheses and conclusions, including (1)–(3), the single free factor and the group classes. |
| [Finding](#finding) | [C2890 v1 argument](../../claims/Yin_C_A2890_v1.md#argument) | Whole proof, estimates, source applications, endpoint and equivalence. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
| [Finding](#finding) | [C2532 v2 statement](../../claims/Yin_C_A2532_v2.md#statement) | Embeddings and predecessor equation. |
| [Finding](#finding) | [C2532 v2 argument](../../claims/Yin_C_A2532_v2.md#argument) | Fixed blocks, free pair bound, shear and conjugation used in (4). |
| [Finding](#finding) | [C1684 v1 statement](../../claims/Yin_C_A1684_v1.md#statement) | Simultaneous real column in (1). |
| [Finding](#finding) | [C1684 v1 argument](../../claims/Yin_C_A1684_v1.md#argument) | Uniform choice of column and polar intertwiner. |
| [Finding](#finding) | [C377 v3 normal-form source](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Free product reduced words only. |
| [Finding](#finding) | [C1163 v1 statement](../../claims/Yin_C_A1163_v1.md#statement) | Projection trace obstruction in (3). |
