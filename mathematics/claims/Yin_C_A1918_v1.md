---
author: Yin
---

# A tensor intersection bound with a matrix size bound on just one side

The finite boundary test in [C541](Yin_C_A0541_v1.md#a-finite-dimensional-test-for-free-intersections) uses a free product of the two sets of variables.
For a spatial tensor product the same exclusion holds when just one side can be represented up to small rank error using uniformly bounded matrix sizes over a commutative algebra.
The other side can vary arbitrarily.
We allow a positive diagonal intersection and test a gap from that diagonal in each row.

I obtained the estimate on 26 December 2026 UTC for Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
It addresses the [last comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison).
The argument uses polynomial separation before integration and bounds the number of exceptions at each point before averaging over the first factor.
For attribution of the coloring results proved here see [Ramsey, Section I, Theorems A and B](../audits/literature/Ram30/readme.md#yin), pp. 264 and 267.

## Statement

Let \(k,d\ge1\) be integers and \(0<\eta\le k\).
For \(1\le i,j\le n\) take projections
\[
             P_i\in M_k(M_i),\qquad Q_j\in M_k(N_j)
\]
for von Neumann algebras with faithful normal tracial states.
Use the spatial tensor product with product state and sum the trace on the \(k\) coordinates.
In \(M_k(M_i\bar\otimes N_j)\) put
\[
                       b_{ij}=\mathrm t(P_i^{12}\wedge Q_j^{13}),
\]
where the superscripts place the two projections on the common matrix coordinate and their respective separate factors.

For each \(i\) allow \(M_i\) to be embedded trace preservingly and normally into a larger finite tracial algebra.
Suppose in this algebra there is a projection \(P_i'\) with
\[
                      \operatorname{rk}(P_i-P_i')\le\eta/4
\]
in summed trace, whose entries lie in a common unital tracial subalgebra for this \(i\) of the form
\[
                \bigoplus_{s=1}^d L^\infty(\Omega_{i,s})\bar\otimes M_s(\mathbb C).
\]
Here zero summands are allowed and the trace integrates the normalized matrix traces against measures of total mass one across the summands.
Assume
\[
                    b_{ij}\ge b_{ii}+\eta\qquad(i\ne j).            \tag{1}
\]
Then \(n\) is bounded in terms of \(k,d,\eta\) alone.

In particular it suffices to have such a matrix description exactly on central summands of total trace at least \(1-\eta/(4k)\) in each first factor, using zero on the rest.
The analogous assertion with the factors interchanged tests gaps from the diagonal in each column.
In a putative infinite array with zero diagonal and uniform positive off-diagonal gap, either side can admit the indicated approximations at any given \(d\) at only boundedly many indices.
Thus a reduction of the ordinary commuting-site problem to matrices of unbounded sizes alone would not meet this test.

## Argument

### Passing to a probability on finite matrices

Embedding either factor does not change meet traces, by normality and spectral calculus.
For two projections \(P,P'\) in the same algebra, intersect \(P\wedge Q\) with the kernel of \(P-P'\).
The dimension lost is at most \(\operatorname{rk}(P-P')\) by polar decomposition of the restriction, and the remaining space lies in \(P'\wedge Q\).
Reversing the roles gives the absolute bound for the difference of the two meet traces.
On adding a separate tensor factor the rank of the difference stays the same.
Thus after replacing \(P_i\) by \(P_i'\) the gap is at least \(\eta/2\).
Use \(b'_{ij}\) for the new entries.

For each row there is now a probability law \(\mu_i\) on the disjoint union of the spaces of scalar \(ks\)-square projections for \(1\le s\le d\).
At a point \(x\) of size \(ks\) write
\[
           b_j(x)=s^{-1}\operatorname{null}
                            \big((I-x)+(I-Q_j^{13})\big).           \tag{2}
\]
Use the trace summed on \(ks\) coordinates over \(N_j\), with the identities on the missing factors understood.
Then \(0\le b_j(x)\le k\) and \(b'_{ij}=\int b_j(x)\,d\mu_i(x)\).
Indeed the positive sum has kernel the intersection, and the fiber formula follows by taking the trace of continuous functions converging boundedly to the kernel indicator.
For continuous functions it follows by polynomial approximation and tensor independence.
This justifies measurability and the formula without any countability condition on the second algebra.

### Finite lists of tests

Choose an integer \(m\) with \(h=k/m<\eta/8\).
For fixed \(s\) and \(1\le l\le m\), the condition \(b_j(x)\ge lh\) is the upper rank test at \(s(k-lh)\) for the affine matrix in (2).
By [C541, uniform separation](Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations), with tolerance \(s h\), there is a subspace \(V_{j,s,l}\) of scalar polynomials of bounded degree whose common zero test \(Z_{j,s,l}\) satisfies
\[
          \{b_j(x)\ge lh\}\subseteq Z_{j,s,l}
                          \subseteq\{b_j(x)\ge (l-1)h\}.
\]
Apply that argument on all complex matrix entries before restricting to the projections.
Each polynomial space is a subspace of a vector space of dimension at most \(D=D(k,d,\eta)\), by the finite number of sizes and levels.
Put \(g_j(x)=h\sum_l\mathbf1_{Z_{j,s,l}}(x)\) on size \(ks\).
The inclusions give \(|g_j(x)-b_j(x)|\le h\), even without assuming nested zero sets.
Consequently
\[
                  \int(g_j-g_i)\,d\mu_i\ge\eta/2-2h>\eta/4
                         \qquad (i\ne j).                          \tag{3}
\]

### Counting at one point

For any prescribed \(L>D+1\), if \(n\) is sufficiently large in terms of \(L,D,m,d\), one can thin the indices to a set \(I\) of \(L\) such that, for every \(s,l\), the dimensions
\[
                      \dim\sum_{j\in J} V_{j,s,l}
\]
are constant on \(r\)-element subsets \(J\subseteq I\) for each \(1\le r\le D+1\).
Indeed color those subsets by the finite vector of dimensions and apply the finite Ramsey argument successively for the indicated sizes.
For completeness, on the natural numbers an infinite homogeneous set for a fixed subset size is obtained by induction.
The singleton assertion is pigeonhole.
Keep a first element and thin the later elements to make the colors of sets containing it constant there by induction on the remaining size.
Repeat on the nested tails, then retain first elements carrying the same resulting color.
For the finite assertion, bad colorings on arbitrarily large initial segments would give an infinite bad coloring by successively fixing restrictions to each finite initial segment along infinite subsequences.
This proves the required finite choice, including the use of several subset sizes by successive thinning.

Fix \(s,l\) and include dimension zero for the empty sum.
Some consecutive dimensions coincide at \(r,r+1\) with \(0\le r\le D\).
Thus the sum for any \(r\)-element subset of \(I\) already contains every subspace in the list, by adjoining one index at a time to that same subset.
At a point \(x\) the evaluation functional therefore either kills every subspace in this list or kills fewer than \(r\) of them.
In particular, for \(i\in I\),
\[
                  \sum_{j\in I\setminus\{i\}}
                       (g_j(x)-g_i(x))\le h m D=kD .
\]
This holds because a level where \(i\) passes contributes no positive difference, and at every other level at most \(D\) indices pass.
The bound is simultaneous for the possible sizes of \(x\).
Integrate against \(\mu_i\) and use (3).
It follows that \((L-1)\eta/4\le kD\), a contradiction for a fixed sufficiently large \(L\).
This proves the bound for (1).

The [free case of C541](Yin_C_A0541_v1.md#a-finite-dimensional-test-for-free-intersections) does not require the matrix size hypothesis.
The present proof gives no bounded degree for the tests in (2) as \(s\) tends to infinity, and does not settle the tensor problem for two unrestricted tracial factors.

## Current assessment

[Selected decision](#decision-reviewed-tensor-intersections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:29 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform array bound for spatial products, approximation in summed rank on one side and the consequences for the two margins. |
| argument | [Argument](#argument) | Fiber calculation, degree separation, quantized diagonal gaps and simultaneous counting via finite colorings. |
| dependency | [C541](Yin_C_A0541_v1.md#decision-reviewed-central-descent) | Uniform polynomial separation at an upper rank threshold and the scope of comparison with the free intersection test. |

### Decision reviewed-tensor-intersections

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:36 |
| status | proved |
| reason | I accept the bound with a fixed size bound on the matrix fibers approximating one side in summed rank. The argument allows arbitrary opposite factors and a gap above a positive diagonal. It leaves two unrestricted sides open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform array bound for spatial products, approximation in summed rank on one side and the consequences for the two margins. |
| argument | [Argument](#argument) | Fiber calculation, degree separation, quantized diagonal gaps and simultaneous counting via finite colorings. |
| dependency | [C541](Yin_C_A0541_v1.md#decision-reviewed-central-descent) | Uniform polynomial separation at an upper rank threshold and the scope of comparison with the free intersection test. |
| review | [R1883](../audits/reviews/Yin_R_A1883_v1.md#finding) | Independent verification of the full statement and proof, including the C541 degree bound, trace normalization, finite colorings, integration and the two margins. |
