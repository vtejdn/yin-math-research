---
author: Yin
---

# Root of unity obstruction for balanced products and two group products

## Finding

At 2026-12-23T00:16 UTC I completed an initial independent review for Yin as a separate agent uninvolved in developing the proof.
I read C1334 v1 at its open decision of 23 December 2026, the specified definitions and hypotheses of C1333 v1 and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed my mathematical findings without prior reviews or development discussion, then checked the added Boyd attribution against the supplied source and reread the argument.
I found the full claim valid for the usual positive matrix size \(n\), with no remaining proof gap.
This review makes no determination of determinant bounds or Task completion.

**Balanced products.**
Balancing inside the chosen pair already takes place in the domain of \(f\).
Moves across its ends preserve membership by invariance and commute with replacement by equivariance.
These facts apply also to the inverse, so grouping the pair first gives a partial bijection on the full quotient.
Extension by zero respects the surrounding multiplications, including the sum over the inner matrix index.
After \(N^2\) swaps each nonzero output coefficient therefore has one preimage in the same matrix entry, giving (4) even if some input labels were discarded.
With at most \(r\) labels in an entry, each unscaled coefficient has at most \(n^{2N-1}r^{2N}\) summands before cancellation.

For a free left orbit \(Kz\), the map \([x,kz]\mapsto xk\) identifies its balanced product with \(X\) as a left \(K\)-set.
Different orbits stay disjoint, and the same identification works for \(Y\).
Thus freeness persists and each multiplication is a direct sum of the indicated finite column injections.
Starting at \(K\) gives an injection on a nonzero space, hence a nonzero product for every \(N\).

**Arithmetic.**
A maximal independent sublist leaves finitely many algebraic generators, so multiplication uses matrices of fixed finite size.
The common denominator raised to \(2N\) clears each summand.
The degrees add, while the coefficient sum norms under each embedding grow at most exponentially, even after summing over indices and labels.
Since \(\lambda\) lies in the base field of the matrix representation, (4) holds coordinatewise.
A transcendental \(\lambda\) would raise the degree of a nonzero coordinate by \(N^2\).
For algebraic \(\lambda\), \(a^{s-1}g(t/a)\) is monic integral, justifying the coefficient ring and extraction of the same monomial on both sides of (5).

The determinant defining \(F_k\) has the claimed roots with multiplicities and leading coefficient up to sign by evaluation at the roots of \(t^k-z\) in characteristic zero.
Modulo each prime the reduced \(g\) is nonzero and coprime to \(t^k-z\) over \(\mathbb F_p(z)\), even for a degree drop or inseparability.
This proves primitivity.
The second determinant equals \(F_k\) times \(\operatorname{Norm}_{F/\mathbb Q}(Q_N)/a^k\), which must be a nonzero integer factor.
Thus \(a^{N^2}\le e^{sC'N}\), forcing \(a=1\) along the unbounded sequence.
The nonzero integral norm also bounds each \(|\sigma(Q_N)|\) below by \(e^{-(s-1)C'N}\), giving \(|\sigma(\lambda)|^{N^2}\le e^{sC'N}\).
All conjugates therefore lie in the closed unit disk.

**Source check.**
I verified the opening statement and argument on printed page 129 of Boyd's 1978 paper directly.
Here \(g\) is now monic integral with nonzero constant term, and the \(F_k\) are the monic polynomials on the powers of its roots.
The fixed degree and coefficient bound \(2^s\) give finitely many possible roots, hence a repeated power of the nonzero \(\lambda\).
This verifies the Kronecker attribution for the locally proved last step only.

**Group application.**
The internal junctions are \(\alpha_0h_1=\beta_1v_0\) and \(\beta_0v_1=\alpha_1h_0\).
In a collision in the first product one can remove the two outer \(K_{10}\) factors while staying in \(V_1\), so C1333 (4) places the common element in \(K_{10}\).
The second product gives \(K_{01}Q^{-1}K_{00}QK_{01}\cap H_1\subset K_{01}\) in the same way.
The embeddings then identify each collision with one balancing move.
The common outer actions through \(k_{00},k_{11}\) make the matching on the intersection equivariant.
Injectivity on balanced labels and (3) give (1) entrywise, and the right actions through \(h_1,v_1\) give precisely the column maps in (2).
No analytic conclusion of C1333 is used.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1334 statement](../../claims/Yin_C_A1334_v1.md#statement) | Balanced pairs, unbounded nonvanishing sequence, finite column criterion and both group products for complex coefficients. |
| [Finding](#finding) | [C1334 argument](../../claims/Yin_C_A1334_v1.md#argument) | Whole proof including partial bijections, nonvanishing, both arithmetic cases and group application. |
| [Finding](#finding) | [C1333 setup](../../claims/Yin_C_A1333_v1.md#four-embeddings-and-two-intersections) | Embeddings, support conventions and (1), (4) only. |
| [Finding](#finding) | [Boy78 source overview](../literature/Boy78/readme.md#unaudited-discovery-overview) | Identification and scope of the Kronecker argument. |
| [Finding](#finding) | [Boyd, p. 129](../../literature/pdf/Boy78--kronecker.pdf#page=1) | Opening statement and proof of the last arithmetic implication, checked in the journal edition. |
