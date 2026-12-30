---
author: Yin
---

# Removing identity summands and testing the positive remainder before extension

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) I tested the reduction of [C2550](Yin_C_A2550_v1.md#what-would-make-the-transfer-a-counterexample) when the matrix is enlarged and the ambient group is changed.
A representation of the original group need not extend, so a restriction using a finite-dimensional representation of the final group can be lost.
The tests here take place on the original group itself.

## Statement

Let \(X\in M_k(\mathbb Z H)\) be positive with bounded inverse in the regular representation of a torsion-free discrete group \(H\).
Use the regular trace summed on matrix diagonals, denoted \(\mathrm t\).
Let \(M=\|X\|\), \(k\ge1\).
Allow finitely many of the following steps in any order.

* Pass to a torsion-free overgroup.
* Adjoin an identity summand, or make a congruence by an integral group-ring matrix with integral group-ring inverse.
* Subtract \(S^*S\) for integral rows \(S\), keeping the result positive with bounded inverse.

For any final form \(Y_1\) set \(D=\det (Y_1)_e\).
There are integers \(1\le d\le D\) and \(0\le h\le\min(k,4(D-d))\), and a positive definite integral symmetric matrix \(C\) of order \(k-h\) with determinant \(d\).
Use the empty matrix with determinant one when needed.

In the last group there are an integral stack \(S\) of width \(k\) and an integral matrix \(T\) of shape \(k\) by \(k-h\) such that, setting \(Y=X-S^*S\), \(R=T^*Y\),
\[
         Y>0,\quad Y^{-1}\ \text{bounded},\qquad
         T^*YT=C,\quad RT=C,\qquad
         Z=Y-R^*C^{-1}R\ge0,\quad \operatorname{rk} Z=h .             \tag{1}
\]
The rank means the trace dimension of the closure of the range.
The columns of \(T\) are part of an invertible integral matrix after zero extension into the extra coordinates.
One can arrange
\[
           \operatorname{Tr}C\le 4 d k^3,\quad
           \|R\|_{\ell^1}\le 4 d k^3\,\mathrm t X,\qquad
           \|S\|_{\ell^1}\le \mathrm t X .                           \tag{2}
\]
These bounds are independent of the number of adjoined coordinates.

There are integral rows \(S_a,R_a\) over \(H\), collected in stacks of the corresponding sizes with finitely many nonzero stacks, giving
\[
 \begin{split}
 Z_H&=X-\sum_a(S_a^*S_a+R_a^*C^{-1}R_a),\qquad
                0\le Z_H\le X,\quad dZ_H\in M_k(\mathbb ZH),\\
 \mathrm t(X^{-1}Z_H)&\le h,\qquad \mathrm t(Z_H^2)\le M^2h .         \tag{3}
 \end{split}
\]
The bounds on the coefficient sums in (2) apply to the entire lists.
The stacked \(R_a\) have regular rank at least \(k-h\) and their ordinary augmentations have rank at least \(k-h\) over \(\mathbb Q\) and modulo any prime not dividing \(d\).
More generally their augmented rank modulo a prime \(p\) is at least \(k-h-\lfloor\log_p d\rfloor\).
No low rank assertion about \(Z_H\) is needed.

In particular suppose \(H=H_0\times L\), with either factor allowed to be trivial.
Let \(\varphi\) be a positive definite function on \(L\) in \(\ell^p(L)\), \(2\le p<\infty\), and let \(\Phi\) apply \(\varphi\) linearly to the second group coordinate, keeping the first in the regular representation.
For every bounded rectangular matrix \(J\) over \(\mathcal N(H_0)\) with \(k\) rows, and \(h>0\), one has
\[
 \boxed{\quad
   \mathrm t\left(\big(J^*\Phi(X)J\big)_-^2\right)
     \le \|\varphi\|_p^2(d^2 h M^2)^{1-2/p}\,
                       h\|J^* X J\|^2 .\quad}                       \tag{4}
\]
Here \(A_-=\max(0,-A)\) by spectral calculus, and the trace on the left uses \(H_0\).
On the right use the original regular \(X\), with \(J\) acting on the first group coordinate.
If \(h=0\) the left side vanishes.
The test neither requires positivity of \(\Phi\) on arbitrary positive elements of the reduced algebra nor an extension of \(\varphi\) to any larger group.

## Argument

### Dropping the extra coordinates

Work in the final group, where the original norm and spectral measures are unchanged by decomposition over right cosets.
Pull the subtractions back through all previous congruences, adjoining zero columns at later identity summands.
As in [C2550 (8)](Yin_C_A2550_v1.md#what-would-make-the-transfer-a-counterexample), the total subtracted Gram matrix lies strictly below \(X\oplus I_l\), where \(l\) is the total number of extra coordinates.
Every extra column must be zero since on an extra site its squared norm is an integer less than one.
After deleting these zero columns, the pulled-back rows form a single integral stack \(S\), with
\[
                        Y_1=V^*(Y\oplus I_l)V
\]
for an invertible integral change \(V\).
Here \(Y=X-S^*S\) is positive with bounded inverse.
The estimate on \(S\) in (2) follows by integrality from \(\|S\|_{\ell^1}\le\mathrm t(S^*S)\).

By the primitive restriction and the decrease by at least a quarter of the lost dimension in [C2550 (5)](Yin_C_A2550_v1.md#a-stronger-estimate-on-consecutive-powers), there is an integral primitive lattice of codimension \(h'\le4(D-d')\) on which \(Y_1\) is a constant matrix \(C'\) of determinant \(d'\).
Indeed sum the decreases up to the first constant restriction.
Complete its basis to a unimodular basis and apply \(V\).
Write the selected \(n=k+l-h'\) columns as \(\binom{T'}{B}\) with \(B\) on the last \(l\) coordinates.
We have
\[
              (T')^*Y T'+B^*B=C',\qquad
         A=((T')^*Y T')_e,\quad N=(B^*B)_e,\quad A+N=C'.             \tag{5}
\]
The two identity coefficients are ordinary positive semidefinite integral matrices.

Let \(j\) count the eigenvalues strictly between zero and one of \((C')^{-1/2}N(C')^{-1/2}\).
Its multiplicity at one is at most \(l\).
In fact this multiplicity is the dimension of \(\ker A\).
Every vector of \(\ker A\) placed at one site is sent to zero by \(T'\) since \(Y\) is positive with bounded inverse.
The same is true at every translate.
On that invariant space \(B\) must be injective by (5), so its trace dimension is at most \(l\).

Moreover \(\det(A+tN)\) has exactly \(j+1\) nonzero coefficients, all positive integers.
In the orthonormal coordinates it is \(d'\) times a power of \(t\) times a product of the \(j\) factors \(1-\lambda+\lambda t\) with \(0<\lambda<1\).
Let \(C\) be the restriction of \(C'\) to the primitive integer kernel lattice of \(N\).
The leading coefficient is at least \(d=\det C\).
Indeed complete a basis of that kernel to a unimodular integral basis.
The nonzero block of \(N\) on the complementary coordinates is positive definite with integral determinant at least one.
The coefficient of degree \(\operatorname{rank}N\) is this determinant times that of the initial block of \(A\), which is \(d\).
Evaluating at one gives \(d'\ge d+j\).

Restrict the columns in (5) to this same primitive kernel.
Now \(B\) vanishes by the zero norms of its columns on one site and right translation.
The restricted matrix \(T\) therefore satisfies \(T^* Y T=C\).
It has at least \(n-l-j=k-h'-j\) columns, and at most \(k\) by regular injectivity.
Their codimension \(h\) satisfies \(h\le h'+j\le4(D-d)\).
All basis changes on these columns can be extended to the full invertible integral matrix, proving the extension assertion.
These arguments also apply when either kernel lattice is zero.

### A bound for the integral rows

Choose an integral basis for the metric \(C\) by choosing shortest nonzero vectors successively in the orthogonal quotients, as in [C2541](Yin_C_A2541_v1.md#ranges-of-lattice-slopes).
Each quotient has covolume at most \(\sqrt d\), since the preceding primitive columns have a positive integral Gram determinant.
The elementary cube bound there gives length at most \(2\sqrt{k d}\) for each shortest vector, which is primitive.
Lift it, reducing the component in the direction of each earlier orthogonalized vector to a multiple of absolute value at most one half, in reverse order.
Its total squared length is at most \(4 k^2 d\) by orthogonality.
The successive lifts form an integral basis by primitivity in the successive quotients.
This gives \(\operatorname{Tr} C\le4k^3 d\).

The matrix \(Y^{1/2} T C^{-1/2}\) is an isometry.
Writing \(P\) for its final projection gives
\[
                 R^*C^{-1} R=Y^{1/2} P Y^{1/2},\qquad
                 Z=Y^{1/2}(I-P)Y^{1/2}.
\]
Thus (1) holds by invertibility of \(Y^{1/2}\) and the trace of \(P\).
Also \(R^*R\le\|C\|Y\), giving the estimate in (2) by integrality.

### Returning to the original group

Write \(R=\sum_a a R_a\), \(S=\sum_a a S_a\) over distinct left cosets \(aH\) of the original group.
Restriction of the coefficients of \(Z\) to \(H\) yields precisely the formula in (3), since \(a^{-1}b\notin H\) for different representatives and \(C\) is constant.
This restriction is compression to the original sites, hence \(0\le Z_H\le X\).
The adjugate formula gives integrality after multiplication by \(d\).
The coefficient sums split exactly.

Since \(0\le Z\le X\) and \(\operatorname{rk} Z=h\),
\[
       0\le X^{-1/2} Z X^{-1/2}\le I,\qquad
                      \mathrm t(X^{-1/2} Z X^{-1/2})\le h.
\]
Compression to \(H\) commutes with the two factors from \(X\) and preserves the summed trace by the identical diagonal entries at the identity.
This proves the first trace estimate in (3).
The second follows from \(\mathrm t Z_H^2\le\mathrm t Z^2\) by Parseval and the upper bound \(M\) on \(Z\).

The stacked \(R_a\) have rank at least \(k-h\).
Indeed an input in their common kernel over the larger group lies in the kernel of \(R\), which is onto by (1).
The rank of the stack is unchanged in passing from the original group to the larger one.
For augmentation, the sum of the augmented \(R_a\) has a right multiple \(C\) by (1), so over every field the stacked rank is at least the rank of the reduction of \(C\).
A rank drop of \(j\) modulo a prime forces that prime to the power \(j\) to divide the determinant, by integral diagonal reduction.
This gives the stated bounds.

### A positive definite test

The difference \(X-Z_H\) is a sum of squares with a positive constant metric by (3), so \(\Phi(X-Z_H)\ge0\).
Indeed for a row \(\sum_l V_l l\) over the direct product with \(V_l\) on \(H_0\), its square here means its adjoint times itself.
Its image is \(\sum_{l,l'}V_l^*V_{l'}\varphi(l^{-1}l')\), positive by the defining scalar Gram matrices of \(\varphi\).
First absorb any positive constant metric by its positive square root.
Thus \(J^*\Phi(X)J\ge J^*\Phi(Z_H)J\).
For \(A\ge B\) selfadjoint in a finite tracial algebra we have \(\|A_-\|_2\le\|B\|_2\), using \(\mathrm t A_-^2=-\mathrm t(A_- A)\le-\mathrm t(A_- B)\) and Cauchy–Schwarz.
Write \(\|V\|_2^2=\mathrm t(V^*V)\).

Let \(Z_H=\sum_{l\in E}Z_l l\) be collected in the \(L\) coordinate, with every \(Z_l\ne0\).
Then
\[
                   |E|\le d^2\mathrm t Z_H^2\le d^2 M^2 h           \tag{6}
\]
by integrality after scaling and Parseval.
If \(E\) is empty the negative part vanishes.
Otherwise,
\[
 \|J^*\Phi(Z_H)J\|_2
   \le \|\varphi\|_p |E|^{1/2-1/p}
                    \left(\sum_{l\in E}\|J^* Z_l J\|_2^2\right)^{1/2}
   =\|\varphi\|_p |E|^{1/2-1/p}\|J^* Z_H J\|_2 .
\]
This is Cauchy–Schwarz followed by Hölder on the finite list and Parseval in \(L\).
The same set \(E\) still suffices for arbitrary bounded \(J\) over the first group.
Put \(W=X^{-1/2}Z_H X^{-1/2}\).
Its squared Hilbert–Schmidt norm satisfies \(\|W\|_2^2\le\mathrm t W\le h\) by (3) and \(0\le W\le I\).
Therefore
\[
         \|J^* Z_H J\|_2\le\|X^{1/2}J\|^2\sqrt h
                         =\|J^* X J\|\sqrt h .
\]
This proves (4).

The same proof uses only a positive definite function on \(L\) for the test of the sum of squares.
Its \(\ell^p\) bound is used solely to control the cost of the remainder.
An evaluation in a tracial representation that already extends trace-preservingly to the regular algebra cannot detect negativity of \(X\).
The point of (4) is to allow a test that is positive on squares while still detecting a negative part for a regular positive matrix.
The bound is a necessary condition for the proposed reductions, without a lower bound for \(\mathcal P(X)\) in general.

## Current assessment

[Selected decision](#decision-reviewed-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The original-size constant restriction, estimates for the integral rows and positive remainder, and the test by a positive definite function in (1)–(4). |
| argument | [Argument](#argument) | Removal of identity coordinates by a determinant polynomial, shortening the basis, coset restriction, support count and compression by arbitrary operators on the first factor. |
| dependency | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | Pullback to a single stack and the rank charge at each decrease of the determinant in (5) there. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Shortest vectors from the elementary lattice bound and successive orthogonal quotients. |

### Decision reviewed-extension

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:57 |
| status | proved |
| reason | I checked that the determinant polynomial charges every mixed direction, that the coset decomposition is valid for rectangular stacks, and that bounded first-factor compressions preserve the support count. I accept the independent review for the full necessary condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The original-size constant restriction, estimates for the integral rows and positive remainder, and the test by a positive definite function in (1)–(4). |
| argument | [Argument](#argument) | Removal of identity coordinates by a determinant polynomial, shortening the basis, coset restriction, support count and compression by arbitrary operators on the first factor. |
| dependency | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | Pullback to a single stack and the rank charge at each decrease of the determinant in (5) there. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Shortest vectors from the elementary lattice bound and successive orthogonal quotients. |
| review | [R2532](../audits/reviews/Yin_R_A2532_v1.md#finding) | Independent check of (1)–(4) including the completion, the field ranks and the unbounded positive definite evaluation on finite supports. |
