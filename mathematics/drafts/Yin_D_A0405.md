---
author: Yin
---

# Logarithmic comparison on arbitrary finite column supports by successive heights

For A0006 v2 on S49, C2841 descends finite relations through an infinite cyclic quotient.
Aim for a quantitative comparison of the entire column volume, uniform in all coefficients in any finite tracial von Neumann algebra, including its dimension.
This could remove the finite-model restriction on permuted locally indicable amenable groups in C2840 (1).

Let \(A\) be a matrix with arbitrary bounded operator coefficients at a fixed finite set of group labels in a locally indicable group.
For each scalar input \(i\) keep a finite set \(S_i\) of positions and all outputs reached from these.
Let \(B\) be this full rectangular expansion.
Put \(C=\epsilon A\) for the augmentation, assumed bounded below, and \(n_i=|S_i|\).
Seek
\[
     \ell(B)\ \ge\ F(C,n)-K,\qquad
     F(C,n)=\sum_{k\ge1}\ell(C|_{\{i:n_i\ge k\}})
\]
using full column logarithmic volume.
The constant depends only on the finite labels and sets.
For an equal set \(S\) this gives \(|S|\ell(C)-K\).

First prove it on the integers.
For level \(k\) choose a fresh circle point \(z_k\), and linearly combine the rows by evaluation there.
Compress that block to the range of the polynomial submatrix on the input set \(I_k=\{i:n_i\ge k\}\).
In column \(i\) pass to coordinates by evaluation at its first \(n_i\) points, possible generically by a generalized Vandermonde determinant on \(S_i\).
The resulting square matrix is lower block triangular.
Contributions to level \(k\) from \(i\notin I_k\) depend only on earlier levels.
The diagonal volumes are exactly those of \(A(z_k)|_{I_k}\).
The row compression costs a fixed norm constant and the column change contributes the logs of the Vandermonde determinants.
Integrate in the points.
The mean Vandermonde logarithms are nonnegative by the integer leading coefficient.
For the diagonal blocks use the Laurent polynomial circle comparison of C468 against the value at one.
Handle unbounded inverses of diagonal factors by regularizing first or using the determinant-class triangular rule.
Alternatively add a small identity block before starting.

For arbitrary locally indicable groups normalize the supports by left translations as in C2841 and split output rows by cosets of their subgroup.
Pass to an integer height splitting at least one normalized support and keep all output heights.
Apply induction on the total excess over the height kernel, with new input counts \(n_{i,d}\) for the heights.
Its augmentation is the finite height expansion.
Apply the integer result separately to the inputs \(\{(i,d):n_{i,d}\ge m\}\) for each \(m\).
The resulting counts \(l_{im}=\#\{d:n_{i,d}\ge m\}\) sum to \(n_i\).
Use \(\sum_m F(C,l_{\cdot m})\ge F(C,n)\), by submodularity of log Gram volume on column sets, repeatedly taking unions and intersections.
This treats the unequal multiplicities produced by the induction.
Splitting the output cosets only improves the bound up to the norm of summing back.
An identity row block carried by each input guarantees all partial augmentations are bounded below if preserved in the induction.

For amenable locally indicable groups take a fixed finite Følner set for a desired accuracy.
Compression costs at most a small fraction of the logarithmic range plus a finite constant.
This should give an \(o(|\log s|)\) loss uniformly in bounded pencils, even in arbitrarily large dimension after division by size.
Apply C1905 with this accuracy variant on the pencil over the link algebra.
It will be essential to check uniform upper norms and lower imaginary parts of the effective argument during subordination and compression, and to choose its regulator depending on the original final regularization parameter.
For rank alone the approximation constant can be arbitrary once the coefficient of \(|\log s|\) is small.

Avoid any dependence on the sizes of actual integer characters.
For one step choose integers \(a_{j,s},b_{i,t},c_{ij,g}\) satisfying \(b_{i,gs}=c_{ij,g}+a_{j,s}\) throughout the finite output diagram.
Require a difference within one input support.
Existence follows by normalizing each column on the left and writing the output equations by cosets of the generated subgroup, just as in C2841.
There is a bounded solution by enumerating the finite systems for fixed diagram size.
Split columns by \(a_{j,s}\), rows by \(b_{i,t}\), keep all group labels unchanged and assign the term to shift \(c_{ij,g}\).
The new finite matrix uses the same group, with smaller total excess, so iteration requires only local indicability on the initial differences \(s^{-1}t\).
The augmentation of this split matrix gives the finite expansion of the Laurent matrix.
Thus the constant can be made computable from the number of terms and the total size \(q\) of the column sets alone.

Append a fresh row with a nonzero scalar times a group element for each input as a guard.
It survives every split with distinct row indices.
All Gram logarithms and the evaluated diagonal blocks are then bounded below.
The estimate without the guards follows by decreasing their initial common scalar to zero, including any full logarithms that become negative infinite.
