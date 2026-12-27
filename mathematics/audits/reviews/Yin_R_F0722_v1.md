---
author: Yin
---

# Ordered recovery and prescribed responses at interior sites

## Finding

At 2026-12-27T08:42 UTC a separate agent outside proof development independently reviewed the full [ordered recovery claim](../../claims/Yin_C_F0718_v1.md#statement) and its argument, including the two consequences and the reverse average.
This was an initial isolated review from the fixed candidate, its specified mathematical inputs and the applicable rules, without development dialogue, author defenses or prior findings on the candidate.
I checked the interfaces and the adaptations of the cited arguments, taking their underlying results at their stated scopes.
I found no gap in the claim as stated.

The estimates are uniform for individual prescribed parameters with the fixed bounds and schedules.
For a prescribed sequence the summable bounds suffice under arbitrary coupling across sizes.
The response conclusion assumes the stated full nullity bound, and the reverse conclusion concerns the specified sampling law on the actual member.
This review makes no simultaneous assertion over unlisted spectral levels and does not settle the parent Task.

### Exterior estimates and recovery

For a fixed support \(F\), each tested row \(i\notin F\) uses one real entry per color and site \(k\in F\), with the coefficient selected by the order of \(i,k\).
Distinct tested rows therefore involve disjoint unordered pairs.
The sign of a retained real difference disappears from the truncated squared modulus.
The two coefficient lists use at most \(4g|F|\) real variables in the scalar test, besides twice the independent translation dimension.
The copied rows have exactly the same linear forms in these variables with the corresponding entry copies.
This leaves the exponential margin in the two support ranges upon reducing their upper fractions.

In the first range every selected site is outside the omission set of its own witness.
Whichever direction a tested row uses, at least one color there has Gaussian variance at least \(1/g\) from that witness, even if later witnesses use the same site for translation.
Independence between the Gaussian columns preserves this lower bound, and truncation at one still leaves a positive expectation.
There are at least \(m_n/4\) distinct such sites before the deterministic cutoff losses.
On the final exterior rows the expected squared norm of the sum is at most \(5c_lm_n\) by restriction and independence.
The energy upper bound \(6gm_n\) gives a positive probability of many high energy rows, so Markov's inequality at a sufficiently small first constant contradicts the copied test.
In the second range \(|T|\le 2m_n\) and \(|B|\le4l\) give the required support bound \(6l\) for one witness.
Only the first test selects \(T\), and its rows see just entries incident to \(A\).
The fixed-stage exponential bounds permit summable failures by delaying the stages, also enforcing the prescribed dimension bounds and the logarithmic loss.
Probes zero on \(A\) leave this selection unchanged.

On the quotient duals the amplified substitution is invertible by the block row multiplication and inverse from the finite lists.
An equality of input and joint image dimensions on a subspace forces its invariance under the normalized input generators.
In the observation kernel this makes all the listed word rows vanish on that subspace, which is zero by the coisometry identity, including in the compact limit.
For each sign \(I=\sum_j K_j^\pm N_j^\pm\) controls the evaluations on the entire input list by that noise stack with uniformly bounded coefficients.
Adding the prescribed drift combination changes neither the joint image with the noise maps nor the observation coordinate.
The compact rank threshold, the cap using bounded drift and the old projection identity thus persist, with the same noise terms after the projection annihilates the old plane images.

For fixed \(P=T\cup S\cup C\) and fixed constituent sets, the omitted columns and restricted predictions are measurable from the independent data and records incident to \(P\).
The subspace dimension is sublinear, there are at most exponentially many choices, and at least \(\eta n/2\) observations remain.
There is no conditioning on how \(T\) or any successful choices were obtained.
The list evaluation isometry gives residual \(O(\Delta)\) in quotient coordinates.
Homogeneity gives the claimed order statistic, including at \(\Delta=0\) by arbitrary rescaling.

During halving, the tested rows avoid \(S\) in both ranges and the added zero inputs on \(S\setminus R\) cannot lower the \(l\)-th largest value from \(R\).
The drift there involves only recovered inputs.
The two stack bounds and (4) leave at most \(l-1\le |R|/2\) unrecovered sites, including the case \(|R|=1\).
The \(n^3\) norm cutoff has summable failure by the second moments.
The polynomial cost per step thus gives the stated exponential in \((\log n)^2\), and the original equations recover even the full terminal norms.

For the drives, the projection bound on the entire sparse set including \(S_0\) controls the supported force before restriction off \(S_0\).
The least stretch of the drives then recovers each coefficient.
For (5) the projection off the translations has at least \(k+1\) unit singular values on the input sites.
Cauchy–Binet on the corresponding right singular vectors supplies the minor, and contraction bounds its least stretch below by its absolute determinant.
Each single input group on those sites meets the good subspace nontrivially by codimension.
The first use of (3) bounds the force coefficients with the rows fixed as the input varies.
The second use removes the sparse set and allows the prescribed prediction.

### Prescription, rank and exposure

For each sign \(I=\sum_j N_j^\pm L_j^\pm\) expresses \(NH\) as \(\sum_j N_j^\pm(L_j^\pm NH)\), with bounded terminal expansions even for \(N=N_0\) by the inverse substitution identity.
Thus (6) follows for each row by testing a single composed row on its own violating set, since \(\sqrt n\exp(C(\log n)^2-2h)\to0\).
A common exceptional set for all rows is unnecessary.
Each discard in \(B_0\) lowers the span dimension, so at least \(7\lambda_0 n/8-o(n)\) sites remain.
A row separating any target image from their span would contradict (6).
A nonzero failing target has a nonzero noise image by \(I=\sum_j K_j^-N_j^-\).
The stopping rule gives the first fresh count, and (6) on the retained sites gives the second after coordinate projection.
No inverse norm of that projection is used.

Every induced incidence graph has average degree at most twice the support bound, so greedy selection gives a linear number of sites disjoint from their own collective extra supports.
Dual separation normalizes the failing row on its own nonzero target and controls each scalar correction directly by \(e^{-128h}\).
All coefficient images of each corrected coordinate lie in \(\mathcal B_1\), including the drift images.
Thus the complementary equations are exact and omit all designated coordinates.
In the other coordinates the correction errors accumulate with at most polynomial loss, leaving coefficients of at most \(e^{-64h}\) in the projected image list.
After complementary elimination the extra rows still depend only on maps at uncorrected sites expressed without the designated coordinates.

For fixed sets the only fresh pairs join \(I_0\) to \(J_1\), with the minus orientation in every retained equation.
The opposite rows are absent.
The omitted columns, independent translations and allowed old coefficients can be used without exposing those pairs, even if the actual selection of \(T\) depends on them.
The full repeated matrix has nullity \(o(n)\) on the witness.
Surjectivity of the output restriction and complementary map leaves rank at least \((D'-r)|I_0|-o(n)\) before removing \(D'(|T|+|J_1|)\) input columns.
The rank inequality is imposed on the old equations as a necessary condition, without conditioning the fresh law on nullity.
Starting with \(D'(|I_0|+|B_0|-|J_1|)\) old coordinates includes all the discarded sites.
Subtracting the rank bound and saving at least \(b_0-(q-1+s_0+m_0+s_1)\ge1\) per correction gives (7), also when \(r=D'\).

With the old pivots fixed, the interpolation polynomials use no conjugates of the remaining old variables.
Their total degree in those variables is \(O(Ln)\) with a constant independent of \(L\).
The extra sites enter linearly before correction and the prescribed drifts add no variables.
At exponent \(8h\) the allowable node error \(e^{-32h}\) exceeds the actual error, and separated words have normalized off-diagonal entries exponentially small in \(nh\).
The lower and upper bounds on the logarithm of the rank differ in their leading terms by at least \((3\tau/4-3\delta D')n\log L\).
One can first fix the required probability exponent and \(\delta\), then take \(L\) large, then \(\lambda_0\) small for both the uniform table bound and the monomial count of the fresh lists and their conjugates.
The positive count fraction and the observation tolerance in (6) can be chosen last.

For the reverse average a fixed positive failure average gives a positive probability of detecting a linear number of failing rows by independent conditional sampling with the same solution list and common equations.
For any selected rows the two leaves and centers are outside \(B_0\).
After bounding each assignment weight by \(C/(nb_n)\) times its required mark indicator, the other eligibility and degree restrictions may be dropped.
The fixed-assignment estimate is conditional on old data, so it can be multiplied by these old indicators before averaging.
Distinct required edges give the product of their mark probabilities.
The cost per row is at most \(n^2 C(b_n/n)/(nb_n)=C\), absorbed in the prescribed exponential rate.
Summability at countably many tolerances gives the claimed almost sure limit.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordered equation](../../claims/Yin_C_F0718_v1.md#statement) | Full hypotheses, schedules, parameter quantifiers and bound (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0718_v1.md#argument) | Complete proof through the reverse average. |
| [Finding](#finding) | [Exterior estimates](../../claims/Yin_C_F0718_v1.md#exterior) | Both ranges in (4), minimum over signs and omission selection. |
| [Finding](#finding) | [First recovery](../../claims/Yin_C_F0718_v1.md#first) | Quotient duals, prescribed drifts and conditional tests. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0718_v1.md#iteration) | Recovery on the original ordinary set and terminal bounds. |
| [Finding](#finding) | [Forces](../../claims/Yin_C_F0718_v1.md#operator) | Identity drives with missing sites and sparse operator inequality (5). |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_F0718_v1.md#responses) | Interior targets, allowed constraints, nullity hypothesis, precision and (6). |
| [Finding](#finding) | [Independent rectangle](../../claims/Yin_C_F0718_v1.md#buffer) | Direction, exposure, correction, complementary rank, (7) and interpolation. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_F0718_v1.md#reverse) | Actual-member exchange law, mark costs and summability. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Array and rectangular estimate](../../claims/Yin_C_F0717_v1.md#statement) | Normalization, separate stacks, rank criterion and prescribed menus. |
| [Finding](#finding) | [Plane comparison](../../claims/Yin_C_F0717_v1.md#argument) | Rank margin and cap under bounded drift changes. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0717_v1.md#old) | Drift annihilation and unchanged noise comparison. |
| [Finding](#finding) | [Bounded expressions](../../claims/Yin_C_F0695_v1.md#statement) | Fixed product complexity. |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_F0695_v1.md#lists) | Bounded expansions and inverse substitution identity. |
| [Finding](#finding) | [Cyclic observation](../../claims/Yin_C_F0695_v1.md#orbit) | Dual substitution, coisometry and limiting dimension test. |
| [Finding](#finding) | [Row functional](../../claims/Yin_C_F0695_v1.md#first) | Coordinate residuals and quotient norms. |
| [Finding](#finding) | [Drives](../../claims/Yin_C_F0695_v1.md#drives) | Supported force and projection including missing sites. |
| [Finding](#finding) | [Sparse minor](../../claims/Yin_C_F0695_v1.md#operator) | Codimension and coefficient estimates. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0680_v1.md#statement) | Ordinary sets, independent space and masked probes with the stated modifications. |
| [Finding](#finding) | [Menus](../../claims/Yin_C_F0716_v1.md#menus) | Exposure of incident records for fixed centers. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_F0419_v1.md#exterior) | Accumulated and single violations. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0419_v1.md#direction) | Cutoffs, concentration and the linear parameter count. |
| [Finding](#finding) | [Stages](../../claims/Yin_C_F0545_v1.md#sites) | Summability, switching sizes and logarithmic loss. |
| [Finding](#finding) | [Extra rows](../../claims/Yin_C_F0696_v1.md#statement) | Support menus and the old coefficient restriction. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0696_v1.md#correction) | Dual separation and scalar corrections. |
| [Finding](#finding) | [Fresh counts](../../claims/Yin_C_F0626_v1.md#fresh) | Two hypotheses for the row estimates. |
| [Finding](#finding) | [Complementary equations](../../claims/Yin_C_F0696_v1.md#rectangle) | Exact projection and directional errors. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_F0696_v1.md#count) | Full nullity and elimination with discarded sites retained. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Uniform table, degrees, parameter counts and order of choices. |
| [Finding](#finding) | [Reverse law](../../claims/Yin_C_F0696_v1.md#reverse) | Secondary exchange sampling and conditional assignment weights. |
