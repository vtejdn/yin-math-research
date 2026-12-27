---
author: Yin
---

# Independent review of matrix restrictions modulo arbitrary diagonals

## Finding

On 2026-12-27T15:01 UTC an isolated agent for Yin reviewed the full deterministic statement and argument of [F0771 v1](../../claims/Yin_C_F0771_v1.md#statement) as submitted in the [candidate decision](../../claims/Yin_C_F0771_v1.md#decision-all-diagonals-candidate).
I took no part in development and received the fixed candidate, the scoped inputs below and the review instructions without development discussion or prior review findings.

**Verdict.** The proof establishes (68)–(79), including both singular value tests and simultaneous choice under continuous feedback.
I found no mathematical gap.
The estimate applies to the prescribed span at the selected \(Q\).
In particular, the multiplier identity only requires membership of the resulting sum in that span.
The random column comparison is motivational and supplies no premise.
This review makes no probabilistic conclusion about [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).

### Regularization and arbitrary diagonals

I checked the [earlier determinant argument](../../claims/Yin_C_F0763_v1.md#argument) at its normalization step.
Its positive ridge term contributes \(+\tau\|c\|^2\) to the squared norm identity.
The new argument derives its own stationarity equations, so it needs neither independence of the given matrices nor a fixed choice of their diagonal completions.

At fixed \(X,G>0\), changing the projected row by \(h\) adds \(X_{ii}hGh^*\) with zero cross terms.
The Gram determinant of the columns of \(X^{1/2}\) is at most the product of their squared norms by successive orthogonalization.
Thus the lower bound in (72) has eigenvalue terms \(x-(1-\lambda)\log x\) and \(\tau g-\eta n\log g\), each bounded below and diverging at both ends.
The reduced objective attains a minimum in the positive cone.
Differentiation in the two Hermitian variables at fixed completions gives \(X^{-1}=W\) and \(\eta nG^{-1}=\tau I+\sum_i A_i^*XA_i\).
Consequently
\[
  \operatorname{Tr}(I-K^2)=(\lambda+b\eta)n-\tau\operatorname{Tr}G,\qquad
  \eta n\|G^{-1/2}c\|^2=\|B(c)\|_{\rm HS}^2+\tau\|c\|^2 .
\]
The row operator with blocks \(C_i\) is contractive by (73).
On the block vector \((x_iG^{-1/2}c)_i\) it gives \(B(c)x\), proving the regularized norm bound.
A single compact subsequence of \(K,(u_i)_i\) works for every fixed \(c\) because the bound holds for every \(c\) before passage to the limit.
The equalities \(Ke_i=\|Ke_i\|u_i\) and \(u_i^*B(c)e_i=0\) survive even if \(Ke_i=0\).
At such a site the free diagonal has no effect, while (71) allows the entire line \(\mathbb C u_i\) and thus still gives a lower bound.

For \(r=\dim E\), the frame bound gives \(\sum_i\|\pi_Eu_i\|^2\le r/\lambda\).
The discarded columns therefore cost at most \(2r\|B\|^2/\lambda\).
On the others the numerator of the residual projection onto \((I-\pi_E)u_i\) has modulus \(|u_i^*\pi_EBe_i|\), and the squared denominator is at least \(1/2\).
The total relative loss for \(B\ne0\) is at most \((3\lambda+2)/20<1/2\) at the stated rank cutoff.
Enlarging \(E\) by fewer than \(\eta\lambda n/40\) left singular directions starting at half that cutoff leaves (70) applicable.
If all residual singular values were at most \((\eta\lambda/40)|B|_2\), their squared sum would contradict (70).

The distances are invariant under the column phases and translations along \(u_i\) in (74).
For the second test in (75) take \(t_0\le\min(1/2,\rho_0^2\sqrt\eta/4)\) and \(\delta\le\lambda t_0^2\rho_0/2\).
The retained coordinates then give the claimed lower bound \(\rho_0^3 n/8\) after deleting any \(\delta n\) or fewer dimensions.
In both tests one may remove the large left singular directions with \(c_*<\min(\eta\lambda/20,\delta,\sqrt{\rho_0^3/8})\).
This also covers \(B=0\) in the second test.

### Simultaneous contractions and limits

For fixed \(\tau,\delta>0\), (78) maps the indicated compact convex product continuously into itself.
I checked the local proof of Brouwer's theorem.
Nearest point extension preserves the image, the strict coordinate labels satisfy the face condition, and the parity count reduces on the boundary to the facet omitting the last label.
The mesh estimate forces all labels to give inequalities at the same limit, hence equality in each coordinate.

At a fixed point \(XW=(1-\delta)I+\delta W\).
The term at \(l=i\) disappears from the \(i\)-th diagonal by weighted orthogonality.
For \(l\ne i\) the corresponding absolute contribution is bounded by
\[
 \sqrt{X_{ii}}\,\|X^{1/2}A_l\|\,\|G\|\,\|A_l^*e_i\|.
\]
Only the original row enters the last factor, and orthogonal projection controls the second.
Compactness of the \(Q\) domain and \(\|G\|\le\eta n/\tau\) give uniformity in \(\delta\).
Since \(1-\delta-\lambda>(1-\lambda)/2\), no \(X_{ii}\) can tend to zero.
Thus the limit equations are continuous there and \(X=W^{-1}>0\) before \(\tau\) is removed.

With \(z=G^{-1/2}c\), the equality \(\sum_j z_j\widetilde A_j=\sum_j c_jA'_j\) uses the columns of \(G^{1/2}\).
The horizontal norm bound follows from \(\sum_j K\widetilde A_j\widetilde A_j^*K=\sum_i C_i C_i^*\).
For the complementary squared norm the sum of the \(S^{1/2}\widetilde A_jQ\) Gram matrices is \(I-Q^2\le I\).
The two estimates on a unit input each cost at most \(\|z\|^2\), giving (79).
The low spectral part costs rank at most \(2b\operatorname{Tr}S\) in the inverse difference by the resolvent identity and inverse order.
The other part costs trace at most \(2\operatorname{Tr}S\) by \(S_2\le 2KS_2K\) and the horizontal bound.
This proves (76).
Every excluded \(Q_{ii}<1/2\) consumes more than \(1/2\) of the diagonal deficit of \(Q^2\), since \(Q^2\le Q\).
Each excluded \(\|Ke_i\|<1/2\) consumes more than \(3/4\) for \(K^2\).

The weighted diagonal identity before division gives in the joint limit at **every** site
\[
 \left|Q_{ii}u_i^*KD(c)e_i-\|Ke_i\|(D(c)Q)_{ii}\right|
 \le \|Ke_i\|\sqrt{2/\eta}\,|B(c)|_2.
\]
Indeed the regularized right side replaces \(|B(c)|_2^2\) under the square root by \(|B(c)|_2^2+\tau\|c\|^2/n\).
This proves (77) even on the threshold, without bounding the completions.
For the concluding spread example, a lower bound \(a\) for the shifted modulus yields \(|t_i|\ge a/2-2\sqrt{2/\eta}|B(c)|_2\) on the good sites.
Use the second test with a fixed positive fraction and a fixed positive lower bound when the error is small, and the first test when \(|B(c)|_2\) is bounded below.

### Source scope and measurable choice

The undivided inequality just obtained is closed and avoids any need to assume closedness of the conditional test \(Q_{ii}\ge1/2\Rightarrow(77)\).
Together with (68), (69), (76) and the contraction constraints it gives nonempty compact fibers.
For the stated finite polynomial data, successive real coordinate minima are first-order definable, including the universal coefficient and unit-vector tests.
I checked [Coste, October 2002, Theorem 2.6, printed p. 28](../literature/Cos00/readme.md#ordered-real-field) in the source and accept its ordered-field assertion for these formulas.
The coordinate sublevel sets are semialgebraic and hence Borel.
I did not re-audit the underlying projection theorem.

The supplied argument proves the fixed point theorem by the Sperner parity argument and uses the elementary Gram determinant bound above.
The supplied materials give no checked bibliographic locator for Brouwer's theorem or that parity argument.
For attribution, verify and cite a matching source for these established results or retain the pending source check in maintenance.
This is a source follow-up only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0771_v1.md#statement) | All prescribed families, arbitrary diagonals, uniform singular estimates and the continuous feedback assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0771_v1.md#argument) | Weighted minimization, identities, common limits, zero columns and the projected distances in (68)–(73). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0771_v1.md#separation) | Both sufficient conditions in (74)–(75) and their singular counts. |
| [Finding](#finding) | [Right contraction](../../claims/Yin_C_F0771_v1.md#right) | Joint choice, multiplier quotient and good sites in (76)–(77). |
| [Finding](#finding) | [Fixed point](../../claims/Yin_C_F0771_v1.md#fixed-point) | Map (78), fixed point proof and positivity as the lower cutoff vanishes. |
| [Finding](#finding) | [Trace and limits](../../claims/Yin_C_F0771_v1.md#trace) | Estimate (79), trace cost, simultaneous limit, polynomial choices and shifted spread. |
| [Finding](#finding) | [Preceding normalization](../../claims/Yin_C_F0763_v1.md#statement) | Determinant normalization and coefficient estimate only. |
| [Finding](#finding) | [Real quantifiers](../../claims/Yin_C_F0583_v1.md#convention) | Finite polynomial selection convention only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the motivating singular evaluation problem only. |
