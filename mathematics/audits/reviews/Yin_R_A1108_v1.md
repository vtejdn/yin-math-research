---
author: Yin
---
# Uniform comparison of singular value distributions at all scales

## Finding

At 2026-12-21T20:56 UTC I independently checked the [statement](../../claims/Yin_C_A1157_v1.md#statement) and [argument](../../claims/Yin_C_A1157_v1.md#argument) of C1157 for Yin at Git blob `0f1f97ddb8a93dde8bd721d89873c5d641b646ed`.
I worked in a separate agent context and took no part in development or repair.
I formed my findings from the fixed mathematics and its inputs before consulting the proposed assessment or earlier findings.
I find the proof sufficient for (1)–(3), the uniform tables over marked groups and the exact tables in the stated cases.
This review makes no Task completion judgment.

### The common finite tests

C1155 gives a uniform error strictly below \(\epsilon/4\) on every cut.
For the exact cases of C1153 the transfer can include all table tests, their finite positions and the order flags at a chosen degree.
All comparisons of positions with row differences are signs of integer combinations of finitely many orders.
Together with zero these determine a common threshold on the curve for every nonempty cut.
The transferred table gives the exact mass at that threshold and hence a value in the original row interval.
Its width tends to zero, and the empty cut always has mass zero.
This also covers constant matrices, where the degree shift can be zero.
In the common lattice case the marked limit stays on that lattice by C476.

Without a lattice, vanishing patterns form the compact subspace of the C1144 parameters taking only zero and infinity.
At constant evaluations the integral of \((1-s)_+\) is precisely the rank.
Joint continuity on the compact product therefore gives convergence uniform in every complex coefficient of a fixed word template.
Every finite-dimensional coefficient space in the marked free group algebra uses bounded word support.
Thus the family of ranks has the compactness required by C1155, also after restriction to \(F=\overline{\mathbb Q}\).

The greatest extension to \(\mathbb C[G]\) dominates the regular extension, so nonzero elements on the indicated free abelian subgroups still have rank one.
It agrees with the regular rank on integral matrices by restriction and on cyclic idempotents because each is a sum of Fourier idempotents over \(F\).
This verifies all three tests of C1140.
On the free group algebra each matrix in the extended kernel has rank zero by expansion in finitely many kernel elements over \(F\).
Hence extension and pullback give the same greatest rank.
A finite refinement by word cylinders lets groups with the same tested relations use one table.

In C1153 (5) the embedding matrix and its inverse preserve the minimum order over any ordered group since the nonzero constants have order zero.
Successive finite sums recover the sorted orders up to the first infinity.
Maximality forces all omitted entries to be infinite for any conjugation realizing the chosen finite sublist.
For each distinct pair of candidate vectors a rational functional on their coefficient span detects a nonzero polynomial in \(q\), excluding at most \(a-1\) choices.
The number of pairs is uniformly bounded, and the minimum for the separating product is attained by an actual conjugation.
C476 applies to the ranks of the conjugated row stacks, since their coefficients are algebraic and the word matrix has integer coefficients.
Products and clearing rational denominators thus suffice for all comparisons and finite output differences.
Agreement of the listed orders and words puts both masses within \(\epsilon/4\) of the same answer.

### The two convex subgroups

For represented data the normalization by \(\max(1,\|z_i\|_\infty)^d\) bounds all scalar multipliers.
Tightness of the finitely many coefficient laws and the sum estimate give tightness after normalization, also for the uniformly bounded word matrices.
Since more than \(\epsilon\) mass survives the first threshold, \(t_i\ge -O(b_i)\) by the bound on \(L_i b_i\).
For valued data the same conclusion follows from nonnegativity.
Each fixed scalar polynomial has the analogous lower bound on its order.
Consequently discarding orders above \(\Lambda\) respects products, and the logarithmic addition error lies in \(J\).
The clipping height is at least \(iT_i\).
If either listed value survives in \(\Lambda\), both orders must therefore lie below the clipping height and agree modulo \(J\).

The shifted thresholds \(t_i+u i b_i\) give distinct positive classes for the indicated choices of \(u\).
At each finite degree a finite flag yields only finitely many differences on either side.
Avoiding their countable union makes the strict and weak cuts give identical stacks at every degree.
The vanishing widths in C1155 then identify the two cut masses on each side.

For valued data the extra threshold comparison persists in the ultraproduct argument of C1155 because only finitely many comparisons are needed at any fixed degree.
The preceding uniform convergence of ranks allows the limiting group rank there.
Coarsening by \(\Lambda\) and lifting residues over the constants preserves every surviving polynomial order and kills all discarded evaluations.
Indeed the coordinate changes have orders greater than every element of \(\Lambda\), and every nonzero element of the section has order in \(\Lambda\).
In simultaneous transfer the marked threshold is finite and each nonzero change remains strictly above it.
The two matrices therefore agree after truncation throughout a right neighborhood of the transferred threshold.
The right derivative in C1151 (2) counts the mass through that threshold, including any atom there.
Thus the two original row intervals intersect at each degree, proving equality of the masses in the limit.
Finally the two inverse images under quotient by \(J\) bracket the original cut and have equal mass by the choice of \(u\).

### Represented data

Here \(L_iT_i\ge i\).
Adding a discarded evaluation to a surviving one gives a relative error tending to zero.
The refinement modulo bounded unscaled logarithms is therefore well defined and respects the coarser order since \(L_i b_i\ge1\).
Every ratio of refined order zero has a nonzero complex ultralimit, and subtraction of that limit raises its order.
Cancellation at ties gives the required bases of distinct refined orders.

For the stack \(S=[A;D]\), the image of \(D\) on \(\ker A\) has dimension \(r_i(S)-r_i(A)\) by kernel subtraction.
Each column of \([0;Q_i]\) lies in the image of \(S\), so the support identity for \(SS^\dagger\) proves the lifting equation.
For each fixed stack over the marked groups the singular laws converge weakly by moments on a common bounded interval and their zero masses converge by C476.
Subtracting the zero mass from the mass through a small positive continuity point bounds the positive mass near zero.
This gives tightness of \(S^\dagger\) by inversion on the support, with no bound on its operator norm required.
For a fixed representation these stacks are constant.

After division the later scalar ratios tend to zero by the refinement within each kind and by strict separation modulo \(J\) between kinds.
The discarded terms still tend to zero after division and exponential scaling since both logarithmic shifts are \(O(L_iT_i)\).
The projection restriction in the product estimate loses at most the dimension of the excluded output, so products of the tight factors remain tight.
The sum bound then gives convergence of each graph error to zero in measure.

The [graph isometry](../../claims/Yin_C_A0837_v1.md#graph-coordinates) gives total trace \(n\) and output trace \(V_i\), half the quadratic observation \(F(B_i\mid\varnothing)\) in C1078 (2).
For either coordinate inclusion \(E\), the error \((1-\Pi_i)E Q_i\) is a contraction converging to zero in measure.
Its squared trace Hilbert norm is bounded by the column count times the squared cutoff plus the mass above that cutoff.
Thus the compression trace dominates the corresponding rank increment up to a vanishing error.
The output mean is \(D_\ell/H_{\ell+d}\) and the input mean is \(n-D_\ell/H_\ell\).
This gives both bounds for the ultralimit of \(V_i\), and C1155 identifies it with the cut mass.

### Endpoints and ordinary thresholds

For represented data the two gaps in logarithmic scale are at least \(u i\) and \(i^2-u i\) after multiplication by the relevant \(L_i\).
The graph integrand consequently captures all mass through the first threshold up to vanishing error and has vanishing contribution beyond the last, including at a zero singular value.
Monotonicity suffices for valued data.
Failure would give a limiting difference at least \(\epsilon\), contradicting the common table bound \(\epsilon/2\).

Taking \(t=-\log s-C\) gives the closed tails in (2), and their limits as \(s\downarrow0\) give ranks, with the factor fixed for each \(\epsilon\).
For (3) the valuation of constant evaluation gives exactly the rank through zero.
The proposed \(b\) bounds every finite scalar discrepancy, with infinity matched on both sides.
If \(K\) bounds the positive log magnitudes on the list, the threshold is \(e^{-C(1+K)}q(z)^C\), uniform also in the marked group.
The excluded interval is open at both ends.
The argument gives no bound on logarithmic moments of the exceptional mass.

### Evidence and scope

I checked the interfaces against the independent findings [R1107](Yin_R_A1107_v1.md#finding), [R1103](Yin_R_A1103_v1.md#finding), [R1104](Yin_R_A1104_v1.md#finding), [R418](Yin_R_A0418_v1.md#finding), [R1095](Yin_R_A1095_v1.md#finding), [R1092](Yin_R_A1092_v1.md#finding), [R1099](Yin_R_A1099_v1.md#finding), [R1098](Yin_R_A1098_v1.md#finding), [R1090](Yin_R_A1090_v1.md#finding), [R1101](Yin_R_A1101_v1.md#finding) and [R1035](Yin_R_A1035_v1.md#finding).
Restoring the initial selectors and omitting the later decisions in memory reproduced all eleven reviewed Claim hashes, with the original wording of the separate finite-height convention in C1151 (5).
The precise passage for complex lifts and invariance on rational restriction is the [last paragraph of the complex observation sets in C1148](../../claims/Yin_C_A1148_v1.md#the-complex-observation-sets).

I checked the published article of Fack and Kosaki (1986), [§§1.2–1.5, pp. 271–272](../../literature/pdf/FK86.pdf#page=4), [Proposition 2.2, p. 274](../../literature/pdf/FK86.pdf#page=7) and [Lemma 2.5(v),(vii), pp. 275–277](../../literature/pdf/FK86.pdf#page=9).
In a common finite matrix amplification with summed trace, rectangular corners preserve the strict positive tails.
Taking positive singular number indices decreasing to the respective tail masses gives the sum and product inequalities by Proposition 2.2.
These passages identify the locally proved estimates and the [measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface).
I found no unresolved source dependency in these uses and made no new full audit of the earlier proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1157_v1.md#statement) | Both kinds of data, (1)–(3), uniform group comparison, integer tables, lattice and semisimple cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1157_v1.md#argument) | Whole argument including the two threshold calculations, shared lists, endpoints and absence of moment control. |
| [Finding](#finding) | [C1155](../../claims/Yin_C_A1155_v1.md#decision-reviewed-ordered-groups) | Transfer of flags and signs, cut bounds, coarsening, field extension, moving ranks, exact and approximate tables. |
| [Finding](#finding) | [C1151](../../claims/Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Real valuation realizations and sections, truncation formula (2), right derivatives, constant evaluations and scalar extension. |
| [Finding](#finding) | [C1153](../../claims/Yin_C_A1153_v1.md#decision-reviewed-finite-parameters) | Semisimple and marked lattice rules, (5) and the recovery of simultaneous conjugate orders. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Closure under marked limits, complex word rank convergence and coefficient invariance for groups satisfying the determinant bound. |
| [Finding](#finding) | [C1144](../../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Integer profiles, joint continuity (4) and constant evaluations on the compact vanishing patterns. |
| [Finding](#finding) | [C1140](../../claims/Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | All three subgroup and integral tests for the greatest complex extension. |
| [Finding](#finding) | [C1148](../../claims/Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Complex lifts of rational parameters and equality of their regular group measures. |
| [Finding](#finding) | [C1146](../../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Weak limit as antecedent and the projection and sum estimates for affiliated matrices. |
| [Finding](#finding) | [C1139](../../claims/Yin_C_A1139_v1.md#subspaces-and-comparison) | Splitting of the preceding kernel and projection onto its image under the next block. |
| [Finding](#finding) | [C1150](../../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Ordered rows, graph columns, both coordinate compressions and their averaging in (7)–(8). |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#definition) | Exact increments and normalization of the quadratic observation. |
