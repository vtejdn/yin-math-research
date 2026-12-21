---
author: Yin
---

# Independent review of uniform finite tests for free group ranks

## Finding

At 2026-12-21T17:41 UTC I found that the [argument of C1125 v1](../../claims/Yin_C_A1125_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1125_v1.md#statement), including the bound for every marked finite quotient mapping onto the chosen \(p\)-group.
I reviewed the working file with Git blob hash `58240d63a462e7b684c27bd4cc3a4070965e6fb8` for Yin in an isolated agent context and took no part in developing the proof.
I formed my findings from the statement, proof and mathematical inputs without proposer discussion or prior conclusions, then checked the assessments and earlier reviews of the inputs.
This review makes no Task completion judgment.

### Projected systems and the finite tree

I checked [C982](../../claims/Yin_C_A0982_v1.md#argument) and [C983](../../claims/Yin_C_A0983_v1.md#argument) at the uses covered by [R940](Yin_R_A0940_v1.md#finding) and [R941](Yin_R_A0941_v1.md#finding).
In C982 the universal tuple modulo the equation rows gives the witness substitution for an implication on all left modules.
The intermediate witness rank cancels under coordinate projection, giving additivity with the kernel and hence the image formula.
These operations commute with restriction of modules, and pulling back the rank preserves each dimension.
In C983 the vertex and edge block ranks agree on the diagonal product indexed by flags, so C982 gives the greatest rank on the coproduct, and the corner correspondence preserves order.
For one vertex with identity maps the relations say exactly that the free generators commute with \(S\).
I checked the underlying [rectangular axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures), [elementary inequalities](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) and [finite word comparison](../../claims/Yin_C_A0820_v1.md#independence-of-the-computation) against the uses in these proofs and [R773](Yin_R_A0773_v1.md#finding).

Multiplication by a letter acts on the witnesses as well as the free coordinates, so \(LV\subseteq BV\) gives the upper bound \(R\) for every extension.
Likewise the homogeneous substitution sends \(V^l\) into \((BV)^l\), giving \(r_l\le R\).
In (3) the \(i\)-th summand can use its own lift of an element of \(W_h\) with all earlier coordinates zero.
This accounts for the whole sum \(BW_h\) in the output filtration.

Independence of the child variables gives precisely \(W_n\) at the top of a vanishing subtree of depth \(n\).
The nonroot projection of the full image has the triangular lower bound, and its kernel has root image \(\operatorname{im}A+Y_{j-1}\).
The inclusions \(Y_n\subseteq Y_{j-1}\) therefore give (4) simultaneously for \(n<j\).
Subtracting the sum dimension from \(d(Y_n)+\rho(A)\) bounds the intersection dimension in the preimage recursion.
Summation gives \(R-r_{Tl}\le(1-1/T)(R-r_l)+b/(jT)\).
Since \(R\le b\) and \((1-1/T)^{jT}\le e^{-j}\le 1/j\), (5) follows.
The tree determines every integral copy matrix from \(g,j\) alone.
Right multiplication by \(D_0\) cancels the inverse in every term, and the indicated submatrix has \(j\) diagonal blocks \(A\).
Normalization costs at most \(b/(j+1)\) more.
These substitutions define extending ranks, so letting \(j\) grow forces the greatest rank to equal \(R\), proving (2).

### Finite groups and the error bound

In the central extension step of (6), fixing the quotient box first leaves finitely many interval shifts, so increasing \(n\) controls all their boundary losses.
For unitriangular matrices the cross terms at any retained distance involve strictly smaller distances, which verifies the successive central kernels and permits computing the shifts.
In each output coset the reduction modulo \((z-1)^n\) is a matrix operation even on negative powers.
It cannot raise rank.
On the input the change of basis is unimodular, and the resulting triangular matrix has \(n\) diagonal copies of the quotient compression, proving the rank inequality by induction from the trivial group.
The choices use only the support and tolerance.

At a nonzero convolution block the identity \(h^{-1}k_i f=1\) removes the matrix twist, including when several letters give the same element.
Both sides of (6) thus give the common factor \(d\) in (7).
Injectivity on \(S_0D\) preserves the entire compression and its boundary after reduction.
The full finite unitriangular group has prime power order by the independent entries, and its right cosets of \(P\) give identical copies of the regular calculation on \(P\).

In (8) restriction drops some preceding zero conditions, increasing each surviving coordinate dimension weakly.
Right translation preserves the kernel, and the translates counted with multiplicity cover each coordinate \(|D|\) times.
For \(h\in I\) every possible input \(k_i^{-1}h\) lies in \(D\).
The discarded scalar rows number at most \(a\sum_{k\in S_0}|kD\mathbin{\triangle}D|\), counting distinct support elements as in (6).
This gives the loss \(a/j\) after division by \(|D|\).

For (9) the product trial \(V^l\) is preserved by each integral copy automorphism.
The primitive constant vector gives a common triangular form over the integers, with quotient representation \(J\).
Conjugating at the coordinate \(h\) by \(J(h)^{-1}\) removes the quotient action in its tensor product with the regular representation.
Thus \(R_U\ge R(B)+R_J\ge R(B)+(l-1)R_U/l\), matching the product trial bound, also for \(l=1\).
With the regular representation of \(P\) pulled back to \(Q\), the same calculation gives \(|P|\) copies of the regular action of \(Q\).
The estimate for the enlarged coefficients divides by \(l\) exactly, proving (1) without any invertibility requirement on group orders in \(S\).

### Words, sections and products

Each input coordinate needs at most \(m(2g)^m\) auxiliary coordinates at length \(m\), shared across output rows.
The pivots \(1,x_i\) remain units under all evaluations, so the common integer rank shift cancels and the bound is \(4n_k/j\).
Convergence follows because for every \(j\) the specified sequence or net eventually maps onto the corresponding marked quotient \(P\).
The trials in (2) include zero and are bounded above, giving attainment on a discrete lattice and the same lattice after elimination.

On each matrix the finite evaluations are continuous, affine and order preserving in the coefficient rank, with uniform error tending to zero.
Restriction distinguishes extended components of a nontrivial decomposition.
Over an extreme restriction each component is bounded above by the greatest extension, so equality of their convex combination with that extension forces coordinatewise equality.
On successive factors monotonicity permits replacing the restriction of any competitor by the first greatest extension before maximizing on the next factor.
Expansion by a finite regular action of degree \(l\) scales the size bound to \(l n_k\) without increasing remaining word lengths, and the normalization cancels \(l\).
Thus the factor errors add independently.

### Source scope

I checked the [tracial precursor](../../claims/Yin_C_A1120_v1.md#matrix-substitutions) and the corresponding [review](Yin_R_A1074_v1.md#matrix-substitutions).
Its coordinate filtration carries over, while the tree in C1125 accounts for image losses by preimages and uses no relative inverse.
I checked the [JZS26 comparison](../literature/JZS26/readme.md#unaudited-discovery-overview) directly against [Example 2.5, published p. 461](../../literature/pdf/JZS26--published.pdf#page=9).
It concerns matrices over \(\mathbb F_p[[G]]\) for a pro-\(p\) group and a descending open normal chain with trivial intersection.
I checked this scope only and did not audit the cited proof of chain independence.
Neither comparison supplies a premise for (1)–(9).
I found no unresolved source issue in the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1125_v1.md#statement) | All rings and normalized ranks, uniform integral and finite tests, larger quotients, words, formula, lattice, section and finite products. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1125_v1.md#argument) | Whole proof including (1)–(9), tree recursion, triangular substitutions, central boxes, finite compression, absorption, elimination and iteration. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula dimensions on all modules, transport, projection, images, preimages, intersections and sums. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank on the graph ring with one vertex and identity loops and the upper semicontinuity comparison. |
| [Finding](#finding) | [C1120](../../claims/Yin_C_A1120_v1.md#matrix-substitutions) | Tracial substitution method and its use of a relative inverse as a precursor only. |
| [Finding](#finding) | [Jaikin-Zapirain and Souza](../literature/JZS26/readme.md#unaudited-discovery-overview) | Scope of Example 2.5 on p. 461 of the published edition for comparison only. |
