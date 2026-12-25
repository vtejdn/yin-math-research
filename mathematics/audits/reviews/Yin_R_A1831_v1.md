---
author: Yin
---

# Independent review of logarithmic tails at prescribed angles

## Finding

At 2026-12-25T05:08 UTC I reviewed the complete [C1868 submission](../../claims/Yin_C_A1868_v1.md#decision-initial) dated 2026-12-25T05:07 UTC as a separate agent for Yin.
I had no part in developing the proof and received the fixed proposal, its mathematical inputs and the applicable rules in isolation, without prior findings on the submission, development dialogue or author defenses.
I find the statement and argument correct given the circle criterion of [C1867](../../claims/Yin_C_A1867_v1.md#decision-initial).
That input was open at the supplied initial decision.
I checked its use and the singular value comparisons here, leaving the separate assessment of the circle criterion to its own review.

For \(|\zeta|=1\), the identity \(|1-\zeta z|=\max(1,|z|)|1-\zeta\alpha(z)|\) gives the Brown formula in the required orientation.
The folded logarithm has mean zero and positive part at most \(\log 2\), so its angular absolute integral is at most \(2\log 2\), including boundary points by the stated radial domination.
This justifies both averaging operations even if the potential is infinite at individual angles.
For \(a=\zeta\alpha(z)\), the difference \(|1-ra|^2-r|1-a|^2=(1-r)(1-r|a|^2)\) gives (1).
The derivative in the proof has the stated negative sign and factor \(1/(2r)\), so nonnegative integration up to the boundary gives (5) also when the integral diverges.
For bounded \(X\) with \(L=0\), the Brown measure lies in the closed disk.
At radii with \(s\|X\|<1\) and \(0<s<1\), comparison of the nonconstant Fourier coefficients identifies every \(\tau(X^n)\) with the corresponding Brown moment.
Their moduli are therefore at most one, giving the asserted series at every \(u<1\) and \(J_\zeta=1\) for vanishing positive power traces.

In the bounded factorization the iterates increase from \(I\) to a bounded strong limit, and inversion is strongly continuous there by the resolvent identity with the limiting inverse on the right.
The identities \(Q+X^*Q^{-1}X=(1+h^2)I+X^*X\) and \(QW=X\) verify the constant and linear terms of the factorization.
The difference \(D^2-h^2I-W^*D^2W\) equals \(X^*(I-Q^{-1})^2X\).
Thus \(D\ge hI\) and \(\|Y\|^2\le 1-h^2/\|D\|^2<1\).
Multiplicativity cancels the similarity factors and leaves the constant \(\tfrac12\tau\log Q\).
Along the whole radial path the squared modulus is bounded below by \((1-\|Y\|)^2 I\), so the trace differentiation argument of C1863 applies directly with no added regularizer.
Poisson averaging of the absolutely convergent series and the positive difference \((1-r)(I-rY^*Y)\) give (6) with the stated sign.

For fixed \(h>0\), clipping the regularized logarithm at \(A>\log h\) bounds the error from changing \(X\) to its truncation by \((A-\log h)\tau 1_{(K,\infty)}(|X|)\), using the discarded right support.
The upper excess is dominated in singular value coordinates by that of \(\log(1+h+|X|)\), integrable by hypothesis.
Both estimates are uniform in angle, which passes (6) to affiliated \(X\).
Subtracting the finite potential gives (2) by the maximum of the Poisson kernel, and an infinite negative potential gives \(d_r=+\infty\).
The hypothesis on \(J_\zeta\) makes (5) finite with bound \((C/\delta)(1-r)^\delta\) for \(r\ge1/2\).
Since \(P_r F_0\) is finite this also forces \(F_0(\zeta)>-\infty\).
The stated choice of \(r\) gives (4) with \(C'=4+2^{-\delta}C/\delta\).
For zero mean one can let \(r\uparrow1\).

At \(h=e^{-t}\) the two scalar comparisons bound the regularization error between the excess of the negative logarithm above \(t\) and its excess above \(t/2\) plus \(e^{-t}/2\).
They allow \(+\infty\) at zero and give (3) by the product trace.
For a nonnegative depth \(V\), \(V1_{\{V>2t\}}\le 2(V-t)_+\), so decay of excess means is exactly uniform integrability.
C1867 applies to the angular average under the stated uniform \(H_t\) hypothesis, which controls the finitely many power terms once the dyadic exponent in its upper estimate has been fixed.

For the folded distance \(w\) and \(\epsilon=1-r\), the fraction \(\epsilon(1-r|\alpha|^2)/(rw^2)\) in (1) lies between \((\epsilon/w)^2\) and \(2(\epsilon/w)^2+4\epsilon/w\) for \(r\ge1/2\).
This gives both logarithmic excess tests in the proof, and unfolding changes the depth by at most \(\log 2\).
For necessity, subtracting scalar translates of \(X\) gives exactly the chordal perturbation bound, so the common Lipschitz constant \(1/(2h)\) controls \(P_rF_h-F_h\) at fixed \(h\) without any common operator norm bound.
Uniform decay of \(g_h\) at all angles then controls both the mean and \(d_r\).
For sufficiency (2) first fixes \(r\) using only the prescribed pairs and then uses the full mean estimate for their operators.
This verifies the restriction to pairs in precisely the direction claimed.

I used the two HS07 results at their recorded statement and applicability scope without reauditing the source proofs.
The bounded zero-growth comparison in C1865 supplies context only.
This finding covers C1868 and its cited interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1868 statement](../../claims/Yin_C_A1868_v1.md#statement) | All estimates, extended values, both uniformity directions, prescribed pairs and the trace specialization. |
| [Finding](#finding) | [C1868 argument](../../claims/Yin_C_A1868_v1.md#argument) | Complete proof including the positive regularization, truncation and the order of uniform limits. |
| [Finding](#finding) | [C1867 initial input](../../claims/Yin_C_A1867_v1.md#decision-initial) | Product trace, excess means and the uniform circle criterion as stated. |
| [Finding](#finding) | [C1867 singular values](../../claims/Yin_C_A1867_v1.md#logarithms-and-singular-values) | Rank and bounded perturbation comparisons for affiliated operators. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential at every scalar for finite positive logarithm. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on the bounded invertible factors. |
| [Finding](#finding) | [C1863 reviewed result](../../claims/Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Trace differentiation on uniformly invertible bounded paths only. |
