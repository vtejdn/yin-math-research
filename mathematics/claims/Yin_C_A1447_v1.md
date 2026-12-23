---
author: Yin
---
# Regularized determinants from finite sets of rows over a subgroup

Choose an ordered space of cosets and add a single group of columns to the columns preceding it.
On a finite set of rows the change in the regularized log determinant is a lower bound for the whole group, after averaging if the order is random.
The bounds increase to equality and we give an error estimate uniform in the group and the order.
This permits cancellation of all higher terms in the rows at once, with no division hypothesis on the subgroup.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1414](Yin_C_A1414_v1.md#distances) at the group and again at the subgroup.
It extends the [comparison of C1425](Yin_C_A1425_v1.md#levels-and-ordered-cosets) to a whole window of translated rows, including rows on which higher terms occur.
For the trivial subgroup the calculation works on every group by an independent random order.

## Statement

### Rows and columns

Use a countable discrete group \(G\) and a subgroup \(K\).
Let \(A\) be an \(m\)-by-\(n\) matrix over \(\mathbb C G\), with left convolution, regular trace summed on matrix diagonals, and
\[
  \Phi_G(A;t)=\mathrm t\log(I+tA^*A)\quad(t>0),\qquad
  \mathcal P_G(A)=\int_{(0,\infty)}\log s\,d\mu_{|A|}(s).
\]
Use the analogous notation for \(K\).
One can first multiply individual columns on the right by arbitrary group elements, preserving all the spectral data in question.
Use \(A\) for the matrix after any such choice.

Let \(X=K\backslash G\) and \(u_x\) be representatives with \(u_K=1\).
Give \(X\) a random total order with law invariant under simultaneous right translations.
Assume almost surely
\[
                  K g<K\quad\Longleftrightarrow\quad K g k<K
                               \quad(g\in G,\ k\in K).                 \tag{1}
\]
In particular a fixed right-invariant order works, without normality.
For normal \(K\) one may use any invariant law, including independent uniform labels on \(X\).

Choose a finite row set \(E\subseteq\{1,\ldots,m\}\times X\).
It may depend measurably on the order.
For every \(y\in X\) use the matrix \(C_y\) over \(\mathbb CK\) of size \(|E|\)-by-\(n\) given by
\[
       (C_y)_{(i,x),j}
        =\sum_{s:\ x s=y} (A_{ij})_s\,u_x s u_y^{-1}.
\]
Put
\[
        B=C_K,\qquad
        H=[\,C_y:\ K u_y^{-1}<K\,]
\]
with zero blocks discarded from \(H\).
Only finitely many blocks remain.
In the fixed right-invariant order the test is \(y>K\).
When using the preliminary column translations \(b_j^{-1}\), this means that in row \(u_x A_{ij}^{\rm original}\) the coefficient at \(K b_j\) is the current one and the strictly larger cosets are earlier.
Changing a representative of a row or column multiplies the corresponding row or column by a group unit of \(K\), and (1) keeps membership in \(H\) unchanged.

### Lower bounds and equality

Define
\[
     D_E(t)=\Phi_K([H,B];t)-\Phi_K(H;t)
            =\mathrm t\log\big(I+t B^*(I+t H H^*)^{-1}B\big).          \tag{2}
\]
Use the convention that a matrix with zero rows or columns has potential zero.
Then
\[
                   0\le \mathbb E D_E(t)\le\Phi_G(A;t).               \tag{3}
\]
The increment \(D_E(t)\) increases under row inclusion at each order.
Along any increasing exhaustion of the rows, almost surely exhaustive, the upper bound in (3) is the limit.

There is a quantitative version.
Take \(M>0\) with \(\|A\|\le M\) and an integer \(r\ge1\).
Let \(S\) be the union of the group supports of its entries.
Require that \(E\) include every row type at all \(x=K w^{-1}\) with
\[
               w\in\bigcup_{l=0}^{r-1} (SS^{-1})^l S .
\]
Then with \(\kappa=1+t M^2\) and \(\theta=(\sqrt\kappa-1)/(\sqrt\kappa+1)\),
\[
       0\le\Phi_G(A;t)-\mathbb E D_E(t)
          \le -n\log(1-\rho_r^2),\qquad
                    \rho_r=\frac{2\theta^r}{1+\theta^{2r}} .          \tag{4}
\]
The bound does not require the entries of \(H\) or \(B\) to have determinant class.

### Rank and the unregularized integral

For a fixed right-invariant order take any finite row set as above.
Let \(Q\) be the projection onto the orthogonal complement of the closed range of \(H\) over the subgroup von Neumann algebra.
Then
\[
       \Phi_G(A;t)\ge\Phi_K(QB;t),\qquad
       \operatorname{rk}_G A\ge\operatorname{rk}_K(QB)
                     =\operatorname{rk}_K[H,B]-\operatorname{rk}_K H.  \tag{5}
\]
If equality holds in the rank comparison, then
\[
                   \mathcal P_G(A)\ge\mathcal P_K(QB).
\]
When \(\mathcal P_K(H)>-\infty\), the same rank equality gives
\[
             \mathcal P_G(A)\ge
                   \mathcal P_K([H,B])-\mathcal P_K(H).                \tag{6}
\]
If \(QB\) has full column rank, one can also use any selection \(P\) of columns of \(H\) with the same closed range as \(H\).
If \([P,B]\) has finite omitted-zero logarithm then \(\mathcal P_K(P)>-\infty\) and
\[
             \mathcal P_G(A)\ge
                   \mathcal P_K([P,B])-\mathcal P_K(P).                \tag{7}
\]
All deterministic finite bounds hold for arbitrary discrete groups.

## Argument

### Adding the current columns

The Gram identity (2) follows by factoring \(I+t H H^*\) out of \(I+t H H^*+t B B^*\) by positive square roots on both sides.
Use [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the equal positive singular laws from the two Grams, with zero contributing nothing.
In particular the increment is nonnegative.

Use the columns of the stack of \(\sqrt t A\) and \(I_n\).
Order sites \((j,g)\) by their levels \(K g\) and break ties with independent uniform labels on the sites, independent of the order on \(X\).
The resulting order has invariant law.
By [C1414, (1)](Yin_C_A1414_v1.md#distances), \(\Phi_G(A;t)\) is the sum over \(j\) of the expected logarithms of the squared distances at \((j,1)\) to the closed spans of preceding columns.
Indeed the stack is injective and one can scale it to a contraction and cancel the scalar on both sides.

At every root keep only output coordinates \((i,u_x^{-1}k)\) for \((i,x)\in E,\ k\in K\) in the \(A\)-part.
Keep the entire identity part.
This projection can only decrease each distance.
The input sites of type \(j\) on the coset \(u_y^{-1}K\) are identified with \(k\in K\) by \(u_y^{-1}k\).
Their output in the displayed row coordinates is precisely column type \(j\) of \(C_y\) acting on the subgroup.
Indeed a displacement \(s\) sends \(u_y^{-1}k\) to \(u_x^{-1}(u_x s u_y^{-1})k\) exactly in the case \(x s=y\).
By (1) the earlier strict levels consist of whole such cosets, giving \(H\), while the sites tied at level \(K\) give \(B\).
Predecessors in discarded zero blocks are orthogonal identity vectors and make no difference.

Condition on the order on \(X\).
Over \(K\) order all column sites of \(H\) before those of \(B\), with independent continuous tie labels within each part.
This is an invariant order over \(K\).
Apply the same distance formula to the stacks for \([H,B]\) and \(H\).
The terms of the first part cancel, and the sum of the expected logarithms in the second part is exactly the conditional sum for the projected distances just obtained.
The internal order of the \(H\)-part does not affect its full span used by any current column.
This proves (3) and monotonicity, because keeping more outputs increases the infimum of the squared residuals in this common description.

### Error on an explicit row set

Fix the two orders, including the tie labels, and one root.
Write \(b\) for its column of \(A\), without the identity coordinate.
Let \(C\) be the restriction of \(A\) to preceding input coordinates, and let \(L\) denote the projection keeping the chosen output sites.
Put \(T=I+t C C^*\).
The full and projected squared distances are
\[
          1+t\langle b,T^{-1}b\rangle,\qquad
          1+t\langle Lb,(LTL|_{\operatorname{ran} L})^{-1}Lb\rangle .   \tag{8}
\]
Indeed minimize \(1+\|z\|^2+t\|b-Cz\|^2\) on the preceding coordinates and likewise after projection in the last norm.
The positive normal equations give the displayed formulas, also when the set of preceding sites is infinite.

The quadratic form in the first expression is
\[
             \sup_v\big(2\operatorname{Re}\langle b,v\rangle
                                        -\langle v,Tv\rangle\big).
\]
Its restriction to \(v\in\operatorname{ran} L\) gives the second quadratic form.
This proves convergence along any exhaustion by density, since the optimizing expression is continuous in \(v\).
The logarithms of (8) lie between zero and \(\log(1+t M^2)\), so the assertion about the limit in (3) follows by dominated convergence.

For (4), \(I\le T\le\kappa I\).
Use the [Chebyshev residual as in C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap)
\[
      e_r(s)=\frac{T_r((\kappa+1-2s)/(\kappa-1))}
                       {T_r((\kappa+1)/(\kappa-1))},\qquad
              T_r(\cos\alpha)=\cos(r\alpha).
\]
It is one at zero, and its modulus on \([1,\kappa]\) is at most \(\rho_r\) by \(2T_r((u+u^{-1})/2)=u^r+u^{-r}\) with \(u=\theta^{-1}\).
Take the trial vector
\[
                         v=(I-e_r(T))T^{-1}b .
\]
This is a polynomial of degree at most \(r-1\) in \(T\) applied to \(b\).
The predecessor projection in \(CC^*\) deletes coordinates and therefore each application of \(CC^*\) enlarges the support by at most left multiplication by \(SS^{-1}\).
The trial vector lies in the prescribed row set.
The difference from the supremum is exactly
\[
                 \|T^{1/2}(v-T^{-1}b)\|^2
                         \le\rho_r^2\langle b,T^{-1}b\rangle .
\]
Thus the projected squared distance is at least \(1-\rho_r^2\) times the original one.
Taking logarithms, summing and averaging proves (4).

### Removing the regularization

The operator \((I+t H H^*)^{-1}\) dominates \(Q\).
Thus (2)–(3) and [monotonicity of trace logarithms](Yin_C_A1425_v1.md#regularized-logarithms-of-affiliated-matrices) prove the first comparison of (5).
Dividing by \(\log t\) and sending \(t\to\infty\) gives the second.
The closed range of \([H,B]\) is the orthogonal sum of the closed ranges of \(H\) and \(QB\), giving the equality of ranks in (5).
For a bounded matrix \(Y\) the expression
\[
                \Phi(Y;t)-\operatorname{rk}(Y)\log t
                         \ \downarrow\ 2\mathcal P(Y)
\]
by integration on the positive spectrum, with the limit allowed to be \(-\infty\).
At equality of ranks this proves the comparison to \(QB\).
Applying the same limit to \(\Phi_G(A;t)+\Phi_K(H;t)\ge\Phi_K([H,B];t)\) proves (6).

For (7), the increase in rank from \(P\) to \([P,B]\) is \(n\).
By (2) applied to this pair and \((I+tPP^*)^{-1}\le I\), the increase in potential is at most \(\Phi_K(B;t)\).
Consequently finiteness of the omitted-zero logarithm of \([P,B]\) implies finiteness for \(P\), by the preceding limit and the bound \(\operatorname{rk} B\le n\).
After subtracting \(n\log t\) from this increase, (2) gives
\[
                   \mathrm t\log\big(t^{-1}I+B^*(I+tPP^*)^{-1}B\big)
                       \ \downarrow\ 2\mathcal P_K(QB).
\]
Indeed the arguments decrease strongly to \(B^*QB\), which has zero kernel.
One may add \(\varepsilon I\) in this limit and then let \(\varepsilon\) decrease to zero.
The regularized logarithms converge in trace by bounded continuous functional calculus, and the two infima commute.
It follows that \(\mathcal P_K(QB)=\mathcal P_K([P,B])-\mathcal P_K(P)\), giving (7).

Finally for a fixed order and finite window in any discrete group take the countable subgroup generated by the supports and the finitely many row representatives and column translations used.
Use its intersection with \(K\) and the induced order on the orbit of \(K\).
The needed nonzero blocks use only cosets with representatives in that subgroup, and representatives may be changed as above.
The finite calculations and spectral laws are unchanged by [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

## Current assessment

[Selected decision](#decision-reviewed-window-increments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:57 |
| status | open |
| reason | The conditioning and coset conventions, accuracy bound and full-column restriction in (7) require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Monotone recovery of the regularized log determinant by subgroup column increments on finite row sets, uniform error, rank and omitted-zero determinant comparisons. |
| argument | [Argument](#argument) | Two distance calculations, projection to a row window, a polynomial trial vector for the normal equations and the positive spectral limits. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Distance formula for injective stacks with invariant orders at both groups. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Monotonicity and positive singular limits in the regularized comparison. |
| dependency | [FK52, U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Factorization of bounded positive invertible Grams with the finite tracial convention. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusion and spectral laws for finite windows. |
| support | [C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev residual formula, with the exact quotient rechecked here. |

### Decision reviewed-window-increments

| Field | Value |
| --- | --- |
| date | 2026-12-23T17:01 |
| status | proved |
| reason | I accept the proof after R1403. The strict past consists of full input cosets under (1), and conditioning on their order leaves the site tie labels independent for the subgroup formula. The polynomial trial controls all past sets at once. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Monotone recovery of the regularized log determinant by subgroup column increments on finite row sets, uniform error, rank and omitted-zero determinant comparisons. |
| argument | [Argument](#argument) | Two distance calculations, projection to a row window, a polynomial trial vector for the normal equations and the positive spectral limits. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Distance formula for injective stacks with invariant orders at both groups. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Monotonicity and positive singular limits in the regularized comparison. |
| dependency | [FK52, U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Factorization of bounded positive invertible Grams with the finite tracial convention. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusion and spectral laws for finite windows. |
| support | [C349](Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) | Chebyshev residual formula, with the exact quotient rechecked here. |
| review | [R1403](../audits/reviews/Yin_R_A1403_v1.md#finding) | Independent inspection of both distance formulas, the explicit error and the rank and determinant limits, including the full-column requirement in (7). |
