---
author: Yin
---

# Independent review of the scalar logarithm comparison under an independent deformation

## Finding

At 2026-12-15T21:59 UTC I independently checked the statement and entire proof of the [F0459 v1 candidate of 2026-12-15T21:57 UTC](../../claims/Yin_C_F0459_v1.md#decision-additive-candidate) for Yin.
I was a separate Codex reviewer outside proof development.
I formed my initial findings from the candidate, applicable rules, Task and necessary mathematical inputs before checking the contextual ledger passage and the input assessments and reviews.
I received no development discussion or proposer defense.

The proof establishes (2) for each allowed coupling and fixed coefficient tuple on one event for all finite positive radii.
The bound \(J^+(L)/n=o(\log n)\) and the vanishing rank fraction are pathwise hypotheses.
No limit of the empirical singular laws or independence across sizes is required.
This comparison leaves identification of a limiting potential and completion of F0012 outside its scope.

### Ordinary square and polynomial factor

The input estimate for the half power applies to the active zero-diagonal colors under (L-off) before any eigenvalue limit.
For decreasing singular values the inequality \(s_{2i-1}(B+C)\le s_i(B)+s_i(C)\) preserves the \(O(n)\) sum of square roots under fixed sums.
Restrictions contract singular values, and the shift and \(A\) have bounded norm on each disk.
For any such error of half-power sum at most \(C_R n\), the first \(q>0\) terms of \(\sum\log(1+s_i)\) cost at most \(2q\log(1+C_R n/q)\) by concavity.
This is \(o(n)\) for \(q=o(n)\), including zero terms, and \(O_R(n)\) for the full matrix.

Consequently (7) of F0398 v2 gives the stated upper bound on \(J^+(M)\).
The identity \(J^-(M)=J^+(M)-\log|\det M|\) and the uniform disk \(L^2\) bound per negative root kernel give (3) since the singular values of \(S^{-1}\) are dominated by those of \(M^{-1}\) in decreasing order.
This meets the extra integrated-tail hypothesis of F0457.
For \(S=P-K\), perturbing \(-K\) by \(P\) costs \(o(n)\) in the first \(k\) positive logs, and \(s_{i+k}^\downarrow(S)\le s_i^\downarrow(P)\) controls the rest.
The half-power bound gives uniformly vanishing normalized positive log excess by \(\sup_{x>e^{b_0}}(\log x)/\sqrt{x}\to0\).
The negative excess after \(h\) vanishes in the iterated disk limit.
At fixed clip, deleting the indicated terms, padding and comparing by rank cost \(O(b_0(k+h+|T|)/n)\), including the zero entries.
This proves (4), hence asymptotic uniform integrability by approximation with bounded functions.

In the bordered matrix the Schur complement of \(H\) is \(-K_{I,J}\).
The bordered determinant has degree at most \(|T|\), even with the direct \(L_{I,J}\) term.
On the unit circle each restriction of \(L\) has positive logs summing to at most \(nd_n\).
The three error blocks together have the same half-power bound, so the preceding \(o(n)\) estimate and the Fourier coefficient bound give \(a_n\le d_n+o(1)\).
The leading coefficient of \(\det H\) has modulus one, also for empty \(T\).
The largest exterior operator norm is at most the largest entry modulus times \(\max_{j\le k}\binom Nj\), whose logarithm is \(o(n)\).
The polynomial attaining the coefficient maximum gives a lower log bound with disk \(L^1\) deficit \(O_R(|T|)\) by factorization and the centered kernel.
The upper excess costs at most \(\log(1+|T|)+|T|\log^+R\).
Indeed the second error in (5) equals \((\log|\det H|+J^+(K))/n-a_n\).

### Lattice and both singular flags

The exterior matrix multiplied by \(\det H\) is a restriction of the corresponding full exterior matrix with the \(T\) indices adjoined on both sides.
Its entries extend polynomially and its log norm divided by \(n\) has upper bound \(d_n+O_R(1)=o(b)\).
Interlacing with \(P\) leaves the bottom \(m+1\) values bounded above because \(k+m=o(n)\).
Thus \(F_j\ge F_0-O_R(m+1)\) almost everywhere, and the monic determinant bound gives the required \(o(b)\) disk norms after division by \(n\).
The smoothing, overlap and rounding estimates of F0451 therefore give the simultaneous lattice tests without subtracting a scalar.
Rounding after sampling does not enlarge the deterministic list.

At one size fix \(A,L\).
The mark representation concerns the original zero-diagonal colors.
After candidate revelation the exposures at \(D_0\), then \(T\), then outside the induced graph on \(V_0\) use sets determined at the preceding stages.
Thus \(H,K\) are fixed as functions of \(z\) before imposing any success event, and the eligible interior marks still have their product law.
The two directed increments retain their original moduli, and cuts in the induced graph inherit the full graph bounds at the specified sizes.
The certificate failure bound concerns mass intersected with the upper event under this law.
The \(n^{-20}\) cost and the separate site and cut bounds permit the union over \(n^{1/100+o(1)}\) specifications in both orientations.

In F0452 the multiplier \(e^{-v_j}\det H\) gives the pivot lower bound \(e^{-2w}\) since \(\log\binom Nj=o(w)\).
The upper events for \(j,j-1\) bound the columns and residuals by \(e^{2w},e^{-t+2w}\).
Submean gives the same \(O(b^{-15})\) lost fraction at pivot threshold \(e^{-n/b^{25}}\).
F0457 supplies the one- and two-column tests for this relative residual.
On deleting a good site the two projected leading exterior vectors retain at least \(e^{-n/b^{25}}\) each, dominating the gap error \(e^{-n/b^{12}+4w}\).
The deleted block is identical under either star alternative, and a vector vanishing at the site sees the change only on that row.
The volume ratios thus use exactly the same two upper events, even on singular alternatives.
The larger row bound and analytic estimate in F0452 apply unchanged.

The lift adds coordinates only in \(T\) and has the ordinary residual extended by zero.
With \(\theta=10\eta\) in F0457, at most \(4\eta n\) variable axes outside the common set fit the allowance.
The dimensions beyond the common \(20\eta n\) are \(O_R(n^{1/100+1/10+\log_4 3}m^2)=o(n)\).
Projection to \(O\) contracts distance and the logarithmic cost \(O(b^2)\) fits the available precision.
Equation (3) makes the area with \(\sum\ell_j>nb^2\) equal to \(o(1/b)\).
Bounded overlap permits the disk deletions, and \(m b^{-15}=o(1)\) covers the remaining pivot exceptions.
The jumps use only the successive log differences and this sum bound.
At each jump the projection inverse has norm at most two by the gap, and between jumps the total exponent cost is \(O(mn/b^{12})=o(n/b^2)\).
The endpoint \(\ell_{m+1}\le nb^2/(m+1)\) also covers a flag with no jump.
This yields (6) with \(\ell_2\) at \(i=1\).

### Isolated loss and conditional probabilities

Choose the deterministic minimizing phases under the noise law and the deletion fraction of F0458 v2 before the ordinary cap.
The second range in F0457 makes this cap uniform, so the exclusion tolerance is fixed after the cap and \(\omega\).
The bad set is measurable from the frozen data by the singular count in F0458.
Disks failing the quarter-area test have total area at most four times the overlap bound times \(\omega\).
On every other disk the good points outside the bad set occupy at least \(3/4-b^{-60}\) of its area whenever the disk tests hold.
Thus failure with mass at least \(n^{-5}\) gives a deterministic good \(z_0\) outside the bad set at mass at least \(n^{-5}/2\).
The imposed noise norm test is part of this event, so its own summable failure need not beat \(n^{-5}\).

At \(z_0\) the gap gives \(s_1/s_2\le e^{-t+h_2+4w}\), and regularity at the center gives the central cofactor lower bound \(e^{-2w}\) after scaling by \(e^{-v_1}\det H\).
The exterior product law above fixes the correction throughout the selected cube.
After fixing the central marks, exterior star changes preserve the central coefficients and have zero diagonal and polynomial norms.
The scaled minors are holomorphic by bordering, and the scaled lower-block adjugate is bounded by \(e^{h_2+2w}\).
Thus the two-sided row test needs no bound on a central row of \(L\).
For a combination of the two forced columns the central coordinate controls the first coefficient and the residual off the center controls the second by the nonzero increment and the \(n^3\) force bound.
All positions lie in \(V_0\), and the fixed support size is chosen after the graph parameters.
The two labels on regular members and at most 24 lost axes per move therefore give both analytic conclusions if there are enough usable sites.
The analytic exponent error is \(o(n)\) because \(t/b=o(n)\), and the residual divided by \(s_2\) costs at most \(e^{-t+h_2+o(n)}\).
These fit the slack in the single-disk test.

The first designation would force many large inverse diagonal entries by division by the central cofactor.
The second retains the bad marked ratios after removing \(o(n)\) sites by the incident count.
The disjoint groups and force bound give inverse-polynomial norm for unit combinations of the augmented response columns, and the inverse columns have unit force off the center.
F0457 therefore supplies both visibility tests in the three-corner calculation.
The two errors have exponents at most \(-an+o(n)\) and \(-(a/2-\delta)n+o(n)\).
Annihilating the two response lists retains a combination with coefficient norm bounded below, so the diagonal and then the group coefficients have the required smallness.
Only polynomial increments enter the final comparison, with equal moduli in the two orientations.

The ratio implication of F0441 consequently forces vanishing minimizing energy on the selected sequence.
The exclusion can be imposed before that conclusion whenever its deterministic prerequisite holds, with exponentially small loss in the original noise law.
The cap leaves \(c=\|y_I\|\ge a(y)/2\) after the further \(o(n)\) deletions, with total deletion within the allowance.
The two lifts scaled by \(1/c,\mu_n/c\) have residuals \(e^{-t+o(n)}\) since \(a(y)\ge e^{-b^3}\) and the median gives \(|\mu_n|=e^{o(n)}\).
The phase discrepancy on \(I\) tends to zero, contradicting F0458 at this \(z_0\).
No annular lower radius is needed.

Failure of a uniform bound at small fixed rank and \(t/(nb)\) fractions would give a violating subsequence with both fractions tending to zero.
The same argument applies to the fixed prerequisite powers.
Summing the single-size bounds intersected with those prerequisites is valid with random frozen data since independence is used only at that size.
The list costs \(n^{1/100+o(1)}\), the rank condition holds eventually, and the chosen lattice has uniformly \(t=o(nb)\).
The common-axis argument above works again, absorbing \(O(b^2)+O(w)\) into the remaining \(\tau n/2\) margin.

### Projected losses and endpoints

Write \(L_{O,O}=B_1 B_2\) through \(\operatorname{rank}L\) coordinates, padding with zeros if necessary.
Then \(K=[X_{O,T},-B_1]\operatorname{diag}(H,I)^{-1}[X_{T,O}^{\mathsf T},B_2^{\mathsf T}]^{\mathsf T}\).
The auxiliary size \(k\) enters the degree estimates without changing the physical normalization \(n\).
The inverse identity uses \(S^{-1}K=S^{-1}P-I\), with \(\|P\|\le n^2+C+R\) eventually, and \(K^*\) vanishes on the orthogonal complement of the enlarged \(W\).
Hence the half-precision test and common-denominator bounds of F0448 still hold.
Conjugating the transpose vectors gives the adjoint test.
Away from the isolated disks the lattice gives \(\ell_1/2\le\ell_2+an/2+3w\).
Whenever a residual is needed the corresponding loss is positive and the true singular space supplies it.
The integrated errors beyond \(2an\) cost \(O_\eta(hn/b^2+b^{-1}\int\sum_j\ell_j+h\log n)=o(n)\), and monotonicity gives \(\int\ell_{h+1}=o(n)\).
The dimensions cost \(O_R(\eta n)+o(n)\), and the missed area costs \(O(\omega)+o(1)\) in the truncated distance.
Taking countably many fixed parameter triples down to zero gives (7) by choosing near minimizers and taking their positive parts.

On each disk \(U_n-e_n\) has uniformly bounded \(L^2\) norm.
By (7) the set where the error is at most one eventually has at least half the disk area.
Integrating there and using the \(L^1\) bound on \(G_n\) bounds \(c_n'-e_n\).
Uniform integrability now upgrades (7) to \(L^1\), and restriction identifies the constants up to \(o(1)\).
The upper endpoint follows from \(d_n'\ge0\).
On \([r,2r]\) the remaining positive logs cost at most \(\log|z|+C_*/\sqrt r+o(1)\) after normalization, with \(C_*\) from the unshifted half-power sum.
The [one-variable circular mean formula](../literature/Den09/Yin_U001.md#mahler-measure) applied to each factor gives mean \(\log\max(|z|,|\lambda|)\), including roots on the circle.
Annular averaging then gives \(\liminf c_n'\ge-C_*/\sqrt r\) for each integer \(r\ge1\).
Thus projection to \([0,d_n]\) costs \(o(1)\), also when \(d_n=0\).
Equation (4) and restriction from integer disks finish the stated iterated limit.

### Source scope

I found no unresolved mathematical or attribution input.
I compared the reviews of [input powers and kernels](Yin_R_F0397_v1.md#power-tests), [perturbations](Yin_R_F0402_v2.md#finding), [minors](Yin_R_F0407_v2.md#finding), [marks](Yin_R_F0445_v1.md#finding), [measurements](Yin_R_F0452_v1.md#finding), [disks](Yin_R_F0455_v1.md#finding), [flags](Yin_R_F0456_v1.md#finding), [the isolated direction](Yin_R_F0458_v1.md#finding), [area comparison](Yin_R_F0459_v1.md#finding), [deformed sites](Yin_R_F0461_v1.md#finding) and [deformed exclusion](Yin_R_F0462_v2.md#finding) at the interfaces used here.
I used Deninger, arXiv:0905.0604v1, Section 1, pp. 1–2, at the recorded circular mean scope.
I did not repeat the external proofs or independently re-audit all prior chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0459_v1.md#statement) | Entire comparison, input conditions, order of limits, couplings and radii. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0459_v1.md#proof) | Complete proof including (3)–(5), the signed correction, tails and coefficients. |
| [Finding](#finding) | [Mesh](../../claims/Yin_C_F0459_v1.md#mesh) | Subharmonic bounds and conditional recovery of both flags. |
| [Finding](#finding) | [First direction](../../claims/Yin_C_F0459_v1.md#isolated) | Exceptional levels, conditional single-disk argument, uniformity, summability and common spaces. |
| [Finding](#finding) | [Area comparison](../../claims/Yin_C_F0459_v1.md#variation) | Direct low-rank term, projected tests, variation and convergence in area. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_F0459_v1.md#interval) | Disk norm upgrade, common constants, annular bound and clipping. |
| [Finding](#finding) | [Model and sites](../../claims/Yin_C_F0457_v1.md#statement) | All three assertions including the norm test and integrated-tail condition. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the intermediate comparison only. |
| [Finding](#finding) | [Conditional question](../../ledger/Yin_L_F0080_v10.md#deformation) | Context only. |
| [Finding](#finding) | [Half power](../../claims/Yin_C_F0393_v1.md#paths) | Active inputs under (L-off) on every coupling. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0398_v2.md#proof) | Deterministic estimate (7) for whole and restricted matrices. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0403_v2.md#minors) | Exterior comparison and disk estimate with a new lower right block. |
| [Finding](#finding) | [Disk tests](../../claims/Yin_C_F0451_v1.md#disks) | Grid, thresholds, list count and simultaneous tests. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_F0451_v1.md#mesh) | Application without subtraction of the scalar. |
| [Finding](#finding) | [Flags](../../claims/Yin_C_F0452_v1.md#statement) | Both orientations and precision beginning with the second loss. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Product law, increments, cut counts and energy. |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_F0441_v1.md#ratios) | Subsequences, minimizing phases and median normalization. |
| [Finding](#finding) | [Pivot](../../claims/Yin_C_F0452_v1.md#pivot) | Conditional certificate, multiplier and normalization. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_F0452_v1.md#row) | Exterior volumes and changes confined to a star. |
| [Finding](#finding) | [Subtractions](../../claims/Yin_C_F0452_v1.md#common) | Lifts, dimension count, area and jump estimates. |
| [Finding](#finding) | [Single disk](../../claims/Yin_C_F0454_v1.md#proof) | Success prerequisites and deterministic point outside the bad levels. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0458_v2.md#statement) | Order of choices, fixed bad set and scaled lifts. |
| [Finding](#finding) | [Central selection](../../claims/Yin_C_F0454_v1.md#selection) | Conditional product law and common cofactor estimates. |
| [Finding](#finding) | [Exterior cube](../../claims/Yin_C_F0454_v1.md#exterior) | Labels, force supports, two orientations and analytic bounds. |
| [Finding](#finding) | [Designations](../../claims/Yin_C_F0454_v1.md#pairs) | Large ordinary pairs and exceptional marked ratios. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0454_v1.md#change) | Visibility, inverse errors and the signs of increments. |
| [Finding](#finding) | [Phase selection](../../claims/Yin_C_F0454_v1.md#phase) | Cap, scaled residuals, uniform cutoff and axis removal. |
| [Finding](#finding) | [Measurements](../../claims/Yin_C_F0448_v1.md#statement) | Both pointwise tests and common comparison function. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_F0448_v1.md#degrees) | Identity auxiliary block and common minor denominators. |
| [Finding](#finding) | [Constant in area](../../claims/Yin_C_F0455_v1.md#proof) | Overlap, integrated errors and countable parameter choices. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform disk bounds independent of the eigenvalue law. |
| [Finding](#finding) | [Circular mean](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable formula for each scaled linear factor. |
