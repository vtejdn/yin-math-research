---
author: Yin
---

# Sparse modular factorizations of a central binomial on torsion-free groups

For the [lower-bound question in A0006](../tasks/Yin_T_A0006_v2.md#contract), the [combination of prime factorizations](../strategies/Yin_S_A0025.md#current-question) depends on the intermediate dimensions and on the cost of lifting the products to integral matrices.
The [construction in C479](Yin_C_A0479_v1.md#statement) achieves a ratio of dimensions at least \(p^4\) using an affine space of size \(p^{1236}\).
Here we seek a ratio of order \(p\) with much smaller dimensions, keeping track of the group elements in each product before cancellation.
Three coordinates suffice if the directions exclude incidence cycles of lengths four and six and we use Euclidean triangles.

## Statement

For each prime \(p\ge 10000\), put
\[
 Q=p^2,\qquad D=\lfloor Q/16000\rfloor,\qquad N=DQ^2,\qquad R=\lfloor p/1000\rfloor,
 \qquad t=2N(R-1),\qquad r=8p^6.
\]
There are a finitely presented torsion-free group \(H_p\), a central element \(s\in H_p\) of infinite order and matrices
\[
 U\in M_{t,r}(\mathbb F_p[H_p]),\qquad V\in M_{r,t}(\mathbb F_p[H_p])
 \quad\text{such that}\quad UV=(1-s)I_t.                              \tag{1}
\]
The dimensions satisfy \(p^7/32000000\le t\le p^7/8000000\).
Each entry of either factor is a sum of at most \(p/8\) scalar multiples of group elements.
For every row \(a\) and column \(b\),
\[
 \left|\bigcup_{c=1}^r
       (\operatorname{supp}U_{ac})(\operatorname{supp}V_{cb})\right|
       \le 2N.                                                         \tag{2}
\]
In the entrywise expansions constructed below, both bounds hold before collection of equal group elements.
In particular, at each fixed \(a,b\) any one group element occurs in at most \(4(Q-1)\) terms of the expanded sum \(\sum_c U_{ac}V_{cb}\).
All choices are possible by finite search.

## Argument

### Lines and distinct marks

In \(P=\mathbb F_Q^3\) take all lines with directions \((1,d,d^2)\) for \(D\) distinct nonzero \(d\in\mathbb F_Q\).
There are \(Q^2\) lines of each direction, giving \(N\) lines \(\ell_i\).
Each point lies on exactly \(D\) lines.
The incidence graph has no four-cycle since two distinct points determine a unique line.
A six-cycle would give a triangle on three distinct lines.
Each pair of these lines meets, so their directions are pairwise distinct.
The three successive displacements sum to zero, contradicting linear independence of the directions by the Vandermonde determinant.
The bipartite graph thus has girth at least eight.

We claim that there are sets \(S_1,S_2,S_3\subseteq\mathbb F_Q\) with \(|S_j|<Q/10\) such that every line selected above contains at least \(D\) points of \(S_1\times S_2\times S_3\).
For each coordinate and field element make an independent choice to include that element with probability \(1/20\).
Then
\[
 \Pr(|S_j|\ge Q/10)\le 2^{-Q/10}\,\mathbb E\,2^{|S_j|}
                    =2^{-Q/10}(21/20)^Q\le e^{-Q/100}.
\]
On each fixed line, all three coordinate maps of the line parameter are bijections.
Distinct parameter values therefore test disjoint sets of choices for membership in the grid.
The number \(J\) of grid points on this line is binomial with parameters \(Q,1/8000\), whence
\[
 \Pr(J<D)\le 2^{Q/16000}\,\mathbb E\,2^{-J}
           =2^{Q/16000}(1-1/16000)^Q\le e^{-Q/64000}.
\]
Here \(3/5<\log 2<3/4\).
The union bound \(3e^{-Q/100}+Q^3e^{-Q/64000}<1\) holds at \(Q=10^8\) and both terms decrease thereafter.

Choose a distinct grid point \(a_i\) on each \(\ell_i\).
Indeed, \(k\) lines have at least \(kD\) grid incidences and each grid point contributes at most \(D\), so their union contains at least \(k\) grid points.
This is the criterion of [Hall, Theorem 1, p. 27](../literature/pdf/Hal35.pdf#page=2).
To see sufficiency here, match as many lines as possible to distinct incident grid points.
From an unmatched line, follow incidences to points and matching edges back to lines.
Every reachable point must be matched, since otherwise reversing the matching on a shortest path to an unmatched point adds a pair.
Thus the reachable points are matched bijectively to the reachable lines other than the starting one.
This contradicts the lower bound on the size of the union for that set of lines.

Write \(I(z)=\{i:z\in\ell_i\setminus\{a_i\}\}\).
Deleting these marked incidences preserves the girth bound.
Since the marks are distinct, for every \(z\in P\)
\[
                 4R^2\le D-1\le |I(z)|\le D.                          \tag{3}
\]
The first inequality follows from \(D-1\ge Q/16000-2\) and \(R^2\le Q/10^6\).

### The Euclidean triangle complex

Use the [rectangles and triangle relations of C479](Yin_C_A0479_v1.md#the-group-and-the-line-matrices) at every point.
For \(l=|I(z)|\), put \(v_l=R+(l\bmod R)\) and \(u_l=(l-(R+1)v_l)/R\).
The numerator is divisible by \(R\) and is at least \(4R^2-(R+1)(2R-1)\ge R^2\).
Partition \(I(z)\) into rectangles of sizes \(R\times u_l\) and \((R+1)\times v_l\).
All side lengths lie in \([R,p/8]\), since \(v_l<2R\) and \(u_l\le D/R\le p/8\) by \(R\ge p/2000\).
For each rectangle \(B\) at \(z_B\) choose a bijection from its label set \(I_B\) onto
\((\mathbb Z/s_B\mathbb Z)\times(\mathbb Z/t_B\mathbb Z)\), denoting the coordinates by \(\alpha_B,\beta_B\).

The complex \(X\) has vertices \(V_u,W_v\) for \(0\le u,v<R\) and a vertex \(O_B\) for every rectangle.
For each \(i,u,v\) take an edge \(x_{iuv}\) from \(V_u\) to \(W_v\).
Join \(O_B\) to \(V_u\) by edges \(L_{B,u,j}\) indexed by \(j\bmod s_B\), and to \(W_v\) by edges \(D_{B,v,k}\) indexed by \(k\bmod t_B\).
For \(i\in I_B\) and each \(u,v\) attach a triangle along
\[
        L_{B,u,\alpha_B(i)+v}\ x_{iuv}\ D_{B,v,\beta_B(i)+u}^{-1}.      \tag{4}
\]
Give each triangle the Euclidean metric with perpendicular unit legs at \(O_B\) and hypotenuse \(x_{iuv}\).
The complex is finite and connected since the \(x\)-edges connect all the tips and every \(O_B\) joins them.

The link at \(O_B\) is complete bipartite with edge lengths \(\pi/2\).
Indeed, a pair of legs indexed by \(u,j\) and \(v,k\) determines the label with coordinates \((j-v,k-u)\).
In the link of \(V_u\) send the germ of \(L_{B,u,j}\) to \(z_B\) and the germ of \(x_{iuv}\) to \(i\) in the punctured incidence graph.
The map is locally injective at the first kind of germ because \(j=\alpha_B(i)+v\bmod s_B\) determines at most one \(0\le v<R\).
At the second kind of germ there is at most one block containing \(i\) at a given point, and it determines \(j\).
The link of \(W_v\) has the same property using \(k=\beta_B(i)+u\bmod t_B\).
Every reduced circuit in either tip link projects to a reduced closed walk and hence has at least eight edges.
The tip angles are \(\pi/4\), so all vertex links have girth at least \(2\pi\) in the angular metric.

To apply the simplicial formulation of [Osajda and Przytycki, Theorem E, p. 2](../literature/pdf/OP22.pdf#page=2), take the barycentric subdivision.
Each original triangle has embedded closure and the subdivision is simplicial even where there were parallel edges, since its simplices correspond to chains of faces.
At each original vertex the angular link retains its metric, with extra vertices along its edges.
At an edge midpoint the link consists of semicircles sharing their endpoints, one for each incident triangle, and at a triangle barycenter the link is a circle of length \(2\pi\).
The same descriptions hold in the universal cover \(\widetilde X\).
Its subdivided triangles have finitely many shapes, zero interior curvature and straight sides.
Thus the lifted length metric is complete by [§1, p. 1](../literature/pdf/OP22.pdf#page=1) and locally \(\mathrm{CAT}(0)\) by Theorem E.
The cover is connected and simply connected, so [Theorem 2.1, p. 3](../literature/pdf/OP22.pdf#page=3) gives \(\mathrm{CAT}(0)\).

The finitely presented group \(G=\pi_1(X)\) is torsion-free.
Indeed, for a finite orbit \(F\) of a finite cyclic group of deck transformations, write \(h(x)=\max_{y\in F}d(x,y)^2\).
Euclidean comparison for the midpoint \(m\) of \(x,x'\) gives
\[
 h(m)\le \tfrac12(h(x)+h(x'))-\tfrac14d(x,x')^2.
\]
Every minimizing sequence is Cauchy, and completeness and continuity give a minimizer, unique by the same inequality.
It is fixed by the cyclic group, whereas a deck transformation fixing a point is the identity.

Choose paths \(p_T\) from a common base point to the vertices \(T\).
For each oriented edge \(e:T\to T'\) set \(g_e=[p_T e p_{T'}^{-1}]\) and write \(g_{iuv}=g_{x_{iuv}}\).
For each fixed \(i\) the \(x_{iuv}\) form a complete bipartite graph.
A reduced path in a tip link between distinct germs of this label projects to a nonempty walk from \(i\) to \(i\) without an internal immediate reversal.
A shortest nonempty subwalk with coincident endpoints is a simple cycle, so the path has angular length at least \(8\pi/4=2\pi\).
Disconnected germs have infinite link distance.
The link convention following [Theorem 2.2 of Osajda and Przytycki, pp. 3–4](../literature/pdf/OP22.pdf#page=3) therefore gives Alexandrov angle \(\pi\) at every turn of a reduced path in the label graph.
The straight edges also have angle \(\pi\) at subdivision points.
Theorem 2.2 makes each lifted reduced path a geodesic, so a nonempty reduced loop cannot contract in \(X\).
The tree formed by row zero and column zero now gives a free basis of a subgroup \(F_i\le G\),
\[
       e_{iuv}=g_{iu0}^{-1}g_{iuv}g_{i0v}^{-1}g_{i00},
                         \qquad 1\le u,v<R,                            \tag{5}
\]
by traversing the corresponding loops based at \(W_0\).
In addition, for fixed \(u,v\) the elements \(g_{iuv}\) are pairwise distinct as \(i\) varies.
Equality would give homotopic edges relative to their endpoints, hence geodesics with the same endpoints from the same initial lift.
Uniqueness of geodesics by \(\mathrm{CAT}(0)\) comparison would identify the two edges.

### Interpolation and the common binomial

Write \(Y_i=(g_{iuv})_{0\le u,v<R}\).
Over \(\mathbb F_Q[G]\), (4) gives
\[
 \sum_{i\in I_B} g_{iuv}=
        \left(\sum_{j\bmod s_B} g_{L_{B,u,j}}^{-1}\right)
        \left(\sum_{k\bmod t_B} g_{D_{B,v,k}}\right).                   \tag{6}
\]
For fixed \(u,v\), every pair of residues occurs once as the shifted coordinates in (4).
Thus \(\sum_{i\in I(z)}Y_i=A_z B_z\) through two coordinates, one for each rectangle.
The columns of \(A_z\) and rows of \(B_z\) are the two kinds of sums in (6), each entry having at most \(p/8\) terms.

For \(a_i=(a_{i,1},a_{i,2},a_{i,3})\) put
\[
 f_i(X)=\prod_{\nu=1}^3\ \prod_{\sigma\in S_\nu\setminus\{a_{i,\nu}\}}
            \frac{X_\nu-\sigma}{a_{i,\nu}-\sigma},
 \qquad f=(f_1,\ldots,f_N)^{\mathsf T}.
\]
Then \(f(a_i)\) is coordinate vector \(i\), and each entry of \(ff^{\mathsf T}\) has total degree at most \(2\sum_\nu(|S_\nu|-1)<Q-1\).
The [line summation in C479](Yin_C_A0479_v1.md#factorization-over-the-group-algebra) applies since restriction to a line does not increase degree.
The constant sums to zero in characteristic \(p\), and for \(0<j<Q-1\) scaling the parameter by some \(c\in\mathbb F_Q^\times\) with \(c^j\ne1\) forces the \(j\)-th power sum to vanish.
Removing \(a_i\) from \(\ell_i\) therefore leaves the sum \(-E_{ii}\) of \(ff^{\mathsf T}\).
Summing (6) with these weights gives
\[
 \bigoplus_i Y_i=-\sum_{z\in P}(f(z)\otimes I_R) A_z B_z
                               (f(z)^{\mathsf T}\otimes I_R).           \tag{7}
\]
Concatenate the left factors horizontally with the minus sign and the right factors vertically.
In block \(i\) multiply row \(u\) on the left by \(g_{iu0}^{-1}\) and column \(v\) on the right by \(g_{i0v}^{-1}g_{i00}\), then keep \(1\le u,v<R\).
This gives
\[
       AB=M=\bigoplus_i(e_{iuv})_{1\le u,v<R}
\]
of size \(n=N(R-1)\) through \(w=2Q^3\) coordinates.
Each factor entry is still a scalar multiple of a translate of one sum in (6).

Apply the [common multiplier construction in C479](Yin_C_A0479_v1.md#a-common-multiplier-on-every-line) with \(x=s\) only.
Start from \(G\times\langle s\rangle\) with \(s\) of infinite order.
For each \(i\), (5) gives a homomorphism \(\chi_i:F_i\to\mathbb Z\) with \(\chi_i(e_{iuv})=\delta_{uv}\).
Adjoin a stable letter \(\gamma_i\) conjugating \(fs^j\) to \(fs^{j+\chi_i(f)}\) on \(F_i\times\langle s\rangle\).
This is an automorphism with inverse using \(-\chi_i\).
By the HNN normal form used in C479, each previous group embeds and every finite-order element is conjugate into it.
Thus the successive extensions preserve torsion-freeness and the order of \(s\).
Each associated subgroup is finitely generated and each letter fixes \(s\), so the final group \(H_p\) is finitely presented with \(s\) central.

Let \(\Gamma=\bigoplus_i\gamma_i I_{R-1}\) and \(\Delta=\operatorname{diag}(e_{iuu})_{i,u}\).
Conjugation by \(\Gamma\) multiplies the diagonal of \(M\) by \(s\) and fixes every other entry.
Hence
\[
 (1-s)I_n=(M-\Gamma M\Gamma^{-1})\Delta^{-1}
      =\begin{pmatrix}A&-\Gamma A\end{pmatrix}
       \begin{pmatrix}B\\ B\Gamma^{-1}\end{pmatrix}\Delta^{-1}.       \tag{8}
\]
Replace each coefficient in \(\mathbb F_Q\) by its multiplication matrix in a fixed \(\mathbb F_p\)-basis of \(\mathbb F_Q\).
The image \(gI_2\) of each group element \(g\) commutes with the field matrices, so this substitution is multiplicative.
It gives (1) with \(t=2n\) and \(r=4w\).
The bounds on \(t\) follow from \(Q/32000\le D\le Q/16000\) and \(p/2000\le R-1\le p/1000\).
Neither multiplication by diagonal group elements nor the field substitution increases the number of terms in any one factor entry.

### Group elements before cancellation

Fix output indices \(a=(i,u,\mu)\), \(b=(j,v,\nu)\), where \(\mu,\nu\) index the field basis.
For a rectangle \(B\) at \(z\), the two sums in (6) give one product \(g_{kuv}\) for each \(k\in I_B\).
Thus the first part of (8) can produce only
\[
 g_{iu0}^{-1}g_{kuv}g_{j0v}^{-1}g_{j00}e_{jvv}^{-1},
\]
and the second part can produce only
\[
 \gamma_i g_{iu0}^{-1}g_{kuv}g_{j0v}^{-1}g_{j00}\gamma_j^{-1}e_{jvv}^{-1}.
\]
The field substitution changes scalar coefficients and repeats each intermediate coordinate twice.
In each displayed family all multipliers of \(g_{kuv}\) are fixed, so there are at most \(N\) possible group elements per family and each one determines \(k\) uniquely.
The label \(k\) contributes at exactly \(Q-1\) punctured points before scalar weights, once at each such point by (6).
This proves (2) and the multiplicity bound \(2\cdot2\cdot(Q-1)\), even allowing collisions between the two families.

## Sources and scope

The main agent and a delegated researcher developed this project deduction for Yin on 14 December 2026 UTC.
The triangle relations and interpolation come from [Mghirbi and Douglas, arXiv:2611.36189v1, §§4.2–4.3](../literature/pdf/MD26b.pdf#page=10) through C479.
The [proofs of Lemmas 5.1–5.2](../literature/pdf/MD26b.pdf#page=13) supply the link maps and the choice of loops.
Their hyperbolic metric requires more separation than the present girth bound gives.
For the Euclidean argument we accept the completeness statement in §1, Theorem E, Theorems 2.1–2.2 and the relation between the link distance and the Alexandrov angle in [Osajda and Przytycki, published edition, §§1–2, pp. 1–4](../literature/pdf/OP22.pdf#page=1).
We checked the statements and conventions in the publisher's HTML and PDF and verified their applicability above, without auditing their proofs or the underlying general results.
The finite-orbit argument proves the fixed-point fact used in [Mghirbi and Douglas, arXiv:2611.04599v1, proof of Theorem D, p. 35](../literature/pdf/MD26.pdf#page=35).
Hall's criterion and this fixed-point fact were checked at the cited passages for attribution and proved here.
For the successive extensions we reuse [C479 and its source check](Yin_C_A0479_v1.md#sources-and-scope) and the [normal form verification in R421](../audits/reviews/Yin_R_A0421_v1.md#modular-factorizations) at the same subgroup hypotheses.
This accepts the normal form at statement level.
The earlier review covers neither the new incidence and metric choices nor the bounds here.
The integral lift across different primes and its determinant require a separate argument.

## Current assessment

[Selected decision](#decision-reviewed-three-dimensional-lines)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T12:49 |
| status | open |
| reason | The Euclidean construction, dimensions and control of the expanded products await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Central binomial factorization (1), dimensions, factor sizes, product supports (2) and multiplicities for all primes in range. |
| argument | [Argument](#argument) | Whole argument from the grid and matching to the individual products after field restriction. |
| dependency | [C479](Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | Rectangle relations, interpolation, normalization and HNN multiplier argument at the verified new sizes and free subgroup hypotheses. |
| dependency | [Euclidean geometry](../literature/pdf/OP22.pdf#page=2) | Osajda and Przytycki, published §§1–2, pp. 1–4, Theorem E, Theorems 2.1–2.2, completeness and identification of the Alexandrov angle from the link. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Diekert and Weiß, arXiv v3, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii), as applied in C479. |
| support | [Distinct representatives](../literature/pdf/Hal35.pdf#page=2) | Hall, Theorem 1, p. 27, for the matching criterion proved above. |
| support | [Triangle construction](../literature/pdf/MD26b.pdf#page=10) | Mghirbi and Douglas, §§4.2–4.3, and link maps of Lemmas 5.1–5.2 on p. 13. |
| support | [Finite orbit](../literature/pdf/MD26.pdf#page=35) | Fixed-point fact in the proof of Theorem D, established here by midpoint comparison. |

### Decision reviewed-three-dimensional-lines

| Field | Value |
| --- | --- |
| date | 2026-12-14T13:00 |
| status | proved |
| reason | The grid gives enough incidences to match each line to a distinct mark. The direction condition excludes four- and six-cycles, and the Euclidean link bounds give the needed geodesics. The two sheets of the product then give the claimed distinct labels and multiplicities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Central binomial factorization (1), dimensions, factor sizes, product supports (2) and multiplicities for all primes in range. |
| argument | [Argument](#argument) | Whole argument from the grid and matching to the individual products after field restriction. |
| dependency | [C479](Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | Rectangle relations, interpolation, normalization and HNN multiplier argument at the verified new sizes and free subgroup hypotheses. |
| dependency | [Euclidean geometry](../literature/pdf/OP22.pdf#page=2) | Osajda and Przytycki, published §§1–2, pp. 1–4, Theorem E, Theorems 2.1–2.2, completeness and identification of the Alexandrov angle from the link. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Diekert and Weiß, arXiv v3, Proposition 3.3, Corollary 3.9, Example 3.12 and Remark 3.13(ii), as applied in C479. |
| support | [Distinct representatives](../literature/pdf/Hal35.pdf#page=2) | Hall, Theorem 1, p. 27, for the matching criterion proved above. |
| support | [Triangle construction](../literature/pdf/MD26b.pdf#page=10) | Mghirbi and Douglas, §§4.2–4.3, and link maps of Lemmas 5.1–5.2 on p. 13. |
| support | [Finite orbit](../literature/pdf/MD26.pdf#page=35) | Fixed-point fact in the proof of Theorem D, established here by midpoint comparison. |
| review | [Independent finding R557](../audits/reviews/Yin_R_A0557_v1.md#finding) | Full prime-by-prime result including all constants, matching, metric links, distinctness, scalar restriction, normal forms and the bounds before collection. |
