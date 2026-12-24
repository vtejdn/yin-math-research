---
author: Yin
---

# Uniform cancellation estimates for a nonzero winding exponent

## Finding

At 2026-12-24T23:02 UTC I independently checked the full statement and argument of [C1793 v1 through its initial decision](../../claims/Yin_C_A1793_v1.md#decision-initial), dated 2026-12-24T23:00 UTC.
I was a separate agent with no role in developing the proof.
I read the submission, the cited monotonicity argument and the standard polynomial mean formula at the scopes below, without proposer discussions, defenses or prior findings on this submission.
Both (1) and (2) pass, including the asserted uniformity.
The submitted text needs one attribution, identified below.

Since \(W(0)=A\ne0\), the order of \(Y\) at zero is \(k\ne0\).
In particular \(Y=1\) only finitely often, even with repeated or mutually cancelling factors.
The polynomial \(gQ\) has constant term \(k\), so \(\max(1,|a_j|)\ge |a_j|\) in the root formula gives a mean logarithm of at least \(\log K\).
The boundary logarithms are integrable by the stated radial \(L^2\) argument, which also applies to the factors of \(Q\).
For \(v\ge2\), the event \(|1+r z|<1/v\) forces \(|r|>1-1/v\) and confines \(z\) to an arc of length \(O(1/v)\).
The union bound capped at one gives the claimed first moment of \(L\) by (3) and \(\log(D/K)\le\log(1+m)\).
The same arc estimate applies in (4) since the normalized root distance is \(|1-a_j\overline z|\) inside the circle and \(|1-z/a_j|\) outside it, with either expression valid on the boundary.
Convexity thus bounds \(\mathbb E e^{L/(2m)}\) without any separation assumption, and the contribution above the stated \(T\) is \(O(m^2(2m)^{-3})\).

For (5), the real constant in \(g/K\) has modulus at most \(1+m/(2K)\) for either sign of \(k\).
Nonnegative real parts of \(w_\pm\) give the stated linear bound, and the quadratic bound follows from \(|w_+-w_-|^2\le2(|w_+|^2+|w_-|^2)\).
The product majorant therefore holds with \(c=2\).
Each \(1+c w_\pm/K\) has real part at least one in the disk and modulus at least one almost everywhere on the boundary.
Its mean logarithm is the logarithm of its value at zero, even for an empty sign class.
This controls the positive logarithm of \(|g|/K\), while (3) bounds the mean negative part by the mean positive part.

I checked the adaptation of [C1790's derivative test](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) directly.
On \(B>t\), the distance to one is at most \(e^{-t}/(1-e^{-t})\).
Multiplication by the conjugate denominator gives real and imaginary numerators of trigonometric degree at most \(D\) for either sign of \(k\).
The derivative numerator has degree at most \(2D\), so splitting also at poles costs \(O(D)\) intervals per nonconstant component.
The image of the relevant set on each interval has length at most \(4e^{-t}\), giving a measure bound of \(O(e^{-t/2}/D)\) after division by the derivative threshold.
This yields (6), and integrating the tail with weights one and \(2t\) proves (1) since the negative part is bounded.

For \(|Y|>1\), \(V=1/\overline Y\), so the damping identity uses the correct phase.
The negative part of \(B-B_\epsilon\) is \(O(\epsilon)\), and integrating (6) from \(t_0\ge2\) bounds \(\mathbb E(B-t_0)_+\) by \(2\mathbb E L+O(\epsilon^{1/4})\).
This proves (7).
The modulus of \(U^j\) varies by at most one on each monotone piece split at level one, with zero variation for constant modulus.
The phase derivative of each linear factor has absolute integral at most \(2\pi\), including the boundary case where it equals \(1/2\) off the zero.
With jumps of size at most two at \(O(m)\) points, the resulting variation is \(O(jm)\), independently of \(A\).
Division by \(jK\) in integration by parts and absolute uniform convergence of the damped series give the stated logarithmic sum.
At the chosen damping, \(\epsilon^{1/4}=e^{-1}m/K\) and \(\log(1/\epsilon)=4+4\log(K/m)\), proving (2) also at \(K=m\).

### Source and scope

The polynomial mean identity proved locally is Jensen's formula as recorded in [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure), §1, pp. 1–2 of the cited preprint, with Haar probability and unit-circle roots allowed.
The submitted argument omits this attribution.
The local proof supplies the step in full, so adding the citation requires no change to the proof or its premises.
I checked the match against the retained source unit.
The review covers the indicated derivative test and its rational adaptation, with no reliance on the broader conclusions of C1790.
There are no separate examples in the submission.
Applications to cyclic quotients and Task completion lie outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1793_v1.md#statement) | Both moment estimates for all allowed parameters and signed decay for \(K\ge m\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1793_v1.md#argument) | All steps of (3)–(7), variation, averaging and deductions of (1) and (2). |
| [Finding](#finding) | [C1790](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Real and imaginary derivative test on monotone intervals only. |
