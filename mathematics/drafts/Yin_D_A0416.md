---
author: Yin
---

# How much arithmetic and real control on finite rows can coexist with the entire logarithmic loss?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), test the suggested use of congruence information from earlier integer rows in [C2858](../claims/Yin_C_A2858_v1.md#statement).
The two-role incidence matrix of [C2608](../claims/Yin_C_A2608_v1.md#two-roles-of-the-tree-boundary) already makes every finite selection of rows independent modulo every prime, while preserving the original real loss.
For the present question one also wants an integral solution with controlled size, control of the real finite-section singular values, and the full comparison after taking the past first.

Use the complete bipartite graph with \(r\) row types and \(k=r+1\) column types.
Put a distinct free letter in each position of its \(r\)-by-\(k\) matrix \(D\).
Its regular incidence graph is a forest.
In each component root at a column.
Except at the root a column has \(r-1\) child rows, each giving \(k-1\) new columns.
For a positive integer group matrix \(A\) in an independent group factor put
\[
                         H=D^*D\otimes I+I\otimes A .
\]
As in [C1417](../claims/Yin_C_A1417_v1.md#statement) there is one copy of the input law on the incidence kernel.
Splitting \(D^*\) according to parents and children gives a gap of at least \(\sqrt{k-1}-\sqrt{r-1}\) in singular values when the tree is directed toward an end.
On finite vectors the opposite comparison works for \(D\) in exponent \(1<p<1+\log(r-1)/\log(k-1)\) since
\[
     \|Df\|_p\ge\left((r-1)^{1/p}-(k-1)^{1-1/p}\right)\|f\|_p .
\]
Use the column on the parent side of each row for the first term.
The comparison with the two-norm on \(O(rN)\) output sites gives, by positivity, a lower bound \(cN^{-(2/p-1)}\) on every \(N\)-column restriction of \(H\), even its principal compression.
The exponent can be prescribed arbitrarily small before choosing \(r\).

For an integral left inverse, fix the finite set of occupied tree columns with arbitrary values in the other group factor.
To recover \(f_v\) choose a child row with fewest occupied descendants, then a column \(w\) among its children with fewest.
If the children of that row form \(C\), and the children of the other rows below \(w\) form \(U\), then
\[
    f_v=(Hf)_w-\sum_{z\in C} f_z-
                    (A+(r-1)I) f_w-\sum_{z\in U} f_z .
\]
For \(N_v\) occupied columns at or below \(v\), the total count over \(C\) is at most \(N_v/(r-1)\), and \(N_w\le N_v/((r-1)(k-1))\).
For \(1/2<\alpha<1\) use the inductive bound \(2N_v^\alpha\) on the coefficient sum of each recovery row, omitting unoccupied sites.
By concavity the sum of the three contributions divided by \(2N_v^\alpha\) is bounded by
\[
  \frac{(k-1)^{1-\alpha}}{(r-1)^\alpha}
       +\frac{\|A\|_1+r-1}{((r-1)(k-1))^\alpha}
       +((r-1)(k-1))^{1-2\alpha},
\]
less than \(1/2\) for sufficiently large \(r\).
Only the chosen \(w\) requires a multiplication by \(A\), so the degree in \(A\) is at most logarithmic in \(N\).
The selected output labels for different \(v\) are distinct.
For a lower bound take \(A=0\) and a truncated radial flow on a ball, splitting the negative parent value equally among all \(k-1\) children.
This requires a coefficient sum of order \(N^{\log(k-1)/\log((r-1)(k-1))}\) at the root.
Check how closely this exponent can be attained, and whether an arbitrary incidence with nonzero kernel forces a square root lower bound.

Test next whether negative logarithms can be carried at arbitrarily small real finite-row exponent and with controlled integer solutions at the same time as \(H\equiv I\bmod b\) for any prescribed fixed \(b\), using [C2013](../claims/Yin_C_A2013_v1.md#statement).
The row restriction indexed by an earlier finite set then has every possible tuple of residues even while real prediction of the root can cost an arbitrarily large logarithm.
The weighted all-prime Gram sum of [C1203](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) takes place on a different finite lattice, so its possible losses remain to be tested.

## A signed right inverse on the whole configuration space

A different elimination gives disjoint preimages with coefficients in \(\{0,\pm1\}\).
Introduce an intermediate variable \(z=D f\) on row vertices.
The column equation at \(v\) is
\[
           \sum_{u\sim v} z_u=y_v-A f_v
\]
and the row equation at \(u\) is \(\sum_{v\sim u} f_v=z_u\).
Root each component at a column and set its \(f\) to zero.
At every column send the terms of \(y_v-Af_v-z_{\rm parent}\) to **distinct** child rows, one signed group letter per copy of each entry.
At every row send the two terms of \(z_u-f_{\rm parent}\) to distinct child columns.
All unused children receive zero.
Use enough children for the lists in each original type.
These rules give a signed right inverse \(R\) on all configurations with at most one nonzero entry per row.
They do not commute with the free group action.
On finite row sets of \(H\), read the input columns touching those rows only, and restrict right hand sides to that finite set.
This is already a finite integral right inverse with at most one signed entry per row.

One can also limit each of its column sizes to \(O(N^{1/2+\epsilon})\), where \(N\) is the number of tested rows, by choosing the earlier destinations according to the test.
Give weight one to each tree column where an input is read, and count the total below each vertex.
For each type route each list to children with least descendant weights.
Write \(d=r-1,\ e=k-1,\ M=\|A\|_1,\ a=d-M-1,\ b=e-1,\ \alpha=1/2+\epsilon<1\).
A routed child uses at most the parent weight divided by \(a\) below a column, or \(b\) below a row.
For each copy at a nonroot column its uses are at most \(M\) routed row children and one column grandchild via each row child's equation.
The sum of their weights to power \(\alpha\) divided by that power at the given column is at most \(M a^{-\alpha}+d^{1-\alpha} b^{-\alpha}\).
A row copy goes to a single routed column child and one row grandchild via each column child's equation, costing at most \(b^{-\alpha}+e^{1-\alpha}a^{-\alpha}\).
These numbers are below \(1/2\) for large \(r\).
Counting the original copy at any tested column, induction gives at most twice the starting weight to power \(\alpha\) in tested copies.
For a given nonzero coefficient only a single translation in the old group is used at each step, and there is no duplication along that translation.
This bounds the size even when many original group sites are used at a given tree column.
The real and finite-integer scales are therefore independent up to the stated exponents.
A bounded integral section on full configurations supplies no equivariant selection of those sections.
