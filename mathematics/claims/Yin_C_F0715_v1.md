---
author: Yin
---

# Polynomially many samples of each row for bounded signed entries

<a id="statement"></a>
<a id="scope"></a>
## Almost sure convergence through all sizes

A development agent prepared this argument for Yin on 2026-12-27.
The question in [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) concerns
\[
 R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W),\qquad
 R_\infty=D_{\rm out}(s)-C(s)Q(s)^{-1}B(s).
\]
Use the [array, realization and flag conventions](Yin_C_F0681_v1.md#statement) there, including centered independent strict upper entries with second absolute moment \(1/n\), independent real diagonals satisfying (D-trunc), arbitrary coupling over sizes and free injectivity of \(Q(s)\).
The blocks are fixed affine pencils.
Use exact Moore–Penrose inversion even on singular samples and the affiliated inverse at the free standard semicirculars.
After a common deterministic diagonal unitary change on the sites assume on the active letters that
\[
 \overline{W_{j,il}}=\sigma_j W_{j,il},\qquad
             |\sqrt n\,W_{j,il}|\le K \quad (i\ne l)
\]
almost surely, with fixed \(K<\infty\) and signs \(\sigma_j\in\{1,-1\}\).
For the negative signs assume almost surely only \(o(n)\) sites with any nonzero diagonal entry.
Letters absent from all the pencils can be discarded.
The bound implies (L-off) on the retained letters.
The argument allows any fixed multiplicities and triangular extensions in the flag, including noiseless auxiliary factors.
It applies on deterministic subsequences with these hypotheses, so signs can also vary by size by partitioning into finitely many subsequences.

Then there is almost sure weak convergence of the eigenvalue probabilities of \(R_n\) to the Brown measure of \(R_\infty\).
Count algebraic multiplicities with weights \(1/(mn)\) for output order \(m\), and use the normalized free channel trace.
The same reasoning gives [the mean and centered-potential conclusions](Yin_C_F0681_v1.md#statement).
In particular, two-point laws with both masses bounded below uniformly are included, without identical distributions.
For example one may take independent centered variance-one Bernoulli variables with different success probabilities in \([1/4,3/4]\), multiply each by \(1/\sqrt n\) or \(\mathrm i/\sqrt n\) according to its letter, reflect and take zero diagonals.
This does not require the [single-entry concentration hypothesis](Yin_C_F0681_v1.md#remaining).

<a id="argument"></a>
## Interpolating on the original rows

The [return obstruction](Yin_C_F0630_v1.md#obstruction) precludes using only the existing abstract estimates on assigned leaves.
We use the equations on an independent rectangle to prove the [simultaneous prescription after (5)](Yin_C_F0681_v1.md#width) for every fixed support bound with the full set of possible leaves.
The gain comes from row sums of the actual entries.
The argument combines the [linear observation of the original equations](Yin_C_F0626_v1.md#linear), the [distinction between real and complex covariance](Yin_C_F0539_v1.md#gaussian) and the [rank count with powers of equations](Yin_C_F0681_v1.md#grid).
Below, the number of copies per row can be a large power of \(n\).
We only need a rank lower bound for their evaluation matrix.

<a id="levels"></a>
## What a bad assignment would give

Use [the three groups, two signed identity drives, ordinary sites and targets](Yin_C_F0681_v1.md#targets) for one selected nonconstant orbit.
The ordinary set is \(O=T^c\) with \(|T|=o(n)\), all diagonal entries there bounded by one and all negative-sign diagonals there zero.
Include as allowed corrections the omitted columns \(W_{j,O,T}\) and the full independent unmasked Gaussian lists from the border, of total width \(o(n)\), with the corresponding conjugated list for the transpose.
In particular the first orientation needs the columns of \(U\), the other the columns of \(\bar V\), for the border \(UV^*\).
These lists are independent circular Gaussians of variance \(1/n\) before restriction and are taken at the deterministic prefix widths there.
All sources are on a bounded number of available sites.
Write \(P\subset O\) for the union of their supports.
Use the same lower bound \(n^{-C}\) on the least stretch of the primary source matrix as there.
All the hypotheses on ordinary sites and available sources are imposed on the original samples before testing the existence of solutions.

Let \(b\) be the number of primary axes, \(d_*\) the dimension per axis of the two vectorized responses at one level, \(s_0\) the count of common equations, \(m_0\) the allowed deletions and \(s_1\) the count of extra equations from the leaves.
Use \(s'=s_0+m_0+s_1\) and
\[
                   c_*=b-d_*+1-s'>0 .
\]
Let \(k_0\) bound the size of each assigned set of leaves.
Fix \(\gamma>0\) and use the cost \(e^{\gamma n/200}\) of the simultaneous prescription.
Choose a fixed level count \(h\) with
\[
                 a h c_*>4(k_0+1),\qquad a=1/20 .
\]
For almost every tuple of \(h\) levels in the disk use [the direct sum at translated levels](Yin_C_F0681_v1.md#levels).
We work for one such fixed tuple, excluding also the finite specialization losses of the fixed tests below at almost every choice of the common variable for almost all offsets.
All dimensions are fixed.
The same omission and Gaussian lists can be used at every level.

Write \(x_i\in\mathbb C^D\), \(D=h b d_*\), for the stacked site vector of all the solutions.
Use \(\mathbb H_j\) for the stacked noise coefficients, with the transpose signs included in the second system, and \(\mathbb H_0\) for the drift.
The ordinary equations are
\[
       \mathbb H_0 x_i+
       \sum_{j>0,\,l\in O} W_{j,il}\mathbb H_j x_l=F_i,\qquad i\in O .
                                                                    \tag{1}
\]
The right sides belong to channel copies of the corrections above plus arbitrary vectors supported on \(P\).
Individual drives still satisfy their prescribed source equations when applying the observation estimates.
Write \(\mathscr T\) for the direct sum of the target spaces over all axes and levels, and \(\mathscr U=\sum_{j>0}\mathbb H_j\mathscr T\).
In particular \(\mathbb H_0\mathscr T\subseteq\mathscr U\).
By the cited joint action, the targets can be used separately at all the levels.
The [signed scalar observation](Yin_C_F0626_v1.md#linear) applied to this stack gives, for fixed \(\beta>0\), eventually almost surely for every solution and every row \(\lambda\),
\[
 \#\left\{l\in O:\max_{j>0}|\lambda\mathbb H_jx_l|
                \ge e^{-3(\log n)^3}\|\lambda|_{\mathscr U}\|\right\}
                         \ge \beta n.                               \tag{2}
\]
Indeed use the [one-list observation for identity drives](Yin_C_F0643_v1.md#prescription) on the simultaneous tuple with the common drives, as in the [signed action calculation](Yin_C_F0655_v1.md#actions).
The selected ideal is contained in every power of the noise ideal, so the trace test there applies to all of its output-to-input actions.
This use precedes the separate matching condition (3) in the signed calculation and requires no such condition.
Cross entries of the resulting block diagonal drive solutions may be taken zero.
The joint ideal contains the selected individual actions with zero on the other summands.
Apply the observation with \(\lambda\mathbb H_j\) for the largest noise restriction on \(\mathscr T\), using finite-dimensional norm comparison and the [Gaussian enlargement](Yin_C_F0631_v1.md#gaussian).
This proves (2) also for rows with zero restriction.

Suppose at least \(\eta n\) sites fail the prescriptions simultaneously at the \(h\) levels with one choice of leaves at each site.
Use [the dual failure test](Yin_C_F0626_v1.md#failure) as in [the several-level equations (10)](Yin_C_F0681_v1.md#parameters).
Take \(S\) of \(\lfloor\tau n\rfloor\) such sites outside \(P\), disjoint from all their assigned leaves, for a sufficiently small fixed \(\tau>0\).
The graph on the failing sites has average degree at most \(2k_0\) on every induced subgraph, so such a choice is possible by greedy selection.
Let \(L_i\subseteq O\setminus S\) be those leaves at \(i\in S\).
At each level, writing \(X_i\) for the \(d_*\)-by-\(b\) matrix of that level, there are rows \(\rho_i,t_i\) with
\[
   \rho_i v_i=1,\qquad
   \Psi_i=\rho_iX_i-t_i
       \begin{pmatrix} C_i\\ \sum_{l\in L_i} D_{il}X_l\end{pmatrix},
                  \qquad \|\Psi_i\|\le C e^{-\gamma n/200}.           \tag{3}
\]
Here \(v_i\) is one vector of a fixed basis of the single-axis target, \(C_i\) collects the common conditions and coordinate deletions and \(D_{il}\) is from the specified finite menu with edge weights.
These choices may differ between levels, except for the fixed leaves.
At each level replace \(X_i\) by \(X_i-v_i\Psi_i\).
This gives exact zeros in (3) since no leaf moves, at total norm cost \(O(\sqrt n e^{-\gamma n/200})\).
The change at each site lies in \(\mathscr T\).
We next explain how the row sums will absorb these changes.

<a id="cap"></a>
## A norm estimate from observations on nearly all sites

The following strengthening of the scalar observation is useful because some components outside the target can be arbitrarily large.
Put \(O'=O\setminus P\).
At the fixed levels above, almost surely eventually, for every solution of (1) and every complex row \(\lambda\), writing \(u_l=\lambda x_l\),
\[
 \#\left\{l\in O': |u_l|\ge c\,\|u_{O'}\|_2/\sqrt n\right\}
                                   \ge c n                           \tag{4}
\]
for a constant \(c>0\).
This estimate is relative to the actual observations off the sources, even when \(\lambda\) kills the target.
Only the span of the allowed right sides is used here.

First record two elementary consequences of the entry bound.
Write \(W_j^\circ\) for the matrix with zero diagonal and \(G_0\) for the concatenation of the unmasked independent Gaussian lists just used.
Almost surely eventually \(\|W_j^\circ\|,\|G_0\|\le C\).
Also for a sufficiently small fixed \(\delta>0\), simultaneously for every \(F\) of at most \(\delta n\) sites,
\[
           s_{\min}\big[ (W^\circ_{j,F^c,F})_{j>0}\quad
                                      (G_0)_{F^c}\big]\ge c_0>0 .   \tag{5}
\]
Empty column lists need no bound.
Indeed for unit vectors the coefficients in the bilinear norm tests, expressed in independent raw entries, have squared sum at most \(C/n\) by Hermitian reflection.
A centered real variable in \([-K,K]\) has moment generating function bounded by \(e^{K^2t^2/2}\) by convexity and the bound on \(\cosh\).
This and the Gaussian identity give tails \(C e^{-c n t^2}\) by the exponential Markov inequality on both components.
Fixed \(1/4\)-nets of the unit spheres with at most \(9^{2d}\) points in complex dimension \(d\), by packing, give the norm bounds with exponentially small failure for a sufficiently large constant.
For fixed \(F\) and a fixed unit column argument in (5), the independent row outputs after multiplication by \(\sqrt n\) have second absolute moment one and bounded fourth moments by those tails.
Cauchy–Schwarz on the set of squared modulus at least \(1/2\) gives a positive lower bound on its probability.
Exponential Markov on the independent indicators gives a positive fraction of such rows outside probability \(e^{-c' n}\).
A fixed sufficiently fine net using the norm bounds gives the assertion.
Its logarithmic cost is \(O(\delta n)+o(n)\) and the set count costs \(O(\delta\log(1/\delta)n)\), so choose \(\delta\) small.
The bounds are imposed before selecting any omitted sets.

To prove (4), use the [minimal pair for a trace observation](Yin_C_F0622_v1.md#argument) on \(D\) copies of the stacked tuple.
In copy \(j\) use the solution multiplied by \(\lambda_j\) and observe its \(j\)-th input coordinate, summing over the copies.
Thus the pair and the observed row are fixed independently of \(\lambda\).
Write \(y_i\) for the resulting coordinates in the input row basis on \(O'\), \(L_j\) for the reduced coefficients and \(b_0\) for the observed row, so \(b_0 y_i=u_i\).
The reduced equations on \(O'\) have right sides in copies of the omitted columns on \(T'=T\cup P\) and of \(G_0\), by moving all source sites to the omissions.
The tuple admits an invertible substitution by [the simultaneous construction](Yin_C_F0681_v1.md#levels).
We use two injectivity statements in the reduced tuple.
On \(K_0=\bigcap_{j>0}\ker L_j\) the drift \(L_0\) is injective by that substitution and \(b_0\) is injective by [minimality of the pair](Yin_C_F0622_v1.md#noise).

Suppose \(|u_i|\le v\) on all but \(\delta n/8\) sites of \(O'\), where \(v>0\).
Take an observed subset \(J\) of \(\lfloor(1-\delta/3)n\rfloor\) such sites.
We claim that \(\|\pi_{K_0^\perp}y_i\|\le C v\) except on at most \(\delta n/8\) sites of \(O'\).
In detail use the [finite dual equations](Yin_C_F0622_v1.md#reconstruct) with the observed fraction and the complementary fraction bounded below by \(\delta/4\).
Take the parameter \(\rho\) of the [weighted inequality](Yin_C_F0622_v1.md#noise) below \(\delta/8\) so that the whole \(J\) is admissible in the two-type vector estimate.
Take the finite space large enough for \(N_m\) there to span the full noise row space over the base field.
At \(i\in J\) use the entire evaluation on \(Q_m\) in those equations.
Elsewhere restrict to \(N_m\), equivalently project off \(\operatorname{ann}(N_m)\).
This leaves the noise terms unchanged and the lost drift is killed on the unobserved sites.
The full residual is zero after including the omitted columns.
The observation vector on \(J\) consists of the \(u_i\) multiplied by fixed values of functions, so has norm at most \(C\sqrt n\,v\).
Apply [the vector bound (2)](Yin_C_F0494_v1.md#statement) with the [free omitted columns](Yin_C_F0495_v1.md#omissions) and the [Gaussian realization in extra colors](Yin_C_F0623_v1.md#spread).
Here the deterministic first interval omitted in \(T\) suffices for the Gaussian lists, as in that proof.
Use the vector bound before passing to the estimate on inverse rows.
It bounds the restricted evaluations by \(C'v\) off the stated small fraction by homogeneity.
These evaluations recover \(\pi_{K_0^\perp}y_i\) with bounded cost at the regular levels, by the noise row span, proving the claim.
This use retains the first noise quotient, before any subsequent kernel removals.

On \(J\) outside these further exceptions the whole \(y_i\) is bounded by \(C''v\), since \(b_0\) detects \(K_0\).
Take \(F\) to be the complement in \([n]\) of these good observed sites, so \(T'\subseteq F,\ |F|\le\delta n\).
The drift, diagonal terms and ordinary noise on \(F^c\) contribute at most \(C\sqrt n\,v\) in norm to the equations there.
The remaining terms consist of the columns in (5) with coefficients \(L_j y_l\) for \(l\in F\setminus T'\) and the omitted and Gaussian correction coefficients, with signs chosen by moving terms to the left.
Apply (5) in each output coordinate.
All these coefficients together have norm at most \(C\sqrt n\,v\).
Thus the noise on \(O'\) and the full right sides there are bounded by \(C\sqrt n\,v\), by the norm bounds and the bounded ordinary diagonal.
For the diagonal terms on the exceptional sites one uses \(W_{j,ll}L_j y_l\) directly.
The reduced equations now bound \((L_0 y_i)_{i\in O'}\) by the same quantity.
The drift and noises together are injective, so \(\|u_{O'}\|_2\le C\sqrt n\,v\).
Taking small \(v\) relative to a nonzero norm proves (4), and the zero case is immediate.

<a id="whitening"></a>
## A common normalization before sampling rows

For each active letter put \(\theta_j=1\) for sign \(+1\) and \(\theta_j=\mathrm i\) for sign \(-1\).
Write
\[
      W_{j,il}=n^{-1/2}\theta_j \xi_{il,j}\qquad(i\ne l).
\]
The real raw variables are centered of variance one and bounded by \(K\), also in the reverse orientation.
Let \(g_0\) be the number of letters and set
\[
    w_{lj}=\theta_j\mathbb H_j x_l,\qquad
    B=\operatorname{span}_{\mathbb C}\{w_{lj}:l\in O',\ j>0\},\qquad
    r=\dim B .
\]
Then \(\mathscr U\subseteq B\) by (2).
Skip a zero target.
For a nonzero target \(r\ge1\), by the drift containment and the invertible substitution.

Apply (4) to the scalar rows of each noise image, choosing the letter with largest squared norm for any given functional on \(B\).
Consequently for
\(M=n^{-1}\sum_{l\in O',j>0} w_{lj}w_{lj}^*\) and every row \(\lambda\),
\[
        \max_j|\lambda w_{lj}|\ge c'\sqrt{\lambda M\lambda^*}
                     \quad\text{on at least }c'n\text{ sites}.        \tag{6}
\]
Moreover (2) implies \(\sqrt{\lambda M\lambda^*}\ge e^{-4(\log n)^3}\|\lambda|_{\mathscr U}\|\).
Choose a complex isomorphism \(A:B\to\mathbb C^r\) with \(A M A^*=I_r\).
For \(u\in\mathscr U\), duality gives \(\|Au\|\le e^{4(\log n)^3}\|u\|\) using the preceding inequality on rows of \(A\).
There is no bound required on \(A\) in the other directions.

Discard sites with \(\max_j\|A w_{lj}\|>C_0\), where \(C_0\) is so large that these number fewer than \(c'n/8\) by the normalized sum of squares.
Take \(\tau\) so small that removing \(S\) and all their assigned leaves also costs fewer than \(c'n/8\).
For any sufficiently small fixed \(\lambda_0>0\) there exists a set \(J_1\) of \(\lfloor\lambda_0 n\rfloor\) remaining sites such that the covariance on it, still divided by \(n\), is bounded below by \(c_{\lambda_0}I_r\) in these coordinates.
Indeed, for each unit row, sampling uniformly without replacement preserves a positive fraction of the count in (6) with probability tending to one by the variance bound for that count.
Take a fixed fine net of unit rows and use the cap \(C_0\) to extend this property with half the lower threshold.
Adjust \(A\) on the left by a bounded invertible matrix to give
\[
  v_{lj}=A w_{lj},\qquad
    n^{-1}\!\!\sum_{l\in J_1,j>0}v_{lj}v_{lj}^*=I_r,\qquad
    \max_{l\in J_1,j>0}\|v_{lj}\|\le C_{\lambda_0},\qquad
    \|A|_{\mathscr U}\|\le C_{\lambda_0}e^{4(\log n)^3}.                \tag{7}
\]
We use the adjusted map henceforth.
The constants can depend on the fixed levels.
The size fraction \(\lambda_0\) will be chosen after \(\tau\).
Selection of \(J_1\) at a successful witness will be covered by a union over all possible sets.

<a id="table"></a>
## Polynomially many independent copies per row

Fix all the site sets, including \(S,J_1\) and the leaves.
Write \(I=O\setminus J_1\).
Expose all entries apart from the rectangle from \(I\) to \(J_1\) and its reflections, leaving its raw entries independent.
Expose the Gaussian lists and the auxiliary edge records outside this rectangle.
In particular all weights of the assigned leaves are exposed since their edges lie within \(I\).
Never condition on the successful choice of any set or on the needed estimates.
At fixed sets, consider first a deterministic list \(v_{lj}\) satisfying the covariance and cap in (7).
For one row the normalized sum is
\[
             Z_i=\frac1{\sqrt n}\sum_{l\in J_1,j>0}\xi_{il,j}v_{lj}.
\]
The following decomposition is common to all rows since each scalar variance is one.
In the real space underlying \(\mathbb C^r\) diagonalize the real covariance of \(Z_i\).
Keep the \(R\) eigenvalues \(\lambda_t\ge n^{-1/4}\), using real unit eigenvectors \(e_t\) interpreted as complex vectors in \(\mathbb C^r\).
There is a representation
\[
  Z_i=L z_i+\varepsilon_i,\quad
  L=[\sqrt{\lambda_t}e_t]_{t=1}^R,\qquad
  z_i=\sum_{l,j}\xi_{il,j} a_{lj}\in\mathbb R^R,\qquad
  \varepsilon_i=\sum_{l,j}\xi_{il,j} c_{lj}\in\mathbb C^r.              \tag{8}
\]
Here the \(a_{lj}\) are the real projections of \(v_{lj}/\sqrt n\) divided coordinatewise by the square roots of the kept eigenvalues, and \(c_{lj}\) are the discarded projections.
Consequently
\[
 \sum a_{lj}a_{lj}^{\mathsf T}=I_R,\quad
      \max\|a_{lj}\|\le C_{\lambda_0} n^{-3/8},\quad
      \sum\|c_{lj}\|^2\le2r n^{-1/4}.
\]
By (7), summing \(\lambda_t e_t e_t^*\) over **all** real eigenvectors gives \(I_r\) as a complex covariance.
Hence \(L L^*\ge(1-2r n^{-1/4})I_r\) when \(L\) acts complex linearly on \(\mathbb C^R\).
In particular \(r\le R\le 2r\) and \(L\) has a complex right inverse of norm at most two.
No lower bound is needed on the discarded real eigenvalues.

Let \(d_n\) be the largest odd positive integer at most \(n^a\), with \(a=1/20\).
Set \(M_1=d_n^R\) and for each row in \(I\) take \(M_1\) independent copies of its original rectangle entries, independently between rows.
Use \(z_{i,p},\varepsilon_{i,p}\) for the corresponding sums, \(1\le p\le M_1\).
Given any fixed \(\delta_1>0\) and \(B_1>0\), except with conditional probability at most \(e^{-B_1 n\log n}\), the following holds simultaneously for every admissible pair of lists \(a_{lj},c_{lj}\).
Outside a set of at most \(\delta_1 n\) rows depending on the lists, each row \(i\) obeys
\[
 \max_p\|z_{i,p}\|_\infty\le C_1\log n,\qquad
 \max_p\|\varepsilon_{i,p}\|\le C_1 n^{-1/8}\log n,                    \tag{9}
\]
and every axis-parallel cube of side \(1/d_n\) contains at most \(C_1(\log n)^2\) of the \(z_{i,p}\) in that row, counted with multiplicity.
The admissible lists are precisely those meeting the three coefficient bounds after (8), with dimensions fixed.
The constants can be taken fixed for the chosen fractions and dimensions.

For the proof, with deterministic coefficients the tail estimate used in (5) gives failure of (9) with probability \(e^{-c(\log n)^2}\) after a union over all copies in one row.
The small-box estimate
\[
          \sup_{u\in\mathbb R^R}
             \mathbb P\{\|z_i-u\|_\infty\le 4/d_n\}\le C d_n^{-R}      \tag{10}
\]
follows by the [Gaussian Fourier majorant](Yin_C_F0351_v6.md#border-tests).
Indeed for a bounded centered variance-one \(\xi\), using an independent copy and \(1-\cos t\ge c t^2\) for small \(t\), its characteristic function satisfies \(|\phi_\xi(t)|\le e^{-c t^2}\) for \(|t|\le c_K\).
Thus the characteristic function of \(z_i\) is bounded by \(e^{-c\|t\|^2}\) for \(\|t\|\le c' n^{3/8}\).
The indicator in (10) is bounded by \(e^{8R}\exp(-d_n^2\|z_i-u\|^2/2)\).
Taking a standard real Gaussian \(G\) in \(\mathbb R^R\), its expectation after removing the constant is bounded by the expectation of the modulus of that characteristic function at \(d_n G\).
The Gaussian integral on the indicated range is at most \(C d_n^{-R}\) and the tail is smaller.
Each fixed cube of side \(4/d_n\) therefore has bounded expected occupancy.
The binomial bound \((e C/k)^k\) for occupancy at least \(k\), obtained by choosing \(k\) of the copies, at \(k=\lceil(\log n)^2\rceil\) pays for a polynomial grid of such cubes in the box (9).
Use mesh \(1/d_n\) to cover arbitrary smaller cubes, allowing also displacements of the points of at most \(1/(4d_n)\).

For fixed lists the probability of at least \(\delta_1 n\) failed rows is at most \(2^n e^{-c\delta_1 n(\log n)^2}\) by independence.
A net with Euclidean mesh \(n^{-3}\) inside the admissible lists has size \(\exp(O(n\log n))\), since they are bounded in \(O(n)\) real parameters.
On every copy the total perturbation from this net is at most \(C\sqrt n\, n^{-3}\) by the entry bound.
This proves the assertion, including uniformity for lists chosen from the realized entries.
It involves no net in the unbounded coordinates of \(x\) or \(A\).

<a id="equations"></a>
## Exact equations with a rank surplus

Take a word \(\omega\in[M_1]^I\) choosing one copy per row.
Suppose the corresponding sample has a witness of (1)–(3) with all the preceding estimates for the chosen sets and dimensions.
Use a set \(I_0\subseteq I\) of good rows of (9) and the occupancy bound for those lists, omitting at most \(\delta_1 n\) rows.
Let \(x'_I\) denote the solution entries corrected in (3).
In the old equations take \(\mathbb H_{I,I}\) to include the drift.
Then, for every \(i\in I_0\),
\[
   F_i-(\mathbb H_{I,I}x'_I)_i
           = A^{-1} L u_i,\qquad
    u_i\in\mathbb C^R,\qquad
    \|u_i-z_{i,\omega_i}\|
                  \le C n^{-1/8}\log n.                             \tag{11}
\]
Indeed before correction the left side is \(A^{-1} Z_i\) at the designated copy.
The correction changes that side in \(\mathscr U\subseteq B\).
By (7), the norm bound on the ordinary old matrix and (3), its image under \(A\) is at most \(C\sqrt n e^{4(\log n)^3-\gamma n/200}\).
Use (8), (9) and the complex right inverse of \(L\) to absorb both this error and the discarded projection.
Here \(A^{-1}\) is the inverse from \(\mathbb C^r\) onto \(B\).
Allowing all \(R\) complex variables per good row in (11) keeps the equations holomorphic in their variables.
Their values at the selected witnesses are close to real points.

Consider the following complex polynomial equations of degree at most two in independent variables.
Use (3) with \(\Psi_i=0\) on \(S\), imposing \(\rho_i v_i=1\) by affine coordinates, and impose
\[
       F_i-(\mathbb H_{I,I}x'_I)_i-P_0 u_i=0,\qquad i\in I_0 ,         \tag{12}
\]
where \(P_0\) is a common free \(D\)-by-\(R\) matrix with witness value \(A^{-1}L\).
The allowed \(F_I\) cost \(o(n)\) complex scalar variables, since their omitted columns are exposed and the source support is bounded.
Include the common equations, the \(h(d_*-1+s')|S|\) parameters for the individual multipliers and rows, and \(R g_0 |J_1|\) variables for the real list \(a_{lj}\) in (8), now treated as complex variables.
No relation defining this list in terms of \(x\) is needed in the count.
These are the only list variables needed in the evaluation polynomials below.
In total the variable count is at most
\[
   m'=D|I|+R|I_0|+h(d_*-1+s')|S|
                  +R g_0 |J_1|+o(n).                                \tag{13}
\]

The rank of (12) in \(x'_I\) alone is at least \(D|I_0|-D(|T|+|J_1|)-o(n)\).
In fact the whole stacked pencil has nullity \(o(n)\) eventually almost surely by [the weak singular argument](Yin_C_F0626_v1.md#variables), applied to the diagonal flags as in [the several-level rank test](Yin_C_F0681_v1.md#rank).
The signed corrections on the omitted diagonals change rank by \(o(n)\).
Delete the rows outside \(I_0\) and then the input sites outside \(I\).
Only this old rank lower bound is imposed at fixed sets.
The differential of (3) restricted to the kernel of the differential of (12) maps onto all \(h b |S|\) coordinates.
Indeed, holding all multipliers fixed, vary \(X_i\) along \(v_i\) with an arbitrary row of length \(b\) separately at each level and site in \(S\).
No leaf changes.
The contribution to (12) lies in \(\mathscr U\) at every tested row and can be canceled by the variations of \(u_i\), since \(\operatorname{ran}P_0=B\).
Thus we have rank at least
\[
          q'=D|I_0|-D(|T|+|J_1|)-o(n)+h b |S| .                     \tag{14}
\]
The estimates with \(o(n)\) may throughout be imposed with sufficiently small fixed fractional allowances and integer rounding on the actual samples.
There is no required rate of convergence to zero in the almost sure input statements.

<a id="rank"></a>
## Polynomial evaluation at nearby real points

First keep common choices of the good row set, the discrete data in (3) and \(q'\) of the equations with independent differentials at the witnesses.
These choices use \(\exp(O(n))\) possibilities once the leaves have been fixed.
The polynomials for the equations are now common to the words, since they use only old entries and old edge records.
For each distinct restriction of a successful word to \(I_0\) keep one witness.
Let \(N\) count the retained words.

For an odd integer \(d\) use the polynomial
\[
                   K_d(t)=\frac{\sin(d\arcsin t)}{d t},
                       \qquad K_d(0)=1 .
\]
Expanding the sine of the multiple angle gives a polynomial of degree at most \(d-1\), since all cosine powers in the numerator are even.
For \(d=d_n\), \(|\operatorname{Re}t|\le1/2\), \(|\operatorname{Im}t|\le C n^{-1/8}\), it satisfies
\[
              |K_d(t)|\le \frac{C'}{1+d|\operatorname{Re}t|},
   \qquad K_d(t)=1+o(1)\quad\text{if } |t|\le C n^{-1/8}.             \tag{15}
\]
Indeed the branch of \(\arcsin\) at zero has bounded derivative here, so the imaginary part of its multiple by \(d\) is \(o(1)\).
The sine is bounded, and for \(d|t|\le1\) its modulus is \(O(d|t|)\).
The limit near zero follows by expansion since \(d n^{-1/8}\to0\).

Put \(H_n=8(C_1+1)\log n\).
For each retained word define the polynomial in the \(u_i\) and common list variables \(a_{lj}\) by
\[
        p_\omega=\prod_{i\in I_0}\prod_{t=1}^R
         K_{d_n}\left(
             \frac{u_{i,t}-\sum_{l\in J_1,j>0}
                       \xi^{(\omega_i)}_{il,j}a_{lj,t}}{H_n}\right).
                                                                    \tag{16}
\]
The superscript refers to the copy in the fixed table.
At each witness, even in a column belonging to a different word, it is the **witness's** list that produces the real centers of the polynomials.
All centers in that row satisfy (9).
By (11) and (15), the diagonal entries of the evaluation matrix are nonzero and of modulus at least \(2^{-R|I_0|}\) eventually.
For a fixed witness and a single good site \(i\), the sum over its \(M_1\) possible labels of the squared moduli of its factors in (16) is at most
\[
                        C(\log n)^{R+2}.                             \tag{17}
\]
Indeed place cubes of side \(1/d_n\) on a grid translated by \(\operatorname{Re}u_i\).
Each cube contains at most \(C_1(\log n)^2\) centers by the uniform table bound.
By (15), summing the remaining bound over the indices of the grid costs at most
\[
           \left(C\sum_{k\in\mathbb Z}(1+|k|/H_n)^{-2}\right)^R
                                              \le (C' H_n)^R ,
\]
where the constant accounts also for adjacent cubes.
Summing the products over all words on \(I_0\) therefore bounds the squared row norms of the evaluation matrix by \(\exp(O(n\log\log n))\).

Divide each row by its diagonal value.
The resulting matrix \(E\) has trace \(N\) and squared Frobenius norm at most \(N\exp(O(n\log\log n))\).
Since \(|\operatorname{Tr}E|\le\sqrt{\operatorname{rank}E}\|E\|_{\rm F}\) by singular decomposition, there are at least \(N\exp(-O(n\log\log n))\) independent columns.
Their polynomials have independent evaluations on the witnesses.

Use the [multiplication by powers of the equations](Yin_C_F0681_v1.md#grid).
If \(f_1,\ldots,f_{q'}\) denote the common equations chosen in (14), all products of these independent columns' polynomials with \(f^\nu\), \(|\nu|\le n d_n\), are linearly independent.
Indeed take the least total exponent in a nontrivial relation.
The homogeneous part of this order at each witness is a polynomial in the independent differentials with coefficients the corresponding linear combinations of evaluations.
Each combination vanishes at every witness, contrary to column independence.
The total degrees are bounded by \(C n d_n\), because \(R\) is fixed and each equation has degree at most two.
The monomial count yields
\[
       N e^{-O(n\log\log n)}\binom{nd_n+q'}{q'}
                       \le \binom{Cnd_n+m'}{m'}.
\]
Using \(q',m'=O(n)\) and the binomial product bounds, this gives
\[
                   \log N\le (m'-q')\log d_n+O(n\log\log n).         \tag{18}
\]
We have used no realification of the old complex unknowns and no uniform conditioning bound on \(P_0\).

<a id="probability"></a>
## Counting the assignments once

To apply (18), first fix the sets, dimensions and assignments of leaves, exposing the old entries as above.
Use the normalized probability on words in the fresh table.
There are at most \(M_1^{|I|-|I_0|}\) extensions of each restriction, and taking the union over the good sets, equation indices and finite choices already indicated costs only \(\exp(O(n))\).
By (13), (14) and (18), on every passing table the logarithm of the successful fraction is at most
\[
 \left[-h c_* |S|+D\delta_1 n+
        (D+R g_0)|J_1|+o(n)\right]\log d_n+O(n\log\log n).             \tag{19}
\]
The cancellation of \(R|I_0|\) uses \(M_1=d_n^R\).
Take first \(\delta_1\), then \(\lambda_0\) and all the sublinear allowances small enough that the bracket is at most \(-3h c_* |S|/4\).
The positive fraction \(\tau\) used in \(|S|=\lfloor\tau n\rfloor\) was chosen before these constants.
The bound is uniform over the finitely many \(r,R\).
The table estimate allows \(B_1\) as large as needed after the fractions are fixed.
Each word alone realizes the original conditional law of the independent rectangle.
Taking expectation of the fraction and charging the failed tables thus bounds the conditional probability of these witnesses for fixed sets and assignments by
\[
                      \exp(-a h c_* |S|\log n/2)
\]
for large \(n\), regardless of the exposed values.
The rank and norm tests on old data, the availability of the correction, the covariance identities and the cap can simply be required in the witness event.
At a fixed tuple of levels the finite-dimensional tests and existence of witnesses allow the [usual measurable choices](Yin_C_F0583_v1.md#convention).
No probability estimate on a law conditioned on these tests occurs here.

All site sets apart from the individual leaf assignments cost \(\exp(O(n))\).
The assignments cost at most \(n^{k_0|S|}\exp(O(n))\), since leaf indices are fixed over all \(h\) levels and each edge has only the prescribed finite menus.
If an edge mark is used in the test, its own record is exposed at the fixed choices.
The inequality \(a h c_*>4(k_0+1)\) leaves a summable bound.
The almost sure ordinary, observation, support and rank tests used to produce the witnesses hold eventually on the original samples.
This excludes the simultaneous failure at any fixed positive site fraction for almost every fixed tuple of levels, almost surely along the sequence.

<a id="conclusion"></a>
## Application to the actual alternative and limits of the method

Apply the [product area argument](Yin_C_F0681_v1.md#area).
For each fixed disk and fixed positive site and area tolerances \(\eta_0,\epsilon_0\), failure on more than \(\epsilon_0\) of the disk for one assignment at each of at least \(\eta_0 n\) sites would give \(h\)-tuples with at least \(\eta_0\epsilon_0^h n/2\) simultaneous failures on product area fraction at least \(\eta_0\epsilon_0^h/2\).
Use the preceding proof at a smaller positive fraction.
The existence test at the separate levels uses the single-level data and is measurable without choosing any joint algebra as a function of offsets.
Fubini and dominated convergence give an almost sure contradiction.
This proves the prescription after (5) there, allowing every assignment of the bounded support and permitting a different exceptional area for each.
The same proof with the transposed coefficients applies in the reverse endpoint order.

For clarity, the following are the parameters for the rest of the [ordered comparison](Yin_C_F0681_v1.md#ordered).
Use option 1, \(A_n=\lfloor\sqrt n\rfloor\), \(B_*=12\), \(g=\gamma n\) for each fixed positive \(\gamma\).
Choose the width \(b\) for \(c_*>0\) after the common equation and deletion counts and the \(2d^2\) additional rows there.
The [two cuts and finite conditional alphabets](Yin_C_F0681_v1.md#cuts) use (L-off), independently of the fresh tables in the proof above.
Use the [primary cube](Yin_C_F0681_v1.md#disk) and [ordered packets](Yin_C_F0681_v1.md#packets) with this \(B_*\).
Only after the packet length \(k_2\) is fixed choose \(k_0=2k_2\) and the level count \(h\) used above.
The number of levels changes neither the needed primary width nor the common equation counts at one level.
The independent rectangle argument supplies an eventual test on the original samples and introduces no new event to be conditioned on at the alternative.

In particular the positive label at a secondary center at each alternative now permits both signed site responses and the extra leaf equations for the actual change, with the allowed loss of area.
The equal nullity label gives the same border width.
The [two resolvent identities and fixed prediction space](Yin_C_F0681_v1.md#prediction) therefore use exactly the three-group inverse for \(R_n\) with both orientations on a single choice of axes.
The derivative, centered by the base determinant heights as there, gives the same prediction space of dimension at most \(nA_n^{-1/3}\) and menu count \(\exp(O(n\log A_n))\).
For \(k_n=\lceil(\log A_n)^4\rceil,\ l_n=\lceil(\log A_n)^2\rceil\) one has \(\sum_n k_n A_n^{-B_*}<\infty\), \(k_n A_n^{-1/6}\to0\), \(k_n/l_n\to\infty\) and \(g l_n/(n\log A_n)\to\infty\).
Thus the [disk and probe bounds](Yin_C_F0681_v1.md#limit), [transfer to the derivative](Yin_C_F0681_v1.md#filters) and [signed determinant comparison](Yin_C_F0681_v1.md#determinants) apply unchanged.
If there is no nonconstant type the empty comparison there already suffices.
This yields the asserted conclusion on the actual samples with no independence assumption across sizes.

The proof above uses bounded raw entries both for (5) and for the table estimate.
For instance take normalized centered Bernoulli entries of variance \(1/n\) with success probability \((\log\log n)/n\).
Their larger modulus is \(O((\log\log n)^{-1/2})\), so they satisfy (L-off), while a column outside its successes is constant.
Two columns with the same success probability agree on all but \(o(n)\) rows with probability tending to one.
Selecting \(F\) to contain those columns and the rows with a success in either column violates (5) for that letter with positive sign.
This obstructs this route to (4) in the unrestricted case.
It gives no counterexample to the spectral limit.

## Current assessment

[Selected decision](#decision-bounded-signs-reviewed)

## Assessment history

### Decision bounded-signs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:15 |
| status | open |
| reason | The proposed simultaneous prescription uses a polynomial number of real row samples per site and a complex right inverse for corrections. The covariance normalization, rank count and almost sure conclusion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounded signed letters](#statement) | Almost sure weak convergence through singular sizes, the centered statements and simultaneous prescription with a fixed support bound. |
| argument | [Proof](#argument) | Whole argument on the signed option with polynomially many independent copies per row. |
| support | [Observation](#cap) | Uniform cap and a lower singular estimate with arbitrary sublinear omissions. |
| support | [Normalization](#whitening) | Complex covariance on the actual span before using real coordinates. |
| support | [Fresh tables](#table) | Uniform occupancy and truncation of real directions. |
| support | [Equations](#equations) | Common complex lift, independent differentials and old variables. |
| support | [Polynomial rank](#rank) | Evaluation at complex witnesses near real centers and powers of the equations. |
| support | [Probabilities](#probability) | Exponent after summing leaf assignments once. |
| support | [Convergence](#conclusion) | Ordered comparisons, actual samples, couplings and the sparse limitation. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation with the Moore–Penrose convention. |
| dependency | [the mean and centered-potential conclusions](Yin_C_F0681_v1.md#statement) | Realization, flags, signed option, mean and centered conclusions. |
| dependency | [single-entry concentration hypothesis](Yin_C_F0681_v1.md#remaining) | Distinction from earlier single-entry assumptions. |
| dependency | [return obstruction](Yin_C_F0630_v1.md#obstruction) | Limitation of abstract return counts. |
| dependency | [simultaneous prescription after (5)](Yin_C_F0681_v1.md#width) | Precise prescription, allowed supports, conditions, and area conventions with the alphabet restriction removed. |
| dependency | [signed scalar observation](Yin_C_F0626_v1.md#linear) | Scalar observation and observation of the original equations. |
| dependency | [distinction between real and complex covariance](Yin_C_F0539_v1.md#gaussian) | Why a real covariance may have smaller dimension than its realification from the complex covariance. |
| dependency | [multiplication by powers of the equations](Yin_C_F0681_v1.md#grid) | Use of powers of equations at independent differentials. |
| dependency | [the three groups, two signed identity drives, ordinary sites and targets](Yin_C_F0681_v1.md#targets) | Full physical groups, targets, corrections and source hypotheses. |
| dependency | [the simultaneous construction](Yin_C_F0681_v1.md#levels) | Direct sum on translated levels and separation. |
| dependency | [one-list observation for identity drives](Yin_C_F0643_v1.md#prescription) | Action span of the prescribed drives. |
| dependency | [signed action calculation](Yin_C_F0655_v1.md#actions) | Joint action with signed transpose and no matching condition at this step. |
| dependency | [Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) | Gaussian prefixes in the two orientations. |
| dependency | [the dual failure test](Yin_C_F0626_v1.md#failure) | A row witnessing failure under the linear conditions. |
| dependency | [the several-level equations (10)](Yin_C_F0681_v1.md#parameters) | Assigning a common set of leaves over translated levels. |
| dependency | [minimal pair for a trace observation](Yin_C_F0622_v1.md#argument) | Fixed minimal input and output row bases. |
| dependency | [weighted inequality](Yin_C_F0622_v1.md#noise) | Drift and observation on the noise kernel, and the weighted inequality. |
| dependency | [finite dual equations](Yin_C_F0622_v1.md#reconstruct) | First set of finite rows before iterative kernel removal. |
| dependency | [the vector bound (2)](Yin_C_F0494_v1.md#statement) | Vector estimate before extraction of the inverse. |
| dependency | [free omitted columns](Yin_C_F0495_v1.md#omissions) | Moving the omitted and source sites outside the square. |
| dependency | [Gaussian realization in extra colors](Yin_C_F0623_v1.md#spread) | Realizing the auxiliary Gaussian columns. |
| dependency | [Gaussian Fourier majorant](Yin_C_F0351_v6.md#border-tests) | Fixed-dimensional Fourier estimate for small cubes. |
| dependency | [the weak singular argument](Yin_C_F0626_v1.md#variables) | Nullity bounds from the ordinary singular laws. |
| dependency | [the several-level rank test](Yin_C_F0681_v1.md#rank) | Repeated systems on old rows and the total nullity estimate. |
| dependency | [usual measurable choices](Yin_C_F0583_v1.md#convention) | Prescribed finite-dimensional and measurable witnesses. |
| dependency | [product area argument](Yin_C_F0681_v1.md#area) | Uniform exceptional area per assignment. |
| dependency | [ordered comparison](Yin_C_F0681_v1.md#ordered) | The signed option after supplying a simultaneous prescription. |
| dependency | [two cuts and finite conditional alphabets](Yin_C_F0681_v1.md#cuts) | Primary and secondary record construction and alphabets. |
| dependency | [primary cube](Yin_C_F0681_v1.md#disk) | Selecting and grouping many primary changes. |
| dependency | [ordered packets](Yin_C_F0681_v1.md#packets) | Ordered packets on a rare event. |
| dependency | [two resolvent identities and fixed prediction space](Yin_C_F0681_v1.md#prediction) | Both resolvent identities and the prediction space. |
| dependency | [disk and probe bounds](Yin_C_F0681_v1.md#limit) | Disk tolerances, summability and almost sure convergence. |
| dependency | [transfer to the derivative](Yin_C_F0681_v1.md#filters) | Transfer from successful probes and quantitative dimension losses. |
| dependency | [signed determinant comparison](Yin_C_F0681_v1.md#determinants) | Limit with the actual denominator and the common site exclusions. |

### Decision bounded-signs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:23 |
| status | proved |
| reason | The independent review verifies the cap for every scalar row, complex lifting of the real coordinates, the polynomial evaluation rank and the exponent after a single count of the assignments. The resulting simultaneous prescription supplies the almost sure conclusion on the given signed arrays. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounded signed letters](#statement) | Almost sure weak convergence through singular sizes, the centered statements and simultaneous prescription with a fixed support bound. |
| argument | [Proof](#argument) | Whole argument on the signed option with polynomially many independent copies per row. |
| support | [Observation](#cap) | Uniform cap and a lower singular estimate with arbitrary sublinear omissions. |
| support | [Normalization](#whitening) | Complex covariance on the actual span before using real coordinates. |
| support | [Fresh tables](#table) | Uniform occupancy and truncation of real directions. |
| support | [Equations](#equations) | Common complex lift, independent differentials and old variables. |
| support | [Polynomial rank](#rank) | Evaluation at complex witnesses near real centers and powers of the equations. |
| support | [Probabilities](#probability) | Exponent after summing leaf assignments once. |
| support | [Convergence](#conclusion) | Ordered comparisons, actual samples, couplings and the sparse limitation. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation with the Moore–Penrose convention. |
| dependency | [the mean and centered-potential conclusions](Yin_C_F0681_v1.md#statement) | Realization, flags, signed option, mean and centered conclusions. |
| dependency | [single-entry concentration hypothesis](Yin_C_F0681_v1.md#remaining) | Distinction from earlier single-entry assumptions. |
| dependency | [return obstruction](Yin_C_F0630_v1.md#obstruction) | Limitation of abstract return counts. |
| dependency | [simultaneous prescription after (5)](Yin_C_F0681_v1.md#width) | Precise prescription, allowed supports, conditions, and area conventions with the alphabet restriction removed. |
| dependency | [signed scalar observation](Yin_C_F0626_v1.md#linear) | Scalar observation and observation of the original equations. |
| dependency | [distinction between real and complex covariance](Yin_C_F0539_v1.md#gaussian) | Why a real covariance may have smaller dimension than its realification from the complex covariance. |
| dependency | [multiplication by powers of the equations](Yin_C_F0681_v1.md#grid) | Use of powers of equations at independent differentials. |
| dependency | [the three groups, two signed identity drives, ordinary sites and targets](Yin_C_F0681_v1.md#targets) | Full physical groups, targets, corrections and source hypotheses. |
| dependency | [the simultaneous construction](Yin_C_F0681_v1.md#levels) | Direct sum on translated levels and separation. |
| dependency | [one-list observation for identity drives](Yin_C_F0643_v1.md#prescription) | Action span of the prescribed drives. |
| dependency | [signed action calculation](Yin_C_F0655_v1.md#actions) | Joint action with signed transpose and no matching condition at this step. |
| dependency | [Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) | Gaussian prefixes in the two orientations. |
| dependency | [the dual failure test](Yin_C_F0626_v1.md#failure) | A row witnessing failure under the linear conditions. |
| dependency | [the several-level equations (10)](Yin_C_F0681_v1.md#parameters) | Assigning a common set of leaves over translated levels. |
| dependency | [minimal pair for a trace observation](Yin_C_F0622_v1.md#argument) | Fixed minimal input and output row bases. |
| dependency | [weighted inequality](Yin_C_F0622_v1.md#noise) | Drift and observation on the noise kernel, and the weighted inequality. |
| dependency | [finite dual equations](Yin_C_F0622_v1.md#reconstruct) | First set of finite rows before iterative kernel removal. |
| dependency | [the vector bound (2)](Yin_C_F0494_v1.md#statement) | Vector estimate before extraction of the inverse. |
| dependency | [free omitted columns](Yin_C_F0495_v1.md#omissions) | Moving the omitted and source sites outside the square. |
| dependency | [Gaussian realization in extra colors](Yin_C_F0623_v1.md#spread) | Realizing the auxiliary Gaussian columns. |
| dependency | [Gaussian Fourier majorant](Yin_C_F0351_v6.md#border-tests) | Fixed-dimensional Fourier estimate for small cubes. |
| dependency | [the weak singular argument](Yin_C_F0626_v1.md#variables) | Nullity bounds from the ordinary singular laws. |
| dependency | [the several-level rank test](Yin_C_F0681_v1.md#rank) | Repeated systems on old rows and the total nullity estimate. |
| dependency | [usual measurable choices](Yin_C_F0583_v1.md#convention) | Prescribed finite-dimensional and measurable witnesses. |
| dependency | [product area argument](Yin_C_F0681_v1.md#area) | Uniform exceptional area per assignment. |
| dependency | [ordered comparison](Yin_C_F0681_v1.md#ordered) | The signed option after supplying a simultaneous prescription. |
| dependency | [two cuts and finite conditional alphabets](Yin_C_F0681_v1.md#cuts) | Primary and secondary record construction and alphabets. |
| dependency | [primary cube](Yin_C_F0681_v1.md#disk) | Selecting and grouping many primary changes. |
| dependency | [ordered packets](Yin_C_F0681_v1.md#packets) | Ordered packets on a rare event. |
| dependency | [two resolvent identities and fixed prediction space](Yin_C_F0681_v1.md#prediction) | Both resolvent identities and the prediction space. |
| dependency | [disk and probe bounds](Yin_C_F0681_v1.md#limit) | Disk tolerances, summability and almost sure convergence. |
| dependency | [transfer to the derivative](Yin_C_F0681_v1.md#filters) | Transfer from successful probes and quantitative dimension losses. |
| dependency | [signed determinant comparison](Yin_C_F0681_v1.md#determinants) | Limit with the actual denominator and the common site exclusions. |
| review | [Independent review](../audits/reviews/Yin_R_F0719_v1.md#finding) | Independent review of the simultaneous prescription and almost sure Moore–Penrose comparison on bounded signed arrays. |
