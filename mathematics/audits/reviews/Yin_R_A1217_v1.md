---
author: Yin
---
# Independent review of the supremal distance between two unitary orbits

## Finding

At 2026-12-22T09:42 UTC I found that the [argument of C1266 v1](../../claims/Yin_C_A1266_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A1266_v1.md#statement) in both settings.
I inspected Git blob `f3feed19ba802d5f19fef071568348714f7d2e4c` for Yin as an isolated agent with no role in developing the proof.
I formed my initial findings from the statement, argument and necessary inputs before reading the assessment rows and prior reviews of the inputs.
The minimum over traces is attained in general.
Attainment of the orbit supremum is asserted for matrices.
I make no Task completion judgment.

### Positive inputs and the absence of traces

Taking a phase and then the selfadjoint part of a contraction preserves the desired absolute value as a real evaluation.
The spectral averages approximate a positive contraction within \(1/n\) in norm, so projection tests suffice even without normality in this step.
For normal positive inputs the pairs \((p,upu^*)\) exhaust the projection pairs of C1265 (1), and the source cost is always finite.
This gives \(2D(\rho,\beta)-\rho(1)+\beta(1)\), with \(0\le D(\rho,\beta)\le\rho(1)\).
The optimal intervening trace is bounded by \(\beta+\eta\) and its linear extension is a normal positive tracial functional.
Adding the two projection bounds cancels its mass and leaves precisely the displayed value.
Conjugation invariance supplies the opposite bound for every allowed trace.

In the absence of nonzero positive normal traces, zero is the only positive candidate.
For the positive envelopes \(\varphi,\psi\) this gives \(D(\varphi,\psi)=\varphi(1)\), including when either envelope vanishes.
The projection test makes \(\varphi(1-p)\) and \(\psi^u(p)\) simultaneously smaller than any prescribed \(\epsilon>0\).
Cauchy–Schwarz bounds the two norm errors by \(2\sqrt{\varphi(1)\epsilon}\) and \(2\sqrt{\psi(1)\epsilon}\).
The direct sum of corner contractions with independent phases tests the sum of the compressed norms, so the limiting lower bound reaches the triangle bound for complex inputs too.

### Selfadjoint inputs and attainment

For a faithful normal tracial state, C1256 (2) has \(0\le g_n(d)\le n1\).
The difference between a positive functional and its approximation is positive with mass tending to zero.
Taking real parts of the coefficients in the state decomposition suffices for selfadjoint inputs.
One common multiple of the trace dominates both approximants' negative contributions.
Subtracting the same shift from the minimizing trace preserves both distances, and the two variational values change by at most the sum of the approximation errors.

For a nonzero normal positive trace the join of its vector supports is invariant under every unitary, hence central.
A positive element of zero mass kills every representing vector and thus its entire commutant orbit as in C1264.
This gives faithfulness on the support, excluding any such trace on the residual summand by maximality.
Normality gives summability of the restricted masses, and a finite linear combination of normal states gives summability of the restricted norms.
Independent finite choices of contractions and unitaries recover the norm and orbit sums respectively.
Using zero outside a finite family costs at most the corresponding tail of the two norm sums, even for an uncountable decomposition.

The bounded minimizing sequence admits a pointwise ultralimit in the full dual, preserving selfadjointness and the trace identities.
Two independent contractions with phases test the sum of distances in this limit, giving the required lower semicontinuity.
Separate ultraweak continuity extends the trace identity in each variable.
The inverse of the normal quotient on its complementary central summand is a normal star homomorphism, and restriction along it fixes both original normal functionals after extension.
Contractivity therefore gives a normal minimizer without any assumption that the ultralimit itself is normal.

### Passage to the bidual and consequences

Isometric normal extension and restriction preserve adjoints, positivity and traciality in both directions.
Thus they identify the candidate sets even when zero is the only positive trace.
For the opposite side of (1), real separation of selfadjoint balls uses the same norm of the testing selfadjoint functional before and after extension.
Finite vector tuples give strong approximation by convexity, and the uniform radius \(\pi\) controls the exponential series for both signs of the logarithm.
Conjugations therefore converge strongly on each fixed test element with a uniform norm bound.
Normal evaluations converge, and for each approximating unitary the norm on the bidual equals the norm on the original algebra by uniqueness of normal extension.
This suffices pointwise before taking the supremum.

The test \(yu^*\) ranges over the unit ball with \(y\) and gives \(\rho^u(y)-\rho(y)\).
The upper bound follows by subtracting a trace in both terms of the commutator, so the single-orbit case gives (3).
For matrices the trace norm test by the polar partial isometry applies also to singular densities.
Opposite ordering forces pairwise intersection of the closed intervals and hence a common scalar, giving simultaneous equality in every scalar triangle inequality.
Matching the eigenbases realizes the sum, including ties.
For the pure state in dimension three the distance to the normalized trace is \(4/3\), whereas orthogonal pure states are distance \(2\) apart.
For the complex pair in dimension two, the Hilbert–Schmidt norm squared is \(4\) by cancellation of the commutator trace.
The trace norm thus has maximum \(\sqrt{8}\) at the identity, whereas the two distances to a common scalar have minimum sum \(4\) even for complex scalars.

### Inputs and attribution

I found no unresolved source issue in the inspected uses.
I checked the applicable arguments of C1265, C1256 and C1264 and the corresponding findings [R1216](Yin_R_A1216_v1.md#finding), [R1207](Yin_R_A1207_v1.md#finding) and [R1215](Yin_R_A1215_v1.md#finding).
For each claim, restoring the initial selector and omitting the later decision reproduces the reviewed blob hash.
I relied on that unchanged coverage for the underlying results.

I checked Blackadar's author revision of 8 February 2017 at statement and applicability level without a new audit of the foundational proofs.
III.2.1.3–4 covers both multiplication actions, normal state decompositions and continuity on bounded balls.
The two local filenames used by the claim and Bla06 U002 have identical bytes.
[III.5.2.5–9](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=346), [III.5.2.14–15](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=348) and [III.1.1.13](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=246) support the universal identification, normal quotient and central summand in that unit.
The bounded Borel calculus in III.5.2.13 suffices for the principal argument function on the circle.
The selfadjoint approximation proved locally is also covered by [Kaplansky density, I.9.1.3](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=58), in the nondegenerate universal representation.

I checked the two comparisons as attributions only, without using or auditing their proofs.
Markham, Miszczak, Puchała and Życzkowski use half the trace norm in [(1.2)](../../literature/pdf/MMPZ08.pdf#page=1), so doubling the maximum in [Theorem 4, (4.20)–(4.22)](../../literature/pdf/MMPZ08.pdf#page=5) gives the matrix state case.
The [publisher's abstract for Ber, Huang and Sukochev](https://www.sciencedirect.com/science/article/abs/pii/S002212362300229X) states the factor two for a selfadjoint integrable density and distance to the center of the locally measurable operators under a faithful normal semifinite trace.
The same preview's Theorem 1.1 includes an integrable selfadjoint central minimizer.
Its Theorem 3.1 gives twice the functional norm for a single arbitrary normal functional on a properly infinite algebra, with the opposite commutator sign.
Neither comparison supplies the general two-input formula.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1266_v1.md#statement) | Both settings, tracial minimum, positive comparison, complex inputs in the absence of nonzero positive traces, commutator, matrices and failure for general complex inputs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1266_v1.md#argument) | Whole proof, including simultaneous compression, central decomposition, normal projection, unitary approximation and all matrix tests. |
| [Finding](#finding) | [C1265](../../claims/Yin_C_A1265_v1.md#decision-reviewed-trace-comparison) | Unitarily equivalent projections and attained correction minimum for normal positive bounded inputs. |
| [Finding](#finding) | [C1256](../../claims/Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Increasing truncations dominated by multiples of the faithful normal tracial state. |
| [Finding](#finding) | [C1264](../../claims/Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Vector supports, their join and faithfulness on the support for bounded normal positive traces. |
| [Finding](#finding) | [Bla06 U002](../literature/Bla06/Yin_U002.md#bla06-u002) | Universal representation, isometric normal extension, multiplication and the normal central summand. |
| [Finding](#finding) | [Blackadar III.2.1.3–4](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=270) | Normal state decomposition, stability under multiplication and bounded strong continuity, printed p. 262. |
| [Finding](#finding) | [Blackadar III.5.2.13–15](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=348) | Bounded Borel calculus and normal quotient. |
| [Finding](#finding) | [Blackadar I.9.1.3](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=58) | Attribution for the selfadjoint ball approximation. |
| [Finding](#finding) | [MMPZ08](../literature/MMPZ08/readme.md#unaudited-discovery-overview) | Comparison only, trace distance normalization and maximal distance for two matrix states. |
| [Finding](#finding) | [BHS23](../literature/BHS23/readme.md#unaudited-discovery-overview) | Comparison only, publisher's abstract and single-input Theorems 1.1 and 3.1 in the preview. |
