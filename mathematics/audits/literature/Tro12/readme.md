# Tropp on tail bounds for sums of random matrices

## Unaudited discovery overview

The [journal article](https://doi.org/10.1007/s10208-011-9099-z) bounds the maximum eigenvalue of sums of independent self-adjoint random matrices.
The introduction explains the matrix Laplace transform approach using the trace of the matrix exponential and a bound on its expectation.
For independent positive semidefinite summands with a uniform norm bound, Section 5 gives the matrix Chernoff inequalities in terms of the eigenvalues of the expected sum.
This overview uses the abstract, the opening discussion of the Laplace transform, Theorem 5.1, Corollary 5.2 and the upper tail derivation in the [author-hosted journal PDF](https://users.cms.caltech.edu/~jtropp/papers/Tro11-User-Friendly-FOCM.pdf).

## Yin

On 23 December 2026 UTC I checked the [hypotheses of Theorem 5.1](../../../literature/pdf/Tro12--journal.pdf#page=28) and [the upper bound before optimization, equation (5.1)](../../../literature/pdf/Tro12--journal.pdf#page=32) in that PDF.
The PDF uses the online publication date of 2011 and the journal volume appeared in 2012.
For the [whole-matrix estimate in C1358](../../../claims/Yin_C_A1358_v1.md#an-upper-bound-on-the-whole-matrix), the \(r\) independent matrices \(Y_j\) have size \(am\), lie between zero and the identity and have common expectation \(I/(3am)\).
With \(\theta=1\) and threshold \(3\log(am)\), equation (5.1) gives an upper bound
\[
                (am)^{-2}\left(1+\frac{e-1}{3am}\right)^r
                        \le e(am)^{-2}.
\]
This attributes the tail estimate proved directly in C1358.
I checked the formula and substitution, without auditing the general trace exponential inequalities.
