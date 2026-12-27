---
author: Yin
---

# Central cuts, comparison over cyclic covers and the character test

## Finding

At 2026-12-27T13:31 UTC I independently reviewed for Yin the full [C2085 v1 proposal of 2026-12-27T13:27 UTC](../../claims/Yin_C_A2085_v1.md#decision-initial).
I had no role in the proof development.
I formed my mathematical findings from the fixed statement and argument, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent mathematical inputs in isolation from development discussion and earlier verdicts.
I then checked the selected decisions and the scope of the findings on those inputs.

I find the equivalence, the assertion for every sufficiently large cover in the given sequence, the variants, the examples and (13) correct.
The central approximation in (1) is essential to the argument for the second count.
The comparison does not establish that complements always exist or decide deletion for arbitrary torsion-free groups.

### Action and transfer

With representatives \(v^{-i}\), multiplication by \(v\) decrements the index and has correction \(v^d\) at zero.
The other generators keep the index and have the indicated conjugate corrections.
Rewriting a word ending in \(J\) from the identity coset thus costs at most its original length, also for inverse steps.
The quotient graph has one cycle and \(d\) loops, giving the \(d+1\) indicated free generators after collapsing a spanning path.

For the square root of the average of squares, the squared displacement under \(s\) is at most the average of the squared displacements of the original vector under its \(d\) corrections.
This follows by permuting the list at each point before using the norm inequality.
The bound is uniform in \(d\).
In the two-gap case the two orthogonal complements used in the estimate are invariant under \(G\), and the tests from \(N\) have uniformly bounded rewritten length.
The invariant vectors on the finite conjugacy classes are exactly the central vectors, and averaging a finite permutation image projects onto them.
Each squared displacement of \(p\) is at most the corresponding commutator rank.
Rounding \(Ep\) works because \(f\) commutes with \(p\), so conditioning their squared difference gives \(\min(Ep,1-Ep)\), bounded by \(2Ep(1-Ep)\).
For abelian \(N\) one can simply use \(p\) itself.

The boundary of C2071 lies between \(\beta_S/2\) and \(|S|\beta_S/2\) by the dimension of each join and subadditivity of the increases.
Its border of a rational kernel projection therefore gives the required group-ring complement, even before restricting the cuts.
In (3) the diagonal coset blocks pair with \(f\) as \(\mathrm t(Rv^{-i}fv^i)\), with the width repetitions understood.
The trace of a compressed initial projection is bounded by the dimension of its support, which is the compressed rank since the original matrix has the same kernel.
The central translates commute, so counting levels gives \(\sum_j\beta_S(p_j)\le |S|d\beta_d(f)\), and \(\sum_j\tau(p_j)=d\tau(f)\).
These bounds control both the error in (2) and the support compression error.
In the linearization, each fixed word yields at most \(d\) terms of bounded rewritten length.
Moving a kernel letter past the quotient letters costs bounded length in the same marking, and the triangular equation for an inverse letter has a unit pivot.
The commutator errors of successive column operations add by rank subadditivity.
Identity summands change compressed rank by their width times \(\tau(f)\) and leave nullity unchanged.
This proves (4) with polynomial cost independent of the later choice of \(l\).

### The common free letters and the two counts

In C1003 take every edge algebra equal to \(M_N\), with transport by conjugation.
The regular trace has the required vanishing because the projection to the free quotient of a reduced nonempty word is nontrivial.
The coefficient of each letter acts on the entire transported input, including both its top and lower outputs.
Thus (5) for every \(F\) implies full column rank, with equality in the minimum available at \(F=0\).

For each pair the two eigenspaces are orthogonal and transport preserves the two individual image dimensions.
Before transport the images \((I+X)H\) and \((I-X)H\) span \(H+XH\), whose excess over \(h\) is \(\Delta(H,XH)/2\).
The sign and flip relations bound word length modulo signs by \(2m\).
For the average distance, submodularity bounds a finite tail join's excess over the infimum by the sum of the individual excesses.
Normality gives convergence in rank distance along both monotone limits.
The join of minimizers approaching the maximal dimension contains every minimizer by faithfulness and closure under joins.
Its invariance forces all off-diagonal entries to vanish and all diagonal entries to agree, giving (6).

Enlarging \(T\) by \(p^{\oplus l}\) costs at most \(\delta\) since \(H\subseteq T\).
Replacing a transported \(H\) in one coefficient image costs at most another \(\delta\).
The increase over \(p^{\oplus l}\) is therefore at most \(\gamma+2\delta\).
The constant projections test at least \(l/2\) copies of the corresponding displacement.
For \(b>0\) the diagonal tests at least \(l/(4bd)\) copies for each kernel letter eventually, and the identity coordinates test the lift itself.
The triangle inequality for \(wg\) and \(g\) recovers \(w\).
For \(b=0\) the lift tests suffice.
This gives (7), and \(\beta_d(f)\le\beta_d(p)+2\operatorname{rk}(p-f)\) gives (8) under (1).

Centrality over \(N\) splits \(X_0\) and ensures \(fW\subseteq W\) before extension of scalars.
After extension the top projection contains \(L_0 X_0\) and each \(L_g g X_0\), since \(g x=\alpha_g(x)g\) for each column \(x\) over \(U_N\).
It therefore contains \(LX_0\), so its cut contains \(fL(fX_0)\).
The kernel on \(f^{\oplus n}\) has dimension at most \(k\tau(f)+Q(d)\beta_d(f)\) by (4).
The discarded output \((1-f)Lf\) costs at most \(Q(d)\beta_d(f)\) again.
This proves (9) without commuting \(f\) through a lift.

Inside the copies of \(p\) on \(I^c\), intersection with \(H\) costs at most \(\delta\).
The sum of the deficits of the projected \(K_i\) blocks is bounded by that loss since the submodule lies in the product of those images and the unrestricted remaining coordinates.
On a block with deficit at most \(\delta/M\), transport preserves dimension and both earlier outputs vanish, proving (10).
Counting first the top projection, then \(T\) at zero top output, then the pure \(y\) submodule gives (11).

For (12), each embedding letter contributes in \(\Lambda W\) on its own block because the \(I\) term disappears.
Replacing \(\alpha_g f\) by \(f\) costs at most \(n\beta_d(f)\) per block.
Inside \(\ker\Lambda\) the top projection still includes that of \(fW\).
At zero top output the constant term supplies the pure \(H\) vectors surviving the restriction.
Their loss is at most \(\delta+Mn\operatorname{rk}(p-f)\) by first intersecting with \(p^{\oplus l}\) and then testing just \(B_*\).
The pure \(y\) contribution survives with both preceding outputs zero.
This counts successive images and kernels even when a single letter contributes to several outputs.

The polynomial costs in (8) and (4) precede the choice of exponent.
For any sufficiently large fixed exponent, \(m=O(\log d)\), so eventually \(4m+2M+1\le d+1\) and the two error terms are at most \(\gamma/8\) each.
With \(\delta/M\le\gamma/8\), (11) gives at least \(\gamma/4\) for \(x_1\le\gamma/2\).
Otherwise (12) gives at least \(((M-1)/2-4m-1/4)\gamma\).
Both bounds work also at \(\gamma=0\).

### Recovery, examples and the numerical criterion

The common nonzero scaling preserves the lower tests used at zero \(x\) and the embedded block images under \(\Lambda\).
It makes the \(z\)-block a norm perturbation of the identity of size less than one.
After rational Schur elimination the remaining \(k\) rows inject the kernel of dimension \(k\) into \(U_J^k\), hence fill it by faithfulness.
The case \(k=0\) is immediate.
Undoing the triangular equivalences preserves the comparison on the original kernel.
The injective stack's Gram left inverse on the last output gives a rational frame, and the Gram projection descends by the identity coset column.
The same representation sends rational projections to rational projections for any finite-index inclusion.
Schur bordering a rational input adds an integer to rank and the matching multiple of \(\tau(f)\) to the cut formula up to the rational commutator error.
Thus the criterion extends with a group-ring complement as stated.

In the first example the nonempty finite first support has trivial stabilizer under the free shifts, so the four-regular tree bound applies orbitwise.
Intervals of second lamps give almost invariant vectors for the full marked group.
For the second example the shift moves every nontrivial pure lamp through infinitely many positions, and lamp conjugation changes a nonzero shift by infinitely many distinct differences.
Thus the only central projections are scalar.
A majority projection stays at rank distance \(1/2\) from them, whereas the shift discrepancy is bounded by the probability of a tie on the overlap, tending to zero.
The free lifts commute with the kernel, so this violates (1) at each fixed \(d\).
C2072 applies separately with both free factors infinite cyclic and tests all kernel projections.

For (13), equivariance gives the semidirect product relation with the inverse action on the character index.
The unitary amplification preserves the trace with normalized trace on the new factor, and at the trivial character it fixes \(f\).
After clearing a scalar monomial in each coordinate, C22 bounds the exceptional set by a countable set on that circle for each fixed choice of the preceding coordinates.
Measurability and successive integration give (14).
The support excess for \(ER_\chi E\) is bounded by the rank of its defect from idempotence.
The two off-diagonal commutator blocks have equal rank, and \(C_\chi\) preserves rank on the initial support.
The resulting word bound in (15) is independent of \(q\) because each representation factor is unitary with normalized rank one.

The central Fourier coefficients vanish outside the finite conjugacy classes.
On those classes character averaging retains precisely the terms with \(\phi_i(a)=0\), and Cauchy–Schwarz supplies a summable majorant independent of \(i\).
The limit is the identity coefficient contribution \(\operatorname{rk}(C)\tau(f)\).
The upper estimate at \(1-f\) gives the lower estimate at \(f\) by subadditivity.
No approximation hypothesis enters this calculation.
For the stated choice of \(H\), any nonidentity first lamp has infinitely many conjugates at its position.
The cyclic residue sums therefore separate all required nonzero configurations eventually and the action has finite image.
At rational numerical rank of denominator \(t\), \(t-1\) copies supply the negative residue.

### Dependency and source scope

I checked the applied interfaces against [R2038](Yin_R_A2038_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding), [R2046](Yin_R_A2046_v1.md#finding), [R961](Yin_R_A0961_v1.md#finding) and [R53](Yin_R_A0053_v1.md#whole-argument-finding), and the supporting uses against [R2051](Yin_R_A2051_v1.md#finding), [R2047](Yin_R_A2047_v1.md#finding) and [R2039](Yin_R_A2039_v1.md#finding).
C131 v1 selects [a self-review](Yin_R_A0165_v1.md#group-algebra-criterion).
I checked the deletion interface against the [regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [epimorphism](../literature/JZ19/Yin_U001.md#epic-rank-linearization) source inspection.
The tensor equality detects the regular closure by epicity and the dominion property.
Clearing both outer denominators for the same \(u\) gives \(a\otimes t-s\otimes b\), whose negative yields the contract's commutator sign.
Conversely, balancing and cancelling the two units recovers that equality.
Rational kernel projections for every group-ring input give the rational-input version by bordering and then closure under relative inversion.
Conversely, matrix regularity gives these projections when the closures coincide.
I found no unresolved source use at this scope.
I relied on established upstream results at their indicated uses without repeating the full audits of their own dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2085 v1 statement](../../claims/Yin_C_A2085_v1.md#statement) | Both directions, all sufficiently large selected covers, rational inputs, finite index, action hypotheses, examples, numerical criterion and deletion scope. |
| [Finding](#finding) | [C2085 v1 argument](../../claims/Yin_C_A2085_v1.md#argument) | Whole proof through (15), including both counts on coupled outputs, uniform bounds, recovery and character averaging. |
| [Finding](#finding) | [C2071 v1](../../claims/Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Boundary comparison, initial support compression, rational changes and the complement obtained by bordering. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur presentation for arbitrary groups, rational Gram inverses, changes of kernel projections and relative inversion. |
| [Finding](#finding) | [C2079 v1](../../claims/Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Trace scaling, linearization, removal of auxiliary coordinates, Gram recovery, descent by the identity column and the tree estimate. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure detected by the two fractions and finite-rank witnesses, and equivalence with deletion when the closures agree. |
| [Finding](#finding) | [C1003 v1](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Formula (1) for the full rectangular pencil with conjugation of the whole vertex by every free lift. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank for a bounded operator polynomial on each complex parameter line after clearing negative powers. |
| [Finding](#finding) | [C2084 v1](../../claims/Yin_C_A2084_v1.md#decision-reviewed-comparison-on-cuts) | Support for the paired projections and finite orbit minimization, rechecked here without applying its restricted comparison theorem. |
| [Finding](#finding) | [C2080 v1](../../claims/Yin_C_A2080_v1.md#passing-to-subgroups-and-arranging-the-letters) | Support for permutation averaging and comparison with the full conjugation gap only. |
| [Finding](#finding) | [C2072 v1](../../claims/Yin_C_A2072_v1.md#statement) | Separate all-projection criterion for the direct product example where (1) fails. |
