---
author: Yin
---

# Independent review of the four reflected coefficient forms on real Wigner inputs

<a id="four-forms-real-input"></a>
## Finding on the actual two-moment law

Review performed on 2026-12-01T22:34 UTC for Yin.
I had reviewed preceding positive-frame results but did not develop this four-tuple classification or the quaternionic terminal construction.
I used the fixed v4 and its necessary fixed predecessors without developer drafts or another finding about this revision.
For arbitrary fixed complex square coefficients with positive full complex frame and original real symmetric two-moment Wigner colors, including arbitrary permitted genuine real diagonals, the ordinary normalized logarithm converges in probability through all dimensions and almost surely along all dyadics, and its full almost-sure limsup has the same finite free value under every coupling.
Complex spectral shifts included in the drift are allowed.
This proof uses the real symmetric input hypothesis for all four reflections and does not by itself cover an arbitrary oblique-line upper law.

### Classification and simultaneous forms

Normalize on the left by an invertible real-parameter scalar evaluation \(M\).
The new constant is \(I-\sum t_jB_j\), \(t_j\) real; every symmetry or similarity established on all normalized generators therefore applies also to the normalized drift with the appropriate left multiplier.
Transitivity and full matrix generation pass to transpose and conjugate tuples.
The kernels of the four evaluations of the unital free algebra are maximal two-sided ideals and coincide exactly for equivalent irreducible tuples.
For inequivalent classes, the product of the other kernels maps onto any chosen simple factor while vanishing in all the others.
The direct-sum image of all positive-length words is a two-sided ideal surjecting to every factor, hence the whole direct sum.
Elementwise transpose and entrywise conjugation act as commuting involutions of similarity classes, so the classified stabilizers and their cosets are exhaustive.

A transpose intertwiner \(B_i^{\mathsf T}S=SB_i\) is unique up to scalar, and \(S^{\mathsf T}=\pm S\).
If skew, each \(SB_i\) is skew and \(e^{\mathsf T}SB_i e=0\) for any nonzero complex \(e\); transitivity contradicts \(e^{\mathsf T}S\ne0\).
The adjoint intertwiner can be made Hermitian by a scalar phase.
A conjugating antilinear intertwiner has scalar square, real and nonzero by associativity with that antilinear map.
Its positive-sign normalization gives a real form in a fixed-vector basis, and negative sign gives a paired basis with \(\kappa=J\,\mathrm{conj}\), \(J\) orthogonal skew and \(J^2=-I\).
Each pair is linearly independent; quotienting by the previously generated invariant pairs extends it to a basis.
In that basis \(\kappa\) is antiunitary.
If another involution stabilizes, the entire four-group does.
Then \(J\bar S J^{-1}\) preserves the transpose-intertwiner line, since transpose preserves quaternionic linearity in this basis.
This conjugate-linear involution on the line has a nonzero fixed symmetric intertwiner, necessarily invertible.
It gives the joint symmetric quaternionic form, including its drift.
These left multipliers and channel similarities preserve the positive frame up to fixed constants and change the finite and free log by the same normalized constant.
The transposed normalization under a left multiplier is similar to \(B_i^{\mathsf T}\), and likewise in the adjoint case, so inequivalent reflected classes are not silently identified by the change of form.

### Four physical contractions and the exact matched image

For sites on distinct panels, before taking the real trace the matched cross response is \(A_jG_{rs}A_k+A_kG_{sr}A_j\).
Transposing the second scalar trace cyclically converts it to the \(rs\) block of \(\operatorname{Tr}_q(\bar C A_j^{\mathsf T}G^{\mathsf T}A_k^{\mathsf T})\).
Adding their two numeric conjugates gives exactly the displayed four terms with coefficients \(C^*,\bar C,C^{\mathsf T},C\).
The first and third retain the physical order, while the full transpose and adjoint exchange both site and channel indices.
All four use the genuinely same real symmetric Wigner inputs.
At the common real scalar substitution the corresponding formal words lie in the separate simple factors already determined.
Once the first contraction can be isolated, nondegeneracy of trace and an invertible span combination on the two sides imply \(C=0\).

For the trivial stabilizer all four cases separate directly.
In the transpose-only symmetric form the second term equals the first for symmetric \(C\), with its conjugate in the distinct class.
In the adjoint-only Hermitian form the fourth equals the first and the other conjugate class remains distinct.
For quaternionic-only symmetry the traces of products of quaternionic-linear matrices are real; pairing the swapped term by adjunction leaves the first and last classes distinct.
In simultaneous quaternionic symmetry and transpose symmetry the real trace and transposed exchange reduce the whole test to the first term.
Positive conjugation sign gave the preceding real-form theorem, independently of any extra stabilizer.
For each retained case the actual finite symmetrized output belongs exactly to the indicated real space.
Spectral truncation of the pseudoinverse at a strict singular-value gap respects transpose, adjoint and antiunitary similarity by functional calculus or SVD, so these symmetries stay exact on the chosen finite top inverse.
Thus real probe pairs see a fixed ball in the appropriate output space after the finite-rank and bounded-height comparisons, and the prescribed matched block belongs to that space.

### Real input projections and paired quaternionic volumes

For high-dimensional principal trims a complex leading input projection of rank \(d\) need not retain its entire realified rank on real coordinates.
The needed fixed-fraction statement follows from the real-part restriction: its real matrix is positive with trace \(d\), rank at most \(2d\) and norm at most one, so at least \(c d\) singular directions have a fixed floor.
Together with the positive coefficient frame and the genuine supported-block projection estimate this proves the conditional projected lower bound; the net for a complex channel has fixed dimension \(2q\).
Both old singular frames also retain polynomial norm after the admissible physical-site deletions by the nonsymmetric rectangles for the matrix and its adjoint.
All of this uses real original draws with complex coefficient vectors.

For a quaternionic old matrix, its \(L^*L\) commutes with the antiunitary \(\kappa\) of square \(-I\).
A vector and its \(\kappa\) image are orthogonal with equal norm; each eigenspace therefore has even complex dimension.
The positive singular pairs can be transported together to the left singular frame; the zero spaces may be completed separately by paired bases.
The largest *strict* gap has even bottom multiplicity \(r\).
At \(l=r/2\) added sites the two active channels are \(e,\kappa e\) forming a standard real-coordinate pair.
The old-to-new maps from both \(A_j\) and \(A_j^*\) intertwine \(\kappa\) at each real probe, since the finite physical variables are real.
Projection onto the orthogonal complement of already constructed paired columns preserves this intertwining.
Use one real Gaussian on the surviving raw coordinates for both left and right active \(e\)-tests.
In each frame a chosen perpendicular scalar observation has a real or imaginary component of variance \(\gtrsim N^{-5}\); choosing a small fixed threshold and bounding the common probe norm gives positive joint success by a union bound, without assuming independence.
The two residual \(\kappa e\) columns are then precisely the images of their respective first residual column under \(\kappa\), not independently selected witnesses.
Both frames gain two-dimensional volume equal to the square of the norm of their own residual first column, so the two active determinants have polynomial lower powers \(N^{-Cr}\).

For each alternative at a given site four disjoint early physical slots reproduce both complete linear lists from that same real witness and their genuine returns.
Each of the \(q-2\) remaining late pairs can realize the projection off both active channels with all required ordered mixed terms zero; the regular site target is \(I_q\).
At zero bottom every old row and column must use an active linear observation.
Fully polarizing the degree-four early part with identical data at the four slots multiplies its diagonal evaluation by \(4!\).
The two active determinants may appear with a conjugation but their absolute product is the required nonzero coefficient.
When \(q=2\) all four slots are early and this same four-linear identity works without a late detector or a complementary determinant assumption.
The q-channel restored signed-gap budget, sparse disjoint support counts and \(2q\)-physical-site selector degree remain unchanged.
The successive probabilities and logarithmic costs therefore give the stated marginal, dyadic and full-limsup conclusions with the original real entries.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Four forms with real inputs](#four-forms-real-input) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Four forms with real inputs](#four-forms-real-input) | [Exact v4 theorem](../../claims/Yin_C_F0385_v4.md#statement) | Arbitrary fixed complex coefficients, original real Wigner laws, genuine diagonals, full frame and pointwise size modes. |
| [Four forms with real inputs](#four-forms-real-input) | [Similarity classes](../../claims/Yin_C_F0385_v4.md#argument) | Comaximal kernels, nonempty word span, transposed normalization and the four-class stabilizer. |
| [Four forms with real inputs](#four-forms-real-input) | [Real and quaternionic forms](../../claims/Yin_C_F0385_v4.md#forms) | Bilinear and Hermitian intertwining, both antilinear squares and simultaneous symmetric quaternionic form. |
| [Four forms with real inputs](#four-forms-real-input) | [Physical reflected observations](../../claims/Yin_C_F0385_v4.md#observations) | Four exact terms on the same inputs and isolation in each correct finite output space. |
| [Four forms with real inputs](#four-forms-real-input) | [Paired terminal](../../claims/Yin_C_F0385_v4.md#terminal) | Real support projections, two old quaternionic SVD frames, same physical probe, four early slots, \(q=2\) and original return. |
| [Four forms with real inputs](#four-forms-real-input) | [Two-frame predecessor](../../claims/Yin_C_F0385_v2.md#terminal) | True reflected borders, simultaneous same-probe tests on distinct old singular frames and size budgets. |
| [Four forms with real inputs](#four-forms-real-input) | [True supported projection](../../claims/Yin_C_F0367_v7.md#support) | Fixed-fraction real directions under a complex leading projection. |
| [Four forms with real inputs](#four-forms-real-input) | [Two active directions](../../claims/Yin_C_F0362_v9.md#many-power-boxes) | Same-data polarization, original slots and sparse mixed-coefficient accounting. |
| [Four forms with real inputs](#four-forms-real-input) | [Whole-site probability](../../claims/Yin_C_F0385_v1.md#return) | Fixed-degree true real edge selector, reverse exposure and summable dyadic costs. |
