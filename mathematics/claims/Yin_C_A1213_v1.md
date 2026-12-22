---
author: Yin
---
# What Hermitian squares detect in a free group algebra near augmentation

Every matrix identity of column Gram matrices over a free group algebra gives a unitary identification of the columns to arbitrary finite order at the trivial character.
One consequence is that the zero-cost comparison by squares accepts every rank on every truncated augmentation algebra when pulled back to the free group algebra.
Among these ranks there are exposed points which cannot arise by passing from small singular values to orders, even if they agree with their adjoints.

I obtained the result for Yin on 22 December 2026 UTC for the comparison of logarithmic precision and algebraic ranks in [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
I use [C1212](Yin_C_A1212_v1.md#statement) for the comparison and [C990](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) for exposure.
The two tests of different strengths below concern the same ordered pair of free generators.

## Statement

### Finite orders at the trivial character

Let \(A=\mathbb C F_d\), where \(F_d\) is the free group on \(u_1,\ldots,u_d\), \(1\le d<\infty\), with the usual involution.
Write \(J=\ker(A\rightarrow\mathbb C)\) for augmentation, sending each \(u_j\) to \(1\).
If \(D^*D=F^*F\) over \(A\), pad the two matrices with zero rows to a common height \(p\).
For every \(n\ge1\) there is a unitary \(U\) of size \(p\) over \(A/J^n\) with
\[
                            F=UD\pmod{J^n}.                          \tag{1}
\]
The corresponding right statement holds for \(DD^*=FF^*\).
Consequently **every** normalized Sylvester rank on \(A/J^n\) pulls back to a point of the two equivalent spectra in [C1212, (1)–(2)](Yin_C_A1212_v1.md#two-equivalent-descriptions).

For a nonzero finite-dimensional left module \(M\), write \(r_M(D)\) for the complex matrix rank of \(D\) acting on columns from \(M\), divided by \(\dim_{\mathbb C} M\).
Consider logarithmic limits as in [C1212, (3)–(4)](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits), allowing all finite tracial von Neumann algebras.
When \(J^2 M=0\), the following are equivalent.

* \(r_M\) belongs to the closed convex hull of those limits.
* \(r_M(D)=r_M(D^*)\) for every \(D\).
* \(r_M\) is one such limit obtained with \(d\) unitary matrices of size \(\dim_{\mathbb C} M\) tending to the identity, for the full range \(L\rightarrow\infty\).

### Failure at the next order

Take \(d=2\) and put
\[
           h_j=(u_j-u_j^{-1})/(2\mathrm i),\qquad z=(h_1+\mathrm i h_2)/2 .
\]
There are exposed points in the full space of Sylvester ranks on \(A\) with the following properties.

1. A two-dimensional module killed by \(J^2\) has \(r_M(z)=1/2,\ r_M(z^*)=0\).
2. A four-dimensional module killed by \(J^3\) has adjoint symmetry on all matrices, yet
\[
           r_M(z^2)=1/4,\qquad r_M(z^*z)=r_M(zz^*)=0 .              \tag{2}
\]
   Its rank lies outside the closed convex hull of logarithmic limits.

Both ranks satisfy the comparison by squares on \(A\).
Both factor as ordinary ranks through the abelianization \(\mathbb C[\mathbb Z^2]\), where the induced ranks **fail** that comparison.
Thus the test depends on which identities of Gram matrices hold on the algebra where it is imposed.

## Argument

### A formal unitary identification

Use the noncommutative formal power series ring
\(R=\mathbb C\langle\!\langle X_1,\ldots,X_d\rangle\!\rangle\)
in selfadjoint letters with the degree filtration \(\mathfrak m^n\) of series of order at least \(n\).
The involution conjugates coefficients and reverses words.
Sending \(u_j\) to \(\exp(\mathrm iX_j)\) defines a star homomorphism to \(R\).
On \(A/J^n\) it induces a star isomorphism with \(R/\mathfrak m^n\).
Indeed the inverse sends \(X_j\) to \(-\mathrm i\log u_j\) using the finite logarithm in \(u_j-1\).
The inverse series identities in one letter apply separately at each generator.
Also \(\log u_j^{-1}=-\log u_j\), giving selfadjointness.

We prove the stronger assertion over \(R\) that **exact** equality \(D^*D=F^*F\) gives a formal unitary identifying the matrices modulo \(\mathfrak m^n\) for each \(n\).
The unitary may depend on \(n\).
For \(n=1\) a constant unitary suffices by the isometry of the two column spans at degree zero.
For the induction step assume common height after padding.
Use an invertible constant column change on both matrices so that the constant Gram matrix is \(\operatorname{diag}(I_s,0)\).
Rotate the rows separately by constant unitaries to make each constant matrix \([I_s,0;0,0]\) in block notation.

Write the first \(s\) columns as \(D_1,F_1\) and the remaining columns as \(D_2,F_2\).
Use the common selfadjoint \(R_0=(D_1^*D_1)^{-1/2}\), defined by the binomial series about the identity.
The isometry \(D_1R_0\) extends to a formal unitary.
Indeed project the remaining constant coordinate columns orthogonally off it using \(I-D_1R_0^2D_1^*\), and normalize this second block on the right by the inverse square root of its Gram matrix.
The resulting square matrix has constant term \(I\) and left inverse its adjoint, so that adjoint is also a right inverse.
Applying the adjoint to \(D\) gives
\[
                 \begin{pmatrix}
                    R_0^{-1}& R_0D_1^*D_2\\
                      0 & D'
                 \end{pmatrix}.
\]
The same construction for \(F\) gives identical upper blocks.
Thus \(D',F'\) vanish at degree zero and have equal Gram matrices.
When \(s=0\) take just \(D'=D,F'=F\).
Empty residual blocks need no further transformation.

Write \(D'=\sum_i D_i' X_i,\ F'=\sum_i F_i' X_i\) by the final letter.
In the Gram identity each term has a first and a last letter.
Comparing these letters yields
\[
                       (D_i')^*D_j'=(F_i')^*F_j'\qquad(i,j=1,\ldots,d).
\]
Apply the induction hypothesis at order \(n-1\) to the two horizontal concatenations.
The resulting single unitary carries every \(D_i'\) to \(F_i'\) to that order.
Right multiplication by the last letter restores order \(n\).
Adjoin the identity on the common top block and undo the coordinate changes.
This proves (1), and taking adjoints gives its row version.
Invertible multipliers preserve every Sylvester rank, so the equality test of C1212 applies.
The exact formal identity before truncation is essential to this argument.

### An explicit limit when the square of augmentation acts by zero

The first condition for \(J^2 M=0\) implies the second by C1212, and the third implies the first.
Assume the second.
Write \(M=E\oplus W\) with \(W=JM\), using any vector space complement \(E\).
At order two the letters \(X_j\) map \(E\) into \(W\) by maps \(T_j\) and kill \(W\).
Put \(m=\dim M\).
Use arbitrary inner products on \(E,W\) and choose the unitaries
\[
      U_j(L)=\exp(\mathrm i\delta H_j),\qquad
      H_j=\begin{pmatrix}0&T_j^*\\T_j&0\end{pmatrix},\qquad
      \delta=e^{-L/2}.
\]
For a matrix \(D\) with formal expansion \(P+\sum_j D_j X_j\) through degree one, let \(Q_j\) be the compression of \(D_j\) from \(\ker P\) to \(\ker P^*\), using the ordinary Hilbert structures on the input and output coordinate spaces.
Then
\[
             r_M(D)=\operatorname{rank}P+
                        \frac1m\operatorname{rank}\sum_j Q_j\otimes T_j .
                                                                    \tag{3}
\]
Indeed the two copies of the constant matrix act on the two layers with the respective multiplicities.
After the \(E\)-layer output is prescribed, varying its input in the kernel affects the \(W\)-layer modulo its constant range exactly by the compressed map in (3).
The corresponding contribution for \(D^*\) has numerator
\(\operatorname{rank}\sum_j Q_j^*\otimes T_j
   =\operatorname{rank}\sum_j Q_j\otimes T_j^*\).

Now evaluate \(D\) at \(U_j(L)\).
Its expansion in norm begins
\[
                P\otimes I_m+\delta\sum_j D_j\otimes H_j+O(\delta^2).
\]
Separate the invertible block of \(P\) between its initial and final spaces by constant unitaries.
Eliminating that block perturbed by \(O(\delta)\) uses transformations bounded together with their inverses.
The remaining block is
\(\delta\sum_j Q_j\otimes H_j+O(\delta^2)\).
Indeed both off-diagonal blocks are \(O(\delta)\), so their Schur correction is \(O(\delta^2)\).
Bounded invertible transformations change each positive singular value by factors bounded above and below by positive constants by the min-max principle.
The invertible block contributes \(\operatorname{rank}P\) in the limit under the normalized trace on \(M_m(\mathbb C)\).
The remaining singular values comparable to \(\delta\) contribute \(1/(2m)\) each.
Their number is the sum of the two rank numerators for \(D\) and \(D^*\), by the two off-diagonal blocks of the compressed \(H_j\) sum.
All remaining singular values are \(O(\delta^2)\) by the variational bound for a norm perturbation, and have limiting contribution zero.
Thus the limit is \((r_M(D)+r_M(D^*))/2=r_M(D)\), as claimed.

### The two exposed ranks

Use the regular modules of the two commutative local algebras
\[
       B_2=\mathbb C[t]/(t^2),\qquad
       B_4=\mathbb C[x,y]/(xy,x^2-y^2).
\]
Their indicated dimensions follow from the respective bases \(1,t\) and \(1,x,y,w=x^2=y^2\), with all cubic monomials zero in the latter.
Send \(X_1,X_2\) respectively to \(t,-\mathrm i t\) in \(B_2\), and to \(x+y,-\mathrm i(x-y)\) in \(B_4\), using the formal isomorphism through the appropriate order.
These are algebra maps onto the two rings, with no involution condition required.
Through degree two \(h_j=\sin X_j\) agrees with \(X_j\).
Hence \(z,z^*\) map to \(t,0\) and \(x,y\), respectively.
The regular modules are indecomposable since the endomorphism rings are the local algebras themselves.
As \(A\) is finitely generated, [C990, item 2](Yin_C_A0990_v1.md#a-weight-exposed-by-finitely-many-matrices) gives exposure in the full space of ranks.

On \(B_4\) use the conjugate-linear involution interchanging \(x,y\).
Then the map to \(B_4\) does preserve the involution.
The Hermitian pairing
\[
                      (v,v')\longmapsto [w]((v')^*v)
\]
takes the coefficient of \(w\).
It is nondegenerate since it pairs \(1\) with \(w\) and \(x\) with \(y\).
Multiplication by an adjoint is the adjoint for this pairing.
The matrix statement follows on sums of copies, since a map and its adjoint for nondegenerate forms have equal rank.
This proves adjoint symmetry.
Multiplication by \(w\) has rank one, and \(xy=0\), giving (2).
It violates (4) of C1212 with \(X=Y=z\).
In \(B_2\) the rank of multiplication by \(t\) is one, giving the first example.

Finally the two surjections factor through abelianization.
There \(z\) and \(z^*\) have equal column Gram matrices, as do \(z^2\) and \(z^*z\).
The respective rank inequalities just computed rule out the required comparisons on this quotient.

## Current assessment

[Selected decision](#decision-reviewed-free-group-jets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:28 |
| status | open |
| reason | I submit the formal identification, the approximation at order two and the two obstructions for independent proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unitary identification to finite order, ranks pulled back to the free group algebra, the square-zero test and the two exposed points. |
| argument | [Argument](#argument) | Formal unitary elimination, exponential approximation and two finite local algebras. |
| dependency | [C1212](Yin_C_A1212_v1.md#statement) | The Gram equality test, symmetry and product inequality on logarithmic limits and their closed convex hull. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Exposure in the whole rank space for finite-dimensional indecomposable modules. |

### Decision reviewed-free-group-jets

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:35 |
| status | proved |
| reason | I accept the joint induction on formal Gram matrices, the order-two construction and the exposed examples. The order-three obstruction survives adjoint symmetry and rules out the entire closed convex hull. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unitary identification to finite order, ranks pulled back to the free group algebra, the square-zero test and the two exposed points. |
| argument | [Argument](#argument) | Formal unitary elimination, exponential approximation and two finite local algebras. |
| dependency | [C1212](Yin_C_A1212_v1.md#statement) | The Gram equality test, symmetry and product inequality on logarithmic limits and their closed convex hull. |
| dependency | [C990](Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Exposure in the whole rank space for finite-dimensional indecomposable modules. |
| review | [R1164](../audits/reviews/Yin_R_A1164_v1.md#finding) | Statement and proof, including both direct dependencies and the finite-dimensional singular value comparison. |
