---
author: Yin
---

# Independent review of simultaneous rank losses for a singular lift

## Finding

At 2026-12-14T11:17 UTC I independently reviewed for Yin the entire [C598 v1 candidate](../../claims/Yin_C_A0598_v1.md#decision-simultaneous-rank-losses) dated 2026-12-14T11:13 UTC.
Its unfiltered Git blob was `45372a848cff4c2743789c20070fd0087fa49e6a`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments and the determinant source units before consulting supporting reviews and R508 as a format example.

The proof establishes (1)–(3), the equivalence with \(D(G)\) in (1), the sharp examples and the two-term restriction.
In particular (2) needs only distinct integer nodes of absolute value at least two, even with arbitrary positive multiplicities.
The determinant hypothesis concerns the single group \(G\).
Failure of a necessary inequality forces a negative logarithm for some integral square matrix, leaving open both individual divergence and the uniform lower bounds in A0006 v2.

### Truncation and the pencil

The two off-diagonal entries in the selfadjoint dilation act on separate summands.
At zero polar decomposition gives the same positive singular distribution for the two entries, with the respective kernel masses omitted.
At a real node reversing the input and output coefficient order turns the adjoint of the lower triangular multiplication matrix into the lower triangular matrix for the adjoint polynomial.
Thus each rank difference and its positive part double together with the logarithm.
Discarding nonpositive differences leaves the desired sum unchanged, and the empty case follows from \(D(G)\) on the dilation, including a zero constant coefficient.

In (4) the first \(h-d\) intermediate coefficients contribute through the restriction of \(T_h(F,q)\) to columns of these degrees.
Their rank is bounded by \(\operatorname{rk}T_{h-d}(V,q)\) since higher input coefficients cannot affect them.
The rest contributes through a shift of \(T_d(F,q)\), irrespective of its dependence on the lower inputs.
Adding the two rank bounds and iterating with lengths \(md_i,(m-1)d_i,\ldots,d_i\) leaves length zero for the final right factor \(H\).
The outer left multiplication cannot raise rank.

The first row of \(A-zB\) has entries \(H^{m+2}+zP_1,zHD_2,\ldots,zHD_b\).
Substitution from the lower rows gives \(P(z)\) in that order, including for \(b=2\).
Since each coefficient kills \(U^\perp\) and takes values in \(U\), the rank on \(U^{h_i}\) equals the full truncated rank.
The bounded graph parametrization has inverse given by the first coordinate, so its polar isometry identifies the two kernel projections and proves (6).

On \(M\), the even exponent gives \(A\ge0\) with zero kernel.
The last coefficients give (7) since multiplication by \(w\) commutes with each \(J_i\).
If \(L_E x=0\), then \(A L_E Z_E^{-1}x=0\), so the kernel is invariant under \(Z_E^{-1}\).
The monic annihilating polynomial of degree \(\sum_i h_i\), multiplied by \(Z_E^{1-\sum_i h_i}\), expresses \(Z_E\) in terms of its inverse.
Thus the polynomial annihilating all other summands preserves the kernel and leaves an invertible multiplier on summand \(i\), even for opposite signs of two nodes.
On the isolated summand the last coefficients after shifts of orders \(0,\ldots,h_i-1\) recover all coefficients in reverse order.
They vanish, so \(L_E\) is injective.
Consequently \(\langle Cx,x\rangle=\|A^{1/2}L_E x\|^2\) is strictly positive for \(x\ne0\), with no need to assume a uniform lower bound.

### The determinant on the retained spaces

All deleted copies of \(M^\perp\) have zero rows and columns in the integral matrix, since the maps between coefficient blocks respect this decomposition and occur with \(A\) or \(B\).
Let \(e\) project onto \(E\) in \(\mathcal V\).
After deleting the first input and last output copies of \(E\), the common order \(V,E,M^j,V\) gives the matrix
\[
 \begin{pmatrix}
 Y|_V&0&(I-e)D&0\\
 0&0&eD&0\\
 0&R|_E&A_j&R|_V\\
 0&0&0&Y|_V
 \end{pmatrix}.
\]
The identification of the remaining copies of \(E\) is an equivariant isometry, preserving the trace and absolute value on the retained input.
By (7) the first row of \(A_j S\) is \(B L_E\), and every subsequent row vanishes by cancellation of the two consecutive powers.
Subtracting column three composed with \(S\) from column two leaves \(-eDS=-C Z_E^{-j}\) in position \((2,2)\) and zero below it.
This bounded shear has determinant one by triangularity.
The diagonal blocks are injective, including the lower bidiagonal block by forward substitution.
Backward substitution now proves injectivity of the retained matrix, so its ordinary logarithm accounts for exactly the positive singular values of the original matrix.

With the normalized corner traces multiplied back by the traces of their units, the two outside contributions each equal \(\mathcal P(Y)\).
The bidiagonal contribution is \(j(m+2)\mathcal P(H)\) since the other diagonal entries of \(A\) are identities.
On each \(E_i\) the successive orthogonal differences of the shift kernels give diagonal entries \(q_i\) for the restricted \(Z_E\).
Their trace sum is \(\dim_G E_i\), giving the negative term in (8) by multiplicativity for the inverse power.
Empty corners contribute zero.
For fixed \(m\), all logarithms are bounded above for each \(j\), and those of the integral \(H,Y\) with zero omitted are finite by \(D(G)\).
The extended product identity permits \(\operatorname{Tr}_E\log C=-\infty\), which would contradict \(D(G)\) on \(W_1\).
Hence the entire constant term in (8) is finite and independent of \(j\).
First sending \(j\) to infinity and using (6) bounds the sum in (2) by \((1+2/m)\mathcal P(H)\).
Only then does \(m\) tend to infinity through even integers.

### Interpolation and analytic evaluation

Modulo \(q_i\), the product of the other differences \(q_i-q_l\) equals \((-1)^{s-1}Q/q_i\), a unit by pairwise coprimality.
Thus the term containing \(H\) in \(QF(z)\) cancels the sole surviving summand containing \(T_i\) coefficientwise, proving integrality even for composite moduli.
At \(q_i\) the scalar on \(T_i\) is congruent to one modulo \(q_i\) and hence nonzero.
Length one in (2) gives (1), whose specialization \(T_1=H\) recovers \(D(G)\) for every square \(H\).
The diagonal examples lose exactly one rank at each modulus and have logarithm \(\sum_i\log q_i\).

I checked the single-group part of C587 used here.
The pivot and a lift of its modular inverse have full regular rank by C469 part 3, hence are invertible in the affiliated algebra.
Multiplying both the pivot and its numerator row on the right by this lift preserves the fraction at both evaluations and normalizes the pivot.
For a vanishing completed fraction, the geometric inverse through precision \(p^a\) gives the congruence in C584 (1) with multiplier \(BS_a\), rows \(V=(A\ C)\) and \(Y=(B\ 0)\).
The fixed upper bound for \((\dim_G E)a\log p\) there forces \(Y\) to kill \(\ker V\), including the affiliated column \((-A^{-1}C,1)^{\mathsf t}\) by the kernel projection.
Together with the block formulas for differences and products this gives the homomorphism used in (3).
Reduction is onto since the value ring contains \(\mathbb ZG\), so the image of the kernel is a two-sided ideal.

Subtracting lifts from this kernel preserves the analytic matrix and makes its reduction agree with \(H\).
Placing one normalized pivot per entry gives \(\bar B_i\bar C_i=\bar H\), unchanged by common identity padding.
Affiliated elimination gives Schur complement \(B_i A_i^{-1} C_i\) with positive sign.
Invertible row and column maps preserve rectangular rank by the product bound applied also to their inverses.
For the integral shears the lower left block becomes \(B_i(A_i-I)\) and the upper right becomes \((I-A_i)C_i\), both zero modulo \(p_i\).
The lower right therefore reduces to \(\bar H\).
The common identity adds \(a\) to both ranks in each difference and zero to the logarithm, proving (3).

For \(X=0\), the lift \(1\) excludes a unit residue in the ideal.
Translation and scaling of a two-term residue give a nonzero lift \(1-cg\) of positive rank.
For odd \(p\) its norm is at most \((p+1)/2<p\), contradicting (3).
At \(p=2\) equality forces the spectral measure of \(|1-g|\) to be supported on \(\{0,2\}\), since \(\log 2-\log t\) is strictly positive on \((0,2)\).
Faithfulness and the unit circle then give \(g^2=1\).
The kernel of the quotient unit representation is normal, and inversion is the identity on this subgroup of exponent dividing two, so it is abelian.
The argument leaves existence of a nontrivial such subgroup open.

### Source scope

I accept the bounded invariant-corner and product formulas at the recorded source scopes below.
The finite tracial adaptation of FK52 uses cyclicity and the positive sandwich limit, which require no factor assumption here.
Only the evaluation argument uses the affiliated algebra, and the determinant calculation uses bounded operators throughout.
Passing between row and column conventions by adjoints preserves rank by polar decomposition.
I used the existing source inspections and checked their applicability without a fresh audit of the original proofs.
I found no unresolved dependency or attribution issue for these uses.
The argument uses no computational premise and this review makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0598_v1.md#decision-simultaneous-rank-losses) | The open decision of 2026-12-14T11:13 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0598_v1.md#statement) | Inequalities (1)–(3) with the stated shapes, nodes and multiplicities, the converse, sharp examples and two-term restriction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0598_v1.md#argument) | Whole proof including (4)–(8), the retained support, integrality, both limits, interpolation and the analytic application. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, author edition pp. 22–23, bounded triangular determinants on the retained spaces with inherited traces. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Published pp. 521–524 and 528–529, bounded products on finite tracial corners including a possible zero determinant of the Gram operator. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Part 1 and normalization under the single-group hypothesis as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Modular inverses imply full rank of square pivots in C587 as in [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic). |
| [Finding](#finding) | [C584](../../claims/Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) | Equation (1) at all precisions in C587, with fixed restricted spaces as in [R530](Yin_R_A0530_v1.md#finding). |
| [Finding](#finding) | [C591 v2 test](../../claims/Yin_C_A0591_v2.md#an-integral-matrix-for-powers-of-a-fraction) | Precedent for the two copies of the kernel, checked in [R538 v2](Yin_R_A0538_v2.md#finding). |
| [Finding](#finding) | [C591 v2 residues](../../claims/Yin_C_A0591_v2.md#residues-of-analytic-zeroes) | Kernel lifts and integral shears adapted here to rectangular matrices and several primes. |
| [Finding](#finding) | [C530](../../claims/Yin_C_A0530_v1.md#multiple-orders-at-distinct-points) | Increasing coefficient order and multiplicity convention only, as in [R473](Yin_R_A0473_v1.md#finding). |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of the inspected draft, affiliated algebra operations in finite tracial algebras. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal §§3–4, support projections and relative inverses for affiliated elimination. |
| [Finding](#finding) | [JZ19 ranks](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Rectangular product bound and block diagonal additivity for the regular rank. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Definition 14.14 in arXiv v2 with the corrected distribution and kernel omitted. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Sum trace, omitted-zero convention and limits of a violation of the single-group bound. |
