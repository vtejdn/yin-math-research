---
author: Yin
---

# Independent review of disintegration over a central function algebra

## Finding

At 2026-12-20T10:33 UTC, an isolated agent outside proof development reviewed the complete [statement](../../claims/Yin_C_A0924_v1.md#statement) and [argument](../../claims/Yin_C_A0924_v1.md#argument) in the [initial revision](../../claims/Yin_C_A0924_v1.md#decision-initial) dated 2026-12-20T10:29 UTC.
The agent received the fixed claim, the applicable rules and human scope, with access to the necessary inputs and Task contracts.
This initial review used no development discussions, author defenses or previous findings on the claim.
The argument establishes the full statement, including the interval example.

### Measures and conditioning

The axioms match [JZ19 U001](../literature/JZ19/Yin_U001.md#epic-rank-linearization), with \(\rho(I_n)=n\).
The block factorization of a sum gives subadditivity, and a cutoff equal to one on the union of finitely many test supports dominates each test by the product inequality.
The telescoping decomposition for a cover uses each selected index once, so it bounds the rank by the sum of the corresponding open values.
For disjoint open sets, with cutoffs \(h_i\) as in the proof, the factored block in position \(i,j\) is \(h_i h_j(f_1+f_2)B\).
It vanishes off the diagonal and equals \(f_iB\) on the diagonal, giving additivity.

Every open neighborhood of a test support admits the same test.
This gives the compact approximation used in the outer measure argument.
For closed \(C\), the compact set \(J\) approximates \(m_B(O\setminus C)\), which dominates \(m_B^*(E\setminus C)\) whenever \(O\supseteq E\).
The disjoint neighborhoods therefore give the required splitting in the correct direction.
The resulting finite Borel measure is regular, so its open values determine it.
A common cutoff gives both the lower block bounds and affinity, and simultaneous open approximation preserves the rank inequalities on Borel sets.
The two factorizations through scalar diagonal matrices give \(\mu_B\le\min(m,n)\mu\), including on null sets.
Conditioning thus preserves all axioms and normalization.
For nets, finite positive sums of open superlevel indicators approximate a nonnegative continuous test uniformly from below.
The open lower bounds and convergence of total masses suffice for weak convergence.

### A single domain for the germ ranks

Removing all null cells discards one set determined by the partitions and \(\mu\), independently of the matrix.
For each remaining \(x\), every cell \(C_j(x)\) defines a normalized rank on all matrices.
Each axiom involves finitely many bounded coordinates and is closed under their common ultralimit.
The annihilation condition defining \(I_x\) is stable under addition by multiplying witnesses, and centrality gives both ideal actions.
Cells shrink into the neighborhood of a witness, where every supported test kills the entry.
The limiting rank vanishes on matrices over \(I_x\) by entrywise subadditivity, so changing a lift leaves its rank unchanged.
This also excludes a zero quotient on the chosen domain, even for a noninjective central map.

For fixed \(B\), the averaging identity gives orthogonal increments in \(L^2\).
A first crossing at \(h\) is decided by the level \(h\) cell, where the mean square at level \(j\) dominates the squared level \(h\) difference from \(b_i\).
Summing over the disjoint events and taking \(j\) to infinity bounds the crossing probability by \((\lim_j\|b_j\|_2^2-\|b_i\|_2^2)/\delta^2\), tending to zero.
Countably many positive rational thresholds exclude nonzero tail oscillation almost everywhere.
The ultralimit therefore agrees with a measurable limit up to a completed null set for this matrix.
Bounded convergence recovers every cell integral, and each open set is an increasing union of unions of contained cells at successive levels.
This determines the Borel measure and hence the density almost everywhere for each matrix separately.
No intersection over the uncountable matrix family occurs in this last step.

For the converse, a cutoff has zero germ outside its support and unit germ where it equals one locally.
Compact exhaustion of an open set recovers its integral in the supremum, also for the unit.
Thus conditioning on complementary sets of positive measure gives distinct base probabilities and distinct ranks.
A point mass forces the same base in each component by affinity, and surjectivity of the quotient map makes pullback injective on ranks.
This gives both directions of the extremality criterion and uniqueness of the point.

### Commutative case and example

An invertible pivot of size \(r\) contributes exactly \(r\), and every residual entry is a signed larger minor times an inverse unit.
For fixed \(B\) only finitely many minors need simultaneous scalar equality almost everywhere.
All larger minors vanish in value, so under that equality the residual has rank zero, including when \(r=0\).
An empty residual contributes zero.
Nonzero minors persist under uniform convergence, giving lower semicontinuity of the integral.
The scalar approximants have error at most \(1/j\) and rank at most the mass of the nonzero set.
Together with the lower bound this proves the converse.
Domination of ranks implies domination of base probabilities on opens, hence everywhere by regularity.
Equal total mass forces equality, which proves maximality even with only scalar lower semicontinuity.

Both interval algebras admit the stated cutoffs and local reciprocals, including at the endpoints.
For positive ultralimit rank, finitely many minors suffice to select a witnessing minor of maximal size on an ultrafilter set.
Each component must agree on every scalar rank since those values are zero or one.
The adjugate then forces the component rank of the whole matrix to be at least that maximal size, and the convex average forces equality.
Zero rank follows directly by nonnegativity.
A test supported away from zero vanishes eventually along \(1/j\), whereas the coordinate never vanishes there.
This verifies the point mass and strict loss under evaluation.

### Source checks and limits

For the outer measure criterion and integration steps I checked [Tao, Definition 1.7.2 and Theorem 1.7.3](../../literature/pdf/Tao11--author-preliminary.pdf#page=197) and [Corollary 1.4.47 and Theorem 1.4.49](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) in the author's preliminary version.
The splitting argument is given locally.
Fatou applies to nonnegative Borel ranks and dominated convergence to the completed cell functions bounded by the fixed smaller matrix dimension on a probability space.
I accept these standard inputs at that scope.

[Hung and Li, Proposition 5.12](../../literature/pdf/HL23--arxiv-v4.pdf#page=20) gives the largest lower semicontinuous dimension function below a rank on a unital \(C^*\)-algebra.
Their [Example 5.4](../../literature/pdf/HL23--arxiv-v4.pdf#page=17) gives coordinate rank \(1/2\) and square rank zero on the continuous interval algebra.
These comparisons and the [holomorphic scalar test](../../claims/Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) supply no premise for the germ argument.
I found no unresolved source use and made no full independent audit of those sources.
The finding concerns this central algebra result only and gives no Task completion or group rank integrality verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0924_v1.md#statement) | All hypotheses and conclusions, including nonfaithful central actions, completed coordinatewise uniqueness, the converse, extreme ranks and scalar lower semicontinuity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0924_v1.md#argument) | Full measure construction, simultaneous descent, cell convergence, integration, extremality, local elimination, maximality, interval example and source uses. |
