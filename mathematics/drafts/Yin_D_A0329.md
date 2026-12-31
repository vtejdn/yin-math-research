---
author: Yin
---

# All phases of an expanding central quotient

For A0006 v2 on S49, C2757 v2 now gives the actual finite inverse on the height quotient, even without an integer rank hypothesis.
In \(G=K\times\mathbb Z^n\) take \(\alpha=(\gamma,T)\), where \(T\) expands and \(\gamma\) embeds \(K\) with finite index.
The inverse \(A^{-1}\) is Laurent in the central variables over \(U_K\).
Every phase gives an injective \(A(z)\).
Also \(D^{-1}\) is Laurent by restriction of that same inverse in (1), and is bounded, so its coefficients are bounded.
Thus \(D(z)\) is invertible at all complex tori of nonzero radii.
The trace logarithm of \(D(z)\) is harmonic separately outside zero and grows at most linearly in the log of each radius in both directions.
It is constant on the unit torus.

For \(p_t(z)\) the trace logarithm cut below at \(-t\), and \(S\) averaging over the preimages for the dual of \(T\), the identity gives
\[
             d S p_{qt}(z)=a+q p_t(z)+O(t^{-\beta}).
\]
Here \(a=\mathcal P(D)\) and \(\beta=\log d/\log q\).
Indeed the inverse coefficient matrices have the same upper tail bound as the inverse of A up to constants, by (5) and (17) of C2757 v2.
Thus \(\mathrm t1_{[0,e^{-t}]}(|A(z)|)=O(t^{-\beta})\) uniformly in phase, sufficient for the floor errors.

Subtract the torus mean and iterate backwards to relate the remainder to \((d/q)^j S^j(p_{q^j t}-\overline p_{q^j t})\) within \(O(t^{-\beta})\).
The latter tends to zero in mean by uniform Fourier control on the smoothed logarithms of bounded Laurent polynomials from the Riesz mass bound by degree, one variable at a time.
Even weak convergence against smooth functions suffices because the error is uniform and the target at fixed \(t\) is continuous.
Thus all phases have the same cutoff law to within \(O(t^{-\beta})\).
The divergent case then yields an integral matrix over \(K\) at phase one with no increase of size or coefficient sum and with the full tail order.
The ingredients concerning harmonicity and the Fourier bound still need to be written out.
