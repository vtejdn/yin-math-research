---
author: Yin
---

# Independent proof review of the real-energy sign-pencil theorem

<a id="all-real-energies-whole-proof"></a>
## Finding for every prescribed real energy

Review performed on 2026-12-01T18:00 UTC for Yin.
A separately assigned reviewer outside development of v5 checked the fixed [coefficient hypotheses and conclusions](../../claims/Yin_C_F0356_v5.md#statement), complete [argument](../../claims/Yin_C_F0356_v5.md#argument), examples and direct mathematical interfaces listed below.
The reviewer had independently inspected the preceding v4 theorem and its sign-flow inputs.
No v5 working draft, development dialogue, author explanation or previous review of v5 was consulted.
The calculation establishes the least-singular-value floor and the three logarithmic conclusions at each prescribed real energy on exactly the stated class, including both spectral edges.
It allows different positive sign differences on reducing subspaces and arbitrary dependence between different dimensions.

### Channel decomposition and boundary roots

Simultaneous irreducible decomposition is available because the finitely many variable coefficients are Hermitian, and the scalar drift acts on every finer summand as before.
Both the scalar sum of squares and the strict lower bound on the same sign combination restrict to each finer summand.
Wick recursion on a single block gives the variance-\(v\) Catalan sequence times its identity.
In particular its normalized free spectral measure has bounded semicircle density after the scalar shift, and the weighted sum of its finite logarithms uses channel dimensions divided by the full dimension.

For arbitrary complex \(T\), expansion of the two squared Hilbert--Schmidt commutator and anticommutator norms identifies the extreme eigenspaces of \(\mathcal S\).
The \(v\)-space is the scalar commutant by irreducibility.
A vector in the \(-v\)-space anticommutes with the positive sign sum, which has strictly positive pairwise eigenvalue sums as a multiplication anticommutator.
Thus this space vanishes even for complex test matrices.
At all interior nonzero real energies the inverse-square of the scalar root is nonreal, at zero it is \(-v\), and outside the support it is real and greater than \(v\).
Consequently the full complex derivative is invertible there.
At either endpoint \(m_0\ne0\) the trace-zero derivative is \(v-\mathcal S\), which is invertible on that invariant complement.
The exact scalar family solves the trace-zero equation throughout a neighborhood, so uniqueness by the implicit function theorem excludes every nearby nonscalar root.
The scalar quadratic then has a double but isolated root.
This verifies isolation on the full algebra needed for general complex Hermitian channel coefficients.

### Random resolvent and return to the signs

The independence for the Schur complement concerns distinct raw off-diagonal row signs and the deleted-site minor.
For a fixed channel entry the resulting complex quadratic form has coefficient matrix \(L_u^*G^{(i)}L_{v'}/N\), with the two exterior map norms bounded uniformly in \(N\).
Random bipartition decouples the off-diagonal sign pairs for two linear moment bounds.
The trace-norm cost of replacing the full resolvent by the zero extension of the minor is \(O_{m'}(1/\eta)\).
Consequently Ward's identity on the full-block guard bounds each conditional error by \(O_D(\log N/\sqrt{N\eta})\); the partial trace costs \(O((N\eta)^{-1})\).
The simultaneous concentration event precedes the guard and has the arbitrary polynomial accuracy needed for conditional path counting.

At fixed positive height, dissipativity of \(-zI-\mathcal S(T_N)\) permits inversion before passage to any converging subsequence.
The imaginary part identity for its exact limit gives
\(Q_U=U(\eta I+\mathcal S(Q_U))U^*>0\).
Subtracting the scalar Dyson equation gives exactly the normalized row-column contraction in the proof.
The first row sum is strictly below the identity because \(U\) is invertible and \(\eta>0\); the second column sum is \(v|m_v(z)|^2I<I\).
No positivity of the inverse stability operator is used.
The fixed annular residual gap and a grid step bounded by \(N^{-4}\) now restore the average to the inner ball and every individual diagonal block to its fixed bound, down to \(N^{-31/32}\).
The compactness is in fixed channel dimension and does not impose a symmetry on the individual complex blocks.

For each summand the diagonal-word difference is realized by a pair of legal sign words separated by \(2d\).
The same raw signs drive all summands, but the path representation and probability estimate are needed for just one marginal summand at a time.
Central conditioning on both counts loses only a polynomial factor.
Deleting the diagonals at \(b=N^{-1/3}\) removes \(O(N^{-1/2})\) in norm, so its independent near-space satisfies the projection estimate required for sampling future sites.
The mesh includes \(2a,b\) and the dyadic heights used for the endpoint inertia bounds.
The predictable sampling test with \(\ell=\lceil N^{1/8}\rceil\) has exponent \(\ell/(Na)\) greater than its \(O(Na\log N)\) net entropy, with \(a=N^{-31/32}\).
Monotonicity restricts each eligible index to \(\ell\) visits, the endpoint inertia estimate bounds their expected number by \(O(Na+(\log N)^{3/2})\), and the maximal binomial atom is \(O(N^{-1/2})\).
This gives the stated \(O_E(N^{-1/4})\) on each block and after the finite union.
All these steps use Hermitian matrices and complex vector norms, so real symmetric sampling variables cause no restriction on the channel matrices.

For the whole pencil the finite free target permits the two-moment polynomial clipping argument at \(N^{-3}\) before its distinct translation-regularity step.
The floor transfers the clipped almost-sure limit to the ordinary statistic in probability and, by summability, almost surely along the dyadic sequence.
The all-dimension clipped upper bound gives the asserted limsup on the same event, without cross-size independence.
The proof concerns each prescribed energy and supplies no common event for an uncountable set of energies.

### Examples and scope

The Pauli triple has scalar square sum \(3+2\theta^2\) and the stated positive sign difference \(2|\theta|I\) for either sign of nonzero \(\theta\).
The one-dimensional blocks in \(\operatorname{diag}(1,-1)\) indeed use opposite signs.
For the three imaginary skew coefficients the squares are the complements of the three coordinate projections and sum to \(2I\).
A matrix commuting with all three squares is diagonal, and commutation with their connected off-diagonal coefficients makes it scalar, so reducing the channel space cannot restore a positive difference.
Transpose skew symmetry forces the ordinary determinant to vanish for every odd size at zero; it rules out the stated full-size floor and convergence in probability for the example.
The argument leaves the upper limit on the complementary dimensions undecided.
For \(\sigma_x,\sigma_y\), direct substitution of \(i\,\operatorname{diag}(q,q^{-1})/\sqrt2\) gives the claimed family of distinct roots around the physical root at zero.
It exhibits failure of this isolation hypothesis without asserting singularity or a false limsup for that second example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Real-energy finding](#all-real-energies-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Real-energy finding](#all-real-energies-whole-proof) | [Exact v5 theorem](../../claims/Yin_C_F0356_v5.md#statement) | Coefficient and sign assumptions, real energy, probability and coupling conclusions. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Full v5 proof](../../claims/Yin_C_F0356_v5.md#argument) | Reduction to irreducibles, Wick law, weighted free target and all subsequent steps. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Dyson roots](../../claims/Yin_C_F0356_v5.md#dyson-roots) | Extreme eigenspaces, nonedge isolation and the traceless implicit argument at both endpoints. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Complex physical blocks](../../claims/Yin_C_F0356_v5.md#weak-law) | Coefficient maps, conditional moments, initialization, strict contraction and annulus. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Original law](../../claims/Yin_C_F0356_v5.md#spectral-flow) | Summand-wise spectral flow, finite union and unregularized limits. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Examples and obstructions](../../claims/Yin_C_F0356_v5.md#pauli) | Pauli family and endpoint, separate signs, skew odd-dimensional singularity and nonisolated roots. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Earlier diagonal-block proof](../../claims/Yin_C_F0356_v4.md#weak-law) | Conditional quadratic sign bounds, rank-Ward argument and error-event timing. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Two-count representation](../../claims/Yin_C_F0356_v2.md#argument) | Genuine word endpoints and polynomial cost of central conditioning. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Available signs](../../claims/Yin_C_F0356_v2.md#negative-sites) | Diagonal removal, conditional sampling and lower mass for future flips. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Crossing count](../../claims/Yin_C_F0356_v2.md#crossings) | Monotonicity, expected eligible count and original sign probability. |
| [Real-energy finding](#all-real-energies-whole-proof) | [Polynomial clipping](../../claims/Yin_C_F0186_v40.md#determinant) | Finite-target clipped limit under two moments before translation regularity. |
