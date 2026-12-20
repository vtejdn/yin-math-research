---
author: Yin
---

# The growth rate of rank denominators is independent of the coefficient field

For bounded torsion one can pass from integral tests to complex coefficients while staying on the direct powers of the original group.
A fixed auxiliary projection and a fixed field degree suffice for all tensor powers of a given rank denominator.
The remaining extension to arbitrary complex coefficients uses central supports and does not increase that denominator.

## Statement

### Exponential growth

Let \(G\) be any discrete group.
For a subfield \(E\subseteq\mathbb C\), let \(d_E(J)\) be the least common denominator of all ranks of finite matrices over \(EJ\) in the left regular representation, or infinity if none exists.
Use the group trace summed on matrix diagonals.
Ranks and nullities give the same denominator, and \(d_{\mathbb Q}\) uses only integral matrices by clearing denominators.

For **every** \(E\) the following limit has the same value \(B(G)\):
\[
        \lim_{j\to\infty} d_E(G^j)^{1/j}
                         =\sup_{j\ge1}d_E(G^j)^{1/j}
                         =B(G)\in[1,\infty].                        \tag{1}
\]
Suppose \(B(G)<\infty\).
For every fixed \(m\ge1\) there exist integers \(s,C\ge1\) such that
\[
                 d_{\mathbb C}(G^m)^n
                    \ \mid\ C d_{\mathbb Q}(G^{mn+s})
                                 \qquad(n\ge1).                     \tag{2}
\]
In particular for each prime \(p\) the limit of \(j^{-1}v_p(d_E(G^j))\) exists and is independent of \(E\).
No equality of the denominators at individual powers is required in (1).

### Bounded torsion and the regular ring

If the finite subgroup orders in \(G\) have finite least common multiple \(L\), the following are equivalent.

1. \(B(G)=L\).
2. The ranks of all integral group-ring matrices on every \(G^j\) belong to \(L^{-j}\mathbb Z\).
3. The ranks of all complex group-ring matrices on every \(G^j\) belong to \(L^{-j}\mathbb Z\).

In particular condition 2 implies the assertion of [A0005](../tasks/Yin_T_A0005_v1.md#contract) on \(G\) without presuming a subgroup of order \(L\), passing to a free product or requiring trivial finite normal subgroup.

Whenever \(B(G)<\infty\), let \(T\) be the largest finite normal subgroup of \(G\).
On \(J=G^m\) the actual star-regular closure \(R_{\mathbb C}(J)\) is semisimple Artinian and equals the actual division closure \(D_{\mathbb C}(J)\).
Its central projections are exactly the projections of \(\mathbb C[T^m]\) invariant under conjugation by \(J\).
This identifies the central projections of the closure, without asserting that its whole center is finite dimensional.

## Argument

### Passing to an algebraically closed field

It suffices first to work from \(\mathbb Q\).
The limit and supremum for a single field follow as in [C903](Yin_C_A0903_v1.md#reusing-the-last-coordinates) by inclusion and tensor products.
This argument uses no conjugation stability for ranks of the original matrices.
If the rational rate is infinite the conclusion of (1) follows immediately by inclusion.
Assume it is finite.
Finite subgroups have order dividing \(d_{\mathbb Q}(G)\) by their averaging projections, giving \(T\) by [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).

Use \(F\) from [C903, (1)](Yin_C_A0903_v1.md#a-field-and-independence-of-coefficients) with starting field \(\mathbb Q\), and let \(k\) be its algebraic closure inside \(\mathbb C\).
They are both stable under complex conjugation.
By C903 and [C904](Yin_C_A0904_v1.md#the-algebraic-closure) the rates for \(F\) and \(k\) are the same as for \(\mathbb Q\).
At every \(m\) we have \(d_k(G^m)<\infty\) and
\[
                R_k(G^m)\otimes_k\mathbb C
                      \ \longrightarrow\ U_{G^m}
                             \quad\text{injective},                \tag{3}
\]
where \(U_J=L^0(\mathcal N(J))\) and the map is multiplication.
Here (3) means injection on formal linear combinations.
The unit assertion on the center needed for maximal ranks will require one more step.

### Tensor products of central atoms

For \(J=G^m\) every central projection of \(R_k(J)\) belongs to \(\mathbb C[T^m]\) by [C902](Yin_C_A0902_v1.md#statement), since \(b_k(G^j)\le d_k(G^j)\) by the rank group identity and the latter grows at most exponentially.
It is invariant under conjugation by \(J\).
Conversely write \(Z_m=\mathbb C[T^m]^J\) for the invariant subalgebra.
This is a finite-dimensional abelian star algebra, since invariance includes conjugation by \(T^m\).
Its projections have algebraic coefficients.
Indeed it has a basis of orbit sums in the group basis.
The real and imaginary parts of the orbit sums are commuting self-adjoint matrices with algebraic entries in the finite regular representation.
Their individual spectral projections are polynomials with algebraic coefficients by interpolation at the distinct eigenvalues, all algebraic.
The nonzero products specifying the joint eigenvalues are the minimal projections of their generated algebra, and all projections in it are sums of these.
Thus every projection in \(Z_m\) lies in \(k[T^m]\) and is central in \(R_k(J)\), since it already commutes with the full affiliated algebra.

The orbit sums for \(J^l\) on \(T^{ml}\) are products of the orbit sums in the \(l\) copies.
Consequently
\[
                  Z_{ml}=Z_m^{\otimes l}.
\]
In particular if \(e\) is a minimal central projection of \(R_k(J)\), then \(e^{\otimes l}\) is a minimal central projection of \(R_k(J^l)\).
This conclusion uses control on the center at the higher power too.

### Excluding a proper zero set

Fix \(u_1,\ldots,u_l\) linearly independent over \(k\) in the center of the block \(eR_k(J)\).
They are central affiliated operators on \(e\), by [C778](Yin_C_A0778_v1.md#the-two-regular-closures).
They are complex linearly independent in \(U_J\) by (3).
Form the alternating tensor
\[
               W=\sum_{\pi\in S_l}\operatorname{sgn}(\pi)
                    u_{\pi(1)}\otimes\cdots\otimes u_{\pi(l)} .
\]
By [C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) it is nonzero.
It belongs to the center of \(R_k(J^l)\) on \(e^{\otimes l}\), using the coordinate embeddings.
Its support is a nonzero central projection of that regular ring, so it equals \(e^{\otimes l}\).

Suppose some nontrivial complex linear combination of the \(u_i\) has nonzero kernel projection \(P\) on \(e\).
Then the \(u_i P\) are complex linearly dependent, giving
\[
                     W P^{\otimes l}=0
\]
by alternation.
This contradicts the support equality, since \(\tau(P^{\otimes l})=\tau(P)^l>0\).
Thus the unit hypothesis (3) of [C900](Yin_C_A0900_v1.md#algebraically-closed-coefficients) holds on every block.
Its conclusion gives
\[
               d_{\mathbb C}(G^m)=d_k(G^m)
                              \qquad(m\ge1) .                       \tag{4}
\]
Together with inclusion this proves (1) for every \(E\), even without stability under conjugation.

### Fixed overhead and valuations

Fix \(m\) and abbreviate \(b=d_{\mathbb C}(G^m)\).
By [C904, (4)](Yin_C_A0904_v1.md#the-algebraic-closure) and (4) above there is an integer \(l_m\ge1\) with \(b^n\mid l_m d_F(G^{mn})\) for all \(n\).
Taking powers of the single value \(l_m/b\in\Lambda_F(G^m)\) would charge \(l_m\) once for every copy.
Use the finite extension \(K/F\) attaining \(d_k(G^m)=b\) in the proof of C904, with degree \(l_m\), and fix a signed sum of ranks of matrices over \(K[G^m]\) equal to \(1/b\).
Choose an \(F\)-basis of \(K\).
The matrices of multiplication by the finitely many coefficients in this list involve a single finite list of scalars in \(F\).

Expand the \(n\)-th power of the signed sum as a signed sum of ranks of tensor products on \(G^{mn}\).
Restrict scalars by that **same** multiplication representation of \(K\), only once on each resulting matrix.
By [C904 on finite extensions](Yin_C_A0904_v1.md#a-finite-extension) the sum of the new ranks is \(l_m/b^n\).
Every coefficient of the new matrices is a sum of products of entries of the fixed multiplication matrices, since the coefficient of a tensor word is a product in \(K\).
By [C903 on the common projection](Yin_C_A0903_v1.md#using-one-projection-for-an-entire-list) choose \(s\) and a nonzero projection in \(R_{\mathbb Q}(G^s)\) of positive rational trace \(t\) representing the finite list of those entries.
This projection works for all \(n\) and all their sums and products.
Tensoring each restricted matrix with it gives
\[
                    \frac{t l_m}{b^n}\in\Lambda_{\mathbb Q}(G^{mn+s})
                                \qquad(n\ge1).
\]
Taking \(C\) to be the numerator of \(t l_m\) in lowest terms proves (2).

The \(p\)-valuations at successive powers are superadditive by the same tensor products as in C903.
Hence their normalized limit exists and equals the supremum by the elementary division into fixed size blocks used there.
Applying the valuation to (2), dividing by \(mn\) and letting \(n\to\infty\) bounds \(v_p(d_{\mathbb C}(G^m))/m\) by the rational limit.
Taking the supremum over \(m\) and using divisibility for coefficient inclusions proves equality of all the limits.

### Consequences at bounded torsion

For finite \(L\), the least common multiple of the finite subgroup orders in \(G^j\) is \(L^j\).
Every finite subgroup embeds in the product of its projections, giving one divisibility.
For the other, for each prime divisor of \(L\) take the \(j\)-th power of a finite subgroup attaining the required prime exponent.
Thus \(L^j\mid d_E(G^j)\) whenever the latter is finite.
The supremum description in (1) now proves the three equivalences.

Finally under finite \(B(G)\), every \(R_{\mathbb C}(J)\) has finite length by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The proof identifying the central projections works over \(\mathbb C\) as well.
They already belong to the complex group ring, so [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) gives \(D_{\mathbb C}(J)=R_{\mathbb C}(J)\).

## Current assessment

[Selected decision](#decision-reviewed-power-growth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:19 |
| status | open |
| reason | Check the full comparison on direct powers of the same group, including torsion and the fixed overhead in the divisibility. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary discrete groups and coefficient subfields, common exponential growth, all prime rates at finite growth, integral comparison for bounded torsion and the ring and projection conclusions. |
| argument | [Argument](#argument) | Projection coefficients, algebraic extension, central conjugation orbits on powers, alternating tensors, the single degree and single projection in the arithmetic bound. |
| dependency | [C903](Yin_C_A0903_v1.md#decision-reviewed-projection-scalars) | Independence, limits and a common auxiliary projection. |
| dependency | [C904](Yin_C_A0904_v1.md#statement) | Finite extension comparison on all powers, attainment and the algebraic closure. |
| dependency | [C902](Yin_C_A0902_v1.md#decision-reviewed-torsion-patterns) | Finite normal support of central projections on each power. |
| dependency | [C900](Yin_C_A0900_v1.md#decision-reviewed-central-extension) | Passage from the central unit criterion to equality of denominators. |
| dependency | [C96 v1](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) | Nonzero alternating tensor and annihilation on a product kernel. |
| dependency | [C778](Yin_C_A0778_v1.md#the-two-regular-closures) | Centrality of the affiliated coefficient field. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite length and equality of rank groups. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Largest finite normal subgroup and equality of closures from the central projections. |
| support | [C779](Yin_C_A0779_v1.md#a-single-direct-power) | Comparison with finite-power tests using an overgroup or a minimal finite subgroup corner. |

### Decision reviewed-power-growth

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:25 |
| status | proved |
| reason | The projection coefficient field and its algebraic closure preserve the rate. The finite normal subgroup determines all central projection atoms on every power, so their tensor products remain atoms and central detection transfers the denominators to complex coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary discrete groups and coefficient subfields, common exponential growth, all prime rates at finite growth, integral comparison for bounded torsion and the ring and projection conclusions. |
| argument | [Argument](#argument) | Projection coefficients, algebraic extension, central conjugation orbits on powers, alternating tensors, the single degree and single projection in the arithmetic bound. |
| dependency | [C903](Yin_C_A0903_v1.md#decision-reviewed-projection-scalars) | Independence, limits and a common auxiliary projection. |
| dependency | [C904](Yin_C_A0904_v1.md#statement) | Finite extension comparison on all powers, attainment and the algebraic closure. |
| dependency | [C902](Yin_C_A0902_v1.md#decision-reviewed-torsion-patterns) | Finite normal support of central projections on each power. |
| dependency | [C900](Yin_C_A0900_v1.md#decision-reviewed-central-extension) | Passage from the central unit criterion to equality of denominators. |
| dependency | [C96 v1](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) | Nonzero alternating tensor and annihilation on a product kernel. |
| dependency | [C778](Yin_C_A0778_v1.md#the-two-regular-closures) | Centrality of the affiliated coefficient field. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite length and equality of rank groups. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Largest finite normal subgroup and equality of closures from the central projections. |
| support | [C779](Yin_C_A0779_v1.md#a-single-direct-power) | Comparison with finite-power tests using an overgroup or a minimal finite subgroup corner. |
| review | [R862](../audits/reviews/Yin_R_A0862_v1.md#finding) | Independent full-chain check of the spectral and scalar steps at each use, the fixed auxiliary degree and projection, the prime rates and the precise same-group torsion statement. |
