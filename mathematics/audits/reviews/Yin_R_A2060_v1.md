---
author: Yin
---

# Independent review of the rank formula for correlated diagonal coefficients

## Finding

At 2026-12-27T15:00 UTC I completed the mathematical review for Yin of [C2092 v1 through its initial decision](../../claims/Yin_C_A2092_v1.md#decision-initial), dated 2026-12-27T14:56 UTC.
I worked as a separate reviewing agent with no role in the development of this proof.
I read the fixed statement and argument, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the pertinent mathematical inputs without development discussion, author defenses or prior findings on C2092.
I formed my conclusions before checking the selected decision and independent review of C2091 v2.

The full argument proves (2)–(5) with the summed trace and every fixed selector probability \(0<p\le1\) in (1)–(3).
The limit \(p\downarrow0\) in the comparison requires the stipulated uniform stability in the substitution parameter.
The result obstructs recovery of the diagonal response between the indicated corners, leaving the integer dimension question in A0001 open.

### The derivative and its kernel

The Gram compression on \(\operatorname{ran}\pi_0\) is bounded below by \(e^{-\|s\|_\infty}\), also after replacing \(s\) by any bounded real array.
The inverse identity gives \(DT[v]=-T M_{bv}T\), so cyclicity in the finite variation gives \(G_1[v]=\sum_i b_i(T M_m T)_{ii}v_i\).
Differentiating both copies of \(T\) gives conjugate terms on the diagonal for real \(v\), proving (6).
The absolute row sum of the product term is bounded by \(2\|b\|_\infty^2\|T\|\|T M_m T\|\), with the same column bound by symmetry.
This justifies both the selfadjoint extension and the row action on a bounded velocity.

With two square summable variations each trace word has two Hilbert–Schmidt factors or a single trace class factor by pointwise multiplication.
The remaining factors are bounded uniformly on a fixed ball in \(s\) at each order.
A single coordinate variation also suffices by itself for trace class.
Truncating other bounded directions converges strongly together with adjoints, and a direction grouped with a summable factor converges in the corresponding ideal norm by domination.
These estimates justify insertion of bounded directions, symmetry and the uniform second order remainder even when the arguments being tested vary with \(t\).

For the common rotation, \(h_i=-2\operatorname{Im}u_i/w_i\) and \(\|J_t-J\|=O(t)\).
Write \(E_t=\mathbf1_{(0,t^{1/4})}(|J|)\).
The meet loses at most \(\mathrm t(E_t)\to0\) from \(\mathrm t(K_t)=\mathrm t(K)\).
On \(L_t\), the exclusion of \(E_t\) gives \(\|(1-K)L_t\|\le t^{-1/4}\|(J-J_t)L_t\|=O(t^{3/4})\).
In particular
\[
 \|L_t-K\|_{2,\mathrm t}^2
   =\mathrm t(K)-\mathrm t(L_t)+2\|(1-K)L_t\|_{2,\mathrm t}^2\longrightarrow0 .
\]
Covariance bounds the expected squared error at each basis vector by this trace error.
A deterministic sequence with summable errors therefore gives almost sure strong convergence on all vectors by countability and contractivity.
This only uses a countable set of rotations at each induction step.

For \(v_j\in\operatorname{ran}K\) real, the value at \(s(t)\) on \(L_t v_j\) vanishes by the induction hypothesis.
At \(s\), every surviving term in the expansion using \(K\) and \(1-K\) has at least two outside factors, giving \(O(t^{3/2})\).
Division of the difference by \(t\) and strong convergence give \(G_{r+1}(s)[h,v_1,\ldots,v_r]=0\).
The projections of finitely supported rational real vectors by \(K\) form a countable dense family determined by \(s,m\).
Conditional on these fields, flipping the sign at site \(i\) changes \(h\) by \(2h_i\delta_i\) up to sign and preserves its law, with \(h_i\ne0\) almost surely.
Subtraction and density prove (7) for the next order, including an arbitrary remaining square summable argument.
Intersecting over orders and sites now makes every derivative of positive order of \(d_i(s+tv)\) vanish at zero simultaneously for all real kernel vectors.
Local analyticity at every real \(t\) gives constancy on the whole line.

### The weighted projection estimate

For the finite-dimensional fit, expanding the determinant with a replaced column in the second matrix gives the Cramer numerator
\[
 \sum_{F:\det U_F\ne0}|\det U_F|^2
          \Big(\prod_{j\in F}D_{jj}\Big)(U_F^{-1}y_F)_a
\]
for coefficient \(a\).
Singular selections vanish from the first determinant.
Division by the same sum of weights without the last factor gives a uniform norm bound over all positive weights.

Take \(v_i>0\) after a possible sign change.
Both exceptional sets are finite since \(v\in\ell^2\).
The projection for the weighted norm is \(T(s+tv)M_{b(t)}\), so its value at \(\delta_i\) is precisely \(x(t)\).
A bounded lifting of the fit on \(F_+\) exists by choosing preimages of a basis of the restricted image.
Its squared error off \(F_+\) is \(O(e^{\eta t})\).
On \(F_+\) the residual of the fit is orthogonal in the weighted norm to the difference of the two fits.
Subtracting the minimum error there gives a bounded ordinary norm for \(x(t)|_{F_+}\) and \(O(e^{\eta t})\) for the norm on the remaining sites outside \(F_-\), using \(b_j(0)\ge1\).

Any failure of the restriction bound on \(S_1\) would give a unit sequence converging along a subsequence to a unit vector supported on the finite set \(F_-\) in \(S_1\), contradicting orthogonality to \(S_-\).
The component in \(S_-\) is controlled by projecting the negative restriction of the \(S_1\) component, since the residual is weighted orthogonal to \(S_-\) and \(i\notin F_-\).
The finite fit estimate thus applies even when \(S_-\ne0\).
Consequently
\[
 d_i(s+tv)=\frac{\|M_m x(t)\|^2}{b_i(t)}
       =O(e^{(2\eta-v_i)t})\longrightarrow0 .
\]
Every infinite component meets the selected sites almost surely, and C2091 v2 (1) then gives \(d_i(s)>0\) at every site.
This contradicts constancy.
The real matrix (6) reduces a nonzero complex kernel to a nonzero real kernel, proving (2).

### Rank of the bounded pencil

The two triangular operations on the block matrix add \(A J_0 D B\) and \(A D(1-J_0)B\) to \(C\).
They sum to \(A D B\) by diagonality and remain reversible on affiliated columns.
Compression gives the upper bound for any covariant diagonal choice.
For \(J_0\) selected by \(QA\delta_i=0\), the added columns have range in the closed range of \(L\), so \(Q\) is also the final complement for \(U\).
Simultaneous rotation preserves rank, and reverting just the selector costs at most the sum of the root probabilities of changes.
This tends to zero by strong continuity of rotation on cylinder functions and their density in the probability \(L^2\) space.

For a fixed threshold \(\gamma>0\) let \(e=\mathbf1_{(\gamma,\infty)}(|U|)\) and let \(f\) be its final projection under the polar isometry.
The pivot \(fU_t e\) remains invertible between these corners for small \(t\).
On compressing to inputs \(e+P\) and outputs \(f+Q\), the Schur complement is
\[
 Q U_t P-Q U_t e(fU_t e)^{-1} f U_t P
       =t Q A M_{Jh} B'P+O(t^2)
\]
because both cross terms vanish at zero.
Its rank is at most \(\operatorname{rk}U+o(1)-\mathrm t(e)\).
After division by \(t\), restriction to each positive singular cut of the limit proves lower semicontinuity of rank.
Sending \(\gamma\) to zero proves (8) without a spectral gap.

Every factor other than \(h\) in (8) depends only on \(s,m\).
Single sign flips therefore give the same vanishing with \(J\delta_i\) in place of \(Jh\) simultaneously for all sites.
Selfadjointness and (2) give \(\overline{\operatorname{ran}J}=(\ker J)^\perp=\ell^2(I)\), so the linear span of the columns is dense.
The multiplier norm is bounded by the \(\ell^2\) norm.
Testing each coordinate gives \(\delta_i^* B'P=0\) whenever \(QA\delta_i\ne0\).
Thus the extra row preserves the kernel, and reversing the triangular operations gives \(f(J_0)=\operatorname{rk}L\) in the notation of the claim.

The enlarged image for \(E\) splits orthogonally into the closed block image and \(0\oplus\operatorname{ran}J_E\) by absorbing \(J_E Bx\) into \(z\).
The image for a union is the closed sum, while that for an intersection is contained in the intersection.
The dimension formula and cancellation of the diagonal traces give submodularity.
Independent copies preserve the trace and the same lower bound applies in their common extension by using the first copy of \(D\).
Thus intersections and unions of two minimizers also minimize.
Increasing finite unions converge to a minimizer by normality for both terms of the dimension formula.
Each site is then included almost surely exactly for positive selection probability, constant over its type.
Countability gives a deterministic minimizing type set, proving (3) for \(d\).

### The Cauchy boundary

At the center of the disk \(2a_j-1=1/b_j\) gives \(Z(0)=\mathrm i d\).
At the boundary the two real Cauchy variables have coefficients of total absolute value one for each \(j\).
Conditional independence across \(j\) preserves the joint law of all the mixed rows.
The same input is used throughout each column of coefficients.
The row masses at most one give uniform convergence of the operator power series on compact subdisks.

For the real parts at \(1/2<r<1\), the bound by \(2/|1-r\zeta|\) gives a uniform tail \(C/t\).
For a sublist of absolute coefficient mass \(\beta\), discarding any weighted term larger than \(t\) costs at most \(C\beta/t\).
Integrating the tail up to \(t\) gives a variance sum at most \(2C\beta t\) after symmetric truncation.
The absolute first moment of the imaginary sum is at most \(\beta\) by positivity and mean one of each Poisson kernel.
These bounds and convergence on finite lists prove conditional convergence in probability at each root and the uniform tail estimate.
Summation over the finitely many roots gives convergence in measure.

For a diagonal cut with complement of trace \(\eta\), the kernel of the complementary projection times \(B\) has codimension at most \(\eta\).
On this kernel the pencil difference is controlled by the diagonal difference on the cut times \(\|A\|\|B\|\).
The same argument for one diagonal gives the uniform large singular tail, allowing the additive \(\|C\|\).
Intersecting a high singular space with the good subspace and the other operator's low singular space gives zero intersection when the thresholds differ by more than the norm error.
This yields the two distribution inequalities and hence weak convergence.
The \(O(1/t)\) tail makes the positive logarithms uniformly integrable.

In the differentiated trace logarithm, the middle factor is \(\epsilon^2(LL^*+\epsilon^2 I_k)^{-1}\ge0\), so cyclicity gives the claimed subharmonicity.
Rotation of all new circles gives radiality.
At fixed \(\epsilon>0\) the lower bound and uniform integrability allow passage to the boundary.
Dividing by the negative \(\log\epsilon\) reverses the inequality, and domination by a constant plus the positive logarithm gives kernel dimension at the center at least that at the boundary.
Both input traces are \(l\).
The center rank equals the minimum by the bounded case since multiplication of the extra columns by \(\mathrm i\) preserves each block rank.
The universal upper bound now gives (3) for \(z\).

### Resampling and the two corners

In the response \(H\), the local term subtracted from the full sum costs at most \(np\) in rank under substitution since only selected entries change.
For each fixed \(t\) the substitution preserves the joint law with the full first circles and any independent fixed background.
The frozen affine pencil differs in rank by at most \(\omega_R(p)+np\) from the substituted one.
Its slope has the law of \(2A M_z B\), since \(y_j-x_j\) has Cauchy scale two and the affine sum identity passes from finite sums in probability.
With \(C=0\) the two block ranges are in separate output summands, giving the minimum in (4).

Compression to the initial and final supports of the slope and identification by its polar isometry give an invertible leading coefficient in the affiliated corner.
After normalization the exceptional kernels are eigenspaces for distinct scalars.
Polynomial interpolation separates each finite family on affiliated columns, bounding the sum of their dimensions by the corner trace.
Only countably many parameters can have positive kernel dimension.
This verifies the use of C2091 v2 (6) without requiring independence from the frozen coefficient.
One regular parameter for each \(p\) suffices by the uniform rank error, and a zero slope gives the bound directly.

In (5) a finite component would be a singleton by torsion-freeness and transitivity, forcing a scalar projection of trace zero or one.
Write \(W=M_w\).
The input isomorphism \(W\pi_0\) has inverse \(W^{-1}\pi\) on the weighted range, and the induced quotient map \(qWq_0\) has inverse \(q_0W^{-1}q\) since \(W\operatorname{ran}\pi_0=\operatorname{ran}\pi\).
For any diagonal \(Z\), commutation and \(qW\pi_0=0\) give
\[
     qZ\pi W\pi_0=qWq_0 Z\pi_0 .
\]
Thus (3) for the deterministic pair \(q_0,\pi_0\) gives the slope rank \(\min(a,1-a)\) also for the weighted pair.
The corners are fixed during substitution, and their traces bound the rank from above by the same number.

### Source scope

I checked [the selected C2091 v2 decision](../../claims/Yin_C_A2091_v2.md#decision-reviewed-diagonal-response) and its [independent review](Yin_R_A2059_v1.md#finding) for the components, nonvanishing, full Fourier environment, conditional sums, stability, affiliated pencil and quotient arguments used here.
They cover those interfaces.
The extra output phases used in C2091 v2 (8) are unnecessary here because (3) supplies the slope rank directly.
The C1376 formula compares independent inputs with the correlated case and supplies no additional premise.
I found no missing substantive source or attribution for this argument.
This review makes no priority determination or assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2092_v1.md#statement) | All hypotheses and definitions in (1), the derivative (2), both rank formulas (3) and the stable comparisons (4)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2092_v1.md#argument) | Whole proof from the differentiated trace and weighted projection through rank minimization, the Cauchy boundary, sparse substitution and both corners. |
| [Finding](#finding) | [C2091 v2](../../claims/Yin_C_A2091_v2.md#decision-reviewed-diagonal-response) | Positivity of \(c_{ij}\) within each infinite component, full Fourier fields and trace, conditional sums, stability, generic affiliated pencil rank and weighted quotient maps. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) | Comparison with the type minimum for independent lamps only. |
