---
author: Yin
---

# Independent review of prescribed determinants and rational evaluations in smoothed arrays

## Finding

At 2026-12-15T14:07 UTC I independently checked the [F0385 v18 candidate](../../claims/Yin_C_F0385_v18.md#decision-smoothed-arrays-candidate) for Yin, including all three statements, the complete argument and the interfaces below.
I worked as a separate Codex reviewer outside proof development.
I formed the initial findings from the candidate, relevant Task questions, mathematical inputs and rules before consulting earlier proof reviews, without proposer dialogue or defenses.
I rechecked the clarification of the dependence on the truncated variance bound and the explicit references to the free trace weights and common compression.

The argument establishes the conclusions at the stated sufficient rates.
The result concerns fixed expressions, with a separate event for each prescribed level in (3).
The planar results use one event for almost every level, and the tests in each stated class hold simultaneously.
This is intermediate evidence for F0012–F0014.
It supplies no necessity assertion, general classification of unsmoothed arrays or Task completion finding.

### Prescribed levels

A shrunk space loses dimension in every finite evaluation and trace dimension at the free tuple.
Otherwise restriction and quotient at each tight space preserve nonshrinking.
Every terminal block has full combined image.
For a nonscalar block, a common noise kernel would give a line with image of dimension at most one, and the orthogonal complement argument gives the same contradiction for the adjoint.
One nonzero noise coefficient suffices in a scalar block.
Thus singleton compact sets meet the column estimate, and the prescribed edges in all active colors meet the two kernel requirements of the inverse estimate.
Constant blocks are invertible and cost only bounded logs.
The free equality with weights \(q/m\) concerns the coefficients and free tuple alone.
The auxiliary fixed laws used to establish that equality impose no condition on these arrays.

The zero-diagonal arrays meet the pathwise estimate for any fixed power \(0<a<1\), which dominates \(\log^p(1+x)\) at infinity for each fixed \(p\ge1\).
The diagonal contribution is \(o(n)\) by the assumed power of (1).
Under the raw moment bound, \(\mathbb E\sum_i|W_{j,ii}|^2=O(1)\) gives (D-trunc) and a summable probability of a sum above \(n^2\).
The truncated absolute average tends to zero by independent bounded concentration and its \(O(n^{-1/2})\) mean.
The number of diagonal moduli above one is a sum of independent indicators with bounded total expectation.
Its exponential moment at one is bounded, giving an eventual count of \(O(\log n)\) and a normalized cost \(O((\log n)^{p+1}/n)\).
This works without diagonal centering.
Rank truncation of each input repeated over the fixed channels gives the positive log power tails for every required affine block.

For a strict block the count estimate leaves at most \(C(r_n+n e^{-c d_n}+v_n)\) singular values untreated, with rounding absorbed since \(v_n\ge1\) eventually.
The [shorter list](Yin_R_F0403_v2.md#finding) retains both other terms.
The [inverse bound](Yin_R_F0404_v1.md#finding) holds on all sufficiently large sizes by summability and gives a loss at most \(4b_n+2\log n+O(1)=O(b_n)\) per value since \(b_n\ge10\log n\).
Consequently the missing normalized \(p\)-th power sum is bounded by a constant times (2).
The smallest rate over the finitely many nonconstant blocks works, allowing dependence on the fixed variance margin.
If there are no such blocks the determinant identity is deterministic.
For \(p=1\) the two tail bounds permit clipping in the almost-sure weak singular limit and removal of both clips.
The exact finite factorization uses the same weights as the free identity even with shared colors.
For \(b_n=O(\log n)\), taking \(d_n\ge K\log\log n\) with \(cK>1\) gives \(b_n e^{-c d_n}=O((\log n)^{1-cK})=o(1)\).
With linear \(d_n\), no exceptional columns and separated copies, the remaining cost is \(O(b_n/n)\).

The unit triangular word pivot preserves the finite determinant and multiplies both normalized pencil logs by the chain size to recover the scalar logs.
A nonconstant polynomial remains nonzero after any scalar shift, including \(z=P(0)\), so its free log is finite.
Constants give the stated identity including a zero determinant.
Under the raw moment bound all couplings are eligible.
Independence across sizes in the product coupling then forces summability of deviations for finite targets.
Each color contributes \((n-1)/n+n^{-2}\sum_i\mathbb E|\zeta_{j,ii}|^2\) to the normalized input square bound.
Thus the [array moment transfer](Yin_R_F0395_v1.md#parity-and-moments) applies after exponentiation, with the chain size multiplying the moment order for polynomial roots.
It requires only eventual bounds for each order and gives no moment bound for logarithms.

### Exact evaluations

Injectivity excludes shrinkage of \(Q\) and hence gives a finite free logarithm.
The [affiliated Schur calculation](Yin_R_F0398_v1.md#finding) gives \(mU(w)=(m+h)l(L_w)-h\,l(Q)\) for output size \(m\), denominator size \(h\) and normalized log determinants \(l\).
The Brown formula makes the free numerator log finite almost everywhere.
Since \(p\log b_n-cd_n\to-\infty\) for every fixed \(c,p>0\) under (4), the width condition applies with the rate for each fixed numerator separately at \(p=1\).
No uniform lower bound on these rates in \(w\) is needed.
The denominator is eventually invertible on one event, so any finite measurable assignments on failures affect only finitely many sizes there.
Fubini on integer disks gives almost-everywhere potential convergence on a common event.

The centered scalar kernel is uniformly bounded in every finite disk norm.
Divergence of the positive log moments along a subsequence would therefore force divergence of the potentials in measure on the unit disk.
Their boundedness after centering and the resulting bounded constants give the higher norm bound needed to pass from convergence in measure to each finite local norm.
The distributional Laplacian and unit target mass give weak convergence, and bounded continuous tests give weak convergence of the mean measures.

For the stronger tests (2) at the required power holds by (4) and the corresponding bound on \(b_n^p(r_n+v_n)\).
In each inverse path and each affine port, deleting the first \(i-1\) singular directions costs at most that rank per occurrence by telescoping.
The resulting groups of bounded size cover the output since their size is at least the output channel count.
Taking logs and the finite-sum power bound transfers \(O(n)\) full sums and \(o(n)\) sums on the largest \(o(n)\) indices without needing a \(2p\)-power hypothesis.
Exterior powers compare leading products.
Maximizing the partial sums of logs minus a threshold over lengths up to \(k\), including zero, compares the first \(k\) positive excesses above each \(u\ge0\).
At zero this gives the first power, and integration against \(p(p-1)u^{p-2}\,du\) gives the \(p\)-th power for \(p>1\).
These bounds give vanishing tails by counting the values above a growing cutoff, and weak convergence and truncation give the simultaneous tests.
In the example with \(r_n=O(n^{1-\epsilon})\), all integer powers satisfy the rate bounds and countable intersection suffices.

### Constant residual index

On each set of the Borel exhaustion the same physical compression works for all block patterns and levels.
The separated copies version keeps the summable exceptional-area estimate and allows one fixed block index \(H\) for all dyadic left endpoints at least \(C_0\log n\), independently of the compression fraction.
Below that threshold the excess from using \(H\) instead of the old \(H'_n\) is bounded by \(H'_n=O(\log n)\) per unit of layer length.
The total length of these dyadic intervals is at most \(2C_0\log n\).
This gives the claimed \(O((\log n)^2/n)\) normalized loss on bounded disks.
The common compression still has one set of eigenvalue centers for each size, so the integrated compressed loss vanishes on sending the cutoff to infinity and then the fraction to zero.
The disk \(L^2\) bound controls the exceptional areas and the complement of the exhaustion.

The corner transfer permits the constant index \(B_*H\) of the triangular path estimate.
Off the finite spectrum, the difference between the residual sum and its excess above a fixed cutoff \(A\) is bounded after normalization by \(AB_*H/n\).
This preserves both directions of the [planar equivalence](Yin_R_F0398_v4.md#finding).
Under the additional edge assumption each diagonal inverse costs \(O_w(b_n/n)\) on the constant list at almost every level, and the affine upper terms contribute \(o(1)\) by their positive tails.
The same disk bound gives convergence of the residual integral.
The R1 moment upgrades need the resulting weak limit and their original moment hypotheses only.
For injective free \(Q\), every fixed positive Tikhonov parameter gives an R1 realization with the same colors.
Thus the [integer scale selection](Yin_R_F0398_v3.md#finding) still has summable failure probabilities and the required expectation bounds for each finite list.
These weaker width assumptions alone give the stated regularized limits without establishing the exact affiliated limit by this argument.

### Source scope

I checked applicability of the fixed input arguments and their recorded review scopes.
The [HS07 logarithmic class](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the recorded check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, apply in the normalized finite tracial corners.
For Weyl's product inequality I used the attribution checked in the [earlier test argument](Yin_R_F0398_v3.md#finding) and verified the exterior-power calculation.
I found no unresolved source issue in the new argument.
I did not re-audit the original external proofs or repeat all proofs of the established project inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prescribed levels](../../claims/Yin_C_F0385_v18.md#statement) | All assumptions, rates, examples, affine and scalar limits, events, summability and root moments. |
| [Finding](#finding) | [Exact realizations](../../claims/Yin_C_F0385_v18.md#exact) | Injective free denominator, exceptional assignments, local norms, weak and mean measures and simultaneous tests. |
| [Finding](#finding) | [Planar criterion](../../claims/Yin_C_F0385_v18.md#integrated) | Constant residual index and the distinct hypotheses for planar and regularized limits. |
| [Finding](#finding) | [Block proof](../../claims/Yin_C_F0385_v18.md#proof) | Whole argument including the trace weights, clipping, scalar transfer, powers and all subsequent conclusions. |
| [Finding](#finding) | [Affiliated transfer](../../claims/Yin_C_F0385_v18.md#affiliated) | Schur normalization, Fubini, centered kernels, inverse products and leading eigenvalue sums. |
| [Finding](#finding) | [Integrated proof](../../claims/Yin_C_F0385_v18.md#plane) | Dyadic split, common compression, fixed corner index, planar limits and slow scales. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, Lindeberg and diagonal assumptions. |
| [Finding](#finding) | [Column estimate](../../claims/Yin_C_F0399_v2.md#statement) | Truncated variance margin, discarded count and asymptotic negative log tails. |
| [Finding](#finding) | [Separated copies](../../claims/Yin_C_F0399_v2.md#few) | Both reduced indices, unchanged compression and probability bounds. |
| [Finding](#finding) | [Inverse estimate](../../claims/Yin_C_F0400_v1.md#statement) | Normalized edge coordinates, neighbor sets, block hypotheses and summable inverse failures. |
| [Finding](#finding) | [Tight spaces](../../claims/Yin_C_F0385_v15.md#blocks) | Shrinkage, two-sided bases, strict factors and finite free logarithms. |
| [Finding](#finding) | [Trace weights](../../claims/Yin_C_F0385_v15.md#coupling) | Additivity at finite and free inputs, including the role of the auxiliary fixed laws. |
| [Finding](#finding) | [Joint kernels](../../claims/Yin_C_F0385_v12.md#low) | Strict expansion and its adjoint consequence. |
| [Finding](#finding) | [Weak singular law](../../claims/Yin_C_F0397_v1.md#weak) | Almost-sure polynomial comparison under the two array conditions. |
| [Finding](#finding) | [Upper logs](../../claims/Yin_C_F0394_v4.md#proof) | Positive tails of affine blocks and diagonal moment implication. |
| [Finding](#finding) | [Input powers](../../claims/Yin_C_F0393_v1.md#paths) | Pathwise power bound below one for zero-diagonal arrays. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0385_v16.md#transfer) | Exact shift, chain exponent and finite free target. |
| [Finding](#finding) | [Couplings](../../claims/Yin_C_F0190_v1.md#statement) | Full convergence and summability at finite targets. |
| [Finding](#finding) | [Root moments](../../claims/Yin_C_F0385_v16.md#array) | Conditional moment transfer and normalized input square bound. |
| [Finding](#finding) | [Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Affiliated operations, normalized determinants and Brown formula. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0394_v3.md#proof) | Common event and convergence in all finite local norms. |
| [Finding](#finding) | [Inverse paths](../../claims/Yin_C_F0187_v32.md#triangular) | Deterministic singular comparisons for sums, products and rectangular factors. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0393_v1.md#proof) | Products of leading moduli and the positive log comparison. |
| [Finding](#finding) | [Planar input](../../claims/Yin_C_F0394_v4.md#statement) | Universal Hermitian invertibility, residual sum and equivalence. |
| [Finding](#finding) | [Planar modes](../../claims/Yin_C_F0394_v4.md#planar) | Sufficient edge hypothesis and moment upgrades. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_F0394_v4.md#regularized) | Injective denominator and the separate regularized conclusions. |
| [Finding](#finding) | [Compression calculation](../../claims/Yin_C_F0394_v4.md#compression) | Borel sets, shared centers, exceptional areas and the layer estimate. |
| [Finding](#finding) | [Common compression](../../claims/Yin_C_F0399_v1.md#statement) | Compact hypotheses, parameter independence and original threshold. |
| [Finding](#finding) | [Corner](../../claims/Yin_C_F0394_v4.md#transfer) | Fixed index multiplier and disk bound for residual contributions. |
| [Finding](#finding) | [Limit modes](../../claims/Yin_C_F0394_v4.md#limits) | Both implications, powers and integer scale selection. |
