---
author: Yin
---

# Review of the cyclic orbit test for the logarithmic determinant

## Finding

At 2026-12-30T23:33 UTC an isolated agent independent of proof development checked the whole statement and argument of C2629 v1 for Yin.
The initial inputs were the fixed mathematics, the indicated direct dependencies, the A0006 v2 contract and the applicable rules.
The reviewer received no development discussion, author defense or prior verdict on this proof and used no earlier review findings.

The argument establishes (2), the finite grid test, both boundedness comparisons and the fixed example (3).
In particular (3) rules out a uniform bound in \(n\) on the normalized sum of squared maxima even for one injective integral scalar with zero logarithm.
Whether the weighted sum is bounded for every torsion-free input remains open.
This review supports the reduction and example only and gives no completion finding for A0006 v2.

### The orbit and the scalar estimates

With the summed matrix trace, the extra circle contributes \(K\) times the mean of \(\log|1-w|\), which is zero by C2449 with coefficients \(1,-1\).
That logarithm is absolutely integrable and the positive part of \(\log|A_0|\) is bounded, so the equality persists at negative infinity.
The circle factor has no kernel.
The input to C2601 already has size \(K\), and \(\|X\|_{\ell^1}=2(\|A\|_{\ell^1}+K-k)\) gives the claimed bounds for \(Z\) and \(M\).
The new direct and free products preserve torsion-freeness by projection and the reduced form of a cyclically reduced word.

For the left convolution convention, \(g^l s_{11}^{-1}=s_{11}^{-1}w^l\) puts the whole orbit in the first family.
In C2628 v2 (7) the one-family numerator is \(2I/u+(D+u)^{-1}\).
Taking its negative imaginary part gives (6) with denominator \(9K\), and equality of the diagonal measures gives \(b\) at the unit input.
The disk inequality yields \(|s|^2\le4\Re s\), so the second moment in (4) is at most \(2\Re s+|s|^2/2\le4\Re s\).
Writing \(\eta=\Im u\), Cauchy–Schwarz gives \(2b\le9K\eta|m|^2\le3b\).
The upper bound in (5) follows from the compression bound \(3/(9K\eta)\).

In \(U^*f(X^*X)U\) the off-diagonal terms before numerical mixing shift the \(v\)-coordinate by a nonzero amount.
The remaining coefficients on the powers of \(w\) are the average of the \(G\)-traces of the diagonal terms, which gives (7) with the factor \(1/K\).
Continuity makes a value attained at a single angle a lower bound for the essential supremum.
At \(-\Re u\in[0,4]\) the padding therefore gives \(\mathcal R^2\ge b/(18K\eta)\ge |m|^2/6\).
If \(|u|\ge4\), the same half of the spectral law contributes at least \(1/8\) to (4), forcing \(|s|\ge1/32\) and then \(|u|\le65\sqrt2/(18K)<4\) on the stated region.
For \(\Re u>0\), \(0<\Re m\le yb/x\le b\) suffices for the remaining lower bound.

For (8), \(\Re m\le b\) implies \(0\le |m|+\Re m\le3b\), and integration of the positive kernels costs at most \(\pi\).
At fixed \(y>0\) the integrands are bounded, and integrating \(-\Re m\) produces the logarithm with numerator at \(a\).
The squared denominator ratio has minimum \(1/5\) at \(t=3y/2\) and maximum \(2\) at zero.
At any center \(q>0\) and height \(r>0\), the disk bound gives \(\mu([q-r,q+r])\le2r b(q,r)\le8r/q\).
At \(q=a\) the resulting mean of \(\log^+(a/|t-a|)\) is at most \(1+\log8\).
The other endpoint errors cost at most \(\log3+\tfrac12\log5\), giving the asserted error below six.

### Integral columns, discretization and uniformity

The substitution of \(P_j\) in the Chebyshev residual of C349 with squared endpoints \(1,1+h^2\) gives \(X_j,Y\) exactly.
Here \(|nt-j|\le h\), and the hyperbolic cosine series gives \(T_h(Y)\ge3\).
In the variable \(t/L\), the coefficient sum of \(X_j\) is at most \(1+2(nL+j)^2/h^2\le3\).
Dividing the difference of the Chebyshev values by \(Y-X_j\) costs at most \(h3^{h-1}3^h\) in coefficient sum.
Multiplication by \(2/(h^2T_h(Y))\) leaves the sum below \(9^h\) and the degree at most \(2h-2\).
Fewer than \(2h\) coefficients are rounded, so the bound \(2h(1+h^2)2^{-8h}\) on the rounding error in the residual is below \(1/6\) even at \(h=2\) and decreases thereafter.
The factor \(d\) clears both denominators.
Using \(M/L\) on a unit column bounds the coefficient sum of the stack by the stated product, and the extra linear factor keeps its degree below \(2h\).
Its scaled Gram polynomial is \(P_j(R_j/d)^2\), between \(1/(4P_j)\) and \(9/(4P_j)\) on the full spectral interval.

Convolution on each right orbit multiplies the same scalar Fourier polynomial by the corresponding component in (1).
Density in circle \(L^2\) and continuity of the vector norm give the exact norm of the restriction.
Since the exponent of \(w\) sends \(g\) to one, each orbit has a unique representative of exponent zero.
Every term of \(M\) has exponent of absolute value at most one by the factor \(|1-w|^2\).
The grid thus needs only finitely many label equalities, and the nearest angle loses at most \((4h^2+2h)\pi/(128h^2)<1/2\) of the maximum.
This uses one angle for the entire vector and entails no decision procedure for the group.

The mesh intervals cover \([1/n,1/2]\) even at \(n=4\).
The two-sided factor three for the kernels, followed by the Gram bounds at the unit vector and on the orbit, gives \(1/12\) and \(27/4\) in (10) after taking geometric means.
All the \(a_j\) are positive and their squared sum is at most \(27\pi/4<24\).
The lower estimate uses \(6+\sqrt2\pi<12\), \(12\sqrt6<30\) and \(S_n\ge0\).
For the upper estimate \(6+3\pi<16\) and \(27\sqrt{3/2}/4<9\).

Monotone convergence along even \(n\) and injectivity give the asserted limit of \(B(1/n)\) by C2601 (1).
For example a common bound \(S_n\le C\) gives
\[
 \mathcal P_G(A)\ge-\tfrac K2(30C+12+\log2+\log K+2\log3).
\]
Conversely \(\mathcal P_G(A)\ge-F\) gives \(S_n\le9(\log(L+1/2)+2F/K+16)\).
The extension in C2541 uses individual finiteness on injective inputs across the entire torsion-free class before invoking integer ranks.
The selected square has unchanged positive spectral mass and its upper counts never increase, so the increasing truncated logarithm gives the required direction.
For explicit bounds one takes maxima over all smaller or equal orders and coefficient sums, including zero for rank zero.
No rank assumption is needed for an individual injective input over an arbitrary group.

### The fixed example

At \(a=0\) and \(t=T/2\), C1849 (1) gives the tail of \(A^*A\) with leading coefficient \(2v>0\) in units of \(T^{-2}\).
The shift quotient and the direct sum of integer lamp groups are torsion-free.
The lower tail survives padding and multiplication by the circle factor since that factor is at most four after squaring.
The upper split costs \(O(e^{-T/4})\) in addition to the tail at \(T/2\).
The resolvent average \(p_D(e^{-T})\) lies between half the mass up to \(e^{-T}\) and the mass up to \(e^{-T/2}\) plus \(e^{-T/2}\).
In C2628 v2 (7) at the positive shift \(t=e^{-T}\), the new argument is at least \(t/(3K)\), giving \(p(t)\gtrsim T^{-2}\) first.
Its upper bound \(CtT^2\) then has negative logarithm \(T-O(\log T)\), which gives the reverse estimate.
The two comparisons with \(p(e^{-2T})\) and \(p(e^{-T})\) prove (11).

In the permitted blocks \(e^{-2T}\ge n^{-1/2}\), so rounding preserves \(R/r\ge e^T/2\) and adjacent dyadic blocks share only an endpoint.
The integral of \(b\) costs \(O(\mu([0,2R])+p(R))=O(T^{-2})\).
The integrated real part with the minus sign gains at least \(T/2\) per unit mass up to \(r\), hence at least \(c/T\).
Above \(2R\) the loss is \(O(p(R))\).
In the intervening interval the logarithmic singularity costs at most the integral of \(\min(CT^{-2},8e^{-v})\) over \(v\ge0\), of order \(O(T^{-2}\log T)\), by the same disk estimate at \(q=R\).
Thus (12) gives \(\sum a_j u_j\gtrsim 1/T\) and \(\sum a_j^2\lesssim T^{-2}\) on each block.
Their quotient bounds the maximum of \(u_j/a_j\) from below, and Cauchy–Schwarz forces a positive constant lower bound on each block sum of \(u_j^2\).
The largest dyadic \(T\) exceeds \((\log n)/8\), and the number of blocks grows as \(\log\log n\), proving both parts of (3) for every sufficiently large even \(n\).

### Source scope

The direct mathematical inputs below supply the stated formulas and hypotheses at their actual uses.
I found no missing substantive source for these steps.
The review takes the underlying results of those fixed inputs as given beyond the interfaces checked here and does not independently certify their full dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2629 v1 statement](../../claims/Yin_C_A2629_v1.md#statement) | All hypotheses, quantifiers, constants, finite tests, equivalences and the example. |
| [Finding](#finding) | [C2629 v1 argument](../../claims/Yin_C_A2629_v1.md#argument) | Whole proof through (12) and the block deductions of (3). |
| [Finding](#finding) | [C2628 v2 incoming families](../../claims/Yin_C_A2628_v2.md#two-incoming-families-and-the-sum-of-three) | Identification of the translated first family. |
| [Finding](#finding) | [C2628 v2 diagonal measures](../../claims/Yin_C_A2628_v2.md#finite-integral-columns-at-different-scales) | Common continuous spectral law at single inputs. |
| [Finding](#finding) | [C2628 v2 complex shifts](../../claims/Yin_C_A2628_v2.md#complex-shifts-and-arbitrary-spectral-weights) | One-family compression, moment and disk bounds, and positive real shift identity. |
| [Finding](#finding) | [C2601 v1 construction](../../claims/Yin_C_A2601_v1.md#statement) | Power of two, mixing order, integrality, group and coefficient sum. |
| [Finding](#finding) | [C2601 v1 formula (1)](../../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) | Injectivity and exact change in summed logarithm. |
| [Finding](#finding) | [C2449 v1 circle calculation](../../claims/Yin_C_A2449_v1.md#rows-and-a-variational-bound) | Scalar logarithmic mean at coefficients one and minus one. |
| [Finding](#finding) | [C349 v1 residual](../../claims/Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev substitution and normalization only. |
| [Finding](#finding) | [C2541 v1 consequences](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Class-wide injective reduction and transfer of finite complexity bounds. |
| [Finding](#finding) | [C1849 v1 statement](../../claims/Yin_C_A1849_v1.md#statement) | Zero drift, injectivity, mean logarithm and squared singular tail. |
| [Finding](#finding) | [C1849 v1 mass estimate](../../claims/Yin_C_A1849_v1.md#from-the-gain-to-the-mass) | Applicability of the error estimate at zero drift. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, individual and uniform quantifiers and scope of the reduction only. |
