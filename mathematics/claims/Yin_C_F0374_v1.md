---
author: Yin
---

# Bounded physical resolvent blocks for truncated Wigner pencils at an isolated Dyson root

<a id="statement"></a>
## A fourth-moment condition with a logarithmic weight

Fix \(m,g\) and Hermitian \(A_0,\ldots,A_g\in M_m(\mathbb C)\).
Let \(H_N=A_0\otimes I_N+\sum_{j=1}^g A_j\otimes W_j\) with the fixed independent Hermitian Wigner colors of [F0013](../tasks/Yin_T_F0013_v1.md#input-model).
Assume \(\mathbb E|\xi_j|^4\log^{12}(e+|\xi_j|)<\infty\) for each unscaled strict upper variable and only the original finite second moments for the raw diagonals.
Real and imaginary parts of the same upper variable can be dependent.
Fix a real energy \(E\) and write \(\mathcal S(T)=\sum_j A_j T A_j\).
Assume the Dyson equation
\[
  T=(A_0-(E+i\eta)I-\mathcal S(T))^{-1}
\]
has a unique solution with positive imaginary part at each fixed \(\eta>0\), that this solution tends as \(\eta\downarrow0\) to an invertible matrix \(M_0\), and that \(M_0\) is isolated among the solutions of the zero-height equation in \(M_m(\mathbb C)\).
The [finite-block root argument](Yin_C_F0356_v5.md#dyson-roots) verifies these hypotheses on the irreducible summands in its support-difference application.

There are deterministic \(\epsilon_N\downarrow0\) and a constant \(K_E\) with the following conclusions.
Censor strict upper entries at raw magnitude \(T_N=\sqrt N/\log^3(N+3)\) and diagonals at \(\epsilon_N\sqrt N\), replacing larger entries by zero and retaining reflection.
For the resulting matrix and also for its zero-diagonal-noise version, with failure \(O_D(N^{-D})\) for every fixed \(D>0\),
\[
 \sup_{N^{-31/32}\le\eta\le2}\ \max_{i,j}
       \big\|\big((H_N^{\rm cens}-(E+i\eta)I)^{-1}\big)_{ij}\big\|\le K_E. \tag{1}
\]
The subscripts are \(m\)-dimensional physical site blocks.
For the original matrix the failure tends to zero and is summable along dyadic sizes under every coupling.
The arbitrary polynomial probability bound is asserted before undoing the censoring.
A shrinking uniform bound on the off-diagonal blocks at low heights is used to prove (1).
The statement does not assert an optimal local approximation at a cusp or a bound on the unregularized determinant.

<a id="censor"></a>
## Removing the censoring

For \(N=2^j\) and a nonnegative random variable \(V\), Tonelli gives
\[
 \sum_j 2^{2j}\Pr\{V>2^{j/2}/\log^3(2^j+3)\}
 \le C\mathbb E[1+V^4\log^{12}(e+V)].
\]
Indeed the qualifying indices for a fixed \(V\), apart from a finite initial segment, end at \(j_*\le C\log(e+V)\) by exponential growth, and their geometric weights sum to at most \(C2^{2j_*}\le C V^4(1+j_*)^{12}\).
The same moment and truncation of its expectation above \(T_N\) imply \(N^2\Pr(V>T_N)\to0\) through all sizes.
These bounds pay for all \(O(N^2)\) original upper entries by a union bound.
For each fixed \(\epsilon>0\), finite diagonal second moments similarly give \(\sum_j 2^j\Pr\{|\zeta|>\epsilon 2^{j/2}\}<\infty\) and \(N\Pr\{|\zeta|>\epsilon\sqrt N\}\to0\).
For \(\epsilon=1/l\), choose successive thresholds after which this dyadic sum is at most \(2^{-l}\) and this full-sequence supremum is at most \(1/l\), for the sum over the finitely many colors.
Use \(\epsilon_N=1/l\) between thresholds.
Thus the event that the coupled matrices differ has the claimed full and dyadic probability bounds.
The corresponding zero-diagonal version only needs the upper-entry comparison.

<a id="row"></a>
## Whole-entry concentration with bounded physical minor blocks

Write \(q=\log^3(N+3)\), and let \(x_a\) range over the centered, censored, normalized upper coordinates occurring in one physical column, including the prescribed conjugations.
They are independent, with \(|x_a|\le2/q\) and \(\mathbb E|x_a|^2\le 1/N\).
For complex deterministic \(v_a\) and \(p\ge2\) one has
\[
 \left\|\sum_a v_a x_a\right\|_{L^p}
 \le C\big(\sqrt{p/N}\|v\|_2+(p/q)\|v\|_\infty\big).              \tag{2}
\]
For a real component of the centered sum, expansion of the exponential and \(|Y|^k\le L^{k-2}Y^2\) for a summand bounded by \(L\) give the moment generating bound \(\exp(Ct^2\sum\mathbb E Y^2)\) for \(|t|L\le1/2\).
Exponential Markov followed by tail integration gives (2) for each component and hence for the complex sum.

Write \(G=(H_N^{\rm cens}-(E+i\eta)I)^{-1}\) and \(G^{(i)}\) for the resolvent of its principal deletion.
For the next probability estimates the minor is fixed independently of the fresh column.
On a minor with all its blocks bounded in norm by a fixed \(K\), Ward gives row and column squared \(\ell^2\) norms of its scalar-coordinate rows and columns at most \(K/\eta\).
For channel vectors from the fixed coordinate basis, an entry of the centered-column quadratic form is \(x^*D x\), with \(D=L_u^*G^{(i)}L_v\) using the sitewise coefficient maps of the [Hermitian block calculation](Yin_C_F0356_v5.md#weak-law).
The entries of \(D\) are bounded by \(C_A K\); each row and column has squared norm bounded by \(C_A K/\eta\).
The diagonal fluctuation uses independent \(|x_a|^2-\mathbb E|x_a|^2\), bounded by \(C/q^2\) with variance at most \(C/(Nq^2)\).
The same exponential estimate bounds its \(p\)-norm by \(C_K(\sqrt p/q+p/q^2)\).

Split the variable indices randomly into two parts \(I,J\) by independent fair coins.
The sum of off-diagonal terms is four times the conditional mean of \(\sum_{a\in I,b\in J}\overline{x_a}D_{ab}x_b\) over the split.
For each fixed split let \(z_a=\sum_{b\in J}D_{ab}x_b\).
For \(p\ge\log(N+3)\), (2) and \(\|\max_a|z_a|\|_p\le(gN)^{1/p}\max_a\|z_a\|_p\) yield an upper bound \(C_K(\sqrt{p/(N\eta)}+p/q)\).
Given the columns in \(J\), the other sum has \(p\)-norm at most \(C(\sqrt p+p/q)\max_a|z_a|\), since there are at most \(gN\) rows.
Jensen over the split therefore bounds the entire off-diagonal fluctuation by \(C_Kp^2((N\eta)^{-1/2}+q^{-1})\) in \(L^p\), also for genuinely complex upper laws.
For the row-linear form needed for off-diagonal blocks, (2) directly gives the smaller bound \(C_K(\sqrt{p/(N\eta)}+p/q)\) for each entry of the fresh centered column times a fixed block-column of \(G^{(i)}\).

Censoring can give the raw upper law mean of modulus at most \(\mathbb E|\xi|^4/T_N^3\le C q^3N^{-3/2}\).
The physical row of means has norm at most this number times a fixed coefficient constant.
The centered physical row has deterministic norm at most \(C\sqrt N/q\).
Restoring its mean to a quadratic or linear form changes the preceding estimates by \(O(q^2/(N\eta)+q^3/(N^{3/2}\eta))=o(1)\) at the stated heights.
Using the centered variances instead of the original variances in the conditional expectation costs \(o(1)\) on bounded minor diagonals, by convergence of the normalized variances before division by \(N\).
No shift or alteration of the uncensored experiment is used for determinant comparisons.

<a id="continuation"></a>
## Simultaneous control of full blocks and deleted minors

Use a grid of mesh at most \(N^{-4}\) between a fixed small height \(\eta_0\) and \(N^{-31/32}\).
With \(p=C_D\log(N+3)\), Markov at a fixed factor above the moment bounds and a union over sites, block entries and grid points give a single event of complement \(O_D(N^{-D})\).
Its conclusion holds whenever a tested minor satisfies the specified \(K\)-bound, a condition measurable before sampling its fresh row.
In particular \(p^2/q=o(1)\), and \(N\eta\ge N^{1/32}\).
On this event the Schur equation at a guarded height is
\[
 G_{ii}^{-1}=A_0-(E+i\eta)I-\mathcal S(\bar G)+o(1),
 \qquad \bar G=N^{-1}\sum_j G_{jj}.
\]
Indeed deletion changes each normalized partial trace by \(O_m((N\eta)^{-1})\), by the resolvent rank and trace-norm argument of the [two-channel weak bound](Yin_C_F0356_v4.md#weak-law).
The on-site diagonal noise is uniformly \(O_A(\epsilon_N)\), or zero in the diagonal-free experiment.
At the first height all minor blocks are bounded deterministically by \(1/\eta_0\).
The Schur equation and uniqueness give convergence of \(\bar G\) and each \(G_{ii}\) to the positive-height solution there: all cluster points solve the equation and its imaginary part is strictly positive by \(\eta_0>0\).
The row-linear estimate and the identity \(G_{ij}=-G_{ii}(h_i^*G^{(i)})_j\) for \(j\ne i\) also give \(o(1)\) off-diagonal blocks.

Choose a small neighborhood of \(M_0\) whose elements and all Dyson inverses for sufficiently small heights have bounded norms and bounded inverse norms.
By isolation the zero-height Dyson residual has positive minimum on a closed annulus about \(M_0\) inside that neighborhood.
Take \(\eta_0\) small enough to preserve half this residual gap and to put the physical solution in the inner ball.
As in the [isolated-root continuation](Yin_C_F0356_v5.md#weak-law), the mesh changes the full resolvent by \(o(1)\) per step.
Use as induction hypotheses that \(\bar G\) is in the inner ball, the full diagonal blocks and their inverses are bounded by fixed constants, and the off-diagonal blocks have norm less than one.
After a mesh step slightly enlarge the constants.
Then the block deletion formula
\[
 G^{(i)}_{jk}=G_{jk}-G_{ji}G_{ii}^{-1}G_{ik}\qquad(j,k\ne i)
\]
bounds **all** minor blocks by a fixed constant selected in advance in the probability estimates.
Invert the Schur equation to recover the bounds on the full diagonal blocks and their inverses with slack.
Averaging and the annulus gap put \(\bar G\) back in the inner ball.
The row-linear estimate returns every off-diagonal block to \(o(1)\) at that same height.
This closes the induction and interpolation gives (1); above \(\eta_0\) use the deterministic resolvent bound.
Exactly the same argument applies when the on-site diagonal noise vanishes.
The coupling comparison gives the original-law failure assertions without multiplying an entry-tail failure by the cost of a conditioned diagonal count.

## Current assessment
[Selected decision](#decision-log-fourth-local-reviewed)

## Assessment history

### Decision log-fourth-local-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:34 |
| status | open |
| reason | Tracking off-diagonal physical blocks as well as the diagonal blocks gives a conditional Bernstein proof after censoring the upper entries. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Isolated-root block bound](#statement) | Fixed coefficient size, logarithmically weighted fourth upper moments, original second diagonal moments and each prescribed isolated energy. |
| argument | [Minor row estimates](#row) | Whole complex entries, decoupling with bounded minor blocks, restored means and triangular variances. |
| argument | [Joint bootstrap](#continuation) | Fixed-height initialization, minor deletion, diagonal inverse bounds and off-diagonal continuity. |
| support | [Original-law tail comparison](#censor) | Full-sequence marginal failure tending to zero and dyadically summable failure. |

### Decision log-fourth-local-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:37 |
| status | proved |
| reason | Row concentration and control of full and deleted physical blocks close the isolated-root continuity argument at the logarithmically weighted fourth upper moment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Censored and original resolvent blocks](#statement) | Isolated invertible Dyson root, logarithmically weighted fourth upper moments, second diagonal moments and fixed coefficient size. |
| argument | [Conditional row estimates](#row) | Complex upper atoms, moment bounds after random splitting, censoring means and triangular variances. |
| argument | [Minor and full block continuation](#continuation) | Bounded diagonal inverses, off-diagonal bootstrap and the full interval of allowed heights. |
| support | [Original-law tail comparison](#censor) | Vanishing all-dimension and summable dyadic modification probabilities. |
| review | [Independent complete review](../audits/reviews/Yin_R_F0381_v1.md#censored-blocks-whole-proof) | Both censored models, transfer to original laws and the weaker failure probability after transfer. |
