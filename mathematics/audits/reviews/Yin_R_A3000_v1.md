---
author: Yin
---

# Independent review of the simultaneous comparison at different spectral precisions

## Finding

At 2027-01-02T02:42 UTC I found the full [statement](../../claims/Yin_C_A3006_v2.md#statement) supported by the [argument](../../claims/Yin_C_A3006_v2.md#argument) of C3006 v2, including the separate transfer assertion.
I reviewed this version in isolation for Yin, without participating in its development.
I first read the fixed claim and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), then checked the cited mathematical inputs below.
I used no development discussions, earlier versions, assessments or prior review findings.

### Realization on one table

On \(d/k\) copies the summed trace is \(d\).
The [real projections in C2870 v2](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) each take one unit of this trace in decreasing spectral order.
Even a cut inside an atom reduces every \(f(X)\), since all these operators are scalar there.
Thus each conjugated identity coefficient on the diagonal is the cell integral multiplied by \(d\), and the off-diagonal entries vanish by orthogonality of the reducing projections.
The [approximation in C2919](../../claims/Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) applies in the free product for \(d\ge5\).
Conjugation costs at most \(2R\) times the normalized square error before taking identity coefficients, which deletes all other Fourier coefficients.
This estimate is independent of \(f\).

For the [order in C2966](../../claims/Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices), [C2967](../../claims/Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label) supplies the required limiting spectral law.
The [matching argument in C2972](../../claims/Yin_C_A2972_v1.md#stability-and-the-prescribed-table) extends to finite \(q\) because \(P^q=I\) makes each rotation preserve that law, including when \(q=1\).
For arcs of diameter at most \(\delta\) with null boundaries, matching leaves a fraction \(\alpha\to0\) unmatched and costs at most \(\delta^2+4\alpha\) in squared normalized norm.
One conjugation transports the whole table, and realification duplicates both real targets while preserving the errors.
The phase factor cancels in conjugating \(B(f_i)\otimes I_a\).
For either sign of \(e_i\) the extra compression error is at most \(2R|e_i|\) times the distinguished matrix error.
Only finitely many exponents occur.

After fixing the operator tolerance \(u\) in [C2962 (2)](../../claims/Yin_C_A2962_v1.md#simultaneous-approximation), the increase in each multiplication error is at most \(3u\).
In final dimension \(D'\) each required binary difference is bounded by \((N_0-1)l^2C/D'\), with \(C\) fixed before amplification.
The [defect sum](../../claims/Yin_C_A2966_v1.md#the-two-differences) costs at most another factor \(|\mathcal E|\) since \(l\ge3\).
These estimates give no smallness assertion for the individual costs or for a joint lattice on all letters.
Repetition and input permutations retain all [identity columns](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes).
Right composition by \(L^{e_i}\) and left shifts by \(s^{-e_i}\) preserve admissibility and give (1) exactly, independently of labels for other powers.

### Volume comparisons

In (4) the full interpolation dominates \(\kappa I\otimes\sum_i T_i\), hence is uniformly invertible along the segment.
For each \(i\), \(C^{-1/2}(I\otimes T_i^{1/2})\) has norm at most \(\kappa^{-1/2}\).
Cyclicity then bounds the corresponding half-trace derivative by \(\|B_i-B'_i\|_2/(2\kappa)\), as in [C2961 (8)](../../claims/Yin_C_A2961_v1.md#shifted-real-volumes), even for singular \(T_i\).
Grouping an arbitrary path law at each changed position gives a total coefficient at least \(\kappa^{N-1}I\).
Division by \(N\) cancels the number of replacements, so this uniform correlated comparison holds between the prescribed and transferred models.

For the regular tuple, [C3005's pair argument](../../claims/Yin_C_A3005_v1.md#bounding-the-regular-volume) uses the actual maximal-weight letter in both terms of the derivative.
Inverse order gives the required sign for \(1/2\le r<1\), and at \(r=1\) the comparison is exact.
For \(r\le1/2\) the antipodal construction avoids equal labels almost surely.
In both cases the equal pairs dominate the corresponding averages of the \(G_i\).
Only these latter letters need a common law for \(D_*\le D\).

The transfer itself requires no separation of residues.
For the [cycle construction](../../claims/Yin_C_A3005_v1.md#anticommuting-matrices-on-a-cycle) one can use \(h=q\) when finite and any \(h>\max_{i,j}|e_i-e_j|\) otherwise.
Distinct residues give pairwise anticommuting involutions on every block and each cell has multiplicity \(h2^{h-1}\).
Their fixed eigenspaces allow either ordering of the two means for each function.
After lowering the other letters to \(g\), squaring the traceless sum removes all cross terms.
Using \(\sum_{i\ne j}p_i^2\le ru\), the difference from the proposed product lower bound is at least
\[
 r^2 AB(1-z^2)+ru\big(2Cz(1-z)-w^2\big).
\]
This is nonnegative since \(C\ge z\) and \(w^2\le\min(z^2,(1-z)^2)\le2z^2(1-z)\).
Equal multiplicities and the half-trace give one quarter of the log product, also at coincident eigenvalues.

The opposite-cell loss converges to \(D_*\) by bounded convergence at continuity points of the decreasing list for \(g(X)\).
Finite uniform nets and contraction of cell averaging give uniform \(L^1\) convergence for the entire compact family.
Since \(0\le r\le1\), this also controls the reference volumes uniformly in the weight and choice of letter.
The log bound on \([\kappa,R]\), [sorting in C1192](../../claims/Yin_C_A1192_v1.md#area-between-tails) and dimension-independent stability in C2972 give the required list and letter errors.
Both raw volumes therefore lie up to arbitrarily small errors in the same interval of length \(D\).
The choice of a maximal letter for this comparison leaves the subtracted letter arbitrary.
Tensor factorization gives both per-position assertions for product laws.

For constant paths, zero weights may be discarded in the maximum.
Each \(T_i=e^{-2v(B_i)}B_i\) has centered log bounded in absolute value by \(\log(R/\kappa)\).
The [spectral tail estimate in C3005](../../claims/Yin_C_A3005_v1.md#removing-a-constant-choice-in-all-tensor-positions) uses only these facts after centering.
Restoring the unweighted sum from its average costs \(\log m/(2N)\).
Retaining a maximizing term gives the lower endpoint, including at \(N=1\).
The two residuals thus differ by at most one interval length, and the maxima differ by at most the largest letter error.
Choosing the excess in the raw bound and the individual letter error each below \(\eta/2\) gives the real estimates in (2) for every \(N\) with one choice of data.
The arithmetic bounds stop at \(N_0\).
No analogous regular comparison for arbitrary correlated paths follows here.

### Cubic scope and sources

For either orientation in [C2957](../../claims/Yin_C_A2957_v1.md#two-templates), the relative element \(s^{e_j-e_i}\) is nontrivial and belongs to \(\Delta\) by hypothesis.
The [square selection in C2956 (4)](../../claims/Yin_C_A2956_v1.md#the-changed-graph) is injective, so its omitted-zero logarithm divided by the matrix size equals the full volume of its Gram matrix.
Passage to \(\Gamma\) by right cosets and common right multiplication preserve this volume.
Gram domination and division by two give the lower bound \(-(\log2)/2\) for each regularized pair, proving (3) and the stated constant since \(R\le10\).
The [reductions and divergent input in C2957](../../claims/Yin_C_A2957_v1.md#transfer-to-the-original-questions) remain available by taking the finite table in the cyclic subgroup generated by \(a\), where irrational rotations exclude every finite detected order.
Each finite family from C2951 (4) has a common positive floor, which need not persist as the precision grows.
This comparison does not settle the determinant bounds in the contract.

I found no missing direct source for these steps.
I used the linked upstream results at the indicated scopes and checked their applicability without re-auditing their full proofs or underlying external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3006 v2 statement](../../claims/Yin_C_A3006_v2.md#statement) | All hypotheses and conclusions, including the separate finite model transfer and (1)–(4). |
| [Finding](#finding) | [C3006 v2 argument](../../claims/Yin_C_A3006_v2.md#argument) | Entire proof and direct input applicability, including mixed functions, tensor laws and the cubic application. |
