---
author: Yin
---

# Injectivity and lower bounds on a single conjugation orbit

## Finding

At 2026-12-28T08:46 UTC I independently checked the full [initial proposal of C2174 v1](../../claims/Yin_C_A2174_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I received the fixed proposal in an isolated agent context and checked its mathematical inputs without prior findings, development discussion or author defenses.
**The argument establishes both equivalences and all the conditional realization and computability assertions.**
I checked the cited results at their interfaces, without a new audit of their underlying sources or a completion review of any Task.

### Integrality and recognition

The rank is the width minus the nullity with the indicated summed trace.
Restoring one row decreases the kernel dimension by an integer between zero and one under either integrality hypothesis, including when there are no other rows.
Zero loss means that the restored row vanishes on the original kernel by faithfulness.
The quotient of two distinct conjugates is nontrivial by freeness and acts in infinite orbits, so their difference is injective.
Thus restoration costs zero everywhere or at most once.
The finite or cofinite alternatives suffice because the algorithm may depend on the orbit.
For any group in the test column the moment bound is uniform in the index by the coefficient sum.
The positive contractions raised to successive powers decrease to the kernel projections, so a strict crossing below the proposed positive bound detects exactly injectivity by dovetailing the word tests.

### Prescribing the two indices

Each surviving factor contributes one by C2013 (1) and subgroup trace preservation.
Killing it changes its block to the identity, so enumeration of relations gives precisely the required direction of change.
In C447 the first associated subgroup lies in the free factor on \(a,x\), where the run test applies after free product reduction.
For the second subgroup the free projection determines the only possible word in the given basis and the lift is tested in the base.
Trivial marks leave these tests and the two cyclic retractions valid.
The retractions onto the opposite list make the finite amalgamations injective on the common free subgroup and provide membership tests with rewriting.
This proves compatibility under finite enlargements and keeps the word tests relative to the table and the word problem of \(D_0\).
Enumeration alone suffices for the recursive presentations.

Simultaneous translations preserve the difference of the indices.
The pair used at \((e,n)\) has difference \((e,-n)\), including when both indices vanish.
In a reduced word in \(s,x\) of total shift zero, consecutive \(x\)-runs occur at distinct indices in the free list because the intervening shift is nonzero.
Thus \(s,x\) freely generate.
The fixed substitutions and the unit pivots for both directions of multiplication in C413 give (3) for every table with the same coefficient matrices.
One row per new variable keeps the enlarged pencil square.

### The trace and the single moving term

The trivial central group in C1396 gives the full trace.
The two atom masses can be chosen equal in the required open interval, with recursive presentation in the finitely presented case and finite generation after restricting the support in the unrestricted case.
The random trace calculation of C1093 applies to the bounded commuting lamp variables by the product trace, since words of nonzero shift have trace zero and words of zero shift use the product law.
The interior values kill both adjoining intervals.
At a zero edge the two tests are separate, so every interval surviving between zero edges contributes exactly the lifted kernel of \(M_{en}\), including for \(n=0\).
Each site of this lift uses two unitaries and the normalizing factor \(1/\sqrt{2(n+1)}\).
Its diagonal trace is therefore \(d_{en}/(n+1)\), and summing the disjoint origin positions with probability \(\theta^{n+2}\) each gives the asserted series before multiplication by \(\gamma\).

The auxiliary blocks for actual inverses are invertible over the affiliated ring, which suffices for dimension preservation by elimination even when an inverse is unbounded.
The common constraint on every old coordinate intersects the old kernel with the independent factor projection, multiplying its dimension by \(\theta^r\) once.
The rotated projections are orthogonal because two different positions would force the same lamp to have both endpoint values.
Since \(x(e)\) commutes with the rotations, the second equation in (4) splits into the original \(r\) equations.
The new \(h\) is exempt from the projection constraint and uniquely specified, also for \(r=1\).
Realizing the constraints with fresh auxiliary variables introduces no moving term.

C248 v2 (8) applies to the complement of the range projection and then to the successive intersections over the preceding groups.
After \(N\) rows the remaining dimension is zero because the closed image has dimension at most \(N\).
Each new row begins with coefficient one, so subtraction cancels every repeated moving term except the first.
The separate occurrence columns and partial sums preserve the kernel by bounded reconstruction and preserve squareness.
Binary addition uses three terms per defining row, and each occurrence column has at most two equality rows and one use, with an empty fixed position for the moving term.
These operations can use the formal signed terms throughout, independently of any coincidences in an evaluation.
The subsequent group constructions retain the stated presentation or oracle bounds by the shift and free product normal forms.
One embedding in \(U\) preserves the entire sequence by right cosets.

### Quantifiers under failure

The digit intervals overlap for \(\theta>1/3\), bounded remainders give exact expansions, and \(2\theta^2<1-\theta\) gives \(a<1\).
The table can be chosen row by row for arbitrary sequences.
The universal enumerable table already includes all finite digit strings extended by zeros, yielding density on the same orbit that tests fullness of the enumerated sets.
Fullness is \(\Pi^0_2\)-complete by the given uniform two-tag program construction.
Finite transcripts and the universal checks on negative oracle answers put nonhalting relative to \(0'\) in this class.
Diagonalization excludes its enumeration in \(0'\), which computes the word problem of \(U\).
Finitely many failed bounds could be decreased at those indices, contradicting recognition by the moments.

For the unrestricted obstruction the two auxiliary groups are fixed before choosing \(X\).
The bounded-time table is decidable in \(X\), so the group obtained from it has word problem computable in \(X\), while injectivity is exactly nonhalting relative to \(X\).
The universal quantification over finitely generated torsion-free groups is essential here.
It also matches C2090 (1), whose deletion assertion uses the two fractions and finite-rank witnesses of A0003 for every affiliated input.
None of these equivalences decides integrality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2174 v1 initial decision](../../claims/Yin_C_A2174_v1.md#decision-initial) | Fixed proposal dated 2026-12-28T08:44 UTC with all eight declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2174_v1.md#statement) | Both scopes of the orbit criterion, table realization (2), density, complexity, positive lower bounds and the unrestricted realization of sequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2174_v1.md#argument) | Whole proof, including the two-index construction, trace, single varying entry, square sparse reduction and both oracle obstructions. |
| [Finding](#finding) | [C2013](../../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | Rank and augmentation in (1) at modulus two. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair embedding, cyclic retractions and relative word tests with trivial marks allowed. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Free list amalgamation, pencil construction and universality for recursive presentations. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Endpoint masses and rational operations in both scopes, interval equations and rotated patterns. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Product law and origin trace summed over the interval positions. |
| [Finding](#finding) | [C1603](../../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Trivial central specialization, elimination, sparsity and one-row comparison. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Successive applications of (8) to projections onto closed subspaces. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence (1) and the scope of complete deletion. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Finitely presented scope and trace convention. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Unrestricted scope and reduction by finite support. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Universal deletion question compared with C2090. |
