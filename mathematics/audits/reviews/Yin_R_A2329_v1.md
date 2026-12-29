---
author: Yin
---

# Independent review of equation kernels, scalar valuations and trace ranks

## Finding

At 2026-12-29T15:18 UTC a separate agent outside proof development independently reviewed the entire [statement](../../claims/Yin_C_A2361_v1.md#statement) and [argument](../../claims/Yin_C_A2361_v1.md#argument) of C2361 v1 for Yin.
The initial review used the fixed working file with Git blob `5beff86a8d2bcfe6ac0ad6c3310f3e5e104bf9a3` and the contract and cited inputs below, without development dialogue, author defenses or prior findings on C2361.
The reference commit for the existing inputs was `39b869d33e69cd7fcb684b627c02026c6f8ad9a5`.

**PASS.**
The proof establishes the scalar comparisons in criterion 3 of A0009 v6, with the indicated restrictions on morphisms, and the characterization of ranks above traces.
This finding covers the uses of the earlier results in this argument.
The other reconstruction obligations and the independent review of the full Task remain separate.

### Equations and arrows

For each row outside the left row span of \(A\), C2346 supplies a character of the discrete quotient nonzero on that row's class.
The lift to \(X^n\) kills every left multiple of every row of \(A\), so it belongs to the equation kernel.
Thus kernel inclusion gives precisely left factorization in the required direction.
Preimages and inclusion give the two product bounds, and the extra rows \([0\ D]\) in condition 3 preserve the kernel exactly under its stated hypothesis.
Conversely every upper triangular array satisfies that hypothesis for its bottom block.
Products of kernels give direct sums, also in empty dimensions.
Both translations between measurements and ranks use individual coordinates, and the rank axioms cut out a closed convex subset of the product of the bounded intervals.

For \(f\) dual to \(h\), the multipliers \(s h(t)\) exhaust the target ring already at \(t=1\).
Consequently \(f^\sharp\ker T_A=\ker T_{h(A)}\), which respects identities and composition even for a proper inclusion.
The imaginary part modulo one witnesses the failure of plain preimage for \(\mathbb R\subset\mathbb C\).
In the infinite-dimensional endomorphism ring the even and odd embeddings give a factorization of \(I_2\) through one coordinate, so this nonzero ring has points and no rank.
For the zero ring the two normalizations conflict directly.

### Scalar valuations

The sign change of C1258 v2 is harmless at zero and for Hermitian squares.
In C1186 v2 the empty values give the rank, whereas \(V_{\rm L}(B,I_p)=p-r(B)\) for \(p\) rows forces equality under full bilateral comparison.
Formula (3) commutes with substitution for every unital homomorphism, even if the image of the center fails to be central.

For a nonzero unital \(C^*\)-algebra, the level-one test of C2353 selects the unital contractions.
Such functionals are real on selfadjoint \(a\) by the norm bound on \(1+\mathrm i t a\), then positive by testing \(1-a\) for positive contractions \(a\).
Conversely Cauchy–Schwarz bounds the norm of every state by one.
In path coordinates the normalized character is \(p(1/4)\) by the polar convention, and equality of the two translations tests both parts of each commutator by C2351.
For the multiplier tests, conjugation by \((\delta I+B^*B)^{-1/2}\) and closure of the positive cone recover column order, with row order by adjoints.
The bounds \(\|a\|^2\) for the two empty evaluations and \(\max(1,\|a\|)\) in the tracial comparison supply exactly the bounded cases of C1186 v2.
Functional calculus through the representations gives (4) and (5) with the summed matrix trace.
Squares and the substitutions \((2^h-1)^{1/2}\) recover the states continuously and affinely.
These formulas commute with unital \(*\)-homomorphisms.
The first vector compression is positive at every amplification, yet kills \(E_{21}\) while sending \(E_{21}^*E_{21}\) to one.
It distinguishes the two equivalent diagonal projections, so it preserves neither traces by pullback nor ranks by substitution.
Transporting (4) through states works for unital \(2\)-positive maps since composition with a state preserves positivity and normalization.

### Rank, image and topology

The lower estimate for logarithmic growth fixes a cutoff before increasing \(s\).
For the upper estimate the cutoff may depend on \(s\) because (10) takes a supremum.
Dividing by the maximum tending to one controls the error after applying \(\tau_n\), whose norm is \(n\).
The same comparison at zero applies to the squared positive part in (11).
The two product estimates allow fixed positive rescaling since the logarithmic denominators have ratio tending to one.
In the triangular test the bottom projection annihilates the first block column and has row square \(I\), verifying both premises of (14) in C1258 v2.
The zero factors, normalization and direct sums follow from (5)–(6).

For (11) a common decreasing cutoff width suffices at finitely many endpoints, and the resulting trace error is at most \(n(d+\delta)\).
For general ranks continuous factorization gives monotonicity and a uniform \(nd\) bound on the right sum error.
The separated cutoffs in (12) factor through \(n\) coordinates, while their oppositely shifted sum dominates \(dI_n\).
Integrating removes the shifts even for discontinuous ranks.
Comparable ranks therefore agree on both complementary integrals and hence along any finite chain.

Under (8) the scalar unitary mixing two diagonal entries forces additivity on the positive cone without assuming the entries commute.
Homogeneity and normalization give a state by linear extension, and conjugation invariance gives traciality since unitaries span.
All matrix values now follow from (8), equivalently from testing the proposed valuation on \((2^H-I)^{1/2}\).
Shifting the integral subtracts the contribution of \((H-d)_+\), so the average over \([0,d]\) equals \(\tau_n(h_{0,d}(H))\).
As \(d\) decreases to zero the average tends to the right limit, exactly the supremum over strictly positive thresholds.
Each cutoff at such a threshold factors through \(A^*A\), giving the bound by \(r(A)\).
This proves (9), uniqueness and leastness in each component containing a trace rank.

Uniform sums give closedness, convexity and continuity of trace recovery.
The supremum of continuous evaluations in (10) gives lower semicontinuity of the forward coordinates.
In the topology of strict lower bounds, taking the supremum of right sums gives lower semicontinuity of the integrals and the complementary integral gives upper semicontinuity on the image.
For evaluations at \(1/m\) the coordinate function retains rank one in every convergent subnet, although the recovered evaluation at zero gives it rank zero.
This verifies the discontinuity and necessity of the equality in (9).
Restriction preserves cutoffs and permits a common integration bound even when the norm drops.

### Source coverage

The cited sources suffice for these uses.
I checked the rank axioms, product compactness, functional calculus and order at the passages below and used the textbook theorems without auditing their proofs.
C1078 supplies an earlier comparison.
Hung and Li's operation agrees with (9) by the invertible factor \(|A|+\sqrt t\) for \(t>0\).
The image criterion is proved locally without assuming that every rank satisfies (8).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2361 v1 statement](../../claims/Yin_C_A2361_v1.md#statement) | All definitions, hypotheses, functors, equivalences, image, order and topology assertions. |
| [Finding](#finding) | [C2361 v1 argument](../../claims/Yin_C_A2361_v1.md#argument) | Whole proof including (1)–(12), examples, degenerate cases and naturality. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Criterion 3 only for the forgetful comparisons to ranks, states and traces and their arrow classes. |
| [Finding](#finding) | [C2346 v1](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, section coordinates, translations and arrows. |
| [Finding](#finding) | [C2351 v1](../../claims/Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Complex state paths, slopes, traciality, topology and composition. |
| [Finding](#finding) | [C2353 v1](../../claims/Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar normalization, level one and positivity of unital contractive functionals. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Items 1–3 for exact ranks, bounded states and bounded tracial valuations. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Item 1, stabilized tests (5)–(6) and tracial comparisons (13)–(14). |
| [Finding](#finding) | [C1078 v1](../../claims/Yin_C_A1078_v1.md#what-rank-and-logarithms-retain) | Earlier extraction and recovery by cutoffs on the full algebra. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | ArXiv v4, Section 2.4, p. 8, axioms (SMat1)–(SMat4). |
| [Finding](#finding) | [HL23](../literature/HL23/readme.md#yin) | ArXiv v4, Proposition 5.12, pp. 20–21, threshold formula for comparison. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Chapter VIII, §§1–3, especially 2.6–2.7 and 3.4–3.7 on normal and positive elements. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorem 37.3, p. 234, compactness of arbitrary products. |
