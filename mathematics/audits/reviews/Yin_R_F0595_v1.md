---
author: Yin
---

# Almost-sure Brown convergence under qualitative array conditions

## Finding

On 2026-12-26T11:25 UTC I independently reviewed the full [statement](../../claims/Yin_C_F0592_v1.md#statement) and [argument](../../claims/Yin_C_F0592_v1.md#argument) of Yin_C_F0592_v1, including (1)–(5) and the two summability consequences.
I was a separate agent for Yin with no role in developing the proof.
I received the fixed candidate, its specified mathematical inputs and Task scopes, and the applicable rules.
I formed the finding without proposer discussions, defenses or prior review findings.

**Verdict.** The argument establishes the stated conclusions with the fixed inputs below.
I found no missing inference or additional hypothesis to discharge in this theorem.
I checked the cited results at their uses, treating the existing determinant and projection theorems as inputs.
This review does not certify their proofs afresh or decide completion of either Task.
In particular the result concerns sufficiency, with the original exact and projective conclusions restricted to their respective events.
It leaves necessity, eventual invertibility of a general original denominator and the behavior of pseudoinverses outside its scope.

### Strict blocks and the order of quantifiers

The displayed off-diagonal condition is the Task average multiplied by \((n-1)/(2n)\).
Deleting inactive colors preserves the input assumptions.
With no active color, strict expansion forces an invertible scalar drift, so the two logarithms agree and the scalar algebraic bound suffices.
One active coefficient of rank one suffices for the rank-one comparison, regardless of the other ranks.
For larger least rank the signed equations specialize correctly.
For each sign choice the linear system has the same solution basis after specialization outside the zeros and poles of the elimination data.
An invertible member exists precisely when the determinant polynomial in the basis coordinates is nonzero, since both fields are infinite.
A nonzero coefficient excludes only finitely many base points across all sheets.
Thus one finite set of compatible signs serves on all regular sheets, including the possibility of no signs.
The separated theorem uses exactly the minimum in the candidate and applies on deterministic subsequences.

In the small-distance case one can fix a minimizing sign pattern on each of finitely many sets of sizes and take the corresponding field solution.
The left and right radicals of the marked bilinear form agree.
Its restriction to a complement is nondegenerate, since a vector there orthogonal to the complement annihilates the radical as well.
The resulting congruence preserves the signs, and invertible left and right changes preserve ranks and strict expansion.
The two determinant corrections coincide because the finite changes occur \(n\) times and the normalized free logarithm is multiplied by \(q\).
The corrections may depend on the level and sheet and cancel before centering.

For \(X_j=UW_jU^*\), the phase multiplying \(n\mathbb E[(W_j)_{il}^2]\) is \(u_i^2\bar u_l^2=\bar\lambda_i\lambda_l\).
Using \((X_j)_{li}=\overline{(X_j)_{il}}\) and summing over ordered pairs gives precisely \(2ne_n\).
The second gauge uses the marked law in these new coordinates.
Its squared phases differ by \(o(1)\) from a common unit scalar, possibly varying with \(n\), outside \(o(n)\) sites.
The same calculation still gives \(o(n)\), since the exceptional pairs contribute at most \(O(1/n)\) each.
Both conjugations are deterministic and preserve the determinant and the array hypotheses.
Only the strict uppers enter this approximation.
The two signed results apply after this same gauge with least rank \(r\ge2\), including zero approximation error and unrestricted diagonal signs.
The auxiliary principal changes belong to their constructions and require no extra original invertibility.
Filling omitted sizes before the second gauge by the prescribed real or imaginary signs gives zero signed error there and leaves the original joint law on the retained sizes intact.

For noisy blocks the auxiliary GUE distance is \(g(1-1/n)\) when the sign set is nonempty and infinite otherwise, with \(g\) active colors.
One regular evaluation is enough to witness eventual field invertibility by the fixed-law theorem, since strict expansion excludes shrinkage and the Gaussian upper laws exclude the parity obstruction.
The separated comparison and the algebraic determinant bound then give finite local norms of the free function on all sheets.
For any previously admissible center the change to the specified mean is bounded by the unit-disk \(L^1\) error of the sheet maximum divided by the disk area.
The new center is measurable in the single sample.
The field determinant has finitely many coefficient coordinates at each size, and the free logarithm is measurable by truncation on each regular patch.

Integer radii and integer exponents suffice by restriction and Hölder's inequality.
For a fixed violation tolerance, almost surely only finitely many violations occur at \(e_n\ge1/k\) for each \(k\).
On an event of infinitely many violations the probability of missing all violations at \(e_n<1/k\) past a fixed start tends to zero as the interval end increases, counting only paths in that event.
Successive deterministic intervals with summable miss probabilities therefore give a deterministic subsequence with \(e_n\to0\) and infinitely many violations on almost every such path.
This contradicts the small-distance result if the event has positive probability.
No independence between sizes enters this argument.

### Factorization and the root probabilities

Free injectivity excludes a shrunk subspace of \(Q\) by trace dimension.
The fixed-law input gives finite free logarithm and Hermitian witnesses in every sufficiently large size by auxiliary GUE evaluation.
For \(h=0\) the denominator determinant is one and its weighted log term is zero.
Otherwise the affiliated logarithm rules put the inverse and the Schur complement in the class with finite positive log part.
The two Schur shears have determinant one by multiplicativity and unitary conjugacy to their inverses.
The normalized corner weights are consequently \(m,h,m+h\) in (5).

At a witness the coefficient of degree \(mn\) is \((-1)^{mn}\det Q(W)\ne0\), so the two-sided flag applies over one finite extension.
Taking auxiliary determinant limits at each fixed regular evaluation gives the deterministic free block identity there.
This requires no intersection of random events over the levels.
For the original samples the triangular determinant product is algebraic, and a nonzero product ensures all block determinants are nonzero in the field.
Intersecting the finitely many block conclusions and canceling the common basis factors gives exactly the scalar \(h\,l(Q(s))+\sum_\alpha b_{\alpha,n}\) up to the local errors.

The finite roots retain weight \(1/(mn)\) even after a degree drop.
Subtracting the log modulus of the actual leading coefficient divided by \(n\) leaves \(mU_{\nu_n}\), including zero finite mass in degree zero.
Testing against \(\Delta f\) kills all constants and gives \(2\pi m\int f\,d(\nu_n|_{\mathbb C}-\mu)\to0\) for every smooth compactly supported \(f\) on the same event.
Since the finite masses are at most one, approximation and compact cutoffs against the probability \(\mu\) give tightness and force the missing mass to vanish.
This gives the spherical and reassigned planar conclusions.
The Schur identity specializes them to exact evaluations without division by a success probability.
For a matrix polynomial the word chains are summed entry by entry with the negative coefficients at the output ports.
Their upper triangular denominators have unit determinant and bounded free inverses, including in the presence of repeated or nilpotent output blocks.

### Noise and potential modes

For each deterministic positive sequence, the two real input multipliers have squares summing to one, so the independent combination preserves centering and variance in the strict upper triangle and independence within a size.
Where the perturbed entry exceeds \(\eta\) in modulus, the larger original modulus exceeds \(\eta/2\) and its square bounds a quarter of the perturbed squared modulus.
The diagonal minimum inequality and the Gaussian tails give both array assumptions even for unbounded sequences of noise parameters.
The perturbed laws have densities, so the nonzero denominator polynomial on the Hermitian space vanishes with probability zero in every sufficiently large size.
The probability-one assertion is for each fixed sequence.

At a fixed such size, exactness at countably many positive rational parameters tending to zero excludes an identically zero analytic denominator and numerator.
The first nonzero homogeneous Taylor coefficient is measurable and projective factorization is continuous in the nonzero class, also for collisions and roots at infinity.
The deterministic approximation with failure probabilities below \(n^{-3}\) transfers convergence by the first Borel–Cantelli lemma in every coupling.
The constant Taylor coefficient proves agreement wherever the original numerator is nonzero.
For the conditional mean given the input at that size, fresh Gaussian tuples independent of the whole input sequence give the same one-size conditional kernel.
Fubini and bounded convergence on a countable dense family of spherical tests then give one almost-sure event for these means.
The absence of limiting mass at infinity permits the planar cutoffs, and bounded tests give convergence of the mean measures.

The centered kernel extends continuously by zero at infinity into each disk \(L^v\), by translation continuity at finite centers and uniform decay for distant centers.
On the sphere one can approximate this map uniformly by finite sums of fixed vectors times continuous scalar functions, using a partition of unity.
This gives norm convergence and a uniform bound on the errors, hence convergence in every positive moment.
On a disk \(D\) of positive radius the norm of the constant correction is \(|D|^{1/v}|\ell(\nu_n)-\ell(\mu)|\).
The two triangle inequalities give the claimed equivalences, also with the success indicator and for moments below one by subadditivity.
Bounded average raw diagonal second moments imply the diagonal truncation condition.
The polynomial weak limit has compact support because \(P(s)\) is bounded, so the cited moment theorem applies in positive degree.
Degree zero gives equality.
The diagonal spike contributes at least one to the finite positive log moment by the Rayleigh quotient, strictly above the free bound \(\log 2\), while its diagonal truncation cost is \(1/n\).

### Uniform summability

The upper part of \(\Gamma_n\) for each color bounds its tail average times \(\min(1,\eta^2)\) from below and is bounded above by \(\eta^2\) plus the tail average.
Thus the qualitative hypotheses are exactly \(\Gamma_n\to0\).
For any sequence of these laws, independence of whole sizes can be chosen for the summability test because every indicated error has a one-size version, including the fixed sheet mean and the conditional Gaussian average.
The second Borel–Cantelli lemma forces summability at every fixed tolerance.
If all positive truncation thresholds failed, the disjoint intervals with \(\delta=1/k\) would yield a single violating sequence by taking at least half the positive suprema.
The sign filler has \(\Gamma_n=d/n\), so gaps and zero suprema pose no obstruction.
A deterministic noise parameter can be selected with the law at each size.
The supremum is outside the probability and gives no simultaneous assertion over a continuum of parameters on one sample.

The same argument applies to the weak error in the finite-experiment criterion because it vanishes along every sequence with the indicated weak convergence.
Restricting to finite experiments can only decrease each supremum.
One can shrink the truncation threshold to a positive rational.
The residual conclusion uses the prescribed eliminated sites, logarithmic cutoff and unit mean in the cited series, separately on each original event.
It follows from the all-couplings equivalence for those fixed laws.
The diagonal spike rules out extending the uniform assertion to ordinary potentials under bare diagonal truncation.

### Source scope

I found the direct mathematical inputs identified at the cited scopes.
For the affiliated identities I checked the recorded Haagerup–Schultz author-edition statements on pp. 3–8 against the finite tracial amplifications here, including the positive logarithm condition, multiplicativity and Theorem 2.7.
I used these established results at statement and applicability depth without re-auditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Brown limits](../../claims/Yin_C_F0592_v1.md#statement) | All stated input assumptions, event domains, weak and potential modes, means and spike example. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_F0592_v1.md#uniform) | The one-size suprema, finite experiments and projected residual series. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0592_v1.md#strict) | Field-invertible sizes, common scalar and all local norms of the sheet maximum. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0592_v1.md#argument) | Whole argument, including exhaustive sign cases, both coordinate changes, centering and deterministic subsequences. |
| [Finding](#finding) | [Root comparison](../../claims/Yin_C_F0592_v1.md#assembly) | Joint field flag, free and finite identities, degree loss, tightness and matrix word chains. |
| [Finding](#finding) | [Regularizations](../../claims/Yin_C_F0592_v1.md#regularization) | Positive deterministic sequences, Taylor selection, agreement and conditional averaging. |
| [Finding](#finding) | [Modes and summability](../../claims/Yin_C_F0592_v1.md#modes) | Disk estimates, scalar equivalences, uniform summability and the residual criterion. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variance and normalization of the two truncation conditions. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Sufficiency, unrestricted coupling and the scope of the diagonal example. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix polynomials and the weak comparison domains in the three denominator classes. |
| [Finding](#finding) | [Affine model](../../claims/Yin_C_F0418_v6.md#statement) | Fixed affine data, injective free denominator and meaning of the exact event. |
| [Finding](#finding) | [Generic evaluation](../../claims/Yin_C_F0418_v6.md#generic) | Hermitian witnesses, common algebraic flag, normalized free identities and auxiliary evaluation scope. |
| [Finding](#finding) | [Noise](../../claims/Yin_C_F0418_v6.md#limits) | Perturbed array and density argument at positive deterministic parameters. |
| [Finding](#finding) | [Projective convention](../../claims/Yin_C_F0418_v5.md#projective) | Homogeneous form, measurability and continuity of unordered projective roots. |
| [Finding](#finding) | [Truncations](../../claims/Yin_C_F0543_v1.md#statement) | Raw and normalized units, tail comparisons and finite experiment class. |
| [Finding](#finding) | [Finite experiments](../../claims/Yin_C_F0543_v1.md#summability) | Weak summability equivalence at rational tolerances on the indicated domains. |
| [Finding](#finding) | [Finite weak tests](../../claims/Yin_C_F0543_v1.md#target) | Convergence to the planar target, including the compact support argument for bounded polynomials. |
| [Finding](#finding) | [Residual series](../../claims/Yin_C_F0510_v1.md#statement) | Site-only choice, specified cutoff, fixed sheet mean and equivalence in (2) for the two events. |
| [Finding](#finding) | [Denominator convention](../../claims/Yin_C_F0510_v1.md#comparison) | Zero-size term and compatibility of the common sheet. |
| [Finding](#finding) | [Taylor approximation](../../claims/Yin_C_F0510_v1.md#noise) | One-size deterministic parameter choice and summable transfer. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Strictness, active coefficients and transpose signs. |
| [Finding](#finding) | [Two-sided flag](../../claims/Yin_C_F0424_v1.md#flag) | One finite witness and strict diagonal blocks over the common extension. |
| [Finding](#finding) | [Rank one](../../claims/Yin_C_F0560_v1.md#statement) | Any active rank one, arbitrary input laws and sheet-uniform centered conclusion. |
| [Finding](#finding) | [Sign distance](../../claims/Yin_C_F0561_v1.md#statement) | Both common transpose types and orientation of the pseudovariance phases. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0571_v1.md#statement) | The separated alternative on deterministic subsequences, including auxiliary GUE. |
| [Finding](#finding) | [Channel changes](../../claims/Yin_C_F0526_v1.md#strict) | Only the equality of the weighted log determinant corrections. |
| [Finding](#finding) | [Site gauge](../../claims/Yin_C_F0584_v1.md#phase) | Deterministic marked-law choice and preservation of mean-square approximation. |
| [Finding](#finding) | [Signed preparation](../../claims/Yin_C_F0586_v1.md#statement) | Marked coordinates, active colors, diagonal scope and gauge order. |
| [Finding](#finding) | [Positive sign](../../claims/Yin_C_F0587_v1.md#statement) | Hypotheses for (5) and the resulting centered logarithmic limit. |
| [Finding](#finding) | [Negative sign](../../claims/Yin_C_F0589_v1.md#statement) | Same least rank and gauge conventions, and comparison on all field-invertible sizes. |
| [Finding](#finding) | [Algebraic logarithms](../../claims/Yin_C_F0506_v1.md#statement) | Local integrability of nonzero field determinants with sheet maximum. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | Finite free logarithm and eventual invertibility at fixed evaluations of auxiliary GUE. |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_F0557_v1.md#argument) | Deterministic extraction on a positive probability event without size independence. |
| [Finding](#finding) | [Root identity](../../claims/Yin_C_F0517_v1.md#proof) | Actual leading coefficient, distributional Laplacian and tightness. |
| [Finding](#finding) | [Conditional means](../../claims/Yin_C_F0517_v1.md#perturbations) | Independent enlargement and one-size conditional kernels. |
| [Finding](#finding) | [Affiliated Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Determinant class, shear factors and normalized trace weights. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0394_v1.md#planar) | Entrywise direct sum, order of letters and unit upper triangular denominator. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Continuity, behavior at infinity and positive log correction. |
| [Finding](#finding) | [Polynomial moments](../../claims/Yin_C_F0393_v1.md#statement) | Weak convergence hypothesis, diagonal bound, compact target and all finite positive moments. |
| [Finding](#finding) | [HS07 logarithmic class](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Recorded inverse, ring and determinant identities in the applicable matrix amplifications. |
| [Finding](#finding) | [HS07 Brown measure](../literature/HS07/Yin_U002.md#hs07-u002) | Recorded Theorem 2.7 for operators with finite positive log part. |
