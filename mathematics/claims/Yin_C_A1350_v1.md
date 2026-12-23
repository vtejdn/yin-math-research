---
author: Yin
---

# Comparing subgroup metrics when each coordinate has its own base point

Let groups act on metric spaces and restrict the available group labels to those moving a base point by bounded distances along a sequence.
In a matrix one can give each coordinate a different base point.
An entry from \(b\) to \(a\) then uses labels carrying the point of \(b\) within bounded distance of the point of \(a\).
We prove agreement of the ordered volume maximizers for a subgroup under rank, logarithmic and subgroup intersection tests on a group of copies.
The metric over the subgroup can couple all the coordinates, even those between which no allowed group label exists.

I developed this comparison on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It adapts the [permutation argument of C1346](Yin_C_A1346_v1.md#passing-to-the-copies-and-back) using [the moving ring identification of C1349](Yin_C_A1349_v1.md#group-and-ring).
The different points will arise from different representatives of vertices in a tree.

## Statement

### Allowed labels at a list of points

At sites \(j\) let \(H_j\le J_j\) be discrete groups with an isometric action of \(J_j\) on a nonempty metric space \(X_j\).
Let
\[
                        \Omega_j=*_{H_j,\,i\ge1} (J_j)_i
\]
act through the fold onto \(J_j\), identified with the first copy.
Use the left regular representations and group traces summed on matrix diagonals.
Use a nonprincipal ultrafilter \(\omega\) on the positive integers and the convex subgroup \(L\subseteq\mathbb R^\omega\), scalar field \(E\) and map \(\iota\) of [C1349](Yin_C_A1349_v1.md#scalar-field), with \(L\) proper.
In particular \(E\) satisfies C1349 (1).
All ultraproducts are modulo equality on a set in \(\omega\).
Use \(A\) for any of the three group sequences and \(A^\omega=\prod_\omega A_j\).

For sequences \(x,y\) of points put
\[
       D_A(y,x)=\{g\in A^\omega:
              d_j(y_j,g_jx_j)\text{ is bounded on a set in }\omega\},
               \qquad K_A(x)=D_A(x,x).
\]
Here \(d_j\) is the distance on \(X_j\).
Given a finite list \(x_1,\ldots,x_n\) of such sequences, use on entry \(ab\) the space
\[
       \begin{cases}
           t\,\mathscr R_{K_A(x_b)}&
                      \text{if }t\in D_A(x_a,x_b)\text{ exists},\\
           0&\text{otherwise},
       \end{cases}                                                   \tag{1}
\]
where the sequence ring is generated as in C1349 from \(E\) and \(K_A(x_b)\).
Use the analogous convention for rectangular matrices between two lists.
Two indices are equivalent if such a \(t\) exists between them.
A trial for \(A\) is a sequence of orthogonal projections on this list with entries as in (1).

### Hypotheses and agreement

Assume a common positive integer denominator for all complex group ring matrix ranks on the \(\Omega_j\).
For every \(x\) suppose the following.

1. For \(K=K_\Omega(x)\) the hypothesis [C1349 (2)](Yin_C_A1349_v1.md#group-and-ring) holds at the sites \(\Omega_j\).
   This is the lower bound by finitely many real polynomial values for each polynomial matrix on a list of labels in \(K\).
2. In \(U_K=L^0(\mathcal N(K))\) use the ordinary \(*\)-regular closure \(R_K\) of \(\mathbb C K\).
   Suppose
   \[
                         R_K\cap U_{K_H(x)}=R_{K_H(x)}.             \tag{2}
   \]
   For instance this holds by [C399 v4, conclusion 3](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) when \(K\) belongs to its class \(\mathcal B\) with finite rank denominator.

Then (1) is independent of choices and gives a unital star ring on each list, with the corresponding rectangular operations including relative inverses.
For each of \(H,J,\Omega\) these trials satisfy [C1344](Yin_C_A1344_v1.md#ordered-volumes).
Every rectangular matrix \(T\) as in (1) represented by bounded operators at the individual sites has a kernel trial, and its omitted logarithms are finite on a set in \(\omega\) with zero class modulo \(L\).
Thus the measurement estimate of C1344 applies.
In every size, for **any** sequence of positive metrics over \(\mathcal N(H_j)\) satisfying the upper and lower bounds of C1344, the largest maximizing projections of [C1344 (1)](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) for \(H,J,\Omega\) are the same at every parameter.

In fact the entries in (1) for \(\Omega\) fixed by all sequences of finite permutations of the copies are exactly the entries for \(H\).
Here the permutations may depend on \(j\) and their supports need not have uniformly bounded cardinality.

## Argument

### Changing points within a class

The isometric action gives
\[
      D_A(z,y)D_A(y,x)\subseteq D_A(z,x),\qquad
                   D_A(y,x)^{-1}=D_A(x,y)
\]
by the triangle inequality and inversion.
Thus \(K_A(x)\) is a subgroup, the index relation is an equivalence and \(D_A(y,x)\), if nonempty, is a right translate \(K_A(y)t\) and a left translate \(t K_A(x)\).
Conjugation by \(t\) identifies the two subgroups and their sequence rings, using the actual conjugations at the sites.
This proves independence of the choice in (1).

Within each equivalence class choose a reference point sequence \(x\) on the list, and \(r_a\in D_A(x_a,x)\) for each index of the class.
The entry space within it becomes
\[
                        r_a\mathscr R_{K_A(x)} r_b^{-1}.            \tag{3}
\]
After conjugating by a diagonal unitary the whole ring is a direct sum of matrix rings over the individual sequence rings.
For rectangular operations make the choices on the combined list of inputs and outputs.
This proves the ring assertions.
Any prescribed division of the indices into blocks gives the corresponding block sign symmetries.
The block diagonal trials are precisely the direct sums from the sublists.
This holds whether or not the blocks split the equivalence classes.

For \(J,H\) the rank and lower bound hypotheses of C1349 hold by inclusion into \(\Omega\), with the original traces by [coset decomposition](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The sequence rings with labels restricted to any of these subgroups give the same operators after those inclusions.
Thus (3) and [C1349](Yin_C_A1349_v1.md#group-and-ring) give the projection dimensions on a fixed list in the common denominator lattice.
The projections of meets and joins and the kernel of \(T\) are available by matrix relative inversion.
Every indicated bounded measurement has finite logarithms of zero class on the required set, since unitary changes preserve the positive singular values and finite direct sums add the logarithms.
The addition map on two trials has the same positive singular values as the row of their projections.
This proves the assertions concerning C1344.

### The fixed entries

For \(\Omega\) put \(P=\Omega^\omega\) and use (3).
Replace each entry there by
\[
               r_a Y r_b^{-1}\ \longmapsto\
                        r_a\Phi_{K_\Omega(x)}(Y)r_b^{-1}\in U_P ,    \tag{4}
\]
with zero entries carried to zero.
This is an injective ring map into matrices over the **ordinary** affiliated algebra of the discrete group \(P\), by [C1349 (3)](Yin_C_A1349_v1.md#group-and-ring).
There is no use of a tracial ultraproduct or any assumption of a rank denominator for \(P\).

Any sequence \(\sigma\) of finite permutations of the copies preserves the fold at each site.
It preserves each \(K_\Omega(x)\) and each \(D_\Omega(x_a,x_b)\).
The map (4) intertwines the action, since \(r_a^{-1}\sigma(r_a)\in K_\Omega(x)\) for every \(a\) and C1349 intertwines the automorphism on that subgroup.
The same formula (4) can use \(x_b\) as the reference and \(r_b=1\), by the conjugation isomorphism for the change of reference.
Indeed the graph systems in C1349 use precisely the same scalar map and conjugate group labels before and after the change.
Changing \(r_a\) by a right factor in the reference subgroup also leaves the formula unchanged.

Every member of \(P\setminus H^\omega\) has infinite orbit under these permutations.
At each site where it lies outside \(H_j\), its reduced word uses a nonempty finite set of copy indices.
Move that set to pairwise disjoint sets by a countable list of finite permutations chosen at that site.
The resulting words are distinct by [amalgam normal form as in C399 v4](Yin_C_A0399_v4.md#the-iteration).
This distinguishes every pair in the ultraproduct.
Consequently any fixed affiliated entry in \(U_P\) belongs to \(U_{H^\omega}\).
Indeed its bounded transform \(z(1+z^*z)^{-1/2}\) in the ordinary affiliated algebra is fixed because these group automorphisms preserve the involution.
The Fourier coefficients of the transform are constant on the orbits and square summable, so vanish outside \(H^\omega\).
The transform thus lies in \(\mathcal N(H^\omega)\), and its inverse transform is affiliated there by [C158 v3 (3)](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
This uses the involution on the **target** side only.

Take a nonzero fixed entry, with image \(Z\) under (4).
Using reference \(x_b\) we have \(Z\in r_a R_{K_\Omega(x_b)}\).
Its bounded transform has Fourier support contained in \(r_a K_\Omega(x_b)\), since the initial group factor is unitary.
The support is nonempty and also contained in \(H^\omega\).
Choose \(t\) in the intersection.
Then \(t\in D_H(x_a,x_b)\) and
\[
        t^{-1}Z\in R_{K_\Omega(x_b)}\cap U_{H^\omega}
              =R_{K_\Omega(x_b)}\cap U_{K_H(x_b)}
              =R_{K_H(x_b)} .
\]
The first equality uses the affiliated subgroup intersection of C158 v3, and the second is (2).
By the restriction in C1349 the original entry now belongs to \(t\mathscr R_{K_H(x_b)}\).
Conversely all entries for \(H\) are fixed at the sites, proving the fixed entry assertion.

For a metric over \(\mathcal N(H_j)\) each of the permutations acts on the trials for \(\Omega\) preserving the dimensions and the actual compressed logarithms at the sites.
Thus [C1344](Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) fixes the largest maximizer.
This is equality for each sequence of permutations separately.
The preceding argument puts it in the trials for \(H\).
Since the objectives are unchanged on passing through the intermediate trials for \(J\), this proves agreement.

## Current assessment

[Selected decision](#decision-reviewed-point-subgroups)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:28 |
| status | open |
| reason | The comparison with different points on the input list and the moving permutation argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entry spaces (1), ring and measurement properties, fixed entries and agreement under (2). |
| argument | [Argument](#argument) | Transport on an equivalence class, identification (4), moving permutations, coset supports and the common maximizer. |
| dependency | [C1349](Yin_C_A1349_v1.md#statement) | Subgroup isomorphisms by transport of systems, ranks and logarithmic bounds. |
| dependency | [C1344](Yin_C_A1344_v1.md#statement) | Ordered volume measurements and largest maximizing projections. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces and preservation of the affiliated operations. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-iteration) | Permutations of copies and ordinary subgroup intersection for the example following (2). |
| dependency | [C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Affiliated subgroup intersections via the bounded transform. |
| support | [C1346](Yin_C_A1346_v1.md#passing-to-the-copies-and-back) | Fixed group comparison by copies. |

### Decision reviewed-point-subgroups

| Field | Value |
| --- | --- |
| date | 2026-12-23T02:32 |
| status | proved |
| reason | I accept the proof of the entry description and measurement bounds. The moving permutations force the maximizing trials into the subgroup even when the metric couples distinct classes of coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entry spaces (1), ring and measurement properties, fixed entries and agreement under (2). |
| argument | [Argument](#argument) | Transport on an equivalence class, identification (4), moving permutations, coset supports and the common maximizer. |
| dependency | [C1349](Yin_C_A1349_v1.md#statement) | Subgroup isomorphisms by transport of systems, ranks and logarithmic bounds. |
| dependency | [C1344](Yin_C_A1344_v1.md#statement) | Ordered volume measurements and largest maximizing projections. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces and preservation of the affiliated operations. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-iteration) | Permutations of copies and ordinary subgroup intersection for the example following (2). |
| dependency | [C158 v3](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Affiliated subgroup intersections via the bounded transform. |
| support | [C1346](Yin_C_A1346_v1.md#passing-to-the-copies-and-back) | Fixed group comparison by copies. |
| review | [R1305](../audits/reviews/Yin_R_A1305_v1.md#finding) | Independent verification of the full statement and argument, including conjugation between different point subgroups and the target-side bounded transform. |
