---
author: Yin
---

# One extra output and the norm of the inverse

On A0006 v2 along S49 and S110, the branch computation in C2763 can be used without a root restriction in the final test.
Take the \(r\)-by-\(s\) matrix \(W\) of distinct free group letters over a new free factor.
For \(0\le C\le1\) scalar over \(H\), consider \(Y=W^*\operatorname{diag}(C)W\).
Here \(r>s\ge1\).
Each input site has \(r\) coset neighbors.
Each point of the output coset has \(s\) incident sites, except that at the incoming point one of them is the parent.
Free reduction gives a forest, even with row and column types, by the distinct free labels.

With previous branch cost \(u\), put \(t=(r-1)u/s\) and \(p(t)=\tau(t(C+t)^{-1})\).
At the incoming point the cost weight is \((r-1)u/(s-1)\) with the value fixed for \(s=1\).
The remaining positions have weight \(t\).
Hence the next cost divided by \(u\) is
\[
                       (r-1)(1-p(t))/(s-1+p(t)).
\]
In the limit it is positive exactly when \(\tau\pi_{\ker C}<(r-s)/r\).
There the fixed point has \(p(t)=(r-s)/r\), and the root cost \(ru\) gives the reciprocal mean of \(Y^{-1}\) in each diagonal.
In particular for \(s=r-1\) that mean is \(1/(rt)\).

The reading method from C2761 gives precisely this strict threshold for a bounded inverse.
Invert \(C^{1/2}\) above spectral cutoff \(\epsilon\) for \(C\).
Let \(p\) now denote the trace through this cutoff.
Normalize the truncated identity by \(1-p\) and average the readings on the child cosets.
The squared norm of the error at a parent row is bounded by
\[
            \rho^2=\frac{s-1+p}{(r-1)(1-p)} .
\]
This is below one for the stated strict inequality on \(p\).
Consequently the inverse norm is bounded by \(4(r-1)/(\epsilon(r-s-rp)^2)\).
For \(s=r-1\) use the cutoff where the resolvent mass is \(1/(4r)\).
Then the log inverse norm is between two quantiles of the logarithm of \(C\), with additive error \(O(\log r)\).
Taking all dyadic \(r\), both that operator norm test and the logarithm of the inverse trace give determinant class by summing with weights \(1/r\).
The test works on genuine integral systems: use \(C_i\) of C2212, express the form of \(Y\) as minimum over \(w\) of \(\|e W y-L_i^*w\|^2\) in the \(r\) outputs.
Only finite integer vectors and exact group multiplication are needed to witness the lower norm thresholds.
This removes the depth bound of C2763 at the price of increasing multiplicity.
