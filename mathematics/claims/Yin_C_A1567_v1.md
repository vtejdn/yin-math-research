---
author: Yin
---
# Two by two tests for all integral polynomial matrices in one operator

A common lower bound for two by two polynomial matrices forces arithmetic constraints on the kernels of every power of a scalar shift.
Conversely these constraints ensure that higher matrix sizes have exactly the lower bound predicted by scalar polynomials and the rank before evaluation.
Size one alone need not suffice, even for a normal multiplication operator.

I obtained the criterion on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the Smith comparison of [C1566](Yin_C_A1566_v1.md#statement) with a test related to [C469](Yin_C_A0469_v1.md#statement).
Here the test must work inside the polynomial ring in one operator, which need not contain its adjoint.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal finite trace.
Take \(X\) affiliated with \(M\) with \(\tau\log^+|X|<\infty\), putting \(\log^+0=0\).
Use the summed trace on matrices and its restriction on corners.
Write \(\mathcal P\) for the logarithmic integral omitting the kernel and \(\nu\) for the kernel trace.
Let \(A=\mathbb Z[i]\), \(K=\mathbb Q(i)\) and set
\[
 b_q=\inf\{\,\mathcal P(H(X)):H\text{ rectangular over } A[z],
                                  \ \operatorname{rank}_{K(z)} H=q\,\}
                                \qquad(q\ge1).
\]
Write \(a=\inf_{0\ne p\in A[z]}\mathcal P(p(X))\le0\).
Then the following conditions are equivalent.

1. The integral \(\mathcal P(H(X))\) is bounded below by a finite constant for all two by two \(H\) over \(A[z]\) of rank two over \(K(z)\).
2. One has \(a>-\infty\), every eigenvalue of \(X\) is integral over \(A\), and \(\nu((X-\lambda I)^k)\) agrees at all conjugates of every eigenvalue \(\lambda\) over \(K\), for each \(k\ge1\).
3. One has \(a>-\infty\) and \(b_q=q a\) for every \(q\ge1\).

In this case the infimum in condition 1 is \(2a\).
In particular nonnegativity in those two by two tests is equivalent to nonnegativity on every rectangular polynomial matrix.
Here an eigenvalue means a point with nonzero kernel projection.
The tests in condition 1 allow singular evaluations.

## Argument

Condition 2 implies condition 3 by (2) of C1566 since the scalar bound also applies to every power, and repeating a scalar polynomial on the diagonal realizes its cost \(q\) times.
Condition 3 implies condition 1 and gives the asserted infimum using scalar multiples of the identity.
Assume condition 1.
The tests \(\operatorname{diag}(p,1)\) give \(a>-\infty\).
By [C1565](Yin_C_A1565_v1.md#statement), every eigenvalue is algebraic, since it is a Brown atom and the scalar bound implies the required power condition.

### An identity on the quotient by a polynomial image

Fix an eigenvalue \(\theta\).
Let \(f\) be the primitive polynomial in \(A[z]\) associated to its minimal polynomial over \(K\).
Let \(k\ge1\) and put \(h=f^k\).
The embeddings \(\sigma\) of \(K(\theta)\) fixing \(K\) give the distinct roots \(\sigma\theta\) of \(f\).
Write
\[
                        w_\sigma=\nu((X-\sigma\theta I)^k).
\]
Their sum is positive.
For any unit \(x\) of \(R=A[\theta]\) choose \(s\in A[z]\) with \(s(\theta)=x\).
Then \(s\) is invertible modulo \(f\) in \(A[z]\), because \(R=A[z]/(f)\) by [Gauss's lemma](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two).
It is invertible modulo \(h\) too by the finite geometric series for an error divisible by \(f\).
For \(l\ge1\) choose \(u,v\in A[z]\) with \(s^l u+hv=1\) and put
\[
       B_l=\begin{pmatrix}s^l&-v\\h&u\end{pmatrix},
               \qquad H_l=B_l\begin{pmatrix}1&0\\0&h\end{pmatrix}.
\]
We have
\[
         \mathcal P(H_l(X))
            =\mathcal P(h(X))+ l\sum_\sigma w_\sigma\log|\sigma x| .    \tag{1}
\]

Indeed work on the affiliated column module, denoting the full one-coordinate module by \(F\) and the image of \(h(X)\) by \(W\).
The volume formula (3) of C1566 adds to \(\mathcal P(h(X))\) the logarithm of \(B_l(X)\) on \(F\oplus W\).
This space is preserved by both the matrix and its inverse, by the lower left entry.
The invariant subspace \(W\oplus W\) contributes zero since the polynomial determinant of \(B_l\) is one, by elementary polynomial diagonalization as in C1566.
On the quotient \(F/W\) the action is \(s(X)^l\), invertible there by the Bézout identity.
Use the orthogonal difference to represent each quotient and eliminate the upper right entry by a shear in the logarithmic ring.
Factoring \(h\) into linear factors gives the scalar layers of C1566 (5) with \(g=1\), of total dimension \(w_\sigma\) at \(\sigma\theta\).
On these layers the action is multiplication by \((\sigma x)^l\), proving (1).

The fixed term \(\mathcal P(h(X))\) is finite.
The determinant of \(H_l\) is always \(h\), so condition 1 and \(l\to\infty\) give a nonnegative weighted sum in (1).
Testing \(x^{-1}\) as well gives
\[
                    \sum_\sigma w_\sigma\log|\sigma x|=0
                                    \qquad(x\in R^\times).           \tag{2}
\]

### What the units force

Write \(d=[K(\theta):K]\) and take a nonzero \(c\in A\) so that \(c\theta\) is integral over \(A\), for instance the leading coefficient of \(f\).
Under the \(d\) embeddings into \(\mathbb C^d\), the order \(O=A[c\theta]\subset R\) is a full lattice.
Indeed the first \(d\) powers starting at zero give an \(A\)-basis by the monic equation and the degree.
Their vectors form a complex basis by the Vandermonde determinant, and \(A\) is a planar lattice.
We use ordinary \(2d\)-dimensional volume.
Multiplication by \(y\in K(\theta)^\times\) scales it by \(\prod_\sigma|\sigma y|^2\).
Equality of the weights on testing the units of \(O\) is the dual of the spanning statement in [Conrad's account of Dirichlet's unit theorem, Section 3, pp. 4–7](../audits/literature/ConNDb/readme.md#yin).
Here the embeddings fixing \(i\) select one per complex pair.
We give the box argument directly and then use increasing lattices for the ring \(R\), which need not be an order.

First put \(\bar w=d^{-1}\sum_\sigma w_\sigma\) and \(r_\sigma=\bar w-w_\sigma\).
For each integer \(j\ge1\) take \(0\ne y_j\in O\) satisfying
\[
                        |\sigma y_j|\le C\exp(jr_\sigma)
                                   \quad\text{for all }\sigma,
\]
with fixed \(C\).
As in [C469](Yin_C_A0469_v1.md#weights-at-the-embeddings-of-a-number-field), a box with both real coordinate bounds of order \(\exp(jr_\sigma)\) at each complex coordinate has constant volume.
Choose the common scale larger than needed for the covolume and take the difference of two points equal modulo the lattice, by averaging the number of translates over a fundamental domain.
This is the bounded measurable case of [Blichfeldt's principle in Vaughan, Theorem 3.8](../audits/literature/VauND/readme.md#yin).
The indices \([O:y_j O]\) are bounded by \(C^{2d}\) since \(\sum_\sigma r_\sigma=0\).
Only finitely many sublattices have bounded index, since all contain a common positive integer multiple of \(O\) by the possible finite group orders.
Along an infinite subsequence the sublattice is the same, so the quotients of any two corresponding \(y_j\) are units of \(O\).
By (2) the weighted log sum for \(y_j\) is constant there.
But it is at most
\[
                (\log C)\sum_\sigma w_\sigma
                           -j\sum_\sigma(w_\sigma-\bar w)^2 .
\]
Thus all weights are equal, and their common value is positive.

Now use the increasing lattices
\[
                      I_m=O+\theta O+\cdots+\theta^m O,\qquad m\ge0 .
\]
They are full lattices since for fixed \(m\) they are contained in \(c^{-m}O\) and contain \(O\).
They have union \(R\) and \(I_m I_n=I_{m+n}\) using additive spans of products.
If \(\theta\) is not integral, they are strictly increasing.
Indeed equality at any step would give a full lattice stable under \(\theta\), whose integer multiplication matrix has a monic characteristic equation annihilating \(\theta\).
For each \(m\) choose a nonzero \(z_m\in I_m\) with all coordinate moduli at most a fixed constant times \(\operatorname{covol}(I_m)^{1/(2d)}\), by the same box argument.
Then \(z_m O\subseteq I_m\), and \([I_m:z_m O]\) is uniformly bounded by comparing covolumes.
The superlattices \(z_m^{-1} I_m\) of \(O\) therefore take only finitely many values, since they are contained in a common integer fraction of \(O\).

Choose \(m>n\) with equal superlattices.
Then \(x=z_m/z_n\) satisfies \(x I_n=I_m\).
Multiplying by \(I_j\) and taking the union over \(j\ge0\) gives \(xR=R\), so \(x\) is a unit.
Yet
\[
              \prod_\sigma|\sigma x|^2
                         =\operatorname{covol}(I_m)/\operatorname{covol}(I_n)<1 .
\]
This contradicts (2) for the positive equal weights.
Thus \(\theta\) is integral.
Since \(k\) was arbitrary, condition 2 follows.

### Scalar tests do not suffice

Let \(X\) be multiplication by the coordinate with probability measure half at \(1/2\) and half uniform on the circle of radius two.
A nonzero \(p\in A[z]\) of degree \(m\) has \(|p(1/2)|\ge 2^{-m}\) if that value is nonzero.
A zero there contributes nothing.
The [circle mean](Yin_C_A1519_v1.md#circular-means) of \(\log|p|\) is at least \(m\log2\) since the leading coefficient has modulus at least one.
Thus \(a=0\).
Take \(h=2z-1,\ s=z,\ u=2^l,\ v=(1-(2z)^l)/(2z-1)\) in (1).
The first term is \((\log 4)/2\) and the second is \(-l(\log2)/2\).
Consequently the two by two infimum is \(-\infty\), even with the determinant polynomial fixed.

## Current assessment

[Selected decision](#decision-reviewed-two-by-two-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:37 |
| status | open |
| reason | The equivalence, unit tests, lattice arguments and normal example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of uniform two by two lower bounds, scalar bounds with eigenvalue arithmetic and exact infima at each polynomial rank, with an example separating scalar tests. |
| argument | [Argument](#argument) | Use determinant one changes on the quotient by a polynomial image, test units at all embeddings and compare growing lattices to force integrality. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-initial) | The Smith bound, the volume identity and the multiplicities on an algebraic quotient. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-initial) | Algebraicity of all eigenvalues from the lower bound on scalar powers. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gauss's lemma for the primitive minimal polynomial. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle calculation for the example. |
| support | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Kernel test and tilted boxes, adapted here to units and possibly nonintegral generators. |

### Decision reviewed-two-by-two-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:44 |
| status | proved |
| reason | I accept the proof after checking the exact quotient cost, the two types of lattices and the sharpness example against R1527. Both conditional inputs there have been proved. I added the two standard attributions requested in the finding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of uniform two by two lower bounds, scalar bounds with eigenvalue arithmetic and exact infima at each polynomial rank, with an example separating scalar tests. |
| argument | [Argument](#argument) | Use determinant one changes on the quotient by a polynomial image, test units at all embeddings and compare growing lattices to force integrality. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | The Smith bound, the volume identity and the multiplicities on an algebraic quotient. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-reviewed-power-masses) | Algebraicity of all eigenvalues from the lower bound on scalar powers. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gauss's lemma for the primitive minimal polynomial. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle calculation for the example. |
| support | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Kernel test and tilted boxes, adapted here to units and possibly nonintegral generators. |
| support | [VauND](../audits/literature/VauND/readme.md#yin) | Blichfeldt's principle in Theorem 3.8, used in its elementary box form. |
| support | [ConNDb](../audits/literature/ConNDb/readme.md#yin) | Spanning property of logarithms of units in an order, attributed and proved here at the needed scope. |
| review | [R1527](../audits/reviews/Yin_R_A1527_v1.md#finding) | Independent inspection of the full equivalence and the example assuming C1565 and C1566, with a separate check of the standard attributions. |
