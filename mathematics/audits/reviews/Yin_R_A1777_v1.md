---
author: Yin
---

# Free Haar and circular pencils at positive scales

## Finding

At 2026-12-25T00:46 UTC I independently checked the full [C1814 proposal through its initial decision](../../claims/Yin_C_A1814_v1.md#decision-initial).
I worked in a separate agent context with no role in the proof's development.
I received the fixed proposal, access to the mathematical prerequisites and the applicable rules.
I read the proposal and its two inputs before consulting their supporting reviews.
I saw no proposer discussion, defense or earlier review of this proposal.
Both comparisons, the rank conclusions and the identity substitution hold in the stated tracial von Neumann setting, with the normal product trace on tensor products.

### Single letter

The scalar equation in C874 v2 reduces to \(s+xs^2=1\) for the common minimizer \(s=1-y\).
In the objective the mixed term is \(xs^2=y\), so the minimum is \(-2\log s-y\) and its derivative with respect to \(\log x\) is \(y\) on the positive ray.
Both formulas extend to zero.
Since \(0<1-y+y^2\le1\) and \(q=y/(1-y+y^2)\), (3) follows.
The map \(y\mapsto y/(1-y)^2\) is strictly increasing onto the nonnegative ray.
Thus \(q-y(x/(1-p))\) changes from negative to positive at \(q=p\) for \(0<p<1\).
There \(y(x/(1-p))=p\), giving the minimum \(p+\log(1-p)\).
For \(p=0\) the minimum is zero at the origin.
The difference vanishes at zero for every \(p\), which justifies restricting the cost to the support.

### Interpolation and rank cost

One can realize all the replacements with free letters since each endpoint uses only its own joint law.
The two summands in each comparison use disjoint free families.
Centering each polynomial over \(M_2(M)\) centers its scalar tensor factors termwise, so alternating products have expectation zero.
This supplies the amalgamated freeness for C1808 with the same remaining summand, including \(Y=0\).
Its finite trace convention allows the sum of the diagonal traces.

For \(J=\operatorname{diag}(1,-1)\) and imaginary block diagonal \(W\), each off-diagonal variable \(X\) satisfies
\[
 JG_X(W)J=G_{-X}(W)=G_X(W),\qquad G_X(W)^*=-G_{-X}(W).
\]
The middle equality uses invariance of the joint free law under simultaneous sign change, which holds for each mixture of Haar and circular letters.
These identities survive convex mixing of the transforms and inversion.
Thus the iteration starting at \((iI,iI)\) stays imaginary block diagonal, with imaginary parts at least \(I\) by positivity of the imaginary parts of the two \(h\)-transforms.
The contraction in C1808 gives a norm limit with the same properties.

The common congruence term cancels, leaving the coefficient \(\sqrt t D^{-1/2}a_iF^{-1/2}\) and its rescaling.
At \(iI\) the real part contributes half the sum of the two block logarithmic traces, which coincide by polar decomposition.
The squared absolute values in the remaining trace are \(S\otimes I\) and \(S\otimes c_i^*c_i/(1-p_i)\), giving exactly (5).
Left multiplication by an invertible preserves right support and right multiplication preserves left support.
The two supports have equal trace, so the cost is weighted by \(r(a_i)\) even for a nonclosed range or a zero coefficient.
The averaging interval has length one and the comparison telescopes with the sign in (1).

### Orthonormal lists and consequences

The weights \(1/d\) cancel the squared scaling of the coefficients in C874 v2.
Traciality gives \(\tau(v_i v_j^*)=\delta_{ij}\), eliminating every cross term for trials in \(M\).
The enlarged minimum is at most the original one.
Applying the same formula in the tensor product with one coefficient \(T(a)\) identifies it with \(\tau\psi(tT(a)^*T(a))\) by integration against the fresh circular law.
Consequently (3) gives (2) with no freeness assumption on the orthonormal list.

Free Haar letters are orthonormal, and the scalar fraction in \(m_t\) is bounded by the support indicator.
For \(t\ge2\) the quotient \(\log(1+t\lambda)/\log t\) is bounded by \(1+\log(1+\|X\|^2)/\log 2\) on the spectrum of \(X^*X\) and converges to the support indicator.
The bounded errors therefore give \(r(T(a))\le r(C(a))=r(H(a))\).
Left multiplication by the first Haar adjoint preserves the squared absolute value.
In the free group the substitution \(g_i\mapsto g_1^{-1}g_i\) for \(i>1\) has inverse \(g_i\mapsto g_1g_i\), with both maps fixing \(g_1\).
Thus every nontrivial reduced word in the remaining letters has trace zero, giving the required free Haar law.
For \(d=1\) only the identity term remains.

### Source scope

I checked the cited arguments at the interfaces covered by [R1771](Yin_R_A1771_v1.md#finding) and [R831](Yin_R_A0831_v1.md#finding).
The [BMS17 Theorem 2.2 record](../literature/BMS17/Yin_U001.md#operator-valued-transforms-and-subordination) permits the arbitrary base and unital completely positive expectation at the interpolation endpoints.
The [NS06 circular cumulants](../literature/NS06/Yin_U003.md#inspected-passages) and [C832 trace derivative](../../claims/Yin_C_A0832_v1.md#relative-logarithms) match the normalization and positive invertible trials in the minimum.
I found no missing source at the invoked scope.
I used those source inspections without a new audit of the original external proofs and did not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1814_v1.md#statement) | All scales and parameters, both comparisons, ranks, arbitrary orthonormal lists and the identity substitution. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1814_v1.md#argument) | Whole proof including (3)–(5), replacement, enlargement of the trials and limits with kernels. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1), contraction and imaginary-shift congruence with summed matrix trace. |
| [Finding](#finding) | [C874 v2](../../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | First minimum in (1) for the scaled list and for one coefficient, and the scalar equations (2). |
