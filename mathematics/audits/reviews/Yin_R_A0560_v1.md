---
author: Yin
---

# Independent review of a sharp bound on composite moduli for balanced weighted intersections

## Finding

At 2026-12-14T13:31 UTC I independently reviewed for Yin the entire [C610 v1 candidate](../../claims/Yin_C_A0610_v1.md#decision-initial) dated 2026-12-14T13:27 UTC.
Its unfiltered Git blob hash was `148e4fdaaf0231b8c7f88f0c2967835868410889`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the A0006 contract, the relevant parts of C605 and C609 and the source passages before consulting R554, R559, the Hadamard citation in R530 and R508 for format.

The proof establishes the real rank and short-row bounds, the composite modulus estimate with sharp leading constant and the stated obstruction for signed products.
The estimates are uniform in the list lengths, positive row probabilities and spectral gaps under the given assumptions.
I found no unresolved mathematical dependency or source issue at these uses.

### Concentration and short rows

For \(P=\operatorname{diag}(\pi_t)\), the entry of \(P^{-1}RFP\) in row \(\bar t\) and column \(u\ne t\) is \(j_{tu}^2/\pi_t^2\) by inverse symmetry.
The remaining entry in that row is zero.
The convergent series for \(f\) starts with \(\mathbf1\), and \(Ff=Rf-\mathbf1\).
Summing the weighted square inequalities against the symmetric \(F\) leaves a strict margin of at least \(\sum_t b_t^2/f_t\) in the C605 comparison.
No quantitative lower bound on this margin is needed.

For \(b_t=\pi_tw_t\), inverse pairing gives both \(\sum_t b_t\pi_t=\sum_t b_t^2/w_t=s/2\) and the diagonal decomposition preceding (6).
The middle covariance term is positive semidefinite and the off-diagonal terms retained from \(K^{\circ2}\) have positive multipliers.
The right side of (6) is at most \(s(1+2C/\sqrt m-s)/4\).
Independence gives the expected intersection as the dot product of the frequencies, so for large \(m\) each \(s\) lies between \((1-D/\sqrt m)^2/(1+2C/\sqrt m)\) and \(1+2C/\sqrt m\).
This makes the total defect in (6) \(O(m^{-1/2})\).
Each excluded letter costs at least \(c^2/(64m)\) and each squared off-diagonal entry on \(T_0\) has multiplier at least \(c^2/(16m)\).
The squared diagonal errors sum to at most \(s\), proving (7).
An eigenvalue below \(1/2\) costs at least \(1/4\) in the squared Frobenius norm.
The Gram matrix dominates the covariance, and positive row weights and invertible column rescaling preserve incidence rank, giving (2) even for repeated rows.

The variance on \(T_0\) is at most \((1+O(m^{1/4}))O(\sqrt m)\).
The complement contributes second moment \(O(\sqrt m)\) by its bounded mean and maximum size \(O(\sqrt m)\).
Centering both terms and using the square inequality suffices without independence within a row.
For the event \(B_{\rm large}\) that the sampled row is large, the gap \(m^{7/16}/2\) gives probability \(O(m^{-1/8})\) and \(\mathbb E[|S|\mathbf1_{B_{\rm large}}]\le O(m^{3/8})+O(m^{5/16})\).
Projection kills every normalized short row, so the trace on the common kernel is at most this expectation times \(\sqrt m/c\).
If \(E\) projects onto the exceptional eigenspace of the covariance on \(T_0\), the same trace is at least \(\operatorname{Tr}(P_0(I-E)P_0)/2\ge(\operatorname{rank}P_0-\operatorname{rank}E)/2\).
Hence the short rows on those columns have rank \(m-O(m^{7/8})\), which remains a lower bound after restoring the other columns.

### Counting modulo the whole integer

The zero residue contributes the full \(\log n\), including on every empty intersection.
The product of the additive orders of the summands kills their sum, also for the empty product.
Writing \(p_t=\pi_{A,t}\pi_{B,t}\), this gives
\[
 \sum_t p_t\log d_t
 \le \left(\sum_t p_t-1+D/\sqrt m\right)\log n.
\]
The upper bounds on the two squared frequency sums and \(p_t\ge c^2/m\) give (8) even with zero coefficients.

Restricting to the columns of a minor cannot increase the row lengths, so orthogonalization gives \(|\Delta_S|\le L^{r_S/2}\).
The integral row reductions are unimodular and the nonzero determinant ensures a nonzero pivot at each stage.
Reduction from the last coordinate upward gives one representative of each coset with coordinates in the respective diagonal residue ranges.
The quotient modulo \(n\) thus has order at most \(|\Delta_S|\).
Restricting the input and projecting the output can only decrease the image size, including for the transposed minor on the \(B\) side.
On each intermediate subgroup the loss factor is the order of its intersection with the next kernel.
This yields (9) with the full diagonal kernel \(\prod_t d_t\) as an upper bound on the middle loss and \(n^h\) as an upper bound on the final image.
It requires no field rank argument or common set of invertible coefficients.
After moving (8) to the left, the coefficient of \(\log n\) is at least \(m-O(m^{7/8})\), positive for large \(m\).
The right side is at most \(m\log L\), and \(m^{-1/8}\log m=O(m^{-1/16})\), as needed for exponentiation.

### Sharpness and the common row

For odd \(q\) the \(v-1\) ordinary points left after pairing \(x\) with \(e\) admit a pairing.
The line counts and the independent inclusion of \(e\) give the same frequency \(\lambda\) on every letter.
The row indexed by \(x\) uses the turns from \(e\), giving \((v+1)\lambda^2\to1<2\).
In every other row the total ordinary test weight after omitting the incoming ordinary point is at most \(v\).
The extra term \(\lambda^2=O(q^{-2})\) is smaller than the slack \(q/(q+1)^2\) for large \(q\).
Thus the scaled row sums are strictly below one.
Ordinary line intersections are all one modulo \(q\), including equal lines.
The extra indicators add a single outer product and the values one and two are units, giving width two and \(q/\sqrt m\to1\).
This shows sharpness for incidence data alone.

For pairwise coprime \(n_i\) of product \(n\), multiplying \(n/n_i\) by its inverse modulo \(n_i\) gives a coefficient selecting precisely the \(i\)-th residue.
Combining the weights and each factor entry in this way preserves inverse symmetry and (5) with one common exceptional position, also when some exceptional coefficients vanish.
The gcd hypothesis concerns the combined entries.
On complete components simultaneous right multiplication preserves \(g_xh_y^{-1}\), while reversal preserves the letter weight and negates the sign.
The signed left coefficients are therefore \(\sigma_x\alpha_x\).
Units modulo \(n\) remain units modulo each \(n_i\), and distinct labels prevent any loss of these terms on collection.
Each left support already has at least \(m-O(\sqrt m)\) elements by (2).
By (4) their sum is at least \((1-o(1))n^2\), so the logarithm in C605 (3) is at least \(2\log n-o(1)\) along a subsequence with \(n\to\infty\).
This argument gives no corresponding bound after arbitrary label coincidences and makes no completion judgment on A0006.

### Source scope

I checked Mghirbi and Douglas, arXiv:2611.04599v1, internal version 1.0.3, pp. 32–33 for the conventions and the positive vector in Theorem 8.1, and pp. 18–19 and 30 for the signed pairing and the exceptional term.
I checked the weighted extension directly in C609 without using its classification of projective type systems or any graph existence theorem.
Meckes, 27 April 2019, p. 58, gives the column norm inequality immediately before Theorem 6.14.
Applied to the transposed minor it is exactly the estimate checked above.
I verified that statement and its local derivation without auditing the referenced homework.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0610_v1.md#decision-initial) | Open decision of 2026-12-14T13:27 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0610_v1.md#statement) | All hypotheses and conclusions (1)–(5), including uniformity, sharpness and the vertex and label restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0610_v1.md#argument) | Whole proof through (6)–(9), the projective example, combined modulus and support bound. |
| [Finding](#finding) | [C605, frequency bound](../../claims/Yin_C_A0605_v1.md#proof-of-the-frequency-bound) | Reversal, positive vector and weighted inequality (9), also covered by [R554](Yin_R_A0554_v1.md#finding). |
| [Finding](#finding) | [C605, common row](../../claims/Yin_C_A0605_v1.md#a-common-row) | Product modulus, sum of left support sizes and logarithmic requirement (3). |
| [Finding](#finding) | [C605, signed cancellations](../../claims/Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits) | Complete components, simultaneous steps and actual collected coefficients. |
| [Finding](#finding) | [C609, signed products](../../claims/Yin_C_A0609_v1.md#why-these-are-the-relevant-factorizations) | Inverse-symmetric weights and the signed left factor, also covered by [R559](Yin_R_A0559_v1.md#finding). |
| [Finding](#finding) | [MD26, type incidence](../literature/MD26/Yin_U001.md#type-incidence-and-squared-turn-matrix) | Section 8, pp. 32–33, normalized incidence, inverse pairs, squared turns and the strict spectral hypothesis. |
| [Finding](#finding) | [MD26, Lemma 6.1](../../literature/pdf/MD26.pdf#page=18) | Pages 18–19, involution on shared steps and sign reversal. |
| [Finding](#finding) | [MD26, Proposition 7.11](../../literature/pdf/MD26.pdf#page=30) | Exceptional position and sign in the root calculation. |
| [Finding](#finding) | [Mec19](../../literature/pdf/Mec19.pdf#page=58) | Hadamard's column norm inequality preceding Theorem 6.14, applied to each transpose. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the logarithmic lower-bound question and limits of this obstruction. |
