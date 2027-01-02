---
author: Yin
---

# Independent review of two table tests on the same integral enlargement

## Finding

At 2027-01-02T03:13 UTC, a separate agent for Yin reviewed the complete statement and argument of [C3011 v1](../../claims/Yin_C_A3011_v1.md#statement), including the introductory comparison.
The reviewer did not participate in proof development and used only the fixed mathematics identified below, the applicable rules and the assignment.
No prior verdict, development discussion or author defense was consulted.

**Mathematical finding.**
Both alternatives and the transfer of bounds follow at the stated quantifiers.
The first alternative gives one assignment for each set of finite cutoffs, whereas the second applies to every indicated sequence at a fixed input.
No gap was found in the new proof.

### One assignment and one real subspace

Negating forced agreement separately for each pair supplies a subsequence with a fixed positive distance from agreement for that pair.
Word evaluation, including inverses, respects direct sums and tensor products.
Adding a matching trivial block turns the relative trace into \(1-\|L_i-L_j\|_{2,D}^2/4\) with the original dimension in the norm.
The powers can therefore be fixed before requesting small multiplication errors.
Other factors have relative traces of modulus at most one, and telescoping adds their normalized errors with multiplicities.
This yields the simultaneous trace bound even when the initial witnesses are different.

Put \(a=m^2/r\).
At each of the \(D/r\) choices the excluded dimension is at most \(aD\), including the preceding vectors themselves.
The compressed mean has modulus at most \(2a/(1-a)\).
Sign products indexed by distinct unordered pairs are orthogonal in expectation, so the variance is at most twice the squared Hilbert–Schmidt norm of the compression divided by \(h^2\), hence at most \(2/h\).
The probability of any deviation exceeding \(a\) at this step is at most \(2m(m-1)/(D(1-a)a^2)\).
Repetition makes this less than one uniformly in the earlier choices.
The transpose pairs kill both off-diagonal entries, and \(2a/(1-a)+a\le4a\le r^{-1/2}\) proves (3).

### Volumes, columns and arithmetic

For either orientation the spectral split at the last \(D/r\) cells is exact since \(rk\) divides \(D\) and the corner spectrum is separated from \(c^2\).
Sorting by \(X\) works even if a particular \(f_n\) is nonmonotone.
All normalized functions on the spectrum have a common positive floor for the chosen finite list.
One real conjugation aligns the projection with the corner for every precision.
The model overlap trace equals \(D^{-1}\|P_0L_iL_j^*P_0\|_{\rm HS}^2\le r^{-2}\).
Thus both tuples have nonnegative excess bounded by the stated constant, including the dimension improvement since \(3(m-1)/\sqrt r<1\).
Their difference costs only the larger bound.
The separate terms cost at most the sum of the list errors by the scalar Lipschitz estimate in C3007, and normalizing the total weight adds the same volume on both sides.

The real column construction of C3006 v2 uses \(D/(rk)\) copies here and requires no phase matching once the table itself defines the model.
For label tolerance \(u\) a word of length \(p\) changes by at most \(pu\), hence its conjugation of a contraction costs at most \(2pu\).
Repeating the column word on the same amplification preserves the compression errors.
The right dyadic word and left group shift give balanced identity columns with exact transport.
The positive floor makes the list stability and C3006 v2 (4) uniform in the final dimension and the permitted weights.
After fixing \(u\), the defect errors increase by at most \(3u\), and C2962 bounds each specified index difference by \((N_0-1)l^2 C\) divided by the final dimension.
The finite defect sum also tends to zero since each defect has length at most three.

At any tensor position the other factors give positive weights with invertible total, bounded below by the product of their positive floors.
The replacement argument therefore costs at most (1) per position for every path law, including a single path and any mixture of constant paths.
Subtracting either comparison costs at most twice the bound, and \(rU_{m,r}\to0\) since \(m\le r^{1/4}/2\).
Only the arithmetic estimates require the finite order cutoff.

### Forced agreement and the original questions

The transported isometries differ by at most \(2\xi+\|L_i-L_j\|_{2,D}\) in normalized square norm.
Compression of the contraction \(H_n\) doubles this bound at most.
Balance applies separately to the two translates, and scalar convexity of the shifted reciprocal on an eigenbasis of the average gives the same integrated shift bound for that average.
Both volume increments lie in \([0,\delta_n(t)]\), so their difference costs only one \(\delta_n(t)\).
The half trace logarithm and the midpoint together give the factor \(1/(4t)\) in (4).

The row adding the two projection ranges has squared norm at most \(1+3/\sqrt r\).
Consequently \(J_n\) has the claimed positive floor and differs from the identity only on a join of trace at most \(2/r\).
This gives both bounds on \(rv(J)\) and continuity of the trace logarithm in the strong limit.
The kernel replacement contributes zero before scaling, and division by \(c^2\) subtracts \(\log c\) on the full probability space, also for the adjoint.
At finite loss the ordinary gain vanishes by sending \(n\) to infinity before removing the shift.
At infinite loss the lower bound \(v(J)-v(H+tI)\) on the lower limit tends to \(+\infty\), without subtracting two infinite volumes or imposing a rate.

Powers of an irrational rotation separate every pair on the cyclic table.
The added tests of C2964 bound the sum of squared normalized distances of those labels from the identity by a fixed multiple of the sum of squared multiplication errors.
Trivial assignments with translated identity columns witness nonemptiness.
The inclusion of the first factor preserves the regular law, and the product and subsequent free product preserve torsion-freeness and finite presentation when present.
The growing examples retain C3010 (5) with the smaller \(m\) because the determinant is independent of the list.
Their sizes grow, and the example with torsion already has infinite loss at one fixed input.

Writing \(D_*=\lim r d_n\) and \(a_*=\log(c/r)-\log(2/(1-3/\sqrt r))\), substitution of C3010 (1) gives
\[
 a_*\le D_*+\mathcal P_G(B)/k
       =\log(c/r)+(\nu/k)\log r+rv(J)\le\log c
\]
at finite loss, since \(0\le\nu\le k\).
Thus \(D_*\le E\) yields \(\mathcal P_G(B)\ge-k(E-a_*)\), and \(\mathcal P_G(B)\ge-F\) yields \(D_*\le F/k+\log c\).
Fixing \(m,r\) and choosing \(M_0\) from the budget keeps these corrections uniform, with one enlarged group for fixed \(G\).
For a fixed template its formal coefficient sum supplies the budget and the new marks and formula for the enlargement can be fixed across evaluations.
These implications transfer the questions without deciding the torsion-free case.

**Source scope.**
The cited fixed inputs supply the statements and parts of arguments identified in the bindings below.
No additional substantive external assertion was needed in C3011.
The review accepts the upstream mathematics at these interfaces and does not re-audit its full proofs, original sources or example constructions.
It supplies no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3011 v1 statement](../../claims/Yin_C_A3011_v1.md#statement) | All hypotheses, both alternatives, simultaneous bounds, examples and quantifiers. |
| [Finding](#finding) | [C3011 v1 argument](../../claims/Yin_C_A3011_v1.md#argument) | Entire proof, constants, limit directions, source applicability and transfer of bounds. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, individual, fixed-group, complexity and template scopes. |
| [Finding](#finding) | [C3010 v1 statement](../../claims/Yin_C_A3010_v1.md#statement) | Enlargement, trace and overlap formulas, excess and examples. |
| [Finding](#finding) | [C3010 v1 argument](../../claims/Yin_C_A3010_v1.md#argument) | Corner split, budget choice and independence of the example determinant from the list. |
| [Finding](#finding) | [C3009 v1 statement](../../claims/Yin_C_A3009_v1.md#loss-for-weights-of-bounded-dimension) | Upper excess with finite and unrestricted weight dimensions. |
| [Finding](#finding) | [C3008 v1 replacement](../../claims/Yin_C_A3008_v1.md#one-assignment-and-all-path-distributions) | Only the passage from one position to arbitrary path laws. |
| [Finding](#finding) | [C3007 v1 argument](../../claims/Yin_C_A3007_v1.md#argument) | Nonnegative excess, normalization by congruence and comparison of separate laws. |
| [Finding](#finding) | [C3006 v2 transfer](../../claims/Yin_C_A3006_v2.md#transfer-of-a-prescribed-finite-model) | Uniform weighted continuity in (4). |
| [Finding](#finding) | [C3006 v2 argument](../../claims/Yin_C_A3006_v2.md#argument) | Real spectral cells, identity columns, sorting and list stability independently of cyclic phase matching. |
| [Finding](#finding) | [C2967 v1 amplification](../../claims/Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label) | Direct sums and tensor products applied to relative words. |
| [Finding](#finding) | [C2966 v1 table](../../claims/Yin_C_A2966_v1.md#statement) | Assignment, error and defect conventions only. |
| [Finding](#finding) | [C2964 v1 statement](../../claims/Yin_C_A2964_v1.md#statement) | Group properties, infinite-order generator and finite tests for a prescribed subset. |
| [Finding](#finding) | [C2962 v1 statement](../../claims/Yin_C_A2962_v1.md#statement) | Binary indices and simultaneous dyadic approximation with the identity fixed. |
| [Finding](#finding) | [C2951 v1 conventions](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) | Balanced selections and regularization (4). |
| [Finding](#finding) | [C2951 v1 shift estimate](../../claims/Yin_C_A2951_v1.md#controlling-the-change-under-regularization) | Balance, (9) and the averaged compression without a separate join hypothesis. |
