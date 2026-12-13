---
author: Yin
---

# Polynomial bounds for modular matrix factorizations on torsion-free groups

This project deduction for Yin concerns the [complexity question in A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [logarithmic bound in S24](../strategies/Yin_S_A0024.md#current-question).
The aim is to use the same integral target at many primes while keeping the dimensions and coefficient counts polynomial in the prime.
We adapt the [marked lines and triangles of Mghirbi and Douglas](../literature/pdf/MD26b.pdf#page=9) by increasing the matrix size on each line and keeping the factors in the group algebra throughout.
Their [conjugation on the diagonal](../literature/pdf/MD26b.pdf#page=5) can then be implemented with a common multiplier on every line.

## Statement

Put \(c=2060^{-103}\).
For every prime \(p\ge100/c\) there is a finitely presented torsion-free group \(H_p\) containing
\[
             F(a,b)\times\langle s\rangle,
\]
where \(a,b\) freely generate a group of rank two and \(s\) is central in \(H_p\) of infinite order.
Set
\[
                  h=4-a-a^{-1}-b-b^{-1}\in\mathbb Z[H_p].
\]
For \(y\in\{1-s,h\}\) there are matrices \(U_y,V_y\) over \(\mathbb F_p[H_p]\) of sizes \(t\times r_y\) and \(r_y\times t\) such that, writing \(\bar y\) for reduction modulo \(p\),
\[
 U_yV_y=\bar y I_t,\qquad
 1\le r_{1-s}=\tfrac12 r_h,\qquad
 r_h\le \min\{120p^{1236},t/p^4\},\qquad t\le12p^{1241}.               \tag{1}
\]
The total number of nonzero coefficients in all four matrices, counted separately for each entry and group element, is at most \(5760p^{3713}\le p^{3714}\).
Left convolution on \(\ell^2(H_p)\) satisfies
\[
      (4-2\sqrt3)I\le\lambda_{H_p}(h)\le(4+2\sqrt3)I.                  \tag{2}
\]
Thus the construction gives two targets, the central binomial \(1-s\) and the positive element \(h\) with bounded inverse in the group von Neumann algebra.

## Argument

### Marked lines with growing matrix size

Use
\[
 g=100,\qquad d=g+3=103,\qquad R=p^5,\qquad Q=p^{12},
 \qquad P=\mathbb F_Q^d,\qquad m=|P|=p^{1236}.
\]
In [MD26b, (4.1) and Table 2, pp. 9–10](../literature/pdf/MD26b.pdf#page=9), the matrix size is fixed at \(100/c\).
We check the construction with \(R\) in its place.
The assumption on \(p\) gives \(R\ge100/c\) and
\[
         Q>\max\{20d,32R^2/c,256R/c,16Rg^2\}.
\]
In particular \(Q/R^2=p^2>32/c\).

We need \(N\ge cm/2\) affine lines \(\ell_i\) with distinct marks \(a_i\in\ell_i\cap S^d\), where \(S\subseteq\mathbb F_Q\) has \(\lfloor Q/(10d)\rfloor\) elements.
For \(z\in P\) let \(I(z)=\{i:z\in\ell_i\setminus\{a_i\}\}\).
We require the bipartite graph joining \(z\) to \(i\in I(z)\) to have girth greater than \(g\), and a set \(E\subseteq P\) with
\[
                |E|\le m/(2R),\qquad |I(z)|\ge4R^2\quad(z\notin E).   \tag{3}
\]

Here is the count from [MD26b, proof of Lemma 4.1, p. 12](../literature/pdf/MD26b.pdf#page=12) with these parameters.
At each of the \(n_0=|S|^d\ge cm\) grid points choose a line independently and uniformly from the \(J=(Q^d-1)/(Q-1)\) directions.
At any fixed \(z\), each mark other than \(z\) contributes an incidence independently with probability \(1/J\).
Since \(Q^{d-1}\le J\le2Q^{d-1}\), the degree has mean \(\mu_z\ge cQ/4>8R^2\) and variance at most \(\mu_z\).
The probability of degree less than \(4R^2\) is at most \(4/\mu_z\le16/(cQ)\) by the second moment about the mean.
The probability that more than \(m/(4R)\) points have such degree is therefore at most \(64R/(cQ)<1/4\).

For a simple cycle of length \(2j\le g\) there are at most \(m^j\) ordered choices of point vertices.
Each consecutive pair of distinct points determines the line of the intervening label, with at most \(Q\) possible marks.
For a valid choice of \(j\) distinct marks the prescribed directions have probability \(J^{-j}\).
The expected number of cycles of this length is at most \(m^jQ^jJ^{-j}\le Q^{2j}\).
Summing over \(2\le j\le g/2\) gives at most \(gQ^g\).
With probability at least \(3/4\) there are at most \(4gQ^g\) such cycles in total, so we can also meet the degree bound just obtained.

Delete all labels on these short cycles.
At most \(4g^2Q^g\) labels are lost and at most \(4g^2Q^{g+1}\) points lie on the deleted lines.
As fractions of \(m\), these bounds are \(4g^2/Q^3\le c/2\) and \(4g^2/Q^2\le1/(4R)\) by the inequalities for \(Q,R\).
Include those points and the original low-degree points in \(E\).
Every other point retains its degree, proving (3) and \(cm/2\le N\le m\) after relabeling the surviving lines.
All choices can be made by finite search.

### The group and the line matrices

For \(z\notin E\) put \(l=|I(z)|\), \(v_l=R+(l\bmod R)\), and \(u_l=(l-(R+1)v_l)/R\).
The last number is an integer at least \(R\), since \(v_l\le2R-1\) and \(l\ge4R^2\).
Partition \(I(z)\) into two blocks with rectangle sizes \(R\times u_l\) and \((R+1)\times v_l\).
For a block \(B\) at \(z_B\) write its label set as \(I_B\) and choose coordinates
\[
 i\longmapsto(\alpha_B(i),\beta_B(i))\in
        (\mathbb Z/s_B\mathbb Z)\times(\mathbb Z/t_B\mathbb Z)
\]
bijectively, with both side lengths at least \(R\).
There are no blocks at points of \(E\).

Form the finite triangle complex \(X\) of [MD26b, (4.3)–(4.5), p. 10](../literature/pdf/MD26b.pdf#page=10).
Its vertices are \(V_u,W_v\) for \(0\le u,v<R\) and one \(O_B\) per block.
Use edges \(x_{iuv}\) from \(V_u\) to \(W_v\) for every \(i,u,v\).
There are edges \(L_{B,u,j}\) from \(O_B\) to \(V_u\) and \(D_{B,v,k}\) from \(O_B\) to \(W_v\), indexed by the residues modulo \(s_B,t_B\), respectively.
For \(i\in I_B\) and each \(u,v\) attach a triangle along
\[
                  L_{B,u,\alpha_B(i)+v}\,x_{iuv}\,
                  D_{B,v,\beta_B(i)+u}^{-1}.                          \tag{4}
\]
The complex is connected, since the \(x\)-edges connect all the tips \(V_u,W_v\), and each \(O_B\) joins them.
Put \(G=\pi_1(X)\), a finitely presented group.
Choose paths \(p_T\) from a common base point to each vertex \(T\).
For an oriented edge \(e\) from \(T\) to \(T'\) write \(g_e=[p_T e p_{T'}^{-1}]\in G\).
Put \(g_{iuv}=g_{x_{iuv}}\) and \(Y_i=(g_{iuv})_{0\le u,v<R}\).

We use [MD26b, Lemmas 5.1–5.2, pp. 12–13](../literature/pdf/MD26b.pdf#page=13) for torsion-freeness of \(G\) and for the free basis
\[
 e_{iuv}=g_{iu0}^{-1}g_{iuv}g_{i0v}^{-1}g_{i00},
                      \qquad 1\le u,v<R,                             \tag{5}
\]
of a subgroup \(F_i\le G\) for each fixed \(i\).
To verify that their geometric argument applies with our \(R\), give each triangle the same hyperbolic right isosceles metric with legs of length three and right angle at \(O_B\).
Use the hypotenuse length on all \(x\)-edges.
At \(O_B\) each pair of an \(L\)-germ and a \(D\)-germ determines just one triangle, with label coordinates \((j-v,k-u)\).
The apex link is complete bipartite with edge lengths \(\pi/2\).
In the link of \(V_u\), send each \(L\)-germ to \(z_B\) and each \(x_{iuv}\)-germ to \(i\).
This map to the incidence graph is locally injective.
At an \(L\)-germ, \(j=\alpha_B(i)+v\bmod s_B\) determines at most one \(v\) since \(s_B\ge R\).
At an \(x\)-germ the label belongs to at most one block at any one point.
The same reasoning at \(W_v\) uses \(t_B\ge R\) and the shift by \(u\).
Thus reduced circuits in either tip link have more than \(g\) edges.
The tip angle \(\theta\) has \(\sin\theta=(\cosh^2 3+1)^{-1/2}>1/12\), so \(g\theta>2\pi\).
These are the link bounds used in Lemma 5.1 for a proper \(\mathrm{CAT}(-1)\) universal cover and torsion-freeness of the deck group.

Moreover a reduced link path between distinct germs of one label \(i\) projects to a nonempty walk from \(i\) back to \(i\) without an internal immediate reversal.
A shortest subwalk of positive length with equal endpoints gives a simple cycle, so such paths also have more than \(g\) edges.
This is the separation in Lemma 5.2 that makes the complete bipartite graph of the \(x_{iuv}\) for one \(i\) injective on fundamental groups.
Indeed reduced paths there are locally geodesic, and their lifts in the universal cover are geodesics.
Using row zero and column zero as a spanning tree gives (5) with base vertex \(W_0\).
No freeness across different \(i\) is required.

### Factorization over the group algebra

Write \(Z_z=\sum_{i\in I(z)}Y_i\).
At a regular point \(z\notin E\), each block contributes an outer product over \(\mathbb F_Q[G]\).
Indeed (4) gives
\[
  \left(\sum_{i\in I_B}Y_i\right)_{uv}
    =\left(\sum_{j\in\mathbb Z/s_B\mathbb Z} g_{L_{B,u,j}}^{-1}\right)
     \left(\sum_{k\in\mathbb Z/t_B\mathbb Z} g_{D_{B,v,k}}\right).
\]
For fixed \(u,v\) the shifted coordinates cover every pair once.
The two blocks give \(Z_z=A_z B_z\) through two columns by concatenation of the left factors and vertical stacking of the right factors.
For \(z\in E\) take \(A_z=Z_z\) and \(B_z=I_R\), using \(R\) columns.
Each entry of either factor has at most \(m\) terms, since both rectangle side lengths and \(|I(z)|\) are at most \(N\le m\).

For each surviving mark \(a_i\), let
\[
 f_i(X)=\prod_{\nu=1}^d\prod_{\sigma\in S\setminus\{a_{i,\nu}\}}
                 \frac{X_\nu-\sigma}{a_{i,\nu}-\sigma}
       \quad\text{over }\mathbb F_Q,\qquad
 f=(f_i)_{1\le i\le N}\quad\text{as a column}.
\]
Each entry of \(ff^{\mathsf T}\) has total degree at most \(2d(|S|-1)<Q-1\).
Its sum on a full affine line is zero.
Indeed the constant term sums to zero because \(Q=0\) in the field.
For any exponent \(1\le j<Q-1\) there is a nonzero field element \(\omega\) with \(\omega^j\ne1\) by the root bound.
Multiplication by \(\omega\) permutes the line parameters and multiplies their \(j\)-th power sum by \(\omega^j\), forcing that sum to vanish.
Since \(f(a_i)\) is coordinate vector \(i\), removing this mark leaves the sum \(-E_{ii}\) of \(ff^{\mathsf T}\) on the punctured line, with \(E_{ii}\) a matrix unit.
Consequently
\[
     \bigoplus_{i=1}^N Y_i
       =-\sum_{z\in P}(f(z)\otimes I_R) A_z B_z
                              (f(z)^{\mathsf T}\otimes I_R).             \tag{6}
\]
To see this entrywise, the scalar coefficient of \(Y_i\) in block \((j,k)\) on the right is
\(-\sum_{z\in\ell_i\setminus\{a_i\}}f_j(z)f_k(z)=\delta_{ij}\delta_{ik}\).
This uses the identities in [MD26b, (4.6)–(4.9), p. 11](../literature/pdf/MD26b.pdf#page=11) directly before mapping into any division ring.

Concatenate the matrices \(-(f(z)\otimes I_R)A_z\) horizontally and stack \(B_z(f(z)^{\mathsf T}\otimes I_R)\) vertically in the same order.
Each entry is a scalar times one original entry, and the number of intermediate coordinates in (6) is
\[
                 w=2(m-|E|)+R|E|\le5m/2.                             \tag{7}
\]
In each \(i\)-block multiply row \(u\) on the left by \(g_{iu0}^{-1}\) and column \(v\) on the right by \(g_{i0v}^{-1}g_{i00}\).
Keep just the rows and columns with \(u,v\ge1\) in each block.
Applying these operations to the corresponding factors gives
\[
        M=A B=\bigoplus_i(e_{iuv})_{1\le u,v<R}
                   \quad\text{over }\mathbb F_Q[G],                   \tag{8}
\]
of size \(n=N(R-1)\) through \(w\) coordinates.
Neither the multiplications by group elements nor the restrictions increase the support of any entry.

### A common multiplier on every line

Begin with \(G\times F(a,b)\times\langle s\rangle\) with \(s\) of infinite order.
For every \(i\) and every \(x\in\{a,b,s\}\) use the subgroup
\[
                  K_{i,x}=F_i\times\langle x,s\rangle .
\]
The second factor is infinite cyclic if \(x=s\) and free abelian of rank two otherwise.
Let \(\chi_i\colon F_i\to\mathbb Z\) send \(e_{iuv}\) to \(\delta_{uv}\), which is possible by (5).
The map
\[
          (f,z)\longmapsto(f,x^{\chi_i(f)}z)
\]
is an automorphism of \(K_{i,x}\), with inverse using \(-\chi_i\).
Adjoin a separate HNN stable letter \(\gamma_{i,x}\) implementing this automorphism, so that
\[
 \gamma_{i,x} e_{iuv}\gamma_{i,x}^{-1}=x^{\delta_{uv}} e_{iuv},
 \qquad [\gamma_{i,x},x]=[\gamma_{i,x},s]=1.                          \tag{9}
\]
Make the finitely many extensions successively.
Each previous group embeds by the [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=23), so all the indicated subgroups remain available.
There is no torsion at any stage.
Indeed, in an HNN extension choose a reduced representative minimizing the number of stable letters within a conjugacy class.
If this number is positive, a Britton reduction across two consecutive copies would give a shorter conjugate by cyclic permutation and reduction.
Thus all positive powers retain stable letters and are nontrivial.
Finite-order elements would be conjugate into the previous group, which is torsion-free by induction.
The resulting group \(H_p\) is finitely presented since the base has a finite presentation and each associated subgroup is finitely generated.
It contains the asserted direct product and \(s\) commutes with every generator.

For \(x\in\{a,b,s\}\) put \(\Gamma_x=\bigoplus_i\gamma_{i,x}I_{R-1}\) and let \(\Delta\) be the diagonal matrix with entries \(e_{iuu}\) in the order of (8).
Then (9) changes only the diagonal entries of \(M\), multiplying each by \(x\).
It follows in \(\mathbb F_Q[H_p]\) that
\[
       (1-x)I_n=(M-\Gamma_x M\Gamma_x^{-1})\Delta^{-1}
          =\begin{pmatrix}A&-\Gamma_x A\end{pmatrix}
             \begin{pmatrix}B\\ B\Gamma_x^{-1}\end{pmatrix}\Delta^{-1}. \tag{10}
\]
In particular the inverse of \(\Delta\) involves only group elements.
The left side is scalar because every line uses the same \(x\).
The \(i\)-th conjugating letter need act as prescribed only on \(F_i\), because the matrix before conjugation is block diagonal.
Equation (10) uses \(2w\) intermediate coordinates, with each entry of both factors still supported on at most \(m\) elements.

### Dimensions, supports and the positive target

Use the regular representation of \(\mathbb F_Q\) on its twelve-dimensional \(\mathbb F_p\)-space.
Replace a coefficient \(c'\) times a group element \(g'\) by the matrix of multiplication by \(c'\) times \(g'I_{12}\).
This is a ring homomorphism since the matrices over \(\mathbb F_p\) representing field elements commute with all \(g'I_{12}\).
Applied entrywise to the two factors in (10), it multiplies both dimensions by twelve and leaves each new entry supported inside the old support.
Denote the expanded factors by \(P_x,Q_x\), so that
\[
             P_x Q_x=(1-x)I_t,\qquad
             t=12N(R-1),\qquad r_{1-s}=24w.
\]
Use \(P_s,Q_s\) for the first pair in (1).
For the second use
\[
             U_h=\begin{pmatrix}(1-a^{-1})P_a&(1-b^{-1})P_b\end{pmatrix},
             \qquad V_h=\begin{pmatrix}Q_a\\ Q_b\end{pmatrix}.
\]
Their product is \(\bar h I_t\) because \((1-x^{-1})(1-x)=2-x-x^{-1}\).
We obtain \(r_h=48w\le120m\), \(t\le12mR\) and
\[
        \frac{t}{r_h}\ge\frac{c(R-1)}{20}\ge p^4
\]
by \(N\ge cm/2\) and \(cp\ge100\).
Every entry of \(U_h\) has support at most \(2m\), and every entry of the other three matrices has support at most \(m\).
The total coefficient count is at most
\[
         2t r_{1-s}m+3t r_h m=4t r_h m
             \le5760m^3 R=5760p^{3713}.
\]
The same bound holds for the number of terms in these expansions before collecting equal group elements.

Finally, the sum of the four left translations by \(a,b\) and their inverses is the adjacency operator of a four-regular tree on each right coset of \(F(a,b)\).
The [tree form estimate in C64](Yin_C_A0064_v1.md#the-row-map-and-its-kernel) bounds the absolute adjacency form by \(2\sqrt3\) times the squared norm.
Indeed, orient the tree toward an end and use
\(2|uv|\le |u|^2/\sqrt3+\sqrt3|v|^2\) on each edge with parent value \(u\) and child value \(v\).
Each vertex occurs three times as a parent and once as a child.
Summation on finitely supported vectors and passage to the closure prove (2).

The use of the free pair avoids an obstruction for a fixed integral Laurent polynomial in \(s\).
If \(q(s)I_t\) factors modulo \(p\) through fewer than \(t\) coordinates, augmentation gives \(q(1)=0\bmod p\) by ordinary matrix rank.
If this holds for infinitely many primes with the same \(q\), then \(q(1)=0\) in \(\mathbb Z\).
The normalized indicators of \(\{1,s,\ldots,s^{j-1}\}\) are unit vectors on which \(1-s\) tends to zero in norm.
Since \(1-s\) divides \(q(s)\), the convolution operator of \(q(s)\) cannot have a bounded inverse either.

## Sources and scope

The delegated researcher developed this argument for Yin on 13 December 2026 UTC.
The [fixed edition of MD26b](../audits/literature/MD26b/readme.md#yin) is Mghirbi and Douglas, arXiv:2611.36189v1.
The proof uses the marked-line construction, triangulation and interpolation of §§4.1–4.4, and the diagonal modification of §2.1, (2.3)–(2.4).
The argument above checks the parameter change, retains the rectangular factors and gives the common multipliers separately.
We accept the geometric conclusions of Lemmas 5.1–5.2 at the link and metric hypotheses checked above.
The relevant arguments on pp. 5 and 9–13 were read directly, including the link and free subgroup proofs.
The underlying general results in metric geometry cited there and the Lean development were not independently audited.
The [earlier reading of Appendix B](../audits/literature/MD26b/Yin_U001.md#shear-rank) concerns a different use of the diagonal modification.

We accept the HNN normal form and base embedding in Diekert and Weiß, [arXiv:1307.8297v3, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii), pp. 22–25](../literature/pdf/DW13--arxiv-v3.pdf#page=22) at statement level.
The relevant passages were checked for applicability, without a separate audit of the general normal form theorem.
The target estimate uses the elementary free subgroup calculation of C64, which we have included for convenience.
The modular identities leave the simultaneous integral construction and the determinant estimate to a separate argument.

## Current assessment

[Selected decision](#decision-reviewed-torsion-free-factorizations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:09 |
| status | open |
| reason | The quantitative argument and the two common targets await independent mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous modular factorizations with polynomial dimensions and coefficient counts, the central binomial and the boundedly invertible free group target. |
| argument | [Argument](#argument) | Marked lines, the group algebra factors, the common HNN multipliers, scalar restriction and the operator bounds. |
| dependency | [MD26b geometry](../literature/pdf/MD26b.pdf#page=13) | ArXiv v1, Lemmas 5.1–5.2 for the triangle complex with the verified link bounds, giving torsion-freeness and a free basis on each line. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | DW13, arXiv v3, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii) for each successive extension. |
| support | [Marked lines and interpolation](../literature/pdf/MD26b.pdf#page=10) | MD26b, §§4.1–4.4, pp. 9–12, for the construction and count adapted to growing matrix size. |
| support | [Diagonal conjugation](../literature/pdf/MD26b.pdf#page=5) | MD26b, (2.3)–(2.4) for the change of the diagonal, implemented here with the same multiplier for all lines. |
| support | [Tree form estimate](Yin_C_A0064_v1.md#the-row-map-and-its-kernel) | The adjacency bound for the regular representation of a rank-two free subgroup used in (2). |

### Decision reviewed-torsion-free-factorizations

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:19 |
| status | proved |
| reason | The quantitative marked-line construction gives the factorization in the group algebra itself. The free subgroups allow a common target on all lines and the free-group estimate gives the asserted operator bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous modular factorizations with polynomial dimensions and coefficient counts, the central binomial and the boundedly invertible free group target. |
| argument | [Argument](#argument) | Marked lines, the group algebra factors, the common HNN multipliers, scalar restriction and the operator bounds. |
| dependency | [MD26b geometry](../literature/pdf/MD26b.pdf#page=13) | ArXiv v1, Lemmas 5.1–5.2 for the triangle complex with the verified link bounds, giving torsion-freeness and a free basis on each line. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | DW13, arXiv v3, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii) for each successive extension. |
| support | [Marked lines and interpolation](../literature/pdf/MD26b.pdf#page=10) | MD26b, §§4.1–4.4, pp. 9–12, for the construction and count adapted to growing matrix size. |
| support | [Diagonal conjugation](../literature/pdf/MD26b.pdf#page=5) | MD26b, (2.3)–(2.4) for the change of the diagonal, implemented here with the same multiplier for all lines. |
| support | [Tree form estimate](Yin_C_A0064_v1.md#the-row-map-and-its-kernel) | The adjacency bound for the regular representation of a rank-two free subgroup used in (2). |
| review | [Independent finding R421](../audits/reviews/Yin_R_A0421_v1.md#modular-factorizations) | Full proof including the changed parameters, both geometric inputs of MD26b, conjugations, dimensions and coefficient counts. |
