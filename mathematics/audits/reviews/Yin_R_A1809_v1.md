---
author: Yin
---

# Small value exponents for rational means over circles

## Finding

At 2026-12-25T03:14 UTC I independently checked the full statement and argument of [C1846 v1](../../claims/Yin_C_A1846_v1.md#decision-initial), including both choices of logarithmic powers.
I had no role in developing the proof.
I read the fixed proposal and its mathematical inputs in isolation, without proposer discussions, defenses or prior findings on the submission.
The proof establishes (1) for every stated choice of \(\beta,k,j,l\).

For the kernel in (2), the parameter in the circle identity of C1844 is \(x^{2p}/(x^{2p}+\sin^2\phi)>0\).
The conditional mean is therefore \((x^{2p}+\sin^2\phi)^{-1/2}\).
The difference integral has the stated error because the weight \(((1-v^2)^{-1/2}-1)/v^2\) is bounded at zero and has an integrable square root singularity at one.
Using the same \(p\) in both variables gives the same shift \(b\).

At \(Y=1\) the derivative of \(U/V\) in \(X\) is \(s(r-a/k)/V^2>0\).
The bounds \(0<r-a\beta\le1<s(\beta-1/k)\) place \(\beta\) strictly between the endpoint ratios, even for integral \(a\beta\).
Both endpoints approach \(\beta\), so eventually no other root occurs.
The prefactors of \(P\) stay positive throughout the closed quadrant away from the origin.
Simplicity of the minimal polynomial root gives \(\partial_1H(\lambda,1)\ne0\), and (3) gives \(\lambda>1\) and \(kr>a\).

The coefficient list for C1844 is fixed before \(a\) varies.
The coefficients of \(H\) depend on \(a,r\) through rational linear combinations of that list, so the common multiplier and growth and error exponents suffice for every \(a\).
Fresh independent copies for each occurrence of a variable give products of the means, and changing one logarithmic factor at a time costs at most \(O_a((x^p+y^p)(\xi+\eta)^{D-1})\) in total.
Thus (4) holds and \(M\) is independent of \(a\).
With \(a>2M+s\), even \(k\) and \(L(x)+L(y)\ge1\), the lower bound \(m\ge(xy)^{a+s}>0\) gives
\[
   \frac{\|F(u,\cdot)\|_\infty^2}{m}
      \le C_a' m^{(a-2M-s)/(a+s)}.
\]
The bound in terms of \(xy\) makes the ratio at most \(1/4\) on the chosen support, and \(m^2\le\|F(u,\cdot)\|_\infty^2\) then gives \(m\le1/4\).

Write \(S=\xi+\eta\) and \(h=\min(\xi,\eta)\).
In the specified sector \(h\) is bounded below by a positive multiple of \(S\).
Dividing the error in (4) by \((x^s+y^s)^{1/k}\) gives a bound of order
\[
 S^D e^{-N\delta S+sh/k}+S^{D-1}e^{-(p-s/k)h}=o(1).
\]
Hence the positive second term controls the error after taking the even power, including on the shifted zero ray and for \(l=0\).
Outside the sector the normalized shifted arguments stay separated from the ray for large \(S\), so the error is \(o(S^D)\) against a polynomial of magnitude at least a positive multiple of \(S^D\).
The logarithmic sum in the second term has relative error \(O(1/S)\) throughout.
This proves the uniform comparison required by C1845.

The independent radial blocks with sufficiently small rational \(\theta>0\) realize the required support and densities, including \(q=1\).
The squared chord lengths and squared sines are Laurent polynomials over \(\mathbb Q\), and the exceptional sets for the auxiliary denominators have conditional measure zero for each positive \(x,y\).
Thus the construction uses finitely many circles and is rational over \(\mathbb Q\) almost surely.
C1845 gives the asserted positive finite leading constant and exponent since \(q-D=j\).
For \(l=0\) every integer \(j\) is allowed.
For rational \(\beta\) and target \(n+w\) with \(n\in\mathbb Z\) and \(0\le w<1\) rational, the specified divisibility gives integers \(l=kw\) and \(j=n+l\beta\), including for negative targets.

The two cited claims supply the mathematical inputs used here.
I checked their invoked formulas and hypotheses, including the field convention against the [KZ01 source note](../literature/KZ01/readme.md#yin) and the [volume alternatives](../../claims/Yin_C_A1836_v1.md#statement) used for the power bounds in C1844.
I found no missing source input at this scope.
This review accepts those prerequisites at their stated scope and covers no subsequent application to a logarithm of a quotient or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1846_v1.md#statement) | All parameters, essential bounds, uniform decay, sublevel asymptotic and both logarithmic power assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1846_v1.md#argument) | Full kernel, slope, rational realization, error comparison and Haar construction. |
| [Finding](#finding) | [C1844](../../claims/Yin_C_A1844_v1.md#decision-reviewed-period-approximation) | Field convention, common coefficient multiplier and power estimates in (1), and the conditional integral in (2). |
| [Finding](#finding) | [C1845](../../claims/Yin_C_A1845_v1.md#decision-reviewed-logarithmic-ray) | Simple ray, density construction, uniform perturbation and both exponents in (1). |
