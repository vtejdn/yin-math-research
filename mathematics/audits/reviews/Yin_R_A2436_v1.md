---
author: Yin
---

# Independent review of first neighbors and rank gains in C2464

## Finding

At 2026-12-29T21:50 UTC I found the full statement of C2464 v1 supported by its argument through the initial decision, Git blob `4eabc06b9f4f71a4ed2c5d5de69de8f82a1886cc`.
I reviewed the proposal as a separate agent outside proof development, then checked the applicable parts of C2462 v1 and its inputs and compared the conclusion with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no development discussion, author defense or prior finding on the proposal.

### The two counts

The step \(h^{-1}g\) has infinite order, and a path containing both sites of a pair would put \(g\) and hence \(h\) in \(\langle h^{-1}g\rangle\).
Thus at a cut inside a pair the diagonal edge connects different paths, and no other diagonal edge crosses.
On a finite path a maximum matching saturates the smaller side, and its matched minor has a single nonzero determinant term.
Splitting at a column shows that its deletion preserves rank exactly for two column ends, including an isolated column.
The transposed test gives the stated row gain.
On the kernel of the earlier rows, the path terms and the diagonal term of the new row act on disjoint components, so their sum is nonzero exactly when \(u_x\vee v_x=1\).
The net change is still \(v_x+u_x-1\), forcing the column loss \(1-u_xv_x\).

For either periodic deletion the sum of changes on each finite path vanishes even if the global order is dense.
Sharing the changes among the sites of that path and translating each source and recipient gives \(\mathbb E(u_1+v_1)=1\) for the deleted graph.
Deleting columns leaves paths of at most \(2m-2\) edges between the isolated columns.
Every newly exposed end seen from an uncut site is a row, so the deleted bits are bounded above by the lower readings, except possibly at the cut central column with probability \(1/m\).
Deleting rows gives the opposite inequality for the upper readings with the same cost.
The expected sum of the two differences between upper and lower bits is therefore at most \(2/m\), bounding the probability that either bit is undetermined.
For fixed inspection radius the probability of any deletion there tends to zero as the spacing grows.
Increasing the radius afterwards gives convergence in probability and transfers the expectation identity, including equality of the probabilities of \(00\) and \(11\).
If \(x\prec gx\) everywhere, the remaining \(h\)-edges give \(00\) precisely when both \(hx\) and \(h^{-1}x\) precede \(x\).

### A single matching and the new order

Discarding a zero event preserves every cut rank because the dependence restricts to fewer columns at later cuts for a row and to fewer rows at earlier cuts for a column.
The process therefore preserves the other events' gains and losses.
The retained square matrix with only forward edges has independent rows by restricting a putative dependence to columns after its last participating row.
Its unique perfect matching crosses each cut as many times as the excess of retained rows over retained columns already seen.
That number is the cut rank, so the matching is maximum on every cut component simultaneously.
Only the case \(10\) leaves both sites free and increases the intervening rank on restoring the diagonal.
Adding precisely those edges preserves all the required maxima and gives the incidences in (2).

On a directed path violating (5), the earliest column \(C_i\) precedes the final row.
Just before \(C_i\) leaves, the matched edges from \(i\) through the last index before the first later row \(R_j\) cross that cut.
The arrows connect them to the still present \(C_j\), free across the cut.
Shifting along the arrows in this finite component would preserve maximum size without \(C_i\), contradicting its unit loss.
Consequently the downward closure of the reachable rows contains the starting row and excludes its column.
For equal closures all the corresponding matched edges cross that very cut, even if it has no last site.
Contracting these edges in the cut forest leaves finite components without cycles, including no opposite pair of arrows.
The nested closures, independent marks and finite ordering with arrow targets first therefore give a measurable stationary order with each matched row first at its column.
Restoring deleted edges affects at most \(2/m\) columns in expected density, and transporting along the matching gives the same bound on lost rows.
Conversely a first neighbor has a still present column unused by any earlier row whenever its witnessing edge survives.
This proves both comparisons, with attainment of the rank maximum from a maximizing first-neighbor law.

### Finite witnesses and the block inequality

Finite order marginals restrict to feasible smaller marginals.
Diagonal extraction along an exhaustion yields consistent marginals satisfying each translation constraint, and the objective uses only the three incident triples.
Thus the rational optima decrease to the attained maximum and a strict gap is witnessed at a finite stage.
A stationary choice of one witness per marked row has equal densities on both sides, so full coverage gives bijectivity almost surely by countability.
Reversing the selected rows' order on their columns makes each selected column first at its row, giving symmetry by applying the same argument to the transpose.
The earliest incident row in the finite obstruction forces at least two columns to compete for one witness, so \(nb\le n-1\).

I checked C2462 (1) and the proof of (4) in Git blob `1f05c0a2c5f491048928f68e7d81994f51dcd2da`.
The past compression is at least \(I\) and has derivative bounded by \(\|A\|^2\), so its inverse and the derivative of that inverse are uniformly bounded.
The normalized residuals give a covariant isometry, hence a unitary by the faithful finite trace in C512.
Past orthogonality eliminates the derivatives of the minimizers, and cyclicity gives the derivative of the regularized trace logarithm as in the positive path calculation of C1630.
These steps require neither integrality, injectivity nor finite cut components.
At a selected column the past contributes zero, so projection gives \(M_r(t)\ge I+tDD^*\).
The block differs from \(B_s\) by trace-preserving conjugation and a kernel unitary multiplier.
The label probabilities depend only on the chosen maximizing law and priority, and sum to \(b\).
The rank limit follows by bounded convergence.
At full coverage the common subtraction \(l\log t\) gives a decreasing limit \(2\ell\), including \(-\infty\), after omitting zero weights.
For nonzero scalar coefficients the resulting finite lower bound excludes a kernel and gives the sign for integral coefficients.

I found no missing source input in the argument at this scope.
The argument gives a criterion for full coverage and its consequences, without proving universal coverage or settling the general lower bounds in A0006.
A gap in the tests gives no negative determinant conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2464_v1.md#statement) | Both optimizations, endpoint ambiguity, special cases, symmetry, finite witnesses and all block and scalar consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2464_v1.md#argument) | All path counts, deletions, simultaneous cut maxima, reachability, tie ordering, both comparisons, attainment, finite bounds and trace limits. |
| [Finding](#finding) | [C2462](../../claims/Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Block coordinates (1) and the row residual identity (4) for complex coefficients and arbitrary stationary row orders. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | The faithful finite expected diagonal trace for covariant fields used in C2462. |
| [Finding](#finding) | [C1630](../../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | The uniformly positive path calculation underlying (7) as used in the block residual proof. |
