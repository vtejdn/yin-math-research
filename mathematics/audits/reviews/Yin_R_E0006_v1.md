---
author: Yin
---

# Independent review of the obstruction to multiscale estimates in regular group rings

## Finding

At 2026-12-29T11:39 UTC I found that the [argument of E6](../../claims/Yin_C_E0006_v1.md#argument) establishes its [entire statement](../../claims/Yin_C_E0006_v1.md#statement) and that this result meets [criterion 2(b) of the Task](../../tasks/Yin_T_E0002_v1.md#completion-criteria).
For each fixed integer \(Q\ge2\) and real \(B>1\), one integral template gives divergent regular rows passing all valid upper estimates in parts 1 and 2 simultaneously.
For each allowed joint condition in part 3, every stage with \(p,N\) sufficiently large passes that condition as well.
The divergent groups have torsion, and the finiteness problem on torsion-free groups remains open.

I reviewed the proof and the complete chain for the Task as an isolated agent for Yin, outside proof development.
The initial inputs were the contract at Git blob `236b9210a115943a59888cf208713de14946b2c9`, E6 at `8031a0f8620a13ae94fd6b298c303b76c8261cab` and their mathematical dependencies.
I formed my findings without development discussion, author defenses or prior verdicts on either target.
I then checked earlier independent findings against their bindings for the antecedents only.
The A-series inputs below are at commit `8488cd0f20f2fec4945591f9da5037aa48881706`.

### The common template and the spectral laws

I checked E3 from the fixed matrix of [C2179](Yin_R_A2144_v1.md#finding) and the signed wreath element of [C2170 v2](Yin_R_A2136_v1.md#c2170-v2-finding).
In C2179 the event with \(N\) joining edges between two zero boundary weights costs exactly \(\xi=p^{-N-2}\).
The endpoint masses \(1/p\) come from two elements of order \(p\), whereas the limiting law of the edge weight has neither endpoint atom.
The lower estimate retains the input spectral mass on this event and the upper estimate charges the exceptional restriction at just the final vertex.
Thus the allowance \(\xi\) in the upper bound is uniform and the lower threshold may depend on \(p\) alone.

Injectivity permits inclusion of the zero endpoint in the counts.
For the contraction \(A\) in E3, first choose \(v\) small and then \(N_0\) large using \(\xi\le2^{-N-2}\), giving \(F_A(v)\le1/2\) in summed trace.
The [dyadic unitary](Yin_R_A1653_v1.md#finding) and [one-column comparison](Yin_R_A1659_v1.md#finding) give a lower Gram bound \(a=v(\sqrt{1+1/(2n)}-1)^2\) and upper bound \(2\).
The two free projections have total normalized trace at least \(1+1/(2n)\), as needed for [C1342 (6)](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections).
The excess \(n-1\) in the normalized square block lies at one, so E3 (7) holds through each cutoff \(0\le u<1\).
Left multiplication by the adjoint of the unitary gives the constant column and rational coefficients required by E2.

Against the resolvent density the two cutoffs \(au,2u\) shift \(s\) by \(-\log a,-\log2\), with discarded lower contribution at most \(n/(1+e^s)\).
The wreath block occurs once in summed trace.
At zero drift [C1849 (1)](Yin_R_A1812_v1.md#finding) gives \(\pi^2/24\) for the singular threshold, so squaring gives \(\pi^2/6\) in C2170 v2 (4).
Restricting the logistic average to \(|2t-s|\le\sqrt s\) up to exponentially small tails preserves the stated error.
The bounded shifts between \(YY^*/9\) and \(YY^*/(1+YY^*)\) change the leading term by \(O(s^{-3})\).
The other nontrivial block costs \(O(e^{-s/64}+\xi)\) by splitting at \(|B|=h e^{-s/4}\).
It contributes at least \(c_p\xi s^{-1+\gamma}\) for all sufficiently large \(s\) at that prime, by retaining half the mass below \(h\sqrt a\,e^{-s/2}\).
This gives the signed asymptotic at the torsion-free limit and the stated one-sided errors throughout the family.
An exact \(s^{-2}\) asymptotic at a divergent stage would force integrability.

### The structural conditions and the change of group

In E5 the [six-generator presentation](Yin_R_A1315_v1.md#finding) supplies both free lists by lifting a free pair from a quotient.
Projection onto the first copy is injective on the edge group.
It determines at most one candidate for each membership test, so every step of a fixed limiting reduction stabilizes.
Amalgam normal form embeds the vertices, and cyclic reduction leaves torsion conjugate into the original group.
Reading both lists of relators by prefixes rules out a partial injection of the indicated ball into any member of \(\mathcal X\).
The fixed rotation preserves the scalar corner and puts each generator into a padding entry.
A nonzero solution coefficient at \(g\) supplies both \(g\) and \(w_i g\) in the enlarged support for each generator \(w_i\).
The solution is nonzero at every finite scale since \(E\ne0\) and the inverse factors are invertible.

The input row has finite support with common complexity bounds.
Regular trace gives exact orthogonality also on tensor powers, and the left operators commute with every right basis translation.
Inverting labels converts the displayed graph kernel to left convolution.
The inverse columns themselves can have infinite support.
The kernel projection formula and equality of the support traces of the square \(T\) give \(0\le D\le1\) and zero kernel.
Direct integration gives \(\int_0^\infty\psi=\tau(\log(1+D)-\log D)\) in extended values.
Differentiation gives \(\tau U_s^2=\psi+\psi'\), so the bad scales cost at most \(2\psi(0)\).
The additional exclusions in E4 (3) cost a bounded initial interval and at most \(\int_0^\infty 32e^{-s}\,ds\).
Divergence therefore persists on the required scales.

Real coefficients justify the diagonal tensor compression in C2167 v2.
At good scales with \(\psi\le1/8\) the identity mass is at most \(1/4\).
By E2 (3) the norm is at most \(1/4+10^{-4}<1/3\), giving conductance at least \(2/3\) for every finite nonempty set and hence the full bound (2) there.
The product transition estimate follows by multiplying operator norms.
Multiplication gives \(E^*z_s=(1-D)U_s\) and \(R_s^*R_s=D(1-D)U_s^2\).
The first identity and \(\|E\|^2\le K\) give the diagonal lower bound for the tensor lists.
The second multiplier is \(A_d^{\mathsf T}\) because that slot is conjugated.
The resulting norm sums to the residual square norm on the diagonal, and Cauchy–Schwarz with \(\tau DU_s^2=-e^{-s}\psi'(s)\) gives E6 (2) off it.
The algebraic identities hold for every \(c>0\).
For the unweighted box the two decreasing functions in E6 have nonnegative covariance, giving the stated cap since \(\tau(1-D)>0\).
Summing the smaller cap over pairs costs \(O(\sum_k k2^{-k})\) under the indicated level hypothesis, with no bound on level widths.

### Why the upper estimates hold exactly

E2 uses a common power of four for the Walsh matrices after the scalar conjugation.
The disjoint words give small off-site atoms, small convolution norm and the deletion bound even for a Borel field.
The identity coefficient in the solution calculation uses \(B_0^{-*}\) with the same squared norm as \(A_0^{-*}\).
The rotation in E5 averages translated probabilities in disjoint coordinate blocks.
Trivial intersection with the old group keeps the solution identity mass zero, and each translated deletion set removes at most the prescribed number of old sites.
Thus E2 applies on the whole group, including products with distinct distinguished sites.
The two-factor Cauchy–Schwarz bound and the additional supremum factors allow unbounded finite arity.

The rectangle estimate supplies the bridge hypothesis of E1 v2, including very unequal sizes by the deletion estimate.
Each atom gives a permutation, so tolerance at most \(\epsilon_Q\) supplies the remaining hypothesis.
Contraction of permutation edges preserves a cycle whenever a remainder survives in a component without bridges.
Omitting one such edge supplies the small factor in the upper tree count, while increments on the minimizing tree supply the lower count.
The one-vertex and singleton-window cases use the entry bound directly.
Reflection and the partial-sum comparison allow arbitrarily many bridges, and increasing ordered approximations preserve both sides.
For every \(0<m<1\), squaring the geometric list in E6 gives ratio \((1-m)/(1+m)\) and mass \(m\) at zero after normalization.
The identity realizes \(m=1\).
Two identical scalar slots per occurrence are permitted since part 1 fixes only the edge cap.
All these choices coexist on the same cyclic row, also after the enlargement with windows in the cyclic subgroup.
Thus every test tuple belongs to the downward hull, itself an allowed acceptance set.

In part 2 the types and filters must persist.
The strict conditions in E4 give \(m<1/32\) and the Fourier lower bound \(m/(8\pi)^2\) through \(1/(32m)\) for the quantile construction.
For a solution slot the stronger atom estimate follows by choosing the number of initial letters after the common input bounds are fixed.
The two largest slot parameters on an edge give the normalized row and column bound \(\sqrt B/\max_i m_i\).
The resulting tree counts work independently of the ratios between different edges, and each allowed probability bridge contributes mass one in the pinned comparison.
The rational positive polynomial approximations give weak convergence and square norm convergence of each normalized Fourier list.
The comparison rotations tending to the identity cost \(o(1)\) in edge \(\ell^1\) by telescoping with a second square-summable slot.
A tree containing a specified nonloop error edge controls the pinned sum, and a loop needs only its supremum.
Hence every fixed finite tuple is eventually admissible and has a joint limit above the required sums at the correct law.
The strict conditions concern the law, so taking coordinatewise minima in an approximating sequence preserves admissibility.
This proves downward closure of the relative closure and its minimality.
The comparison rows need no common complexity bound.

The pinned three-cycle confirms genuine discrimination using spatial information.
If the return exceeded \((1-10^{-8})m\), averaging over the middle factor would give \(\nu(J)>0.99\).
Two translates from \(J\) would then overlap on more than \(0.98/m\) sites, giving \(|S|>0.99/m\) and \(|S^2|\le |A|/0.94<3|S|/2\) by summing overlaps.
The finite symmetric set \(S\) has more than one element, so the intersection argument of C1646 would give a nontrivial finite subgroup.
The cyclic row has limiting uniform mass on the subgroup at all three scales, with admissibility since \(1/p<1/128\), \(e^s\to\infty\) and \(-\psi'\to0\).
Its return tends to \(1/p\), as does its largest cap, violating (3) eventually.
Applying E2 before E5 preserves the scalar law and forces the upper comparison on the second row.
The tests use three edges in part 1 and six slots in part 2, exactly within the stated ranges.

### Stable observations and the Task conclusion

Marked agreement through radius \(4r\) fixes both Gram matrices, rational independence and the frame equalities for all data supported at radius \(r\).
It therefore fixes every prime-power loss there without interchanging an infimum over frames with a limit.
In the cyclic trace count, a period dividing \(qj\) but not \(j\) supplies \(q^{1+v_q(j)}\) itself.
Otherwise absence of order \(q\) preserves the return test and successive \(q\)-th powers give the missing divisibility, including at two.
The designated word still violates the test at \(p\).

Common polynomial approximation gives compact-scale convergence under one matching of the balls.
For \(X_s=H U_s\) the measure \(A\mapsto\tau(H^*H\mathbf1_A(D))\) is positive without commutativity.
Thus \(\|X_s\|_2\) decreases and \(e^s\|X_s\|_2\) increases.
The limit law has \(\tau D^{-1}=\infty\), giving unbounded growth of the latter quantity for all three fields by the residual and solution estimates.
The two monotonicities transfer the compact bounds to the tails.
Splitting the cap at a small fixed spectral cutoff gives uniform smallness in supremum norm at full normalization and hence in each \(\ell^u\) above two.
Hölder gives the product exponents of E3, and omitting the edge carrying a large scale in the pinned tree gives uniform convergence for its graphs.
The mixed identity at \(s,s+1\) gives \(\tau U_s^2\sim\psi(s)\) at the limit.
At \(s,2s\) the normalized correlation therefore tends to \(1/2\), whereas divergence requires \(\limsup\psi(2s)/\psi(s)\ge1/2\) by dyadic summation.
The same identity gives correlation upper limit at least \(1/\sqrt2\) there, ruling out both claimed endpoints under any common bijection.

I checked the remaining comparisons against [C1114](Yin_R_A1068_v1.md#finding), [C1220](Yin_R_A1172_v1.md#finding), [C1223](Yin_R_A1175_v1.md#finding) and [C1222](Yin_R_A1173_v1.md#finding).
For \([x\ \ 1]\) the transform \(t/(1+t)\) retains at least half the low mass in the resolvent, and the one-row input bounds suffice for both upper comparisons.
For the wreath elements the inequalities \(2W\le-\log D\le2W+\log2\) give the fixed-depth coefficient \(\pi^2/(6(d-1)!)\) by comparison at \(s\pm\sqrt s\).
Integration below and above \(-\log D\) compares the weighted integral to the \(1+a\) moment up to uniform multiplicative and additive constants, preserving the exponential rate for \(0<a<1\).
For the sparse pencils the inverse compression inequality has the required direction because the coordinate supremum is restricted.
Integrating yields \(\sum_j\tau\log H_{jj}\ge\mathrm t\log H=-2\mathcal P(B_0)\), with a summed trace and finite integrals for each invertible pencil.
Neither size nor inverse norm is held fixed in this last comparison.

The comparisons with C1894, C2208, C2209, C1330, C2277 and C2280 concern the lattice, trace and input support.
Here the entire regular basis is available at every order with finite input support.
Beyond the marked and walk agreement of C2274, these same divergent rows pass both upper classes exactly and preserve the conductance, polarization and signed tail comparison together.
This is the strict advance required for the negative alternative.
The positive budget in criterion 1 would have to fail on the listed countermodels.
Criterion 2(b) requires models surviving the stated tests and still diverging.
The conclusion follows even for adaptive deductions from the accepted data, since a single sufficiently late divergent stage satisfies every premise of each such deduction.
An arbitrary infinite conjunction of stable tests lacking a common neighborhood, an additional global torsion-free premise or a discontinuous restriction beyond the specified class is outside this conclusion.
No deduction of a positive budget, a torsion-free counterexample under 2(a), or determinant nonnegativity under extra hypotheses is needed for 2(b).

### Prior evidence and source limits

I rechecked the E-series proofs and their interfaces against [R1 v2](Yin_R_E0001_v2.md#finding), [R2](Yin_R_E0002_v1.md#finding), [R3](Yin_R_E0003_v1.md#finding), [R4](Yin_R_E0004_v1.md#finding) and [R5](Yin_R_E0005_v1.md#finding).
Restoring only the initial selectors and omitting the later decisions reproduced the proposal blob IDs in those reviews and in the four calibration reviews cited above.
I used the linked A-series findings at their statement and argument bindings for the specified inputs, without repeating all earlier proofs.
For amalgam normal form I used the recorded inspection of DW13, arXiv:1307.8297v3, pp. 22–25.
The [Freiman attribution](../literature/Fre12/readme.md#unaudited-discovery-overview) and the [regular variation references](../literature/Kev19/readme.md#yin) concern estimates proved locally.
I found no unresolved mathematical or source dependency at these uses.
I did not re-audit the original external proofs or assess historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Task contract](../../tasks/Yin_T_E0002_v1.md#contract) | Complete contract, alternative criteria, structural conditions, countermodels, calibrations and conclusion under 2(b). |
| [Finding](#finding) | [E6 statement](../../claims/Yin_C_E0006_v1.md#statement) | All definitions, reference classes, quantifiers, simultaneous assertions and limits of the obstruction. |
| [Finding](#finding) | [E6 argument](../../claims/Yin_C_E0006_v1.md#argument) | Whole proof, exact upper classes, stable tests, spatial discrimination, compatibility, endpoints and downstream deduction. |
| [Finding](#finding) | [E1 v2](../../claims/Yin_C_E0001_v2.md#decision-reviewed-graph-comparison) | Scalar comparisons, bridge attachments, cyclic components, ordered weights and increasing limits. |
| [Finding](#finding) | [E2](../../claims/Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Integral rows, all Borel fields, normalized products, deletion, regular norm and rectangles. |
| [Finding](#finding) | [E3](../../claims/Yin_C_E0003_v1.md#decision-reviewed-wreath-limit) | Common template, torsion, trace tests, both spectral estimates, uniform convergence and both endpoints. |
| [Finding](#finding) | [E4](../../claims/Yin_C_E0004_v1.md#decision-reviewed-fixed-filters) | Filter conditions, scales, quantile estimates, graph counts, approximating rows and closed comparison. |
| [Finding](#finding) | [E5](../../claims/Yin_C_E0005_v1.md#decision-reviewed-marked-extension) | Marked amalgam, relations, both generation requirements and transport of estimates and comparison limits. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) | Target class, fixed presentation, torsion-freeness and quotient containing a free pair. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal form and vertex embeddings at the cited source scope. |
| [Finding](#finding) | [C2167 v2](../../claims/Yin_C_A2167_v2.md#decision-reviewed-resolvent-conductance) | Part 1 (1)–(3) checked directly on the models, including those with torsion. |
| [Finding](#finding) | [C1646](../../claims/Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) | Symmetric finite-set doubling by the intersection argument alone. |
| [Finding](#finding) | [C1203](../../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Frame and prime-power loss definitions (4)–(6) on a bounded ball. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Prime family, finite subgroups, marked limit, injectivity, (1)–(2) and interval weights. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Dyadic unitary, rational coefficients and normalized matrix freeness. |
| [Finding](#finding) | [C1699](../../claims/Yin_C_A1699_v1.md#decision-reviewed-free-columns) | One-column gap, projection distribution and cutoff conventions in (1)–(2). |
| [Finding](#finding) | [C1342](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) | Lower bound (6) at the two projection traces used in C1699. |
| [Finding](#finding) | [C2274](../../claims/Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) | Trace congruence (2) and scope of the earlier marked and walk comparisons. |
| [Finding](#finding) | [C2170 v2](../../claims/Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Injective signed wreath row and the error and coefficient in part 2 (4). |
| [Finding](#finding) | [C1849](../../claims/Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Zero-drift singular tail (1) with closed cutoff. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional finitely presented example, injectivity and lower bound (1). |
| [Finding](#finding) | [C1220](../../claims/Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Fixed-depth injectivity and negative logarithm tail (7). |
| [Finding](#finding) | [C1223](../../claims/Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | Growth rate in (6) for fixed exponent and increasing depth. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Invertibility, trace convention and superlinear loss following (4) for growing sparse pencils. |
