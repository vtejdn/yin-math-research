---
author: Yin
---
# Determinant loss and small singular values on odd Heisenberg quotients

## Finding

On 2026-12-22T02:52 UTC I independently checked the full statement and argument of [Yin_C_A1205_v1](../../claims/Yin_C_A1205_v1.md#statement) at Git blob a1938ed4fa0ee15ea14008d5b071b91b0f23c947.
I worked in a separate agent context and took no part in developing the proof.
I formed my initial findings from the statement, argument and declared mathematical input before reading the assessment or the introductory comparisons.
I received no prior proof review or author defense.
The argument establishes all the stated conclusions for every fixed integer \(M\ge2\).
This review covers the Claim only.

### The finite calculation and the limits

The normal forms give the claimed conditional trace of each monomial in \(a^m,b^m\), hence the uniform joint distribution of \(u,v\).
Since \(m\) is odd, the central factor in \(R^m\) is one.
The operator \(a\) cycles the \(m\) eigenspaces and the return factor \(u\) makes the product of the shift weights \(u-v\).
The normalized block logarithm thus has the factor \(1/m\) in (5), including for a one-dimensional block.
For distinct roots the sum and difference of the indices modulo \(l\) are independent under the stated conditioning.
The absolute cosine is well defined on those residues and never vanishes for odd \(l\).
The two root products give a mean lower bound of at least \(-\log 2\) for the correction and the pointwise upper bound is \(\log 3\).
At \(l=1\) every block contributes zero.
Together these checks give invertibility, the loss from the diagonal pairs and the error in (2).

I checked the prime-power sum in (1) and the uniform comparison of the negative logarithm of each factor with \(1/p\).
On a divisibility chain the factors decrease, and the first level already bounds the product strictly below one.
The greedy selection cannot stop with positive remainder or converge with positive remainder, since the terms vanish and every tail sum diverges.
The successive products of all odd primes and the sequence of single odd primes supply the two endpoint cases in their respective ranges.
Unbounded divisibility of each of the three coordinates forces the common kernel to be trivial.

### The infinite calculation

The common norm bound and eventual agreement of word traces give weak convergence on the squared singular spectrum.
The lower cut on the logarithm gives an upper bound on the finite logarithmic means.
Removing it after passage along the chain with vanishing \(\alpha\) gives the claimed lower bound on the infinite mean, excluding a kernel by faithfulness.
The pairwise Haar calculation gives variance of order \(1/j\) for the average of the centered circle logarithms.
This suffices for the positive-part limit in the upper bound.

I checked [FK52-U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at blob 91796c060438d12522b4e244e36c6a680c078e79 against the published article, pp. 521–524 and 528–529.
The traced derivative, positive approximation from above and unitary polar decomposition used in that argument apply in the finite tracial group von Neumann algebra without a factor assumption.
The analytic determinant applies to bounded factors even without a bounded inverse.
Each rotated factor has the same finite logarithmic integral by character conjugation, so multiplicativity gives the asserted equality after taking logarithms.
The spectral tail comparison for the upper bound follows because the indicated high and low spectral subspaces have zero intersection, hence their traces sum to at most one.

### The marked values

The unique path of length \(m-1\) gives the inverse norm bound, also valid at \(m=1\).
The mass calculation marks \(q\phi(m)\) singular values for each \(m\).
Setting their logarithms to zero in \(Y_q\) changes the probability of any Borel set by at most \(1/q\).
Truncation gives the lower bound for the remaining means and the inverse estimate gives the matching upper bound.
This proves uniform integrability of the remainder.
The signed error on the marks tends to zero and its negative part has integral at most \((\log M)/q\), which suffices for absolute mean convergence.
The shifted positive parts are contractions in the value and uniformly Lipschitz in the threshold.
Together with uniform integrability on the remainder this proves (3) on the entire half-line.
The first-moment criterion for the full nonnegative laws now gives (4).

### Attribution

I checked Kammeyer, arXiv:2609.15567v1, pp. 2 and 10–12, and Deninger, arXiv:0712.0667v2, Theorem 11(a), p. 20.
The primitive-character example and the infinite comparison with \(x=a,\ y=ba^{-1}\) agree with the introduction.
Boschheidgen, arXiv:2210.15240v3, Theorem 4.2, pp. 13–14, concerns algebraic multiplicity for \(a-b\).
There is a separate error in that preprint's Proposition 4.1 and (4.5).
For \(n=9,\ k=3,\ r=0,\ s=1\) the matrices in (4.1) give \((\bar a-\bar b)^3=(1-\omega^3)I\), so the ninth power has scalar modulus \(3\sqrt3\), whereas (4.5) gives \(\sqrt3\).
The zero criterion used for the odd-level count survives, and the Claim independently computes its block products.
These comparisons concern attribution and do not enter the proof as premises.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1205_v1.md#statement) | All odd levels, both limit ranges, kernel assertions, marked singular values, uniform shifted tails and the integrability criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1205_v1.md#argument) | Whole proof, including block normalization, arithmetic, infinite determinant bounds and absolute mean convergence. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Analytic determinant multiplicativity for the bounded rotated factors in the finite tracial group von Neumann algebra. |
