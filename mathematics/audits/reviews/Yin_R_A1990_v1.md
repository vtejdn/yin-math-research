---
author: Yin
---

# Independent review of the scalar transfer, deleted outputs and simultaneous paths

## Finding

At 2026-12-27T04:48 UTC I independently checked the full [initial proposal of C2023 v1](../../claims/Yin_C_A2023_v1.md#decision-initial) dated 2026-12-27T04:46 UTC for Yin.
I was an isolated reviewing agent with no part in developing the proof.
I formed my findings from the fixed statement, argument, [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs below, without development discussions, drafts, defenses or prior verdicts on C2023.
I then checked the selected decisions and review coverage of the six dependencies.
The argument establishes (1)–(8) and the stated consequences under the specified divisibility assumption.

**Concentration.**
The unsigned counts for C2006 (11) and C2008 (3) apply before any rows are discarded.
After removing the explicit diagonal powers, the cost of each stage is at most \(e^{CP}\) over the entire polynomial array.
Since \(4\|C'\|/Q\le e^{-cP}\), any fixed \(J_0\) with \(cJ_0>C+2\) gives the required tail.
For each early stage C1222 (6)–(9) charge \(O(jnP^{1-\alpha})\) wires including adjacent connections, with at most linear copy cost in their uses.
The augmentation doubles the inputs and has bounded column and row sums, so each affected input starts only boundedly many word chains of length \(O(\log P)\), each entering a bounded sum.
The fixed number of bounded degree splitting rounds, the signed paths and the completion blocks in C1483 increase the count by a bounded factor even with arbitrary incidence pairings.
Each last link takes one old column and introduces \(l_g=O(P^{10^{-10}/2})\) coordinates by C1484.
Thus \((1+l_g)\log P=O(P^{\alpha-\beta})\), proving (2).

The retained copies of \(a-1\) give the corner lower bound in C2006 and the Haar arc of trace \(2/3\).
The summed trace gives \(\|WU\|_{2,\Gamma}=\sqrt{2D/3}\).
The complement of the input spectral projection costs at most \(e^{-3\theta L/8+o(L)}\) by C2006 (5) on the full array.
Discarding late rows in the projected comparison costs at most \(e^{-P}\) by the corner contraction.
Even after squaring, the error is \(o(1)\) since \(D\) is polynomial.
The compressed trace is \(|I|p\) by right translation, giving (1) by (2).
Polar decomposition in the finite algebra identifies the two spectral masses, and injectivity allows the entire mass \(p\) in the negative logarithm.

**Columns and deletion.**
In each chosen component every color at a retained input occurs exactly once.
Recombining the output parts of C2008 (2) therefore gives the stated prefix multiplied by \(Y\) on the left and by \(h^{-a}\) on the right, with the scalar rescaling in C2008 (4).
Recombination cannot increase the coefficient sum.
The distinguished coordinate survives every prefix with \(a\ge1\) when kept, and distinct input cosets prevent its cancellation before applying \(Y\).
The norm after applying \(q\) is at most \(e^{-4\kappa L+a\ell+O(P)}\), since the inverse diagonal factor has modulus at most one.
Here \(a\ell\le2\kappa L+o(L)\), proving (3) with room to spare.
Right translations preserve this estimate and the corresponding bound for \(Y\).

For the range projection \(R\), forgetting \(E\) has kernel \(R\wedge E\) on the closed range and dense image in the reduced closed range.
Polar decomposition gives its kernel trace as the indicated rank difference.
With \(B\) the compression of \(q\), the part of \(R\) above the cutoff contributes at most \(e^{2\kappa L}\mathrm t_H(F^*BF)\le d e^{-\kappa L}\) to \(\mathrm t_H(BR)\).
The lower bound follows by subtracting at most the trace of \(E-(R\wedge E)\) from \(p|E|\).
The two positive singular laws agree away from zero even for rectangular \(F\).
Jensen at each column bounds the positive logarithm by the asserted cost with a constant independent of \(d\), so (4) also holds for a divergent negative integral.
Faithfulness puts all rows of unit rank loss simultaneously under \(R\), giving (5).
With integral ranks any nonzero intersection with one row has trace one.
Since \(Lp\gtrsim P^{1+\beta}\), the small cost hypothesis excludes the specified cancellations with arbitrary group ring coefficients.
For scalar coefficients the support differences in an abelian coset generate a finitely generated free abelian group, including the trivial case.
Fourier transformation gives constant generic rank off the zero set of a nonzero maximal minor for a nonzero matrix, and the zero matrix has rank zero.

**Simultaneous paths.**
Transport along a spanning tree makes the tree labels trivial and the other labels generate the closed path group, including parallel edges.
Right coset decomposition preserves the trace, and the Gram matrix doubles the omitted-zero logarithm.
C451 supplies the sofic case by the integer product of nonzero Gram eigenvalues and upper semicontinuous truncation at zero.
For the ordered tuple the stabilizer is the intersection of the conjugates of \(\Gamma\).
The edge labels telescope to \(g_a^{-1}s(P)g_a\) on a loop at \(a\).
In particular the coordinate maps have a common kernel as in the paired comparison of C1947.
Distinct colors arriving from one input at the same output still give distinct labels there.
Extension by zero and scalar injectivity give rank \(|A|\).
The relative cost in (4) is \(o(p)\) even for a fixed choice of injective intermediate column since \(P\log L/(Lp)=O(P^{-\beta}\log L)\).
This yields (6) by deleting all outputs and (7) by iterating one inverse color.
At the stated radius the logarithmic growth is at least a constant times \(P^{\beta/2}\).

In the finite window, take any surviving root counted in (8).
Its remaining balls up to radius \(R\) have closed path groups contained in the original one at radius \(R\).
Growth by more than \(1+p/8\) at every step up to \(R\) would exceed \(M\).
At the first slow step, removing the larger ball removes every output of the smaller ball, with ratio at least \((1+p/2)/(1+p/8)\ge1+p/4\).
One color injects the residual inputs into the residual outputs.
Thus the original excess is at least \(p/4\) times the number of removed inputs, which include every root counted in (8).
For fixed \(t\) the factorial ratio differs from one by \(O_t(b/n_*)\) when \(b/n_*\to0\), and for \(t\le n_*/2\) it is at most \(e^{2tb/n_*}\).
Together with \(\log M\le t\log n_*\) these give both stated regimes and the zero excess case.
Depth \(2R+1\) gives generating loops of length at most \(4R+3\), with the determinant conclusion applying to the group they generate.

The selected independent findings [R1973](Yin_R_A1973_v1.md#finding), [R1975](Yin_R_A1975_v1.md#finding), [R1173](Yin_R_A1173_v1.md#finding), [R1440](Yin_R_A1440_v1.md#finding), [R1441](Yin_R_A1441_v1.md#finding) and [R393](Yin_R_A0393_v1.md#determinants-and-center) cover the corresponding fixed arguments used below.
I checked those interfaces and found no unresolved source use in C2023.
This review neither reaudits every upstream theorem nor establishes existence or impossibility of the transfer.
Both torsion-free lower bounds remain outside its conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A2023_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T04:46 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2023_v1.md#statement) | All hypotheses and conclusions, including mixed columns, exact cancellations and both regimes for the tuple length. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2023_v1.md#argument) | Whole proof of (1)–(8), constants, uniformity, component restrictions, subgroup tests, local bounds and remaining scope. |
| [Finding](#finding) | [C2006](../../claims/Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Prescribed data, (5), unsigned paths, initial corner, (14) and tree transport in (15). |
| [Finding](#finding) | [C2008](../../claims/Yin_C_A2008_v1.md#decision-reviewed-short-intervals) | Prefix division, stage costs before restriction, integrality, rescaling and coefficient bound in (2)–(4). |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Parameters, repeated circuits, connecting wires, copy trees, bounded sums and word lengths. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Degree reduction, signed paths, degree completion and the single source of each replacement. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Specified indicator construction, polynomial sizes and the final link cost. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for sofic groups applied to Gram matrices. |
| [Finding](#finding) | [C1947](../../claims/Yin_C_A1947_v1.md#a-separate-restriction-on-the-colored-paths) | Comparison only with the common color product and conjugate labels for two starts. The tuple argument proves its own identity. |
