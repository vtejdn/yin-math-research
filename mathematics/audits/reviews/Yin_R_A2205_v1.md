---
author: Yin
---

# Independent review of logarithmic shifts from finitely many moments

## Finding

At 2026-12-29T04:03 UTC I independently checked for Yin the entire [initial proposal of C2240 v1](../../claims/Yin_C_A2240_v1.md#decision-initial) dated 2026-12-29T04:01 UTC.
I had no role in developing the proof.
I read the fixed statement and argument, then the required mathematical inputs, without access to the development discussion, an author defense or earlier review findings.
The argument establishes (1)–(6) and the stated sharpness examples.

### Polynomial comparisons

In (1) the squared modulus of the normalized exponential sum from C1755 gives the trigonometric polynomial and its pointwise bound without a hypothesis on the spectral mass near zero.
On the negative axis the average squared difference of the two indices gives the linear lower bound for \(K_n(-s)\).
For \(n\ge2\) it dominates \(1+n^2s/4\), which suffices for the uniform shift bound.
Division by \(t+s\) and integration preserve the required degree because of the zero at \(-s\).
In the excess integral, splitting at \(h\) gives \(1+\log(h/(x+s))\) below the split and \(h/(x+s)\) above it.
Both are bounded by the stated logarithm, so the upper comparison extends continuously to \(s=x=0\) while the lower logarithm may equal \(-\infty\).
The common zeroth moment cancels the scaling constant \(2\log R\) even for different input algebras.

For (2), \(2(k-1)\le N\) and the two translates of each cosine of frequency \(j\) sum to \(2\cos(j\theta)\cos(j\theta_0)\).
Thus their sum has the required degree in the original spectral variable.
The squared kernel gives \(E(x)\le C_0/k^2\) and \(xE(x)\le C_0/k^4\), including the continuous limit at zero.
Since \(v\le 2u+8a/(a+b)\) and the reverse bound holds, both mixed terms have the claimed order and the product of the errors is \(O(k^{-4})\).
Reflection covers the other endpoint.
This also works for \(a=0\) or \(b=0\) and for \(N=1\), where \(k=1\) and the integrated polynomial is constant.

### Transport of short words

In the [finite circuit used by C2232](../../claims/Yin_C_A2214_v1.md#counting-calls), each call has its own auxiliary variable after enlargement.
Consequently even a reused output contributes only one changing letter before multiplication by the next \(x^*\).
The diagonal \(A\) contributes at most one per summand, so a product of \(N\) Gram entries has at most \(4N\) changing letters.
Transport preserves them site by site and preserves the coefficient trace in the comparison.
Each syllable deleted in reducing an identity word is built from a subword of the original transported letters at that site.
Its central coordinates therefore vanish by (3), or by the total count for the common-coordinate variant.
Projection gives the converse.
For independent coordinates the quotient of the new pair has nonzero central component, and for a common coordinate the assumed infinite order is preserved.
The lifted pair thus satisfies C2232 (4) with the same targets, commutations and call counts.
The gain is finite, so the decreasing limit at zero is valid, and extra output rows increase the regularized Gram logarithm.
I read primitivity on \(\langle g,h\rangle\), the domain of the character in C2232.
Thus \(\gcd(m,l)=1\) and any nonzero count vector of an identity word has \(\ell^1\)-norm at least \(m+l\).

### The pencil, the tail and necessity

Adding a central coordinate solely to \(h\) preserves the required own moments under its signed count condition.
After shifting and reversing the coordinate, the constant coefficient is the unitary \(-h\) and all remaining coefficients are bounded in the original group algebra.
C513 (2) applies with full logarithm, also to the independent trinomial using the height of \(h\).
Substituting \(a=4c,\ b=4\) into (2) gives the claimed absolute bound uniformly for \(0\le c\le1\).
For (6) the regularized integrand on \([0,\sqrt d]\) is bounded above by \(-\tfrac12\log n+O(1)\), and its global upper bound is uniform.
Nonnegativity of its integral thus bounds the mass there by \(O(1/\log(2+n))\).
Outside this interval the bounded remainder costs at most \(d/2\) for large \(n\).
The layer integral of \(\log^+(d/x)\) allows an infinite value, including at a kernel.

In the cyclic examples \(2N<m+1\) suffices for the Gram moments and hence for the own moments of the positive square.
The zero-free second factor has mean logarithm \(\log(1-1/(2m))\) and modulus at least \(1/2\).
The positive square doubles the logarithmic deficit.
For the pencil the parenthesis is at least \(3/4\) and the mean of the squared geometric sum is \(m\).
The three deficits are thus at least a constant times \(1/m\), with finite logarithms.
The linear or quadratic lower bounds in the circle angle give the stated rescaled integrals, convergent both at zero and at infinity.
The required shifts are consequently bounded below by constants times \(m^{-2},m^{-4},m^{-4}\), respectively, with \(m\) comparable to \(n\).

I checked the cited project inputs at their uses and found no unresolved source issue there.
This review leaves their upstream proofs and external sources unaudited and makes no Task completion judgment.
In particular (6) retains the full integral below \(d\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2240_v1.md#statement) | All shifts, short relation variants, tail estimate and orders of necessity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2240_v1.md#argument) | Whole argument including degree, endpoints, graph transport, height, singular integral and cyclic examples. |
| [Finding](#finding) | [C1755](../../claims/Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial kernel and its first two powers, without using the measure decay hypothesis. |
| [Finding](#finding) | [C2232](../../claims/Yin_C_A2232_v1.md#decision-reviewed-correlated-cost) | Circuit conventions, transport, graph word rule and comparison (4) for the lifted pair. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Inequality (2) for the pencil and the independent trinomial after translating the top coefficient. |
