---
author: Yin
---
# Logarithmic and rank comparisons for amenable quotients

## Finding

At 2026-12-31T23:31 UTC an isolated agent for Yin independently checked the entire statement and argument of C2845 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the specified inputs below and bounded determinant multiplicativity before forming this finding.
No earlier assessments, reviews or development discussions were consulted.
The argument establishes (1) through (5) with the stated hypotheses, taking the extension in (3) as fixed.

For the compression, the coordinates \(t_x n\) turn each nonzero block of a translation into left translation by \(t_y^{-1}g_i t_x\) in \(N\).
A diagonal block contributes to the trace only for the identity of \(G\).
Normality extends block membership in \(D\bar\otimes\mathcal N(N)\) and the diagonal trace identity to \(M^{-1}\) and \(\log M\).
This works for any section, and keeping all outputs gives \(B_S^*B_S=PX_G^*X_GP\) on the input corner.
The Schur complement inequality for the compressed resolvent gives \(P\log M P\le\log U\) and its application to \(M^{-1}\) gives the lower bound \(-\log V\).
The block \((I-P)MP\) has rows only in \(ES\setminus S\), so its adjoint restricts the product in \(UV-I\) to \(b\) intermediate positions even though \(M^{-1}\) may have infinite support.
Similarity preserves rank, hence \(A=U^{1/2}VU^{1/2}\) satisfies
\[
 I\le A\le ((1+s)/s)I,\qquad
 \mathrm t\,1_{(1,\infty)}(A)\le b.
\]
The factors \(U^{1/2}\) and \(V\) are bounded invertibles in the finite matrix algebra.
Multiplicativity therefore bounds \(2(J_s(B_S)-mJ_s(X_G))\) above by \(\mathrm t\log A\le b\log((1+s)/s)\), including zero boundary.

For \(N=1\), local indicability covers every subgroup tested on \(S^{-1}S\) in C2844.
Its single input column gives \(mJ_s(X_1)-K(p,m)\) as the lower bound with repetitions allowed.
One left Følner set with \(b/m\le2\eta\) suffices for all coefficients and scales.
For (3), choose one set \(S\) with \(b/m\le\eta\) and fix its required representatives before varying the coefficients or scale.
This fixes the list of \(N\)-labels, one per term and input position, with coefficient norm sum at most \(m\).
Augmenting them produces exactly \(B'_S\).
With square padding \(\widehat B\) of size \(d\), the normalized logarithm is
\[
 J^{\rm norm}_{s/m^2}(\widehat B/m)
 =\frac{J_s(B)+(d-m)\log(s)/2}{d}-\log m.
\]
Thus the constant in (3) can be taken as \(dC_N/m+\eta\log m+(\eta/2)\log 2\), where \(C_N\) uses accuracy \(m\eta/(2d)\).
The two logarithmic losses have coefficients at most \(\eta/2\) each.
Applying (3) and the amenable case on a locally indicable quotient with half the requested accuracy gives (1) on the extension.

Dividing by the negative \(\tfrac12\log s\) gives the nullity limit by dominated convergence and an excess of at most \(2\eta\) in (1).
In (5) the input traces agree, giving \(m r(X_G)\le r(B_S)\le m r(X_G)+b\).
Consequently (2) on \(N\) alone gives \(m r(X_Q)\le r(B'_S)\le r(B_S)\le m r(X_G)+b\) before taking \(b/m\) to zero.
Common rescaling and zero padding preserve ranks with summed traces.
The sum of the discarded singular tail ranks tends to zero and bounds the rank error on both sides, since tensoring with a translation preserves each rank.
The empty list gives equality.
Trace restriction, containment of finite lists in a single stage and successive comparisons in independent group coordinates give the three closure assertions.
The product step preserves each coefficient norm and permits splitting the error equally.
The finite cyclic average rules out torsion under (2), so any nontrivial finitely generated subgroup has an infinite order generator in a suitable generating list.
C252 then precludes finite abelianization, and the infinite finitely generated abelianization surjects onto the integers.

For (4) the imaginary part gives a lower norm bound \(h\) for each of the three operators and its adjoint.
The identity \(W^{-1}=I+(Z-Y)^{-1}Y\) and its augmented counterpart bound both inverse norms by \(M=1+B/h\) independently of \(\|Z\|\).
After scaling, \(s=M^{-4}\) is at most every squared singular value.
Each normalized regularization error lies in \([0,\tfrac12\log 2]\), so only one such upper bound enters the comparison.
Multiplicativity cancels the left factor \(Z\), and accuracy \(\eta/4\) costs at most \(\eta\log(1+B)+\eta\log(1/h)\) beyond the fixed comparison constant.
Returning to summed traces multiplies the loss by the matrix size.

This review checks applicability of the supplied inputs and uses the left Følner condition for amenability.
It does not audit the upstream proofs or verify external source attributions.
The estimates do not settle the omitted-zero lower bounds in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2845 statement](../../claims/Yin_C_A2845_v1.md#statement) | All comparisons, quantifiers, equivalence and closure assertions. |
| [Finding](#finding) | [C2845 argument](../../claims/Yin_C_A2845_v1.md#argument) | Whole proof including (5), the quotient and rank limits, and (4). |
| [Finding](#finding) | [C252 statement](../../claims/Yin_C_A0252_v1.md#statement) | Finite abelianization obstruction with an infinite order generator. |
| [Finding](#finding) | [C2844 statement](../../claims/Yin_C_A2844_v1.md#statement) | Finite expansion with one input column and \(q=m\). |
| [Finding](#finding) | [C2840 comparison](../../claims/Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate) | Exact affiliated rank requirement. |
| [Finding](#finding) | [C2840 truncation](../../claims/Yin_C_A2840_v1.md#erasing-a-coordinate-with-arbitrary-coefficients) | Rank control for singular value truncation. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Distinction from omitted-zero determinant questions only. |
