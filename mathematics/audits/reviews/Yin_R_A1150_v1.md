---
author: Yin
---
# Independent review of ranks, laws, logarithms and states at an atom

## Finding

At 2026-12-22T01:56 UTC I found that the [argument of C1199 v1](../../claims/Yin_C_A1199_v1.md#argument) establishes its [entire statement](../../claims/Yin_C_A1199_v1.md#statement) for both pairs of algebras.
I inspected Git blob `34a0ed1358de3f7e007503419a4fee7f5db1b2b0` and used C1198 v1 at blob `97fdfba521efb83136a657109c9a2106c456cde2`.
I reviewed the mathematics for Yin in an isolated agent context and took no part in development or repair.
I received the fixed inputs, applicable rules, scope and human objective without proposer dialogue or prior verdicts.
I formed my initial findings from the mathematics before consulting assessments or prior reviews.
This finding concerns the Claim alone.

### Extension of a rank

The infinite support in C1198 determines the rational part uniquely even after finitely many exceptions.
Partial fractions then give precisely the generators stated in C1199, including the bounded relative inverses at isolated points.
The scalar coefficient field satisfies the hypotheses of C1016, with trivial central cuts and the unique normalized rank on complex matrices by elimination.
For a nonzero polynomial matrix a minor witnessing its field rank vanishes at only finitely many points.
Thus the diffuse circle evaluation gives field rank, and the zero matrix has both ranks zero.
Clearing denominators preserves matrix rank and exactly the local factors off \(S\) are lost on localization.
For \(d_k=1-r((x-a)^k)\), the quotient with label \(j\) contributes \(\min(k,j)/j\) per unit weight.
Thus \(2d_1-d_2=w_{a,1}\) and \(d_2-d_1=\sum_{j>1}w_{a,j}/j\).

Multiplying the padded matrix on both sides by the indicated involutory block matrices splits its rank into the two corners.
A corner of weight zero gives rank zero on every matrix by the product bound, and any positive corner can be normalized.
Evaluation on \(p_a\) therefore uses only the length-one weight.
For \(a\in J\) the complementary corner sees a unit, so all of that weight is forced and no higher length survives.
Elsewhere evaluation of the rational part modulo a power of \(t-a\) is multiplicative, and actual evaluation at an atom is another homomorphism.
The independent transfers in (1) use at most the available total weight.
All sums converge since each matrix rank is bounded by the smaller dimension.

For the finite set \(E\) in the uniqueness argument, the inverse of \(qd\) in its corner uses only allowed poles and zero values on the removed points.
Thus \(qM\) and \(qH\) have equal rank, and subtracting the contributions of \(H\) on the removed corners gives the displayed formula.
It involves only finitely many continuous coordinates, while restriction and evaluation on each projection give the converse continuity.
The equalities defining the image each set a nonnegative affine difference to zero.
This proves closedness and the face property, including the vacuous case \(J=\varnothing\).

### Laws and their topology

The four algebras are unital complex star algebras, so C1078 allows affiliated images with no moment requirement.
The inverse criterion tests the kernel of \(x-a\) separately at each forbidden atom, without requiring any common set on which all denominators are nonzero.
The projection relation puts \(p_a\) in the spectral space at \(a\), and the relative inverse equations force equality there for \(a\in J\).
Off that projection the rational value is forced whenever the rational part is regular.
Splitting the scalar mass realizes every allowed choice in (2), and finite expressions see only these data.

By C1077 the moments of the bounded transform of the selfadjoint generator converge.
Its scalar coordinate \(t/\sqrt{1+t^2}\) identifies the real line with \((-1,1)\).
Polynomial approximation on the closed interval gives weak convergence there, and continuous cutoffs at the two endpoints recover weak convergence on the real line since the limit has no endpoint mass.
The empty-background observation of a projection is its trace in the normalization of C1078.
Conversely the rational matrix observation is bounded by twice the output size.
At each regular corrected point one adds \(s_a\) times the difference of the two evaluations.
Removing the forced masses at the finitely many actual poles in \(J\) leaves weakly convergent positive measures whose limit gives every remaining discontinuity mass zero.
Continuous cutoffs thus suffice for nets as well as sequences.

### Logarithmic tests and realization

The integrability of \(\log(1+|z|^2)\) is equivalent to that of \(\log^+|z|\), as required by item 3 of C1186 v2.
Each necessary test is the generator potential times \(\log 2\).
The matrix trace logarithm at a scalar point is bounded by the input width times the logarithm of one plus the sum of squared entry moduli.
Finite sums and products of generators then give (5), with all exceptional values absorbed by a constant.
For the unnormalized trace logarithm at scale \(u\), the derivative integrand per spectral value is bounded by \(2/u\) in a neighborhood of \(u>0\).
The secant bounds squeeze the derivatives at the limit, and twice the derivative at one gives precisely C1078 (2) with empty background.
Conversely the preceding pole argument applies to bounded truncations, including the zero value of a relative inverse at its pole.
Subtracting truncated from full integrals controls the excess of each summand in (5), hence of the whole logarithm by the finite sum inequality.
This works separately for each matrix.

For density the probability of any exceptional event beyond index \(m\) is at most \(\sum_{i>m}2^{-i}\).
Thus the weighted sum is finite almost everywhere and each new test is bounded on its sublevel sets by the level divided by its own positive coefficient.
The removed mass tends to zero and the fixed diffuse replacement integrates every individual logarithmic singularity.
Each old test converges by domination on the retained sets.
For properness the interval at index \(j\) contributes at least \(2^{-j}(2^{j+1}-\log 4)\) at the chosen pole, while the tail stays separated from each other fixed pole.
Nonnegativity gives the face assertion.

All positive powers of \(x-a\) have the same kernel at a tracial point, so only simple weights occur.
The diffuse replacement supplies any missing generic mass without creating atoms, and the prescribed splitting preserves the rank by the uniqueness formula.
On the perfect compact closure in the scatteredness argument, the nested sets construction avoids every point of the countable set \(F\).
At the resulting required pole a single term exceeds \(2n\) for each \(n\).
Conversely the weights of C1198 satisfy even the inverse square tests, which dominate the pole logarithms.
Compactness gives the test at infinity, and the diffuse replacement handles the empty set.
In the bounded pair the distance to the remaining support at each required pole is positive.

### Marked states and the example

Both bounded parts are inverse-closed in the ambient von Neumann algebra, since an ambient inverse is the same affiliated inverse and is bounded.
C1194 gives contractivity and the affine homeomorphism with bilateral valuations.
The norm closure for \(B_D\) is \(C(K)\).
For \(B_R\) the spectral split applies in the bounded representation, and at a nonisolated atom the rational value is bounded by the norm by approaching through support points away from the finite corrections.
This gives all states, with continuity by the same finite corrections on \(K\).
For the full pair C1198 gives exactly the inverse power conditions, even when \(F\) is empty.

In the example zero is isolated in \(K\), so its indicator is continuous there.
The length-two block gives ranks \(1/2\) and zero at the first two powers.
The diffuse laws concentrating at zero are permitted on the smaller algebra and have zero projection trace after extension, while the limiting point law forces trace one.
The interval construction at zero gives the asserted failure for logarithms.

### Evidence and source scope

I checked the applicable input evidence in [R1149](Yin_R_A1149_v1.md#finding), [R974](Yin_R_A0974_v1.md#finding), [R1035](Yin_R_A1035_v1.md#finding), [R1034](Yin_R_A1034_v1.md#finding), [R1137 v2](Yin_R_A1137_v2.md#finding) with its [unchanged recognition argument](Yin_R_A1137_v1.md#finding), and [R1145](Yin_R_A1145_v1.md#finding).
Restoring the initial selector and omitting the later assessment in memory reproduced the reviewed blobs of C1198, C1078, C1077, C1186 v2 and C1194.
For C1016 I checked the scalar specialization against the dated statement and the weight and realization checks in R974.
The [Dedekind domain classification in JL20, Theorem 3.5](../literature/JL20/readme.md#dedekind-domains) also covers the polynomial case.
I reused the [spectral and affiliated calculus in the undated AP18 draft](../literature/AP18/readme.md#central-spectral-variables) and the [polynomial density and category checks of R1149](Yin_R_A1149_v1.md#the-spectral-corner-and-evidence) for the compact real sets here.
I checked [BHV08, draft of 23 February 2007, Appendix A.3, p. 316](../../literature/pdf/BHV08--draft-2007.pdf#page=322) for the representation of a normalized positive functional on the compact space \(K\).
I checked [Tao11, preliminary edition, Theorem 1.4.49](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) for the scalar difference quotients at a fixed positive scale and the retained portions of each integrable test.
I accept these sources at statement and applicability depth without a new audit of the original proofs.
I found no unresolved source or applicability issue.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1199_v1.md#statement) | Both pairs, all four observations, extensions, topologies, realizability and the isolated atom example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1199_v1.md#argument) | Whole proof including (1)–(5), density and properness, scattered sets, marked states and all comparisons. |
| [Finding](#finding) | [C1198](../../claims/Yin_C_A1198_v1.md#statement) | Rational and bounded parts, marked state tests and the construction of weights on a scattered set. |
| [Finding](#finding) | [C1198 argument](../../claims/Yin_C_A1198_v1.md#argument) | Algebra descriptions, spectral domains, nested sets and the inverse power bounds used here. |
| [Finding](#finding) | [C1016](../../claims/Yin_C_A1016_v1.md#decision-reviewed-weighted-realization) | Polynomial case over the complex field, normalized local weights and field rank. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Affiliated tracial recognition, factor two in (2) and the topology from empty backgrounds. |
| [Finding](#finding) | [C1077](../../claims/Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Convergence of bounded transforms on restriction to the selfadjoint generator. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Item 3 for zero-scale continuity and generated affiliated representations with finite positive logarithms. |
| [Finding](#finding) | [C1194](../../claims/Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | Contractivity, extension to the norm closure and correspondence with quadratic bilateral valuations. |
