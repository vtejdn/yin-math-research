---
author: Yin
---
# Information concentration and conditioning a graph sample on the minor size

## Finding

On 2026-12-24T12:00 UTC an isolated agent independent of proof development reviewed the full [C1647 v1 submission](../../claims/Yin_C_A1647_v1.md#decision-initial) of 2026-12-24T11:57 UTC for Yin.
The reviewer received the fixed proposal and checked its mathematical prerequisites at the invoked scope, without proposer discussions, defenses or prior findings on the submission.
The proof establishes (1)–(5), including both limiting laws and all choices of tilt giving the specified mode.

### Information on the revealed sites

The finite pattern determinant in [C1631](../../claims/Yin_C_A1631_v1.md#finite-probabilities) exchanges ones and zeros when the kernel is complemented.
Dividing the inclusion determinant by \(p\) gives the first Schur complement, and applying the same calculation to the complement gives the second kernel after reversing the bits.
They lie in increasing order between zero and the identity.
Their difference has trace \(\|v\|^2/[p(1-p)]\le1\) since \(p^2+\|v\|^2\le p\).
The [C1638 comparison](../../claims/Yin_C_A1638_v1.md#statement) applies with trivial group and fixed kernels separately at each possible prefix, including singular kernels.
Thus the sum \(s\) of disagreement probabilities is at most one.
The disagreement vector determines either pattern given the other, so the absolute entropy difference is bounded by its entropy, at most \(s\log(eM/s)\le 1+\log M\) by subadditivity and concavity.
The bound extends to \(s=0\) by continuity and includes an empty remainder.

For an outcome of probability \(q\), the increment is \(-\log q\) minus the current binary entropy plus the selected future entropy minus its conditional average.
Deterministic bits give zero.
Writing \(a=2+\log M\), the conditional tail bound for \(-\log q\) gives
\[
  \mathbb E(|D|^j\mid\text{prefix})
  \le 2^{j-1}(2j!+a^j)\le j!(2a)^j\le j!B^j,\qquad j\ge2.
\]
Since the linear term vanishes, summing the exponential series for \(|\lambda|B\le 1/2\) bounds the conditional moment generating function by \(1+2B^2\lambda^2\) at each step.
Iteration over the \(M\) sites proves (1).
For \(t\le 2MB\) the proposed tilt gives exponent \(-t^2/(8MB^2)\) for either tail.
Above that threshold the exponent \(-t/(2B)+M/2\) is at most \(-t/(4B)\).
For (3), summing both exponential moments and applying Jensen on \(A\) gives the displayed conditional bound in the argument.
Since \(\log(2M)\le M\) and \(\log(2/\mu(A))\le 2\log(2M)\), the chosen parameter gives at most \(5B\sqrt{M\log(2M)}\) before the shift \(\log\mu(A)\), whose magnitude is at most \(\log(M+1)\).

### Graph samples

For \(n\) columns, the graph projection samples \(n\) sites almost surely by the rank bound and expected size.
The selected \(n\) rows of the graph matrix have determinant \(\pm e^{xk/2}\det T[F,E]\) by expansion along the \(n-k\) identity rows.
The Gram denominator thus gives (5) for rectangular complex matrices as well.
Summing (5) yields the product polynomial, with positive coefficients in degrees zero through \(R\).
The extreme coefficients give \(\nu_0\) and \(\nu_R\) in the two limits.
Only nonzero minors enter the logarithms with positive probability.

In the coefficient induction the mixed term is nonnegative by successive ratio comparison whenever both outer factors are positive and trivially so otherwise.
Thus adjacent comparisons at \(k\) give a global mode, allowing ties.
The normalized product has Bernoulli parameters \(e^x\sigma_j^2/(1+e^x\sigma_j^2)\), extended by zero or one at the endpoints.
Chebyshev gives mode mass at least \(3/[4(4\sqrt M+1)]\), so the variance bound \(M\) places every mode at squared distance at most \(20M^{3/2}/3\) from the mean.
For every modal tilt the mass is also at least \(1/(M+1)\) by the support size.
The absolute value in (4) is exactly \(|I_A-H|\) for \(A=\{|F|=k\}\).
The shift bound above reduces the asserted conditional tail to (2) divided by \(\mu_x(A)\), and (3) gives its stated mean bound.

The two cited project results supply the required finite interfaces.
The remaining determinant, probability and coefficient calculations need no further substantive source input.
This finding covers C1647 alone and does not reassess the infinite process constructions or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1647_v1.md#statement) | All finite positive contractions, conditional events of the stated mass, rectangular matrices of positive rank and every prescribed size and modal tilt. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1647_v1.md#argument) | Both sections in full, including the moment and tail constants, entropy shift, graph probabilities, coefficient induction and endpoint laws. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite inclusion and complementary pattern probabilities for the conditional kernels and graph projection. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Ordered coupling and trace of the difference for the finite remaining set with trivial group. |
