---
author: Yin
---

# Sparse replacements and the ten tested letters in the signed comparison

## Finding

At 2026-12-27T20:17 UTC an isolated agent for Yin independently checked the full [candidate](../../claims/Yin_C_F0818_v1.md#decision-designated-positions-candidate) of 2026-12-27T20:11.
The reviewer had no role in its development and received the fixed claim, the specified inputs and the review instructions without prior findings or proposer discussion.
The review covers the whole proposed extension, the examples and the interfaces to the fixed comparison results.
I used those results at the scopes below without repeating the audits of their earlier dependencies.

**The argument supports the stated conclusions with no outstanding proof gap.**
For each fixed \(0<\epsilon<1\) the construction gives deterministic sets of \(O(n^{1+\epsilon})\) pairs in one letter.
It gives almost sure convergence along all sizes for each coupling under the stated independence within sizes, including singular sizes with the actual Moore–Penrose inverse.
The matching obstruction has the asserted high probability, with summable kernel failures on dyadic sizes.
The result for these laws leaves open the unrestricted singular evaluation question and gives no lower bound on the number of replacements needed.

### Two-point laws and the obstruction

With \(a=(np_n(1-p_n))^{-1/2}\), the two terms in (3) cancel exactly on the diagonal and center each strict upper entry.
Their graph contains only successes.
For the number \(N\) of successes incident to a fixed set of \(s\) sites, independence gives \(\mathbb E e^N\le\exp((e-1)g d_n s)\).
The stated union bound is summable since \(a_n=n^{1-o(1)}\) and \(1+\sqrt{d_n}=o(d_n)\).
Also \((1+C_gd_n)^d e^{-\sqrt{d_n}}\to0\) for the fixed physical order.
This verifies (5) for arbitrarily slow divergence.
The two masses and their separation give (4) and the indicated dense or weaker column tests.
For \(r_{j,n}\ge n^{-1/2+\epsilon}\) the bound in (1) uses \(\delta=1/2+\epsilon\), while the fixed alphabets and products of boundedly many integer matrices in (21) give polynomial height and \(\kappa_0=1-\alpha<\delta\).

For the doubled pencil the fourth coefficient has kernel \(x_4=x_7=0\), unchanged upon adding \(E_{14}\).
For the transposes the corresponding kernel equation changes from \(x_3=0\) to \(x_3+x_1=0\), ruling out signed transpose equivalence.
The first row and column units give strict expansion together with the identity on the denominator supplied by the drift and \(E_{22}+E_{66}\).
Their stabilizer consists of inverse scalars, which cannot remove the varying drift.
The free first letter is injective, whereas \(W_1^{\mathsf T}=-W_1\) forces a kernel in odd order.
The special column costs one rank, and the other columns have a fixed positive mass at each of two separated values away from that site.
The probability of any large exceptional entry is at most \((n-1)e^{-2n^3}\).
For clarity, the bound \(1/n\) in the example applies to \(n^{-1}\) times the sum of the strict upper tails of the scaled entries.
In the exact (L-off) normalization the bound is \(2/n\), since each of \(n-1\) exceptional unscaled entries contributes at most one to the sum with prefactor \(2/[n(n-1)]\).
Both bounds give the required limit.

For the longer chain, the four differences give \(\Gamma(s)^*\Gamma(s)\ge 2I\) by the orthogonal creation ranges, and the Schur complement and triangular inverse give bounded free invertibility.
The off-kernel coefficient of \(XE\) is \(-\sqrt{p_n/(1-p_n)}/\sqrt n\) in every column.
The common kernel and the absence of first-letter successes on it use exactly the first eight unchanged laws.
The first difference excludes those sites from the ordinary set.
For the displayed left kernel basis \(L\), the force on the first scalar slot after \(A\) gives at infinity a nonzero multiple of \(\mathbf1^{\mathsf T}(L^*L)^{-1}\mathbf1\).
This stays nonzero for every choice of the later letters since \(L\) has full column rank.
The rational functional and Gaussian force therefore give the claimed nonvanishing at almost every regular level.
A variation supported away from the kernel sites leaves the first two source blocks zero, so the primary centers force \(\mathbf1^{\mathsf T}t'=0\).
Every mark has nonzero coefficient in \(Y\), forcing \(\xi_0=0\) in the next matching equation.

### Weights, conditional sampling and the graph

In (23) removing \(F\) costs at most \(|F|\) after truncation.
The interchange gives a failure probability of at least \((1-e^{-1})\min(1,s)/2\) for a row sum \(s\) of the selected masses.
This supplies the linear total for the first exterior estimate even with arbitrary coefficients on all other columns.

For each fixed admissible list, the directional weights have sum one by the real Gram identity.
Their maximum and the maximum of \(n^{4a}\|c_l\|^2\) are \(O_h(n^{-1+\kappa'+4a})\).
Adding uniform weights before normalizing the latter list avoids division by a small number.
The sphere net has fixed size, so (22) loses only \(o(n)\) rows for this list and controls the largest and smallest eigenvalues as claimed.
The individual conditional variance summands are bounded by \(O_h(n^{\kappa'+4a-\delta})=O_h(n^{-6a})\).
Scaling by this bound and using the bounded total expectation gives the exponential deviation estimate in the claim.
Disjointness of the rectangle makes distinct rows independent in the record experiment and conditionally independent in the table experiment.
Allowing a fixed fraction of failing rows gives exponents of order \(-n^{1+6a}\) for the records and at most \(-c n(\log n)^2\) for the conditional tails and occupancy.
These absorb the list nets of size \(\exp(O_h(n\log n))\) because the deterministic exceptional rows are charged separately at each net point.
A mesh of \(n^{-5}\) perturbs sums by \(o(n^{-2a})\), so enlarging the tested boxes by a constant factor suffices.
Trimming columns with too many omissions works uniformly since the weighted missing mass summed over rows is at most the maximum number of omissions in a retained column.

The closed-walk estimate yields a norm bound \(2k n^{1/(2k)}\sqrt{np}\) for some centered adjacency, up to the diagonal correction \(p\).
It works whenever \(0<\chi<1\), and the quadratic form on the constant unit vector gives the asserted count.
For the graph entries the choice \(\eta_n=\sqrt p\) permits the bound in (1) since \(\chi<1-\delta\).
The squared discrepancy divided by \(n\) is \(O_h(n^{\chi+\kappa'+4a-1}(\log n)^4)=o(1)\).
For the integer alternative the analogous bound is \(O(n^{\chi+\alpha-1}(\log n)^4)\) on the uniform list of one letter.
Then \(pm\to\infty\) gives (23).
After elimination only the first discrepancy is needed, allowing \(\chi=1-\epsilon\) and \(0<\nu<\kappa'<\delta<\epsilon\).

### Removing terms during restoration

The fixed row on the copies evaluates \(f\theta_*\mathbb H_*x_i\) by scaling the solution in copy \(r\) by \(\theta_* f_r\).
It is nonzero by activity, and all input-dependent scalars stay in the copied solution.
The inverse substitution identity expresses each drift product \(F_{ac}\mathbb H_0\) as \(\delta_{ac}I\) plus a linear combination of noise products.
This gives the inclusions in (26), and multiplication in both directions on the amplified spaces gives equal dimension and minimality.
The fixed-row recovery thus applies to precisely the observations used in (11).

The successive input rows are \(V\widehat{\mathcal B}^{\,r}\), stabilizing by \(d\) independently of the level count.
Reading the copied rows together in (25) gives a single \(h''\in H_d\) agreeing with \(h'\) on every eliminated noise.
The annihilator in \(V_r\) of the noise kernel removed on passing to the next quotient is \(V_{r+1}\).
Since the drift row of \(h''\) lies there, subtracting \(h''\) leaves the drift map on that kernel unchanged.
All remaining noise rows factor through the recovered quotient.
Their bounds on the designated columns and the Gaussian coefficient bounds follow by fixed linear combinations of the original equations.
Thus only the retained letters propagate exceptional supports and range vectors, with the same bound independent of \(h\).
This change is confined to restoration.
The full equations, zero corrections on \(J_1\) and the leaves, and rank count (16)–(19) remain available even for arbitrary offsets on the undesignated positions.

At the scalar substitution, products of pure middle actions have the form \(\iota C_0\pi\) since \(\pi\iota=I\).
The product of the finitely many determinant polynomials permits a single simultaneous invertible middle action, and a polynomial in its \(d\)-th power with zero constant term gives \(e\in\mathcal B^d\).
Inserting \(I-e\) before a normalized letter cancels its middle component and its contribution to the first group through \(L^{-1}P\).
Condition (28) kills the term with only these complements in both orientations.
Every surviving term has a factor \(e\) before the final letter, so its prefix belongs to the ideal \(\mathcal B^d\) independently of the final index.
This proves the required simultaneous tuple identity.

### The two orientations and the ten tests

At \(t_5=-t_6=1\), \(Q(t)=\operatorname{diag}(A_t,1,1,1)\) is symmetric and invertible.
The outer noise for each eliminated letter and each allowed mark uses only the \(Y\) slot.
Triangularity forbids a return to its input in either orientation.
Subtracting the appropriate multiple of the sum of letters five and six produces the pure middle units.
The normalized first diagonal unit separates translates by its distinct nonzero eigenvalues.
At one translate multiplication on the left or right by the resulting projection separates the two orientations of the off-diagonal units.
Invertibility on the complementary block then gives all lifted middle matrices independently on each orientation and level, repeated on identical copies.

For the row inclusion in (29), the tested units from letters 17 and 25 force \(x=f=0\) in the common kernel.
The pure \(Y\) and \(X\) equations force \(c=b'=b=v_0=0\) forward and \(b=c'=u_0=b'=0\) in reverse.
The reverse \(Z\) term in the last channel gives \(c=0\).
Here \(u_g=e_g^{\mathsf T}u\) and \(v_g=e_g^{\mathsf T}v\).
Expanding the remaining first blocks in either orientation gives
\[
  2u_g e_3+(u_0+v_0)e_g+
             (v_g+2\mathbf1_{\{g=3\}}u_0)e_0=0 .
\]
Taking \(g\ne3\) first forces \(u_0=v_0=0\), and the equations for all four \(g\) then give \(u=0\).
Thus the joint kernel is contained in \(\ker\pi\), which is precisely the row inclusion needed to express each untested pure middle term by left multiples of the tested \(T_j\).
Stability of \(V_d\) under those multiples yields (29).
Joint injectivity supplies a tested large coefficient in the last quotient while the hyperplane count retains all variables.
Only the ten specified letters need (4), and only the first eight enter the graph.
The argument applies to each of the fifteen possible marks.

### Scope of the conclusion and sources

The fixed comparison now yields the claimed probability measures with algebraic multiplicity and mass \(1/(mn)\), the normalized free trace, the mean limit and the stated local norm and moment limits after centering.
The full inverse in that comparison retains the actual diagonal and border.
No independence between sizes or simultaneous event over different couplings is needed.
The fixed inputs below supply the substantive results used, and the new estimates are direct calculations.
I found no missing source for this extension.
This finding addresses the claim alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse replacements](../../claims/Yin_C_F0818_v1.md#statement) | All hypotheses, quantifiers and spectral and matching conclusions. |
| [Finding](#finding) | [Two-point examples](../../claims/Yin_C_F0818_v1.md#argument) | Mixed laws, graph estimates, integer variant and obstruction on the longer chain. |
| [Finding](#finding) | [Doubled realization](../../claims/Yin_C_F0818_v1.md#doubled) | Coefficients, symmetry, two-point moments, exceptional column and odd sizes. |
| [Finding](#finding) | [Weighted tests](../../claims/Yin_C_F0818_v1.md#design) | Equations (22)–(24), conditional sampling, omissions, graph existence and replacement count. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0818_v1.md#eliminate) | Equations (25)–(27), copied observation and restoration at each quotient. |
| [Finding](#finding) | [Outer groups](../../claims/Yin_C_F0818_v1.md#triangular) | Simultaneous middle projection, (28), the scalar substitution and full exponent range. |
| [Finding](#finding) | [Ten tested letters](../../claims/Yin_C_F0818_v1.md#few) | Equation (29), both common kernels, interpolation, exterior estimate and fifteen marks. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluations and weak Brown convergence at the stated scope. |
| [Finding](#finding) | [Array conventions](../../tasks/Yin_T_F0013_v2.md#input-model) | Definitions of independence, (L-off) and (D-trunc) used by the comparison. |
| [Finding](#finding) | [Longer realization](../../claims/Yin_C_F0804_v1.md#one-rank) | Coefficients, strict expansion and nonconstancy. |
| [Finding](#finding) | [Ordinary centers](../../claims/Yin_C_F0804_v1.md#homogeneous) | Omission of kernel sites and matching on the full physical columns. |
| [Finding](#finding) | [Rectangle comparison](../../claims/Yin_C_F0817_v1.md#statement) | Unchanged hypotheses, scaling, signed model and conclusions. |
| [Finding](#finding) | [Exterior estimates](../../claims/Yin_C_F0817_v1.md#exterior) | Both crossing tests and their uniform coefficient counts. |
| [Finding](#finding) | [Column normalization](../../claims/Yin_C_F0817_v1.md#columns) | Observations, range projection, leverage and Gram bounds in (11). |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_F0817_v1.md#corrections) | Fixed fresh columns, leaf constraints, codimension and independent variations. |
| [Finding](#finding) | [Row experiment](../../claims/Yin_C_F0817_v1.md#tables) | Real decomposition, table probabilities and preservation of (16)–(19). |
| [Finding](#finding) | [Spectral transfer](../../claims/Yin_C_F0817_v1.md#limit) | Applicability of the original comparison after the modified prescription. |
| [Finding](#finding) | [Integer columns](../../claims/Yin_C_F0817_v1.md#integer) | Alternative masses, list size, height and exponent conditions. |
| [Finding](#finding) | [Four differences](../../claims/Yin_C_F0740_v1.md#pencil) | Positive lower bound and Schur complement. |
| [Finding](#finding) | [Parity calculation](../../claims/Yin_C_F0804_v1.md#parity) | First eight laws, common kernel, first-letter incidences and probability ranges. |
| [Finding](#finding) | [Gaussian force](../../claims/Yin_C_F0803_v1.md#obstruction) | Test at infinity and primary variation equations. |
| [Finding](#finding) | [Original chain](../../claims/Yin_C_F0663_v1.md#obstruction) | Thirteen-letter denominator and coefficient tests used for doubling. |
| [Finding](#finding) | [Conditional sampling](../../claims/Yin_C_F0724_v1.md#table) | Conditional variances, characteristic function, tails and occupancy. |
| [Finding](#finding) | [Stack](../../claims/Yin_C_F0817_v1.md#target) | Translated levels, marked image and full equations. |
| [Finding](#finding) | [Minimal pair](../../claims/Yin_C_F0622_v1.md#statement) | Fixed observation, equal row pair and recovery off the common kernel. |
| [Finding](#finding) | [Successive quotients](../../claims/Yin_C_F0725_v1.md#length) | Stabilization at the physical order and row spaces after removal. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0817_v1.md#restoration) | First projection, order statistics and exceptional support and range bounds. |
| [Finding](#finding) | [Signed systems](../../claims/Yin_C_F0681_v1.md#targets) | Raw three-group order, transpose signs, drives and selected image. |
