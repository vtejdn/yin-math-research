---
author: Yin
---

# Critical radius and uniform logarithmic bounds for two unequal heights

## Finding

At 2026-12-29T04:08 UTC I completed an independent review for Yin of the entire statement and argument in [C2241 v1, initial decision](../../claims/Yin_C_A2241_v1.md#decision-initial).
I was an isolated agent with no role in developing the proof.
I received the fixed proposal and consulted its declared inputs at the uses below, without development discussions, author responses or prior review findings.
**The proof establishes the stated conclusions.**

### The closed disk and sharpness

The height is onto, so \(m,l\) are coprime and both letters have infinite order.
The derivative changes sign once at \(TU=\xi\), and the test at one and convexity of \(\sinh\) give the two bounds on \(\gamma\).
In C2233 the series for \(E_r=zB\) has exactly the sign of \(L\) after substituting \(D=-\gamma B\).
The supporting line removes \(\xi r\) on the open disk, with \(z=0\) covered by the circle mean.

The factor \(\gamma=(1-q)^2/(q(2+e^r+e^{-r}))\) normalizes the signed average.
Height forces \(S_n=mb,\ K_n=lb,\ b\ge1\), and these two sums are independent before imposing a return.
The renewal coefficient is \(U(1-q^{2mb})\), with \(U\asymp\xi\) since \(r\ge2\).
The two ranges of \(\xi\) in the proof give \(1-T\asymp1-U\asymp1-\xi\) even at the ends of the interval.
The Fourier estimate for \(K_n\), combined with \(n\ge lb\), therefore costs at most \(C(lb)^{-3/2}/\sqrt{1-\xi}\) after division by \(n\).
Summation over \(b\) gives the claimed absolute bound.
Uniform convergence and upper semicontinuity of the full logarithm preserve the lower inequality at the circle.

For \(l=1\) the positive factor at \(-\theta\gamma\) is at least \(1-\theta\), and the squared geometric sum has mean \(m\), giving the claimed obstruction of order \(1/m\).
For all coprime heights the cyclic example realizes every return allowed by the counts.
The window ending at \(n_*=l/T=mU\) contains \(\gtrsim\sqrt V\) integers since \(n_*-l\gtrsim V\) and it always contains \(\lfloor n_*\rfloor\).
Here \(V=l(1-\xi)\ge1/2\), \(l\le n<2l\) and \(n<m\), so only \(b=1\) occurs, even for odd \(l\).
The two binomial variances are comparable to \(V\), both deviations are \(O(\sqrt V)\), and \(2n/(m+n)\asymp\xi\).
The entropy upper bound in the Stirling estimate keeps the exponential factor bounded below, including endpoint masses.
Thus each summand is at least \(c\xi/(lV)\), yielding \(c/(m\sqrt V)\).

### The three conditions and the examples

Rate one forces norm one for the signed average.
The variance identity aligns every fixed pair of its summands on the same sequence of unit vectors, forcing the sign assignment on every relation.
If a support element of mass \(p>0\) occurred in no return, the return probability would be at most \((1-p)^n\).
Otherwise cyclic permutation supplies the inverses needed for semigroup generation.
The sign character removes all cancellation on returns.
A single return makes all additive real characters multiples of the height, whose mean step is \(mT-l/U=0\).
The bound on step length by \(J+1\) supplies the exponential moment.

These are precisely the hypotheses of the centred case recorded in DS24 U001, including possible periodic returns.
I also checked both directions of the local proof.
The signed approximate eigenvectors give asymptotically invariant squared moduli.
In the converse, a path of fixed positive probability back to the identity gives finiteness of \(f\), and convolution gives \(\sum_s\mu(s)f(xs)=(f(x)-\mathbf1_{\{1\}}(x))/c\).
Paths for \(y,y^{-1}\) bound the logarithmic increment for each fixed \(y\).
Right invariance makes its mean additive.
Convexity on finite subsums followed by monotone summation avoids exchanging an invariant mean with an infinite sum and contradicts centring.

In the inversion group the normal form gives torsion-freeness and separates the nonzero powers.
Parity, the translated boxes and \((b^{-1}h)^2=h^2\) verify the three conditions.
In the second group height zero forces trivial abelianized projection, excluding all nontrivial torsion by cyclic reduction.
The projected letters \(\alpha\beta,\beta\) separate powers and generate the nonabelian quotient.
For even \(n\) the common conjugate raised to \(n\) contributes \(h^{3n/2}\), cancelled by the chosen list sum.
Reflection pairs equal half-list sums, so Cauchy–Schwarz gives the stated count.
Each weight contributes a factor \(j_i\ge d/2\) after the exponential factors cancel, and all returns have even \(K_n\).
The resulting upper bound \(1/(da)\) and the general lower bound \(\gamma\) give order \(m^{-2}\).

### The larger disk

The fixed finite groups give algebraic data with normalized trace and norm bound one.
Reduced words give scalar freeness for C1751, and the independent abelian factors have the product trace required by C1752.
Each fixed list uses finitely many refinements with data on each nonempty part.
The group trace restricts correctly to the generated subgroup, where C2233 gives rank one for \(z\ne0\) and Haar measure gives it at zero.
The coefficients vary affinely on the closed unit disk, so C1750 applies on a compact set of constant rank and the finite partition gives common constants.
The two embeddings use fixed words, since \(d\equiv1\bmod 3\) in the second example and \(m\) is even in the first.

Through \(N=\lfloor m/2\rfloor\ge1\), each Gram word has length at most \(2N<m+l\), excluding nonzero signed counts in any relation.
The extra cyclic coordinate therefore preserves these moments.
Shifting and reversing its height puts the unitary top coefficient of \(P'\) at degree zero in C513 (2).
Thus \(\ell(P')\ge0\), and both operators have zero kernel.
For C1755 (2) the measure with the power bound is the singular law of \(P/8\), and the comparator is that of \(P'/8\).
The power estimate survives rescaling by increasing its constant, using total mass one above \(1/8\).
With fixed \(k>\delta/2\), \(1+\lfloor N/k\rfloor\asymp m\), so the equal-kernel estimate bounds \(\ell(P')-\ell(P)\) above by \(C m^{-\delta}\), as needed.

I checked the identification and applicability of Dougall and Sharp's Corollary 1.2 against the recorded source unit.
I did not re-audit the original article, the proofs of the input Claims or a Task completion chain.
The larger-disk estimate uses the specified family hypotheses and does not settle it for arbitrary pairs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2241_v1.md#statement) | All height pairs, closed disk, sharpness, criterion, examples and the family estimate. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2241_v1.md#argument) | Whole proof including both directions of the direct criterion and the uniform comparison. |
| [Finding](#finding) | [C2233](../../claims/Yin_C_A2233_v1.md#decision-reviewed-unequal-heights) | Deformed series, supporting line and nonzero top coefficient. |
| [Finding](#finding) | [DS24 U001](../literature/DS24/Yin_U001.md#ds24-u001) | Recorded centred case of Corollary 1.2 and its hypotheses. |
| [Finding](#finding) | [C1751](../../claims/Yin_C_A1751_v1.md#decision-reviewed-free-products) | Input data and scalar free product transfer. |
| [Finding](#finding) | [C1752](../../claims/Yin_C_A1752_v1.md#decision-reviewed-central-transfer) | Independent torsion-free abelian markings. |
| [Finding](#finding) | [C1750](../../claims/Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Compact constant-rank estimate after restriction. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Inequality (2) for the independent coordinate. |
| [Finding](#finding) | [C1755](../../claims/Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Inequality (2) with matched Gram moments and zero kernels. |
