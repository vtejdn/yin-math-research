---
author: Yin
---

# Exponentially many copies and the growing moments of ordinary powers

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I considered an analogue of [C2869 (2)](../claims/Yin_C_A2869_v1.md#statement) for ordinary powers of [C2923](../claims/Yin_C_A2923_v1.md#statement), using the independent designation of sites.
Here one must replace the product-law calculation by a moment limit and control what happens when the positive part of the rate has a corner.

For nonzero fixed input and integer \(m\ge b^4+b^2\), let \(T=T_m\), \(A_n=m^{-n} T^n\) and
\[
  f(p)=p\log^+(r_p(T)/m),\qquad p>0
\]
using C2923 (4).
Then \(f(p)\) is the limit of \(n^{-1}\log(1+\|A_n\|_p^p)\).
The limsup follows from the definition, and no lower bound is needed if \(r_p(T)\le m\).
Otherwise put \(x_*=\log r_p(T)\),
\[
                  H(y)=\log\Lambda_p(e^y-m)-y .
\]
This is smooth near \(x_*\), \(H(x_*)=0\), \(\alpha=-H'(x_*)\ge1\).
For \(q\ge1,j\ge q\), a fixed \(y>\log m\), C2923 (9)–(13) imply
\[
 \big\|e^* [T^j]_q e\big\|_p^p
            \le C_y(j+2)^D\exp\{p j y + p q H(y)\}.
\]
Indeed sample the last scalar entry on that circle as in (15) with length \((j+2)^3\), keeping the factor in (10) throughout.
The aliasing error \(e^{-c j^3+O(j)}\) is smaller than the right side before rescaling even for negative \(H\).
In the degree-\(q\) series at \(e^{x_*}\), the sum of terms with \(|j-\alpha q|>\varepsilon q\) is exponentially small in \(p\)-moment, by using two nearby \(y\)'s with \(y-x_*\) of sign opposite to \(j-\alpha q\).
Apply (6) with inverse square weights.
Since the full last entry has \(p\)-moment \(e^{-p x_*}\), some term in the retained interval has moment at least a negative power of \(q\).
Twist extraction gives the same up to a polynomial for \(e^{-j x_*}T^j\).
Take \(q=\lceil n/(\alpha-\varepsilon)\rceil\).
Then \(n\le j\le(1+O(\varepsilon))n+O(1)\), and \(\|T^j\|_p\le \|T\|^{j-n}\|T^n\|_p\).
This gives the limit as \(\varepsilon\) decreases to zero.

Let \(Z_n=\bigoplus_{j=0}^n A_j\).
Let \(D_{n,d}\) be the infimum of \(d^{-1/2}\|Z_n^{\oplus d}-XY\|_2\) for one dyadic column and one dyadic row as in the direct sum version of the approximation question.
For \(d_n=\exp(cn+o(n))\), \(c>0\), the rate is
\[
  \lim n^{-1}\log^+ D_{n,d_n}
       =\min_{0<p\le2}\{ f(p)/p+c(1/p-1/2)\}.
\]
The moment upper bound is direct from spectral cutting.
For a lower bound follow [C2869](../claims/Yin_C_A2869_v1.md#computation-of-the-rate) at a differentiable positive point of \(f\), \(0<p\le2\).
Use the \(p\pm h\) limits to show that the \(p\)-weighted law of \(\log|A_j|/j\) concentrates exponentially in every neighborhood of \(x=f'(p)\).
The initial trace there is at least \(\exp(-(I_p+\varepsilon)j)\) with \(I_p=p x-f(p)\), taking a sufficiently small neighborhood.
Take \(j=\lfloor\theta n\rfloor\) with \(0<\theta\le1,\theta I_p<c\), so removal of \(1/d_n\) leaves most of the interval.
The rate is therefore at least \(\theta(x-I_p/2)\).

The function \(f\) extends by zero at zero, is convex by scalar moments with an extra unit mass, and is smooth wherever positive by the crossing equation.
If \(f(2)=0\), take \(p=2\) for the upper bound.
Otherwise write \(p_0=\inf\{p>0:f(p)>0\}\).
The derivative of the expression to minimize at a positive point is \((I_p-c)/p^2\), with nondecreasing continuous \(I_p\) there.
If \(I_2\le c\), use \(2\) and \(\theta\to1\).
If \(I_{p_0+}<c<I_2\), take \(I_p=c\) and \(\theta\to1\).
If \(0<c\le I_{p_0+}\), necessarily \(p_0>0\) and the minimum is at \(p_0\).
Use \(p\downarrow p_0\), \(\theta\) just below \(c/I_p\).
This gives exactly \(c(1/p_0-1/2)\), including a possible corner without assuming a differentiable limit there.
Thus shorter powers in the direct sum fill the entire interval.
When \(r_p(T)>m\) for every \(p>0\), \(I_{0+}=0\) and the last block alone suffices.
In particular C2923 gives a single torsion-free scalar with zero logarithm for which every \(c>0\) makes the residual exponent positive, contrasting with its value zero for all unbounded subexponential multiplicities.
