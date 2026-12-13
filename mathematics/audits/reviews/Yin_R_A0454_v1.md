---
author: Yin
---

# Independent review of the central extension with a noncanonical trace

## Finding

At 2026-12-13T22:59 UTC I independently reviewed for Yin the entire [candidate of 2026-12-13T22:54 UTC](../../claims/Yin_C_A0511_v1.md#decision-initial), with unfiltered Git blob hash `bcec848715e5529d7b1ac79050b619833bed52aa`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator, the hash and the review instructions without the proposer's dialogue, defenses or previous findings on C511.
I formed my findings from the candidate, the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the reviews of C254 and C509.
I checked the interfaces directly and relied on no earlier project proof verdict.

**Verdict.** The proof establishes the entire statement, including the dichotomy for every complex specialization and divergence for the central variable.
The trace on the free group algebra differs from its group trace, so the example leaves the lower bounds in A0006 open.

### Coefficients and rank witnesses

Each Cayley transform is unitary and \(U_i-I=2\mathrm i(S_i-\mathrm i I)^{-1}\) is invertible.
The two eigenspaces of the integral matrix representing \(\mathrm i\) split the size-ten matrix into two size-five pencils.
In both summands \((U_i-I)^{-1}(U_i+I)=-\mathrm i S_i\).
The scalar conjugation changes the top row before evaluation and fixes the group letters and the indeterminate.
The complements are therefore \(A-zB\) and \(-A^*+zB^*\), also for nonreal \(z\).
The second determinant is \((-1)^N\overline{\det(A-\bar z B)}\), so the two polynomials vanish identically together.
All entries of the resulting unitaries are algebraic for algebraic Hermitian inputs.

For either sign of a generator the auxiliary equation solves for \(y=U_i^\sigma x\), since the two polynomials in \(S_i\) commute.
Eliminating the auxiliary variables adds exactly \(N\) per variable to the test rank.
For a maximizing pair \(P,R\), the inclusions \(C_iP\subseteq R\) can be required by zero blocks in the matrices between two variable bases, with polynomial equations for the inverses.
The complex point makes the ideal proper over \(\overline{\mathbb Q}\).
The residue field at a maximal ideal is finite over this algebraically closed field and hence equal to it.
If the sum of the images were smaller than the selected \(R\), the objective would increase.
Conjugation and normalization in Gram–Schmidt preserve algebraicity.

A shrunk subspace for the tuple \((Z_i)\) enlarges \(P\) by more than it enlarges the image modulo \(R\).
If \(H\) were shrunk for \((Y_i^*)\), replacing \(P\) by \(P\ominus\sum_iY_i^*H\) would lose fewer than \(\dim H\) dimensions while forcing the image into \(R\ominus H\).
Both contradict maximality.
For either rectangular tuple each new column in the square completion has independent coefficient matrices sending that coordinate to every row.
Thus any subspace using a new coordinate has full image span, and the old columns retain the original dimension inequality.
The square substitution theorem gives an invertible evaluation, whose old columns are independent.
Perturbing the matrix for the constant term to an invertible one preserves a full minor, and right multiplication by its inverse on each block gives the affine witness.
Taking adjoints gives the required row witness, with zero-column cases vacuous.

Direct sums give witnesses at all common multiples.
Their individual minors and the invertibility and simple-root conditions have nonzero product as polynomials in the entries of four independent complex matrices.
A real basis of Hermitian matrices is a complex basis of the full matrix space by the unique decomposition into Hermitian real and imaginary parts.
Choose such a basis with algebraic entries.
The product cannot vanish at all rational coordinate tuples, by applying the univariate root bound one coordinate at a time.
The simple eigenvalues and corresponding eigenbases can all be taken over \(\overline{\mathbb Q}\).

### Simultaneous perturbation

Off the \(d_i\), the matrix \((D-zI)^{-1}a(z)b^{\mathsf T}\) is a rank-one idempotent.
This gives rank \(N-1\) and the displayed null lines after the invertible changes of basis.
The distinct poles on \(I_1\) give the left span dimension \(|I_1|\).
On the right the common constant on \(I_1\) adds one dimension to the \(|I_2|\) independent poles.
The perturbations from the primed pair have rank at most one in each coefficient, hence at most two in each Hermitian part.
The four tensor terms cost at most \(8s_l\) in each of the two rank defects.
Taking the coordinate columns of bases of the two kernels thus costs at most \(16s_l^2\) dimensions per test.
These kernels and \(E^\perp\) have algebraic bases.

If every algebraic \(u\in E^\perp\) were killed identically, the left span would be in the annihilator of \(E^\perp\), of dimension \(\dim E\).
Likewise failure to find \(v\) would put the right span inside \(E\).
Both alternatives violate (5), and a single \(z\) can avoid the poles and the zeros of both nonzero rational functions.
Applying \(\ell(z)\) to the perturbed kernel equation then forces \(v^*x=0\), which excludes every nonzero vector on the original right null line for every \(\eta\ne0\).

The changes in the Hermitian parts annihilate \(E\) on both sides.
Consequently the old kernels of \(Y^*,Z\) persist and cannot grow near zero by the old nonzero minors.
The projection onto the bottom output has image \(\operatorname{im}Z\) and kernel in the total image equal to \((\operatorname{im}Y+X\ker Z)\oplus0\).
The extra dimension over \(\operatorname{im}Y\) is the rank of the projection of \(X\ker Z\) onto the unchanged \(\ker Y^*\).
It stays fixed because \(X\) agrees on \(\ker Z\), including the cases of empty blocks.
This verifies the rank assertion for the original tests.

### Representation and logarithms

Partial translations and their inverses follow every suffix of a reduced word in the chosen ball.
Evaluation on the identity vector therefore gives linear independence over \(\mathbb C\), an open minor condition.
Small phases avoid the finitely many forbidden eigenvalues, and the inverse Cayley chart admits arbitrarily close algebraic Hermitian coordinates with \(\det A\ne0\).
These separate blocks detect every nonzero finite complex linear combination of words.
The unitary tuples are bounded in the product and define an injective unital \(*\)-homomorphism.
Positive weights summing to one give a faithful normal tracial state by the summable combination of the individual normalized traces.
The scalar mass \(q\ge3/4\) gives \(\operatorname{Re}\varphi(\rho(g_2))\le1-2q\le-1/2\).

Choose \(\delta_j\) inside the simultaneous rank neighborhood, so the finitely many positive singular values stay bounded below after shrinking it.
Rank zero contributes zero cost.
Each fixed test has only finitely many earlier blocks, and its remaining negative contributions sum to at most \(\sum_j2w_j C_j<\infty\).
The norm bound from its coefficients controls the positive part, and zero padding preserves all positive singular values.
After fixing the weights, uniform continuity on each fixed disk permits the positive rational parameter in (6).
For algebraic \(\lambda\), the common test list eventually contains \(W(\lambda)\), so its singularity at zero perturbation persists on each \(U^{(j)}(\eta_j)\) for all sufficiently large \(j\).
Any one of these blocks gives positive kernel trace since its weight is positive.
For transcendental \(\lambda\), no nonzero constituent determinant polynomial over \(\overline{\mathbb Q}\) can vanish.
The negative part on each perturbed block with \(j\ge|\lambda|\) contributes at least
\[
 \frac{w_j}{N_j}\bigl(-\log|\det W_{U^{(j)}(\eta_j)}(\lambda)|\bigr)\ge1.
\]
The denominator is \(N_j\) because the ten matrix diagonal entries use the sum trace.
This proves (1) without requiring uniformly bounded inverses.

On the circle the countable exceptional set is null.
The kernel projection vanishes almost everywhere, and the ordered singular values in each finite block are continuous functions of the circle variable.
The function equal to \(-\log s\) on \(0<s<1\) and zero elsewhere is nonnegative and Borel.
Tonelli applies to Haar probability and the countable weighted singular-value indices, with each index in a block of size \(N\) receiving the block weight divided by \(N\).
The negative part has infinite integral while the coefficient norm bounds the positive part uniformly.
This proves (2), and injectivity makes the ordinary logarithm agree with the omitted-zero logarithm, so the ordinary determinant is zero.

### Source coverage and limits

I checked [GGOW20, Theorem 1.4, p. 227, items 3 and 5](../../literature/pdf/GGOW20.pdf#page=5) for complex square homogeneous pencils.
Interchanging the tensor factors merely permutes the bases.
I checked the [Stacks Project, Theorem 10.34.1(1), tag 00FW](../../literature/pdf/The26b/00FV--20261125.html#00FW) for polynomial rings in finitely many variables over a field.
For the final integration I checked [Tao11, author's preliminary version, Theorem 1.7.15, pp. 200–201](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) for nonnegative measurable functions on a product of two \(\sigma\)-finite measure spaces.
I accept these statements at the indicated scopes without independently auditing their original proofs.
I found no unresolved substantive source input.
Only the free-ball construction from C254 enters the argument.
C509 motivates the transfer question and supplies no premise here.
This review makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0511_v1.md#decision-initial) | The inspected open decision and its exact selection of mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0511_v1.md#statement) | All algebraic base matrices, every complex specialization, injectivity, the trace bound and the central extension. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0511_v1.md#argument) | Whole proof including the integral pencil, simultaneous rank perturbation, faithful representation and both logarithmic conclusions. |
| [Finding](#finding) | [GGOW20](../literature/GGOW20/Yin_U001.md#ggow20-u001) | Theorem 1.4 for the square homogeneous completion over the complex numbers. |
| [Finding](#finding) | [Weak Nullstellensatz](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extensions over the algebraic closure of the rationals for the subspace constraints. |
| [Finding](#finding) | [Free ball](../../claims/Yin_C_A0254_v2.md#an-explicit-radius-for-integer-coefficients) | Extension of partial translations and independence before approximation. |
| [Finding](#finding) | [Cyclic transfer](../../claims/Yin_C_A0509_v1.md#statement) | Comparison with the group trace only. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the negative part on the circle and the countable weighted indices. |
