---
author: Yin
---

# Independent review of the logarithmic comparison from short alternating products

## Finding

At 2026-12-29T06:10 UTC I found the full [C2264 v1 proposal](../../claims/Yin_C_A2264_v1.md#decision-initial) valid, including (1)–(4) and the two sharp orders in the stated generality.
I reviewed the proposal for Yin as an isolated agent with no part in development.
I read the fixed statement and argument, then the necessary passages of their declared inputs, without prior review findings, development discussions or author defenses.

The identity in C1287 (3) uses freeness only in the comparison model and works before imposing the graph-specific restrictions on the base.
Simultaneous scaling restores the same identity for all positive shifts since the two positive summands in the log formula contribute two scalar corrections and the base term removes one.
The copies preserve the individual expectations by the trace pairing with the common base.
The product in (5) has the correct order, with inverse \(R_2R_*^{-1}R_1\) for \(1-e_1e_2\).
Its norm bound \(4\kappa^3\) excludes the asserted disk from the spectrum of \(U\) by similarity, without needing a bound on the similarity itself.
Bounded determinant multiplicativity cancels the base logarithms and the similarity factors.

The orthogonality used in C2263 (4) holds for the whole family of word spaces described before that display.
The outside base factors preserve these spaces.
The trace tests need at most \(4N\le2L\) letters and the first centered subtraction for the norm needs \(4j-1\).
At each subsequent pair the positive bound \(E(e_iD_ie_i)\le 1-D_i\le D_h\) applies inside a congruence, so the final \(D_1\) cancels both outside inverse square roots.
This yields (6) with the full trace mass \(n\).

For the Brown probability, boundedness permits the scaled positive-logarithm test, giving compact support.
Factoring a shifted polynomial then gives the image law by uniqueness of the potential, including singular factors by FK52.
The local trace logarithm series gives harmonicity off the spectrum, and its real part at infinity determines each complex moment by the angular Fourier coefficients.
The nonnegative integral with weight \(4r\) recovers the square on both sides of the HS07 inequality, with normalization restored by \(n\).
In (8) the two expressions \(1-e^a z^N\) are an invertible fixed linear transform of \((1,z^N)\), and the multipliers \(1-e^{a/N}z\) have squared modulus at most \(C(1+N^2\delta^2)/N^2\).
This gives the required gain even at \(N=1\).

I checked (9) also for \(|z|>1\).
Differentiating the finite average leaves precisely the displayed geometric tail.
When \(|t|<2\), the ray angle is in \([\min(u,1),\pi+1]\), giving separation from \(1\) by a constant times \(\min(u,1)\).
For \(u\le1\) the bound on \(|z-t|\) then controls \(\delta\) by \(|1-t|\).
For \(|t|\ge2\) the radial bound suffices.
Together these bounds absorb \(|t'|\) in the denominator, leaving integrals of \(r^N e^{-Nu}\) and \(r^{2N}e^{-2Nu}\) times \(O(1/N)\) and the distance factor.
Thus (8) controls the outer annulus and the separate moment controls \(\delta>1\).
Inside the disk the harmonic sums give a bounded remainder after subtracting \(\log(N\delta)\).
The spectral exclusion and \(L/3\le N\le L/2\) now give (1)–(2).
The zero limits use monotone convergence below a common upper bound, removing the kernel term only for equal kernel traces.

In the linear system each residual has a separate column with unitary suffix, so \(H\) is scalar over the algebra and \(H\le I/2\).
The triangular change has determinant one, and polar decomposition identifies the positive spectral parts for the rectangular block \(W^{1/2}V\) with summed traces.
Extra zero singular values contribute \(\log 1=0\) in (10).
Since \(W^{-1}+VV^*=I\), the Schur complement has exactly the desired metric.
The row split respects amplified freeness and the finite alternating tests by expansion in entries.
At rescaled shift \(s'\), the stack norm is \(O(\sqrt k)\) and the inverse bound on its range is \(O(k^{3/2}/\sqrt{s'})\).
Cubing the Gram condition bound and using \(1/s'=\max(1,R^2/s)\) yields (3) with mass \(K\).

For the marked pairs, \(2L\le m_j/4\) and separate normality allow the cyclic algebra test for all the stated measurable letters.
The uniform positive singular tail in C2261 applies to the fixed coefficient patterns in (4).
Its integrated correction is nonnegative and \(O(s^{\alpha/2})\) since \(0<\alpha\le1\), so a fixed downward loss requires the logarithmic term of (3).
In the dihedral example the product over the \(d\)-th roots gives the asserted difference.
For the negative example \(d(1-\rho)\to0\) and \(\log d=o(\log(1/s))\), giving the coefficient \(1/(2d)\) in magnitude.
The positive example gives \((\log 2)/d\) at zero.
Both use torsion.

I found the declared sources sufficient at the checked interfaces.
I used the recorded FK52 and HS07 source units and inspected the cited Claim passages without re-auditing original papers or the upstream proofs in full.
This finding covers neither Task completion nor an unshifted lower estimate for torsion-free groups.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2264_v1.md#statement) | Both comparisons, local integral, endpoints, changing markings and sharp orders. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2264_v1.md#argument) | Whole proof including (5)–(10), applications and examples. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive-shift identity (3) over a tracial base. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products including singular polynomial factors. |
| [Finding](#finding) | [HS07 potential](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7, normalization, potential and uniqueness. |
| [Finding](#finding) | [HS07 inequality](../literature/HS07/Yin_U002.md#powers-and-reciprocals) | Positive scaling and Lemma 2.20 for bounded operators. |
| [Finding](#finding) | [C2263](../../claims/Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Finite alternating tests, orthogonality, amplification, cyclic algebras and dihedral pairs. |
| [Finding](#finding) | [C2261](../../claims/Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Markings, unrestricted powers and uniform free tail for fixed patterns. |
