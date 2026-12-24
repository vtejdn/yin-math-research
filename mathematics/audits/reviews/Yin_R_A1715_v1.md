---
author: Yin
---

# Independent review of the sharp determinant bounds from moments

## Finding

On 2026-12-24T19:39 UTC an isolated agent for Yin reviewed the complete statement and argument of [C1755 v1 as submitted](../../claims/Yin_C_A1755_v1.md#decision-initial), including both sharpness constructions.
The reviewer had no part in developing the proof and received the fixed proposal and its cited mathematical interface without development discussions, defenses or prior findings.
The argument establishes all three orders in the stated class of measures and rational diagonal examples.
I found no gap requiring correction.

The degree after taking the power is at most \(k(m-1)\le N\).
Division by \(y\) removes the zero of \(1-K(y)\) at the origin, so integration preserves the degree bound and rationality.
For \(m=1\) the polynomials reduce to \(1,0,0\).
Off zero the logarithmic error for \(Q\) is a nonnegative integral, so Tonelli's theorem gives the stated expression with \(b_\mu\) even for measures with atoms.
The condition \(\alpha>0\) controls the integral below \(1/m\), while \(2k>\alpha\) gives the uniform bound above \(1/m\) and convergence of the dyadic sum.
In particular the sum for the kernel error admits the effective multiplier \(1+2^\alpha/(1-2^{\alpha-2k})\).
The error for \(R\) adds \(-Q(0)\) times that kernel error to the error for \(Q\).
Integrating \(1-K(y)\le\min(2km^2y,1)\) against \(dy/(2y)\) on either side of \(m^{-2}\) gives \(-Q(0)\le k+\log m\).
The comparison using \(Q\) adds \(Q(0)(z_\mu-z_\nu)\) to the upper bound, which has the required sign when \(z_\nu\le z_\mu\).
The power hypothesis makes \(P(\mu)\) finite, and the unrestricted lower estimates and upper comparison remain valid in the extended sense if the uncontrolled integral equals \(-\infty\).

Evaluation to the left of the increasing nodes gives weight signs \((-1)^j\), matching the reversed Chebyshev coordinate.
The bound \(2N/\sqrt{N^2-1}\le3\) holds from \(N=2\) onward.
Continuity at each fixed set of distinct nodes allows rational perturbations with the stated uniform variation bound, since the weights are recalculated after perturbation.
For (3), the errors from replacing the logarithm on the support by \(Q\), comparing \(Q(v_*^2)\) with \(Q(N^{-2})\), and evaluating at \(1/N\) total at most \(A/2+9/4+1/2\).
This uses only the pointwise bounds for \(k=1\), so the choice of \(c\) works for every \(\alpha>0\).

The common atom at one leaves the differences unchanged and makes both measures probabilities.
For \(t<1\) the positive mass counted by \(b\) vanishes below \(c/N\) and is at most \(\lambda a\le(c/N)^\alpha\) thereafter.
At \(t=1\) the probability bound suffices.
With evaluation at zero the plus measure gains kernel mass \(\lambda\) and logarithmic integral at least \(\lambda(\log N-D)\) above the minus measure.
With evaluation at \(c/N\) the minus measure gains more than \(\lambda\) in logarithmic integral and both kernels vanish.
All weights and support points are rational, so common denominators give the same dimension within each pair with normalized trace.
The examples impose no uniform dimension bound.

For the comparison in C805, a term of degree \(d\) in \(Y^*Y\) uses words of length at most \(2rd\).
For \(d\le2m\) this is less than \(L\), so the two traces agree by the short relations.
Scaling both singular variables by the same norm bound preserves equality of these moments.
The present estimates are self-contained, and this check covers only the moment interface of C805.
The review makes no conclusion about sharpness for group rings or completion of the enclosing Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1755_v1.md#statement) | All hypotheses and estimates (1) and (2), kernel ordering and sharpness for rational diagonal matrices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1755_v1.md#argument) | Complete polynomial construction, error bounds and comparisons, interpolation, uniform estimate (3) and both pairs of examples. |
| [Finding](#finding) | [Moment comparison](../../claims/Yin_C_A0805_v1.md#from-moments-to-small-singular-values) | Only the passage from short relations to matching moments in (5). |
