---
author: Yin
---

# Independent review of the common centering under unrestricted additive noise

## Finding

At 2026-12-15T23:14 UTC I independently checked the entire [F0475 v1 candidate of 2026-12-15T23:12 UTC](../../claims/Yin_C_F0475_v1.md#decision-center-candidate) for Yin.
I was a separate Codex reviewer outside proof development.
I formed my findings from the statement, argument, necessary mathematical inputs, applicable rules and Task before consulting the earlier input decisions, their review evidence and the ledger question.
I received no development dialogue, strategy notes or proposer defenses.

The argument proves (1) with one measurable sequence in the specified intervals for every allowed coupling.
With the additional singular comparison and Brown potential hypotheses it proves (2), mean weak convergence, all stated moments of \(\|U_n-r_n-U\|_{L^p(D_R)}\) and the three scalar equivalences.
The comparison \(r_n-c_n\to0\) is almost sure.
The proof requires no moment bound on \(B_n\) and gives no moment estimate for that scalar difference.
This review covers the intermediate additive result only.

### Comparing the logarithms

The bulk splitting and the choice of sites use the deformation and the prescribed exposed entries, independently of the disk, exponent and later tolerances.
Each fixed continuity cutoff eventually qualifies, so the chosen cutoff diverges and the discarded rank is \(o(n)\).
Since \(J^+(B_n)=J^+(A)+J^+(L)\) and \(J^+(A)/n\to\ell_\nu\), taking the positive part changes the comparison with \(J^+(L)/n\) by \(o(1)\) even for unbounded excess.
Weak convergence and convergence of means give uniform integrability of the bulk logarithms since \(\log(1+s)-\log^+s\) is bounded and continuous.
The half-power estimate applies to each zero-diagonal noise color under (L-off).
Pairing successive decreasing singular values for a fixed sum preserves the logarithmic bound and uniform integrability, also for restrictions and bounded shifts.

The ordinary site estimates need only the eventual bulk norm and logarithm bounds and vanishing rank fraction for their pointwise tail.
The extra disk norm hypothesis enters only the integrated tail, which this proof avoids.
Take the exceptional set to include both finite spectra.
Off it the negative excess after \(h\) is bounded by the excess of the lists in F0457, and in particular \(\ell_{h+1}/n=o(1)\) uniformly by first fixing the cutoff.
Estimate (7) of F0398 v2 applied to \(-K+P\) costs \(k\log 2\) plus the largest \(k\) bulk logarithms, hence \(o(n)\).
The remaining positive excess is bounded by that of \(P\) since \(s^\downarrow_{k+i}(S)\le s^\downarrow_i(P)\).
Padding the ordinary block and restoring the omitted rows, columns and Schur correction costs rank at most \(2|T|+k\).
At fixed clip the normalization, padding, rank and removal errors together are \(O(b_0(k+h+|T|)/n)\).
These estimates give the claimed iterated uniform approximation off the exceptional set.
One sufficiently large fixed clip already bounds \(G_n\) eventually, and the modification loses at most \(b_0n^{-10/p}\) in each fixed finite norm.

On the unit circle the error in a bordered restriction of \(L\) is a sum of three padded restrictions of the shifted bulk of order at most \(2k\).
Their total logarithmic cost is \(o(n)\) uniformly in the border.
Compression of \(L\), (7) and Cauchy's bound therefore give \(na_n\le J^+(L)+o(n)\), while the empty border has a coefficient of modulus one.
Elimination gives the minor of \(-K\) with the indicated sign.
The maximum exterior norm over orders up to \(k\) is \(\exp J^+(K)\), including order zero, and its ratio to the maximum minor modulus is at most \(\max_{j\le k}\binom Nj=\exp(o(n))\).
For a polynomial attaining the coefficient maximum, its leading coefficient times \(\prod_i(1+|\lambda_i|)\) in modulus dominates that maximum, where \(\lambda_i\) are its roots.
Each \(\log^+((1+|\lambda_i|)/|z-\lambda_i|)\) has uniformly bounded disk integral by local integrability and the bound for distant roots.
This proves the lower comparison with cost \(O_R(|T|)\).
Bounding every coefficient by \(\exp(na_n)\) gives the upper comparison with cost \(O_R(1+|T|)\).
These bounds include an empty eliminated block or zero correction.
Off the exceptional set the left side of (4) equals \((\log|\det H|+J^+(K))/n-a_n\), so the disk integral bound before modification suffices for convergence in area afterwards.

### Recovering the removed losses

For fixed small parameters the common spaces have dimensions at most \(50\eta n+o(n)\) after adding the ranges and extending \(V\) to dimension at least \(h\).
Thus \(h\le\dim V<N\) eventually.
Conjugating a right vector of the transpose gives the required test for \(S^*\).
The ranges ensure \(K^*|_{W^\perp}=0\), and the projected inverse uses \(S^{-1}K=S^{-1}P-I\).
The bulk norm is at most \(n^3\) eventually.
Factoring \(-L_{O,O}\) through an identity block gives auxiliary size at most \(k\) in the rational presentations, without any coefficient bound.
Hence the same function in F0448 has both pointwise bounds and integrated deviation \(O_R(1+k+\dim V+\dim W+h\log n)\).

On isolated disks \(\tau=a/20\) fits the first error \(u\).
On the other retained disks, taking positive parts in the grid estimate gives \(\ell_1/2\le\ell_2+an/2+3w\).
Since \(3w\le an/2\) eventually, F0472 supplies the requisite half precision in each orientation.
For \(2\le j\le h\) it supplies the full exponent \(\ell_j\) up to \(C_\eta n/b^2\).
Whenever the loss exceeds the trivial threshold the singular value is below one and bounds the residual on the whole corresponding space.
The total lower error divided by \(n\) is \(2a+O_\eta(h/b^2)+o(1)=2a+o(1)\), and the upper error is \(o(1)\) by the tail bound.
The original disks cover the region with bounded overlap, so the uniformly vanishing omitted fractions and discarded disks cost \(O(\omega)+o(1)\) in the truncated integral.
The integrated deviation divided by \(n\) costs \(O_R(\eta)+o(1)\).
The surviving constants are independent of the three shrinking parameters.

Taking countable intersections over those parameters and integer radii makes the infimum tend to zero for the same \(L_h/n\).
Choose approximate minimizing scalars on any such disk.
For each fixed \(\epsilon>0\), eventually more than half of \(D_1\) lies within \(\epsilon\) of its scalar, forcing the lower median there into the same closed interval.
The median is finite and nonnegative because the singular data are finite off finite spectra.
It is measurable by integrating sublevel indicators at rational thresholds using the Borel site choices.
Consequently \(q_n\) works for every integer disk, and the sign in (4) gives \(c'_n=a_n-q_n\).

### Bounds and transfer

On \(D_1\) the boundedness in measure of \(U_n-e_n\) and \(G_n\), together with (5), bounds the constant \(c'_n-e_n\) along each good path.
The centered kernel bound on larger disks then gives a uniform \(L^{2p}\) bound for the error in (5).
Splitting at a fixed small tolerance and using Cauchy–Schwarz on the exceptional part proves \(L^p\) convergence.
On the annulus the remaining positive terms are bounded by \(J^+(P)/n\) up to \(o(1)\), and \(N/n\le1\) multiplies the nonnegative \(\log|z|\).
The residual sum in the annular bound tends to zero in the stated order by cutting the uniformly integrable bulk logarithms at a fixed large value first.
The circular mean of each eigenvalue log distance at radius \(\rho\) is \(\log\max(\rho,|\lambda|)\), including equality of the two radii.
Thus annular averaging gives \(\liminf c'_n\ge0\).
Together with \(q_n\ge0\) and the coefficient bound this permits projection at cost \(o(1)\), also when \(d_n=0\).
Integer exponents and radii suffice by restriction and Hölder, with no change of centering or order of limits.

For the additional comparison the fixed clipped test is bounded and continuous even at zero.
Removing \(L\) in rank leaves the same limiting singular laws, so positive clips have uniformly bounded limiting means on the disk almost everywhere.
The Brown identity and local integrability give integrable negative means by subtraction.
Monotone convergence on both parts removes the clips in disk \(L^1\).
Equation (1) then gives \(U_n-c_n\to U\) there.
The distributional Laplacian divided by \(2\pi\) kills constants and recovers the empirical and Brown probabilities.
Mass one upgrades the resulting vague convergence to weak convergence, and bounded convergence gives the mean assertion.

The bounded continuous kernel into each disk \(L^p\) gives \(U_n-e_n\to U-\ell(\mu)\), with \(\ell(\mu)=\int\log^+|y|\,d\mu(y)\).
This yields the centered norm convergence and a deterministic bound on these errors, hence convergence in every positive finite moment.
Comparison in \(L^1(D_1)\) yields \(r_n-c_n\to0\).
The absolute difference of the ordinary error norm and \(|D_R|^{1/p}|r_n|\) is at most the centered error norm.
Both implications follow in all indicated modes, with the scalar power inequality also covering moments below one.

### Source scope

I found no missing substantive source for the new deductions.
The singular limit and Brown identity are additional hypotheses.
I checked the fixed project inputs at their uses, including the earlier independent coverage for [the grid and higher directions](Yin_R_F0476_v1.md#finding) and [the isolated direction](Yin_R_F0478_v1.md#finding).
I also checked the applicable bindings for [input powers and kernels](Yin_R_F0397_v1.md#power-tests), [positive perturbation](Yin_R_F0402_v2.md#finding), [projected measurements](Yin_R_F0452_v1.md#finding), [ordinary sites](Yin_R_F0461_v1.md#finding), [bordered comparison](Yin_R_F0463_v1.md#finding) and [bulk adaptation](Yin_R_F0464_v1.md#finding).
Earlier proofs retain their own reviews at those scopes.
The ledger and Task links identify the question and supply no proof premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0475_v1.md#statement) | All model assumptions, arbitrary couplings, unrestricted growth, common scalar, clips and finite disk norms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0475_v1.md#proof) | Entire proof beginning with bulk and ordinary estimates, exceptional set modification, bordered coefficient and (3)–(4). |
| [Finding](#finding) | [Brown conclusions](../../claims/Yin_C_F0475_v1.md#transfer) | Additional assumptions, weak convergence, scalar difference, centered errors, moments and equivalences. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_F0475_v1.md#variation) | Both tests, direct term, dimension and area costs, limits and measurable median in (5). |
| [Finding](#finding) | [Norm and endpoints](../../claims/Yin_C_F0475_v1.md#constant) | Pathwise norm upgrade, annular averages, common projection and all finite exponents. |
| [Finding](#finding) | [Brown transfer](../../claims/Yin_C_F0475_v1.md#brown) | Both clips, probability mass, kernel continuity, centering, moments, means and both implications. |
| [Finding](#finding) | [Unrestricted model](../../claims/Yin_C_F0472_v1.md#statement) | Same split, sites, grid, tail at \(h+1\) and both common spaces through \(h\). |
| [Finding](#finding) | [Singular comparison](../../claims/Yin_C_F0460_v1.md#transfer) | Extra singular limit and Brown probability assumptions only. |
| [Finding](#finding) | [Growth question](../../ledger/Yin_L_F0080_v11.md#result) | Earlier weak convergence question only. |
| [Finding](#finding) | [Task context](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Relation to affiliated limits only, without a completion assessment. |
| [Finding](#finding) | [Bulk cutoff](../../claims/Yin_C_F0460_v1.md#proof) | Measurable split, rank, norm, mean and excess without a growth bound. |
| [Finding](#finding) | [Noise powers](../../claims/Yin_C_F0393_v1.md#paths) | Half power for each color under (L-off) in every coupling. |
| [Finding](#finding) | [Addition](../../claims/Yin_C_F0460_v1.md#logs) | Uniform integrability under sums, shifts and restrictions. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0457_v1.md#statement) | Common choice, noise norm and pointwise tail outside the exceptional area. |
| [Finding](#finding) | [Bulk adaptation](../../claims/Yin_C_F0460_v1.md#sites) | Order of fixed cutoffs and conditional site estimates with growing bulk. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_F0398_v2.md#proof) | Estimate (7) for the largest \(k\) logs and the bordered matrices. |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_F0459_v1.md#proof) | Bordered determinants, signs, degree and comparison without the integrated tail. |
| [Finding](#finding) | [Isolated direction](../../claims/Yin_C_F0474_v1.md#statement) | Threshold, both orientations, simultaneous area, dimensions and half precision. |
| [Finding](#finding) | [Measurements](../../claims/Yin_C_F0448_v1.md#statement) | Common function, two lower tests, upper error and integrated variation. |
| [Finding](#finding) | [Direct term](../../claims/Yin_C_F0459_v1.md#variation) | Ranges, norm bound and auxiliary block for the constant correction. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_F0448_v1.md#degrees) | Presentations of size controlled by \(k\) and the fixed spaces. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Uniform deterministic bounds and weak continuity in finite disk norms. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_F0459_v1.md#interval) | Circular mean and lower endpoint with the new bulk tail. |
| [Finding](#finding) | [Transfer input](../../claims/Yin_C_F0460_v1.md#brown) | Limit of clipped integrals, Laplacian and centered kernel argument. |
