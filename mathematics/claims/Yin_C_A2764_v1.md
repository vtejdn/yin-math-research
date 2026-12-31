---
author: Yin
---

# Reduction to matrices with bounded left inverses on every coefficient space below two

For A0006 v2 on S49 and S110, a positive integral square can be changed by one congruence over a free product.
The cost in logarithmic determinant is bounded at fixed size.
After the change all finite coordinate compressions have bounded normalized inverse moments of every order, even when the regular logarithm is infinite.
The change can preserve an assigned congruence on the original entries.

## Statement

### Left inverses

Take a discrete group \(H\), an integer \(q\ge1\) and a matrix \(X\) over \(\mathbb C H\) with \(k\ge1\) columns, a positive finite number of rows and trivial kernel for left convolution on \(\ell^2\).
Use \(G=H*\mathbb F(a_1,\ldots,a_l)\) and \(P\) of [C2761 (1)](Yin_C_A2761_v1.md#a-matrix-of-free-translations), with \(l=2kh\) and \(h\) the least power of two at least \(k\).
Then \(X P\) has a bounded left inverse on each \(\ell^p\) of site coefficients for \(1\le p<2\), with the corresponding column and row multiplicities.
The left inverses need not be translation invariant.
They may depend on \(p\).
We use the \(\ell^p\)-norm of the list of Euclidean norms at sites, equivalent to the usual coefficient norm.

### The positive matrix

For any positive injective \(A\in M_k(\mathbb ZH)\) set
\[
                                Y=P^* A P .
\]
This is a positive injective matrix over \(\mathbb ZG\) with the same size, the same augmentation and \(Y\equiv A\bmod q\).
With regular probability trace summed over the matrix diagonals, and \(\mathcal P\) denoting the logarithmic integral on strictly positive singular values, we have
\[
 \begin{split}
      \|Y\|_{\ell^1}&\le k^2(1+lq)^2\|A\|_{\ell^1},\\
      \mathcal P_G(A)&\le\mathcal P_G(Y)
                      =\mathcal P_H(A)+2\mathcal P_G(P)
                      \le\mathcal P_H(A)+2k\log(1+lq).              \tag{1}
 \end{split}
\]
The coefficient norm sums absolute values across all entries.
The conclusion includes \(-\infty\).

In addition, the same \(Y\) satisfies both properties below.

* For each \(1\le p<2\), \(Y\) on \(\ell^p(G)^k\) has a bounded left inverse.
* For every \(s>0\) there are constants \(C_{s,\epsilon}\) such that for every finite nonempty set \(F\subset G\), every nonzero subspace \(V\) on its \(k|F|\) coordinates and \(0<\epsilon\le1\),
  \[
                   \frac{\operatorname{Tr} Y_V^{-s}}{\dim V}
                   \le C_{s,\epsilon}
                      \left(\frac{k|F|}{\dim V}\right)^\epsilon .       \tag{2}
  \]
  Here \(Y_V\) denotes the ordinary compression to \(V\) by an isometry, with ordinary trace on this finite space.
  In particular the full coordinate compressions have a bound independent of \(F\).
  The constants are allowed to depend on \(Y\).

### Consequences

For the class of all torsion-free groups it suffices to test each of the two lower bounds of A0006 on positive injective integral squares satisfying both properties.
This includes the transfer of explicit uniform lower bounds in the size and coefficient sum.
On general groups there is even a single positive injective integral **scalar** satisfying both properties with logarithmic integral \(-\infty\).

## Argument

### Using a finite convolution before reading the tree

We may rescale \(X\) to a contraction.
We will use C2761 (9) with an auxiliary matrix \(U\) of finite support for which
\[
             UX=I+E,\qquad [E]_1=0,\qquad \mathrm t(E^* E)<\eta^2    \tag{3}
\]
for any prescribed \(\eta>0\), where the brackets denote the coefficient at the identity.
Indeed spectral inversion above a positive cutoff tending to zero, with the adjoint polar isometry on the right, gives bounded matrices whose products with \(X\) tend to the identity in trace square norm by injectivity.
Approximate each such matrix by a finite group-ring matrix in trace square norm.
Multiplication by \(X\) does not increase this approximation error.
The identity coefficients of the products converge to \(I_k\), so left multiplication by the numerical inverses of those coefficients gives (3).

In C2761 (9), \(D U X P S^{-1}=I+J\).
The site scaling \(S\) and its inverse are bounded on each of the spaces in question.
The reading \(D\) uses uniformly bounded rows of fixed finite lengths with disjoint sites and is also bounded there.
Finite convolution \(U\) acts boundedly by the triangle inequality.
Write \(\theta_0<1\) for the largest leading child block norm and \(a=x_*/x_-\) for the ratio of weights in C2761.
For the child operator \(J\), the individual blocks have norms at most \(\theta=\max(\theta_0,\sqrt a\,\eta)\) and each row has sum of squared block norms at most \(1+a\eta^2\).
Every site belongs to at most one such row.

For \(1<p<2\) take the conjugate exponent \(p'>2\).
Apply Hölder's inequality to the blocks of each row and then sum over the outputs using disjointness.
This gives
\[
           \|J\|_{p\to p}\le \theta^{1-2/p'}(1+a\eta^2)^{1/p'} .
\]
For \(p=1\) the bound is \(\theta\).
For each fixed \(p<2\) we can make the bound strictly below one by choosing \(\eta\) small.
Thus \(S^{-1}(I+J)^{-1} D U\), with the inverse given by a norm convergent geometric series, is a bounded left inverse.
All identities first hold on finite columns and extend by density.

The same proof with trivial initial \(X=I_k\) applies to \(P^*\) itself.
Use the free basis \(a_i^{-1}\) and the unitary coefficients \(U_i^*\) instead of \(U_i\).
The tree and reading estimates of C2761 use only the individual unitarities, the weights and the free basis, without the averaging identity from the other direction of the depth estimate.
This proves the assertion for \(P^*\) and hence for \(Y\) by composition with the result for \(A P\).

### Regular logarithms and finite inverse moments

The augmentation, congruence and coefficient bound follow from (1) of C2761 and the \(k(1+lq)\) signed terms counted with multiplicity.
Give every \(a_i\), \(i\ge1\), height one and \(H\) height zero.
This homomorphism onto the integers writes \(G\) as a cyclic extension with a chosen height-one generator.
The polynomial \(P\) has constant term \(I_k\) and its only other terms have height one.
C513 (2) makes it invertible in the logarithmic ring with \(\mathcal P_G(P)\ge0\).
The upper bound follows from \(\|P\|\le1+lq\).
Thus \(Y\) is injective, and multiplicativity in C513, allowing zero ordinary determinant, gives (1).
The subgroup inclusion of \(A\) preserves the singular law by decomposition on right cosets.

Set \(X_0=A^{1/2}/c\), where \(c=\max(1,\|A\|^{1/2})\).
It is an injective contraction.
For the spectral subspace of \(Y_V\) strictly below \(c^2 e^{-2t}\), its vectors under the isometric inclusion satisfy
\[
                        \|X_0 P y\|^2
                            =c^{-2}\langle Y y,y\rangle
                            < e^{-2t}\|y\|^2
\]
when nonzero.
Apply C2761 (4).
For each \(b>0\), with a constant allowed to depend on \(A,q,b\), the number of eigenvalues of \(Y_V\) strictly below \(e^{-u}\) is at most \(C_b k|F|e^{-bu}\) for all \(u\ge0\), by taking \(t=u/2\) and enlarging the constant on the initial bounded interval.
All eigenvalues are positive by injectivity.
Integrating this bound against \(s e^{su}du\) with \(b>s\) and adding \(\dim V\) gives (2) for \(\epsilon=1\).
Use that result with \(s/\epsilon\) and take the \(\epsilon\)-power by the normalized scalar power mean inequality to get (2) in general.

### Returning to the original questions

Take \(q=1\) for the reduction.
If \(H\) is torsion-free then \(G\) is torsion-free by cyclic reduction in the free product.
Bounds for the restricted tests transfer to all positive injective integral squares over torsion-free groups by (1).
In particular they apply to \(q' J\) in the injective cases of C1697 (1), writing \(q'\) for the integer in that construction.
Then C1697 (5) transfers them to its scalar diagonal, with additive costs bounded explicitly in the size and coefficient sum as there.
The equivalences in C1697 give both tests in the original scope, including for singular inputs.
The reverse implication follows by restriction of the class of matrices tested.

For a general group take \(A\) to be the positive injective integral scalar of C1114 with divergent logarithm.
Applying (1) at \(k=1\) transfers the divergence to a scalar with both properties.
This example uses a group with torsion.

## Current assessment

[Selected decision](#decision-reviewed-left-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:20 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Left inverses on all the indicated coefficient spaces, the integral transformation (1), every finite inverse moment in (2), and the consequences for the individual and uniform questions. |
| argument | [Argument](#argument) | Finite support inversion in trace square norm, contraction on the coefficient spaces, regular determinant and finite spectral estimates, and the reductions. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | The matrix of signed permutations, disjoint rows and their estimates in (9)–(10), and the finite support estimate (4). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The height inequality (2) and multiplicativity in the logarithmic ring. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Reduction to positive injective integral tests through (1) and (5), with explicit bounds. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Positive injective scalar with divergent logarithm on a group with torsion. |

### Decision reviewed-left-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-31T15:25 |
| status | proved |
| reason | The independent review verifies the simultaneous properties of the same matrix, the determinant comparison and explicit transfer back to the full class via the coordinate test. The inverses on coefficient spaces need not preserve translations, and the moment constants can depend on the input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Left inverses on all the indicated coefficient spaces, the integral transformation (1), every finite inverse moment in (2), and the consequences for the individual and uniform questions. |
| argument | [Argument](#argument) | Finite support inversion in trace square norm, contraction on the coefficient spaces, regular determinant and finite spectral estimates, and the reductions. |
| dependency | [C2761](Yin_C_A2761_v1.md#decision-reviewed-depth-test) | The matrix of signed permutations, disjoint rows and their estimates in (9)–(10), and the finite support estimate (4). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The height inequality (2) and multiplicativity in the logarithmic ring. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Reduction to positive injective integral tests through (1) and (5), with explicit bounds. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Positive injective scalar with divergent logarithm on a group with torsion. |
| review | [R2750](../audits/reviews/Yin_R_A2750_v1.md#finding) | Full independent verification of the subcritical coefficient spaces, the congruence, all positive orders of finite inverse moments, and the two reductions. |
