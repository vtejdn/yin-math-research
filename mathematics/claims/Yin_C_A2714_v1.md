---
author: Yin
---

# Expansion forced by approximation on lamp cosets

For A0006 v2 on S49, [C2712](Yin_C_A2712_v1.md#a-bound-on-the-measure-for-sparse-rows) uses a finite system over an abelian subgroup to eliminate pivot columns.
There is also a test over any subgroup, with no bound on the number of row variables.
In this test only the number of scalar positions in each relevant orbit must be bounded.

## Statement

Let \(L=\mathbb Z^6\) and \(D\in M_L\) be the fixed lamps and coefficient of [C2622 (5)](Yin_C_A2622_v1.md#operations-on-the-lamps).
Take any torsion-free abelian group \(A\) containing \(L\) and any group \(G\) containing \(A\).
Use \(M_G\) for the group von Neumann algebra in left convolution, \(U_G\) for its algebra of affiliated operators, \(\tau\) for the regular trace and \(\|\cdot\|_2\) for the corresponding Hilbert norm.
For an \((r+1)\)-by-\((r+1)\) matrix over \(\mathbb C G\), write
\[
             W=\begin{pmatrix}a&c\\ b&K\end{pmatrix},
             \qquad R=a-cK^{-1}b
\]
where the scalar position is numbered zero and \(K\) is invertible over \(U_G\).
Allow \(r=0\) with \(R=a\).

Take any subgroup \(B\le G\) and finite subsets \(F_i\subset B\backslash G\) for \(0\le i\le r\), with \(n=|F_0|\ge1\).
Set
\[
     H_j=\bigcup_{i=0}^r F_i\operatorname{supp}(W_{ij}),\qquad
     d=\sum_{i=0}^r |F_i|-\sum_{j=1}^r |H_j| .
\]
Use the right action of \(A\) on \(B\backslash G\).
For a fixed \(m\ge1\), call an orbit good if it is free and if each of \(F_0,H_0\) meets it in at most \(m\) points.
Write \(b_0\) for the number of points of \(F_0\) outside the good orbits.

Let \(P_E\) be the indicator of a measurable set \(E\subset\widehat A\) of Haar probability \(\rho>0\).
If
\[
                       \|(R-D)P_E\|_2\le\epsilon\sqrt{\rho},
\]
then
\[
                   \frac{(d-b_0)_+}{n}\le C\rho^{-2\alpha}\epsilon^2      \tag{1}
\]
with \(C,\alpha>0\) depending only on \(m,D\).
The numerator can also be formed using the actual trace dimension of the kernel of the finite system below in place of \(d\).
There are no restrictions on the other orbits or on the cardinalities of the sets \(F_i,H_j\).

In [C2712 (1)](Yin_C_A2712_v1.md#a-sufficient-test-for-negative-uniformity), take \(A=L\).
Every choice with \(d>b_0\) for a fixed \(m\) would then require
\[
                                n\ge e^{(2-o(1))T}.                       \tag{2}
\]
In particular such approximation is impossible along any subsequence admitting homomorphisms from the respective \(G\) injective on \(L\) with image groups in a family having the following uniform Følner property.
For every \(q\ge1,\eta>0\) and every set \(S\) of at most \(q\) positions in such a group there is a nonempty finite \(F\) of size bounded in terms of \(q,\eta\) and the family, with
\[
                       |F(S\cup\{1\})|\le(1+\eta)|F|.
\]
This includes all solvable images of any fixed bounded derived length, with arbitrary kernels.
For the established uniform amenability of this class see [Jamneshan and Pan, deduction of Theorem 1.5, p. 514](../literature/pdf/JP25--published.pdf#page=11), with the [ultraproduct formulation on p. 512](../literature/pdf/JP25--published.pdf#page=9).
The [comparison of formulations](../audits/literature/JP25/readme.md#yin) explains the attribution.
We prove the finite set assertion directly below.

## Argument

### A finite system and simultaneous normalization

Choose representatives \(f\) for all cosets used, the same at each occurrence.
In row component \(i\) use the sum of the \(y_{if} f\) over \(F_i\), with coefficients in \(M_B\).
Require the last \(r\) outputs of the row multiplied by \(W\) to vanish.
Indeed if \(f s=t f'\) with \(t\in B\) and \(s\) in the support of \(W_{ij}\), the contribution at \(f'\) is \(y_{if} t\) times the scalar coefficient at \(s\).
The equations are equalities of the separate coefficients by orthogonality of distinct right cosets.
They also make sense in trace \(L^2\), using the [subgroup inclusion](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).

Taking adjoints of the coefficient equations gives a matrix over \(\mathbb C B\) acting on columns by left multiplication, with \(\sum_i|F_i|\) inputs and \(\sum_{j>0}|H_j|\) outputs.
Let \(P\) be its kernel projection in the matrix algebra over \(M_B\).
By polar decomposition its unnormalized matrix trace is at least \(d\).
Let \(J\) be coordinate restriction to the \(n\) inputs of row zero.
On the range of \(P\) in trace \(L^2\), \(J\) is injective.
In fact a kernel vector vanishing on those inputs gives by adjoints a row \((0,v)\) with \(vK=0\) in trace \(L^2\) over \(G\), hence in \(U_G\).
Invertibility gives \(v=0\), which forces each original coefficient to vanish.
Thus the support \(Q=s(JPJ^*)\) has trace equal to that of \(P\), by polar decomposition of \(JP\).

For \(\lambda>0\) use the \(n\) columns of
\[
           X=PJ^*(JPJ^*+\lambda I)^{-1},\qquad V=JX.
\]
We have \(0\le V\le I\) and \(V^2\) increases to \(Q\) as \(\lambda\downarrow0\).
All entries are bounded for each \(\lambda\).
Returning by adjoints to rows \((u_l,v_l)\), \(1\le l\le n\), we have
\[
                  u_l c+v_l K=0,\qquad h_l=u_l a+v_l b=u_lR.
\]
Write \(f_0\) for the column of group representatives of \(F_0\) and \(U\) for the column of all \(u_l\).
Then
\[
                 U=V^* f_0,\qquad U^*U\le f_0^*f_0=nI.                   \tag{3}
\]
On the other hand, the sum of the squared Hilbert norms of the \(u_l\) on all good orbits equals the sum of \(\tau((V^2)_{ff})\) over their points in \(F_0\), by orthogonality of the right cosets \(B f\).
Here restricting to orbits means taking the Fourier coefficients on their inverse image in \(G\).
As \(\lambda\downarrow0\), the sum tends to at least \(\operatorname{Tr}(P)-b_0\) since every diagonal entry of \(Q\) is a contraction.

### Counting Fourier coefficients

Each left coset \(gA\) maps onto the orbit of \(Bg\) by quotienting on the left by \(B\).
If this orbit is good the map is bijective by freeness.
The Fourier supports of \(u_l,h_l\) lie over \(F_0,H_0\) respectively, so each has at most \(m\) terms on each such left coset.
The union of these left cosets is exactly the inverse image of the good orbits.

Let \(M_l^2\) be the squared Hilbert norm of \(u_l\) on this union.
By [C2712 (6) and (7)](Yin_C_A2712_v1.md#estimating-each-fourier-pair), keeping only the \(u_l\) contribution on the lower side and using (3) on the upper side,
\[
   c_1\rho^{1+2\alpha}\sum_l M_l^2
       \le\sum_l\|(u_lD-h_l)P_E\|_2^2
       =\|U(D-R)P_E\|_2^2
       \le n\epsilon^2\rho .
\]
The column norm here uses the sum of the squared Hilbert norms.
Pass to the limit just in the lower bound to obtain (1) with \(\operatorname{Tr}(P)\) in place of \(d\), hence also with \(d\).
In the proposed approximation \(\epsilon=e^{-T}\) and \(T\rho\to\infty\).
When \(d>b_0\) the numerator in (1) is at least one, proving (2).

### Quotients detecting the lamps

Take \(B\) to be the kernel of the indicated homomorphism, so that \(B\backslash G\) identifies with the image group and the action of \(L\) is free.
Let \(S\) comprise all images of group positions of the matrix.
Take all \(F_i=F\) from the uniform property with \(\eta=1/(2(r+1))\).
Then \(d\ge(1-r\eta)n\), and \(|H_0|\le(1+\eta)n\).
At bounded integral costs and orders this allows fixed \(m\) with \(b_0=0\), since both \(|S|\) and \(n\) are bounded.
This contradicts (2).

For completeness, in an abelian group the sets of products of at most \(j\) members of \(S\), including the empty product, have size at most \((j+1)^q\).
Starting at \(j=0\), some consecutive growth ratio is at most \(1+\eta\) within a bounded number of steps since exponential growth would exceed this polynomial.
The property passes to extensions when both the quotients and kernels have it uniformly.
Choose \(\delta>0\) with \((1+\delta)^2\le1+\eta\).
In the quotient take a set \(Y\) with enlargement factor at most \(1+\delta\) for the images of the positions, including the identity.
Use representatives \(t_y\) for the points of the enlarged set and write
\[
                        t_y s=k_{y,s}t_{y\bar s}
\]
for \(y\in Y\) and \(s\in S\cup\{1\}\), where the \(k_{y,s}\) belong to the kernel and \(\bar s\) denotes the image.
There are boundedly many of them.
Take a kernel set \(Z\) with enlargement factor at most \(1+\delta\) for these elements.
The disjoint union of \(Zt_y\) over \(Y\) has the required bound because its enlargement lies in the enlarged kernel set times the enlarged representative set.
Induct along the derived series to conclude.

## Current assessment

[Selected decision](#decision-reviewed-orbit-expansion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:20 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Expansion estimate on coset sets with bounded occupancy on free orbits, exponential size bound, and exclusion under a family of homomorphisms detecting all the lamps. |
| argument | [Argument](#argument) | The tracial kernel and simultaneous normalization of eliminating rows, coset Fourier estimates, and finite sets in group extensions. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Right coset decomposition, trace and affiliated algebra inclusions. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The fixed coefficient over the six lamps. |
| dependency | [C2712](Yin_C_A2712_v1.md#decision-reviewed-reflected-approximation) | The sufficient test and the underlying lower bound (7) for a collection of cosets. |

### Decision reviewed-orbit-expansion

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:28 |
| status | proved |
| reason | Polar decomposition and simultaneous normalization retain the actual kernel trace except for the cost of the excluded scalar positions. The integer surplus yields the exponential lower bound on size. The added attribution for bounded derived length records the class formulation of JP25. The finite set proof is self-contained. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Expansion estimate on coset sets with bounded occupancy on free orbits, exponential size bound, and exclusion under a family of homomorphisms detecting all the lamps. |
| argument | [Argument](#argument) | The tracial kernel and simultaneous normalization of eliminating rows, coset Fourier estimates, and finite sets in group extensions. |
| dependency | [C158 v3](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Right coset decomposition, trace and affiliated algebra inclusions. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The fixed coefficient over the six lamps. |
| dependency | [C2712](Yin_C_A2712_v1.md#decision-reviewed-reflected-approximation) | The sufficient test and the underlying lower bound (7) for a collection of cosets. |
| review | [R2698](../audits/reviews/Yin_R_A2698_v1.md#finding) | Independent review of both estimates, all orbit and support conventions and the direct argument for solvable images. The attribution raised in the finding is supplied in the statement. |
