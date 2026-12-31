---
author: Yin
---

# Exact site denominators and the logarithmic series in C2668

## Finding

At 2026-12-31T04:20 UTC an isolated agent for Yin independently checked the entire statement and argument of C2668 v1.
The reviewer had no part in proof development and received the fixed mathematics, the specified comparisons and the A0006 v2 contract without prior findings, development discussion or author defenses.
The proof supports all stated conclusions, with the integer multiplicities in the last application referring to the eigenvalue sums for each \(b_{m,n}\) before applying the displayed real weights.

### Counting and sharpness

Rooting in the identity fiber leaves finitely many connected \(m\)-sets by local finiteness.
In the alternating trace for a given \(S\), a walk with visited set \(V\subseteq S\) has coefficient \((1-1)^{|S\setminus V|}\), equal to one for \(V=S\).
A contributing walk visits at most \(n\) sites in \(n\) steps, even with loops.
Its initial site determines a unique translation to the identity fiber and makes its based stabilizer trivial.
Consequently a fixed representative \(S\) counts each such orbit exactly \(|G_S|\) times.
The finite determinant logarithm follows by formal differentiation over the ambient commutative rational algebra, so no analytic convergence or field assumption on \(D\) enters (1).
The logarithm of each factor starts in degree at least \(m\), which also justifies the product at \(p=1\).

The free action of \(G_S\) on \(S\) gives \(|G_S|\mid m\), so the stated least common multiple clears every exponent.
For each \(h=|F|\mid m\), the proposed example is a direct sum over right cosets with Gram blocks \(I_m+(m+2)\mathbf J_m\).
The full block is the unique connected \(m\)-set up to translation and has stabilizer \(F\).
Its simple eigenvalue \((m+1)^2\) is absent from every proper section, including when \(m=1\).
Thus \(R_m^h\) has a simple zero at its reciprocal.
A rational \(R_m^a\) would have integer order \(a/h\) there even over \(\mathbb C\).
This forces every divisor required for minimality, and a nontrivial finite cyclic subgroup already obstructs simultaneous rationality.
For example \(h=m=2\) gives \(R_2=\sqrt{1-16z^2/(1-5z)^2}\), irrational with integral Taylor coefficients by the binomial expansion.

### Deletion, the kernel and small sets

Passing to the countable support subgroup preserves the root law by right cosets.
For \(Q=I-B^*B/c\) the coefficient bound gives \(0\le Q\le I\).
The stationary trace argument in C1901 applies to the jointly equivariant fields here.
Absolute summability follows from the row and column norm bounds, and polar partial isometries are measurable by bounded strong approximation.
For the strict upper projections, \(F\le P_p\) and a nonzero vector of \(F\) orthogonal to \(E\) would have \(Q\)-form both strictly above and at most \(u\) times its squared norm.
The same contradiction excludes a nonzero vector of \(E\) annihilated by both \(F\) and \(I-P_p\).
The latter projections are orthogonal, so the two dimension inequalities give (5) after integration, including atoms at the endpoints.

Averaging sends \(p^m\) to \(\lambda_n/(\lambda_n+m)\) and \(1-p\) to \(1/(1+\lambda_n)\).
The corrected full moment is nonnegative, so clipping the corrected average at zero preserves the lower comparison and cannot increase the error.
Removing the atom of mass \(\nu\) at one before monotone summation leaves the integrand \(\log c-2\log t\) on positive singular values \(t\), with total measure \(k-\nu\).
This proves (2) also for infinite loss and for \(B=0\).
At \(\lambda_n=n\) the error sum telescopes to \(k\).
Injectivity removes the subtraction, and positivity of the averaged compression gives (3) termwise in \(n\).
The example has six directed based triangles of weight \(-1\), consistent with signed coefficients.

For injective \(B\) the integral Gram section on any \(1\le j\le m\) sites has determinant at least one and norm at most \(c\), hence least eigenvalue at least \(c^{1-j}\).
The graph degree bound counts off-diagonal entries of \(B^*B\).
A rooted tree traversal of length \(2(m-1)\) determines its visited set, giving the asserted upper count even for \(m=1\).
Under (4) the traversal and subset factors are bounded by \(n^2\) and \(n\), the exponential by \(n^{-6}\), and \(m/n\) and the retention weight by one.
Summing at most \(n\) terms gives \(k/n^2\) without any torsion assumption.
For torsion-free \(G\), (1) leaves only signs in the alternating traces of powers of finite sections.
These calculations provide no bound for the complementary range sufficient to settle individual or uniform finiteness in A0006 v2.

### Sources and limits

The stationary trace interface was checked directly.
C1414 and C1909 supply comparisons of the retention convention and finite restrictions only.
No further substantive external theorem or missing source was identified in the argument.
This review makes no assessment of the other results of those claims or of Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2668 statement](../../claims/Yin_C_A2668_v1.md#statement) | All quantifiers, minimality, equivalence, series estimates, example and finite-section application. |
| [Finding](#finding) | [C2668 argument](../../claims/Yin_C_A2668_v1.md#argument) | Entire proof including the stationary trace, kernel correction and absolute small-set bound. |
| [Finding](#finding) | [C1901 statement](../../claims/Yin_C_A1901_v1.md#statement) | Countable input sites, retention probability and expected summed trace. |
| [Finding](#finding) | [C1901 argument](../../claims/Yin_C_A1901_v1.md#an-identity-for-the-sets-of-variables) | Measurability, trace cyclicity and projection comparison only. |
| [Finding](#finding) | [C1414 distances](../../claims/Yin_C_A1414_v1.md#distances) | Comparison of retention with deletion probability \(q=1-p\). |
| [Finding](#finding) | [C1909 statement](../../claims/Yin_C_A1909_v1.md#statement) | Comparison of restricted columns and stabilizer factors. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omission of zero, group scope and limits of the reduction. |
