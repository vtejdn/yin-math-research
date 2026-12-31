---
author: Yin
---

# Left inverses below two and inverse moments of finite compressions

## Finding

At 2026-12-31T15:23 UTC I independently reviewed the entire statement and argument of C2764 v1 for Yin.
I was a separate agent outside proof development and received the fixed mathematics, the relevant contract and the review instructions without development dialogue, defenses or prior findings.
I found the argument valid, including the reduction for the class of all torsion-free groups.
The reduction leaves the truth of the two lower bounds on that class open.

### The bounded left inverses

For a contractive \(m\)-by-\(k\) matrix \(X=W|X|\), the cutoff inverse \(\mathbf1_{(\delta,1]}(|X|)|X|^{-1}W^*\) has product with \(X\) equal to \(\mathbf1_{(\delta,1]}(|X|)\).
The discarded projection tends to zero in trace square norm by injectivity and finiteness of the summed trace.
Finite Fourier truncation of each cutoff inverse is available in that norm, and right multiplication by \(X\) is contractive there.
For a resulting finite matrix \(T\), put \(B=[TX]_1\).
Then \(\|B-I\|_{\rm HS}\le\|TX-I\|_2\), so \(B^{-1}\) exists with bounded norm for small errors.
With \(U=B^{-1}T\) the error is \(B^{-1}(TX-B)\), whose identity coefficient vanishes and whose trace square norm tends to zero.
This justifies (3) without assuming a bounded inverse for \(X\) or any coefficient space estimate for a spectral projection.
Rescaling \(X\) only rescales the left inverse.

In the contracted tree of C2761 a cancellation of consecutive opposite letters with intervening identity retraces the same edge.
Expanding the type-zero stars therefore gives each nonroot site just one parent coset.
The reading at \(a_i g\) uses that child coset once, and the inputs \(a_b^{-1}v a_i g\) other than \((v,b)=(1,i)\) belong to one parent row only.
The excluded term gives \(I\) after summation by C2761 (6), since \([E]_1=0\).
The remaining blocks with \(v=1\) have squared norms summing to one with at least four positive summands, even for \(k=q=1\).
There are finitely many types, giving a common maximum \(\theta_0<1\).
For \(v\ne1\) the coefficient is \(E_{v^{-1}}\) between unitaries.
Summing first over \(b\) gives the weight \(x_*\), and (6) bounds the remaining sum by \(1/x_-\) after division by \(x(g)\).
This gives the stated \(a\eta^2\) error bound on squared block norms.

For \(1<p<2\) the sum of the \(p'\)-powers of block norms in any row is at most \(\theta^{p'-2}(1+a\eta^2)\).
Rowwise Hölder and the disjoint child lists give exactly the claimed operator bound, with column summation giving \(\theta\) at \(p=1\).
Its limit as \(\eta\) decreases to zero is strictly below one at each fixed \(p<2\).
The scaling is bounded in both directions, the disjoint readings have bounded length, and the finite convolution \(U\) is bounded on these spaces.
Thus the geometric inverse in the stated order gives a left inverse on the whole space by density.
Inverting the free basis and taking adjoint coefficient matrices preserves every estimate used in this reading.
If \(L_1 AP=I\) and \(L_2P^*=I\), then \(L_1L_2Y=I\).
No uniformity as \(p\) approaches two is needed.

### Logarithms and compressions

The opposite signed pairs give augmentation \(I\) for \(P\), and every nonconstant coefficient is divisible by \(q\).
Submultiplicativity of the coefficient sum gives the factor \(k^2(1+lq)^2\).
Choosing \(a_1\) as height generator puts \(a_i a_1^{-1}\) in the kernel for \(1\le i\le l\), so C513 (2) applies with invertible constant \(I\) and bounded leading coefficient.
It gives injectivity and a nonnegative logarithm for \(P\), bounded above by \(k\log(1+lq)\) with the summed trace.
The subgroup inclusion preserves the law of \(A\), and \(P^*\) has the same logarithm as \(P\).
The quadratic form of \(Y\) is strictly positive on nonzero vectors.
Ordinary determinant multiplicativity therefore gives (1) with zero omitted as well, even when the determinant of \(A\) is zero.

The square root in \(X_0\) need only be in the group von Neumann algebra for C2761 (4).
For the eigenvalues below \(e^{-u}\), the whole corresponding subspace of the compression lifts to the required strict norm inequality at \(t=u/2\), since \(c\ge1\).
Injectivity makes \(p(t/2)\to0\) in the notation of C2761, so both terms in the minimum in (4), divided by \(t\), tend to infinity.
For any \(b>s\) the resulting count bound gives
\[
  \operatorname{Tr}Y_V^{-s}\le \dim V+\frac{sC_b}{b-s}k|F|
\]
by integration of the finite eigenvalue list.
There is no dependence on \(F\) or \(V\) in \(C_b\).
Applying this estimate at order \(s/\epsilon\) and using concavity of \(z^\epsilon\) on the normalized list gives (2) for the full stated range.

### Scope of the two tests and sources

At \(q=1\) the free product preserves torsion-freeness by cyclic reduction.
Write \(-F(n,u)\) for a restricted lower bound at size \(n\) and coefficient sum at most \(u\), taking finite maxima of costs if necessary.
For the injective test of C1697 with \(u=\|L\|_{\ell^1}\), both \(q'\) and \(\|q'J\|_{\ell^1}\) are at most \(u\).
With \(l\) chosen at size \(n\), (1) and C1697 (5) give
\[
 \tau\log D\ge -2F(n,n^2(1+l)^2u)-4n\log(1+l)-2n\log u-\log 2 .
\]
The same implications preserve individual finiteness.
C1697 supplies the passage from these tests to arbitrary inputs, including singular matrices.
Bounded integral coefficient sum and size permit only finitely many word templates using one letter per occurrence, and specialization can only decrease the coefficient sum.
The converse follows by restriction.
For the unrestricted group class the unconditional scalar of C1114 has divergent negative logarithm by its nonintegrable tail and is injective.
The finite additive cost at \(k=1\) preserves that divergence.

I verified the cited project inputs at their uses and found no missing substantive source for the new deductions.
I used the earlier claims at the indicated interfaces without independently reauditing their full chains or underlying literature.
This finding covers C2764 only and supplies no completion verdict for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2764 statement](../../claims/Yin_C_A2764_v1.md#statement) | All hypotheses, bounds, quantifiers and consequences. |
| [Finding](#finding) | [C2764 argument](../../claims/Yin_C_A2764_v1.md#argument) | Whole proof with both lower-bound transfers and the scalar example. |
| [Finding](#finding) | [C2761 statement](../../claims/Yin_C_A2761_v1.md#statement) | Matrix (1) and support bound (4) for a bounded injective contraction. |
| [Finding](#finding) | [C2761 argument](../../claims/Yin_C_A2761_v1.md#argument) | Tree, weights, disjoint reading, blocks in (9) and the subspace estimate. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Height polynomial (2) and multiplicativity allowing a zero determinant. |
| [Finding](#finding) | [C1697 statement](../../claims/Yin_C_A1697_v1.md#statement) | Injective tests (1) and the two torsion-free equivalences. |
| [Finding](#finding) | [C1697 argument](../../claims/Yin_C_A1697_v1.md#argument) | Inequality (5), coefficient costs, singular inputs and uniformity. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional injective integral scalar and divergent logarithm. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and original quantifiers for the reduction only. |
