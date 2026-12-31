---
author: Yin
---

# Summing gains at fixed depth

For A0006 v2 on S49 and S110, pass from the least depth in D332 to the maximum precision at each depth by integration in the opposite order.
For \(c\ge\max(1,\|A\|_{\ell^1})\) and \(X=(A^*A/c^2+\pi_{\ker A})^{1/2}\), write \(g_n\) for the supremum of
\[
           \log^+\frac{c\|y\|_2}{
             (\|A P y\|_2^2+c^2\|P y-A^*w\|_2^2)^{1/2}}
\]
over integral columns with \(y\ne0\) of depth at most \(n\).
The auxiliary \(w\) can be restricted to the output cosets of sites within this depth.
For fixed \(t\), the least depth below the strict threshold \(e^{-t}\) is the first \(n\) with \(g_n>t\).
The integrated capped ratio from zero is therefore
\[
  \int_1^\infty \frac{\min(r,g_{\lfloor r-1\rfloor})^2}{2r^2}\,dr .
\]
This is comparable to \(\sum_n (\min(1,g_n/(n+1)))^2\) by integrating on each unit interval.

One may remove the cap with a constant depending on \(k,c\).
Indeed the coefficient at the identity of \(X^2\) is at least \(c^{-2k}I\).
On the kernel of the integer matrix \([A^* A]_1\) every vector at the identity is killed by \(A\), so the kernel term acts as the identity there.
On the complement use the product of the nonzero eigenvalues of that Gram matrix, a positive integer when nonempty.
Thus take the constant numerical matrix \([X^*X]_1^{-1}\) times \(X^*\) for the bounded row in the parent reconstruction.
Its error is bounded on Hilbert space uniformly without any smallness needed.
Iteration at finite depth gives \(g_n\le C(k,c,q)(n+1)\), even for singular inputs.
Testing divergence therefore amounts to failure of square summability of the gains divided by depth.
In particular gains of order \(\sqrt n\) at arbitrarily large depths suffice for individual failure, and unbounded multiples at varying inputs of fixed complexity suffice for uniform failure.
