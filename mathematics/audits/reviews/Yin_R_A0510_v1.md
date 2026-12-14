---
author: Yin
---

# Independent review of exponentially small singular values in cyclic extensions

## Finding

At 2026-12-14T06:17 UTC I independently reviewed for Yin the entire [C565 v1 candidate](../../claims/Yin_C_A0565_v1.md#decision-initial) dated 2026-12-14T06:12 UTC.
The reviewed unfiltered Git blob hash is `e9c4ad3b5b376630e907b2021ee60a0eb438e983`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and scope without the development dialogue, author defenses or prior findings on the proof.
During the review the developer moved the display tags of (3), (6) and (11).
Reversing just these moves in memory reproduced the initially assigned hash `cc4c15747204883b48d6e5ea9b112e1ef7438516`.
I formed my findings from the candidate and mathematical inputs before consulting the supporting project reviews.

The proof establishes (1)–(7) with the stated trace conventions, including the finite bounds and the example with finite costs at every fixed length.
I found no unresolved dependency for these assertions.
For the group trace the implication from either obstruction in (5) permits a change of group.
The example uses a different trace and leaves the individual and uniform questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Singular values and Brown measures

Right continuity of the strict distribution tail gives the singular law on the whole input interval, including any terminal mass at zero.
Integration through the rank omits that mass, while integration through the input trace includes it.
I checked the weak inequality in FK86, Proposition 2.2 on printed p. 274, and the definition of \(\Lambda_a\), condition (5) and Theorem 4.2(ii) on printed p. 286 for (8).
Bounded inputs satisfy the first alternative of (5).
Their positive logarithms are bounded above, so taking logarithms of the product estimate permits zero determinants, and \(a=0\) holds directly.

Orthogonal projection into the corresponding strict upper spectral space of the original map is injective on the strict upper spectral space of a compression by the norm inequality.
Intersection with the kernel of a rank perturbation first costs at most its rank.
An operator norm perturbation of size \(\delta\) instead lowers the strict threshold by at most \(\delta\), giving the two inequalities for the difference of the singular numbers by exchange of the maps.
The logarithms capped below thus give continuous integrals in norm, whose decreasing limit is upper semicontinuous.

In the tracial free product choose powers of the first circle unitary as its letters in the reduced words.
Each word containing another factor has two outer circle exponents, possibly zero.
Conjugation shifts these by \(n,-n\), so their inner products against any fixed such word eventually vanish.
Density extends the weak limit to the orthogonal complement of the circle space.
The component there of any central vector is fixed, hence zero.
The two circle spaces intersect in the scalar vectors, and the resulting finite factor contains a diffuse circle.
The finitely generated coefficient algebra suffices throughout this embedding.

I checked the Brown potential and uniqueness in HS07, Theorem 2.7, and the invariant projection, corner conventions and weighted decomposition in HS09, Main Theorem 1.1 and Proposition 6.5.
Every bounded input has finite positive logarithmic integral and lies in the required class.
The potential is unchanged under a trace-preserving inclusion, so uniqueness preserves the Brown measure there.
Multiplying (6.11) of HS09 by the original total trace gives the two inherited measures.
Their concentrations on disjoint Borel sets identify them as the two restrictions, also for the closed cut with boundary mass.
For a trivial projection the whole measure is on one side and the empty corner contributes zero.

### The two bounds for pencils

The two full logarithms of \(D_s^{-1},D_s\) cancel in (9).
The removed logarithms are bounded below by \(0\) and \((N-1)\log s\), respectively.
In the Gram moment of order \(j\) each path travels at most \(2jw\) sites.
On the interior the diagonal trace is the trace at height zero by invariance under \(\alpha\), giving the limiting law of mass \(k\) after division by \(N\).
The common norm bound controls the end sites and permits polynomial approximation.
For the capped logarithm the discarded integral is at least \(h\log\epsilon\).
Thus the upper limit is bounded by \(f(\log s)-h\log s\) for each fixed \(s\) after removing the cap.
Taking the infimum covers \(g(h)=-\infty\).

The unitary factors \(t^{-i},t^j\) turn each nonzero block \(A_{i-j}t^{i-j}\) into \(\alpha^{-i}(A_{i-j})\).
The phase action preserves the crossed product trace, identifying the unperturbed circle mean with \(f\).
When \(T=A+B_0\) is invertible the second factor is \(I+(e^x\omega-1)H\).
The exceptional zero scalar gives the identity, and otherwise its logarithm follows by factoring out the scalar in the potential.
Bounded support controls the positive parts, and the scalar circle mean gives (10) with maximum at least \(e^x/(1+e^x)\).
This proves finiteness and the slope bounds \(0,k\).

For (11), \(T\) maps \(p\) isomorphically to \(p'\) and induces an isomorphism of the quotients.
Since \(Hp=pHp\), both \(B_0=TH\) and \(A=T(I-H)\) respect these decompositions.
On \(E\) one has \(|z|\ge 1/(1+r)\), and on the complement one has \(|1-z|\ge r/(1+r)\).
The potentials therefore give finite ordinary logarithms on the matching spaces, and polar decomposition identifies each pair of input and output corners.
The bounded triangular formula adds the logarithms with their inherited weights.
For every \(x\) the maximum in (10) dominates the term \(e^x|z|\) on \(E\) and \(|1-z|\) elsewhere, with equality at \(x=\log r\).
This gives the infimum in (11).

Removing the last \(p\) input and first \(p'\) output leaves \(N-1\) copies of the first diagonal map and \(N\) copies of the second.
The two height orders are opposite, and each diagonal contribution has exactly its corner trace.
Compression and \(b_1\le b\log M_0\) give (12), also when \(N=1\).
At an interior radius the two cuts give the one-sided slopes by bounded convergence.
Between them the infimum is affine in \(b\), so concavity of the retained logarithm gives the same inequality.
At radius one the strict cut suffices, since further deletion costs at most \(\log M_0\) per unit.
At the other end the slopes tend to \(\beta=\nu_H(\{1\})\), and every intermediate slope has an interior minimizer.
Below \(\beta\) the atom forces the infimum to be \(-\infty\).
For \(b\downarrow\beta\) the retained interval increases to its endpoint, so monotone convergence applies to \(\log M_0-\log\mu_y\).
The infimum is nondecreasing and upper semicontinuous as an infimum of continuous affine functions, proving right continuity even at an infinite loss.
These arguments also cover coincident extreme slopes.

### Perturbations, wider bands and counts

A finite \(g(h)\) forces \(f(0)>-\infty\).
C534 gives full rank on every positive circle and a finite convex nondecreasing mean with slopes at most \(k\) by applying its central formula to \(A,Bt\) with an independent circle.
The polar isometry of \(T\) is unitary by equality of the traces of its initial and final projections.
For nonreal \(\eta\) the lower bound \(|\operatorname{Im}\eta|\) for the modulus of \(|T|+\eta I\) gives the needed inverse.

The regularized trace logarithm differs by a constant from the C468 expression with the affine polynomial divided by \(\sqrt\epsilon\).
The nonnegative mixed derivative gives the circle mean inequality in \(\eta\).
Subtracting from a common upper bound on compact sets permits passage through phase and perturbation averages to the decreasing limit.
On the small circle in (13) the two real points have measure zero.
The sum bound at a nonreal point and the \(j-1\) individual upper errors give each deficit at most \(1/j+(j-1)/j^2\).
The common Lipschitz bound extends convergence from the dense list to every compact interval.

The secant slope from \(x_0\) to zero is at most \(h+(f(0)-g(h))/(-x_0)\).
It is therefore strictly below \(h'\) for sufficiently negative \(x_0\), with strictness preserved along the perturbations.
Convexity excludes every point left of \(x_0\) from lowering the infimum at \(h'\).
Uniform convergence on \([x_0,0]\) now gives convergence of these infima.
At fixed \(N\) norm upper semicontinuity bounds the unperturbed retained integral from below by the upper limit of the perturbed ones.
Only then is \(h'\) decreased to \(h\), using the preceding two continuity arguments.
At \(h=Nk\) the retained integral is zero and \(Ng(h)\le Nk\log M\).
This proves (2) without a uniform bound on the inverses.

Elimination in the larger pencil gives \(x_i=(st)^i x_0\) in order, and the last term contributes \(s^wA_wt^w x_0\).
The same substitution with the truncated shift gives exactly the finite sections.
The auxiliary inverse has \(w-1\) terms of norm at most one.
The elimination factors and their inverses thus have a common bound, and each ordinary logarithm is zero by triangularity.
By (8) each factor costs at most \(h\log C_0\) in either direction at retained mass \(wNk-h\).
At most \(h\) added ones can be exchanged for original singular values, with gain at most \(h\log M\).
The errors vanish after division by \(N\) for fixed \(h\), proving (1) in the wider case.

The maximizers of \(g(h)+hx\) are the supporting slopes at \(x<0\).
For the finite problem each unit removed replaces \(N^{-1}\log u\) by \(x\), so all mass below \(e^{Nx}\) must go, including the kernel, and the mass at equality is optional.
This gives a finite maximum even when the full integral is \(-\infty\).
A fixed test point outside the limiting slope interval eventually lies strictly below the value at the nearer endpoint by (1).
Concavity excludes all maximizers beyond that test point.
This yields (3) without a normalization of the counts, with lower bound zero automatic at zero slope.
For \(U-st\) the scalar circle mean is finite and yields the two disk masses of total scale \(k\), with the boundary included only for the right derivative.

### Angles and powers

C534 gives \(\operatorname{tr}K_{F_N}=d_N\uparrow d\) and a lower bound for \(f(x)-dx\) equal to its limit at \(-\infty\).
In the compression for (4), \(AX\) lands in \(Y\), while \(BtX=Rt\) and \(S\) are injective between the respective matched corners with dense range.
Triangularity gives the sharper finite bound, with an absent first block at \(N=1\) even if \(\mathcal P(R)=-\infty\).
The remaining positive mass has length \(d-d_N\), positive logarithmic part at most \((d-d_N)\log M\) and negative part \(b_N\).
The retained positive part is at most \(Nk\log M\).
Together with (1) and (2) these facts give both directions of (5), the expansion with finite error, divergence for \(g(d)=-\infty\) and the stabilized case.
Subtracting the actual kernel traces from (3) shifts both limiting bounds by \(d\).
With determinant class of both coefficients, the two lower and upper estimates of C534 give exactly the asserted angle equivalence.

For integral group coefficients the same diagonal unitaries give C563 with \(C_0=A,C_1=Bt\) over \(K\rtimes_\alpha\mathbb Z\), or with \(C_1=B\) over \(K\) in the central case.
Equation (5) transfers either failure to unbounded \(L(F_N)/N\).
C563 then applies within the indicated group class.
In the torsion-free case either a section already witnesses divergence or the construction gives divergence on a torsion-free product.

For (6), \(P\) is invariant by passage from the increasing union of kernels to its closure.
On the kernel of \(C\) in \(Q\), vanishing of \((P-P_m)U\) forces membership in \(P_{m+1}\) and hence vanishing of the vector.
The resulting dimension bound by \(\delta_m\) proves injectivity.
The compression to \(Q\) gives \(C^N\), so its ordinary logarithm supplies the lower bound.
In the reverse estimate the summand through \(P\) has rank at most \(\delta_m\) because \(U^mP_m=0\).
The integral on the first \(\delta_m\) units is at most \(\delta_m N\log M_1\).
On the rest the Gram comparison and (8) leave the term \((N-m)J_C(q-\delta_m)\) plus at most \(m(q-\delta_m)\log M_1\).
First taking \(N\) to infinity and then \(m\) to infinity gives the limit by monotone convergence from a constant upper logarithm, even for \(\mathcal P(C)=-\infty\).
When \(q=0\) the retained mass is empty.

The projection onto \(Q\) of \((I-Z_N)U^NQ\) gives \(C^N\).
This proves its injectivity on \(Q\) and the lower bound for \(e_N\), while compression from \(U^N\) gives the upper bound.
The kernel of \(U^N\) lies in \(P\), and the closure of its range contains the range of \(Z_N\).
Removing that output component leaves exactly the closure of the range of \((I-Z_N)U^NQ\), so triangularity adds the two logarithms without subtracting any infinite quantity.
The positive parts are bounded by \(Nk\log M_1\), giving the linear criterion and divergence when \(\mathcal P(C)=-\infty\).
The powers of \(U^*\) have the same singular laws including kernel traces.
Their complementary space is the intersection of the closures of the ranges of the powers of \(U\), invariant under \(U\).
Taking the adjoint of the compression therefore gives the stated restriction with inherited trace.

For \(U-st\) the flags are \(K_{U^n}\), giving \(R=-P\) and \(S=C\) extended by zero.
Division of the circle mean by \(x\) as \(x\) tends to \(-\infty\) gives precisely the atom at zero by bounded convergence.
An atom smaller than \(d\) contradicts the finite upper bound on the limit in C534, and a larger one forces \(\mathcal P(C)=-\infty\).
At equality monotone convergence off zero gives the stated integral.

In (14) the inverse of \(J\) is the negative finite geometric sum in the superdiagonal shift with coefficient \(U\).
Thus the Schur pivot is \(U^N\).
The right shear preserves the range of the middle matrix, so the adjoint kernel used for the left shear is unchanged.
Both shear logarithms vanish.
C347 gives positive signs for the two complementary terms, with \(R_0^{-1}\) on the input kernel and \(L_0^{-*}\) on the adjoint kernel.
In the original height order their graph coordinates are the powers of \(U\) through \(N-1\) in reverse order on the input side and of \(U^*\) in forward order on the output side, including the original vector.
This gives exactly the two Gram sums, also directly for \(N=1\).
Above \(m\max(1,\|V\|)^{2m}\) the Gram spectral space misses \(K_{V^m}\).
After division by \(N\) its contribution to \(h_N(V)\) has upper limit at most \(\operatorname{tr}((\bigvee_nK_{V^n})-K_{V^m})\log\max(1,\|V\|)\).
The rest tends to zero for fixed \(m\), giving the finite nonnegative \(o(N)\) correction.
When \(\mathcal P(C)\) is finite, \(e_N=N\mathcal P(C)+o(N)\).
Comparison with the expansion in (5) gives the claimed formula for \(b_N\), with simultaneous infinite losses allowed.

### The noncanonical trace

The auxiliary Cayley equations in C511 have invertible pivots.
The rectangular diagonal witnesses from its square completion give simultaneous nonzero minors at common multiples of the witness sizes.
The determinant and discriminant for \(S_1+\mathrm i S_2\) are nonzero polynomials by simple invertible diagonal examples.
Hermitian basis coordinates complexify to all matrices, so rational coordinates can meet all these conditions.
The rank-one update in C534 gives a monic polynomial agreeing with \(x^n\) at the \(n\) distinct eigenvalues.
The rank drops by exactly one from full rank, giving a single nilpotent block up to similarity.
Scaling by a positive rational preserves the rank-one difference and the nilpotent type, and only finitely many scales spoil a chosen minor.

Each Hermitian part changes by rank at most two.
The two kernel dimensions for test \(l\) are each at most \(8s_l\), so their coordinate columns cost at most \(16s_l^2\) dimensions.
This leaves a nonzero algebraic \(v\) in the orthogonal complement.
After doubling, the Hermitian perturbations kill \(E\oplus E\) on both sides.
The old kernels persist and the old minors prevent growth for sufficiently small \(|\eta|\).
Since \(X'\) is unchanged on \(\ker Z'\), projection onto the lower output fixes the total rank, including empty diagonal blocks.

In Jordan coordinates the transformed \(vv^*\) need not be positive, but its trace is still \(\|v\|^2\).
The \((1,n)\) entry in (15) sums its diagonal once.
Thus the \(n\)-th power is nonzero for every nonzero perturbation while the \(2n\)-th power vanishes.
The additional word witnesses remain independent after avoiding the finitely many zeros of a minor rational in the scaling parameter.
Consequently evaluation separates complex linear combinations of words.
Each \(w_j\) is positive and \(\sum_j 2w_j\le1/4\), so the remaining scalar block with value \(-1\) at \(g_2\) gives real trace at most \(-1/2\).
This defines a faithful normal tracial state on the product.

Constant ranks on a compact neighborhood bound the positive singular values away from zero for each prescribed test with positive rank.
The costs and weights are therefore fixed before choosing \(\eta_j\).
Summing \(2w_jC_j\) controls the tail for each fixed test, and the finitely many preceding finite matrices contribute finitely.
Only the doubled blocks belong to \(P\), and the extra bound on the invertible blocks gives finite \(\mathcal P(C)\).
Each fixed power has finite graph equations over the represented algebraic ring by the inverse Cayley formulas.
The C516 comparison uses the image of the graph and subtraction of the full kernel under the summed trace, which apply to these matrix products block by block.
Hence \(L(U^m)\) and its direct summand \(L(D^m)\) are finite.
At \(m=n_j\) one positive singular value in the \(2n_j\)-dimensional block contributes at least
\[
  \frac{w_j}{2n_j}\,\frac{4n_j^3}{w_j}=2n_j^2
\]
to \(L(D^{n_j})\), proving (16).

In the size-six pencil only the scalar coefficients are conjugated in the second summand.
The identity \((g_i-1)^{-1}(g_i+1)=-\mathrm i S_i\) gives \(z+U\) and \(z-U^*\) with the same \(z\).
The bounds on the Hermitian parts and \(\|U\|\le1/2\) give uniform inverse bounds for the auxiliary and Schur blocks on the unit circle.
The two lowest coefficient moduli multiply to one for the nilpotent Schur blocks and to \(|\det U|^2\) for the invertible ones.
The extra factor is \(|\det D_0|^2\), whose logarithm divided by internal dimension is uniformly bounded in absolute value.
The blockwise flags and summable positive parts therefore give finite \(g(d)\) by C534, (10), with no division by six.

For the full section the Schur graph retains the entire kernel and dominates the input norm.
Its positive count thus dominates the sum for the two Schur sections.
In the first section the last coordinate recovers \(x\) and the recurrence gives \(x_i=(-U)^{N-1-i}x\).
All outputs except the first vanish and that output has norm \(\|U^Nx\|\).
These vectors exhaust the kernel for \(x\in\ker U^N\), so subtracting the equal zero masses preserves the comparison at \(\epsilon_j\).
This transfers the lower bound \(2n_j^2\) to \(L(F_{n_j})\).
Every fixed section is an algebraic base test, hence \(b_N\) is finite for each \(N\) and (5) forces (7).

I checked the cited project arguments at their uses and compared them with the supporting findings below.
I accept the stated external inputs after checking the indicated original passages and the recorded bounded determinant arguments.
I did not re-audit the complete original papers, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0565_v1.md#decision-initial) | The open decision of 2026-12-14T06:12 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0565_v1.md#statement) | All of (1)–(7), the finite estimates, angles, group consequence, powers and faithful noncanonical example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0565_v1.md#argument) | Whole proof including (8)–(16), the endpoint infima, exponential counts, complementary logarithms, all rank perturbations and trace weights. |
| [Finding](#finding) | [FK86](../../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(ii), the definition before (5) and bounded inputs, with the distribution convention in [Proposition 2.2](../../literature/pdf/FK86.pdf#page=7). |
| [Finding](#finding) | [HS07 potential](../../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, uniqueness and (2.17) after rescaling from probability to total trace. |
| [Finding](#finding) | [HS09 invariant projection](../../literature/pdf/HS09.pdf#page=2) | Main Theorem 1.1 and footnote for both Borel cuts after the factor embedding. |
| [Finding](#finding) | [HS09 decomposition](../../literature/pdf/HS09.pdf#page=51) | Proposition 6.5, (6.11), with the two inherited corner masses. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial bounded multiplicativity with ordinary logarithms, including zero determinant. |
| [Finding](#finding) | [HS07 triangular factors](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded specialization of [Proposition 2.24](../../literature/pdf/HS07--author.pdf#page=22) on the support corners with inherited traces. |
| [Finding](#finding) | [C421](../../claims/Yin_C_A0421_v1.md#the-two-systems-of-copies) | Vacuum trace and reduced word representation as in [R363](Yin_R_A0363_v1.md#crossed-product-filtrations). |
| [Finding](#finding) | [C524](../../claims/Yin_C_A0524_v1.md#statement) | Singular numbers, input trace and omission of zero at the rank as in [R467](Yin_R_A0467_v1.md#finding). |
| [Finding](#finding) | [C530](../../claims/Yin_C_A0530_v1.md#the-cyclic-shift-and-the-lower-triangular-matrix) | Compression and rank comparison for strict upper counts as in [R473](Yin_R_A0473_v1.md#finding). |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Regularized mixed derivative and disk mean inequality as in [R409](Yin_R_A0409_v1.md#lamp-comparison). |
| [Finding](#finding) | [C534](../../claims/Yin_C_A0534_v1.md#decision-reviewed-cyclic-flags) | Heights, flags, nullities, two angle bounds, small radii, central formula, rank-one update, first coefficient and integral pencil as in [R477](Yin_R_A0477_v1.md#finding). |
| [Finding](#finding) | [C563](../../claims/Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Skew section equality and product consequence of (4) there with the torsion-free alternative as in [R508](Yin_R_A0508_v1.md#finding). |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | The two complementary compression identities in [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains), independently of the arithmetic estimates. |
| [Finding](#finding) | [C511](../../claims/Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) | Affine tests, algebraic rank witnesses, coordinate spans, fixed ranks and word separation as in [R454](Yin_R_A0454_v1.md#finding). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph construction and output comparison as in [R459](Yin_R_A0459_v1.md#finding), here on the represented algebraic ring. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Schur graph and kernel subtraction as in [R390](Yin_R_A0390_v1.md#injective-determinants), here with bounded inverse of the auxiliary block. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Group trace, normalization and limits of the implication for individual determinant class. |
