---
author: Yin
---

# Integer weights for interpolation on punctured lines at one or several moduli

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#a-shorter-lift-using-distinct-products).
In [C607 (7)](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial), both sides of the interpolation use the same vector over a quadratic extension of a prime field.
We ask whether one can take small integer vectors on just one side while allowing arbitrary coefficients on the other, over a modulus much larger than the number of points.
For these lines a large modulus requires many such vectors.
Summing the lower bounds when the geometry varies gives the order of the number used by the quadratic extensions in [C608](Yin_C_A0608_v1.md#simultaneous-factorizations-and-their-supports).

## Statement

### A bound from ranks and integer minors

Let \(n,R\ge1\) and \(q\ge2\) be integers.
For a discrete group \(G\), take \(Y_1,\ldots,Y_n\in M_R(\mathbb CG)\) of regular rank \(R\).
We use left convolution and the trace of the range projection with the group trace summed on matrix diagonals.
For a finite list of pairs \(c_l,b_l\in\mathbb Z^n\) put
\[
 W_l=c_l b_l^{\mathsf T},\qquad
 \rho_l=\operatorname{rk}_G\Big(\sum_{k=1}^n c_{l,k}Y_k\Big),\qquad
 D=\operatorname{span}_{\mathbb Q}\{W_l\}\subseteq M_n(\mathbb Q).
\]
Suppose there are arbitrary \(\alpha_l\in(\mathbb Z/q\mathbb Z)^n\) such that
\[
              \sum_l c_{l,k}\alpha_{l,i} b_{l,j}
                   =\mathbf1_{\{i=j=k\}}\pmod q
                 \qquad(1\le i,j,k\le n).                            \tag{1}
\]
Thus all diagonal matrix units belong modulo \(q\) to the span of the \(W_l\).
We allow repetitions and zero entries, including zero divisors modulo \(q\).

Let \(B\) index any basis of \(D\) chosen from the list.
Let \(J\subseteq\{1,\ldots,n\}\) index any basis of the span of the images of the \(E_{jj}\) in \(M_n(\mathbb Q)/D\), and set \(r=|J|\).
Then
\[
 \begin{split}
 r &\ge n-\left\lfloor R^{-1}\sum_{l\in B}\rho_l\right\rfloor,\\
 q^r &\le
 \prod_{l\in B}
 \left(\|c_l\|_2^2\|b_l\|_2^2-\sum_{j\in J}c_{l,j}^2 b_{l,j}^2\right)^{1/2}
 \ \le\ \prod_{l\in B}\|c_l\|_2\|b_l\|_2 .                            \tag{2}
 \end{split}
\]
The norms are Euclidean.
The first two inequalities can both be equalities with \(r>0\) for every \(q\) in this general setting.
The bound also applies when the integer vectors are on the left, by exchanging \(i,j\) in (1).

### Punctured lines and arbitrary lists at the points

Use the points, marked lines and incidences \(I(z)\) of [C607](Yin_C_A0607_v1.md#lines-and-distinct-marks) for a prime \(p\ge10000\).
Here \(n=\lfloor p^2/16000\rfloor p^4\), \(R=\lfloor p/1000\rfloor\), and there are \(p^6\) points.
Write \(d_z=|I(z)|\).
The modulus \(q\) need have no relation to \(p\).
At each point choose a list \(b_{z,1},\ldots,b_{z,w_z}\in\mathbb Z^n\), possibly empty, and put \(w=\sum_z w_z\).
Assume
\[
                 \sum_{z:\,k\in I(z)}\ \sum_{h=1}^{w_z}
                         \alpha_{z,h} b_{z,h}^{\mathsf T}
                    = E_{kk}\pmod q\qquad(1\le k\le n) .              \tag{3}
\]
The column vectors \(\alpha_{z,h}\) are unrestricted modulo \(q\).
In particular, a right vector at \(z\) may be any linear combination of the given list modulo \(q\), since the multipliers can be put on the left.
Then
\[
       (n-\lfloor 2w/R\rfloor)\log q
           \le\sum_{z,h}\log\max\{1,\sqrt{d_z}\,\|b_{z,h}\|_2\}.         \tag{4}
\]
The same conclusion holds for a common list used at pairwise coprime moduli with product \(q\), with independent choices of all the modular vectors and multipliers.
It suffices for (3) to hold over a coefficient ring admitting an additive map to \(\mathbb Z/q\mathbb Z\) taking the unit to \(1\), with the \(b_{z,h}\) still integral.
This includes the use of an extension field for a prime modulus.

As \(p\) tends to infinity, if \(w=O(p^6)\) and all the entries of the integer lists are polynomially bounded in \(p\), then \(\log q=O(\log p)\).
Taking a bounded number of such vectors per point therefore cannot achieve \(\log q/\log p\rightarrow\infty\).

### Changing the geometry

Let \(X\) tend to infinity.
For each index \(a\) in a finite nonempty family take a geometry as above at a prime \(p_a\in(X/16,X]\), its own modulus \(q_a\ge2\), and lists satisfying (3) with \(w^{(a)}\) vectors.
Write \(q=\prod_a q_a\) and suppose all integer entries have absolute value at most \(X^C\) for one fixed \(C>0\).
Then
\[
                  \sum_a w^{(a)}
                     \gg_C \frac{X^6\log q}{\log X+X^{-1}\log q}.       \tag{5}
\]
Each index is charged for its own list, including any vectors also used at other indices.
In the range \(\log q\asymp X\) this gives a lower bound of order \(X^7/\log X\).
This order is attained by the separate prime interpolations in C607 with the prime choices of C608, counting integer vectors on one side at the interpolation step.

The count concerns the identities (3) before collecting group labels, lifting the factors and assembling the integral operator.
It does not bound the number of distinct group elements after cancellations, the number of arithmetic operations, or the norm of every possible integral lift.
The fixed-size logarithmic question on torsion-free groups in A0006 remains open.

## Argument

### Diagonal combinations over the rationals

Write \(\mathcal D\) for the diagonal subspace of \(M_n(\mathbb Q)\).
Take a basis of \(D\cap\mathcal D\), writing its matrices as \(\operatorname{diag}(a_{u,1},\ldots,a_{u,n})\) for \(1\le u\le n-r\).
There are rational \(\lambda_{u,l}\) such that
\[
           \mathbf1_{\{k=j\}}a_{u,k}
                     =\sum_{l\in B}\lambda_{u,l} c_{l,k} b_{l,j}.
\]
Multiply by \(Y_k\) and sum over \(k\).
The resulting block matrix with indices \(u,j\) has the two expressions
\[
 \begin{split}
 (a_{u,j}Y_j)_{u,j}
     &=(a_{u,j})_{u,j}\otimes I_R\ \cdot\ \bigoplus_j Y_j\\
     &=((\lambda_{u,l})_{u,l}\otimes I_R)
        \Big(\bigoplus_{l\in B}\sum_k c_{l,k}Y_k\Big)
                       ((b_{l,j})_{l,j}\otimes I_R).
 \end{split}                                                          \tag{6}
\]
In the first expression the diagonal operator has dense range and the scalar matrix has full row rank, so the regular rank is \((n-r)R\).
In the second expression the regular rank is at most \(\sum_{l\in B}\rho_l\).
Indeed the range before the final left multiplication lies in the closed range space of the middle operator, and polar decomposition on that space bounds the dimension of its image by the dimension of the space.
This proves the first inequality of (2), also when \(n=r\).

### Divisibility of a minor

View the matrices \(W_l\) as columns on the coordinate pairs \((k,j)\).
The columns indexed by \(B\), followed by \(E_{ii}\) for \(i\in J\), are independent over \(\mathbb Q\).
Choose rows on which their square minor is nonzero.
By (1) we may subtract from each \(E_{ii}\) a combination of **all** the \(W_l\) with integer coefficients, leaving a column divisible by \(q\).
This does not change the minor because each subtracted column belongs over \(\mathbb Q\) to the span of the first \(|B|\) columns, even after restriction to the chosen rows.
Consequently \(q^r\) divides the minor.

In the original minor each appended unit column must have its unique nonzero coordinate among the chosen rows.
Expansion in these columns leaves a minor of the \(W_l\) on rows avoiding \((j,j)\) for \(j\in J\).
Its absolute value is bounded by the product of the lengths of its columns by orthogonalizing them.
Each length is at most the length after just the indicated diagonal coordinates are removed.
This proves (2), without requiring the chosen basis to span the reductions of all the \(W_l\) over the residue ring.

For equality take the trivial group, \(n=2,\ R=1,\ Y_1=q,\ Y_2=-1\).
With \(e_i\) the coordinate columns take
\[
                   c_1=e_1+q e_2,\qquad c_2=e_2,\qquad
                          b_i=\alpha_i=e_i\quad(i=1,2).
\]
Then \(\rho_1=0,\ \rho_2=1\), and (1) holds since \(W_i\equiv E_{ii}\).
We have \(B=\{1,2\}\), \(J=\{1\}\) and \(r=1\).
After removing coordinate \((1,1)\) the two lengths are \(q,1\).
This equality example uses general integer vectors \(c_l\).

### Full regular rank of the individual line matrices

For the application of (2), take the [group and matrices \(Y_i=(g_{iuv})_{0\le u,v<R}\) in C607](Yin_C_A0607_v1.md#the-euclidean-triangle-complex).
For each label \(i\), multiply row \(u\) by \(g_{iu0}^{-1}\) on the left and column \(v\) by \(g_{i0v}^{-1}g_{i00}\) on the right.
All entries in row zero and column zero are \(1\), and the other entries are the free generators \(e_{iuv}\) of [C607 (5)](Yin_C_A0607_v1.md#the-euclidean-triangle-complex).
Subtract row zero from every other row, and then column zero from every other column.
These invertible operations leave the direct sum of \(1\) and \(Z=(e_{iuv}-1)_{1\le u,v<R}\).

It suffices to prove injectivity of \(Z\) on the free subgroup generated by these entries \(e_{iuv}\), by the decomposition over right cosets.
For \(z\) on the unit circle the character sending \(e_{iuu}\) to \(z\) and every off-diagonal generator to \(1\) exists by freeness.
Conjugation by the unitary multiplying each group basis vector by the value of this character twists the left translations by that character.
It fixes the basis vector at the identity, so the twisted matrix has the same kernel dimension as \(Z\).
Multiplying the twisted matrix on the left by \(\operatorname{diag}(e_{iuu}^{-1})_u\) gives \(zI+C_0\) with \(C_0\) independent of \(z\).

For any finite set of distinct \(z\), the map adding vectors in the respective kernels of \(zI+C_0\) is injective.
In a vanishing sum, applying the product of \(wI+C_0\) over all the other parameters \(w\ne z\) leaves just the \(z\)-summand multiplied by \(\prod_{w\ne z}(w-z)\).
By polar decomposition the sum of their dimensions is at most \(R-1\).
Their equal dimension must be zero since the finite set can have arbitrary size.
Faithfulness gives injectivity, and the square matrix \(Y_i\) therefore has full regular rank.

### From the line matrices to the two counts

For each \(l=(z,h)\) take \(c_l\) to be the indicator of \(I(z)\).
The [two rectangle identities of C607 (6)](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) give
\(\operatorname{rk}_G(\sum_{k\in I(z)}Y_k)\le2\).
They apply over the integers because every pair of leg labels occurs exactly once in the triangle relations for each fixed pair of tips.
Now (1) is (3), and (4) follows from (2) using \(|B|\le w\) and \(\|c_l\|_2=\sqrt{d_z}\).
Independent solutions at coprime moduli give a solution modulo the product by combining the left coordinates one by one.
In the coefficient ring extension, apply the specified additive map entrywise after absorbing any right multipliers into the left coefficients.
Additivity commutes with multiplication by the integer entries of the lists and sends each diagonal unit to itself.

For the specified geometry \(n\asymp p^6,\ R\asymp p,\ d_z\le p^2\).
Under the polynomial bound all summands in (4) are \(O(\log p)\).
For \(w=O(p^6)\) the coefficient of \(\log q\) on the left is at least \(n/2\) for large \(p\), giving the asserted upper bound.
For varying geometries (4) instead gives, for each index and sufficiently large \(X\),
\[
             X^6\log q_a
                    \ll_C w^{(a)}\big(\log X+X^{-1}\log q_a\big).
\]
Sum and use \(\log q_a\le\log q\) to get (5).

For the matching order use the [prime choices in C608](Yin_C_A0608_v1.md#primes-and-the-two-targets), with \(X\) running over large powers of two.
There are \(\asymp X/\log X\) chosen primes in \((X/16,X]\), and we take \(q_a=p_a\).
At such a prime \(p\) the [line sum preceding C607 (7)](Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) gives
\[
                         -\sum_{z:\,k\in I(z)}
                               f(z)f(z)^{\mathsf T}=E_{kk}
                   \quad\text{over }\mathbb F_{p^2}.
\]
In a basis \(1,\omega\) over \(\mathbb F_p\), write \(f(z)=b_{z,1}+\omega b_{z,2}\) with integer representatives in \([0,p-1]\) for both vectors.
Taking the coordinate of \(1\) in the displayed identity gives (3) with left vectors the coordinates of \(1\) in \(-f(z)\) and \(-\omega f(z)\).
This uses two vectors per point, or \(2p^6\) at this prime, and the total is \(\asymp X^7/\log X\).
The same argument after transposing the identity allows the short lists on the other side.

## Current assessment

[Selected decision](#decision-reviewed-integer-vector-counts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:43 |
| status | open |
| reason | The rank, divisibility and sharpness arguments and the order of the interpolation count await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), arbitrary coefficient lists and extensions, both sides of the interpolation and the two sharpness assertions. |
| argument | [Argument](#argument) | Whole argument including (6), the minor on the complementary coordinates, free-generator twists and the changing geometries. |
| dependency | [C607](Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) | The actual marks, rectangle products, free generators (5) and quadratic field line sums used for the two counts. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Prime choices for the matching order in (5), without using the later integral lifts. |
| support | [C584](Yin_C_A0584_v1.md#the-row-norms-and-modular-relations) | The independent-row and divisible-minor argument there motivates the ordinary integer minor estimate here. |

### Decision reviewed-integer-vector-counts

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:54 |
| status | proved |
| reason | The free-generator twist gives the full rank needed at every marked line. The complementary minor supplies all powers of the composite modulus, and adding the inequalities proves the sharp order when the geometry varies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), arbitrary coefficient lists and extensions, both sides of the interpolation and the two sharpness assertions. |
| argument | [Argument](#argument) | Whole argument including (6), the minor on the complementary coordinates, free-generator twists and the changing geometries. |
| dependency | [C607](Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) | The actual marks, rectangle products, free generators (5) and quadratic field line sums used for the two counts. |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Prime choices for the matching order in (5), without using the later integral lifts. |
| support | [C584](Yin_C_A0584_v1.md#the-row-norms-and-modular-relations) | The independent-row and divisible-minor argument there motivates the ordinary integer minor estimate here. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=39) | Author draft, pp. 33–34, Proposition 2.2.4 and the preceding support conventions for polar decomposition. |
| support | [Mec19](../literature/pdf/Mec19.pdf#page=58) | Hadamard's column bound immediately before Theorem 6.14, for the estimate on the complementary minor. |
| review | [Independent finding R563](../audits/reviews/Yin_R_A0563_v1.md#finding) | Full proof of (1)–(6), the two sides, coefficient extensions, both equalities and the attained order of the list count. |
