---
author: Yin
---

# Sparse binary character projections and the corrected terminal estimate

## Finding

At 2026-12-16T02:04 UTC I completed the independent mathematical review for Yin of the [initial C732 v2](../../claims/Yin_C_A0732_v2.md#decision-initial), unfiltered Git blob `a639bb2f2fad1c19dafa49c0a211e4a48eb81a5d`.
I worked in a separate agent context and took no part in the construction, the objection to v1 or the repair.
The candidate itself identified the earlier objection and credited the example.
I formed and reported my first findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), applicable rules and necessary inputs before reading v1 or any prior project review.
I received no development dialogue, drafts or proposer defenses.

The full v2 argument establishes the sparse projection theorem for every fixed \(\eta>0\), including the zero character, the specified affine corner and the applications to orbits of common length.
The expression is fixed over the rationals while the overgroup and marking may vary.
The deterministic path argument now correctly distinguishes the two normalizations.
No determinant class assumption is needed for these results.
The initial decision table names only the path statement, so an adoption of the full result should also select the sparse and orbit statements.
This review makes no Task completion assessment.

### Terminal mass

For any fixed \(l\), a repeated vertex forces periodic continuation and an intersection of paths forces the same terminal.
Thus choosing one path of length \(l\) per eligible terminal uses \(l+1\) distinct atoms per terminal.
For each admissible word the branch tests transported to its endpoint by the suffix permutations commute on the partition.
Conjugation preserves the coefficient norm, so finitely many Boolean operations give a bound \(C_l\) independent of the instance.
This gives both bounds in (3).

I checked [C720 (5)](../../claims/Yin_C_A0720_v1.md#fourier-coefficients) directly.
The coefficients of \(Q-uE\) along a conjugation orbit have mean zero over a period, consecutive differences at most \(2/q\) and total squared modulus over distinct labels at most \(u\).
A coefficient of magnitude \(b>0\) on a finite orbit of length \(a\) has \(b\le 2a/q\) by comparison with the orbit mean.
Consequently in either the finite or infinite case the first \(\lfloor bq/4\rfloor+1\) labels are distinct and have magnitudes at least \(b/2\), giving \(b^3q/16\le u\).
Pairing with \(Z_l\) and compressing \(E\le I\) gives
\[
  0\le \frac{\tau(QZ_l)}{u}\le\frac{1}{l+1}+4C_l(q/n^2)^{1/3}.
\]
This estimate does not require commutation with \(Q\).
Terminals reached by paths of length at least \(l\) belong to \(Z_l\) by taking suffixes.
Take the upper limit along the sequence first, then let \(l\) tend to infinity.
The overlap is \(o(u)\), also for variable lengths with the stated negligible short contribution.
For a starting set of vanishing trace and bounded coefficient norm each of its finitely many short translates contributes \(o(u)\) by the same pairing, and their union bounds all short endpoints.

Since \(\tau(Q)=u q\tau(P_0)\), the lower bound in [C706 (6)](../../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) gives \(o(\tau(Q))\) in both cases.
In the new example one can realize the two actions by \(\mathbb Z^2\) on the dual group.
The slice tests are signed subgroup averages with coefficient norm one.
Starting at second coordinate \(g\) gives trace \(1/(q+1)\) and first hitting time \(q-1\) at second coordinate one.
The undefined rule at zero is irrelevant to these paths.
Their terminals include every \((g^j,1)\) for \(0\le j<n\), so the overlap is exactly \(n/(q+1)^2=\tau(Q)\).
Here \(n^2/q\to\infty\) and the overlap divided by \(u\) is \(q/(q+1)^2\to0\).
Thus the unqualified relative conclusion fails, as required for the correction.

### Construction and unchanged coverage

I compared the full text with [C732 v1](../../claims/Yin_C_A0732_v1.md#decision-initial), blob `52e50144bc9a35f03cd8747cdb3d3e85eeda50b1`, and checked the inputs, independence and bindings of [R683 v1](Yin_R_A0683_v1.md#finding).
Its detailed verification applies to the unchanged construction, the orbit application and (3).
The Hall page correction changes no premise.
The new relative conclusion and example were checked above independently of that finding.

I verified that the [coordinate image](Yin_R_A0683_v1.md#coordinate-images-and-the-zero-character) uses the left support of the selector on the kernel projection.
Imposing one row \(w\) on a previous solution projection \(P\) subtracts the initial support of \(wP\), computable with the scalar relative inverse of \(wPw^*\).
This gives a fixed expression even when the image needs closure.
Joins use supports of sums of projections, and the difference from the identity has kernel projection one for the identity label and zero for an infinite cyclic generator.
The quotient representation on the complement of the constants gives expansion by \(\kappa^2/4\) because the squared displacement is twice the number of new points.
Transitivity gives \(|D_v|<|\Gamma|/2\) for \(v\ne0\).
Across the blocks the coefficient of \(|X|\) in the neighbor bound is \(k\epsilon/(1+\epsilon)\ge1\).
Each occurrence of a letter on row \(\gamma\) uses its own variable indexed by \(\gamma^{-1}\), so a matching monomial determines all auxiliary edges and forces the remaining \(x\) columns.
The minor is nonzero almost everywhere, whereas at zero the identity matchings allow arbitrary output.
The remaining bits and the independent involution implement the stated direct product and affine restrictions.

For the [four generators](Yin_R_A0683_v1.md#four-generators-and-the-labelled-graph), the determinant terms have opposite valuation parity when both are nonzero.
Distinct slopes prevent cancellation of the highest degree in a reduced prefix product, and the largest index in a sum is unique.
Specialization preserves a nonzero coefficient since \(4R<r\), and \(O(R16^R)=o(2^r)\) leaves a common choice for the second parameter.
The two distinct off-diagonal products exclude a diagonal result after killing the lower left entry.
Diagonal conjugation and bijective squaring give all upper transvections, and reversing the basis order gives the lower ones for either pair.
The prefix independence test on a nonzero difference vector gives the exponent \(2lr+3L_0-256(l+1)(L_0+1)\to-\infty\) for label collisions.

After [splitting](Yin_R_A0683_v1.md#splitting-and-the-two-copies), each generating pair connects its colour on the orbit.
The two graphs share an unsplit vertex since the homogeneous tests leave a nonzero first row for \(2r>l\), and one can also choose another row to pair with a nonzero column to attain a nonzero bit.
Local injectivity and unique edge lifts preserve the girth bound and label separation.
A piece on a simple circuit has two immersed readings and length below \(L_0\le R/8\), while the circuit has length greater than \(R\).
The resulting injection within each component distinguishes the split vertices.
Reading \(D_i\) at \(\gamma v\) before shifting implements \(p(w)^{-1}=g^{-1}p(v)^{-1}\).
Each colour determines its solution from one vector even for nontrivial stabilizers, and the common vertex identifies these vectors.
Only a rank two split point contributes, in a unique coordinate by triviality of its stabilizer.
The two orthogonal complements require invariance under nonidentity elements in different free factors.
Their product has infinite order, so a common invariant vector in \(\ell^2(H*H)\) vanishes.
The join therefore fills the designated coordinate even if an individual image is nonclosed.

In the [covering argument](Yin_R_A0683_v1.md#covering-and-periods) the rank one count is \((2^{2r}-1)(2^{lr}-1)/(2^r-1)\) and conditional uniformity on \(N-2\) points bounds orbit collisions.
The union bound after \(k\) independent changes decays since \(k\delta>2l\).
All dummy coordinates together cost at most the constant \(2^{2l}\), and taking every dummy value preserves the original projection.
The bounded dimensions, zero and empty cases admit fixed alternatives.
Right cosets preserve supports and traces under each embedding.
The cyclic quotient separates \(h^jA\) from the identity for \(j\ne0\).
For primitive multiplication the orbit mass is \(1-2^{-m}\) and the selected interval has zero rank error.
The example has \(nd/q\to1/16\) and adjacent degree sum divided by \(q_m\) tending to \((2^{3/8}+2^{5/8})/16<1\).
The growth conditions follow from the exponents \(3/8,5/8\), but \(q_{m+1}=2q_m+1\) excludes divisibility for large \(m\).

### Sources and dependencies

I checked the primary statements and their applicability and found no unresolved source dependency.
I accept these external results at the indicated scopes without auditing their complete proofs.
[Ershov and Jaikin-Zapirain, arXiv:0809.4095v2, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) applies to rank three over the finitely generated unital ring \(\mathbb F_2[t]\).
Elementary commutators produce powers of \(t\), and evaluation at a primitive element surjects onto the finite elementary group, so the [Kazhdan inequality](../../literature/pdf/BJ26.pdf#page=2) applies after pullback.
[Hall, Theorem 1, p. 27](../../literature/pdf/Hal35.pdf#page=2) permits repeated neighbor sets.
[R107](Yin_R_A0107_v1.md#whole-argument-finding) is a comparison with another matching.
The distinct roots of \(X^{2^r}-X\) form the needed field, and [The Stacks Project, Tag 09HY](https://stacks.math.columbia.edu/tag/09HY) gives cyclicity and field generation.
[Gruber, arXiv:1210.0178v2, Definitions 1.1–1.3](../../literature/pdf/Gru15--arxiv-v2.pdf#page=3) use the closed-path presentation and distinct labelled maps on a finite alphabet.
[Lemma 2.3 and the preceding implication](../../literature/pdf/Gru15--arxiv-v2.pdf#page=7) give \(C(7)\) and hence \(Gr(6)\), sufficient for [Lemma 4.1, pp. 25–26](../../literature/pdf/Gru15--arxiv-v2.pdf#page=25) on each component of the whole graph.
[Robinson, 6.4.1–3](../../literature/pdf/Rob96.pdf#page=203) gives the embeddings and infinite order for the alternating product.
[Jaikin-Zapirain, Proposition 3.2](../../literature/pdf/JZ19.pdf#page=14) gives the support identities in the proper regular affiliated ring.

Restoring the initial selectors with LF endings and omitting later decisions reproduced the inspected candidate hashes for [C482](Yin_R_A0424_v1.md#fixed-word-matrix-finding), [C483](Yin_R_A0425_v1.md#finding), [C516](Yin_R_A0459_v1.md#finding), [C649](Yin_R_A0600_v1.md#finding), [C698](Yin_R_A0649_v1.md#finding) and [C706](Yin_R_A0657_v1.md#finding).
Their independent coverage applies here only to the inputs specified below.
For C720 the same reconstruction did not reproduce the hash in [R671](Yin_R_A0671_v1.md#finding).
I checked the current Fourier argument directly and compared the estimate with that finding, without assuming byte identity or using any later conclusions of C720.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse sets](../../claims/Yin_C_A0732_v2.md#arbitrary-sparse-subsets) | All dimensions and fixed positive savings, with varying labels and overgroups. |
| [Finding](#finding) | [Zero](../../claims/Yin_C_A0732_v2.md#extracting-a-binary-address-by-a-fixed-expression) | Equations (1)–(2), affine corner and fixed expression. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_A0732_v2.md#a-restriction-on-deterministic-paths-from-the-selected-address) | Full statement and proof of (3), both normalizations, variable lengths and counterexample. |
| [Finding](#finding) | [Generators](../../claims/Yin_C_A0732_v2.md#four-generators-of-a-finite-linear-group) | All prefix sums, simultaneous specialization and generation by each pair. |
| [Finding](#finding) | [Colouring](../../claims/Yin_C_A0732_v2.md#a-colouring-by-a-fixed-number-of-binary-coordinates) | Path independence, girth, labels (4) and union bound. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_A0732_v2.md#separating-two-values-at-one-vertex) | Splitting, graphical conditions, component injections and the closures of the coordinate images in (5). |
| [Finding](#finding) | [Cover](../../claims/Yin_C_A0732_v2.md#covering-an-arbitrary-sparse-set) | Rank and collision bounds, all dimensions, padding and amalgamation. |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_A0732_v2.md#application-to-the-period-of-a-multiplicative-generator) | Selection, mixed traces, primitive orbit example and missing divisibility. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Relative inverses and coordinate supports. |
| [Finding](#finding) | [Ershov and Jaikin-Zapirain](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 over the polynomial ring. |
| [Finding](#finding) | [C483](../../claims/Yin_C_A0483_v1.md#the-finite-quotient-test) | Elementary commutators and property (T). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit) | Finite fields and generators. |
| [Finding](#finding) | [Hall](../../literature/pdf/Hal35.pdf#page=2) | Theorem 1 applied to all columns. |
| [Finding](#finding) | [C720](../../claims/Yin_C_A0720_v1.md#statement) | Periodic orthogonal orbit and interval parameters. |
| [Finding](#finding) | [Fourier bound](../../claims/Yin_C_A0720_v1.md#fourier-coefficients) | Direct verification of (5). |
| [Finding](#finding) | [Gruber](../../literature/pdf/Gru15--arxiv-v2.pdf#page=3) | Definitions 1.1–1.3 and Lemmas 2.3 and 4.1 on the whole split graph. |
| [Finding](#finding) | [C649](../../claims/Yin_C_A0649_v1.md#a-calibration-and-the-remaining-question) | Amalgam used in the calibration, with the embedding justified in the section linked in the next row. |
| [Finding](#finding) | [Normal form](../../claims/Yin_C_A0649_v1.md#the-two-amalgamations-and-one-integral-matrix) | Injections and preservation of the group trace. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#intervals-in-group-extensions) | Period and mass of primitive multiplication. |
| [Finding](#finding) | [C706](../../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) | Equations (6)–(7) including the positive lower bound on orbit mass. |
| [Finding](#finding) | [Degree conditions](../../claims/Yin_C_A0706_v1.md#statement) | Growth, inequalities and divisibility in (1). |
