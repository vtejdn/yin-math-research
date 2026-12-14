---
author: Yin
---

# Independent review of equality of rational relations at every prime

## Finding

At 2026-12-14T11:51 UTC I completed an independent review for Yin of the entire [C602 v1 candidate](../../claims/Yin_C_A0602_v1.md#decision-initial) of 2026-12-14T11:46 UTC.
Its unfiltered Git blob was `912208d414e8067344b744213ed0f71dea69982e`.
I worked in a separate agent context and took no part in proof development.
I received the fixed input, scope and record instructions without proof discussions, defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the cited sources before reading the supporting project reviews and R508 as a format example.

**The proof establishes (2) under (1), including arbitrary torsion, and proves both stated consequences.**
The bound \(D(G)\) alone gives the implication from zero in the completion to analytic zero.
Whether that bound suffices for the converse remains open.
The comparison concerns values with pivots invertible after reduction.
It supplies neither a general numerical rank comparison across fields nor a resolution of the individual and uniform lower bounds in A0006.

### The subgroup and the finite quotients

For finitely generated \(H\le AB\) in the construction of \(N\), lifting generators of the image to \(B\) places this image in a finite \(p\)-group.
The prefix representatives in C441 give finitely many generators for \(H\cap A\), since the first and last representatives of any word in that subgroup coincide with the identity.
Thus both the kernel and the image are finite \(p\)-groups.
Finite products remain normal in \(G\) and contained in \(S\), and each finite list in their union lies in one product.
This constructs the required largest subgroup.

If a torsion locally \(p\)-indicable group contains an element of order divisible by a different prime, a suitable power generates a cyclic group of that prime order, a contradiction.
For an infinite finitely generated subgroup \(B\) with bounded orders there would therefore be a common exponent \(p^a\).
The restricted Burnside result gives finitely many possible finite quotients up to isomorphism for this exponent and generator count.
Each has only finitely many possible generating tuples, so the intersection \(B_0\) of all finite quotient kernels has finite index.
It is infinite and finitely generated.
Local \(p\)-indicability therefore gives a quotient of \(B_0\) of order \(p\) with kernel \(B_1<B_0\) of finite index in \(B\).
The permutation kernel on its cosets contains \(B_0\) and is contained in \(B_1\), which is impossible even if \(B_1\) is not normal in \(B\).
This reasoning needs no residual finiteness of \(B\).

A normal closure \(K\) of an excluded label lies in \(S\) and cannot be a locally finite \(p\)-group.
If it is torsion and locally \(p\)-indicable it therefore contains an infinite finitely generated subgroup.
The preceding argument gives unbounded orders within that one subgroup.
This is the uniformity needed in the second alternative.

### The common annihilating row

A product of finitely many separating maps detects all labels outside \(S\) in the finite support.
The finite cyclic lamp construction in C587 only tests finitely many products and distinct sites, so it applies to the image regardless of cardinality.
With lamp order \(l\) prime to \(p\) and \(a\) distinct nonidentity images, the projection in C591 v2 has trace \(l^{-1}(1-l^{-1})^a>0\).
Each unwanted translate has the identity average moved to a site where \(P\) requires its complement.
Clearing denominators with \(c\equiv1\bmod p\) preserves the reduction.
For C559 the permutation matrices preserve the common Gram norm bound.
Dividing the sum trace by the number of sites gives convergence on each fixed polynomial before passing to the limit of the [decreasing majorants of C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation), which vanish at zero.
This supplies \(D(L)\) with the required convention.

Coordinate zero makes each embedding injective.
It preserves each finite reduction, and the right cosets carry copies of the original regular representation, preserving affiliated products and inverses.
For \(f\in F\) the extra copies act trivially on the averages on their left and \(\pi(f)=1\).
Thus \(E\iota_U(\lambda)=\lambda^{(0)}E\) entrywise, and both copies of \(P_0\) commute with this row.
For each surviving \(s\in S\), the two choices at coordinate \(i\) contribute \(s^{(i)}\) and \(-g_i^{(i)}\).
The factor indexed by \(s=g_i\) vanishes.
The upper entries on \(N\) vanish and the diagonal on \(N\) has only the identity label with coefficient one, giving (4).

Every required difference lies in the two-sided ideal of the corresponding \(1-g_i\) by products, inverses and conjugation.
For the varying differences, the suffix formula telescopes in the displayed order even in a nonabelian group.
Only the right multiplier changes when appending the suffix to a term of a fixed generator expansion.
There are finitely many possible left labels over all \(n\), since there are finitely many coordinates and finitely many generator expansions in each.

For each coordinate in the third case write \(\mathfrak a\) for the integral augmentation ideal of \(B_i\).
The map \(b\mapsto1-b\) has additive image spanning \(\mathfrak a/(\mathfrak a^2+p\mathfrak a)\).
A nonzero quotient would give a quotient of order \(p\).
Expanding in the left generators gives \(V_i y_i=y_i\) over the integers and augmentation zero modulo \(p\) also for the adjoint entries.
Hence the fixed factors from these coordinates admit the same type of expansion.
Using the same multiples of the whole matrix \(Y\) preserves triangularity.

Normality and local finiteness give both enlargements of \(F\) independently of \(n\).
The first absorbs \(kEk^{-1}\) on the right, giving \(E'kE=E'k\).
This proves (5) since the coordinate-zero row commutes with the multipliers on the left.
The second enlargement absorbs both \(e_{F_i}\) and \(e_{b^{-1}F_i b}\), giving \(zE'=z\).
A generator outside \(N\) exists because any nontrivial finitely generated subgroup inside \(N\) is a finite \(p\)-group and admits a quotient of order \(p\).
Its two averaged terms have disjoint supports.
Taking one such entry in each coordinate of the third case shows \(z\ne0\).
Left multiplication of the adjoint tensor equation gives \(zV^*=z\) without commuting any average through \(V^*\).

The row \(Q\) of blocks \(z_uP_0\lambda^{(0)}\) is nonzero by disjoint coordinates.
It kills the \(Z\) blocks by (5), and \(zP_0(cI_m-P_0V^*)=0\) kills the other term before multiplication by \(h_n\).
In the affiliated ring the range projection of \(Q^*\) is dominated by the kernel projection of \(\theta_L(W_n)^*\).
The trace \(\delta>0\) of the range projection of \(Q^*\) is independent of \(n\), giving (6).
Interchanging the two indices makes the diagonal blocks \(\bar h_n I_m\) because the two terms containing \(\bar P\,\overline{V^*}\) cancel.
This includes an empty list of excluded labels and the empty tensor product.

### The logarithm on the support

The factors of \(h_n\) are normal in separate coordinates and have independent spectral laws for the product trace.
An infinite-order factor has full support and zero logarithm by the circle integral for \(1-t\).
For order \(o\) the cyclic trace gives support mass \(1-1/o\) and logarithm \((\log o)/o\) by evaluating the geometric sum at one.
Each logarithm contributes with the product of the other support masses, giving (7).
One may discard any initial terms of order one.

The support \(e_n\) need not be central.
The right copy of \(\mathcal H_n\) kills the complementary input and the left copy puts every output in \(e_n I_{md}\).
Thus even a strictly lower entry that fails to commute with \(e_n\) contributes only inside this corner.
There \(h_n^3\) is injective, so the first nonzero coordinate of a column rules out a nonzero kernel of the triangular restriction.
Consequently \(\operatorname{rk} A_n=md\,\tau(e_n)\) and the ordinary logarithm on this corner equals the omitted-zero logarithm of the full matrix.
Reversing the triangular order and applying HS07, then restoring each corner's trace weight, gives \(md\) copies of the logarithm of the cube on \(e_n\).
Normality gives \(|h_n^3|=|h_n|^3\), hence the total \(3md\,\mathcal P_L(h_n)\).
No uniform bound on the other entries is needed.

In C598 (3) take the integral \(H=A_n\), the single prime \(p\) and the rational matrix \(X=X_n\) over \(R_p(L)\).
The reductions coincide exactly, which suffices for the residue ideal condition.
The preceding rank calculation and the product bound for \(\theta_L(X_n)\) give a lower bound \((\delta-md(1-\tau(e_n)))_+\log p\) on the left.
Its limit is \(\delta\log p>0\), whereas the right side tends to zero.
With no varying factors the contradiction is immediate.
This establishes (3) without assuming the hypotheses of C594 on all normal torsion locally \(p\)-indicable subgroups.

### The finite subgroup and the simultaneous bounds

After lifting the finite support at precision \(k\), C587 (6) permits each of the \(k\) divisions of the remainder by \(p\) in the rational ring, regardless of its analytic value.
I checked the argument of C595 from the finite ideal to the column equation (7) there.
For unbounded denominators, normalizing a sequence and fixing a nonzero residue gives a nonzero limit in \(\mathbb Z_pF\) along a subsequence.
The ideal it generates in \(\mathbb Q_p F\) admits a central projection \(e\) by averaging both actions.
The trace of \(f^{-1}\) on this ideal is \(|F|e_f\), an integer since its characteristic polynomial factors into the integral irreducible factors of \(T^{p^j}-1\) for suitable \(j\).
The [uniformizer identity of C592](../../claims/Yin_C_A0592_v1.md#finite-character-values-and-division) gives the required irreducibility also at \(p=2\).
Thus the projection used for the complex row is rational.

The projected translates of the normalized elements converge to a basis on a selected minor.
Its inverse has bounded denominators and rational entries at each sufficiently late stage.
This gives \(eK^q\supseteq p^{-1}eRF\) for some \(q\), with \(R=\mathbb Z_{(p)}\).
The successive lattices span \(e\mathbb Q F\), and a unit minor selects bases from the indicated product generators.
In descending block order \(p^k\Gamma_i=\Lambda_{i-1}\) contributes strictly below the diagonal for \(i>0\).
At \(i=0\) the inclusion \(p^k\Gamma_0\subseteq p\Lambda_{q-1}\) makes that contribution zero modulo \(p\), even for \(q=1\).
The chosen generator gives the diagonal unit and \(vs^{-1}b\in N\) would force \(Nv=Ns\).
The analytic row is nonzero and annihilates the resulting matrix by the expansion of the kernel element.
This contradicts the new (3), proving (8).

For each \(j\ge1\) the group \(L_1^j\) is \(G^{(r+1)j}\) times a finite group, so (1) supplies the bound needed to repeat the whole test there.
Restriction to factors and projection give the stated intersection of kernels.
Projection of a normal locally finite \(p\)-subgroup preserves both properties by lifting finite lists.
Conversely each finite list in \(N^{r+1}\) lies in a product of finite \(p\)-groups.
This proves the claimed maximality on \(L_1\) without a quotient assertion for local \(p\)-indicability.

The translated coefficient of \(h\) is \(x_{th}\).
Coordinate zero excludes every label outside \(N\) from the cosets of the \(z_U\), and the last coordinate keeps these cosets separate.
One finite enlargement accommodates all other cosets together with the prescribed \(F^{r+1}\).
A word with \(j\) scaled coefficients and arbitrary integral group factors belongs to \(K^j\) for that expansion.
The common bound survives sums, extension to the \(\mathbb Z_p\)-span and restriction of support to \(F^{r+1}\).
Changing lifts adds integral elements already in the algebra.
This proves precisely \(P^*\) for every \(r,k,F\), including \(r=0\).

### Recovering the coefficients and the consequences

The normalized geometric sum modulo \(p^k\) uses at most \(k-1\) internal letters and two outer letters.
Padding with the identity proves C597 (7) also on the restricted family, so \(1+\log_p(1+n_b(k))=O(1+k)\).
I checked the separate algebraic assertion C601 (2).
For each mixed word the cycle permutation preserves the larger lattice.
Each ordered product that equals the identity contributes \(|F|\) fixed tuples on its cycle, and all other products contribute zero.
Coordinate zero supplies the same test, giving the factor \(|F|^{s+1}\) for the desired coefficient with \(s\) output coordinates.
Thus the twisted trace bounds coefficients independently of word length.
The distributed zeros cost at most \(r_m/4+1/(p-1)+1\) in valuation at an unremoved level \(m>M\), paid by the input valuation at least \(r_m\).
Reverse assignment of the character precisions pays for all later factors at the first detecting character.
The resulting costs depend only on the count envelope, prime and target precision.
For a maximal abelian normal subgroup the orbit count on its centralizer quotient makes the subgroup self-centralizing.
The first character selection therefore restricts to that subgroup, and boundedness of scalar powers forces integrality of all its character evaluations after scaling.
The second selection recovers the identity coefficient with both costs fixed before choosing the finite subgroup.
With the counts and \(P^*\) verified, the only group hypothesis for this step is that \(b\) is carried by a locally finite \(p\)-group.
It gives \(x_t=b_1=0\) for all \(t\).

Under \(D(G)\), [C469 part 3](../../claims/Yin_C_A0469_v1.md#statement) gives affiliated invertibility of each pivot.
The geometric series for the two products with a lifted modular inverse give invertibility in the completion.
For a zero completed value C587 applies [C584 (1)](../../claims/Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) to the same block rows at every precision \(p^a\).
The kernel dimension lost by adjoining the second row, multiplied by \(a\log p\), has a fixed finite upper bound, forcing that loss to vanish.
The kernel projection of the first row fixes the affiliated column \(\binom{-A^{-1}C}{1}\), giving analytic zero.
Together with the integral block formulas this verifies the homomorphism, and the kernel argument above gives (2) entrywise.

A nonzero \(BC\bmod p\) with \(A\equiv I\bmod p\) gives a nonzero completed value.
Its analytic rank is positive, so elimination adds a strictly positive rank to the pivot size in C582 (3).
C582 (1) applies over \(\mathbb Q\) because the affiliated matrix inverse belongs to the matrix regular closure.
Finite support gives rationality, and the prime comparisons applied after clearing the least denominator exclude every prime of \(m\) from that denominator.
For an inverse lift \(F_0\) modulo the whole \(m\), the same reasoning applies to \((BA^{-1}C-BF_0C)/m=BA^{-1}((I-AF_0)/m)C\).
This gives the congruence including repeated prime factors.

For \(\bar X\bar Y=I\) the pivot \(XY\) is admissible and \(Y(XY)^{-1}\) is a right inverse of \(X\) in the finite affiliated matrix ring.
Equality of the support traces makes it a left inverse.
Applying (2) to the difference from the identity gives \(\bar Y\bar X=I\).
A failure over a field of characteristic \(p\) specializes to a finite extension by adjoining the inverse of one nonzero defect coefficient before taking a maximal ideal.
The faithful multiplication representation over \(\mathbb F_p\) then retains that defect in a larger square matrix, a contradiction.

### Sources and limits

I read the cited English formulations and theorem statements of Zel92 and Zel91 and the first page of CS11.
I accept the corollary of Zel92 for finite images at prime-power exponent.
Zel91 confirms the odd case and CS11 gives the residually finite consequence for comparison.
I did not audit the Lie-theoretic proofs.
I also read Proposition 2.24 and its proof in the HS07 author edition, using bounded multiplicativity at the recorded finite tracial scope.
I found no unresolved source identification or applicability issue for the stated uses.

For C582, C587, C591 v2, C594, C595, C597, C598, C600 and C601, restoring the candidate selectors and omitting the later assessments in memory reproduced the reviewed blob hashes.
The product argument in C559 agrees with the candidate in R504.
I compared the supporting findings below at the indicated scopes and used the existing source inspections for their underlying inputs without a new audit of every original proof.
This review makes no novelty claim or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0602_v1.md#decision-initial) | Open decision of 2026-12-14T11:46 UTC and its selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0602_v1.md#statement) | Both zero implications, pivot hypotheses, single-group direction, all finite powers for the converse, finite support at composite moduli and stable finiteness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0602_v1.md#argument) | Whole argument including (3)–(8), the finite residual, uniform row, two-sided compression, singular comparison, modified subgroup tests and recovery on every coset. |
| [Finding](#finding) | [Zel92](../../literature/pdf/Zel92.pdf#page=2) | English issue, pp. 543–544, finite-image formulation, Theorem 2 and its Corollary for prime powers at statement scope. |
| [Finding](#finding) | [Zel91](../../literature/pdf/Zel91.pdf#page=3) | English issue, pp. 41 and 43, finite-image formulation and Theorem 2 for odd exponents. |
| [Finding](#finding) | [CS11](../../literature/pdf/CS11.pdf#page=1) | Published introduction, p. 159, comparison for residually finite groups of finite exponent. |
| [Finding](#finding) | [C441](../../claims/Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Finite generation of finite-index subgroups by the prefix calculation in [R383](Yin_R_A0383_v1.md#tree-geometry), with the Schreier attribution checked in [R543](Yin_R_A0543_v1.md#sources-and-limits). |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | Lamp projection, augmentation equations (9), circle integral and the earlier stable finiteness implication as in [R538 v2](Yin_R_A0538_v2.md#finding) and [R539 v2](Yin_R_A0539_v2.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with a sofic factor under the original determinant bound as in [R503](Yin_R_A0503_v1.md#finding) and [R504](Yin_R_A0504_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusion by right cosets as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), independent of the later division-ring hypothesis. |
| [Finding](#finding) | [C594](../../claims/Yin_C_A0594_v1.md#changing-differences-and-retaining-an-annihilating-row) | Two averaging identities and tensor row as in [R542](Yin_R_A0542_v1.md#finding), with uniformity for the additional case checked here. |
| [Finding](#finding) | [C598](../../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) | Part (3) at one prime for the singular integral lift on \(L\) with equal reductions as in [R546](Yin_R_A0546_v1.md#finding). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Author edition pp. 22–23, Proposition 2.24, equation (2.60) on the bounded restriction with inherited trace weights. |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#a-rational-idempotent-over-a-finite-p-group) | Rational projection, minor, consecutive lattices and column construction through (7) as in [R543](Yin_R_A0543_v1.md#finding), with C602 (3) giving the contradiction. |
| [Finding](#finding) | [C600](../../claims/Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test) | Distinct coset coefficients and common algebra bound as in [R548](Yin_R_A0548_v1.md#finding) using (8) on \(L_1\) here. |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Support estimate (7) for a normalized rational expression as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C601](../../claims/Yin_C_A0601_v1.md#decision-reviewed-twisted-traces) | Algebraic implication (2) with the divergent count condition and all simultaneous bounds as in [R549](Yin_R_A0549_v1.md#finding). |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Pivot inverses, evaluation, division, finite cyclic permutation construction, bordered test and field specialization as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) | Rationality in (1), the bordered condition (3) and composite reduction (5) via (12) as in [R527](Yin_R_A0527_v1.md#finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Regular rank, summed trace, exclusion of the kernel and limits of the conditional result. |
