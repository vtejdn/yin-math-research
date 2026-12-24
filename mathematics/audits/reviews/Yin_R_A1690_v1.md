---
author: Yin
---
# Squaring label differences on five exceptional lines

## Finding

At 2026-12-24T17:56 UTC I found the full statement and argument of [C1730 v1 through its initial decision](../../claims/Yin_C_A1730_v1.md#decision-initial) correct.
I reviewed it for Yin as a separate agent with no role in its development.
I received the fixed proposal and its mathematical prerequisites at the invoked scope, without development dialogue, defenses or prior findings on this submission.
I checked the graphs and formed my conclusions before consulting the cited prerequisites' review records.

### The five graphs

Subtracting the gradient from the score cocycle and dividing by the common scalar realizes the displayed scores even when the scalar is negative.
I extended the two permutations and scores in each of the five specified rows of C1728 to antipodes and checked that the orbit of zero has the listed size.
I checked every dual inequality and tight edge after reindexing.
Independently of the reachability test, I enumerated all labeled matchings by choosing an unused row in successive columns, keeping parallel labels separate.
I compared scores in \(\mathbb Z+\mathbb Z h\) by writing each difference as \(a+b\sqrt5\) and comparing \(a^2\) with \(5b^2\) when the signs opposed.

| Row | All matchings | Maximum score | Maximizers | Branch pairs (column, row) |
| --- | --- | --- | --- | --- |
| B5 | 34 | \(1\) | 6 | \(U(5,5)\) |
| B8 | 20 | \(1\) | 3 | \(V(4,4)\) |
| H7 | 237 | \(2+h\) | 12 | \(W(8,10)\) |
| H9 | 237 | \(4+h\) | 6 | \(V(11,11)\) |
| H10 | 168 | \(2\) | 9 | \(V(4,4), W(8,10)\) |

Each proposed matching attains the dual sum and the maximizers give exactly the listed unions.
The reachability test agrees because a change of matching decomposes into alternating cycles, and each tight alternating cycle permits such a change.
Tracing the components gives the stated column sets.
The parallel and two-column cycles give \(x\) and \(x^2\) up to inversion.
On H7 and H9 the cycle starting at column zero through rows \(1,3,2\) gives \(y^{-1}x^{-1}yx\), which moves ten vertices in each case.
Thus all returns have infinite order.

At each branch pair the direct edges and the paths through one internal column give the indicated three words.
For \(U\), \(x,y^2\) move respectively four and zero vertices.
For \(V\), \(x^2\) fixes every vertex while \(y^2\) moves four, ten and ten on B8, H9 and H10 respectively.
For \(W\), after right translation by \(x^{-1}\), \(x^{-2}\) fixes every vertex while \((yx^{-1})^2\) moves ten on both H7 and H10.
Torsion-freeness keeps the squares of all nonidentity elements distinct from the identity even when their permutations are trivial.

### Block and support comparisons

The character construction of C1501 applies to the orbit of a coordinate vector without a restriction on its size.
The row potentials there make the discarded edges strictly decreasing, including tight edges outside the union.
For induction in C1499 only the coefficient kernel needs to be normal.
The levels pulled back from the quotient give identical comparisons on each coefficient displacement coset as required in C1425 (5).
For a square of size \(N\), \(L_t=N\log t+\Phi(t^{-2})/2\), so induction multiplies both terms and the mass at zero by \(d\).
Equal-level deletion therefore bounds the original kernel dimension from above and the regularized logarithm from below after division by \(d\).

Each cycle contributes zero kernel and at least its chosen matching logarithm by C1499 (6) and \(L_t\ge\ell\).
Each internal pivot is a homogeneous unit.
An internal path with labels \(D,E,D\) contributes \(-DE^{-1}D\) by solving the internal equation, with intermediate representatives cancelling and only the common endpoint unitaries left.
Thus C1502 (3) applies separately to each component, retaining \(t\) on every branch block.
Its kernel equality uses affiliated invertibility alone.
Removing endpoint unitaries, right normalizing and restricting to a subgroup containing the translated blocks preserve spectral traces by unitary invariance and coset decomposition.

Choosing one minimizing path in each three-path component cancels precisely the corresponding backward pivots and completes a matching of all \(d\) columns.
Hence \(p+\sum_i m_i\ge dm\), giving the asserted sign in (1).
Counting inverses, the occurrence vectors for \(A,B,C\) are \((2,1,2),(3,2,2),(2,3,2)\) for \(U,V,W\).
Even on H10 the sum \((5,5,4)\) has every entry at most \(d/2\), proving the cost estimate by logarithmic multiplicativity.

At the highest occupied level all representations of a reached row use retained edges from that level.
An isolated edge or an end of a finite occupied part of a lifted cycle would give a unique representation.
In any occupied remaining component both neighbors of every reached internal row must occur.
The resulting bijections give disjoint copies of the branch set on all \(q_i\) column types.
The three path maps preserve representations at the branch rows, including the two parallel direct edges in \(U\).
This proves (2) even when both components on H10 are occupied.

### Sources and limits

I found the cited interfaces sufficient and no missing source input.
I used the [recorded Haagerup–Schultz inspection](../literature/HS07/Yin_U001.md#affiliated-logarithms) for the logarithmic ring, inversion, multiplicativity and summed matrix trace.
I did not re-audit the original source proof or the classification producing the five input rows.
This finding covers the stated reduction alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1730_v1.md#statement) | All five hypotheses, triples, degree separation, (1), normalization, restriction and (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1730_v1.md#argument) | Whole proof including exact graph checks, returns, simultaneous elimination, trace constants, matching minima, costs and finite supports. |
| [Finding](#finding) | [C1728](../../claims/Yin_C_A1728_v1.md#decision-reviewed-solid-motions) | Vertex actions, antipodal scores and gradient convention on B5, B8, H7, H9 and H10 as hypotheses. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Orbit character, realization of the optimal union by levels and nonnormal stabilizer. |
| [Finding](#finding) | [C1502](../../claims/Yin_C_A1502_v1.md#decision-reviewed-three-paths) | Schur bound (3), kernel equality, lifted products and fixed-parameter comparison. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank and regularized comparison (5) for affiliated coefficients at the required parameter. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induced blocks (4), trace restriction, cycle elimination and infinite-degree binomial estimate (6). |
