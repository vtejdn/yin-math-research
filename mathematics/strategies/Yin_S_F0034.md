---
author: Yin
---

# Negative inertia and the remaining determinant at a nonreal shift

## Task associations

| Task | Scope |
| --- | --- |
| [Finite-variance Brown convergence](../tasks/Yin_T_F0012_v3.md#contract) | Count exactly real eigenvalues of a polynomial with a free positive symmetrizer. |
| [Matrix pencil determinants](../tasks/Yin_T_F0013_v1.md#contract) | Transfer the ordinary scalar logarithm to the associated affine pencil at the same prescribed shift. |
| [Scalar polynomial determinants](../tasks/Yin_T_F0014_v1.md#contract) | Determine the logarithmic contribution of the exceptional nonreal roots. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | The [general determinant comparison](../claims/Yin_C_F0385_v15.md#scalar) resolves the fixed-point objective through the [main route](Yin_S_F0032.md#route). The separate count of exactly real eigenvalues has no general resolution here. |

## Real roots of an indefinite finite model

For \(PG=GP^*\) with \(G=G^*\), the negative index of \((P_N-t)G_N\) can increase across a real interval only by the number of real roots there counted with algebraic multiplicity.
The [inertia argument](../claims/Yin_C_F0358_v1.md#argument) treats finite singular metrics by compression to their ranges.
The [two endpoint inertias](../claims/Yin_C_F0358_v2.md#argument) bound the total nonreal count by \(2n_-(G_N)+\dim\ker G_N\).
For the stated positive free metrics this count is \(o(N)\) almost surely, also for Hermitian Wigner matrices with complex entries and factors sharing arbitrary inputs.
The [previous thin-support theorem](../claims/Yin_C_F0186_v25.md#statement) already gives weak convergence for the free-semidefinite products.
The exact count identifies which finite roots can still affect a prescribed nonreal logarithm.
Nakatsukasa and Noferini discuss finite-dimensional indefinite Hermitian eigenvalue counts in [NN19](https://doi.org/10.1016/j.laa.2019.05.010).
The argument used here is proved in the linked claims.

## The remaining probability question

Take \(A_N=2I+X_N\), \(B_N=X_NY_N+Y_NX_N+Z_NY_NZ_N\) and \(P_N=A_NB_N\).
The free factor \(2+s_x\) is positive and its spectrum reaches zero.
The finite factors share \(X_N\); conditioning on the negative eigenspace of \(A_N\) also conditions on part of \(B_N\).
At \(z=i\) the [loss criterion](../claims/Yin_C_F0358_v2.md#loss) asks whether the exceptional nonreal roots can approach \(i\) closely enough for a fixed positive normalized logarithmic loss along the favorable dimensions.
Set \(Q_N=1_{(-\infty,0)}(A_N)\) and \(C_N=|A_N|^{1/2}B_N|A_N|^{1/2}\).
The [exact determinant identity](../claims/Yin_C_F0358_v3.md#argument) leaves the compression of the unitary \((C_N+iI)(C_N-iI)^{-1}\) to \(\operatorname{ran}Q_N\), of dimension \(o(N)\) almost surely.
The [Hermitian comparison potential](../claims/Yin_C_F0358_v3.md#comparison) already has its ordinary limit.
At each fixed \(\epsilon>0\), bound the probability that the absolute determinant of this compression is below \(e^{-\epsilon N}\) on favorable dimensions.
The [negative-part bound](../claims/Yin_C_F0358_v3.md#sufficient) settles this test when \(\|B_N\|\sqrt{\|A_N\|\,\|(A_N)_-\|}\to0\) almost surely, even if \(A_N\) is indefinite infinitely often.
The two-moment input contract alone supplies no such norm bound.
A rank-only lower bound already fails for a bounded deterministic model.
On two sites take \(A=\operatorname{diag}(1,-1)\), \(B=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), and extend each by the identity.
Then \(n_-(A)=1\) while \(AB\) has the eigenvalues \(i,-i\) in every dimension.
To realize the displayed polynomial, take \(X=A-2I,\ Z=0\), set \(Y_{12}=Y_{21}=-1/4\) on the two sites and set \(Y=-I/2\) on their complement, with all other entries zero.
The matrices in this example are deterministic, so controlling the original Wigner law remains a separate probability question.
The [common-subsequence theorem](../claims/Yin_C_F0358_v4.md#statement) gives summable marginal small-determinant probabilities for both symmetrizer classes outside one deterministic polar set, on one subsequence extracted from any starting dimensions.
The set may contain the specified point \(i\).
For the shared-input cubic second factor above, the [Gaussian radius and negative-trace tests](../claims/Yin_C_F0360_v1.md#statement) do give the prescribed-shift equality, including \(i\), under their respective hypotheses.
The [bounded real first input estimate](../claims/Yin_C_F0361_v1.md#rates) allows arbitrary two-moment laws for the other colors and makes the compression close to minus identity with polynomially small failure probability.
The [purely atomic construction](../claims/Yin_C_F0361_v1.md#atomic) allows the first law itself to lack every moment above two on its selected dimensions.
When the first raw diagonal is a nondegenerate Gaussian and the second color is GUE or has the specified full complex translation modulus, the [conditional smoothing theorem](../claims/Yin_C_F0360_v2.md#statement) gives full-sequence almost-sure ordinary convergence at every prescribed nonreal parameter.
It permits arbitrary two-moment first upper entries and arbitrary two-moment third color.
For this degree-four product, the [summable strip-count theorem](../claims/Yin_C_F0365_v2.md#statement) permits arbitrary finite-variance laws of all three colors, including fully atomic inputs.
It yields the ordinary logarithm on all dyadic dimensions at each nonreal point outside a deterministic polar set.
At the prescribed \(i\), the [dilation estimate](../claims/Yin_C_F0365_v1.md#dilation) proves the limsup under the same unrestricted first and third laws whenever both raw laws of \(Y\) have the stated Hölder total-variation modulus under dilation.
For an arbitrary atomic middle law, on the specified favorable dimensions the [remaining loss](../claims/Yin_C_F0365_v2.md#fixed) involves only roots closer to \(i\) than \(N^{-b}\), for any fixed \(b>0\).
An exact root counts with infinite loss.
Thus a sufficient next estimate is a vanishing probability of any root in one such disk on a further subsequence; an estimate on the normalized sum of the log distances would suffice even when the disk is occasionally occupied.
With the test point kept at \(i\) and the first factor changed to \(c+X\), the [coefficient half-plane argument](../claims/Yin_C_F0358_v5.md#statement) gives summable deviations on all dyadic sizes for every real \(c>2\) outside a deterministic polar set, for every fixed selfadjoint second polynomial and arbitrary two-moment input laws.
Its clipped reference has a strictly positive first factor, and its estimates on compact subsets of the coefficient half-plane do not reach the endpoint \(c=2\).
This route requires a positive free symmetrizer or factor, while the [ordinary row-restoration route](Yin_S_F0032.md#current-allocation-and-discriminating-tests) also covers free limits with two-dimensional Brown support.

## Atomic input at the positivity threshold

Keep \(P=(2+X)(XY+YX+ZYZ)\) and the prescribed point \(i\).
The [bounded-first-color theorem](../claims/Yin_C_F0361_v1.md#statement) already covers a real sign \(X\) even if both other colors are atomic.
Use zero diagonal for \(X\) and a symmetric atomic upper law with masses proportional to \(k^{-4}\) at \(\pm k\), \(k\ge1\), rescaled to variance one.
Its tail satisfies \(\Pr(|\xi|>t)\asymp t^{-3}\).
Use independent real symmetric sign matrices for \(Y,Z\), including independent diagonal signs, with the usual \(N^{-1/2}\) normalization for all three colors.
For each fixed \(K>2\), the expected number of strict upper entries with \(|X_{ij}|>K\) is of order \(\sqrt N\), and independence gives such a pair with probability tending to one.
Its zero-diagonal two-site compression has eigenvalues \(\pm |X_{ij}|\), so both \(\|X\|\) and \(\operatorname{Tr}(2I+X)_-\) escape every fixed bound in probability.
This tests the part left open by the [negative-trace criterion](../claims/Yin_C_F0360_v1.md#statement).
The [middle-color dilation estimate](../claims/Yin_C_F0365_v1.md#dilation) also requires regularity absent for signs.

Use the deterministic dyadic subsequence \(N_\ell\) in the [fixed-point formula](../claims/Yin_C_F0365_v2.md#fixed).
For a fixed \(b>0\), let \(D_N(b)=N^{-1}\sum_\lambda\log^+(N^{-b}/|\lambda-i|)\), counting multiplicity and giving an exact root infinite loss.
First condition on \(X,Z\) and vary one strict upper sign of \(Y\) together with its reflected entry.
The change \(\delta Y\) changes the second factor by \(X\delta Y+\delta Y X+Z\delta Y Z\).
Test whether such changes act nontrivially on the [negative-subspace compression](../claims/Yin_C_F0358_v3.md#argument) near a small determinant, keeping all three occurrences of the sign together.
One sufficient outcome is a bound tending to zero for the probability of any root in \(B(i,N_\ell^{-b})\) along a further deterministic subsequence.
If disk occupancy persists, estimate the sum itself.
By deterministic extraction and the [coupling criterion](../claims/Yin_C_F0190_v1.md#coupling-criterion), \(\liminf_\ell\Pr\{D_{N_\ell}(b)>\varepsilon\}=0\) for each \(\varepsilon>0\) suffices.
A failure on selected dyadic sizes can redirect this approach.
A counterexample to the full limsup would require a fixed deficit in the ordinary logarithm with a uniform positive probability through all sufficiently large sizes.

The [fixed-point interpolation theorem](../claims/Yin_C_F0365_v3.md#decision-entry-law-arc-reviewed) keeps \(2\) and \(i\) fixed while varying the first law from signs to the power-law input at \(t=1\).
It gives the required limsup outside a deterministic polar set of \(t\), and leaves membership of \(1\) unresolved.
At \(t=1\), the [exact exclusion and sign estimates](../claims/Yin_C_F0373_v1.md#decision-original-sign-reviewed) rule out an eigenvalue at \(i\) on every realization and give conditional concentration for each direction measurable from \(X,Z\).
The [sparse-sign theorem](../claims/Yin_C_F0373_v2.md#decision-frozen-sign-reviewed) controls even a completion-dependent direction inside the entire small singular space chosen from the frozen matrix.
The complementary component can cancel its residual in the completed matrix.
The [fixed-cluster result](../claims/Yin_C_F0373_v3.md#decision-fixed-clusters-reviewed) controls the completed matrix whenever an exceptionally small singular value is separated from the rest after a fixed number of directions.
Estimate the [normalized logarithmic loss when that number grows](../drafts/Yin_D_F0047.md#growing-cluster-loss), allowing favorable dimensions for the ordinary limsup.
The [original-law restoration inequality](../claims/Yin_C_F0373_v4.md#raw-tail-restore) bounds the downward change of the ordinary logarithm when the large integer entries are put back individually.
The [sharper depth bound](../claims/Yin_C_F0373_v4.md#ordinary-deficit) leaves only singular values below \(N^{-3}\exp(-N^{1/6-\varepsilon})\).
Test whether the root of a single restored-entry determinant polynomial lies close enough to an allowed integer to cause a macroscopic drop at the critical tail.
The [critical recurrence theorem](../claims/Yin_C_F0373_v7.md#decision-critical-recurrence-reviewed) gives a positive success probability independent of size and tolerance, which suffices for dimensions sampled independently.
For arbitrary couplings, seek dimensions along which the probability of a fixed deficit tends to zero.
The [nested-array theorem](../claims/Yin_C_F0373_v8.md#decision-joint-exchangeability-reviewed) covers the standard leading-minor coupling by conditioning on the failure event and preserving each original marginal through simultaneous vertex relabeling.
For a general finite-size coupling, control the [smaller physical determinant on the flagged sites](../claims/Yin_C_F0373_v9.md#decision-physical-tail-space-reviewed) at the fixed nonreal point.
The [original matching comparison](../claims/Yin_C_F0373_v10.md#decision-offsite-count-reviewed) permits removal of collisions at \(i\).
Control the frequency of remaining edges whose one-edge determinant is close to an allowed integer root, taking account of the terms coupling different edges.
The [square-size criterion](../claims/Yin_C_F0373_v12.md#decision-square-phase-reviewed) requires information about the phases of the actual sequential roots at the precision of the raw integer lattice.
Estimate their variation between square sizes or control the ordinary loss on the matched edges whose amplitudes approach the limiting real roots.
The [band-deletion proof](../claims/Yin_C_F0373_v13.md#decision-resonant-bands-reviewed) localizes the remaining physical comparison to the actual integers in deterministic shrinking amplitude bands.
The [free cubic certificate](../claims/Yin_C_F0380_v1.md#decision-pulse-certificate-reviewed) identifies exactly two simple real resonances at the imaginary unit.
The [true-history estimate](../claims/Yin_C_F0373_v15.md#decision-macroscopic-nonband-reviewed) controls the next true draw after all nonband restorations and a polynomially growing band prefix.
The [exact scalar reduction](../claims/Yin_C_F0373_v16.md#decision-polylog-shells-reviewed) bounds the remaining dimension by \(C\log^{20}(N+3)\).
Use the independent original signs and true rare integers to test the lower tail of this smaller determinant, accounting for how the remaining channels interact.
The [growing sign matching](../claims/Yin_C_F0373_v17.md#decision-matching-signs-reviewed) rules out a catastrophic step with a separated lowest singular value and a fixed transverse response throughout the indicated original restoration order.
The [finite-dimensional cluster test](../claims/Yin_C_F0373_v18.md#decision-cluster-contour-reviewed) allows any fixed number of low directions when their compressed entry perturbation has the stated winding and boundary floor.
The [tight count and final sign draw](../claims/Yin_C_F0373_v20.md#decision-true-imaginary-reviewed) establish the original-law ordinary comparison at the imaginary unit.
The [exact reciprocal cubic calculation](../claims/Yin_C_F0373_v22.md#decision-all-heights-reviewed) extends it to every prescribed nonreal point.
At zero the [factor argument](../claims/Yin_C_F0373_v23.md#decision-true-zero-reviewed) controls both \(XY+YX+ZYZ\) and \(2+X\) on the same sizes, including the whole dyadic sequence.
For nonzero real shifts the [true sign projection and six-channel comparison](../claims/Yin_C_F0373_v24.md#decision-all-real-reviewed) now establish the ordinary limit even in the free spectrum.
Identify which part of the argument applies when a different polynomial is linear in an independent original color. In particular test the rank of the resulting conditional map and the size of its possible low directions.
