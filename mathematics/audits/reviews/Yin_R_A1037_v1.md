---
author: Yin
---

# Small singular values over a central circle

## Finding

At 2026-12-21T12:09 UTC I found that the [argument of C1080 v1](../../claims/Yin_C_A1080_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1080_v1.md#statement) under the indicated hypotheses.
I reviewed the working file with Git blob ID `bf9ab2aede1b216de4e22a84ade0537a072f6e4e` for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input, scope, human requirements and rules without proposer dialogue or defenses.
I formed my initial findings from the mathematics before consulting the assessment tables and the reviews of the inputs.
This review makes no Task completion assessment.

### First variation and integration

The right translations commute with the left ones by associativity of the section products.
The identity vector is cyclic on both sides and its state is tracial by conjugacy invariance.
The section gives a Fourier identification even for an unbounded cocycle.
Each even moment of the singular values is the character applied to a finite group-ring expression, and the common norm bound gives weak continuity.
Multiplication by the indicator of a central cut gives the restricted integrals with the same sum trace.
Upper semicontinuity of the zero mass gives \(f\le\nu\), and the punctured neighborhood argument gives upper semicontinuity of \(f\).
At each rational intermediate height the exceptional points are isolated in the same subspace of a second countable space, hence countable.

Undistortion bounds the defining infimum for \(\varphi\) below, and the integer values and equivariance give exactly one zero in each coset.
The two word length estimates give finite phase ranges separately for each fixed left and right multiplier.
After differentiation the kernel and cokernel compressions annihilate the terms involving differentiated right translations.
The resulting intertwiner belongs to the matrix space over \(M_a\) by the tracial commutant theorem.
Its kernel inside \(\ker X_a\) therefore has the stated trace.

For \(s/d\to0\), the norm bound on \(X_t\pi_t(s)\) gives the two range constraints on every weak operator limit, the second after projection and division by \(t-a\).
Positivity and contractivity give domination by \(\pi_{Z_a}\).
At fixed \(\delta>0\) the correction \((t-a)\eta\) tends to zero and the error on the complement of the spectral cut has upper limit at most \(\epsilon/\delta\).
This gives the reverse domination on \(Z_a\) by taking \(\epsilon\) arbitrarily small.
Testing on the fixed coordinate vectors and choosing a diagonal sequence for the upper limit proves (1), including the use of \(s=0\) for \(f\).

The high level in the separated case has nonempty proper measure support because the strict sublevel is nonempty and open.
Every endpoint of a complementary arc is approached by other points of the high level since Haar measure has no atoms.
On the adjacent arc the low bound holds almost everywhere.
In the alternative \(m_k(a)>f(a)\), the punctured upper limit bounds the nullity uniformly below \(m_k(a)\) on both sides.
In both (2) and (5) the gap gives the same positive lower bound for every fixed \(\delta\) once the arc is sufficiently short.
The integration length \((s/\delta)^{1/k}\) eventually fits that arc for every such \(\delta\), so sending \(\delta\) to zero after the lower limit in \(s\) gives divergence.

### Localization and the two estimates

The Gram argument uses only an adjoint-closed coefficient algebra and a finite faithful trace.
The leading columns of a square unit are injective, so each leading Gram block is an affiliated unit and its successive scalar Schur complements can be inverted in the division closure.
The block realizations give the reverse inclusion for \(A_a\) and for the group algebra.
Centrality survives formal inversion, and reduction by \(u\) gives precisely the fiber presentation since all fiber pivots lift.
Balancing a row and a column after multiplying both by the pivot inverse balances each inverse entry.
Hence the map made injective by first Tor vanishing identifies with the zero map from \(K_a/K_a^2\) to \(D_a\).
This part of C431 uses no division ring assumption.
Idempotence modulo \(uS\) gives \(I=uS+I^N\), and both inclusions in (8) follow since \(u\in I\) and \(j<N\).

In (9) the two pivot defects have equal traces tending to zero.
Families of vanishing rank form an ideal stable under unrestricted scalar rescaling, so a fixed expression may be replaced by its combined pivot representative.
The inverse tail estimate uses only weak continuity at the chosen character and injectivity there.
Splitting off small ranks controls sums and products, including multiplication by a factor tending to zero in measure.
The elimination shears leave \(-V_t-E_t\) because \((1-H_t^\dagger H_t)H_t^\dagger=0\).
The off-diagonal blocks cost vanishing rank.
Along each sequence the perturbation splits into a norm-small part and a part of vanishing rank.
After discarding the latter, convergence of moments follows from the uniform bounds and the unperturbed group-ring moments.
Thus lower semicontinuity of the bordered rank works even in the distorted case.

If \(K_a=0\), the vanishing estimate follows by scalar multiplication by \(u^N\).
In the other case the cut on the column at \(a\) and the cut on the row at \(t\) give bounded operators before products between different characters are taken.
Removing the range of \(L_t(1-H_t^\dagger H_t)\) from the output cut costs at most the pivot defect.
Expanding the displayed identity for \(F_tV_tE\) then cancels the terms involving \(T\).
The remaining Lipschitz estimate and the split of the common vector bound the tail trace by \((c_\eta/M'+\sqrt\eta)^2\) before restoring the discarded output.
This proves the scalar estimate by first choosing \(\eta\), then \(M'\).
Products at the same character give the required power for every \(I^N\).

### The intermediate scales

The lifted inner inverse in (10) makes the residual vanish under \(\rho\).
Multiplication by \(u^j\) puts it in \(I^{j+1}\), so (8) supplies the next lift whenever needed.
In the induction for (11), the term from (10) and the residual in \(I^N\) have bounds in measure of orders \(s+d^N\) and \(d^N\) before division by \(u^{j+1}\).
Since \(\lvert e^{it}-e^{ia}\rvert\) is comparable to \(d\), the induction holds also at \(s=0\).

Telescoping \(1-p\) puts \(X_j\) on the right in every term, exactly where (11) applies after multiplication by \(\Pi_t\).
The other comparison follows from \(Xp\) over \(I^N\) and the inverse bound on the complement of the cut.
Consequently \((1-p_t)(1-\Pi_t)\) and \(\Pi_t p_t\) approximate \(1-p_t\) and \(p_t\) in measure under the respective scale restrictions.
Their ranks are bounded above by the traces of \(1-\Pi_t\) and \(\Pi_t\).
At the common scale \(d^{k+1/2}\), (12) forces equality in rank subadditivity.
The kernel of \(1-\rho(p)\) and the image of \(\rho(p)\) are then nested affiliated summands of equal trace dimension, hence equal.
This proves idempotence without assuming idempotence of any lift.

At order zero the inner inverse identity gives the kernel rank.
The nested intermediate scales give monotonicity and the separate comparisons at zero and \(\delta d^k\) give (4).
For the first order comparison the diagonal choice \(d_i<\delta_i^2\) ensures \(d_i^2=o(\delta_i d_i)\) as well as \(\delta_i d_i=o(d_i)\), so (3) and (1) give the same value.

### Group consequences and limits

In C1074 the spectral variable for \(X^*X\) is the square of the singular value.
Subtracting the observation from rank removes the atom at zero.
The bound on the remaining integral by \(b_X(\sqrt{s})+ns\) converts a sequence for (6) by squaring its scales, and the lower bound \(b_X(s)/2\) gives the converse.
For \(k\alpha_X\ge1\) the divergence in (5) excludes even a finite lower limit in (6).
A missing intermediate rank then gives a strict gap at an endpoint of \(\{f<y\}\), where the adjacent interval has \(\nu=f\) almost everywhere.
Thus empty interior suffices for the restriction on the set of possible ranks, including when all these ranks are rational.
The denominator and division ring consequences retain the hypotheses for all matrices.
The border subtracts an integer pivot size, so integral group ranks make every nonzero scalar in \(D\) an affiliated unit.

Under the finite conjugacy class condition the central Fourier coefficients are supported on \(\langle h\rangle\).
The finite bound on scalar nilpotence indices is exactly the one used for the central witness in C788.
Its support is proper and nonzero since the complementary projection lies outside \(D\).
Elimination on each measurable central cut gives the stated trace integral for every realization, so the two nullities occur on sets of positive measure.
Only the support enters this calculation, which validates the choice of one contraction and one realization per support.
When \(D=R\) the graph formula in C174 uses an affiliated unit \(1+u^*u\), giving a constant unitary lift even for unbounded \(u\).

In the Laurent example the chosen first column completes to a unimodular matrix, and separating the exponents leaves a unique leading monomial of fixed modulus.
Each root disk of radius \(O(s^{1/q})\) cuts an arc of at most that order.
The maximal minor estimate bounds the measure where any positive singular value is small, with at most \(n\) values counted per fiber.
Constant polynomials, zero matrices and the zero-variable fiber require no positive degree estimate.
The powers of \(h-1\) exclude a common exponent, also after appending a zero block.
The [direct product comparison](../../claims/Yin_C_A0132_v1.md#statement) concerns the separate maximal-rank criterion.
The argument gives no general power bound or automatic fiber hypotheses from torsion-freeness.

### Evidence checked

I compared the selected passages with [R1031](Yin_R_A1031_v1.md#finding), [R718](Yin_R_A0718_v1.md#finding), [R373](Yin_R_A0373_v1.md#finding), [R740](Yin_R_A0740_v1.md#finding), [R176](Yin_R_A0176_v1.md#angular-contractivity) and the [self-review of C131](Yin_R_A0165_v2.md#division-closure-criterion).
For C1074 and C788, restoring the initial selector and omitting the later decision reproduced the reviewed Git blob IDs.
For C766 the same check succeeded after also reversing the documented notation change for the matrix quotient outside the estimates used here.
I checked the adaptations in C1080 directly and used the earlier findings only at their applicable input scopes.

I checked the [undated 338-page Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition), printed pp. 97–99 and 102–106, including Theorems 7.1.1 and 7.2.8 and Propositions 7.2.1 and 7.2.3.
The fiber trace vectors realize the [standard representation](../literature/AP18/Yin_U002.md#ap18-u002).
The [qualification on polar commutation](../literature/AP18/Yin_U003.md#polar-commutation) is respected since affiliation uses unitaries in the commutant.
The affiliated algebra results apply to each square amplification with normalized trace and to rectangles as corners, with ranks rescaled to the sum trace.
I accept these inputs at the stated scopes without a full review of their foundational proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1080_v1.md#statement) | All first and higher order conclusions and both group consequences with their actual quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1080_v1.md#argument) | Whole proof including (1)–(12), both alternatives for the localization kernel, integration and the examples. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Formula (4), spectral variable, trace convention and the deficit at zero. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients) | Central cuts, relative inverses, truncation, the common vector and perturbed ranks, with the extensions at an arbitrary character checked here. |
| [Finding](#finding) | [C431](../../claims/Yin_C_A0431_v1.md#decision-reviewed-central-cyclic-towers) | Balancing inverse entries, the first Tor implication and reduction of ideal powers. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar block realizations and successive Gram inversions for the group and the twisted algebras. |
| [Finding](#finding) | [C788](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Parts 2 and 3 giving the central witness under bounded scalar nilpotence indices. |
| [Finding](#finding) | [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Graph projection, constant lift and angular probability for elements of the division closure. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Spectral and polar data, operations on affiliated operators and finite amplifications in the tracial setting. |
