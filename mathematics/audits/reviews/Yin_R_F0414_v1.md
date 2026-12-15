---
author: Yin
---

# Independent review of site restoration with extra coordinates and approximate transpose symmetry

## Finding

At 2026-12-15T15:56 UTC an isolated Codex reviewer outside proof development checked the full argument of [Yin_C_F0410_v1](../../claims/Yin_C_F0410_v1.md#statement) for Yin.
The reviewer formed the initial findings from the candidate, the Task scope and the mathematical inputs without prior review conclusions, development dialogue or author defenses.
The reviewer flagged the dependence of the estimates on fixed dimensions and rechecked the explicit convention now in the statement.
Both the channel count and the number of colors are fixed, and the coefficient bounds are uniform over the permitted frozen data.
Under these hypotheses the proof establishes (6) and both cases of (7) for each fixed prefix and each fixed positive exponent.
This finding covers the abstract implication only.
It leaves verification of its hypotheses in applications and completion of F0012 outside its scope.

### Conditioning and the count of small singular values

If the violation has mass at least \(p>0\) inside \(\mathcal E_n\), imposing a slowly growing finite collection of old tests with total loss below \(p/4\) leaves a positive lower bound on the integral of the conditional violation probability over admissible frozen data.
Thus a deterministic sequence retains positive conditional mass and eventually satisfies each fixed test.
Reducing the rational exponent loosens the residual constraint and strengthens the required visibility.
The estimates then use the original conditional product law, even when \(\mathcal E_n\) depends on the fresh entries.

For \(m=\min(k,q)>0\) use the empty source list with tolerance below one and \(2a<v\).
The two kernel bounds give a uniformly nonzero pullback of each unit functional in the respective basis constructions.
Each successive choice still has order \(n\) possibilities after the omissions.
In a projected \(m\)-square minor the \(m\) disjoint bases give mixed coefficient \(m!\), with at most \(O(n^{qm^2-m})\) extensions per selected tuple.
Only one orientation occurs in the leading terms, which survive the offsets.
The determinant bound gives (8) by the subexponential norm bound, using a union bound over the two observations and boundedly many indices.

The order of limits in (1) permits choosing \(B\) before fixing \(L\).
After fixing \(L\), the larger bound \(B'\) leaves at most \(4(L+1)B'/b\) relevant exponents across all matrices, so the conditional probability of losing the common cut is at most \(32(L+1)B'\delta/b^2\).
At the cut the kernel restrictions cost at most \(|k-q|\) dimensions.
Projection onto \(W\) bounds the new component by \(3e^{-(t+\delta-\xi)n}\), with that component forced to zero if \(k=0\).
The complementary old inverse costs at most \(e^{(t-\delta)n}\).
The last equation and the second observation then bound the old low component by \(e^{-(2\delta-2\xi)n+o(n)}\).
These estimates exclude a remaining unit vector, including when \(k=q\).
The recurrence reaches a count at most \(q\) from the initial bound \(2B/b\).
The cut was independent and every allowed cut detects a violation at index \(q+1\).

### The paired restoration

Selecting the old data with the preceding bound at \(u+2q\) and taking subsequential limits of the first \(q+1\) scaled losses gives \(k\le q\) separated directions, allowing infinite positive losses.
The perturbation in (5) preserves an exponentially small value at a smaller exponent.
When \(k\ge1\), two such values after elimination force a small determinant upon deleting one old row and column, since the restricted input meets the two-dimensional low space.
For the first index use the full reduced block, including when \(k=0\).
In degree \(2hq\) each new row and column must contribute a fresh factor.
The offsets and \(D\) disappear, and any coefficient involving the old small diagonal is exponentially negligible.

The weighted difference cutoff retains second moment \((2+o(1))/n\) by centering, independence and (4).
For degree \(d\) the thinning probability \(\rho=1/(8n\eta_n^2)\) gives \(n\rho\to\infty\).
A positive fraction of large distinct-site coefficients would give order \((n\rho)^d\) successful lists with high probability, since all pairs overlapping in \(j\ge1\) sites together contribute at most \(O((n\rho)^{2d-j})\) to the variance for each \(j\).
Greedy selection among \(O(n\rho)\) accepted positions gives a growing matching.
A real or imaginary projection keeps at least half of it with at most a factor \(\sqrt2\) loss.
The lower difference cutoff costs only a polynomial factor, so the projected interval is shorter than the retained coefficient scale.
This proves the required vanishing of the large-coefficient probability under putative failure.

For the ordered returns, the untouched probes give \(s_{\min}(C_*)\ge\sqrt c\) on disjoint groups.
Choose the exceptional list fraction after the basis success probability is fixed.
Then \(MGC_*=C_*\) gives \(s_{\min}(GC_*)\ge\sqrt c/\|M\|\), and the polar frame has residual supported on the selected ordinary sites, even with additional coordinates.
Thus the ordered tests of arbitrary fixed length survive.
Their scalar pairings have infinite rank for every nonzero functional, so neither return projection loses surjectivity on finite-codimension restrictions.
The successive finite selections keep the witness inverses in the exponential quotient and kill all prescribed distinct-label coefficients.
In polarization, disjoint early arguments supply the linear slots and the later pairs supply the quadratic slots by backward substitution within their stable spans.
The factorial multiplier is nonzero.
Both return blocks in each pair can be invertible together, contradicting determinant vanishing for \(k=0\) and for the second-index test at \(k=1\), where the zero-size Schur minor equals one.
For larger \(k\), two independent annihilators for fixed nonzero \(y\) would force two different kernels of \(P_a^{\mathsf T}x\) to equal the kernel of \(Q_a y\).
Hence each unused pair can increase rank while it is below \(k-1\), as required.

### Symmetry and sources

Even-dimensional skew pairing includes the nullspace, so singular perturbation transfers a first-index violation to the second index.
For approximate symmetry the second-index result at \(u+2\) leaves only \(k=1\) after the invertible old case.
Positive conditional mass in (9) bounds the frozen old discrepancy deterministically.
Symmetrizing preserves the gap and both spread tests since \(e^{-2an}+e^{-vn}\le e^{-an}\) eventually for \(2a<v\).
For each new site independence across old sites gives \(\sum_i p_i\le-\log p\).
Copying one color cancels its offsets with exceptional probability at most \(2p_i\).
Dividing by the difference costs at most \(n\), and weighting then averaging over the old site costs \(O(\eta_n^2\sum_i p_i)=o(1)\) in failure probability.
This permits imposing (10) at every finite stage before passing to the quotient.
The common scalar in \(W=\omega\bar Y\) gives \(Q_a=\omega P_a^{\mathsf T}\) at both sites, and \(G=G^{\mathsf T}\) gives the positive transpose relation on returns.
Equation (11) of the paired rank argument gives the opposite sign since both graph matrices equal \(\omega I_q\).
Surjectivity over a field of characteristic zero excludes this.

The recorded source statements cover the uses checked here.
Meka, Nguyen and Vu, Theorem 1.6, applies to the projected real multilinear polynomials in independent fair signs at fixed degree after scaling to unit intervals.
Youla's equations (2)–(3) identify the skew pairing, also proved locally in the exact-form argument.
This review checked applicability against the source units without re-auditing the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0410_v1.md#statement) | All hypotheses and event quantifiers through (7), including fixed sizes and uniform bounds. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0410_v1.md#linear) | Frozen selection, linear minors, offsets and simultaneous probability estimates. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_F0410_v1.md#threshold) | Order of choices, cut probability and all cases of the count recurrence. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0410_v1.md#pair) | Conditional pair proof with additional coordinates, old gap selection and transfer of (6). |
| [Finding](#finding) | [Symmetry](../../claims/Yin_C_F0410_v1.md#symmetry) | Both approximate forms, weighted probe law and first-index contradiction. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0406_v1.md#selection) | Countable tests and deterministic frozen sequences. |
| [Finding](#finding) | [Linear bases](../../claims/Yin_C_F0405_v1.md#linear) | Successive basis choices, inverse bounds and exceptional fractions. |
| [Finding](#finding) | [Sign test](../../claims/Yin_C_F0405_v1.md#signs) | Single orientation, cutoff, thinning and matching. |
| [Finding](#finding) | [Border elimination](../../claims/Yin_C_F0405_v1.md#reduction) | Singular-space reduction and disjoint substitutions. |
| [Finding](#finding) | [Pair hypotheses](../../claims/Yin_C_F0407_v1.md#statement) | Number of pairs, conditional scope and probe law. |
| [Finding](#finding) | [Pair experiment](../../claims/Yin_C_F0407_v1.md#experiment) | Reduced minors and the mixed-orientation coefficient estimate (5). |
| [Finding](#finding) | [Witnesses](../../claims/Yin_C_F0407_v1.md#witnesses) | Both linear tests and arbitrary fixed lists of ordered returns. |
| [Finding](#finding) | [Field](../../claims/Yin_C_F0407_v1.md#field) | Diagonal selection, prime ideal and stable projections. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0407_v1.md#polarization) | Disjoint labels and determinant identity (8). |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0407_v1.md#rank) | Schur minors, rank increase and graph identities through (11). |
| [Finding](#finding) | [Exact forms](../../claims/Yin_C_F0406_v2.md#exact) | Skew pairing and symmetric bottom vectors and complementary inverse. |
| [Finding](#finding) | [Difference law](../../claims/Yin_C_F0402_v1.md#statement) | Cutoff normalization in (2). |
| [Finding](#finding) | [Copies](../../claims/Yin_C_F0402_v1.md#copies) | Independence of thinning and sign choices. |
| [Finding](#finding) | [Matching theorem](../literature/MNV16/Yin_U001.md#matching-rank) | Definition 1.5 and Theorem 1.6, journal PDF p. 3. |
| [Finding](#finding) | [Skew form](../literature/You61/Yin_U001.md#skew-congruence) | Pairing and parity, printed p. 694, equations (2)–(3). |
