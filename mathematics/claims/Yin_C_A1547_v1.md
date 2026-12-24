---
author: Yin
---
# Large logarithmic loss when two successive binomials nearly agree

An exponentially small change of the second binomial in an ordered quadratic matrix can change a strictly positive logarithm per coordinate to an unbounded negative one.
The end coefficients are sparse integral matrices with cube zero.
The two changing scalar weights are real algebraic numbers.
The result gives an obstruction to controlling the logarithm by continuity from equal binomials, with increasing matrix size.

I obtained the construction on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1544](Yin_C_A1544_v1.md#statement) with a varying fractional linear function and an additional integer matrix.

## Statement

Fix \(X=x+2y\).
There are a fixed finitely presented torsion-free group \(\Gamma=\langle x,y\rangle\) with the marked epimorphism to \(\mathbb Z^2\) of C1544, a number \(\gamma>0\), and a sequence of sizes \(n\to\infty\) with the following properties.
At each size there are integral \(n\)-square matrices \(A,B\) with \(A^3=B^3=0\) and uniformly bounded row and column sums of absolute values, and real algebraic \(\alpha>1,\ \beta>2\).
Put
\[
  Y=\alpha x+\beta y,\qquad
  L_0=A+I_n X+B X^2,\qquad L_1=A+I_n X+B Y X .
\]
Both matrices are boundedly invertible in the regular representation, their operator norms are uniformly bounded, and
\[
 \begin{split}
   |\alpha-1|+|\beta-2|+\|L_1-L_0\| &\le \exp(-n^\gamma),\\
   n^{-1}\ell(L_0)&=\tfrac76\log2,\qquad
   n^{-1}\ell(L_1)\le -n^\gamma .                                    \tag{1}
 \end{split}
\]
Here \(\ell\) uses the regular trace summed on matrix diagonals.
No uniform bound on the inverses is asserted.
In (1) the group matrix \(L_0\) is integral, while integrality of the perturbed \(L_1\) is not part of the conclusion.

## Argument

### Fixed groups and input matrices

Put \(\eta=10^{-10}\).
Use [C1222 (3) and (4)](Yin_C_A1222_v1.md#statement) for the function \(\mathbf 1_{(0,1)}\) at scale \(P\), giving sparse boundedly invertible integral matrices \(W\) of size \(M\) on one fixed finitely presented torsion-free group with a fixed generating list.
We have \(M=P^{O(1)}\) and
\[
                        \ell(W)\le -c M P^\eta
\]
for a fixed \(c>0\) and all sufficiently large \(P\), by the bound \(M/D=O(P^{1-\eta})\) for the trace unit \(D\) there.
Use [C560](Yin_C_A0560_v1.md#statement) at multiplier two to obtain an integral matrix \(T\) on the product \(H\) with the fixed lifted triangle group.
Then \(T\) is boundedly invertible, has identity augmentation and
\[
                        \ell(T)\le -c' M P^\eta                       \tag{2}
\]
for some \(c'>0\), since the cost \(O(M\log(2M))\) is smaller in order.
The [formula in C560](Yin_C_A0560_v1.md#the-reducing-summands) makes only boundedly many products and sums with a fixed auxiliary matrix.
Thus \(T\) has bounded row and column sums of absolute coefficients and uses one finite list of group elements, since these properties hold for \(W\).
Include those elements in a fixed generating list of \(H\).

Apply the [group construction of C1544](Yin_C_A1544_v1.md#two-conjugate-elements) once to this \(H\), obtaining the same \(\Gamma,x,y\) for all sizes.
Use signed occurrences of length one before this embedding, as in C1544 (3).
There are \(O(M)\) occurrences with bounded counts at any row and column.
The balanced words in \(\delta=yx^{-1}\) and \(\zeta=x^{-1}y\) supplied by that embedding have uniformly bounded length.
Retain the same letter slots and padding rule as in [C1544](Yin_C_A1544_v1.md#a-monic-affine-matrix), so the count \(m\) of slots of each type is even, at least two, and \(O(M)\).

### An integer parameter with one small eigenvalue

Set \(r=\lfloor P^{\eta/2}\rfloor\) and let \(J_r\) send each coordinate vector to the next one and the last to zero.
Use the real symmetric integer matrix
\[
                        R=(I-2J_r)^*(I-2J_r).
\]
Its determinant is one, its norm is at most nine and its row and column sums of absolute values are at most nine.
Its least eigenvalue \(u\) satisfies \(0<u\le4^{1-r}\), by applying \(I-2J_r\) to \((1,2,\ldots,2^{r-1})^{\mathsf T}\).
All other eigenvalues lie in \([1,9]\).
Indeed on the hyperplane with last coordinate zero the shift is isometric, so \(I-2J_r\) has norm at least one on every unit vector there.
That hyperplane would meet a spectral subspace below one of dimension at least two.
In particular \(u\) is simple for large \(r\).

For each real parameter \(\lambda\), in the word construction of C1544 use the two scalar coefficients
\[
                        a_\lambda=1-\lambda,\qquad
                        b_\lambda=1-2\lambda
\]
where the original construction used \(1,2\), respectively.
A positive letter now uses the factor
\((1-a_\lambda p)(1-b_\lambda p)^{-1}\), a negative letter its inverse.
As there, the variable \(p\) is \(s\) for \(\zeta\) and \(t\) for \(\delta\).
Each padding pair uses one of each denominator.
Form the matrices \(C_\lambda,F_\lambda\) of the monic affine system \(I_{2m}+C_\lambda s+F_\lambda t\) and the two three-block coefficients \(A_\lambda,B_\lambda\) of C1544 from these data.
These constructions use only the coefficients and differences in the triangular equations, without inverting them to form the matrices.
Consequently \(A_\lambda,B_\lambda\) have entries affine over the integers in \(\lambda\), with uniform bounds on row and column sums separately for the constant and linear parts.
Indeed each slot contributes at most one difference to the output, the copying map has bounded column sums and each word has bounded length.
Both cubes vanish by the three-block shape.

Substitute \(R\) for the parameter in each entry, with scalars repeated on \(I_r\), obtaining \(A,B\) of size \(n=6mr\).
They have the stated integrality and sparsity.
Orthogonally diagonalizing \(R\) gives the direct sums of \(A_\lambda,B_\lambda\) over its eigenvalues with multiplicity, so both cubes still vanish.
For any second binomial \(V\) the corresponding quadratic operator splits into the same components
\[
                         L_\lambda(V)=A_\lambda+I_{6m}X+B_\lambda V X .
\]
Right multiplication by \(X^{-1}\) and the last block elimination of C1544 reduce this to the monic system at \(s=X^{-1}V,\ t=V X^{-1}\), with two identity blocks.
Thus the logarithm of \(L_\lambda(V)\) is that of the monic system plus \(6m\log2\), by the [circle calculation](Yin_C_A1544_v1.md#two-bounded-fractions) and [multiplicativity](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

### At coincident binomials

For \(V=X\) both \(s,t\) are the identity.
On each component the two denominators become \(\lambda,2\lambda\), nonzero.
Every word has value one since it is balanced, so the Schur complement at the triangular word system is the identity by (3) of C1544.
All components are invertible, and with the padding the determinant of the monic system is \((2\lambda^2)^m\).
In fact the two letters together have \(m\) positive and \(m\) negative slots after padding.
Since the product of the eigenvalues of \(R\) is one,
\[
                 \ell(L_0)=6mr\log2+mr\log2=\tfrac76 n\log2 .
\]
For \(1\le\lambda\le9\), these components have inverses bounded uniformly in every parameter.
The triangular word matrices have bounded block length with entries uniformly bounded and pivots at least one.
Their inverses are uniformly bounded by triangular substitution, and the same holds for the inverses of the padding blocks.
The copying and output maps have bounded operator norms by the row and column estimates, as does each shear in the two Schur eliminations.
Together with the identity Schur complement this bounds the inverse of the monic system.
The final three-block elimination uses only bounded entries with bounded row and column sums and \(X^{\pm1}\), giving the claimed uniformity.

### At the perturbed binomial

Set
\[
            \alpha=(1-u)^{-1},\qquad \beta=2(1-2u)^{-1}.
\]
These are real algebraic with the indicated strict inequalities for all large \(P\).
The change in the weights, and hence the operator norm of the change in each component and the whole matrix, is \(O(u)\).
The uniform inverse bound just proved shows that all components with \(\lambda\ne u\) stay boundedly invertible by the geometric series.
Their full logarithms are bounded above by a constant times their sizes since their norms are uniformly bounded.

At \(\lambda=u\) the variables \(s,t\) are the values at \(\zeta,\delta\), respectively, of
\[
                         p(z)=\frac{\alpha+\beta z}{1+2z}.
\]
Direct computation gives
\[
       1-a_u p(z)=\frac{-2u z}{(1-2u)(1+2z)},\qquad
       1-b_u p(z)=\frac{u}{(1-u)(1+2z)} .
\]
The ratio is a nonzero scalar times \(z\).
The scalar cancels in each balanced word, including its inverse letters.
Both pivots are boundedly invertible at these infinite order unitaries for every fixed \(u>0\) in the indicated range, and both norms are at most one for sufficiently small \(u\).
Thus the Schur complement is precisely \(T\), and every pivot and padding logarithm is nonpositive.
The same eliminations as in C1544 prove bounded invertibility at this last component as well as
\[
                     \ell(L_u(Y))\le\ell(T)+6m\log2 .
\]

By (2) and the upper bounds on all other components,
\[
              \ell(L_1)\le -c'MP^\eta+O(n),\qquad
              n=O(MP^{\eta/2}).
\]
Thus \(\ell(L_1)/n\le-c''P^{\eta/2}\) for some \(c''>0\) eventually.
Also \(n\ge12r\) tends to infinity and \(n\le P^C\) for some fixed \(C>0\).
Choose \(0<\gamma<\eta/(2C)\).
The logarithmic bound and the perturbation bound \(O(4^{1-r})\) now imply (1).

## Current assessment

[Selected decision](#decision-reviewed-close-binomials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:17 |
| status | open |
| reason | The two parameter choices, the exceptional component and the uniform estimates on the other components await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exponentially small algebraic weight perturbation on a fixed pair with both inverses bounded at each size and unbounded negative logarithms per coordinate after perturbation. |
| argument | [Argument](#argument) | Realize a single small parameter as a simple eigenvalue of an integer matrix, keep all other components uniformly invertible, and recover the original negative logarithm on that one component. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Additivity of the full logarithm, triangular reductions and the shear rule. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The fixed augmentation construction at multiplier two and its logarithmic cost. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible inputs with large negative logarithms on a fixed finitely presented torsion-free group. |
| dependency | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | The group embedding, balanced words, slot equations, padding, two eliminations and three-block form. |

### Decision reviewed-close-binomials

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:20 |
| status | proved |
| reason | I accept the perturbation example after checking the two denominators, the uniform inverse estimates off the small eigenvalue, the exact logarithm at coincidence and both uses of the same exponent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exponentially small algebraic weight perturbation on a fixed pair with both inverses bounded at each size and unbounded negative logarithms per coordinate after perturbation. |
| argument | [Argument](#argument) | Realize a single small parameter as a simple eigenvalue of an integer matrix, keep all other components uniformly invertible, and recover the original negative logarithm on that one component. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Additivity of the full logarithm, triangular reductions and the shear rule. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The fixed augmentation construction at multiplier two and its logarithmic cost. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse boundedly invertible inputs with large negative logarithms on a fixed finitely presented torsion-free group. |
| dependency | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | The group embedding, balanced words, slot equations, padding, two eliminations and three-block form. |
| review | [R1506](../audits/reviews/Yin_R_A1506_v1.md#finding) | Independent inspection of both parameter choices and the full comparison including all quantitative bounds. |
