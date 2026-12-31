---
author: Yin
---

# Relator rank errors for tracial unitaries

## Finding

At 2026-12-31T23:40 UTC I independently reviewed the entire [statement](../../claims/Yin_C_A2848_v1.md#statement) and [argument](../../claims/Yin_C_A2848_v1.md#argument) of C2848 v1 for Yin as an isolated agent outside proof development.
The initial inputs were the fixed mathematics, the specified supporting results and their relevant arguments, the task contract and the applicable rules.
I had no earlier assessments of C2848, development discussion or author defenses.
I find the two estimates for the enlarged tuple and the stated upper rank estimates for the original tuple valid on these inputs.
I checked the cited mathematical interfaces, taking the supporting results as given, without auditing their own proofs or external source records.
This finding covers C2848 alone and leaves the general determinant questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Realization over the coefficient algebra

The finite implications extracted in C1587 and C1588 apply once the required table entries are realized.
In particular C1582 imposes the quotient relations on the labels and allows a word of trivial label to have a nonidentity value in the coefficient ring.
For \(b\) that value is \(w(a)\otimes I\).
In a nontrivial tuple subgroup \(U\) the circle action given by a character onto the integers fixes the coefficient algebra and has degree-zero algebra \(D\bar\otimes\mathcal N(W)\) for the character kernel \(W\).
These inclusions preserve the trace and the four equations for relative inverses.
For \(k\) summands with distinct labels or degrees the common right normalization gives bounded terms \(y_j\) with \(\sum y_j^*y_j=p\), the joint initial support.
Orthogonality gives \(\|\sum y_j\|_2^2=\mathrm t(p)\), while \(\|\sum y_j\|^2\le k\).
Thus \(k\) times the rank of the normalized sum dominates \(\mathrm t(p)\), which dominates each original summand rank.
Right multiplication cannot increase the rank of the sum.

For the compression take right multiplication by an \(m\)-by-\(n\) matrix \(Y\) on rows, initially bounded with bounded homogeneous components.
In each level the diagonal trace of a global kernel or range projection is its global trace, by testing at the corresponding translate of the trace vector in each row coordinate.
Thus the kernel on \(P\) has dimension at most \(|P|(m-r(Y))\) and the image in \(P+S\) has dimension at most \(|P+S|r(Y)\).
Deleting the excess outputs costs at most \(n|(P+S)\setminus P|\).
Changing lifts multiplies the blocks by diagonal unitaries on the two sides.
The right multiplier \((I+\sum Y_s^*Y_s)^{-1/2}\) belongs to degree zero and has an affiliated inverse, as do its conjugates on the output levels.
It therefore gives the same bounds for affiliated components.
For trivial labels only degree zero occurs.

The character action fixes the kernel projections, so C1585 applies in their corners with restricted trace at most one, giving C1587 (7) after division of the cost bound by \(u\).
The zero corner is immediate.
For the graph equations \(y=A^*w\) and \(A^*(Ay-v)=0\) the first forces \(y\) into the initial module and the second forces \(Ay=AA^\dagger v\).
This works for rectangular blocks.
The coordinate image of the affiliated kernel is consequently the graph, and the rank gained by adjoining the output selector is the dimension of the output image.
The graph support and the spectral subspace comparisons in C516 use only the finite trace.
At \(e^s\) the upper tail is bounded by the positive lower tail of the input selector presentation at \((1+e^{2s})^{-1/2}\le e^{-s}\), giving C1587 (6).
In C2843 each additional group acts on an independent factor, preserving predecessor ranks and equalities.
Its assumed comparison covers all predecessor affiliated coefficients, and no auxiliary kernel gap is imposed.

### Selection, errors and scope

The selection comparisons in the finite rules are the bits \(\Delta\le e\) on valid increments.
For an adjoining pair the scalar increment \(\Delta_0\) is a nonnegative integer and \(|\Delta-\Delta_0|\le(k_B+k_D)\alpha_R\).
Including selection pairs in \(M\) gives \(\Delta\le e\) exactly when \(\Delta_0=0\) for \(e=M\alpha_R<1/4\), since a positive scalar increment gives \(\Delta\ge1-e\).
This agreement concerns binary tests and requires no equality of the increments with their thresholds.
Word validity agrees, and both errors lie below the fixed rule thresholds in the small error case.
Thus the selected integer at \(\delta=3/4\) is common to the two evaluations for every specialization.

Removing the kernel from a lower spectral count costs a second rank perturbation bound, giving the factor \(2k_T\) in (4).
All minor sizes are available when specialization lowers the rank, and rank zero contributes nothing.
The scalar norm bound and one nonvanishing minor of the actual rank thus suffice with the fixed list defining \(H\).
In (1) C1588 makes both auxiliary increments less than \(\xi\).
At \(v\), C2835 with model \(V\) itself gives integrality, so the error below \(1/2\) identifies the selected integer exactly.
At \(b\) the rank error is at most \(2C_0\xi\) and the coefficient of \(u\) is at most \(C_0(2\xi+K\gamma)\le\epsilon\).
Only the enlarged rank tests and the smallness requirements need the accuracy, leaving the logarithmic list and the coefficient of \(H\) fixed.
In (2) C1587 is exact at \(v\) and linear in \(M\alpha_R\) at \(b\) for small errors.
At or above a fixed positive cutoff the input width bounds the rank difference and the sum of clipped integrals divided by \(u\).
At \(\alpha_R=0\) in (2), monotone convergence applies on the positive half-line.

For (3) the polynomial summands have precisely the form in C2840 (1).
This gives the upper rank transfer only.
For the first bound a matching group is locally indicable by C2845, and C2835 equates the regular ranks on the enlarged ball for every specialization.
The relator tests on that ball agree, so pointwise decay for each relator controls the finite maximum for any fixed accuracy, uniformly in the parameters.
No reverse rank inequality or logarithmic estimate for \(a\) follows from this transfer.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2848 statement](../../claims/Yin_C_A2848_v1.md#statement) | Both enlarged tuple estimates, the polynomial upper bounds and the limit assertion. |
| [Finding](#finding) | [C2848 argument](../../claims/Yin_C_A2848_v1.md#argument) | Whole proof, including realization, selection, uniform constants and transfer. |
| [Finding](#finding) | [C1588](../../claims/Yin_C_A1588_v1.md#statement) | Fixed cost tests and finite implications (1) through (3) with the auxiliary increment. |
| [Finding](#finding) | [C1587](../../claims/Yin_C_A1587_v1.md#statement) | Linear comparison, table requirements and integer selection. |
| [Finding](#finding) | [C2843](../../claims/Yin_C_A2843_v1.md#scope-of-the-finite-tests) | First family extension, auxiliary tables and effectiveness. |
| [Finding](#finding) | [C1582](../../claims/Yin_C_A1582_v1.md#tables-retaining-exact-comparisons) | Conditions 1 through 4, separation and conversion of expressions to rank increments. |
| [Finding](#finding) | [C1438](../../claims/Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) | Compression (2) with the extra tracial factor. |
| [Finding](#finding) | [C1585](../../claims/Yin_C_A1585_v1.md#statement) | Shifted calculations on corners and elementary clipped cost estimates. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph construction and singular value comparisons over finite tracial algebras. |
| [Finding](#finding) | [C2830](../../claims/Yin_C_A2830_v1.md#choosing-integral-tests) | Scalar logarithmic bound from polynomial minors. |
| [Finding](#finding) | [C2835](../../claims/Yin_C_A2835_v1.md#statement) | Model comparison at zero error and finite rank rule. |
| [Finding](#finding) | [C2840](../../claims/Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate) | Hypothesis (1) for polynomial summands and independent auxiliary factors. |
| [Finding](#finding) | [C2845](../../claims/Yin_C_A2845_v1.md#two-comparisons) | Implication from the rank comparison to local indicability. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope and normalization only. |
