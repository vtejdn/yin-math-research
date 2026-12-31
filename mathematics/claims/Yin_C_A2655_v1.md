---
author: Yin
---

# All matrix series integral and a growing range of exact free ranks in a ring with divergent logarithm

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), [C2652](Yin_C_A2652_v1.md#statement) leaves the tests with unrelated coefficients on opposite edges.
We impose all those formal determinant tests on one subring of an actual integral group ring.
The subring has a fixed number of generators of squared \(L^2\) norm at most two, and its markings can be chosen so that all word matrices in an explicit growing range satisfy the determinant sign and have the free ranks.
Two fixed matrices in the ring violate these conclusions at longer word lengths.

## Statement

There is a finitely presented group \(G\) in which every nonidentity element of finite order has order two.
Use left convolution, regular trace \(\tau\) summed on matrix diagonals, trace rank of the closed image, and \(\mathcal P\) for the integral of the logarithm on strictly positive singular values omitting the kernel.

There is an automorphism \(\sigma\) of order two and a finitely generated unital integral star ring
\[
                        S\subseteq R=(\mathbb ZG)^\sigma .
\]

### The full formal tests and two fixed matrices

For **every square matrix** \(Y\) over \(R\), with no symmetry assumption, the formal series
\[
                 \exp\left(\pm\sum_{j\ge1}
                     \operatorname{Tr}_G(Y^j)\frac{t^j}{j}\right)      \tag{1}
\]
have integer coefficients.
This remains true with any unital subring \(D\) of a commutative \(\mathbb Q\)-algebra in place of \(\mathbb Z\), with the conclusion that the coefficients lie in \(D\).
In this formulation take matrices over \((DG)^\sigma\) with \(\sigma\) acting only on the group.
Thus integral polynomial coefficients with arbitrary independent commuting variables for different entries and different group orbits are allowed.

In \(M_2(S)\) there are two fixed positive matrices \(Z,P\) such that
\[
           Z\text{ is injective},\qquad \mathcal P(Z)=-\infty,
                        \qquad\operatorname{rk}P=\tfrac12.             \tag{2}
\]
Every unitary in \(R\) is a signed element of a free subgroup \(F(A,B)\) of \(G\).
The full fixed ring \(R\) has an orthogonal additive basis of elements of squared norm \(\tau(u^*u)\) one or two.

### The same ring with changing marks

For a fixed \(b\ge1\), and every integer \(N\ge1\), the same \(S\) has star generators
\[
                  A,\ B,\ p_{i,N}+q_{i,N}\quad(1\le i\le b),
\]
where \(A,B,p_{i,N},q_{i,N}\) are group elements and \(\sigma(p_{i,N})=q_{i,N}\).
The first two generators are unitary.
The others each have squared norm two.
The list of \(2+2b\) **individual** group labels generates \(G\) and converges as a marking to the free group on that list.
No nonempty freely reduced word of length less than \(N\) in the individual labels represents the identity or a torsion element.

For any complex matrix of words in these individual labels of lengths at most \(l\) including inverses, with smaller dimension \(r\ge1\), the following hold.

* For \(2l(r+1)<N\), its rank equals its free rank and is an integer.
  With integral coefficients its omitted logarithm is nonnegative.
* For \(4l(r+1)<N\), the masses at all singular values, including zero, agree with the corresponding free masses.
* For \(2l<N\), the singular distribution functions differ from the free ones by at most \(4lr/(N-2l)\) in supremum norm, with summed input trace.

These tests include all polynomials of word length at most \(l\) in the displayed star generators by expanding the sums.
In this reading, free evaluation means pairing the corresponding free group letters by the same sums.
The two matrices in (2) admit integral expressions of word length at most \(8bN+3\) in those star generators, whereas neither admits one of length less than \(N/6\).

Thus this example does not give a single fixed word matrix with the bad behavior throughout the sequence of markings.
It gives no torsion-free counterexample.
In contrast to [C2208](Yin_C_A2208_v1.md#the-simultaneous-tests), we require agreement with integer ranks only on growing ranges of words and allow a global failure.

## Argument

### The swap

Let \(\Gamma_0\) be the finitely presented group of [C1114](Yin_C_A1114_v1.md#statement).
It has only order two as possible nontrivial torsion order and an integral positive injective scalar \(X\) of logarithm minus infinity.
Take
\[
       \Gamma=\Gamma_0\times C_2^2\times\mathbb Z,\qquad
       \Delta=\Gamma_1*\Gamma_2,\qquad G=\Delta*F(A,B),
\]
where the two numbered factors are copies of \(\Gamma\).
Let \(\sigma\) interchange these copies and fix \(A,B\).
The groups used here are finitely presented by taking the finite presentations of the factors, with finitely many extra commutation relations for direct products.
In a free product a finite order element is conjugate into a factor, since a cyclically reduced word of syllable length at least two has powers of unbounded length.
This verifies the torsion assertion about \(G\).

The extension \(G\rtimes\langle j\rangle\), \(j^2=1\) acting by \(\sigma\), is
\[
                    \Gamma_1 *\big(F(A,B)\times C_2\big).
\]
Indeed eliminating the second copy by \(j\Gamma_1 j^{-1}\) leaves just the displayed presentation.
In particular that extension has no element of order four.
By uniqueness of reduced words the fixed group in \(G\) is exactly \(F(A,B)\).
A unitary in the integral group ring has sum of squares of coefficients one and so is a signed group element.
The orbit basis of \(R\) consists of the individual fixed elements and the sums \(s(u)=u+\sigma(u)\) on orbits of size two.
This gives the asserted norms and orthogonality.

### Primitive classes with an order-two product

Use the [primitive cycle calculation of C2652](Yin_C_A2652_v1.md#primitive-words-and-finite-orders) for the negative sign in (1).
The alphabet has one edge for each matrix position and group label with nonzero coefficient.
The swap acts on this alphabet without changing the position or coefficient.
Thus it acts on primitive cyclic classes without changing the weight.
An infinite-order group product contributes nothing, and a product equal to the identity gives an integral linear factor in the cycle monomial.

Suppose a primitive cyclic class with group product of order two were fixed under the swap.
On a chosen list the swap would act by a rotation whose square preserves the list.
By primitivity the rotation is either trivial or by half the length.
For a trivial rotation all labels would belong to the fixed free subgroup, precluding a product of order two.
For a half rotation the product has the form \(g\sigma(g)=(g j)^2\) in the extension.
This would give an element of order four, also impossible.

Consequently the classes of order-two product come in pairs.
By (4) of C2652 each contributes a square root of \(1-w^2t^{2l}\), where \(l\) is the cycle length and \(w\) the product of its scalar weights.
The two weights agree without any conjugation or reversal of the arrows.
The paired factor therefore has coefficients in the original ring.
Inverting the full product proves (1) with either sign.

### Keeping the two operators in the fixed ring

Let \(c_1,c_2\) be the generators of the two order-two factors of \(\Gamma\), and let \(z\) generate its infinite cyclic factor.
Write \(z_i\) for the two copies in \(\Delta\).
Put
\[
           V=z_1-z_2,\qquad
           L=\begin{pmatrix}1& V\\1&-V\end{pmatrix}.
\]
The word \(z_1^{-1}z_2\) has infinite order, so \(V\) is injective with full logarithm zero by the infinite cyclic circle law.
Factoring \(L\) as a numerical matrix of determinant \(-2\) times \(\operatorname{diag}(1,V)\) gives injectivity and full logarithm \(\log 2\).
A square injective matrix also has dense range by polar decomposition and faithfulness of the finite trace.

For \(Y\in\mathbb Z\Gamma\), with copies \(Y_1,Y_2\), form
\[
                  M(Y)=L^*\operatorname{diag}(Y_1,Y_2)L .
\]
Its entries are fixed by the swap since \(\sigma(V)=-V\) and thus the two rows of \(L\) are exchanged.
For positive \(Y\) the matrix is positive.
Right multiplication by \(L\) preserves the closed range of the diagonal matrix, and left multiplication by \(L^*\) preserves its trace rank since it is injective on that closed range.
In particular \(M(Y)\) has twice the rank of \(Y\) measured in the group trace.

Take \(Z=M(X)\), with \(X\) included from \(\Gamma_0\).
The full logarithm is \(2\log2+2\mathcal P(X)=-\infty\) by multiplicativity for the full logarithm in [C513](Yin_C_A0513_v1.md#argument).
Also \(Z\) is injective.
Take \(P=M((1+c_1)(1+c_2))\).
Its input is four times the average projection of \(C_2^2\), of trace one quarter.
This proves (2) over \(R\).

### The finite marking

Take a finite list \(u_1,\ldots,u_b\) in \(\Delta\), one representative per nonidentity swap orbit used in any entry of \(Z,P\), enlarged to include representatives of the orbits of a finite generating set of \(\Gamma_1\).
Every nonidentity element of \(\Delta\) is moved.
Let \(S\) be the unital integral star ring generated by \(A,B\) and the \(s(u_i)\).
The orbit expansion gives \(Z,P\in M_2(S)\).

For \(j\ge1\) set \(w_{j,N}=A^{jN}B A^{-jN}\).
Use the labels
\[
           p_{i,N}=w_{2i-1,N}\,u_i\, w_{2i,N},\qquad
           q_{i,N}=w_{2i-1,N}\,\sigma(u_i)\, w_{2i,N}.
\]
The outside factors are units in \(S\) fixed by \(\sigma\), so the new sums and \(A,B\) generate exactly \(S\) using adjoints.
Removing those factors from the individual group labels recovers \(u_i,\sigma(u_i)\), so the raw labels generate \(G\).
Removing them from a sum uses length
\[
              |w_{2i-1,N}|+1+|w_{2i,N}|=(8i-2)N+3
\]
in the displayed star generators.
The required upper length follows by addition of the original orbit sums and scalars.

### Why the finite interval is free

Give \(A\) height one and all of \(\Delta,B\) height zero.
The kernel is the free product, over \(h\in\mathbb Z\), of the copies
\[
             \Delta_h=A^h\Delta A^{-h},\qquad
             \langle B_h\rangle,\quad B_h=A^hB A^{-h}.
\]
Indeed collecting powers of \(A\) on the right generates the kernel by this list.
After grouping successive syllables at equal positions, a reduced word in these factors expands into nontrivial words in \(\Delta*\langle B\rangle\) separated by nonzero powers of \(A\).

For each \(0\le h<N\), write \(u_{i,h}=A^h u_i A^{-h}\).
The conjugates of the two new labels at height \(h\) are
\[
            L_i u_{i,h} R_i,\qquad L_i\sigma(u_{i,h})R_i,
   \qquad L_i=B_{(2i-1)N+h},\qquad R_i=B_{2iN+h}
\]
where \(L_i,R_i\) in this display depend on \(h\).
All positions used for these outside letters and the \(B_h\) are distinct across the list of triples consisting of the height, the block index and the choice of outside letter.
In particular different heights involve disjoint free factors, including the \(\Delta_h\).

Fix \(h\).
Replace each free letter \(L_i\) by \(p'_i=L_i u_{i,h}R_i\).
This is an invertible change in the free product, fixing \(\Delta_h\), the \(R_i\) and \(B_h\), since \(L_i=p'_i R_i^{-1}u_{i,h}^{-1}\).
The second new label at this height becomes
\[
                    p'_i R_i^{-1} k_i R_i,\qquad
                      k_i=u_{i,h}^{-1}\sigma(u_{i,h}).
\]
Here \(k_i\ne1\) and has infinite order.
In fact the fold homomorphism on \(\Delta_h\) identifying the two copies of \(\Gamma\) kills \(k_i\), and is injective on every conjugate of a factor.
The finite-order assertion about free products therefore excludes any nontrivial torsion in its kernel.

It follows that the \(R_i^{-1} k_i R_i\) freely generate a free group.
A reduced product of nonzero powers at successively different indices alternates nontrivial elements of \(\Delta_h\) with nontrivial words in distinct \(R_i\), and cannot reduce to the identity.
Together with \(B_h\) and the \(p'_i\) they are a free list by the free product decomposition.
Multiplying each conjugate on the left by its \(p'_i\) preserves freeness of the list, as the inverse change is immediate.
Taking all the disjoint heights proves (1) of [C2654](Yin_C_A2654_v1.md#statement) with \(W=N\) and with \(B,p_{i,N},q_{i,N}\) the height-zero letters.

Any nonempty freely reduced word of length less than \(N\) and nonzero height has infinite order.
At height zero, collecting \(A\) to the right uses positions in an interval of at most the length plus one.
The collected word is nontrivial in the free model and hence in this free interval, using a common conjugation to translate the positions.
It therefore has infinite order too.
This proves the marking assertion.

Apply C2654 for the matrix conclusions.
Since (2) contradicts respectively the logarithm sign and integer rank for matrices with smaller dimension two, the length of any integral expression of either matrix in these generators is at least \(N/6\).
The full coefficient conditions in (1) thus coexist with all the stated bounded tests, without a common threshold for every word length.

## Current assessment

[Selected decision](#decision-reviewed-swap-ring)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T02:35 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All formal matrix tests on a fixed ring, divergence and fractional rank, and simultaneous exact free tests on growing ranges on the same finitely presented group. |
| argument | [Argument](#argument) | The swap in a free product, pairing by its action on primitive cycles, positive congruences, changing the marks and the interval of free conjugates. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Primitive cycle factor for arbitrary torsion orders. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented group with all nontrivial torsion of order two and positive injective integral scalar with divergent logarithm. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full logarithm of a product, including negative infinity. |
| dependency | [C2654](Yin_C_A2654_v1.md#decision-reviewed-free-window) | Exact thresholds from the free interval, regular ranks, determinant sign and distribution controls. |
| support | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Scope comparison with global integral ranks in a subring, with a different restriction on the generators. |

### Decision reviewed-swap-ring

| Field | Value |
| --- | --- |
| date | 2026-12-31T02:41 |
| status | proved |
| reason | The order-four exclusion pairs all possible square roots in the invariant ring. Both matrices and the ring are fixed before changing the marks. The free interval gives a lower bound on the word lengths needed for either failure, and the ambient group has involutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All formal matrix tests on a fixed ring, divergence and fractional rank, and simultaneous exact free tests on growing ranges on the same finitely presented group. |
| argument | [Argument](#argument) | The swap in a free product, pairing by its action on primitive cycles, positive congruences, changing the marks and the interval of free conjugates. |
| dependency | [C2652](Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion) | Primitive cycle factor for arbitrary torsion orders. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented group with all nontrivial torsion of order two and positive injective integral scalar with divergent logarithm. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Full logarithm of a product, including negative infinity. |
| dependency | [C2654](Yin_C_A2654_v1.md#decision-reviewed-free-window) | Exact thresholds from the free interval, regular ranks, determinant sign and distribution controls. |
| support | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Scope comparison with global integral ranks in a subring, with a different restriction on the generators. |
| review | [R2637](../audits/reviews/Yin_R_A2637_v1.md#finding) | Independent review of the orbital matrices, formal variables, positive congruences, changing marks and all free comparison ranges, including the scope of C2208. |
