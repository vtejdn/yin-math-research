---
author: Yin
---

# A size-independent bound from the paths with excess outputs

For a product of two signed path matrices count only the outputs beyond two on each path with excess outputs in the second matrix.
At a fixed value of this count, a lower bound for matrices of bounded size gives a common lower bound for the product **regardless of its size**.
At count one we compute the exact infimum using scalar trinomials.
The possible kernel of a trinomial contributes its dimension times \(\log 2\).

I obtained these estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
For other occurrences of the same trinomials compare [C1771 (1)–(4)](Yin_C_A1771_v1.md#statement).
Here the correction is fixed even for arbitrarily large matrices.

## Statement

Let \(G\) be torsion-free.
Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, \(\nu\) for kernel dimension, \(\operatorname{rk}\) for the trace of the closed image projection, \(b_T(u)=\mathrm t\mathbf1_{(0,u]}(|T|)\) and \(\mathcal P\) for the logarithmic integral over positive singular values only.
A projection is called rational if its entries belong to the actual division closure \(D_G\) of \(\mathbb CG\) in the affiliated algebra.

Use finite rectangular matrices \(N_1,N_2\) of signed group elements and zeros with product \(T=N_1N_2\) of input width \(n\).
For each factor separately take the finite graph on its row and column coordinates with one edge for each listed term.
Require components to be paths or isolated vertices.
On the second factor list the paths with \(s_j\ge3\) rows and \(s_j-1\) columns, and write
\[
           h=\#\{j\},\qquad q=\sum_{j=1}^h(s_j-2),\qquad w=n+h .
\]
In particular \(h\le q\), \(\sum_j s_j\le3q\).
The adjoint gives the corresponding result counting excess inputs in the first factor.

There is an \(h\)-by-\(a\) matrix \(Z\) of at most \(3q\) signed terms in total, with \(a\le3q\), over the same group, such that
\[
\begin{split}
   &\nu(T)-\nu(Z)\in\mathbb Z_{\ge0},\qquad
       \pi_{\ker T}\text{ rational}\ \Longleftrightarrow\
                         \pi_{\ker Z}\text{ rational},\\
   &\boxed{\quad\mathcal P(T)\ge\mathcal P(Z)
                            -(\nu(Z)+\nu(Z^*))\log2 .\quad}        \tag{1}
\end{split}
\]
Zero widths and heights are allowed, with zero logarithm for zero matrices.
We also have
\[
\begin{split}
       b_Z(t)&\le b_T(6t) &&(0<t<1/6),\\
       b_T(u^4/12)&\le b_Z(u)+10wu &&(0<u<1),\\
       b_T(t)&\le 8w\sqrt t+\operatorname{rk}Z &&(t>0).              \tag{2}
\end{split}
\]
In particular logarithmic finiteness is equivalent for \(T,Z\).
The rank and projection assertions hold also for arbitrary nonzero complex multiples of group labels, allowing such terms in \(Z\).

### The first positive count

For \(q\le1\) there is a stronger alternative.
Either \(T\) has integral rank, rational kernel projection and nonnegative logarithm, or for a signed trinomial \(B=a_1+a_2+a_3\) over \(G\), \(a_i\in\{\pm g:g\in G\}\), one has
\[
    \nu(T)-\nu(B)\in\mathbb Z_{\ge0},\qquad
    \pi_{\ker T}\text{ rational}\ \Longleftrightarrow\
                         \pi_{\ker B}\text{ rational},\qquad
    \mathcal P(T)\ge\mathcal P(B)+\nu(B)\log2.                       \tag{3}
\]
Conversely each trinomial occurs with equality of nullities and logarithms in (3) at \(q=1\).
Thus the infimum over these products with \(q\le1\) is
\[
             \min\big\{0,\inf_B(\mathcal P(B)+\nu(B)\log2)\big\}.    \tag{4}
\]
Their ranks are all integral exactly when every such trinomial is injective.
Their kernel projections are all rational exactly when the kernel projections of the trinomials are rational.
These comparisons work group by group or over any nonempty family of torsion-free groups.

For any such family the complexity-controlled lower bound of A0006 is equivalent to the existence, **for every fixed \(q\)**, of a common finite lower bound on \(\mathcal P(T)\), with no other budget on the factors.
The individual finiteness question is equivalent to finiteness on all such products.
The unrestricted questions about torsion-free groups remain open.

## Argument

### Adding one input to each listed path

For \(q=0\) the reduction below uses the [completion of C2153](Yin_C_A2153_v1.md#completing-the-right-factor).
For general \(q\) first remove the labels on the listed paths of \(N_2\) by unitary row and column changes, absorbing the row changes into \(N_1\).
Use the successive differences
\[
       (x_1,\ x_2-x_1,\ldots,x_{s-1}-x_{s-2},\ -x_{s-1})^{\mathsf T}
\]
on a path with \(s\) rows.
This normalization is possible by propagation along a tree.
Put \(+y\) in the last output using a fresh input \(y\).
The inverse now reads that input by summing the \(s\) outputs.
For the other components use C2153.
In detail, move the two-row single columns into the first factor by multiplication, omit isolated outputs, and on paths with an extra input append a row extracting one endpoint, also for isolated inputs.
Extend the first factor by zero columns at appended rows.
The resulting square second matrix \(L\) of order \(w\) is triangular with unitary diagonal up to independent permutations.
Let \(D\) denote the new first factor and \(E\) the coordinate map extracting the \(h\) new inputs.
Then
\[
       D L=[T,V],\qquad F=E L^{-1},\qquad
       H=\binom D F,\qquad
       Y_r=\binom D{rF}L=\begin{pmatrix}T&V\\0&rI_h\end{pmatrix}
                                  \quad(r>0).                       \tag{5}
\]
Here and below we display original and new inputs together in their indicated order, even when triangular order differs.
The \(h\) columns of \(V\) are columns of the normalized \(N_1\), so \(\|V\|\le2\) by the two degree bounds.
The rows of \(F\) have disjoint supports of sizes \(s_j\), with entries one.
The matrices \(D,L\) each have at most two signed terms per row.
Also \(\|L\|\le2\) by its column bound.

By [C2153](Yin_C_A2153_v1.md#propagated-columns), the kernel of \(D\) is parametrized by \(W\) with \(l\) disjoint columns of signed translates.
Torsion-freeness makes every retained root projection the identity.
Use
\[
           S=W^*W=\operatorname{diag}(m_i),\quad J=W S^{-1/2},
             \qquad Z_0=FW,\quad M=\ker Z_0 .
\]
Keep in \(Z\) just the \(a\) columns contributing at least one listed term of \(Z_0\), before possible cancellation.
Each of the \(\sum s_j\) sites contributes at most one term.
In particular \(\nu(Z_0)=l-a+\nu(Z)\) and the two matrices have identical positive laws.
From (5)
\[
      \ker H=WM,\qquad
      \ker T\oplus0=\ker Y_r=L^{-1}WM,\qquad
      \operatorname{rk}T=\operatorname{rk}D+\operatorname{rk}Z-h.     \tag{6}
\]
Here \(L^{-1}W\) is split injective by \(S^{-1}W^*L\).
In both directions the images of the indicated subspaces have rational projections whenever the starting ones do, by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Indeed for a map \(A\) injective on the range of a projection \(p\) one uses \(A p(pA^*A p+I-p)^{-1}p A^*\).
This proves the first line of (1).
For complex labels use the same diagonal changes with nonzero complex factors, using invertible operations instead of unitaries.
The propagation has nonzero monomials, and each normalization, completion or transport in this argument still works for ranks and rationality.
One may work first over the countable subgroup generated by the labels, and transfer operations by the copies on right cosets.
In the reverse rationality implication apply the displayed operations in the actual ambient algebra.

### The two determinant comparisons

For a map \(A\) bounded above and below on a subspace \(K\) of projection \(p\) write
\[
                  v_K(A)=\tfrac12\mathrm t\log(p A^*A p+I-p).
\]
Volumes add under composition, using \(A K\) for the next domain.
This follows by polar identification and ordinary multiplicativity on the filled Gram as in [C2149 (4)](Yin_C_A2149_v1.md#restricting-the-triangular-factors).
We use the right multiplication formula there in the form
\[
        \mathcal P(X R)=\mathcal P(X)+\mathcal P(R)
                                      +v_{\ker X}(R^{-1})            \tag{7}
\]
for a bounded invertible square \(R\).
These formulas use [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

For any extra rows \(B'\) one has
\[
             \mathcal P\binom D{B'}\ge
                          \mathcal P(D)+\mathcal P(B'J).             \tag{8}
\]
Indeed on the kernel complement use first \((\ker D)^\perp\), then \(J\big((\ker(B'J))^\perp\big)\).
Project the two outputs onto the closures of the ranges of \(D\) and \(B'J\), respectively.
The map is then block lower triangular with both diagonal maps injective and of dense image between their respective supports.
Its Gram is dominated by the original Gram on the kernel complement.
Identify each target with the corresponding domain by the diagonal polar isometry.
For the resulting positive diagonal blocks add \(\epsilon I\) to each, leaving the other block unchanged.
The logarithm of the triangular matrix with these new diagonals is the sum of their logarithms by bounded triangular elimination.
Passing down to zero gives (8) since the full logarithm is upper semicontinuous in norm, being the infimum of the continuous regularizations using \(\log(|X|+\delta I)\), and the limiting triangular map is injective.

Apply (7) to \(Y_r\) and (8) to the stack in (5).
The term from \(rFJ=rZ_0 S^{-1/2}\) equals
\[
        \mathcal P(Z)+(\operatorname{rk}Z)\log r
                       -\tfrac12\mathrm t\log S+v_M(S^{1/2})
\]
by (7).
We have \(\mathcal P(D)\ge\tfrac12\mathrm t\log S\) by [C2153 (3)](Yin_C_A2153_v1.md#the-cost-of-the-kernel-coordinates), and \(\mathcal P(L)=0\).
Adding \(v_{WM}(L^{-1})\) to \(v_M(S^{1/2})\) gives \(v_M(L^{-1}W)\) since \(J\) is isometric.
Consequently
\[
          \mathcal P(Y_r)\ge\mathcal P(Z)+(\operatorname{rk} Z)\log r
                                           +v_M(L^{-1}W).           \tag{9}
\]

On the other hand put \(P=\pi_{\ker T^*}\).
The kernel of \(Y_r\) is \(\ker T\oplus0\), and
\[
       \mathcal P(Y_r)=\mathcal P(T)
                 +\tfrac12\mathrm t\log(r^2 I_h+V^* P V).            \tag{10}
\]
To see this apply the left multiplier formula of C2149 (4) to \(\operatorname{diag}(T,I_h)\) with multiplier \(\left(\begin{smallmatrix}I&V\\0&rI_h\end{smallmatrix}\right)\).
On the range closure of \(T\) and the new coordinates its Gram has first diagonal identity and Schur complement \(r^2 I_h+V^* P V\).
Also \(\operatorname{rk}(PV)=\operatorname{rk}D-\operatorname{rk}T=\nu(Z^*)\) by (5)–(6), since the combined range closure is the orthogonal sum of the range closures of \(T\) and \(PV\).
For any positive bound \(b\ge\|PV\|\), the last term of (10) is therefore at most
\[
          (\operatorname{rk}Z)\log r+\tfrac12\nu(Z^*)\log(r^2+b^2).
\]
Using this upper bound in (9) and letting \(r\downarrow0\) gives
\[
        \mathcal P(T)\ge\mathcal P(Z)
                     +v_M(L^{-1}W)-\nu(Z^*)\log b.                  \tag{11}
\]
No subtraction of infinite logarithms is needed.

On the \(l-a\) unused columns the volume of \(L^{-1}W\) is nonnegative by the first-row pivots of [C2153 (4)](Yin_C_A2153_v1.md#pivot-rows-inside-the-kernel).
After eliminating these columns, the remaining Gram on \(\ker Z\) measures distances to the image of the unused columns.
The distance from \(L^{-1}W x\) to that image is at least \(\|x\|/2\) for \(x\) on the used coordinates, since \(W^*W\ge I\) and \(\|L\|\le2\).
Taking the Schur complement on the filled Gram gives \(v_M(L^{-1}W)\ge-\nu(Z)\log2\).
With \(b=2\) this proves (1).

### The spectral estimates

We compare high spectral subspaces by dimension.
A subspace on which a map strictly increases every nonzero norm by a factor greater than \(t\) has dimension at most the high spectral count above \(t\), by intersection with the complementary spectral projection.
For small positive counts we work on the kernel complement or subtract the known common rank from the high comparison.
In particular a multiplier of norm \(C\) preserving the rank gives \(b_X(t)\le b_{A X}(Ct)\) if it acts on the left, and the same for right multiplication by taking adjoints.
A zero norm multiplier is irrelevant below.

The restriction of \(H\) to \(\ker D\) is \(FJ\) in isometric coordinates and contains the full kernel.
Thus \(b_{FJ}(t)\le b_H(t)\) by mapping the positive low subspace into the kernel complement of \(H\).
Since \(S^{-1/2}\) contracts without rank change,
\[
              b_Z(t)\le b_{FJ}(t)\le b_H(t)
                    \le b_{Y_1}(2t)\le b_{T\oplus I_h}(6t).
\]
Here (5) uses \(\|L\|\le2\) and a left shear and its inverse of norms at most three.
This gives the first inequality of (2).

The inverse image under \(S^{-1/2}\) of the high subspace of \(Z_0\) above \(u\) has dimension \(\operatorname{rk}Z-b_Z(u)\).
Discard coordinates \(m_i>1/u\) by intersection, losing at most \(wu\) since \(\sum m_i\le w\).
On the remaining subspace \(FJ\) has lower bound strictly above \(u^{3/2}\) on nonzero vectors.
This proves \(b_{FJ}(u^{3/2})\le b_Z(u)+wu\).

Take \(x=x_1+Jx_2\), with \(x_1\) in the high subspace of \(D\) above \(u\) and \(x_2\) in that of \(FJ\) above \(u^{3/2}\).
Require also \(\|F x_1\|\le u^{-1/2}\|x_1\|\) by intersecting with the corresponding spectral subspace.
The last cost is at most \(wu\) since \(\mathrm t(F^* F)=\sum s_j\le w\).
By [C1881 (1)](Yin_C_A1881_v1.md#statement), \(b_D(u)\le4wu\).
Thus the dimension retained is at least \(\operatorname{rk} H-b_Z(u)-6wu\), using \(\operatorname{rk} H=\operatorname{rk}D+\operatorname{rk}Z\).
Now
\[
  \|x_1\|\le u^{-1}\|H x\|,\qquad
  \|x_2\|\le u^{-3/2}(1+u^{-3/2})\|H x\|.
\]
Their sum is at most \(3u^{-3}\|H x\|\), proving \(b_H(u^3/4)\le b_Z(u)+6wu\).
Passing to \(H L\) by inverse image of the high subspace and intersection with the subspace of \(L\) above \(u\) costs at most \(b_L(u)\le4wu\), as in [C2153](Yin_C_A2153_v1.md#positive-singular-values).
Finally \(b_T(u^4/12)\le b_{Y_1}(u^4/4)\) by the left shear, proving the second estimate of (2).
For the third restrict the high subspace of \(D L\) above \(t\) to the original inputs, at cost at most \(h\) in dimension.
Use (6) and \(b_{D L}(t)\le8w\sqrt t\) from C2153.
Integrating the first two inequalities against logarithmic measure proves the finiteness equivalence.

### One path with three outputs

For \(q=0\) apply C2153.
Suppose \(q=1\), so \(F\) sums just three coordinates.
In (11) one may take \(b=1\).
Indeed if \(z\in\ker T^*\), (5) gives
\[
                D^*z=F^* V^*z.                                    \tag{12}
\]
The three columns of \(D\) at these positions are unchanged columns of the normalized \(N_1\).
Two have disjoint row supports, since each row has at most two terms and pairwise intersections would form a cycle in the path graph.
Each of the two columns has norm at most \(\sqrt2\) since its terms lie in distinct rows.
Hence \(2\|V^*z\|^2\le2\|z\|^2\) by (12), proving the claim.

If \(a=0\) all columns are unused and (11) gives the sign.
If \(a=1\) the projection onto \(M\) is diagonal by coordinates, allowing one proper projection in the used position.
The compressed first-row argument [C2153 (4)](Yin_C_A2153_v1.md#pivot-rows-inside-the-kernel) still gives \(v_M(L^{-1}W)\ge0\).
For a scalar \(Z\) of at most two listed terms the sign, integrality and rationality follow from C2153 with identity multiplier.
We treat the three-term scalar separately below.

For \(a\ge2\) one of the used columns has just one occurrence in the list of at most three terms.
Its entry in \(Z\) is a unitary \(d\).
Thus \(Z\) has full row rank, and its kernel projection is rational by the Gram formula using \(Z Z^*\ge I\).
To prove the sign, in the three-output block adjoin \(y\) at the row of this occurrence instead of the last row.
The sum of the three outputs is still \(y\).
Eliminating from the two ends of the path towards the chosen row makes \(L\) triangular with unitary diagonal, although that last row in the order may now have three terms.
Equations (5)–(11) up through (11) hold as before, since triangular invertibility suffices there and \(\nu(Z^*)=0\).
Use this entire block first in the triangular order.

Write \(Z_0=[d,R]\) in the order putting the chosen variable first.
Parametrize \(M\) by \(K=\binom{-d^{-1}R}I\).
Its log volume on the whole parameter domain is \(\mathcal P(Z)\) by \(K^*K=I+R^*R\) and \(Z_0 Z_0^*=I+RR^*\).
The rows of \(W K\) at the eliminated variable are combinations only of variables occurring in the other two rows of the three-output block.
Their first occurrences precede all these combinations, since the single occurrence of the eliminated variable in that block comes last.
All remaining variables have an individual first occurrence with a signed unit, including the unused variables, which never enter a combination.
Thus selecting those first rows in \(L^{-1} W K\), in order, gives a triangular matrix with unitary diagonal.
The full log volume of \(L^{-1}W K\) is nonnegative by Gram comparison.
By addition of volumes this is exactly \(\mathcal P(Z)+v_M(L^{-1}W)\).
Now (11) gives the sign.

### Three entries in one column

Finally take \(Z=B\) given by all three sites of a single kernel column.
Use the original choice of \(L\) with the added input at the last row.
The component of \(D\) supporting this column has a consistent signed propagation and no anchoring row.
Keep just a spanning tree of its equations, retaining all other components of \(D\).
This does not change \(W\) or any kernel in (6).
The corresponding row deletion in \(T\) leaves its kernel fixed and decreases the Gram, so a lower bound for the reduced product suffices by comparison on the kernel complement.
Keep the notation for the reduced matrices.

The three sites in this tree are distinct.
For \(z\in\ker T^*\), equation (12) prescribes three values of norm \(\|V^* z\|\) as the only possible nonzero entries of \(D^*z\) in this component.
Use the tree transports as column changes and signed unitaries on the rows so that each tree row becomes an ordinary difference.
Then summing the changed equation on either side of a cut edge gives, up to sign, the changed entry of \(z\) on that edge.
Every edge in the minimal subtree joining the three sites separates one of the sites from the other two.
On its single-site side the sum therefore has norm \(\|V^*z\|\).
There are at least two such edges, so \(b=1/\sqrt2\) works in (11).

On the new three-row block the inactive columns of \(W\) vanish.
For \(x\in\ker B\), the three entries on this block of the active column times \(x\) are the three signed translates \(a_1 x,a_2 x,a_3 x\) of sum zero.
The inverse difference matrix gives \(a_1 x,-a_3 x,0\).
Consequently the distance after applying \(L^{-1} W\) from this input image to the image of the inactive columns is at least \(\sqrt2\|x\|\).
The inactive volume is nonnegative as before, so \(v_M(L^{-1} W)\ge\tfrac12\nu(B)\log2\).
Since \(\nu(B^*)=\nu(B)\), (11) gives (3).

### Equality and the two budgets

For any \(B=a_1+a_2+a_3\) take
\[
     N_1=\begin{pmatrix}a_1^{-1}&-a_2^{-1}&0\\0&a_2^{-1}&-a_3^{-1}\end{pmatrix},
      \qquad
     N_2=\begin{pmatrix}1&0\\-1&1\\0&-1\end{pmatrix}.
\]
After swapping the two product columns, write the resulting matrix as
\[
       \begin{pmatrix}p&d\\ f&k\end{pmatrix}
       =\begin{pmatrix}I&0\\ f p^{-1}&I\end{pmatrix}
        \operatorname{diag}(p,A)
        \begin{pmatrix}I&p^{-1}d\\0&I\end{pmatrix}.
\]
Here \(p=k=-a_2^{-1}\), \(d=a_1^{-1}+a_2^{-1}\), \(f=a_2^{-1}+a_3^{-1}\) and \(A=k-fp^{-1}d=a_3^{-1}B a_1^{-1}\).
This gives equal nullities and equivalent rationality.
On \(\ker A\) one has \(-p^{-1}d x=-a_3 a_1^{-1}x\).
On \(\ker A^*\) one has \(-(f p^{-1})^* x=-a_1^{-1}a_3 x\).
These follow by expanding \(B a_1^{-1}x=0\) and \(B^* a_3 x=0\), respectively.
The inverse right shear on the right kernel and the inverse adjoint left shear on the adjoint kernel therefore both multiply norms by \(\sqrt2\).
Right multiplication preserves the image, so (7) and its adjoint give exactly
\[
                     \mathcal P(T)=\mathcal P(B)+\nu(B)\log2.
\]
Together with a zero product at \(q=0\) this proves (4).
Since an odd number of signed terms cannot give the zero element in the integral group ring, a trinomial has integral rank precisely when it is injective.
The other assertions at \(q\le1\) now follow.

For general \(q\), pad \(Z\) to square size at most \(3q\) when nonempty.
Its absolute coefficient sum is at most \(3q\), and \(\nu(Z)+\nu(Z^*)\le4q\), giving the asserted lower bound from A0006.
Conversely [C2150 (1)–(4)](Yin_C_A2150_v1.md#statement) realizes arbitrary square integral matrices by these products preserving individual finiteness and with bounded change of logarithm at fixed size and coefficient sum.
Indeed one uses the active two factors, with a circuit of bounded size obtained by adding the terms, so \(q\) is bounded as well.
Taking the minimum over the finitely many possible counts proves the converse for the uniform question.

## Current assessment

[Selected decision](#decision-reviewed-path-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:40 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Size-independent reduction at fixed q for signed path products, ranks and rationality also with complex labels, positive tails, the exact trinomial infimum at count at most one, and comparison of both A0006 budgets. |
| argument | [Argument](#argument) | All arguments (5)–(12), including the compressed volume, disjoint supports, tree reduction and both kernel corrections in the equality construction. |
| dependency | [C2153](Yin_C_A2153_v1.md#decision-reviewed-triangular-sign) | Propagation, finite volume of the kernel components, compressed triangular pivots, positive singular comparison and completion at count zero. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Gram calculation for rational images and relative inverses. |
| dependency | [C2149](Yin_C_A2149_v1.md#decision-reviewed-three-edge-paths) | Formula (4) for a bounded change of variables, including its complementary restriction. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity in corners and triangular shears of zero logarithm. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Estimate (1) on at most two signed terms per row. |
| dependency | [C2150](Yin_C_A2150_v1.md#decision-reviewed-nilpotent-squares) | Universal integral construction by path products with bounded size and loss for the converse. |
| support | [C1771](Yin_C_A1771_v1.md#statement) | Separate occurrence of signed trinomials under a norm budget. |

### Decision reviewed-path-count

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:45 |
| status | proved |
| reason | I accept the bounds independent of the outside lengths, both rank and rationality transfers, and equality of the infimum at count at most one with the corrected trinomial infimum. This reduces both remaining lower-bound questions without deciding the general case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Size-independent reduction at fixed q for signed path products, ranks and rationality also with complex labels, positive tails, the exact trinomial infimum at count at most one, and comparison of both A0006 budgets. |
| argument | [Argument](#argument) | All arguments (5)–(12), including the compressed volume, disjoint supports, tree reduction and both kernel corrections in the equality construction. |
| dependency | [C2153](Yin_C_A2153_v1.md#decision-reviewed-triangular-sign) | Propagation, finite volume of the kernel components, compressed triangular pivots, positive singular comparison and completion at count zero. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Gram calculation for rational images and relative inverses. |
| dependency | [C2149](Yin_C_A2149_v1.md#decision-reviewed-three-edge-paths) | Formula (4) for a bounded change of variables, including its complementary restriction. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity in corners and triangular shears of zero logarithm. |
| dependency | [C1881](Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Estimate (1) on at most two signed terms per row. |
| dependency | [C2150](Yin_C_A2150_v1.md#decision-reviewed-nilpotent-squares) | Universal integral construction by path products with bounded size and loss for the converse. |
| support | [C1771](Yin_C_A1771_v1.md#statement) | Separate occurrence of signed trinomials under a norm budget. |
| review | [R2123](../audits/reviews/Yin_R_A2123_v1.md#finding) | Independent verification of all assertions, including the two separate kernel contributions in the exceptional scalar case and the controls uniform in the size of the path matrices. |
