---
author: Yin
---

# Independent review of the logarithmic cutoff for the Moore–Penrose middle inverse

## Finding

On 2026-12-26T15:05 UTC I reviewed the [candidate of 2026-12-26T14:57](../../claims/Yin_C_F0623_v1.md#decision-logarithmic-candidate) for Yin as an isolated agent with no role in its development.
This was an initial review of the whole statement and proof, including (4), (10), (13), (22), the choice of omissions and the centered comparison.
I used the fixed candidate, its listed mathematical inputs at the scopes below, the indicated rational question and the applicable rules.
I received no proof-development discussion, defense or earlier review finding.

**Verdict.** The proof establishes the claim with its stated quantifiers.
I found no mathematical gap requiring repair.
The denominator may be singular, with no bound on the norm of its Moore–Penrose inverse and no rate required for its almost sure sublinear nullity.
For the nonconstant strict block the comparison still requires control of the oscillation of the first logarithmically many terms.
This finding gives no completion verdict for the rational question.

### The restored row

Freeze the data independent of the fresh entries, and assign zero coefficients on unused coordinates.
The scalar concentration estimate applies separately to each color on the zero-diagonal model, also after reflection, since centering, the absolute second moments and the tail tests are unchanged.
Thus no log moment of the original diagonal is used.
The hypotheses of (3) allow the orthogonal projection off the entire range of the base matrix, of dimension at most \(D_0\).

On a successful cube the selected \(r_0\) nuisance columns at any corner either span all nuisance images there or have zero exterior product.
In the first case adding a nuisance vector to the leading input leaves the product unchanged and permits a first image of norm at most \(u\).
The maximal volume therefore bounds every tested determinant by \(uV\), including \(r_0=0\) with \(V=1\).
After the base orthogonalization the leading column and the last row in the scalar determinant are both zero at the base.
Only their intersection contributes to the first derivative, with cofactor of modulus \(V>0\).
The detector can be chosen in the span of at most \(m_0\) projected differences by the Gaussian lower tails and a norm bound, uniformly in the dimension of \(E\).
Zero projected differences already satisfy (5).
In the Boolean estimate the quadratic dimension and initial deletion count are zero, the number of linear forms is at most \((r_0+1)^2\le D_0^2\), and the degree is at most \(D_0\).
There are no excluded linear forms and some coordinate survives.
Dividing its derivative bound by \(V\) proves (5) without a condition number loss.

For each fixed orientation and column list, the base entries have the original product law for every grouping, even for different laws at different sites.
Consequently one may condition on the base entries, form \(a\) there and count the sites of (3) by sampling without replacement.
One color has order \(n\) qualifying coefficients in the designated group except with probability \(o(1)\).
Given that group and the base, the unused entries still have their product law and the subtracted entries contribute a translation.
The vector concentration bound at radius \(Cu\) is then \(O(\sqrt{Cu/b}+\eta_n)\).
The finite union is over all possible choices without conditioning on their optimality or on cube success.
The lower bound \(p_0^{2^{m_0}}\) for success at all corners thus gives (4).

### The middle inverse and source restrictions

For \(c=(x,y)\), \(f=(f_1,f_2)\), equation (1) gives \(y=Q^\dagger(f_2-Bx)\) and \((R-z)x=f_1-CQ^\dagger f_2\).
The error in the denominator equation is in \(L\) and \(y\in K^\perp=\operatorname{ran}Q^*\), so the two auxiliary lifts exist.
Pairing right and adjoint solutions gives the adjoint middle map.
In particular \(r\in L\) and \(u'\in K\) in (7).
The rank limit for the injective free pencil gives \(k=o(n)\) in each allowed coupling.
For example, one can bound the tail supremum of the required upper cutoff divided by \(n\), including \(h+k\), by \(j^{-2}\) from a deterministic stage onward except with probability \(2^{-j}\).
Taking \(s_n=\lceil n/j\rceil\) on the successive stages, delayed also for \(s_n/\log n\to\infty\), gives the required domination almost surely.
The separate stages for the ordinary estimates can then start late enough that \(s_n=o(m_n)\).

Use the centered circular Gaussians of the stated GUE implementation and choose the kernel bases from the determining projections alone, in orthonormal coordinates on each rank stratum.
Conditionally on the original arrays the two masks are fixed.
The covariance on the ordinary rows is scalar and both \(X,Y\) contain all omitted axes.
Hence the complementary projections of the Gaussian matrices are independent of the determining projections, and the isometric restrictions preserve their Gaussian laws.
Each loses at most \(pqk\) dimensions.
For leading right directions \(V_d\) of \(Z_z\), the inequality \(Z_z^*Z_z\ge s_d(Z_z)^2 V_d V_d^*\) gives the first stretch comparison after multiplying by \(S^*,S\).
Use the analogous inequality for \((Z_z S)(Z_z S)^*\) with the independent \(T_1\).
The two net bounds each cost a factor \(c\sqrt{s_n/n}\), simultaneously down to each smaller \(d\), with zero singular values automatic.
This proves (6).

The range identities for \(\mathcal D\) use separate copies for each output channel and each physical component of \(K,L\).
Solvability of \(Q_b^*\xi=\mathcal D^*S_0a\) and \(Q_b\zeta=\mathcal D^*T_0b\) imposes the two required source restrictions because the sources vanish on \(T\).
The orthogonal complement of \(T_0^*\mathcal L^p\) is \(\ker(\pi_X T_0)\), and that of \(S_0^*\mathcal K^p\) is \(\ker(\pi_Y S_0)\).
Linear least-squares choices of \(w,\widetilde w\) therefore give the isometries in (8) from the singular vectors divided by their singular values.
No estimate on the norm of an auxiliary lift enters here.

### The amplified action and the repeated quotient

A common Hermitian substitution making \(Q\) invertible also makes \(Q^*\) invertible and gives a nonzero leading determinant coefficient for \(M_z\).
For the formal transpose one may transpose the substitution.
The invertible substitution rules out dimension decrease over the algebraic closure of \(\mathbb C(z)\).
A proper equality pair for the middle there would specialize outside finitely many levels via bases over a finite extension, contradicting strict expansion.
The amplified flag test thus applies to the middle and to the constant simple factors.
An isomorphism of their actions would commute with all \(I\otimes E\).
The corresponding output transformation intertwines the coefficients tensored with every matrix unit and hence commutes with the same units on the spanning coefficient images.
Both transformations would be channel transformations, with invertibility descending by the nonzero determinant test on the linear solution space.
This is excluded by the hypothesis.
Simultaneous interpolation on bases in one representative of each simple type and linear elimination on a finite set of words give the stated prescriptions over \(\mathbb C(z)\).

The noise generators on the middle have zero joint kernel by strict expansion and activity.
Their stacked left inverse gives the identity as a sum of left multiples, with the multipliers chosen to vanish on the constant simple factors.
Each word in this sum has a noise generator on the right.
Taking powers kills the full constant diagonal blocks by their finite flags.
Squaring the resulting triangular matrix replaces the lower left block by \(F_u F_r\), giving exactly \(\iota\pi\).
Since \(\pi B\iota=B_{\rm mid}\), arbitrary middle maps can be realized with as many noise factors as needed.

More explicitly, let \(W,V\) be the current output and input row spaces, with copies and auxiliary coordinates understood.
At each stage \(WU=V\) by inclusion, invertibility and equality of dimensions.
Thus \(V\) is stable under every generator in (11).
For the induced coefficient maps \(L_j\) and \(K_0=\bigcap_{j>0}\ker L_j\), the next input rows are the annihilator of \(K_0\), precisely the span obtained from \(V\) by the noise generators.
The next output rows annihilate \(L_0 K_0\), of dimension \(\dim K_0\) by the invertible substitution.
The inclusions and equal dimensions persist, proving stability again.
Drift letters preserve the current space and each noise letter advances to the next one until the final quotient.
Hence the trace rows multiplied by \(ABA\) survive all removals.
Taking \(B_{\rm mid}=(v_c\otimes e_1)(e_j^{\mathsf T}\otimes e_1^{\mathsf T})\) and restricting both auxiliary coordinates to the first gives \(\rho(v)(c+E_r r)_j\).
The coordinates of these rows are fixed rational functions, uniformly bounded on the stated regular compacts, independently of \(\rho\).
The transposed construction on conjugated vectors exchanges \(r\) with \(u'\).
The couplings \(-J,-P\) occur only in the drift, so the two lifts give exactly (12).

### Uniform exterior and observation estimates

Condition first on all original inputs for the exterior estimate.
For a fixed test set write \(h_1\) for the original contribution on the tested rows from \(F_1\).
Minimizing over the entire remaining input gives \(\|P_I(h_1+G_I a)\|^2\) for any added source coefficients \(a\).
The high singular ranges of the restricted zero-diagonal matrices together cost at most \(|I|/8\) dimensions at each fixed stage, since row and column restrictions only decrease singular values.
The remaining concatenation has norm at most \(3\sqrt g\).
Removing also \(\mathcal E\) of dimension at most \(g|F_1|\le |I|/8\) leaves at least \(|I|/2\) singular values of \(\pi_{\mathcal E^\perp}P_I\) bounded below uniformly.
The upper and lower Gaussian bounds therefore imply
\[
 \|P_I G_I a\|\le C\|\pi_{\mathcal E^\perp}P_I G_I a\|
             \le C\|P_I(h_1+G_I a)\|.
\]
The triangle inequality now controls \(\|P_I h_1\|\), whose square is exactly the original minimum.
This comparison sums over columns before using the original stacked exterior bound, so it preserves its site order statistic.
It allows arbitrary coefficients chosen from the data.

There are \(2ps_n=o(|I|)\) Gaussian columns at these stages.
Choose \(\xi_*\) small for the second range, then for each \(\sigma\) take \(\theta\) small enough that the first range entropy \(O(\theta\log(1/\theta))\) is below the available constant times \(\sigma\).
The second range has a fixed positive row fraction and entropy \(O(\xi_*\log(1/\xi_*))\).
There is no count over the already fixed \(T\).
Starting the stages sufficiently late gives summable failures while preserving \(\theta(1+c_\sigma^{-1})\to0\).
Conjugation supplies the other orientation.

The forcing of the final quotient on \(O\) is in the omitted ranges and source columns.
After subtracting it, bounded drift and ordinary diagonals cost at most a constant times \(f(l)\) in squared norm off the largest \(l\) sites.
Uniform joint injectivity of the final noise maps gives the lower bound \(c\,c_l l u_l^2\), proving (15).
At \(l_0\) the vanishing constraints cost at most \(p l_0\) dimensions on the coordinates in (10).
On the remaining combinations \(T_1^*\) kills \(E_r r\) and sees the isometry in (8), using only \(O\).
The conjugated left test uses \(\overline S^*\) and kills the corresponding image of \(\overline{u'}\).
Summing the squared stretches and using the bounded source norms proves (16).
The harmonic sums starting at \(l_0+1\ge d/(4p)\) give (17) with the larger coefficient confined to the first range.

For (18) the finite maps from the smallest equal pair have the positive weighted gain and trivial intersection of the common noise kernel with the observation kernel.
The projection at unobserved sites loses only that noise kernel, whose drift image is projected away.
The finite noise row span gives the first rational quotient and hence determines the last one by uniformly bounded maps.
The first output can be canceled exactly with free omitted columns.
Indeed the first \(s_n\) sites are omitted, so the \(2p\) independent GUE rectangles on \(O\) have exactly the required conditional source law.
Adding zero ordinary coefficients for these colors leaves the gain and noise kernel unchanged.
The omitted-column proof includes their free inputs in the small set of old columns and gives the vector exclusion simultaneously for all allowed masks and observation sets before its inverse estimate.
With a fixed observed fraction inside \(J_0\) this gives (18) by homogeneity.
No estimate of an inverse on exceptional sites is needed.

If (13) fails with \(\rho(v)\ne0\), there are enough small sites for \(J_0\).
For a standard complex Gaussian combination each squared site norm has second moment at most twice its squared mean.
The probability of exceeding a quarter of its mean is at least \(9/32\) for each large block.
The expected count and its deterministic upper bound give a fixed positive probability of at least \(\xi_* n/16\) successes without site independence.
Markov's inequality then permits the simultaneous observation bound in the candidate.
By (18) this forces \(f(\lfloor\xi_*n\rfloor)\le n C_3^2 e^{-t/2}|\rho(v)|^2\).
In (14) the first logarithm absorbs \(\log(n/d')\) and the harmonic sum over the larger indices, and the second absorbs the remaining exponent of (17).
Increasing the constants gives a contradiction.
For \(\rho(v)=0\) the nonnegative threshold test holds on all eligible sites.

### Reverse exposure and the area conclusion

The choice of \(T\) uses only diagonals and edges meeting the reserved interval.
After also revealing edges meeting \(T\) and the independent source data, the edges inside \(O\setminus A_{\rm res}\) retain their original product law.
In particular this conditioning does not include \(k\), kernel bases, restricted source choices, visibility or a choice of successful frame.
For a prescribed prefix the space of pairs and norm (20) use only the principal data and the original source matrices.
The positive \(\epsilon\) makes this a norm even when the principal equations have arbitrary nullity.

Testing the left equation on the zero extension and subtracting the restricted right equation gives the term \(-(c'_I+\mathcal D\widetilde w_I)^*S_{0,I}a\) on the right.
Completing it to the full inner product gives exactly the correction on the left of (21), since all earlier left sites vanish.
The two terms on the right of (21) cost at most \(2e^{-t}\) on the unit ball of (20).
The correction is a fixed linear map of the variable row and requires no bound on \(\widetilde w_i\).
By (12) and (13) the left combinations give at least \(\beta n/2\) good choices at every step and allow normalization by \(\lambda\) at cost \(O(1/b_t)\).

Vanishing through the current site and annihilating the prescribed dual subspace cost at most \(D_0\lfloor d/(4D_0)\rfloor+D_0\le d/2\) for large \(n\).
The surviving unit combinations solve the principal test and have norm at most \(\sqrt3\) in (20).
For every \(\lambda(\rho)=1\), (13) for \(\rho\mathcal H_{j_*}\) gives \(\beta n\) sites, all fresh since the deleted sites vanish.
Evaluation on these combinations kills the prescribed dual subspace, proving (3) with \(b=b_t/\sqrt3\).
Although full frames imply this condition, the condition itself is determined before exposing the current row.
The ratio \(u/b\) in (4) is \(O(e^{-t/2})\).
Hence each fixed list passes both tests with probability at most \((\beta/4)^r\) for \(r=\lfloor d/(4D_0)\rfloor\), by restoring in reverse and exposing each unordered edge once.
Comparing expected counts with \((\beta n/2)^r\) on a violation gives \(2^{-r}\).
The frame events increase as \(\epsilon\downarrow0\), so the uniform bound passes to unrestricted finite frames.

The geometric sum above \(C_0\log n\) is \(O(n^{-12})\) for \(C_0\) sufficiently large depending only on \(D_0\).
One integrates the restoration events intersected with the simultaneous estimates and the failures of (6) intersected with its dimension condition.
The latter cost \(Ce^{-cs_n}\), and singular levels have zero area on each sample.
The finite tests are measurable on rank strata.
Markov's inequality at area \(n^{-2}\) gives a summable bound.
The common sample estimates and the dimension condition hold eventually almost surely, the latter by the deterministic domination alone.
The violation area for (22) depends only on the original sample, so the conclusion descends from the Gaussian extension.
Summing to the prescribed sublinear cutoff costs \(o(1)\) after normalization by integrability of \(\log(1/x)\) at zero and \(C'_n m_n/n\to0\).
The cutoff can include \(\lceil C_0\log n\rceil+2\) even if (2) is empty.

Finally enlarge the two spaces by \(P^*K,JL\) respectively.
They still have total dimension \(o(n)\), and compression decreases the ordered singular values.
This compression agrees with that of the inverse of the affine \(N_z\) in the middle-inverse calculation.
The spaces are level independent, so the two inverse sums with cutoffs \(\max(h+k,\lceil C_0\log n\rceil)\) and \(\lceil C_0\log n\rceil\) satisfy the centered exponential bounds.
Their normalized difference tends to zero in area on disks by regular compact exhaustion and (2).
The norm criterion gives convergence of that difference in every finite local power, which justifies the reduced oscillation test.

### Source scope

I checked the applicability of the fixed proved inputs below and their indicated arguments, including the use of the vector estimate before inverse recovery.
For the external facts I used the recorded source identifications of [Bai, Cui and Hu, arXiv v2, Section 4.1, (4.8)](../literature/BCH24/Yin_U001.md#bch24-u001) for independent complex summands and [Coste, October 2002, Theorem 2.6, p. 28](../literature/Cos00/readme.md#ordered-real-field) for first-order tests with real parameters.
The fixed thresholds are numerical parameters and the complex equations split into real equations on the regular strata.
I found no missing substantive source at the reviewed interfaces.
I did not re-audit the original external proofs or the entire earlier chains of the fixed inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0623_v1.md#statement) | All assumptions, (2), (22), arbitrary given sublinear cutoff, intermediate assertions and centered comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0623_v1.md#argument) | Whole argument from (3) through (22), including the unrestricted restored row estimate (4). |
| [Finding](#finding) | [Source equations](../../claims/Yin_C_F0623_v1.md#certificates) | Conditional Gaussian compression and both singular frames, (6)–(8). |
| [Finding](#finding) | [Middle observation](../../claims/Yin_C_F0623_v1.md#active) | Amplified algebra, repeated quotients, lifts on both sides and pairing, (9)–(12). |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0623_v1.md#spread) | Both masks, uniform exterior extension, finite vector test and (13)–(18). |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0623_v1.md#deletion) | Equations (19)–(22), independence, counts, area and summation. |
| [Finding](#finding) | [Array model](../../claims/Yin_C_F0592_v1.md#statement) | Normalization, independence within each size, qualitative tails and arbitrary coupling. |
| [Finding](#finding) | [Middle inverse](../../claims/Yin_C_F0621_v1.md#border) | Projected equation, adjoint and affine inverse representation. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Channel dimension and active noise assumptions. |
| [Finding](#finding) | [Rank limit](../../claims/Yin_C_F0477_v1.md#arrays) | Almost sure sublinear nullity for the free-injective denominator. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0621_v1.md#statement) | Strict-block cutoff, admissible enlargements, required spaces and oscillation criterion. |
| [Finding](#finding) | [Algebraic area bounds](../../claims/Yin_C_F0508_v1.md#algebraic) | Centered exponential estimates on both compressed inverse sums. |
| [Finding](#finding) | [Norm criterion](../../claims/Yin_C_F0506_v1.md#limit) | Convergence of the difference from area measure to finite local powers. |
| [Finding](#finding) | [Constant case](../../claims/Yin_C_F0621_v1.md#constant) | Separate weak convergence result and its hypothesis. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of progress for finite pseudoinverse evaluation at a free-injective denominator. |
| [Finding](#finding) | [Vector concentration](../../claims/Yin_C_F0399_v1.md#exterior) | Independent Gaussian scalar test, translations and resampled cube probability. |
| [Finding](#finding) | [Scalar concentration](../../claims/Yin_C_F0398_v1.md#proof) | Equation (6) on good rows of each zero-diagonal color in either orientation. |
| [Finding](#finding) | [Boolean derivatives](../../claims/Yin_C_F0570_v1.md#statement) | Equation (1) without quadratic forms or initial deletions, uniformly in the linear forms. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Information determining the omissions, two ranges of (4) and summable schedules. |
| [Finding](#finding) | [Smallest pair](../../claims/Yin_C_F0622_v1.md#argument) | Trace observation, finite equations and weighted gain for the two site types. |
| [Finding](#finding) | [Noise quotient](../../claims/Yin_C_F0622_v1.md#reconstruct) | Evaluation on the noise span and repeated removal of common kernels. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0418_v6.md#generic) | One Hermitian evaluation for the constant blocks and generic numerator. |
| [Finding](#finding) | [Amplified flag](../../claims/Yin_C_F0424_v1.md#flag) | Irreducibility of the actions with all matrix units. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0490_v1.md#density) | Simultaneous prescription on inequivalent simple factors. |
| [Finding](#finding) | [Kernel test](../../claims/Yin_C_F0424_v1.md#pairs) | Trivial joint noise kernel on the strict active block and its transpose. |
| [Finding](#finding) | [High singular ranges](../../claims/Yin_C_F0399_v1.md#proof) | Count above 3 for each zero-diagonal color and restriction. |
| [Finding](#finding) | [Mass recurrence](../../claims/Yin_C_F0416_v1.md#visibility) | Equation (7) and two ranges of the harmonic sum with the new initial mass. |
| [Finding](#finding) | [Two-type estimate](../../claims/Yin_C_F0494_v1.md#statement) | Simultaneous vector test (2) at a fixed positive site fraction. |
| [Finding](#finding) | [Free columns](../../claims/Yin_C_F0495_v1.md#omissions) | Vector exclusion with unrestricted old columns, including additional Gaussian colors. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_F0495_v1.md#lift) | First-output cancellation and scalar observation before the last inverse. |
| [Finding](#finding) | [List count](../../claims/Yin_C_F0416_v1.md#deletion) | Reverse exposure at prescribed prefixes and expectation bound. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Quantified finite-dimensional tests with fixed numerical thresholds. |
