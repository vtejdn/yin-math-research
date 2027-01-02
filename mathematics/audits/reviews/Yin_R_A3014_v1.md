---
author: Yin
---
# Prescribing logarithms on a conjugation orbit

## Finding

At 2027-01-02T04:26 UTC an isolated agent working for Yin independently checked the full statement and argument of [C3020 v1](../../claims/Yin_C_A3020_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, contract and applicable rules without prior verdicts, drafts or proposer discussion.
I find the stated conclusions supported, including the endpoint \(-\infty\), the effective choice of indices and the simultaneous short tests.
I checked the uses of the fixed inputs below and treated their underlying results as given.
This finding covers the new argument and its interfaces.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) also asks about torsion-free groups, which the construction leaves unresolved.

### Effective values

In [C466 (2)](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) the new summand has nonpositive coefficient and all earlier coefficients decrease weakly in the nonnegative basis on the chosen interval.
The polynomials vanish at zero, so subtracting from the first polynomial and applying monotone convergence gives exactly twice the omitted-zero logarithm before division by two, even with a kernel or infinite negative integral.
Uniform computation of these traces on a list of inputs uses uniform access to word tests, as holds on the fixed group and in [C3019 (2)](../../claims/Yin_C_A3019_v1.md#a-computable-correction).
The observation about computable lists should be read with this input convention.
Decidability for each group separately would not give uniform word tests from a list of recursive presentations alone.

For (3) the search starts only at a positive gap \(u\).
At the least admissible position take an \(a_i\) large enough for the weighted term to reach \(3u/4\).
At the first subsequent position strictly below that threshold the term is at least \(3u/8\), so a dovetailed search with strict rational certificates terminates.
The running sum stays below or equal to the current target.
A gap eventually bounded below by a positive constant forces additions bounded away from zero, including if the target tends to infinity and the sum stays bounded.
Since each new position exceeds the stage, the first \(n+1\) stages settle entry \(n\).
The even rows require only one successful strict test each and give uniformly computable finite sums exceeding \(j\) in row \(2j\).
All cutoffs can be chosen from the formal templates and the empty row before filling the table.

### The group and the interval law

In the [pair construction](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) projection to the free factor detects the two free lists, and comparing the lift to the reduced base word gives membership and rewriting even with trivial or torsion marks.
The cyclic retractions make each opposite list a free retract in the [successive amalgams](../../claims/Yin_C_A2174_v1.md#two-decisions-at-one-interval-length).
Consequently finite diagrams embed and give uniform word tests in the union.
Collecting the shifts preserves the prescribed differences, and the shifted free list gives the free pair \(s,x\).
Killing \(v\) and the opposite list and forgetting the second coordinate on the first list respects both shift actions.
This retraction decides membership for the new HNN extension, where fixing \(s\) and inverting \(x\) is an involutive automorphism of the associated free subgroup.
Parity of \(x\) survives it.
The [tree argument](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), projection to the shift groups and the [torsion and word tests](../../claims/Yin_C_A1114_v1.md#groups-and-word-problems) give the asserted torsion bound and decidability through the finite products.

Linearization and the interval solve have triangular auxiliary systems with unitary diagonal, so the [shear and product rules](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) preserve the full log.
Injectivity follows from the Schur complements, making that log equal to \(\mathcal P\).
Backward propagation from the final \(\xi\), then the left boundary and forward propagation of \(\eta\), give \(v^nyv^{-n}\) at the right boundary, including \(y\) on an isolated vertex.
In [C448 (6)](../../claims/Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) the two outputs at a closed edge belong to different intervals.
The [fair involution lamps](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) give probability \(2^{-n-2}\) for each possible position of the origin.
Adding the corresponding diagonal traces gives one whole block trace with this weight.
The weights sum to \(1/2\) and their first moments in \(n+1\) sum to one.
Thus the bounded positive parts are integrable, the negative parts sum monotonically, and dilation adds \(2p\log L\) as in (4).

On each finitely assigned row the endpoint laws form a finite list with a common [inverse tail exponent](../../claims/Yin_C_A3019_v1.md#bounds-for-the-inverses-of-the-fixed-expressions).
Each propagation output sums unitary translates of at most \(2(n+1)\) error components, giving the asserted linear bound on the solution maps by Cauchy–Schwarz.
Pulling the retained spectral space back by \(H_n\) loses at most the discarded trace by polar decomposition of the discarded projection times \(H_n\).
For \(R\ge2C(n+1)\) this gives a bound of order \((n+1)^{2a}R^{-a}\), using total endpoint mass if the cutoff is below one.
For smaller \(R\ge1\) the full block mass is bounded by a constant times \((n+1)^{a+1}R^{-a}\).
The geometric weights absorb both powers, and integration gives a positive inverse moment of any order strictly below \(a\).

### Templates, indices and embeddings

The [character corner](../../claims/Yin_C_A3017_v1.md#common-operations) divides summed trace by \(D_0\), with a constant on the complement, so squaring doubles the log and halves an admissible inverse exponent.
The [two single-term constructions](../../claims/Yin_C_A3017_v1.md#two-forms-of-a-single-term) apply with reversing letter \(d\) and the parity homomorphism separating the moving term.
Their sparsity, integrality, inverse estimates and the fixed coefficient bounds hold throughout the orbit.
In (5) all three offsets are positive computable reals and the coefficients \(c_F\) of the subtracted losses are positive rational numbers.
Thus lower approximations to \((b_F-p_*)/c_F\) and padding of the odd program indices suffice for each prescribed sequence, without testing finiteness.
The even rows give divergence through finite values for all three families.
For the many-one reduction every discarded candidate witness remains discarded at later stages, so the least surviving candidate with the stated fallback increases weakly and is bounded exactly when a permanent witness exists.
Conversely a common integer lower bound on the rational approximations gives the required existential-universal test.

I checked and accept [Chi14, arXiv v4, Theorem 2.2, p. 3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) and [Wag24, arXiv v2, Theorem A (1), (5), p. 1](../../literature/pdf/Wag24--arxiv-v2.pdf#page=1) at statement level without auditing the source proofs.
The finite generators and enumeration of trivial words supply both presentation hypotheses.
The first embedding preserves torsion orders and the second gives a decidable ambient word problem since \(J\) has one.
Right cosets preserve the regular laws, and only fixed generator images are needed.
Integer dilation of the scalar root adds \(2\log k'\) to the log of its square.
The first rational upper bound suffices to choose \(k'\), and taking running minima of rational upper estimates for exponentials or logarithms also works at determinant zero using strictly positive approximants before taking logs.

### Agreement and convergence

In a pinch the retraction of the middle word is a power of \(x_e\).
Appending its inverse adds no shifts, so all membership tests still see second-coordinate differences of size at most \(2m_e\).
Replacing a pinch never increases length.
Thus the two rows have identical short tests, including the tests needed for the odd moments through degree \(2N-1\) in [C3015 (2)](../../claims/Yin_C_A3015_v1.md#a-single-positive-integer), whose words have length at most \((4N-2)w\) for \(N\ge1\).
The constant term at \(N=0\) is independent of the input.
Only cyclic marker tests are needed in addition, uniformly in the permitted parameters.

The site unitaries \(v^{l-n}\) remove propagation labels and leave the pair \(x_e,y_n\) on the boundary, so all short blocks have the same singular laws at \(e\) and zero.
The tail sum in the comparison is \(\sum_{n>h}(n+1)2^{-n-2}=(h+3)2^{-h-2}\), allowing the required computable enlargement of \(h\).
Passing to the scalar square contracts the bound because the complement is constant and the corner has trace factor \(1/D_0\).
In [C3015 (5)](../../claims/Yin_C_A3015_v1.md#an-exact-conditional-expectation) the conditional law is input independent and \(0\le J_0\le N\).
The [two-eigenvalue calculation](../../claims/Yin_C_A3018_v1.md#agreement-and-precision) therefore bounds the test by \(2\sqrt{N/m}\), giving (2) also at \(N=0\).
For the introductory comparisons, [C3018](../../claims/Yin_C_A3018_v1.md#a-single-orbit) allows an enumerable set of divergent indices, and [C1235](../../claims/Yin_C_A1235_v1.md#binary-digits-of-a-determinant) realizes the interval across solvable markings and all enumerable degrees on one group.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A3020_v1.md#statement) | Entire range, three families, effective indices and complexity, ambient choices, short tests and bounds (1)–(2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A3020_v1.md#argument) | Whole proof, including (3)–(5), all new constructions, estimates and applicability of the cited inputs at the scopes above. |
