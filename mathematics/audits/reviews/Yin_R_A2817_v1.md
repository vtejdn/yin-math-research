---
author: Yin
---

# Independent review of the row and block tests in C2828

## Finding

At 2026-12-31T22:11 UTC an isolated agent for Yin reviewed the entire Statement and Argument of C2828 v1.
The reviewer had no part in developing the proof and received the fixed mathematical text, the input sections listed below and the Task contract, without prior findings or development discussion.
The argument establishes both estimates in (3) for the stated formats, with the same finite data for all errors and depths.
The supporting results were taken as given and checked for applicability.
Their underlying proofs and source audits were outside this review.
The cited input sections supply the substantive results used here, and I found no missing source for a further substantive step.
The conclusion leaves the general determinant questions of A0006 v2 open, since the rank hypotheses restrict the instances and the kernel integrals may be infinite.

### The two quotients and the calculation rule

In the quotient by quantities bounded by integer multiples of \(e\), the strict inequalities \(ne<1\) preserve a positive identity.
The scalar gap excludes a proper nonzero kernel projection because it and its complement would have ranks summing to at least \(2\delta>1\).
Applying this to both supports of each nonzero kernel scalar gives the division ring \(F\).
The separation, maximality and degree independence in C1587 apply through the construction of \(D\) in the further quotient by rank of standard part zero.
C1588 confirms that this step needs no hierarchy hypothesis on \(Q\), and gives Hughes freeness from maximality.
All the rank reductions below take place before this further quotient, so that the loss on lifting back is controlled by \(e\).

The difference and arithmetic inequalities and C1587 (6) allow finite unions of valid test lists and enlarged constants, giving a unital subring \(B\) containing \(F*Q\).
Faithfulness of the ordered rank gives stable finiteness in the ambient ring and hence in \(B\).
For the calculation in C2823, a tuple word of the required label differs from the prescribed lift by a kernel unit.
The calculation thus lifts to C1587 (7) with projection one and relative inverses.
When all inversion inputs on both sides and the final center are units in \(B\), their defects vanish.
The first inequality forces both support complements of the boundary to have rank zero.
Its inverse in the ambient ring then has controlled upper integral by the second inequality, since all the inverse costs on the right are those of elements of \(B\).
This proves the required unit implication in \(B\).

For \(H\in\mathcal H\) inside \(Q\), the degree hypotheses restrict to the finitely generated subgroups of \(H\), and maximality holds on every subgroup of \(H\).
C1586 gives the section on \(D_H\), with compatibility under conjugation by agreement on the generating crossed products.
Taking \(H=J=\{1\}\) in C2823 gives units for every nonzero element of \(R=F*Q\).
This supplies the right Ore extensions of C2826, including those for amenable subgroups.

### Elimination

In format 1 each shifted block has integral ordered rank by elimination over its own embedded division ring.
The two closed half-integer bounds therefore force zero or full column rank, including at \(k=1\).
For selected rows of a full block the first \(k\) columns after the left shifts are \(T_iR_i^{-1}\).
Left multiplication by \(R_iT_i^{-1}\) gives the identity, and a remaining row with shifted counterpart \(v\) in \(U_i\) subtracts the combination with coefficients \(vR_i^{-1}\).
The last entry thus loses \(vT_i^{-1}b_i^0\), which belongs to \(D_{H_i}R\) under evaluation.
For a diagonal entry \(s\) of \(R_i\) of label \(g\), the identity \(s x b=(s x s^{-1})s b\) places each summand of that solution coordinate in \(D_{gH_ig^{-1}}R\).
Subtracting corresponding identity rows compares just two such subgroups, as required by C2823.
Clearing the retained last entries by right column operations leaves the other last entries unchanged.
Zero blocks contribute only last entries in \(R\), so even when there are no full blocks the residual column reduces to zero or one pivot.

In format 2 the sum of the integral block ranks is at least \(k-1/2\), forcing full rank in each square block.
Left subtraction with \(WP^{-1}\) gives \(d-WP^{-1}a\).
The same conjugation identity now uses the label of the shifted term of \(W\) on the left of the inverse coefficient.
For each row, C2826 covers the two possible distinct nonamenable conjugates and the entire amenable contribution, including \(d\) via the trivial subgroup.
Thus each residual entry is zero or a unit even when many labels give the same conjugate.
The reduction also covers an empty lower block.
Taking adjoints preserves rank and positive singular value laws with the sum traces, and preserves the allowed polynomial coefficient ring.

### Uniformity and examples

If \(L X S=E\) is the identity block with zeros, then \(Y=S E^\dagger L\) lies over \(B\) and satisfies \(XYX=X\).
Consequently \(X^\dagger X Y X X^\dagger=X^\dagger\).
The two projection costs vanish by the added conditions, which hold at every actual depth since projections have only singular value one off their kernels.
This controls the upper cost of the relative inverse using only the bound for \(Y\) and the arithmetic inequalities.

After lifting, the finite disjunction over integer ranks and the cost comparison for each fixed constant and valid list are clopen in the sign and word coordinates.
The tuple conditions force local indicability, so the label promise applies on every complete table.
A finite subcover gives a common constant and list because any additional used costs are nonnegative.
Compactness then yields finitely many requirements implying those comparisons, also in the case of an empty space of complete tables.
The finite search of C1587 applies with the additional projection and block comparisons, without computing subgroup witnesses.
For every required valid kernel scalar, C1582 supplies two used matrices whose rank difference equals its rank.
Integral test ranks suffice at zero error since each difference is nonnegative and \(\delta\le1\).

If a selected inequality \(\ell e<1\) fails, \(C\ge\ell(m+n)\) for an \(m\)-by-\(n\) target suffices since the two clipped integrals sum to at most \(u r(X)\).
Otherwise the same finite implications apply separately at every \(u>0\).
Multiplication by \(u\) gives \(u t_0=1\) and \(u k_+(T^\dagger)=J^-_u(T)\), since the relative inverse reciprocates the positive singular values.
At \(e=0\) monotone convergence applies on both sides with the same finite list.

For each nonempty entry, removing its first label \(g\) on the left leaves labels \(g^{-1}h\).
The fixed tuples of difference words pull back forbidden patterns by substitution.
Finite unions of the alternatives and finite intersections over rows preserve compactness and enumerable exclusions.
C1584 supplies the larger families with parameters \((0,1)\) and \((s,0)\) for the two examples.
At most two labels give a cyclic or trivial subgroup, with the empty entry imposing no condition.
This also permits all further rows in the single-pivot example since every conjugate is amenable.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2828 statement](../../claims/Yin_C_A2828_v1.md#statement) | Both formats, adjoints, error and depth quantifiers, computability and examples. |
| [Finding](#finding) | [C2828 argument](../../claims/Yin_C_A2828_v1.md#argument) | Entire proof from the ordered tables through elimination and uniform estimates. |
| [Finding](#finding) | [C2823](../../claims/Yin_C_A2823_v1.md#statement) | Calculation rule, trivial subgroup and differences in two right spans. |
| [Finding](#finding) | [C2826](../../claims/Yin_C_A2826_v1.md#statement) | Right Ore extensions and the sum in part 2. |
| [Finding](#finding) | [C1580](../../claims/Yin_C_A1580_v1.md#statement) | Class of groups used in the label conditions. |
| [Finding](#finding) | [C1584](../../claims/Yin_C_A1584_v1.md#statement) | Effective compact families and inclusions for the examples. |
| [Finding](#finding) | [C1586](../../claims/Yin_C_A1586_v1.md#statement) | Assumptions of consequence 2 on each hierarchy subgroup. |
| [Finding](#finding) | [C1582 tables](../../claims/Yin_C_A1582_v1.md#tables-retaining-exact-comparisons) | Tuple, ring, rank, separation and compression conditions 1 through 4. |
| [Finding](#finding) | [C1582 conversion](../../claims/Yin_C_A1582_v1.md#replacing-the-terms-by-word-matrices) | Rank differences and validity of kernel words. |
| [Finding](#finding) | [C1587 statement](../../claims/Yin_C_A1587_v1.md#statement) | Test conventions and scope of the family hypothesis. |
| [Finding](#finding) | [C1587 argument](../../claims/Yin_C_A1587_v1.md#argument) | Ordered comparisons, (6) through (8), quotients, division ring before hierarchy extension and finite search. |
| [Finding](#finding) | [C1588 maximality](../../claims/Yin_C_A1588_v1.md#uniqueness-from-maximality) | Hughes freeness. |
| [Finding](#finding) | [C1588 kernel](../../claims/Yin_C_A1588_v1.md#what-the-kernel-already-determines) | Standard part construction for unrestricted locally indicable quotients. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |
