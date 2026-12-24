---
author: Yin
---
# Three terms over a marked triangle quotient

## Finding

On 2026-12-24T07:46 UTC I independently checked the full [statement](../../claims/Yin_C_A1606_v1.md#statement) and [argument](../../claims/Yin_C_A1606_v1.md#argument) through the [initial decision](../../claims/Yin_C_A1606_v1.md#decision-initial) of 07:43 UTC.
The proof passes, including all twelve finite certificates.
I was a separate agent outside proof development, with the fixed submission, its mathematical prerequisites and the review rules.
I received no development discussion, defense or earlier review of this submission.
This finding covers the Claim alone.

### From faces to scores

Contracting the identification edges gives the column action, transitive by connectedness.
Each defining relator traverses its two-color face as many times as the prescribed order divided by the length in columns.
On the \(B,C\) face the step is forward on \(B\) and backward on \(C\), so the return permutation is \(y_0^{-1}x_0\).
Balance makes every such path sum zero.
At every sheet this kills insertions of relators, and backtracking kills free cancellations.
Inserting paired \(A\)-traversals at intermediate rows thus reduces the identity-label test to the presentation even when the action has a larger kernel.
The based-loop construction in C1605 applies after pullback, since \(x,y\) generate \(Q\).
It needs vanishing on identity loops regardless of multiplicities in the zero set.
After subtracting the character increments the residual score is the row potential minus the column potential.

Each surviving arrow closes by a return path, so the sum of those cycles gives precisely the required positive support.
A color permutation preserves all balances, and divisibility of face lengths persists on passing to multiples of the parameters.
Subdivision increases both old incident lengths by one without breaking connectivity.
On a selected single edge, the two middle arrows run between the old faces through the new face, with both old faces in the active component.
On an unselected edge the original arrow is doubled and the new face is isolated.
The selections cover each old and new vertex exactly as required in both moves.
Only unselected edges are used on the new singleton faces that are subsequently enlarged.

### Coverage

For odd parameters, applying \(y_0^{-1}x_0\) gives the increasing \(b\)-sequence, then \(u\), then the decreasing \(a\)-sequence, including when \(l=1\).
The selected permutation runs through all paired sheets and fixes \(u\).
The surviving paths through \(X_i,Y_i\) connect every face to the single \(Z\) in both directions.
After the simultaneous steps the separate deficits are \(l(p-2)-1-v\) and \(l(q-2)-1-v\).
Adding them to \(2l+1\) gives the base in (4), and each of the latter steps permits one further addition of \(P\).
The bases run through \(P/2\) consecutive odd numbers starting at \(r_l\).
Matching residues therefore never needs a negative \(j\).
If \(k=l(q-2)-1-v\), then \(kP\ge R\) excludes \(j\ge k+1\) by \(jP<P+R\).
The minimum at \(l=1,\ v=(p-3)/2\) has \(k\ge(q-3)/2\), with \(k=q-3\) for \(p=3\).
This gives the required bound for \(q\ge5\).
For \(p=q=3\) it holds from \(l=2\), leaving 3 directly and 5 by certificate.

For \(p=2\) the step from \(a_1\) goes through \(u\) to \(b_0\) or \(b_1\) as stated, and the last \(b\) goes through \(v\) to \(a_0\).
This includes \(l=1\) for \(q\ge4\) and \(l=2\) for \(q=3\).
The extra face connects via the unselected \(B,A\) at \(u\) and \(C\) at \(b_0\).
Each disjoint pair of steps at a common \(Y_i\) can save one increment independently, giving (5).
For \(q\ge6\) the two floors at \(l=2\) sum to at least three, and \(l(q-2)-2\ge q-1\) for \(l\ge2\).
For \(q=3,4,5\) the respective gaps in the admissible ranges are \(\{7,8,11\},\{5,6\},\{7,8\}\).
The last 8 reduces to \(2,4,5\).

Among triples with all parameters at least three, failure to reduce an even parameter to two leaves the sorted pair \(3,3\), \(3,4\) or \(3,5\).
The middle case reduces using the four for even third parameter at least six.
For the two long faces the transitions \(b_{h+1}\to u_h\to a_h\) and \(a_1\to b_2\), and their translates, close the two displayed cycles.
The two index intervals for the connecting paths differ in both directions even at \(h=2\).
Each cycle contains one appended position of each type, while \(b_1,a_1\) belong to opposite cycles.
The positive \(A\)-subdivision thus saves one increment per cycle and leaves both lengths \((q+1)h-2\).
The guaranteed common supply \(h(q-2)-2\) of additions of two bridges the spacing four from \(h=3\) at \(q=3\) and six from \(h=2\) at \(q=5\).
The former also gives six at \(h=2\).
The outstanding even cases are covered by \(3,4,4\), \(3,3,4\) (also for \(3,3,8\)), \(3,4,5\), \(3,5,6\) and \(3,5,8\).

### Finite checks

I independently reconstructed both permutations from every row using exact integer indices, including fixed points and the short final transposition for \(2,4,5\).
I checked disjoint cycles, sheet and word counts, transitivity from zero, all three divisibility tests, the listed \(Z\)-lengths and a common selected endpoint per column with distinct endpoints across columns.
I removed vertices of zero total degree and searched from one remaining vertex in the directed graph and its reverse.
Both searches reached every remaining vertex in each row.
In table order their common sizes were \(41,12,21,10,8,14,9,6,4,9,6,8\).
Precisely rows 1, 3, 6 and 10 had one isolated vertex each.
At \(2,3,7\) the counts of \(A,B,C,AB\) were \(6,14,21,1\), with the pair at column 40.

### Products, rank and logarithms

The path argument in C1498 needs infinite returns, supplied here by conjugates of the three differences or their inverses.
Among the highest columns of a finite nonempty set there is an exposed endpoint on a path or a single neighbor on an isolated edge.
No lower column of the finite set or strictly decreasing edge from a highest column reaches that row.
Inverting the generators preserves the presentation since \(YX^{-1}\) is conjugate to \(X^{-1}Y\), and the corresponding third difference upstairs still has infinite order.
Inversion of products gives the other side, and the unique coefficient survives every division-ring twist.

For the preimage of \(H\), induction in C1499 (4) uses only finite index and normality of \(N\).
The pulled-back character kills \(N\), so all displacements in each induced term pass the same level test, invariant under simultaneous right translation.
Thus [C1425 (5)](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets) permits all equal terms, including pairs.
The rank comparison works for arbitrary affiliated coefficients.
For a pair \(U,V\), the degree of \(U^{-1}V\) in \(H\) is an infinite return.
Both signs of height on its cyclic subgroup apply in C1499 (6), giving invertibility and, with the extra integrability, a lower bound of \(\max(0,\ell(V)-\ell(U))\) after factoring out \(U\).
No planar image or global torsion restriction enters these steps.
There are \(d\) blocks of the common size \(n\) after permutation, and induction multiplies the summed trace by \(d\).
The regularized comparison gives the ordinary logarithm after subtracting \(nd\log t\), halving and taking decreasing limits with the integrable upper bound at \(t=1\).
This yields (2) and the counts give (3).
Nonzero Gaussian integers have modulus at least one.
Right translation preserves singular laws, and coset decomposition transfers the conclusions to normalized supports in larger groups.

The cited interfaces suffice.
For logarithmic multiplicativity, matrix membership and inverses I checked [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) against the [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms), Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6, with the summed matrix trace.
I used these established inputs at their recorded scope without a fresh audit of the original source proofs.
I found no missing source input in this argument.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1606_v1.md#statement) | All finite parameters, selected cover, infinite differences, both product assertions, homogeneous units and logarithms including the 42-sheet bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1606_v1.md#argument) | Whole proof, all subdivisions and parameter intervals, twelve certificates, integration, highest levels and induced comparison. |
| [Finding](#finding) | [C1605](../../claims/Yin_C_A1605_v1.md#decision-reviewed-relator-flows) | Integration of identity-loop scores and induced character levels without a uniqueness assumption on the matching. |
| [Finding](#finding) | [C1498](../../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Highest finite support on paths and single edges with infinite returns. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Formulas (4)–(6), finite-index trace scaling, equal levels and binomials of infinite degree. |
