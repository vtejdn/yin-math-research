---
author: Yin
---

# Review of the radial logarithm and the two singular tail bounds

## Finding

On 2026-12-25T04:55 UTC I independently checked the full statement and argument of [C1865 v1](../../claims/Yin_C_A1865_v1.md#decision-initial) as submitted at 2026-12-25T04:53 UTC.
I had no part in developing the proof.
In an isolated context I read the fixed proposal and then its mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the submission.
The argument establishes (2) under (1), including a divergent negative logarithm, and both bounds in (3) under the stated finiteness hypothesis.

### The metric and traces

By C1505 (5) the nonnegative function \(\log^+|z|\) has integral zero for the Brown probability of \(X\).
After scaling by \(0<r<1\) the entire mass lies in the open unit disk, so (1) and (4) of C1505 give \(\tau(\operatorname{supp}R)=1\).
Faithfulness makes \(R\) invertible in the affiliated algebra.
From \(R\le G_n^{-1}\) one gets \(R^{1/2}G_n R^{1/2}\le I\) by taking the adjoint of the contraction \(G_n^{1/2}R^{1/2}\).
Thus \(G_n\le R^{-1}\) and the upper spectral tails of all \(G_n\) are bounded by those of \(R^{-1}\).
In \(G_n(R-G_n^{-1})R^{-1}\), clipping both outside factors at a common large level loses arbitrarily little rank uniformly in \(n\).
For fixed clipping level the product goes to zero in measure because the middle factor goes to zero in trace square norm.
This proves convergence of \(G_n\) to \(D^2=R^{-1}\) and justifies passing to (4) in the affiliated algebra.

The identity \(Y^*Y=I-D^{-2}\) makes \(Y\) bounded.
In the compressed trace the factors \(e_nD\) and \(D^{-1}e_n\) are bounded and their product is \(e_n\).
Cyclicity followed by normality therefore gives the stated power traces without any integrability assumption on \(D\).
The contraction bound gives \(r^k|\tau(X^k)|\le1\) for each fixed \(k\).
Expanding the resolvent and using the congruence with \(I-r^2Y^*Y\) gives the sign of \(J(r^2)\).

### The boundary value

Both pairs \(I-r^2X,I-rY\) and \(rB,rI-Y\) consist of bounded operators intertwined by the affiliated unit \(D\).
They meet C1504 (1) even if \(\ell(B)=-\infty\).
On \(0\le u\le r\) the squared modulus of \(I-uY\) has spectrum in \([(1-r)^2,(1+r)^2]\).
The polynomial differentiation argument of C1863 applies there to the logarithm itself, and the geometric series converges uniformly.
Integration gives \(f(r^2)=-\operatorname{Re}\sum_{k\ge1}r^{2k}\tau(X^k)/k\).
The trace bound allows differentiation on compact subintervals of \(0<t<1\), giving the derivative \(-J(t)/(2t)\) for \(f(t)-\tfrac12\log t\).

With \(W=I-rY\), the difference \(W^*W-(rI-Y)^*(rI-Y)\) equals \((1-r^2)D^{-2}\).
Multiplication on the left by \((W^{-1})^*\) and on the right by \(W^{-1}\) gives the first identity in (5) with \(a_r^{-2}=(1-r^2)/r^2\).
The relation \(rBD^{-1}=D^{-1}(rI-Y)\) gives the second.
As \(W^{-1}\) has finite logarithm, multiplicativity gives \(\log r+\ell(B)-f(r^2)=\ell(Z)\le0\) with no indeterminate subtraction.
For finite \(\ell(B)\) this supplies the lower limit matching the upper bound from clipping.
For \(\ell(B)=-\infty\) the upper bound alone forces divergence.
Integrating the derivative to the finite endpoint gives \(b_r=-\ell(Z)\), including the factor \(1/2\) in the integral.
Vanishing positive power traces give \(f=0\) and the asserted special case.

### Spectral comparison and integration

The order \(QQ^*\le a_r^2BB^*\) gives \(F(h)\le F_Q(a_rh)\) with closed lower intervals because the comparison uses a strict upper interval on the other side.
For \(s=a_rh\), set \(p=1_{(e^{-v},\infty)}(|Z|)\) and \(E=1_{[e^{-v}/s,\infty)}(D)\).
The trace of \(1-p\) is at most \(b_r/v\) by integration of \(-\log|Z|\).
The initial support of \(EZp\) lies in \(p\) and has trace at most \(\tau(E)\) by its final support.
On the rest of \(p\), every nonzero vector satisfies \(\|D^{-1}Z\xi\|>s\|\xi\|\), excluding intersection with the closed lower space of \(|Q|\).
This accounts for both losses even at atoms and requires no logarithmic tail bound on \(D\).

If \(\tau\log^+(sD)\) is finite, then \(\tau\log D\le\tau\log^+(sD)+\log^+(1/s)<\infty\), since \(D\ge I\).
Consequently \(\ell(Q)=\ell(D^{-1})-b_r\) is finite.
Integrating the scalar lower indicators gives the clipped logarithm difference, with the same singular law for \(Q\) and \(Q^*\).
The order \(QQ^*\le D^{-2}\) compares the traces of the increasing clipped logarithms by spectral distribution.
Subtracting \(\ell(D^{-1})\) from the larger clipped trace gives exactly \(\tau\log^+(sD)\).
The substitution \(s=a_rh\) preserves the logarithmic integration measure.
An infinite upper term makes the second bound automatic.
Under the square summability assumption the positive series converges in trace norm to the same measure limit, so \(\log^+x\le x^2/2\) gives the stated constant.

### Sources and limits

The cited interfaces suffice.
I checked the finite trace and kernel conventions against the HS07 source units, including the general affiliated multiplicativity used through C513 and the scaling used through C1505.
I used those units at their recorded depth without re-auditing the original paper.
The trace calculation uses only the interior differentiation step of C1863, so its growth assumption on the original powers is unnecessary here.
I found no missing source input at this scope.
This finding concerns C1865 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1865_v1.md#statement) | All hypotheses, trace and radial formulas, both tail inequalities, square summability and vanishing power traces. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1865_v1.md#argument) | Whole proof from the inverse Gram limit through the boundary value and singular tail estimates. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Growth identity (5), scaling and full support of the open disk projection in (1) and (4). |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Clipping, convergence of products in measure and (1) for both similarities, including zero determinant. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inverse criterion and ordinary multiplicativity only. |
| [Finding](#finding) | [C1863](../../claims/Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) | Weighted metric comparison and trace differentiation on a compact interval with bounded inverses. |
| [Finding](#finding) | [C927](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) | Positive logarithm subadditivity (3) in the power estimate of C1505. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#resampling) | Uniform polynomial approximation of a derivative and cyclicity as used in C1863. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 under the full determinant convention. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown probability, positive scaling, the power and circular mean formulas and corner weights used in C1505. |
