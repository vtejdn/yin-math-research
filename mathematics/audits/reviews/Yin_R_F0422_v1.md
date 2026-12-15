---
author: Yin
---

# Independent review of the two-level criterion for Brown convergence

## Finding

At 2026-12-15T17:09 UTC I checked the entire [F0418 v1 candidate](../../claims/Yin_C_F0418_v1.md#decision-levels-candidate) for Yin as a separate Codex reviewer outside proof development.
I formed my initial findings from the statement, proof, mathematical inputs, Task and applicable rules without development dialogue, proposer defenses or prior review conclusions.
I then checked the selected evidence for the inputs and verified the corrected finite-size bound for an opposite sign in the last section.
That change preserves the limiting separation used in (4).

The proof establishes (2), all three equivalent conditions, the stated moment and ordinary potential criteria and the sufficient cases including (3).
The two levels must use the same arrays.
Only the centered norm errors have the asserted unconditional moment bounds under weak convergence in probability.
The result leaves open general vanishing of the two-level difference under (D-trunc) and gives no almost-sure conclusion.
This is an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#contract).

### Singular logarithms on the ordinary sites

For any fixed physical restriction the product of the monic determinants equals the output characteristic determinant times the nonzero denominator determinant divided by the monic normalization.
Thus all principal restrictions are invertible off a null set for each sample, including the restriction chosen from its data.
There are finitely many restrictions at each size.
The flag and the compact exhaustion are measurable, with finitely many blocks including multiplicities.
Null sets and arbitrarily small discarded areas therefore cost arbitrarily little joint probability.

The expected initial exceptional fraction is bounded by the sum of the truncated averages.
On its complement the site diagonal is bounded on each patch, and its normalized squared sum is bounded by a fixed multiple of the corresponding empirical truncated averages.
The initial data and level are jointly independent of the strict uppers.
The construction of \(T\) uses all colors and requires no coefficient-dependent rate, by [the two ranges of the recurrence](../../claims/Yin_C_F0416_v1.md#visibility).
The incident edges, diagonals and level determine \(K_a\), and both cross ranges lie in the required sum by Hermitian reflection.
Thus the [reviewed elimination estimates](Yin_R_F0420_v1.md#finding) and [second-index bound](Yin_R_F0421_v1.md#finding) apply even for unbounded \(K_a\).
The general bound starts at index two.

For the zero-diagonal inputs the stronger diagonal log assumptions hold identically.
The [first loss](Yin_R_F0410_v4.md#finding) and [remaining initial list](Yin_R_F0410_v2.md#finding) divided by \(N\) vanish in joint probability with \(H=40b\) in the logarithmic list.
For the rest let \(D_{N,A}\) be the average over the patch of the normalized excess above \(A\).
The [integrated bound](Yin_R_F0398_v4.md#finding) gives \(\lim_{A\to\infty}\limsup_N D_{N,A}=0\) almost surely.
The upper limit of the failure probability at tolerance \(\epsilon\) is bounded by \(\mathbb E\limsup_N\min(1,D_{N,A}/\epsilon)\), which tends to zero by bounded convergence.
This argument needs no log moment on the original diagonals.

Padding, erasing the incident rows and columns and inserting the correction cost \(O(qk)\) rank, with \(k=|T|\).
The [array comparison](Yin_R_F0401_v1.md#finding) allows removal of the diagonal at each fixed level, and bounded failure probabilities can be integrated.
A negative clip at height \(A\) costs at most \(A/N\) for the omitted first loss and \(Aqk/N\) for the padding.
Both vanish for fixed \(A\) before the two excess estimates remove the clip.
For \(k\le N/2\) the [perturbation inequality](Yin_R_F0402_v2.md#finding) bounds the error on the largest \(qk\) positive logs by
\[
        qk\log 2+\sqrt{qk}\,\|(M_a)_{O,O}\|_{\rm HS}=o_{\mathbb P}(N).
\]
All positive logs of the correction occur in that list.
The remaining singular values are dominated by those of the uncorrected block after shifting the indices by \(qk\).
Its squared Hilbert–Schmidt norm and that of \(M_a^0\) are \(O_{\mathbb P}(N)\), so the positive excess vanishes after normalization and removal of the clip.
This proves (5) with the first negative loss added back and the positive correction subtracted.
Identity blocks contribute zero throughout.

### Specialization and the common scalar

For an irreducible quotient over \(\mathbb C(w)\) the trace radical is a two-sided ideal by cyclicity.
Over an algebraic closure, vanishing power traces force every eigenvalue to vanish, since the distinct nonzero eigenvalues would give an invertible Vandermonde system for their positive multiplicities.
If a radical element \(u\) has \(uv\ne0\), its image vector generates the entire module and some algebra element \(a\) has \(auv=v\).
This contradicts nilpotence of \(au\) in the radical.
This proof uses irreducibility over the given field alone.

The word Gram determinant keeps a basis independent outside finitely many zeros and poles.
The multiplication identities and generator expansions make that span the specialized algebra.
The [numerical simultaneous projection](Yin_R_F0398_v2.md#regular-at-zero) onto the distinct simple classes includes the empty word, hence covers a zero tuple.
Any kernel element has all diagonal blocks zero in a composition flag and therefore pairs to zero with the entire algebra.
The projection is an isomorphism.
Central projections split the module, and within each component \(E_{1i}\) takes the vectors obtained by \(E_{i1}\) back to the basis of the first range.
These vectors span and are independent by the matrix-unit identities.
This justifies a direct sum even for a quotient which splits after specialization.
The rational flag itself specializes off finitely many additional levels by invertibility of its basis matrix.
Word traces agree for both flags, so a polynomial supported on one simple class with trace one recovers its multiplicity in each.
Pivot selection and the countable dense search for an invertible intertwiner give a Borel similarity depending only on \(w\).

The similarity restricts on \(T\) and \(O\) and transports the Schur correction by similarity on \(O\).
For condition number \(\kappa\), the difference of positive log sums is at most \(bk\log\kappa\) by the rank bound and the two singular-value comparisons.
This is \(o_{\mathbb P}(N)\) after exhaustion, irrespective of the largest log.
The determinant on \(T\) is unchanged.

A bordered determinant has size \(bk+r\le2bk\), so the common clearing power suffices and the degree is \(O(k)\).
The term \(r=0\) is a nonzero polynomial by the restricted characteristic determinant, including the constant one for \(k=0\).
At regular levels the bordered minors for fixed \(r\) give the entries of \((-1)^r p^{2bk}\det(\widehat H)\bigwedge^r\widehat K\).
The largest exterior norm uses exactly the singular values above one, with \(r=0\) allowed.
The log of the dimension factor is \(o_{\mathbb P}(N)\) by \(\log\binom{d}{r}\le r\log(ed/r)\) for \(1\le r\le d=b(N-k)\).
For a maximizing polynomial \(c\prod_j(w-a_j)\), one has \(c_N\le |c|\prod_j(1+|a_j|)\).
Each centered root logarithm has bounded disk \(L^1\) norm uniformly in the root, and the pointwise upper bound uses only the degree and \(c_N\).
This gives (9) by the [bordered minor calculation](Yin_R_F0407_v2.md#finding), since the fixed clearing polynomial costs \(O_R(k)\) in the same norm.
All estimates use one sample-dependent family of polynomials independent of the level.

Subtracting the zero-diagonal formula cancels \(N\log|\det L_w(0)|\) and leaves the denominator terms in the order \(\log|\det Q(X)|-\log|\det Q(W)|\).
The signs in (5) therefore give \(b_N-Z_N\) after division by \(mN\).
The output limit for \(X\) applies to the same fixed R1 realization, proving (2) with no assumption that either term is tight.

### Two independent levels

The [centered kernel](Yin_R_F0397_v1.md#power-tests) maps weak convergence into every finite local norm continuously, with a deterministic norm bound for probabilities.
This proves the centered moment assertion for every positive power, and bounded continuous tests give convergence of the means.
Subtracting two copies of (2) cancels the scalar and leaves errors tending to zero by the union bound.
The centered norm limits thus imply the two-level condition.

Conversely the difference of centered potentials at the two levels is uniformly bounded in second moment by the disk bound, so convergence in probability gives convergence in mean absolute value.
Conditional on the arrays, averaging the second level and using Jensen bounds the normalized disk \(L^1\) error from the sample average by this mean difference after expectation.
For each smooth compactly supported test the two constants disappear under the distributional Laplacian, leaving \(2\pi\) times the signed measure test.
The countable test argument gives vague convergence on a further almost-sure subsequence, and the limiting probability has full mass.
This proves weak convergence in probability under every cross-size coupling.

For \(V_N\) or \(V_N-b_N\), convergence at an independent level makes the difference from \(Y_N\) tight since that difference is constant over the disk.
Thus the disk \(L^{2p}\) norm is tight.
The area above any fixed tolerance tends to zero in probability by integrating indicators.
On this area Cauchy–Schwarz bounds the integral of the \(p\)-th power by its square-root area times the \(p\)-th power of the tight norm.
The converse uses the conditional probability bound clipped at one.
This proves the ordinary potential criterion, and subtracting the centered convergence gives the log moment limit in (3) when \(Z_N\) vanishes.

### Sufficient cases

The pointwise liminf in (4) permits a countable exhaustion by uniform positive lower bounds and starting sizes.
On each such patch the level remains independent of the original inputs and all active coefficient norms have positive lower bounds.
The second test of F0417 therefore applies with the original \(T\), including any inactive colors in its construction.
The [phase metric](Yin_R_F0410_v3.md#finding) is invariant under the prescribed conjugation by reparametrizing the unit phases.
An opposite sign contributes \(1-2/N+|\sum_i\lambda_i|^2/N^2\) because the sum omits \(i=l\).
The corrected lower bound suffices whenever the actual signs have positive coefficient distance.
Also \(1-\Re(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j})\ge1-|\rho_{il,j}|\), giving the average-deficit example.

At zero coefficient distance invert the intertwiner in the definition of \(r\) to get \(SB_j=\sigma_j B_j^{\mathsf T}S\).
Irreducibility makes it invertible and its transpose proportional to it with sign \(\tau\).
The Borel normalized choice has bounded inverse on further patches.
The Schur complement of the left-multiplied full matrix is exactly \(SS_a\) since the left multiplier on \(T\) cancels in the inverse.
Transposition preserves the sign \(\tau\) on this complement and on the ordinary principal block, hence also on \(SK_a\).
These are both hypotheses of the first test of F0417.
The conjugation is deterministic on each active set and sign pattern and commutes with restriction.
Vanishing excess from index one implies the required individual normalized loss bound.

For scalar nonconstant blocks, Fubini over the countable family of principal restrictions gives almost-sure invertibility for almost every fixed level.
Dividing by \(\gamma\) scales the complement by \(1/\gamma\) and changes any finite negative log by at most \(|\log\gamma|\).
The noncollinear argument uses the proof of F0403 v2 at the fixed nonzero shift, beyond what follows directly from its random-level statement.
The combined diagonal on \(O\) is bounded by \(\sum_j|B_j|/\gamma\) and has vanishing normalized squared sum in probability.
The spread and second-index estimates apply to the common set.
In the small-coordinate projection the removed ordinary sites meet this bounded diagonal and the polynomially bounded off-diagonal part.
The arbitrary extension on \(T\) needs no norm bound because projection error is controlled by the residual.
The simultaneous principal dimension test uses only reflected rows off the pivot.

The single-site quadratic tests use the full original matrix and its almost surely invertible principal minors before intersecting with the selected regular sites.
Thus their independent row law is intact.
The two noncollinear coefficients separate nearly equal squared directions, while separated directions use the two mixed identities at a common third regular site.
All required inverse ratios come from the ordinary corner, where the second singular value controls the remainder.
The reference realization fixes the phase for the original pseudovariances.
With the ordinary cap from F0416 the diagonal error tends to zero in the normalized residual, and the two transpose equations retain drift \(2z\ne0\).
The erased columns absorb the unrestricted extensions and the final rectangle test uses only unexposed internal edges for each fixed choice of sets.
No probability estimate here requires area averaging at the chosen shift.
One may integrate the resulting bounded failure probabilities over the level afterwards.

For a nonreal coefficient line the rotated Hermitian resolvent bound transfers by inverse compression.
For a real tuple, each coefficient is a root of the corresponding rational matrix characteristic polynomial.
The square-free root branches are locally holomorphic away from finitely many levels.
A nonconstant branch has a null real locus by local inversion away from isolated critical points.
The constant possibilities are finite by rational identity and evaluation at a regular level.
Any remaining positive-area occurrence of a fixed nonzero real tuple would force the characteristic determinant at a real scalar input annihilating the monic block to vanish identically, contradicting the nonzero leading coefficient supplied by R1.
This handles the scalar case without any regularity assumption on the chosen Borel flag.

The [spike example](../../ledger/Yin_L_F0080_v3.md#skew) is consistent with the criterion.
Normalizing its pencil at zero input gives off-diagonal blocks \(W_2/z\) and \(W_1+t e_1e_1^{\mathsf T}\) and identity diagonal blocks.
The two matrix units act irreducibly, and this is the monic realization of the reversed product with identity denominator.
The two products have the same characteristic polynomial.
Normalization preserves the inverse norm of the ordinary complement since the constant left factor is unitary.
On the stated annulus the spike therefore forces a large last loss despite leaving all eigenvalues unchanged.

### Source scope

I found no unresolved source or attribution issue in the new argument.
I used the reviewed inputs at the interfaces specified below, including bounded free evaluation and the Brown potential limit for zero diagonals.
I did not re-audit the underlying publications or the full internal chains of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0418_v1.md#statement) | Full assumptions, construction, joint probability, equivalences, moments, ordinary criterion and couplings. |
| [Finding](#finding) | [Sufficient cases](../../claims/Yin_C_F0418_v1.md#classes) | All three tests, combinations on subsequences, examples and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0418_v1.md#singular) | Entire argument beginning with (5), common sites and both clipped tails. |
| [Finding](#finding) | [Rational splitting](../../claims/Yin_C_F0418_v1.md#rational) | Trace radical, word basis, specialization, complete reducibility and measurable similarity. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_F0418_v1.md#coefficient) | Determinants, correction, bordered polynomials, (6)–(9) and derivation of (2). |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_F0418_v1.md#two) | Same-sample subtraction, centered norms, Laplacian, tightness and all implications. |
| [Finding](#finding) | [First index](../../claims/Yin_C_F0418_v1.md#last) | Corrected opposite-sign bound, intertwiner, both tests, fixed-level scalar argument and branches. |
| [Finding](#finding) | [Array law](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0394_v4.md#statement) | Fixed affine R1 domain, matrix polynomials and normalized traces. |
| [Finding](#finding) | [Free input](../../claims/Yin_C_F0394_v4.md#proof) | Bounded invertibility and Brown formula for R1. |
| [Finding](#finding) | [Flags](../../claims/Yin_C_F0394_v4.md#compression) | Compact patches, determinant on physical restrictions and integrated bound (9) for zero diagonals. |
| [Finding](#finding) | [Simple classes](../../claims/Yin_C_F0394_v2.md#rank) | Surjectivity for the union of distinct numerical classes, including the empty word. |
| [Finding](#finding) | [Output law](../../claims/Yin_C_F0406_v4.md#statement) | Probability limit for the R1 potential of the zero-diagonal tuple. |
| [Finding](#finding) | [Full block](../../claims/Yin_C_F0406_v4.md#axes) | Random-level first loss at zero diagonal, equation (3). |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0406_v4.md#finish) | Conclusion of (3) under the ambient joint law. |
| [Finding](#finding) | [Initial list](../../claims/Yin_C_F0406_v2.md#statement) | Indices from two through the fixed logarithmic cutoff at zero diagonal. |
| [Finding](#finding) | [Intertwiner](../../claims/Yin_C_F0406_v2.md#exact) | Orientation, transpose sign and Borel choice. |
| [Finding](#finding) | [Distances](../../claims/Yin_C_F0406_v3.md#statement) | The two metrics in (1), phase convention and exact equivalence. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0416_v1.md#statement) | Auxiliary data, revealed edges, both ranges and scalar spread. |
| [Finding](#finding) | [Common set](../../claims/Yin_C_F0416_v1.md#choice) | All colors, restricted outputs and construction independent of the level. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0416_v1.md#visibility) | Coefficient-independent choice of scales and cap at a fixed fraction. |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0417_v1.md#statement) | Unrestricted correction, excess from index two and both sets of additional hypotheses. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_F0417_v1.md#signed) | Actual pencil, active norms, separation and first loss at independent levels. |
| [Finding](#finding) | [Transpose test](../../claims/Yin_C_F0417_v1.md#restore) | Common conjugation and sign of both multiplied blocks. |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0397_v1.md#weak) | Diagonal removal, padding, low rank and fixed-level singular limits. |
| [Finding](#finding) | [Positive sums](../../claims/Yin_C_F0398_v2.md#proof) | Inequality (7) on the first \(qk\) decreasing singular values. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0403_v2.md#minors) | Exterior powers, dimension and uniform disk estimate from a maximizing coefficient. |
| [Finding](#finding) | [Scalar complement](../../claims/Yin_C_F0403_v2.md#proof) | Rescaling, inverse corner, second loss and fixed-level hypotheses. |
| [Finding](#finding) | [Small coordinates](../../claims/Yin_C_F0403_v2.md#gaps) | Simultaneous principal tests and projections with unrestricted extensions. |
| [Finding](#finding) | [Phase exclusion](../../claims/Yin_C_F0403_v2.md#phase) | Full row pivots, pairs, reference phase and final rectangle at nonzero drift. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform finite disk norms, continuity and root estimates. |
| [Finding](#finding) | [Spike example](../../ledger/Yin_L_F0080_v3.md#skew) | Illustrative obstruction to vanishing of the last loss alone. |
