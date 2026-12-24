---
author: Yin
---

# One possibly unbounded scalar inverse for the entire regular closure after a free extension

A single inverse suffices beyond rational expressions formed with bounded inverses, simultaneously for all the entries of any prescribed finite matrix over the regular closure.
The denominator can be a diagonal entry of a kernel projection of trace one given by a surjective system.
The rest of the matrix expression is bounded, with a correction of rank at most one regardless of the matrix size.
This reduces complete deletion to a descent test for these expressions.

I obtained the refinement for Yin on 24 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0003](../tasks/Yin_T_A0003_v3.md#contract) using the [free pivot construction](Yin_C_A1695_v1.md#statement) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The starting point is [C124 v2](Yin_C_A0124_v2.md#statement), which uses a single affiliated **matrix** inverse after choosing a supplementary group.

## Statement

For a countable discrete group \(G\), use \(U_G=L^0(LG)\), and let \(D_G,R_G\) be the division closure and the \(*\)-regular closure of \(\mathbb CG\) in \(U_G\).
Write \(\mathcal B_G\) for the unital algebra formed from \(\mathbb CG\) by arithmetic, adjoints and inverses of elements boundedly invertible in \(C_r^*(G)\).
Thus \(\mathcal B_G\subset C_r^*(G)\cap D_G\).

Use scalar denominators \(D\) on a group \(\Gamma\) of this form.
Take an injective positive contraction \(J\in M_n(\mathbb C\Gamma)\) whose leading \((n-1)\)-square block is boundedly invertible if present.
For the last coordinate column \(e\) of size \(n\), set
\[
           D=\left(\pi_{\ker[J\ \ e]}\right)_{n+1,n+1}
              =I-e^*(J^2+ee^*)^{-1}e .                             \tag{1}
\]
The row system is surjective, its kernel has summed trace one, and \(D\in\mathcal B_\Gamma\) is an injective positive contraction.

For each countable torsion-free \(G\) there is one two-generator torsion-free group \(H\) such that, writing \(\Gamma=G*H\), one has for every \(l,k\ge1\)
\[
 \boxed{
   M_{l,k}(R_G)=
    M_{l,k}(U_G)\cap
    \big\{ A+bD^{-1}c:
         A\in M_{l,k}(\mathcal B_\Gamma),\
         b\in M_{l,1}(\mathcal B_\Gamma),\
         c\in M_{1,k}(\mathcal B_\Gamma),\
         D\text{ as in (1)}\big\}.}                                 \tag{2}
\]
Only the final \(D^{-1}\) may be unbounded.
In particular the correction to \(A\) has summed rank at most one.
The same \(H\) works for any prescribed countable family of countable torsion-free groups.
If every complex group ring matrix on \(G\) has rational rank, \(H=\mathbb Z\) suffices for that group.

For a finitely generated torsion-free \(G\), complete deletion in A0003 is equivalent to the following requirement for this \(H\).
Whenever one scalar expression on the right of (2) belongs to \(U_G\), it belongs to \(D_G\).
This is a descent requirement.
The assertion (2) does not by itself establish this requirement.

## Argument

### Bounded rational operations and the denominator

The division closure is closed under adjoints by induction on the arithmetic and inverse expressions.
Every positive boundedly invertible matrix over \(\mathcal B_\Gamma\) has inverse entries there.
Successive scalar Schur elimination works since every pivot inherits the positive lower bound by minimizing the quadratic form over earlier coordinates as in [C1687](Yin_C_A1687_v1.md#pivots).

For \(J=\left(\begin{smallmatrix}A_0&v\\v^*&d\end{smallmatrix}\right)\) in (1), put
\[
           s=d-v^* A_0^{-1}v,\qquad
           h=(I+v^* A_0^{-2}v)^{-1}.
\]
In size one take \(s=J,\ h=I\).
The first \(n-1\) outputs of \(J\) and last input coordinate form an invertible triangular system, so \(J^2+ee^*\) is boundedly invertible.
This proves surjectivity and (1) by the orthogonal projection formula, giving nullity one by polar decomposition.
The scalar Schur pivot \(s\) is positive injective by elimination, and \(h\) is positive boundedly invertible.
All \(D,s,h\) are in \(\mathcal B_\Gamma\).
For clarity the orthogonal complement of the first \(n-1\) columns of \(J\) has graph column \((-A_0^{-1}v,I)^{\mathsf T}\), of Gram matrix \(h^{-1}\).
Its adjoint on the last column of \(J\) gives \(s\).
Thus the last pivot of \(J^2+ee^*\) is \(I+s h s\), by the least squares formula, including size one.
It follows that
\[
           D=I-(I+s h s)^{-1},\qquad
                         s^{-1}=h s(D^{-1}-I) .                    \tag{3}
\]
In particular \(D\) is positive injective, and the second identity uses just one inverse beyond the bounded algebra.

### One presentation for all entries

Take \(X\in M_{l,k}(R_G)\).
By [the graph construction of C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) there is a finite system over \(\mathbb CG\)
\[
                           T_0 z=M_0 y
\]
with input \(y\) of size \(k\), defined on every affiliated column and with specified output coordinates of \(z\) equal to \(Xy\) in every solution.
Indeed combine the scalar graph systems for every entry, using common input coordinates and summing the outputs row by row.
The same graph description holds in every overgroup by preservation of relative inverses under the subgroup inclusion, as in [C124 v2](Yin_C_A0124_v2.md#a-single-gram-inverse).
One can append an independent identity equation to ensure positive rank.
The trivial group has the result directly with \(A=X\), zero correction and \(J=1\), so assume \(G\ne1\).

Use [the supplementary group and subgroups of C124 v2](Yin_C_A0124_v2.md#choosing-the-supplementary-group).
A single nontrivial torsion-free \(H\), which can be taken two-generated, supplies for every such system a matrix \(Y\) with nullity \(\lceil\nu(T_0)\rceil-\nu(T_0)\), with \(\nu\) denoting summed nullity.
Use its copy in the indicated conjugate of \(H\) inside \(G*H\), independent in free product normal form of \(G\) and two further infinite cyclic factors.
For countably many groups one uses the common choice there.
On adjoining the equations \(Yz'=0\) the resulting block system \(Tz=M y\), now using \(z\) for the enlarged tuple, has positive integral rank \(r\).
The outputs are unchanged.
If ranks for \(G\) are rational, take sufficiently many copies of the original system to give integral rank, using zero input in the other copies.
In that case only the two free generators over \(G\) are needed and they are available inside \(G*\mathbb Z\) by the same normal form.

### Solving by one final pivot

Rescale \(T,M\) by a common positive constant so that \(\|T\|\le1\).
Apply [C1695](Yin_C_A1695_v1.md#statement) to \(T^*T\) over the subgroup before adding the two unused free generators, using them for the change of basis \(W\) in [C1693](Yin_C_A1693_v1.md#statement).
Let \(V\) consist of the first \(r\) columns of \(W\).
Then
\[
                        J=V^*T^*TV
\]
is an injective positive contraction over \(\mathbb C\Gamma\), with boundedly invertible leading block of size \(r-1\) if present.
Indeed the leading block has trace size strictly below the rank, and the final pivot has rank one because \(r\) is integral.
Thus \(TV\) has the full rank \(r\) of \(T\).
The closed ranges coincide by inclusion and faithfulness, so the images on affiliated columns coincide by relative inversion.
Consequently
\[
                       z=V J^{-1} V^* T^* M y
\]
is a solution for every \(y\).
In fact \(TV J^{-1} V^*T^*\) is the range projection of \(TV\) by polar decomposition, and the columns of \(M\) belong to the image of \(T\) on affiliated columns.

With the entries of \(J\) denoted as in (3), put \(w=(-A_0^{-1}v,I)^{\mathsf T}\), interpreted as \(I\) in size one.
Block elimination in the affiliated algebra gives
\[
               J^{-1}=(A_0^{-1}\oplus0)+w s^{-1}w^*
                     =(A_0^{-1}\oplus0)-w h s w^*
                                     +w h s D^{-1} w^* .
\]
The term \(A_0^{-1}\oplus0\) is zero in size one.
Extracting all output rows at once gives exactly \(A+bD^{-1}c\) in (2), with just one common scalar inverse.
The correction factors through one affiliated coordinate and has rank at most one.

Conversely every expression in (2) belongs to matrices over \(D_\Gamma\).
By [exact free factor descent in C124 v2 (6)](Yin_C_A0124_v2.md#choosing-the-supplementary-group), \(D_\Gamma\cap U_G\subseteq R_G\).
This gives equality in (2).
For finitely generated \(G\) complete deletion is equivalent to \(D_G=R_G\) by [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected).
Using (2) in size one gives the stated test.

## Current assessment

[Selected decision](#decision-reviewed-single-inverse)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:17 |
| status | open |
| reason | The common supplementary group, one-inverse expression, single-coordinate projection formula and extent of descent await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regular closure recovered over one free extension with bounded rational coefficients and a single scalar inverse of a diagonal of a trace-one projection, for all matrix entries together. |
| argument | [Argument](#argument) | Make a graph system have integer rank, solve on free columns with all earlier pivots boundedly invertible, and replace the last inverse by a projection coordinate inverse. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Common auxiliary group, free cyclic subgroups, preservation of graph systems and containment (6). |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion is equivalent to equality of the two closures. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph construction on affiliated columns and relative inverses. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Scalar elimination in boundedly invertible positive matrices. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Group ring change of basis in a free extension. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Gaps of the preceding pivots and injectivity of the last one at integral rank. |

### Decision reviewed-single-inverse

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:22 |
| status | proved |
| reason | I accept the proof after checking the common supplementary group, the equality of range closures, the order of the factors in (3) and the extraction of one rank-one correction for the whole matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regular closure recovered over one free extension with bounded rational coefficients and a single scalar inverse of a diagonal of a trace-one projection, for all matrix entries together. |
| argument | [Argument](#argument) | Make a graph system have integer rank, solve on free columns with all earlier pivots boundedly invertible, and replace the last inverse by a projection coordinate inverse. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Common auxiliary group, free cyclic subgroups, preservation of graph systems and containment (6). |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion is equivalent to equality of the two closures. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Graph construction on affiliated columns and relative inverses. |
| dependency | [C1687](Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Scalar elimination in boundedly invertible positive matrices. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Group ring change of basis in a free extension. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Gaps of the preceding pivots and injectivity of the last one at integral rank. |
| review | [R1658](../audits/reviews/Yin_R_A1658_v1.md#finding) | All statements including the graph systems, the two choices of auxiliary group, one scalar inverse for every entry together and the precise remaining descent condition. |
