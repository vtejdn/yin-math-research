---
author: Yin
---

# Moving subgroups and the positive spectral tail of a transported matrix

## Finding

On 2026-12-31T17:08 an isolated agent independent of proof development checked the whole statement and argument of C2778 v1.
The initial inputs were the mathematical text, the two cited passages below and the A0006 v2 contract.
The reviewer saw no earlier assessments, development discussion or author defenses.
The proof establishes (2), the equal-rank criterion, (3) and the sufficient conditions, including the automorphism example.
The tests involving \(A\) use the stated Gram specialization, and \(d\) denotes a nonnegative bound.

At each level both inclusions of \(G\) preserve the regular law by decomposition into right cosets of their respective images.
All order comparisons at that level take place in one finite tracial algebra.
Conjugation by \(U\) preserves the summed trace and sends each label injectively to its new label within its own matrix entry.
Fourier restriction is compression to \(\ell^2(H)^k\) followed by the subgroup inclusion, so \(R\) is a positive contraction.
Undoing the conjugation and the embedding gives a positive contraction \(Q\) from at most \(2^m\) possible subsets, even when the overgroups change.

For the kernel projection \(p_0\) of the original \(P\), (1) gives \(p_0(\mathbb E V)p_0=0\).
Every positive-weight summand therefore satisfies \(V^{1/2}p_0=0\), and equality of kernel traces gives equality of the kernel projections by faithfulness.
In C2075 (2) with Gram factor \(V\), distinct left cosets have no cross terms after restriction, and the squared norm of the sum is bounded by the number of occupied cosets times the sum of squared norms.
For \(V\ne0\) this number is at most \(m\), giving \(V^2\le(1+m)E_H(V^2)\le(1+m)R\).
Hence the kernel projection of \(R\) lies under \(p_0\).
For \(P=0\) the list consists of zero and all losses vanish.

For \(p=\mathbf1_{(0,e^{-t}]}(P)\) and \(q=\mathbf1_{(0,e^{-\eta t}]}(R)\), the overlap has trace \(\mathrm t(qpq)\le\mathrm t(q)\), with zero overlap between \(p\) and the kernel of \(R\).
This proves the lower trace estimate without commutation.
The upper estimate uses \(\|p\|_2\le\sqrt k\) against the averaged difference itself.
Writing \(a=\log(2C)\), the prescribed floor gives \(n\ge1\), \(C^ne^{-t}\le e^{-t/2}\) and \(e^{-\beta n}\le e^\beta e^{-\beta t/(2a)}\).
After rescaling, \(1/2-\eta\ge1/4\) and \(\beta/(2a)-\eta\ge\eta\) give the absorption and error in (2).
The initial interval costs at most \(kt_0\), and integrating the finite sum after the change of variable costs \(1/\eta\).

For every positive rank difference \(\Delta_Q\), normality gives \(b_Q(s)\downarrow0\).
The overlap of \(p_0\) with the support of \(R\) has trace \(\Delta_Q\), so the lower bounds \(e^{-s_Q}\Delta_Q/2\) have a positive minimum if any such \(Q\) occurs.
The trace against \(p_0\) of the average of \(R\) is at most \(\sqrt k D e^{-\beta n}\).
Thus rank preservation eventually has probability at least half.
Using positivity when the difference of counts is negative, the same comparison for all sufficiently large \(t\) yields
\[
 b_P(t)\le 2\max_{\operatorname{rk}Q=\operatorname{rk}P} b_Q(\eta t)
          +4\sqrt k D e^\beta e^{-\eta t}.
\]
This proves necessity by finiteness of the list, without a uniform starting level.
Conversely, equal rank gives a common support \(e\) for \(R,V\).
In that corner compare \(R+\varepsilon e\) with \(V^2/(1+m)+\varepsilon e\).
The logarithm preserves this order by the integral of the difference of resolvents, since inversion reverses positive invertible order.
Taking traces of negative logarithms and decreasing \(\varepsilon\) to zero gives the stated reverse bound by monotone convergence with a common lower bound for \(0<\varepsilon\le1\).
This comparison needs the common support to omit exactly the same zeros.

The total absolute coefficient sum of \(A^*A\) is at most \(c^2\), bounding both its number of nonzero integral coefficients and the total absolute sum for \(c^2R\).
The positive spectral laws of \(P\) and \(R\) are the images of the positive singular value laws of \(A\) and \(c^2R\) under \(s\mapsto s^2/c^2\) and \(s\mapsto s/c^2\), respectively.
The resulting two loss identities use the respective support traces, so \(L(Q)\le2k\log c+F\) gives (3) and mere finiteness on each retained matrix suffices individually.
In C451 the finite tests give convergence of moments with division only by the permutation set size.
Integrality gives a positive integer product of nonzero Gram eigenvalues, including the empty product.
The upper semicontinuous truncated logarithm with value zero at zero passes the lower bound to the limit before the truncation is removed.
Følner permutations and their inverses agree with the translations outside vanishing boundary fractions, giving these tests for each fixed word.

Taking right Grams in (4) gives the order bound for each choice, which iterates under automorphisms.
For each term the sum of squares of the joint probabilities is at most their maximum times their sum, hence at most \(d^2e^{-2\beta n}\).
The triangle inequality allows collisions between different terms in the average.
With \(H=vJ\), the discarded labels are precisely those outside \(J\).
Their finitely many strict rate bounds admit a common exponential rate and a prefactor covering the initial levels.
The sole restriction \(E_JP\) consequently has equal rank even for finite loss, with \(D=0\) allowed when nothing is discarded.

The cited project passages supply the two substantive inputs at the stated scopes.
This checks their applicability and reasoning without auditing their bibliographic history or other results.
The transport and decay hypotheses and the constants in (3) limit the conclusion relative to the general and torsion-free questions in A0006 v2.
This finding covers C2778 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2778_v1.md#statement) | All hypotheses, estimates, rank and loss conclusions, tests and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2778_v1.md#argument) | Whole proof including both directions of the equal-rank criterion and the integral specialization. |
| [Finding](#finding) | [C2075 v1](../../claims/Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form) | Equation (2) with Gram factor \(V\) and left cosets of \(H\). |
| [Finding](#finding) | [C451 v1](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite permutation tests and omitted-zero determinant bound for integral matrices. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, determinant and coefficient conventions and comparison of scope only. |
