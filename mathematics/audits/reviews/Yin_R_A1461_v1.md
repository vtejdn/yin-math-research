---
author: Yin
---
# Three-path elimination on the four degree-five lines

## Finding

At 2026-12-23T23:29 UTC I independently checked the full statement and argument of [C1502 v1 through its initial decision](../../claims/Yin_C_A1502_v1.md#decision-initial).
I found both (1) and (2) proved under their stated hypotheses.
I worked in a separate agent context without participating in development, reading the fixed submission and its mathematical prerequisites without proposer discussions, defenses or prior findings on the submission.

### The graphs and the finite sets

I recomputed the graphs by hand from the four rows of C1501.
Each action is transitive, and the respective elements \(Y^3,(YX)^3,Y^3,X^3\) are transpositions.
The conjugates of each such transposition give a graph of equal-sized connected components on five letters, hence a connected graph, so they generate \(S_5\).
In particular the pair orbit in the second row has size ten.
Scaling the character by \(1/c\) works for either sign of \(c\), since a new character can be chosen for the selection.
The sums of gradients telescope over a permutation of the subset sites.

Comparing zero and the two subset weight sums gives the displayed local maxima.
The forced column-to-row pairs are respectively \(3\to3\), \((0\to1,1\to3,6\to0)\), \(4\to4\) and \(1\to0\).
After removing these sites I obtained the following internal column indices, in travel order along the paths from the indicated branch column to the branch row.

| Case | Branch endpoints | Length three | Length five |
| --- | --- | --- | --- |
| 1 | \(1\to1\) | \(0\) | \(2,4\) |
| 2 | \(7\to9\) | \(8\) | \(3,9\) |
| 3 | \(1\to3\) | \(2\) | \(0,3\) |
| 4 | \(2\to4\) | \(3\) | \(0,4\) |

These give exactly the indicated labels, including the direct edges.
The only other component is the second case's cycle on \(2,5,4\), where \(xy^2\) sends letter zero to four.
Selecting one path forward and the others backward, with either cycle choice when present, gives all three or six matchings attaining the sum of column maxima.
This verifies the optimal unions, including the exclusions at tied columns.
I also get the stated images \(0,3,2\) in the first case and the three displayed triples of permutation lists in the other cases, proving distinctness before any lift.

The potential construction in C1496 makes every discarded edge strictly decreasing.
Consequently a collision at the highest column level must use only retained edges from that level.
A finite occupied subset of a lifted cycle would have an end, since its return has infinite order.
The degree-two internal rows in the remaining component force equality of the occupied sets under the forward and inverse edge bijections.
This gives four disjoint copies of the branch set in the original columns, and the three path maps from that set to the branch rows preserve the separate representations of each output.
Thus (2) holds even if some lower levels of the finite set are occupied.

### Regularization and induction

In (3) one can apply the positive comparison of C1425 **before** the shear, when the larger matrix \(DD^*+t^2I\) has bounded inverse.
The smaller matrix is a logarithmic unit since its shear congruence is \(M+WW^*\), with \(M\) a positive logarithmic unit and \(I+W^*M^{-1}W\) bounded below by \(I\).
The two block eliminations therefore use only legitimate logarithmic units.
The shear contributes zero by C513, and \(W^*M^{-1}W=R^*(PP^*)^{-1}R+t^{-2}V^*V\).
Dropping the first summand and halving gives \(\ell(P)+L_t(V)\), since the last block of \(M\) supplies the size of \(V\) times \(\log t\) after halving.
For the kernel, ordinary block elimination uses affiliated units alone.

On the subset stabilizer the character in C1501 gives the orbit scores up to a gradient.
Normality of \(K\) ensures that the induced coefficients remain over \(K\), and their displacements have constant comparison because levels factor through the quotient.
These are the hypotheses needed in C1499 (4) and C1425 (5), independently of any planar action.
For a square of size \(N\) the trace conversion is \(L_t=N\log t+\Phi(t^{-2})/2\), so induction multiplies the constant term and spectral trace by the same \(d\).
The extra cycle contributes zero kernel and at least its identity matching logarithm by C1499 (6), since conjugating the return preserves its infinite order.

The path pivots form triangular matrices with invertible diagonal.
Successive substitutions multiply on the left with one minus sign per inverse step and cancel all intermediate representatives, leaving common unitary factors at the two ends.
This verifies the three block products in their given noncommutative order.
The isolated and cycle bounds use \(L_t\ge\ell\), while (3) retains the full parameter on the branch block.
Adding any one path logarithm to the pivot and other component contributions cancels precisely its backward pivots and counts \(d\) matching terms.
Taking the minimum gives \(p+m'\ge dm\), with the sign required in (1).
Each old block occurs three times across the paths with inverses counted, giving \(s'\le3s\) by multiplicativity and the triangle inequality.
Right multiplication by a group unit preserves the row Gram, and restriction to the subgroup containing the translated terms preserves the singular laws by coset decomposition.

The source interfaces are adequate at this scope.
I used the [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms) for the finite-trace logarithmic ring and multiplicativity underlying C513 and C1425.
I did not re-audit the external proof or the enumeration in C1501 that produced the four input lines.
This finding concerns the reduction on those lines and leaves the behavior of any subsequent iteration open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1502_v1.md#statement) | All four substitutions, distinct degrees, kernel and fixed-parameter bounds, restriction and finite witnesses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1502_v1.md#argument) | Entire proof including (3), the exact finite graphs, path products, trace constants and finite-set propagation. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) | The four input lines, character on the subset stabilizer and nonnormal induction. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Row potentials and equality precisely on the optimal union. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induced blocks, return products and the infinite-degree binomial bound. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Positive comparison and equal-level rank and regularized logarithm comparison (5). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, matrix membership, unit shears and multiplicativity. |
