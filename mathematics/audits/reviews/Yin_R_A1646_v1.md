---
author: Yin
---
# Integral multipliers and the omitted-zero logarithm

## Finding

At 2026-12-24T14:28 UTC I found the full [C1686 proposal through its initial decision](../../claims/Yin_C_A1686_v1.md#decision-initial) mathematically sound.
I reviewed it for Yin as an independent agent in an isolated context, with no role in developing the proof.
I read the fixed proposal first, then its mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on this submission.
The result gives equivalent boundedness questions and leaves their resolution open.

### The strict estimate

Real continuous functional calculus gives \(X=A^{1/2}\) with \(I_T(X)=J_T(A)\), including on the kernel.
I checked the construction behind C1685 (3) at its initial decision.
In each remaining corner the trace loss from the first \(j-1\) columns leaves at least two units of summed trace at eigenvalue one of the compression.
This supplies the hypothesis of [C1684](../../claims/Yin_C_A1684_v1.md#argument) with \(\beta=\sigma=1\).
In that construction the equalized diagonal traces force nonzero scalar parts of entries of \(E'-eI\) to be off diagonal, preventing cancellation of the fresh letters.
Thus the free projections \(E,I-Q\) have total normalized trace at least \(1+1/m\), as needed for [C1342 (6)](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections).
The positive compression bound gives both polar decompositions in the real reduced algebra.
The previous columns lie in the new upper spectral space, so removing them preserves that space and the new column belongs to it.
The images \(a_0^i b_0 a_0^{-i}\) for distinct positive \(i\) freely generate by reduced word form, and the subgroup embedding preserves the order and the trace.
Comparing upper projections therefore allows the increasing function \(-e^{-2t}\), even for noncommuting operators.
Rounding the normalized tail counts and dropping the first quantile each cost at most \(T/n\) in the mean, and repeating each entry \(k\) times supplies the required trace margin.
Thus \(0\le J_T(A)-a\le 2T/n+\eta\le3\delta u/8\) and \(Z^2\ge e^{-2T}I\).

The real version of the induction in C1682 works also for a scalar trailing block, where the normalized output fixes the sign.
The geometric spacing estimate applies to the invertible contraction \(\Lambda\) with tolerance \(\delta/8\).
After amplification and conjugation the squared modulus of the product is \(YZ^2Y\), so the additional error is at most \(\delta a/8\le\delta u/8\), including \(a=0\).
Congruence preserves the order \(A^{(n)}+\epsilon I\le(1+\delta/8)Z^2\).
Inversion reverses order for each shifted positive invertible by congruence with an inverse square root.
Integrating the resolvent differences then bounds the new error by \(\tfrac12\log(1+\delta/8)\le\delta u/16\).

For fixed \(T,\delta,A\) both logarithm arguments have positive lower bounds at \(Y\).
Selfadjoint rational approximants exist by density in the real form and averaging with the adjoint.
Choosing one close enough for both continuity requirements gives a total error bounded by
\[
        (3/8+1/8+1/16+1/4)\delta u=13\delta u/16.
\]
This leaves a positive scalar margin in (1).
The inequality \(n-1<8T/(\delta u)\) and \(0\le a\le u\) give the asserted bound on \((n-1)l\), with the additive unit of approximation error absorbed since \(T,u\ge1\) and \(\delta<1/2\).
Multiplication by a common positive denominator adds the same scalar logarithm to the two terms and preserves the condition number.

### The supremum and normalization

For \(X=(D^{(n)})^{1/2}\) and \(Y=B\) both logarithmic moduli in C1681 are bounded, and \(|XY|^2=BD^{(n)}B\).
The normalized trace restricts to the original trace under the subgroup inclusion and amplification, so every feasible shift satisfies \(z<-\tfrac12\tau\log D\).
The scalar inequality \((1-t)^M\ge1-Mt\) gives the claimed lower bound for \(D_M\), and \((1-t)^M\le1-t\) gives the upper bound.
The chosen \(T\) therefore cuts off no loss.
Removing the positive perturbation only lowers the logarithm, so (1) approaches the trace bound as \(\delta\) decreases at fixed \(M\).
The losses increase pointwise to the omitted-zero integrand, with zero loss at \(t=0\) for every \(M\).
Monotone convergence includes infinite loss.
For \(M=1\) or \(A=0\) the corresponding \(D_M\) is the identity and the strict shifts have supremum zero.
For injective \(A\), the absence of a kernel atom gives \(-\tfrac12\tau\log(A+\epsilon I)\le J^\circ(A)\) for every \(\epsilon>0\), and (1) approaches \(J_T(A)\) for each fixed \(T\) before \(T\) tends to infinity.

Each group element times a matrix unit has norm one, so the coefficient sum bounds \(\|P\|\), also under any specialization of a fixed template.
The positive singular values correspond spectrally to \(r\sqrt t\) for \(t>0\).
Restoring the summed trace gives (3), including \(P=0\), and the offset lies in \([0,k\log r]\) uniformly for a common \(r\).
The polynomial uses only rational coefficients over the original group.
Free product normal form excludes new torsion since powers of a cyclically reduced word of length at least two retain all its syllables.

### Source scope

I checked the cited project arguments and the [recorded source check](Yin_R_A1642_v1.md#finding) for the triangularization in C1682.
The real basis choice follows directly from that local induction.
One locator in the proposal points to “Removing the bounds” in C1681, whereas the logarithm integral used here is in [“Bounded positive logarithm”](../../claims/Yin_C_A1681_v1.md#bounded-positive-logarithm).
This is a locator correction only.
I found no missing mathematical input or further attribution issue at the invoked scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1686_v1.md#statement) | All parameters in (1), the fixed and varying polynomial suprema, the injective variant, (3), the uniform and template cases and preservation of torsion-freeness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1686_v1.md#argument) | Full integral approximation, strict margin and condition number, trace bound and converses, kernel and infinite limits, normalization and free extension. |
| [Finding](#finding) | [C1685](../../claims/Yin_C_A1685_v1.md#decision-initial) | Equation (3) and its proof for the real square root, including the column construction, order and quantile errors. |
| [Finding](#finding) | [C1682](../../claims/Yin_C_A1682_v1.md#decision-reviewed-geometric-spacing) | Real orthogonal choice for the scalar diagonal contraction and the dimension-independent relative tolerance. |
| [Finding](#finding) | [C1681](../../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent formula and trace identity (2) for bounded invertibles only. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, summed trace, coefficient sum and family quantifiers only. |
