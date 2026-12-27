---
author: Yin
---

# Independent review of the simultaneous singular value estimate for coupled channel maps

## Finding

At 2026-12-27T05:20 UTC I independently reviewed the [statement](../../claims/Yin_C_F0691_v1.md#statement) and [complete argument](../../claims/Yin_C_F0691_v1.md#argument) in the version dated 2026-12-27T05:15.
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed candidate, the scope of its dependencies and the Axis B question, and checked the cited arguments and necessary definitions without development discussions, author defenses or prior review findings.

**The proof establishes (2)** for the stated fixed \(m,L\), simultaneously for the bounded lists in (1), including the further common site compressions.
I found no unresolved mathematical step in this claim.
In particular the bound supplies (7) of the coupled rank reduction with \(L=2l\) and slots \(\rho_j A_j,\rho_j B_j\) satisfying (1).
The derivative test (5) there and the convergence question for singular evaluations remain outside this conclusion.
Below I write \(D_{\rm q}\) for the bound on the number of quotient coordinates per site called \(D_1\) in the pairing argument, to distinguish it from the first channel matrix.

### Coefficients and observable rows

The auxiliary matrix units act on both sides of \(U\mathscr R_a\), since the input algebra contains them and the output algebra is its conjugate by \(U\).
The same holds for \(U\mathscr I_a\) by the ideal property.
Extracting one auxiliary entry and relocating it with matrix units therefore recovers the full amplification of each channel space.
The extra copies of \(Q,Q^*\) have only constant simple types over the coefficient field.
The simultaneous prescription on the diagonal types can be chosen in the noise ideal with identity on the active types and zero on all constant types.
A high power kills the extra summands, and its compression by lifts of the original pure selector is upper triangular with identity diagonal on the active coordinates and zero elsewhere.
A polynomial vanishing at zero gives the identity of this corner by invertibility there.
This works separately for input and output and gives idempotents in every power.
Word expressions on the original summand lift to the full direct sum, so sandwiching the lifted maps also gives the original active corner extended by zero.

Right multiplication by the input selector puts the corner in \(U\mathscr I_a\), and the output selector preserves that space.
At stabilized power \(k\), a word in power \(k+1\) can be expanded using auxiliary units and at least \(k+1\) normalized noises.
Commuting the leading auxiliary unit past \(U\) gives a term with the first noise exposed and a commutator with only positive colors because \(U_0=I\).
The tails have at least \(k\) noises in both cases.
Conversely \(U^{-1}(\mathcal H_j\otimes E)\mathscr I_a\subseteq\mathscr I_a\) for every auxiliary unit \(E\).
This proves the claimed space equality, without assuming independent action on equivalent copies.
The fixed full-rank minor gives uniformly bounded coefficients in (3) on each regular compact.

In the amplified equal row pair the output rows are the input rows times the inverse substitution.
After quotienting by the common noise kernel, the new input rows are the span of the old rows times the normalized noises, by taking the annihilator of that kernel.
They remain invariant under all generators, including the normalized drift by the drift replacement.
Iteration places every sufficiently long noise product applied to the trace row in the final row space.
Inserting \(\rho_i\mathbf x\) in copy \(i\) reads \(\rho R\mathbf x\) for the chosen action \(R\).
The coordinate maps are fixed before choosing \(\rho\).
Transposing the substitution gives the transposed output algebra as the input algebra on the opposite side.
Thus the pure output selector has exactly the required action on the conjugated left columns.

### Frames and sources

The closure of the rectangular orbit is invariant under the indicated variations, and coercivity gives a minimum.
The differentiation using interpolation is valid also at the cutoff and at zero since \(\varphi\) is continuously differentiable there.
The two trace terms agree for every Hermitian variation, with the left trace summed over the slots.
Continuity preserves the lower bound on the first \(d\) singular values on the closure, giving \(\lambda\ge 3d/(4m)\).
The maximum-volume estimate uses only linearity in the row, compactness of the projections and homogeneity, including rows of minimum norm zero.
For \(k=\lfloor\delta d\rfloor\) the horizontal matrix loses at most \(mLk\) columns in this estimate and its squared operator norm is at most \(L\).
The positive loss in partial trace has norm at most its trace, hence at most \(mL^2 k\).
Together with the approximation error \(\lambda/100\) this is below \(\lambda/20\) for the stated \(\delta\).
The analogous bound for \(V\) costs at most \(mk\).
Applying positive-form Cauchy–Schwarz to the restricted traces gives (4), since \(I_L\otimes R\) loses at most \(Lk\) columns.
Both vectors are within \(1/20\) of the same unit vector, which suffices for the stated overlap.

The repeated scalar sources make both projections commute with every channel matrix.
The auxiliary kernel images still span \((\mathcal K+\mathcal L)^m\), and their images by \(T_0^*,S_0^*\) are exactly the discarded source directions by orthogonality and the mask on \(T\).
Thus the solution identities of the extended system survive repetition.
The positive singular spaces satisfy the projection constraints and the adjoint frame equation gives \(B^*b'=P^*V\) with the stated sum defining \(b'\).
In particular (5) needs no control of \(P^{-*}b'\).

The common projection \(Q_1\) in (6) costs at most \(D\lfloor\gamma d\rfloor\) columns, so (4) with \(\ell=w_0^*\) retains squared mass at least \(cd/4\).
Since \(T_1^*\mathcal E w=0\), (3) expresses this test through the finitely many \(Y_{w_*^*\mathcal H_j}Q_1\) with bounded coefficients.
A norming complex-linear functional for a term of norm at least \(c'\sqrt d\) gives the same column \(v\) for all rows in (7).
On the other side \(\overline S^*\) kills the conjugated kernel images and yields \(\rho J\overline{P^*}\,\overline V R\).
Applying (4) with the conjugated restriction gives (8) with \(\overline{w_*}\).
In particular the left test with row \((\mathcal H_{j_*}v)^{\mathsf T}\) has scalar modulus \(\lvert w_*^*\mathcal H_{j_*}v\rvert\).

### Visibility and fresh rows

Killing the largest sites costs at most \(D_{\rm q}l_0\) additional columns, leaving total loss at most \(3\gamma d/4\).
The lower bounds (7) and (8) then apply to the remaining columns.
The exterior estimate allows arbitrary source coefficients and uses only \(2s\) distinct Gaussian columns here.
The quotient has jointly injective noises, and the conjugated equations use the conjugated arrays and column spaces.
In the recurrence from \(l_0\), the multiplier at step \(l\) is at most \(1+C_l/l\) with \(C_l=O(1+c_\sigma^{-1})\) in the first range and \(C_l=O(1)\) in the second.
In the upper test the two independent GUE colors have zero coefficients on the retained square and arbitrary omitted inputs.
This leaves the finite map inequalities unchanged.
For positive threshold the lower bound exceeds the upper \(C_2 n e^{-t_d/2}|\rho v|^2\) by increasing the constants of \(t_d\), absorbing the factor \(n/d\) in the first logarithm.
Zero threshold is automatic.

The good sites are determined by the entry laws and the initial exposure.
Given all but one position of the random subset, the other positions cost at most \(D(|\Lambda|-1)\) column conditions.
The left test therefore succeeds at a positive fraction of the available positions, giving the asserted two fractions by expectation.
For a successful site the first term of the difference functional pairs the stack in (10) with \(U\Sigma^{-1}u\), of norm at most \(e^{-t_d}\).
The second pairs \(Pa'\) with \(Vu\), so its dual norm is also at most \(e^{-t_d}\).
Normalization by \(\rho\mathcal H_{j_*}v\) gives the strict test.
For every normalized row and every dual subspace of dimension at most \(D\), imposing the right zeros and the annihilator costs at most \(D|\Lambda|+D\le\gamma d/2\) columns eventually.
The three squared contributions in (10) are each at most one on the retained unit combinations.
Testing the fresh coefficients there gives distance at least \(\alpha_d/\sqrt3\), since (9) at positive threshold counts no deleted site.

The restricted domain uses no kernel projections or other unrevealed data.
For fixed parameters the fresh edges of different tested rows are disjoint, and the threshold divided by the distance is \(O(e^{-t_d/2})\).
The positive Gram determinant clears the dual form denominators, with degree \(O(n)\) for the principal minors because the Gram entries have degree at most four and the row dimension is fixed.
The sign bound is polynomial in \(n\) even with all \(D_t\) included.
The revealed coefficient condition restricts the allowed parameters and need not be counted separately.
Markov on the independent copies for a witnessing parameter, followed by the independent row swaps and the union over patterns, gives \(2n^{C_3}e^{-c_3|\Lambda|}\).
The finite real quantifiers allow arbitrary witnesses, including a positive margin over the threshold when testing the strict inequality for an infimum.
The frame events increase as \(\varepsilon\) decreases to zero.
Taking this limit and then \(C_0\) large gives the stated summable bound over the indices at a fixed level.

### Transfer, large indices and area

Conditioning on the arrays and the projections leaves independent Gaussian coordinates on the complementary site directions, with width loss at most \(2q\dim\ker Q=o(s)\).
For a fixed unit vector one channel component has norm at least \(1/\sqrt m\) on the right or \(1/\sqrt{Lm}\) on the left.
Using this component for the lower bound and summing squared component bounds for the upper estimate gives the fixed subspace test without independence between repetitions.
The rational filter argument allows the entries of \(P^{-1}\) and all the channel matrices as independent parameters.
Applying it first to \(A\) and then, conditionally on \(S\), to \((AS)^*\), gives the pointwise lower factor \(c s/n\) before taking either infimum.
All common site compressions intertwine the channel operations and decrease every singular value for fixed \(P\).
A common positive rescaling of the list rescales \(b_d\) by the same factor, and the zero list gives zero.

Monotonicity bridges the fixed ratio from \(\lfloor c_1 s\rfloor\) to \(R_*m_n\) by increasing the constants, including the one inside the second logarithm.
For \(d>R_*m_n\) the initial site count is at least \(m_n\), so the recurrence uses only the second exterior range.
Choosing \(\kappa_0\) after \(\xi_*\) pays for the enlarged Gaussian net and permits omitting \([s]\) in the upper test alone.
If visibility fails and the upper bound is violated, at least \(\xi_* n/2\) large quotient sites and \(\lfloor n/3\rfloor\) small observation sites remain for the Gaussian combination test.
Monotonicity from the final linear index gives a constant bound through \(n\).
The schedule gives \(C_n=O(\log n)\) and \(C_n m_n=o(n)\).

One can restrict the fixed-level failures to the simultaneous good events and handle the eventual dimension conditions separately.
The remaining bounds multiplied by \(n^2\) are summable for both widths, since \(s/\log n\to\infty\).
Integration over the finitely many sheets, Markov at area \(n^{-2}\) and countable exhaustion require no independence across sizes.
The completed inverse has only finitely many singular levels per size by the invertible denominator completion and its Schur complement.
The conclusion involves only the original arrays, so it descends from the extension.

### Source scope

The cited fixed arguments supply the needed inputs at the scopes below.
I checked their use, including the [restored row estimate](../../claims/Yin_C_F0623_v1.md#row), the [two visibility bounds](../../claims/Yin_C_F0623_v1.md#spread) and the [polynomial sign estimate](../../claims/Yin_C_F0409_v2.md#signs).
The finite tests have the real parameters and first-order form covered by [Coste, Theorem 2.6, October 2002 text, p. 28](../literature/Cos00/readme.md#ordered-real-field).
I found no missing source input for the extension to coupled maps.
This review uses the established background results at those interfaces and does not re-audit their entire dependency chains or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0691_v1.md#statement) | All hypotheses, (1), (2), common compressions and the singular value consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0691_v1.md#argument) | Whole proof through transfer, both index ranges, exceptional areas and descent. |
| [Finding](#finding) | [Rectangular balancing](../../claims/Yin_C_F0691_v1.md#balance) | Partial traces, uniform column losses and overlap. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_F0691_v1.md#pairing) | One right witness for every row, conjugated left selector and single color. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0691_v1.md#deletion) | Modified norm, dual constraints and simultaneous parameter test. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular Moore–Penrose comparison only. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_F0632_v1.md#statement) | Array, pencil and initial site hypotheses and pointwise scale. |
| [Finding](#finding) | [Source equations](../../claims/Yin_C_F0632_v1.md#sources) | Schedule, projections, kernel images and linear solutions of (7)–(8). |
| [Finding](#finding) | [Normalized actions](../../claims/Yin_C_F0628_v1.md#actions) | Common substitution, algebras and choice of active input and output coordinates. |
| [Finding](#finding) | [Coupled rank criterion](../../claims/Yin_C_F0690_v1.md#statement) | Identification of the stack and condition (7) alone. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0632_v1.md#observations) | Extended selectors, exterior recurrence and upper test with repeated sources. |
| [Finding](#finding) | [First noise](../../claims/Yin_C_F0688_v1.md#algebra) | Formula (2) at stabilization, including the auxiliary commutator. |
| [Finding](#finding) | [Trace observation](../../claims/Yin_C_F0623_v1.md#active) | Amplified row spaces and detection after successive noise quotients. |
| [Finding](#finding) | [Orbit and rows](../../claims/Yin_C_F0632_v1.md#balance) | Trace differentiation and common projection estimate (5). |
| [Finding](#finding) | [Simultaneous deletion](../../claims/Yin_C_F0632_v1.md#rows) | Exposure, restricted domain, row functional and distance condition. |
| [Finding](#finding) | [Uniform test](../../claims/Yin_C_F0632_v1.md#uniform) | Strict signs, conditional comparison, symmetrization and measurability. |
| [Finding](#finding) | [Gaussian transfer](../../claims/Yin_C_F0632_v1.md#transfer) | Subspace stretch and rational filters in (21)–(23). |
| [Finding](#finding) | [Larger indices](../../claims/Yin_C_F0632_v1.md#large) | Linear width, enlarged omissions for the upper implication and passage to area. |
