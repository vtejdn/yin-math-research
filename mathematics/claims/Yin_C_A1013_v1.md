---
author: Yin
---

# A first variation within a regular ring and an invertible matrix of successive powers

When a derivative between the two kernels has rank \(r\), a variation of rank proportional to \(r\) still detects it.
In a ring complete in rank this gives a point where all such derivatives vanish.
For a particular matrix of left multiples, stationarity forces invertibility.
We apply it to central polynomial tests of a commuting variable without assuming any operator representation of the extended rank.

## Statement

### Rings and the cost of a variation

Let \(M\) have a faithful normal tracial state and let \(E\subseteq L^0(M)\) be a unital star-regular subring closed in the rank metric.
By star-regularity here we mean closure under adjoint and the actual relative inverse, as in [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The ring contains the rationals and need not contain the complex scalars.
Use the summed trace for ranks and dimensions of projections.
Write \(Z=Z(E)\).

Let \(T(X)\) be a rectangular matrix polynomial over \(E\) in the entries of a finite tuple of rectangular matrices \(X_j\) over \(E\) and their adjoints.
A variable \(X_j\) can be required to lie in \(p_j M_{a_j,b_j}(E) q_j\) for specified projections, using the full additive space between these projections.
Use the metric \(d(X,Y)=\sum_j\operatorname{rk}(X_j-Y_j)\).
Write the derivative for a real parameter as a sum of \(m\ge1\) terms
\[
           T'_X(H)=\sum_{\alpha=1}^m
                     L_\alpha(X) H_{j_\alpha}^{\epsilon_\alpha} R_\alpha(X),
                         \qquad \epsilon_\alpha\in\{1,*\},          \tag{1}
\]
where the superscript \(1\) means no adjoint.
Such a list is obtained by differentiating each occurrence and using matrix units if needed.
All products are of compatible sizes.

Given any \(X_0\) and any \(\gamma>1\), there exists \(X\) in these same spaces with
\[
  \begin{split}
        d(X,X_0)&\le\gamma m
                        \big(\operatorname{rk}T(X)-\operatorname{rk}T(X_0)\big),\\
        Q T'_X(H)P&=0\qquad\text{for all directions }H,             \tag{2}
  \end{split}
\]
where \(P=\pi_{\ker T(X)},\ Q=\pi_{\ker T(X)^*}\).
The second property alone need not imply maximal rank.
At \(x=0\) the matrix \(\left(\begin{smallmatrix}1&x\\x&0\end{smallmatrix}\right)\) satisfies it, although \(x=I\) gives higher rank.

### A square matrix of left multiples

Let \(p\in M_b(E)\) be a projection, \(B=p M_b(E)p\), and take \(A_1,\ldots,A_l\in B\) with \(l\ge1\).
Assume for every \(z_1,\dots,z_l\in Z\) that
\[
    \sum_{i=1}^l z_i A_i
     \quad\text{is invertible on }c p,\qquad
                  c=\bigvee_i\operatorname{supp}z_i.                \tag{3}
\]
The condition is vacuous on a zero corner.
Here and below \(z\in Z\) acts by repeated diagonal entries, and \(\operatorname{supp}z\) is its range projection.
Then there are \(x_1,\ldots,x_l\in B\) such that
\[
                   W=(x_j A_i)_{1\le i,j\le l}
                       \quad\text{is a unit of }M_l(B).             \tag{4}
\]
One may start from any tuple and achieve (4) with total rank distance bounded by \(\gamma l^2\) times the initial defect \(l\dim p-\operatorname{rk}W\).
Conversely an invertible \(W\) implies \(\operatorname{rk}(\sum_i z_i A_i)\ge\dim(cp)/l\) for every such choice of coefficients.

### Testing an abstract extension

Suppose \(S\) is any unital ring receiving a unital homomorphism from \(E\), with a normalized Sylvester matrix rank \(\sigma\) restricting to the given ranks on \(E\).
Use the [dimensions of finite projected equations](Yin_C_A0982_v1.md#dimensions-of-projected-equations) for such ranks.
For any left \(S\)-module \(N\) let \(K(N)\) be the solutions in \(pN^b\) of
\[
                  A_i \xi=\sum_{h=1}^k t_{ih} B_h \xi
                           \qquad(1\le i\le l),
\]
where \(B_h\in B\) and each \(t_{ih}\in S\) commutes with the image of \(E\).
No commutations among the \(t_{ih}\) are required.
Under (3) the dimension of this formula satisfies
\[
                              d_\sigma(K)\le (k/l)\dim p.            \tag{5}
\]
In particular let \(T\in B\) and suppose that **every monic polynomial over \(Z\) of degree less than \(l\)** evaluates to a unit at \(T\) on \(p\), using \(p\) as the identity.
For any \(t\in S\) commuting with the image of \(E\),
\[
                \dim p-\sigma(T-t p)\le\dim p/l.                   \tag{6}
\]
If all monic polynomials have this property, \(T-tp\) has full rank on \(p\) under every such extension.

## Argument

### Subspaces and the center

All the finite image and kernel projections used here belong to the matrix rings over \(E\).
For a matrix with entries in \(E\), one may build its range by adding one column at a time after projecting off the preceding range.
For a column \(v\) the projection is \(v(v^*v)^\dagger v^*\), with relative inverse taken on its support.
The same construction gives a preimage map on its range, and for each new column the earlier preimage map subtracts the contribution of the old range.
Projecting the resulting preimage map off the kernel, computed by the adjoint range, gives the matrix relative inverse.
Thus the [support calculus of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) works over this ring.
The ring and all the variable spaces are complete since any rank Cauchy sequence is Cauchy in measure and rank is lower semicontinuous in measure, as in [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor).
Arbitrary joins of projections stay over \(E\), by approximation of the join by increasing finite joins in trace and hence in rank.
These arguments require no complex scalar multiplication in \(E\).

The center is closed under the adjoint.
For \(z\in Z\) the kernel and image are invariant under every element of \(E\), and so are their orthogonal complements by taking adjoints.
The support projections therefore commute with \(E\).
For instance if the range of a projection \(e\) is invariant under \(y\) and \(y^*\), the two identities \((I-e)y e=(I-e)y^*e=0\) give commutation.
The element \(z\) commutes with its adjoint, so its left and right supports agree.
On that support the inverse commutes with the compressed ring by inversion.
Thus \(z^\dagger\in Z\), and \(Z\) is itself regular.
These are algebraic assertions on affiliated columns, also valid when the center of the initial ring is smaller than the ambient center or lies outside it.

### Keeping the variation on a small subspace

At a given \(X\) take a direction \(H\) for which \(D=Q T'_X(H) P\) has positive rank \(r\).
Write \(e\le P\) for its right support.
Consider a term of (1) with \(j_\alpha=j\).
For the unstarred term consider the image of \(q_j R_\alpha(X)e\) and its image under \(H_j\).
For the starred term take the image of \(p_j R_\alpha(X)e\) and its image under \(H_j^*\).
Each image has dimension at most \(r\).
For this \(j\), join all the indicated images in the \(p_j\) space to get \(p'_j\), and all those in the \(q_j\) space to get \(q'_j\), counting input and output on their respective sides.
Set
\[
                             H'_j=p'_j H_j q'_j .
\]
Then \((H'_j)^*=q'_j H_j^* p'_j\).
In both orientations the term agrees on \(e\) with its value for \(H\).
Each occurrence contributes at most \(r\) to each side for its own variable, so
\[
                \sum_j\operatorname{rk}H'_j\le m r,\qquad
                              Q T'_X(H') e=D .                      \tag{7}
\]

For real nonzero rational \(s\) multiply \(T(X+sH')\) on the right by \(I-P+s^{-1}P\).
The resulting matrix tends in measure to \(T(X)+T'_X(H')P\) as \(s\to0\), by expansion and [continuity of the affiliated operations](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
As in [C976](Yin_C_A0976_v1.md#a-first-variation) the rank of the limit is
\(\operatorname{rk}T(X)+\operatorname{rk}(Q T'_X(H')P)\), at least \(\operatorname{rk}T(X)+r\).
The two input subspaces independently supply the original range and the derivative range, and projection off the former measures the increment.
By [lower semicontinuity](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) some rational \(s\ne0\) gives an increase greater than \(r/\gamma\).
All variables remain over \(E\), and their total change costs at most \(mr\).

The following metric step is [Ekeland's variational principle](../audits/literature/DR14/readme.md#ekelands-variational-principle) for the negative rank with slope \(1/(\gamma m)\).
We give the short argument for this setting.
Write \(X\preceq Y\) if \(d(X,Y)\le\gamma m(\operatorname{rk} T(Y)-\operatorname{rk}T(X))\).
This order is transitive by the triangle inequality.
The polynomial rank is continuous for the rank metric by telescoping in the occurrences.
Starting at \(X_0\), choose \(X_{n+1}\succeq X_n\) within \(1/(n+1)\) in value of the supremum of ranks reachable above \(X_n\).
The ranks increase to a finite limit, so the order inequality makes the sequence Cauchy.
Its limit \(X\) is above every \(X_n\).
Any \(Y\succeq X\) was reachable at each stage, so \(\operatorname{rk}T(Y)\le\operatorname{rk}T(X)\), forcing \(Y=X\).
By (7) no nonzero compressed derivative can remain.
This proves (2).

### Why stationarity suffices for (4)

Apply (2) to \(W\) in the statement, with \(m=l^2\), using one summand in the derivative per block.
Write \(P\) and \(Q\) now for the kernel and adjoint kernel **inside** the corner with unit \(p^{\oplus l}\).
The outside parts of the full kernels are fixed and the derivative vanishes there.
Varying \(x_j\) gives the block identities
\[
             \sum_{i=1}^l Q_{\alpha i}\, Y\, A_i P_{j\beta}=0
               \qquad(Y\in M_b(E),\ \alpha,j,\beta=1,\ldots,l).     \tag{8}
\]
Indeed \(pYp\) suffices and the adjacent factors absorb \(p\).

Let \(H\) be the join of the ranges of \((I_l\otimes Y)Q\) over all \(Y\in M_b(E)\).
The join is over the ring by the preliminary observations.
It is invariant under every such diagonal multiplication.
To see this on the join, the kernel of \((I-H)(I_l\otimes Y)\) contains each generating range, so contains their join.
Taking adjoints gives commutation, so
\[
                           H=(h_{ik} I_b)_{i,k},\qquad h_{ik}\in Z.
\]
Indeed each block commutes with the matrix units and all diagonal repetitions from \(E\).
Let \(c\in Z\) be the join of the supports of the \(h_{ik}\).
In particular \(Q=cQ\) since \(Q\le H\).

Taking adjoints in (8) shows that the row with blocks \(P_{j\beta}^* A_i^*\) kills every generating range of \(H\).
It therefore kills \(H\).
Taking adjoints of each resulting column identity gives
\[
                   \left(\sum_i h_{ik}^* A_i\right) P_{j\beta}=0
                                              \qquad(k=1,\ldots,l).
\]
By (3) the join of the supports in column \(k\) kills \(P_{j\beta}\).
Thus \(cP=0\).
On the other hand \(c\) commutes with every block of \(W\).
On the square corner \(cp^{\oplus l}\) the kernel and the adjoint kernel have equal dimensions by the equality of the two support ranks.
Consequently \(Q=0\), and the same dimension identity on the whole corner gives \(P=0\).
The relative inverse over \(E\) now inverts \(W\).
The distance bound is that of (2).

For the converse apply the row \([z_i p]_i\) to \(W\).
The row has rank \(\dim(cp)\) by central regularity and the finite support join.
Multiplying by a unit of the corner preserves this rank.
The resulting blocks are \(x_j\sum_i z_i A_i\), of total rank at most \(l\operatorname{rk}(\sum_i z_i A_i)\).
This gives the converse bound.

### The kernel comparison

On \(K(N)^l\), the map \(W\) is injective for every left module since the inverse identities hold in \(S\).
For a tuple \((\xi_j)_j\) in this domain the \(i\)-th output is
\[
             \sum_j x_j A_i \xi_j
                   =\sum_{h=1}^k t_{ih}\left(\sum_j x_j B_h \xi_j\right).
\]
The right hand side factors through \(k\) columns in \(pN^b\).
Apply [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) to the maps, which use only finite systems and images.
This gives \(l d_\sigma(K)\le k\sigma(p)=k\dim p\), proving (5).

For (6) take \(A_i=T^{i-1}\), with \(A_1=p\).
Split the support of any finite central coefficient list according to its last nonzero coefficient, namely its support off all the later supports.
On each such cut divide by this last coefficient and extend the resulting monic polynomial to the other cuts by using a pure power there.
The hypothesis gives (3).
Use \(k=1,\ B_1=p,\ t_{i1}=t^{i-1}\).
The equations are satisfied by all \(\xi\in pN^b\) for which \(T\xi=t\xi\), by commutation of \(t\) with the entries of \(T\).
The dimension of these solutions is \(\dim p-\sigma(T-tp)\) by the kernel formula on \(pN^b\).
This gives (6) also when \(l=1\), and then the full rank assertion by letting \(l\) tend to infinity.

## Current assessment

[Selected decision](#decision-reviewed-rank-variation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:28 |
| status | open |
| reason | The small variation, the use of the center without scalar closure and the application on all modules need independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank-controlled stationarity in a rank-closed star-regular ring, invertibility of a square array of left multiples and the bounds (5) and (6) in abstract extensions. |
| argument | [Argument](#argument) | Cutting down a variation, the order and limit, translating the adjoint kernel, central polynomial tests and the dimension argument. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Ring and relative inverse conventions. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support calculus for ordinary tracial ranks, with the operations over the subring explained here. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness argument. |
| dependency | [C976](Yin_C_A0976_v1.md#a-first-variation) | Rank increase along the original kernel using a singular input scaling. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity of tracial rank. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Measure topology in finite trace. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Formula dimensions on arbitrary left modules. |

### Decision reviewed-rank-variation

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:32 |
| status | proved |
| reason | The restricted direction preserves the compressed derivative with cost proportional to its rank. The invariant span at the resulting stationary point gives the central test. The requested attribution was verified separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank-controlled stationarity in a rank-closed star-regular ring, invertibility of a square array of left multiples and the bounds (5) and (6) in abstract extensions. |
| argument | [Argument](#argument) | Cutting down a variation, the order and limit, translating the adjoint kernel, central polynomial tests and the dimension argument. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Ring and relative inverse conventions. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support calculus for ordinary tracial ranks, with the operations over the subring explained here. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness argument. |
| dependency | [C976](Yin_C_A0976_v1.md#a-first-variation) | Rank increase along the original kernel using a singular input scaling. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Lower semicontinuity of tracial rank. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Measure topology in finite trace. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Formula dimensions on arbitrary left modules. |
| support | [DR14](../audits/literature/DR14/readme.md#ekelands-variational-principle) | Theorem 4B.5 identifies the metric order step. The argument here is direct. |
| review | [R971](../audits/reviews/Yin_R_A0971_v1.md#finding) | Statement and argument including the corner and adjoint conventions, both directions of the array estimate and the dimension bound without any extension involution. |
