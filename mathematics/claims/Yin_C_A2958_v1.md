---
author: Yin
---

# Prescribed logarithmic singular values for all nonidentity translations by the same similarity

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested the size dependence of the pair estimates on 1 January 2027 UTC.
The construction uses sparse lists from C1222 and a change to the cubic construction of C1484.
It keeps every pair estimate of C2956 and simultaneous integral left inverses on finite columns.
The examples require growing sizes.

## Statement

### Two lists

For a boundedly invertible matrix \(Z\) of size \(m\) over a group von Neumann algebra, let \(w^+_{Z,L,D}\) and \(w^-_{Z,L,D}\) denote the decreasing rearrangements of \(L^{-1}\log^+|Z|\) and \(L^{-1}\log^-|Z|\), in trace units \(D\).
Here \(L>0\), \(1\le D\le m\) is an integer, the trace \(\mathrm t\) is summed on diagonals, and
\[
  \log^\pm x=\max(0,\pm\log x),\qquad
  |\{u:w^+_{Z,L,D}(u)>a\}|
      = D^{-1}\mathrm t\mathbf1_{(e^{aL},\infty)}(|Z|)\quad(a\ge0).
\]
Extend the lists by zero to the whole positive half-line.
The negative list is the one in [C1222 (1)](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace).

Fix a rational \(1\le p_0<2\), integers \(g\ge4,\ N\ge1\) and \(\eta=10^{-10}\).
One can fix a finitely presented torsion-free group \(\Delta\) on four letters \(a,b_1,c,d\), with every proper subset freely generating, containing the marked table of [C2951](Yin_C_A2951_v1.md#a-fixed-table-of-products) and satisfying the short word and matrix tests of [C2929](Yin_C_A2929_v1.md#matrix-tests) at \(N\).
For **every** nonnegative decreasing \(f\in L^1(0,\infty)\) and all sufficiently large real \(L\) one can choose \(D\) and an integral matrix \(Y\) of size \(m\) with
\[
     L\le D\le m=L^{O(1)},\qquad m/(DL)=O(L^{-\eta/2}),
\]
so the following hold.

1. \(Y\) is the biadjacency of a simple connected cubic bipartite graph of girth at least \(g\) with connected regular cover, using only the four positive letters and the identity.
   For both \(Z=Y,Y^*\), the operator \(Z\) is boundedly invertible on Hilbert space, and
   \[
        \|Z\|\le3-\delta_g,\qquad
          Z^*Z+s^{-1}Z^*Zs\ge\delta_g I \qquad(e\ne s\in\Delta).       \tag{1}
   \]
   The constant \(\delta_g>0\) depends only on \(g\).
   The square selections satisfy all the estimates and finite tests in [C2956 (4)](Yin_C_A2956_v1.md#the-changed-graph).
   Every finite column restriction of \(Z\) has an integral left inverse, with all touched rows kept.
   On each \(\ell^p\), \(1\le p\le p_0\), there is a bounded linear left inverse with a bound depending only on \(g,N,p_0\).
   The Hilbert space inverse norms need not be uniformly bounded.
2. On these **same** matrices
   \[
   \begin{split}
       \max_{Z=Y,Y^*}\|w^-_{Z,L,D}-f\|_1 &\longrightarrow0,\\
       \sup_{\substack{Z=Y,Y^*,\ s\in\Delta\setminus\{e\}\\
                            \epsilon\in\{+,-\}}}
              \|w^\epsilon_{ZsZ^{-1},L,D}-f\|_1&\longrightarrow0 .
   \end{split}                                                       \tag{2}
   \]
   Thus the similarities give group representations with both prescribed lists simultaneously for all nonidentity elements.
   The two errors are \(O_f(L^{-\eta/2})\) for bounded step functions of compact support with finitely many steps, allowing dependence on the fixed parameters.
3. With the omitted-zero convention,
   \[
      \frac{-\mathcal P(Y)}{DL}\longrightarrow\int f,\qquad
      \frac{\mathcal P(Y)}m\le-m^\gamma
                 \quad\text{for some }\gamma>0\text{ if }f\ne0       \tag{3}
   \]
   for all sufficiently large \(L\) in the inequality.
   For the element \(\zeta\) in the fixed table, the limiting difference in [C2951 (8)](Yin_C_A2951_v1.md#comparing-the-volumes) is \(-\mathcal P(Y)/m+O(1)\), with an absolute error, and likewise for the adjoint.

### Growing girth and free comparisons

The same construction can instead take \(g\ge c\log m\) and \(N\ge m^\kappa\) for some \(c,\kappa>0\) depending on the fixed data and \(f\), for all sufficiently large \(L\).
The group may then vary with \(N\), but for each \(N\) it is fixed by the same rule independently of the pencil.
In this version the gap and coefficient bounds in part 1 use the actual \(g,N\) at each size.
The conclusions (2) and (3) and the asserted step function rates are unchanged.
One may also grow just \(g\), keeping the group fixed.
Whenever \(g\) grows in this way, the weak limit of adjacency in trace units \(2m\) is the cubic tree law, with log integral \(\tfrac12\log(4/3)\).

## Argument

### Keeping a fixed marking

Use [C1222 (2)–(3)](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) with its fixed finitely presented torsion-free group \(V_*\) and a fixed generating pair.
For the given \(f,L\) this gives a boundedly invertible pencil \(T\) of size \(M\), with at most three signed occurrences per row and per column, using only the two marks and the identity.
Take \(D\) there, which satisfies \(D\ge L\) by [the choice of the trace unit](Yin_C_A1222_v1.md#prescribing-all-depths-together), namely \(D=n\lceil L\rceil\) in that notation.
We have
\[
           M=L^{O(1)},\qquad \frac{M}{DL}=O_f(L^{-\eta}),\qquad
                       \|w^-_{T,L,D}-f\|_1\longrightarrow0.          \tag{4}
\]

First take the direct product with the fixed finitely presented torsion-free table group of C2951.
Use [C2955 (1)](Yin_C_A2955_v1.md#law-and-inverses) on \(T\) with \(b=3\) and this \(p_0\).
Use the actual occurrences and the unmodified input in that formula.
In particular there is no position padding or further multiplier on \(T\).
The resulting \(H\) is boundedly invertible and adds no negative logarithms to the law.
It has at most a fixed number of terms in every row and column and its size is a fixed multiple of \(M\).
Both orientations have the integral finite-column property and bounded left inverses on the indicated coefficient spaces.

The product group \(Q\) so far is independent of \(M,f,L\).
Mark all generators in the product and \(\zeta\) in the table subgroup.
In addition mark the finite list of all possible labels of \(H\).
This list is fixed since the tree terms have the form \(a_{ij}^{-1}a_{ij'}w^\epsilon\) with \(\epsilon=0,1,-1\), and the input contributes only the two marks and the identity.
Use [C2929](Yin_C_A2929_v1.md#marking-and-lengths) with this one list, \(\epsilon=1/2\) in its length formula, the indicated choice of \(\lambda\), and two letters on each side.
This fixes \(\Delta\) with all the claimed properties, retaining the two direct factors and all regular input laws.
Every needed label has a positive word of length \(O(N+1)\), with the implicit constant independent of the pencil.

### Size and norms

Use [the signed occurrences and paths of C2930](Yin_C_A2930_v1.md#signed-occurrences-and-positive-paths), including the canceling pairs for connectivity and for all four letters.
The matrix degrees in the signed list remain bounded by a fixed constant.
Split high degrees in parallel rounds as in [C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths).
The number of rounds is bounded, the number of new variables is \(O(M)\) and the splitting changes and inverses have bounded row and column sums by the fixed degree bound.
The subsequent positive paths cost \(O(N+1)\) variables per edge and use identity matching pivots.
For a path with \(h\) new pairs the triangular internal matrix with diagonal identities and unitary superdiagonal entries has inverse given by the finite geometric sum of \(h\) terms.
Each row and column of this inverse has coefficient sum at most \(h\).
Simultaneously eliminating the paths uses two block shears and the internal diagonal block, with the connecting maps having absolute degree bounds.
Thus each change and its inverse has row and column sums at most a fixed power of \(C(N+1)\).
This gives a connected cover with degrees two and three.

Apply [C2956](Yin_C_A2956_v1.md#the-changed-graph), using the free pairs of [C2953](Yin_C_A2953_v1.md#commutators), and write \(l=l_g\) as in C2954.
We obtain
\[
 \begin{split}
         M&\le m\le C M(N+1)(l+1),\\
         Y&=U(H\oplus I)V,\qquad
       \log K\le C\big((l+1)^2+\log(N+1)\big),                      \tag{5}
 \end{split}
\]
where \(K\ge1\) bounds the row and column sums of the \(\ell^1\) entry norms of \(U,V\) and their inverses.
This proves the graph, bounded invertibility and pair estimates.
The integral finite-column property passes through all inclusions by right cosets, the changes with integral unit pivots by invertibility over every prime field, and the final two completions by C2956.
The coefficient bounds on the changes apply on every \(\ell^p\) by the row and column sum estimate.
Composition with the direct sums of the left inverses of \(H,H^*\) gives the assertions on the coefficient spaces.

### The two scales

Use \(N,g\) fixed, or allow either or both to vary by taking respectively
\[
      N=\lfloor L^{\eta/8}\rfloor,\qquad
      g=\lfloor c_0\log L\rfloor
\]
for a sufficiently small absolute \(c_0>0\), once \(L\) is large enough.
By [C2954 (1)](Yin_C_A2954_v1.md#statement) choose \(c_0\) so that \(l+1=O(L^{\eta/8})\).
Thus \(m=L^{O(1)}\) and
\[
                  \frac{m(1+\log K)}{DL}=O_f(L^{-\eta/2})
\]
by (4) and (5).
The polynomial upper bound gives both asserted lower bounds in terms of \(m\) when the respective parameters grow.

The [two-sided singular comparison](Yin_C_A1483_v1.md#matrix-comparison) pairs the singular values in decreasing order with logarithms differing by at most \(2\log K\) in (5).
The negative part is one-Lipschitz, and the stabilization adds only zero depths.
Thus
\[
             \|w^-_{Y,L,D}-w^-_{T,L,D}\|_1
                         \le 2m\log K/(DL).
\]
The law for \(Y^*\) is identical.
This proves the first assertion of (2) and the step function rate by C1222.
The positive logarithm contributes at most \(m\log3\), so integrating the negative list gives the limit in (3).
For \(f\ne0\) this gives the inequality in (3) since \(DL/m\ge c_f L^{\eta/2}\) and \(m\) is polynomially bounded.
For growing girth the statement on the weak limit is [C1484 (3)](Yin_C_A1484_v1.md#the-common-local-law).

### All group elements at once

In [the comparison of C2953](Yin_C_A2953_v1.md#uniform-tails-and-comparison-with-the-inverse), the only inputs needed for the estimate \(\log18\) are \(\|Z\|\le3\) and an injective square selection of the pair with nonnegative logarithm.
Both hold here for each \(s\ne e\) by C2956.
Since \(Z\) is boundedly invertible, the positive matrix in that comparison is \(|Z|\), with no kernel correction.
Conjugation by the polar unitary carries \(|Z|s|Z|^{-1}\) to \(ZsZ^{-1}\).
Also \(|Z^{-1}|\) has the law of \(|Z|^{-1}\).
Consequently
\[
            \|w^+_{ZsZ^{-1},L,D}-w^-_{Z,L,D}\|_1
                                   \le \frac{m\log18}{DL}.            \tag{6}
\]
Indeed the area between the decreasing functions is the integral of the lengths of the symmetric differences of their superlevel sets.
These are differences of initial intervals, so their lengths are the absolute differences of the two tail counts divided by \(D\), with thresholds scaled by \(L\).
This gives [the integral of C1312](Yin_C_A1312_v1.md#rows-columns-and-parts) divided by \(DL\).
Apply (6) at \(s^{-1}\) for the other list, since the two similar operators are inverses.
This proves (2) uniformly.

Finally the Gram matrix of each stack dominates that of its square selection, hence has nonnegative full logarithm by spectral comparison.
This supplies C2951 (5) at \(s=\zeta\).
The averaged regular term on the right of C2951 (8) lies between \(-(\log2)/2\) and \((\log 10)/2\) by \(\|Z\|\le3\).
This proves the assertion about the difference, taking that limit separately for each matrix before varying its size.
At fixed \(g,N\) no subpower upper bound in \(m\) on this limiting difference can hold for all the examples even with the uniform gaps and coefficient estimates of part 1.
The argument gives no counterexample at bounded size and coefficient sum.

## Current assessment

[Selected decision](#decision-reviewed-all-elements)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:55 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both rescaled logarithmic lists at all nonidentity elements under one similarity and the same result with the adjoint, uniform pair gaps at fixed girth and growing losses on sparse invertibles. |
| argument | [Argument](#argument) | One fixed marking, bounded degree changes, quantitative size and norm estimates at both scales, the absolute tail comparison and the error on a fixed table. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible pencils with arbitrary limiting logarithmic lists and a power saving in the size. |
| dependency | [C2955](Yin_C_A2955_v1.md#decision-reviewed-tree-extension) | The unmodified tree extension at a fixed degree bound, with exact retention of the singular law as a summand. |
| dependency | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | Positive words on a fixed list and comparison ranges. |
| dependency | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Signed occurrences with positive paths at variable word length. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Parallel degree splittings and two-sided comparison of singular values. |
| dependency | [C2953](Yin_C_A2953_v1.md#decision-reviewed-square-selections) | Free pairs and comparison of the inverse tails with those of conjugated elements. |
| dependency | [C2956](Yin_C_A2956_v1.md#decision-reviewed-pair-gaps) | Bounded changes, graph, finite-column property, uniform pair bounds and square selection. |
| dependency | [C2954](Yin_C_A2954_v1.md#decision-reviewed-circle-block) | Exponential upper bound on the size of the block. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Positive logarithmic tail distance. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The fixed table and limiting relative volume formula. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Weak local limit and tree logarithm, and the earlier transport of sparse lists. |

### Decision reviewed-all-elements

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:04 |
| status | proved |
| reason | The fixed occurrence list keeps the four-generator group independent of the desired law. R2948 verifies the estimates at growing girth and comparison range, the normalization by the trace unit and the uniform comparison for all nonidentity elements. The growing size prevents a conclusion at bounded complexity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both rescaled logarithmic lists at all nonidentity elements under one similarity and the same result with the adjoint, uniform pair gaps at fixed girth and growing losses on sparse invertibles. |
| argument | [Argument](#argument) | One fixed marking, bounded degree changes, quantitative size and norm estimates at both scales, the absolute tail comparison and the error on a fixed table. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible pencils with arbitrary limiting logarithmic lists and a power saving in the size. |
| dependency | [C2955](Yin_C_A2955_v1.md#decision-reviewed-tree-extension) | The unmodified tree extension at a fixed degree bound, with exact retention of the singular law as a summand. |
| dependency | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | Positive words on a fixed list and comparison ranges. |
| dependency | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | Signed occurrences with positive paths at variable word length. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Parallel degree splittings and two-sided comparison of singular values. |
| dependency | [C2953](Yin_C_A2953_v1.md#decision-reviewed-square-selections) | Free pairs and comparison of the inverse tails with those of conjugated elements. |
| dependency | [C2956](Yin_C_A2956_v1.md#decision-reviewed-pair-gaps) | Bounded changes, graph, finite-column property, uniform pair bounds and square selection. |
| dependency | [C2954](Yin_C_A2954_v1.md#decision-reviewed-circle-block) | Exponential upper bound on the size of the block. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Positive logarithmic tail distance. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The fixed table and limiting relative volume formula. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Weak local limit and tree logarithm, and the earlier transport of sparse lists. |
| review | [R2948](../audits/reviews/Yin_R_A2948_v1.md#finding) | Independent review of the entire statement and argument, including fixed parameters, their growth options, all translations and the limiting volume comparison. |
