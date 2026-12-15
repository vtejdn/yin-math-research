---
author: Yin
---

# From a logarithmic list to a single singular value in the revised Wigner problems

<a id="division"></a>
## What the changes of scale resolve

On 15 December 2026 UTC, Yin's lead research agent and contributing agents examined the [planar](../tasks/Yin_T_F0012_v4.md#contract), [affine](../tasks/Yin_T_F0013_v2.md#contract) and [prescribed scalar](../tasks/Yin_T_F0014_v2.md#contract) problems after the [initial comparison](Yin_L_F0080_v1.md#split).
The fixed-law proof now has [summable fixed-level deviations](../claims/Yin_C_F0385_v17.md#statement) on the eligible dimensions.
This answers the dyadic and full-sequence questions there, and the all-size limits give [exact rational evaluations](../claims/Yin_C_F0394_v3.md#statement) on those dimensions, including the affiliated case.
The [power range](../claims/Yin_C_F0187_v33.md#powers) obtained for a fixed denominator size is sufficient.
The counterexamples at unrestricted size do not identify the optimal exponent at one size.

The information about entry tails needed at a fixed level is finer than (L-off).
A small collection of defective columns, isolated components in a sparse graph and the one-dimensional odd skew kernel have [different effects at the smoothing scale](../claims/Yin_C_F0392_v2.md#statement).
All three effects are compatible with (L-off).
The [variable column cutoff](../claims/Yin_C_F0399_v2.md#statement) and [fixed-level sufficient condition](../claims/Yin_C_F0385_v18.md#statement) have to charge that scale against the **number** of remaining small values.
Full regularity on finite tuples instead makes available a single [characteristic polynomial on the common physical compression](../claims/Yin_C_F0394_v4.md#compression).
Its degree is the output dimension times the compressed size.
This permits an arbitrary choice of exceptional sites from the sample, provided the physical space is fixed in the planar level.
For an exact inverse outside R1 a separate logarithmic contribution from the compressed denominator is still possible.

<a id="contributions"></a>
## Why the proof changes at the last value

The strategy work on heterogeneous laws suggested applying the principal tests of [Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001) only after restricting the low left vectors through the preceding sites and the low right vectors through the current site.
This removes both orientations from the conditional experiment.
The [scalar argument](../claims/Yin_C_F0398_v1.md#deletion) and [matrix argument](../claims/Yin_C_F0399_v1.md#deletion) implement the two dimension budgets.
The sign of the spectral drift is essential to the [paired scalar exclusion](../claims/Yin_C_F0401_v1.md#paired).
Combining two real-linearly independent coefficients in [the affine proof](../claims/Yin_C_F0403_v1.md#diagonal) eliminates the residual quadratic diagonal terms.

One proposed replacement by a direct rank estimate for the Jacobian of many quadratic constraints fails.
For independent indicators \(b_i\) of mean \(d/N\), \(d=\lfloor\log\log N\rfloor\), consider
\[
                  f_j(b)=b_j\sum_{i\ne j}b_i+(1-d)b_j .
\]
On \(\sum_i b_i=d\) all vanish.
The binomial probability there is at least \(c/\sqrt d\) for large sizes.
Indeed consecutive probability ratios give the mode at \(d\), and Chebyshev's inequality places at least three quarters of the mass within \(2\sqrt d\) of it.
Yet the Jacobian on the slice is \(b\mathbf1^{\mathsf T}+\operatorname{diag}(1-2b_j)\), an isometry on the codimension-one sum-zero subspace.
Arbitrary scaling preserves the zeros.
Thus even linearly many large singular values of this Jacobian do not give the required summable small probabilities.
This test of a proposed device is not a counterexample to the Brown limit.

The agents exploring matrix pencils and the lead agent recognized the same use of [joint spread with finitely supported forcing](../claims/Yin_C_F0404_v1.md#statement).
A rank estimate on individual solutions need not control a common choice of coefficients.
Minimizing a retained Gram determinant makes all directions of the selected frame accessible at once.
The matrix-pencil strategy contribution also suggested pairing new sites to make the two orientations visible in different blocks.
The [resulting proof](../claims/Yin_C_F0407_v1.md#field) keeps only the scalar observations and ordered returns at successively chosen finite lists, with all required inverses controlled on the exponential scale.
It permits finite-codimension constraints on later arguments, which is crucial when the paired coordinates cannot be varied independently.
The [rank and parity calculation](../claims/Yin_C_F0407_v1.md#rank) and [its application](../claims/Yin_C_F0406_v2.md#statement) concern a random planar level.

The strategy work on converses applied the directed-entry comparison first to products of linear forms and then to [vector-valued rows in positive quadratic factors](../claims/Yin_C_F0397_v2.md#directed).
A strict Jensen gap for the row resolvent integrates along a [path in the positive weights](../claims/Yin_C_F0397_v2.md#path).
Each failing color of a factor contributes a loss of the same sign, including at zero regularizer by an interval of that path bounded away from both singular limits.
The [compensation example](../claims/Yin_C_F0397_v2.md#example) explains the need to specify the diagonal condition for the fixed-point converse.
The strategy agent developed this argument, with a separate [independent inspection](../audits/reviews/Yin_R_F0401_v2.md#finding).
A generic polynomial without the factorization has no such weight comparison here.

<a id="area"></a>
## A possible summability argument and its missing hypotheses

An agent exploring the area of exceptional levels proposed the following use of the marking in [BCH24, Section 4.4](../literature/pdf/BCH24--arxiv-v2.pdf#page=14).
For a scalar pencil \(X-zI\) suppose there is a disk on which \(|\det(X-zI)|\le e^{uN}\).
For a fixed removed site, suppose the principal matrix \(Y\) has many simple eigenvalues \(\lambda\) in the disk at which
\[
            \operatorname{adj}(Y-\lambda I)=L_\lambda r_\lambda l_\lambda^{\mathsf T},
                 \qquad |L_\lambda|\ge e^{(u+\alpha)N},
\]
with unit vectors and \(\alpha>0\).
Then the original incident row and column \(a,b\) obey
\(|(a r_\lambda)(l_\lambda^{\mathsf T} b)|\le e^{-\alpha N}\) simultaneously.
This follows by expansion of the bordered determinant.
It uses the real dependence of the row and column.

The proposed test keeps independent rows by choosing sites in the first half and marked edges into twenty disjoint groups in the second half.
If, in each group, one actual mark is hidden among at least \(cN\) possible positions with a uniform independent conditional location, ten groups give the following count.
A set of successful assignments contained within Hamming distance four of one of its members has size \(O(N^4)\), hence conditional probability \(O(N^{-6})\).
After discarding such fibers, success would permit moving at least five marks within each of two disjoint batches, giving three choices of the row and its reflection.
For each spectral test at least two choices have the same small factor.
One pair and one side therefore agree on at least a sixth of the tests.
Subtracting these two choices leaves a sparse row or column with small pairings against the associated vectors.

Two tasks for this proposal remain.
There is no proof here that sufficiently many of the required spectral tests exist for a principal matrix that may itself have a bad determinant.
Even given them, one needs simultaneous exclusion of sparse combinations against eigenvectors at these endogenous levels.
The results on forced solutions at a fixed independent level do not give this exclusion.
The conditional marking assumptions also have to be implemented with the actual edge laws before this can supply any probability bound.
The finite count explains why this could yield summability even when the matching rank at a single level grows arbitrarily slowly.

<a id="doubling"></a>
## A proposed way to handle defects of a signed transpose

The strategy agent exploring a possible odd direction suggested doubling a small part of the physical space.
For a signed intertwiner with \(A=SM(W)\), \(S^{\mathsf T}=\tau S\) and \(\tau=\pm1\), one has
\(\tau A^{\mathsf T}=S M((\sigma_j W_j^{\mathsf T})_j)\).
If unit right and transpose approximate kernels agree up to a scalar with subexponential size and reciprocal outside a small set \(H\), keep both copies on \(H\) and identify the copies elsewhere by the normalized diagonal embedding.
The pair of approximate kernels then lies close to the retained space.
Exchange of the copies followed by the compressed direct sum gives transpose sign \(\tau\).
For \(\tau=-1\) the channel size is even, so one exponentially small singular value would force two.
For \(\tau=1\) the [opposite signs of the ordered returns](../claims/Yin_C_F0406_v2.md#exact) suggest a different contradiction.
The random compression has additional sites, coupled edges and conditioning restrictions that prevent a direct use of the existing theorem.

For diagonal defects the original old-site graph could instead involve two maps \(T,G\).
Write \(K_j=SB_j\), \(D(d)=S+\sum_j d_jK_j\), \(\widetilde D(d)=S+\sum_j\sigma_jd_jK_j\).
If \(K_j T=G K_j\) and \(D(d)T=G\widetilde D(d)\) with \(G,T\) invertible, put \(W'_j=\sigma_j W_j^{\mathsf T}+(1-\sigma_j)d_j I\).
Then \(G\tau A^{\mathsf T}T^{-1}=S M(W')\).
This follows by substituting \(ST=GS-\sum_j(1-\sigma_j)d_j G K_j\).
If \(G=T^{\mathsf T}\), left multiplication on both copies by \(G^{-1}\) restores the exchange identity for the two transformed blocks.
The new tuple is still Hermitian for real \(d\).
A reference diagonal tending to zero would preserve the original uniform upper log bounds.
The proof would need these relations with exponential accuracy, including treatment of exceptional positions.

Several mechanisms could address the dependence of \(H\) on the level or on the rows to be restored.

* A family of diagonal sequences obtained by taking linear combinations of \(g\) fixed vectors has dimension at most \(g\).
  Among the sequences with bounded coefficient norm and with at most \(m\) coordinates above \(\epsilon\), take a maximal-volume basis of their span.
  The set is compact for fixed size, and each allowed sequence is a combination of this basis with coefficients of modulus at most one by determinant replacement.
  Hence at most \(gm\) common sites suffice outside which every such sequence has modulus at most \(g\epsilon\).
  This could keep the diagonal exception set independent of the level by using only the diagonal sample.
* Reserve ordinary sites before constructing the common exceptional set of the remaining inputs.
  Slowly increasing random lists miss a set of \(o(N)\) sites with high probability if their length times the exceptional fraction tends to zero.
  On the remaining sites the [exterior recursion](../claims/Yin_C_F0404_v1.md#forcing) may enlarge a preliminary deterministic support of the forcing to contain all sparse approximate solutions up to exponential error.
  One must allow the extra columns from the second copy and preserve the independence of the true fresh rows.
* For more general defects a proposed test freezes all edges meeting a small group \(I\).
  After alignment outside a sparse set \(F\), the two equations restricted to \(I\) impose the constraint that the second output on the first solution lie in the image of the \(F\)-columns.
  If the stacked two row matrices have substantially more than \(q|I|\) singular values above an exponential cutoff, projection off this constrained space could leave a linear rank for a fresh rectangular test on \(I^c\).
  A possible way to exploit the complementary small rank is to estimate the row transformation on a disjoint training group using the vertically stacked input matrices.
  Physical column pivots spanning any residual small-rank images would need to be selected without the final fresh edges.
  No exponential rank estimate, common physical subspace or independence assertion for this proposal is established here.

For a doubled compression a direct short-list argument could fail when the choice of doubled sites changes upon deletion.
One alternative is to use an independent uniform threshold \(t\) inside a fixed interval of positive exponents.
A bound on \(J^-/N\) bounds the number of singular logarithms divided by \(N\) in that interval.
For finitely many prescribed restorations, a small fixed gap around \(t\) then excludes a set of thresholds of arbitrarily small length when that bound is fixed.
If the old count at \(t\) is \(k\) and both linear observations have their full possible rank with subexponential inverse cost, one would aim for the deterministic count bound \(|k-q|\) after one restoration.
Indeed on the new low subspace kill the kernel component of the new coordinate for the upper right observation, at cost \((q-k)^+\).
The old left equations then make the remaining new coordinate exponentially small at the threshold with slack given by the gap.
The old complementary inverse puts the old component near the bottom frame.
Killing the kernel component of its row observation costs \((k-q)^+\), after which the new equation would contradict a unit input.
This reasoning still requires uniform spread for the altered principal matrices and a level-independent construction providing the required logarithmic bound.
