---
author: Yin
---

# Almost-sure Brown convergence and the diagonal offset for a complex Wigner sum

<a id="statement"></a>
## The first singular logarithm

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\).
Take fixed complex coefficients \(c_\beta\) with \(\sum_\beta |c_\beta|^2=1\) and assume (L-off) and (D-trunc) on the active colors.
Put
\[
       X=\sum_\beta c_\beta W_\beta,\qquad x=\sum_\beta c_\beta s_\beta,\qquad
       M(z)=X-zI,\qquad d_n=\frac1n\sum_i\log^+|X_{ii}|,
\]
where the \(s_\beta\) are freely independent standard semicirculars.
Use any coupling across sizes satisfying
\[
       e_n=\frac1n\sum_i\min\{\log^+|X_{ii}|,\log n\}
                                     \longrightarrow0\quad\text{almost surely}. \tag{1}
\]
Use increasing singular values.
There is one event of probability one on which, in every \(L^p_{\rm loc}(\mathbb C)\), \(1\le p<\infty\),
\[
 \begin{split}
       \frac1n\log^-s_1(M)&\longrightarrow0,\\
       \frac1n\log|\det M|-d_n&\longrightarrow\tau\log|x-z|.             \tag{2}
 \end{split}
\]
On this event the empirical eigenvalue probabilities with algebraic multiplicities converge weakly to the Brown probability of \(x\).
The means converge weakly as well.
Convergence of the unshifted potentials to this same limiting potential almost surely in any one of these spaces is equivalent to \(d_n\to0\) almost surely.
The same equivalence holds in probability under (1).

Condition (1) concerns the combined diagonal and allows arbitrarily large values at \(o(n/\log n)\) sites if the remaining contribution vanishes.
The proof uses no condition on the pseudovariances.
This is the homogeneous linear case of [F0012, Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
A fixed constant term simply translates the spectral parameter.

<a id="proof"></a>
## Selecting a row and varying only its actual marks

Suppose the first assertion in (2) fails.
Use the [deterministic disk test](Yin_C_F0444_v1.md#statement) along its subsequence with data
\[
              0<r\le |z_n|\le R,\quad a>0,\quad D,D_t,\quad L,\quad
                                \mathbb P(\mathcal F_n)\ge n^{-4}.
\]
The normalization \(L\) may vary with the diagonal.
All center tests below refer to \(z_n\).
Use the unit vectors \(y,w\) chosen there, and call sites regular if both \(|y_i|,|w_i|\ge e^{-o(n)}\), choosing a deterministic threshold sequence so that only \(o(n)\) sites fail uniformly on \(\mathcal F_n\).
Use \(t_0>0\) for the exponent called \(\tau\) in the [two row classes](Yin_C_F0437_v1.md#statement) for \(a\).

At each size extend the sampling by the [two candidates and independent marks](Yin_C_F0441_v1.md#statement).
We will use only single-size probabilities on this extension.
We describe a selection argument for any event \(\mathcal A_n\subset\mathcal F_n\) of probability at least \(n^{-6}\) along a further subsequence.
Fix \(0<s<1\) and use \(m_0,\lambda,\rho\) for \(s\) from the [exterior probability estimate](Yin_C_F0445_v1.md#statement).
Choose fixed
\[
      m\ge\max(1000,m_0),\qquad B=8,\quad
      k>4\cdot2^m(B+4),\qquad r_*=1+2mk,\quad B_*=(B+4)2^m
\]
with \(m,k\) integers.
In particular the bound for \(r_*\) is set after \(m\).
Take the [reserved sets and visibility tests](Yin_C_F0439_v1.md#statement) for \(R+1,\ r_*\), and \(0<\kappa<\min(\rho,10^{-3})\).
Choose their two fractions successively so small that \(|V_0|\ge(1-\rho')n\) on their good event for any required fixed \(0<\rho'<\min(\rho,10^{-3})\).
This follows from the bounds on \(A,T,Z\) there.
Intersect \(\mathcal A_n\) with this good event and with the eligible and marked graph conclusions at \(\lambda\) and any finitely many further fixed cut fractions specified below.
The removed probability is exponentially small.

Suppose we can designate at least \(\delta b_n n\) ordered marked edges in \(V_0\) on this intersection for some fixed \(\delta>0\), with the initial site of each designation regular.
First reveal the candidate data and diagonals, then the marks touching \(A\), then those touching \(T\), then any remaining marks outside the induced graph on \(V_0\).
The set \(T\) is determined at the first of these mark stages and \(Z\) at the second.
Before requiring any success, the marks on the remaining graph have their original product law.
This follows successively from independence because the set exposed at each stage is determined by data already exposed.
In particular the graph, \(L\) and \(V_0\) are now fixed.
Keep the success requirements on configurations of the remaining marks.
By averaging, some fixed revealed data give their intersection probability at least \(n^{-B}\) in this product law.
All selections can be made with Borel tests, using the finite graphs, the choices in the disk test and the good events of the cited estimates.

Apply the [cube retaining designated positions](Yin_C_F0442_v1.md#statement) on that graph.
It gives a fixed central row \(j\) and choices of its marks indexed by \(x\in\{0,1\}^m\).
On an event of probability at least \(n^{-B_*}\) in the product law on edges of \(V_0\setminus\{j\}\), all corners meet all the requirements, and the retained ordered marks from \(j\) are designated at the respective corners.
Write
\[
 \begin{split}
     M(x)&=\begin{pmatrix} A_j & b_0+\sum_p x_p b_p\\
                       c_0+\sum_p x_p c_p&Y\end{pmatrix},\\
     J_p&=J_p^0\sqcup J_p^1,\qquad
                1\le |J_p^0|=|J_p^1|\le k .
 \end{split}
\]
Here \(p=1,\ldots,m\), and the local column coefficients \(c_p\) refer to the cube.
The change of axis \(p\) from zero to one removes the marks in \(J_p^0\) and adds the marks in \(J_p^1\).
These are exactly the two differences of the two sets on that axis.
The sets \(J_p\) are pairwise disjoint.
Both increments are supported there, with entries \(-d_{jl},-d_{lj}\) on the removed sites and \(d_{jl},d_{lj}\) on the added sites, in the row and column respectively.
Their nonzero moduli are bounded above and below by fixed powers of \(n\) by (2) of the mark result.

The cut bound inherited by \(V_0\setminus\{j\}\), the disk estimates, and the [response](Yin_C_F0439_v1.md#response) and [basis](Yin_C_F0439_v1.md#basis) conclusions meet the exterior probability hypotheses.
In particular \(j\) is regular at every corner and \(\|X^\circ\|\le n^2\) there.
Using exponent \(B_*+1\), we can therefore choose a configuration of the exterior with all the preceding conclusions and **fewer than \(s n\)** regular usable sites at the base.
This argument works for any sequence of the revealed data and selected cubes, since all the asymptotic bounds on the events used are uniform.

For this configuration at the center put
\[
           H=Y^{-1},\qquad f(x)=-H c(x),\qquad g(x)=-b(x)H
\]
with \(c(x),b(x)\) the column and row in the display, and use superscripts \(0,p\) for their constant and linear response coefficients.
Write \(M=M(x)\) when testing a particular corner.
By the [central cofactor computation](Yin_C_F0445_v1.md#proof), applied at each corner with its own \(y,w\),
\[
 \begin{split}
       &|\det Y|/L\ge e^{-o(n)},\qquad \|H\|\le e^{o(n)},\\
       &f_i(x)=y_i/y_j+O(e^{-a n+o(n)}),\qquad
                  g_i(x)=w_i/w_j+O(e^{-a n+o(n)})                      \tag{3}
 \end{split}
\]
for every regular \(i\ne j\).
The two response moduli are at least \(e^{-o(n)}\) there.
All coefficient norms of \(b,c\) are polynomial by the off-diagonal bound.

<a id="pairs"></a>
## Small minors for most pairs

At each configuration of \(\mathcal F_n\), call an ordered pair \(j\ne i\) large if
\[
              |\det M_{\widehat j\widehat i,\widehat j\widehat i}|/L
                                                 > e^{-t_0 n/2}.        \tag{4}
\]
Both sites are deleted in rows and columns.
For any fixed \(0<\omega<1\), the event in \(\mathcal F_n\) of at least \(\omega n^2\) large pairs has probability less than \(n^{-6}\) eventually.
Otherwise use this event as \(\mathcal A_n\) with \(s=\omega/10\).
At least \(\omega n/2\) rows have at least \(\omega n/2\) large partners by counting.
Discarding irregular sites from both roles leaves at least \(\omega n/3\) regular rows with at least \(\omega n/3\) regular large partners each.
Choose \(\rho'<\omega/30\) and require also the graph estimates at cut fraction \(\omega/20\).
Designate every ordered mark in \(V_0\) from any of those rows.
The marked cut from these rows in \(V_0\) to all of \(V_0\) has at least \((\omega/40)b_n n\) edges.
Thus the selection applies.
At its base the chosen \(j\) has the stated many regular large partners.
For each such \(i\),
\[
              |H_{ii}|=
           \left|\frac{\det M_{\widehat j\widehat i,\widehat j\widehat i}}
                                  {\det Y}\right|
                                \ge e^{-t_0 n/2-o(n)}
\]
since \(|\det Y|/L\le e^{o(n)}\) by the disk test.
All these \(i\) are usable, a contradiction.

By choosing \(\omega\downarrow0\) in steps sufficiently slowly we can restrict \(\mathcal F_n\) to an event \(\mathcal F'_n\) of probability at least \(n^{-4}-n^{-6}\) where there are uniformly \(o(n^2)\) large pairs.
Use as \(G\) the regular sites with at most \(o(n)\) large partners each, fixing the fraction threshold to be the square root of the bound on the large pair fraction.
Only \(o(n)\) sites lie outside \(G\).
These sets may depend on the entire sample.

<a id="marked"></a>
## Testing the actual marked pairs

Put \(R_i=w_i/y_i\) at regular sites and \(R_i=1\) elsewhere.
For each fixed \(0<\gamma<1\) we claim that the event in \(\mathcal F'_n\) of at least \(\gamma b_n n\) ordered marks with
\[
                      \left|1+\frac{R_l d_{lj}}{R_j d_{jl}}\right|
                                               >\gamma                 \tag{5}
\]
has probability less than \(n^{-6}\) eventually.
Suppose otherwise and take this event as \(\mathcal A_n\), using \(s=10^{-5}\).
Require the graph estimates at cut fraction \(\gamma/40\) as well and take \(\rho'<\gamma/100\).
The complement of \(G\cap V_0\) then has size at most \(\gamma n/40\).
The incident edge bound loses at most \(6(\gamma/40)b_n n\) ordered marks.
Designate the marks satisfying (5) with both sites in \(G\cap V_0\), leaving at least \((\gamma/2)b_n n\).
Use the central selection with these designations.

We apply the [two-site cancellation argument](Yin_C_F0440_v1.md#statement) with exponent \(t=\min(t_0/4,a/2)>0\), group bound \(r_*\) and \(\epsilon=1/(1000r_*)\).
We need a variation in hypothesis 2 only, permitting \(10^{-3}n\) exceptional sites there regardless of \(r_*\).
Indeed in the [selection of three directions](Yin_C_F0440_v1.md#minor) there are still at most \(12n\) failures summed over all axes on the sites meeting that hypothesis.
Thus three directions each lose at most \(0.02n\) sites among them.
The common set \(I\) still has at least \(0.92n\) sites, losing at most
\[
                  (10^{-3}+0.06+8\epsilon)n+1
\]
in total.
The subsequent restriction for one changed position loses at most \(3\epsilon n+1\) from \(I\) by hypothesis 3.
For the [comparison of the two ends](Yin_C_F0440_v1.md#change) the intersection for one group therefore still has at least \(0.9n\) sites.
These are the only counts that use the exceptional fractions, proving the variation without choosing \(s\) in terms of the eventual group size.

Here are the hypotheses for our configuration.

1. Use the response test at the base on the disjoint columns \(-c_p\) together with the central response and separately on the coordinate columns at the sites of each \(J_p\).
   The joint supports and \(j\) use at most \(r_*\) sites.
   Dropping the central coordinate still leaves at least \(|O|-\kappa n-1>0.9n\) visible coordinates, with a polynomial lower bound, for every unit combination in each test.
2. Outside \(s n+o(n)\) sites at the base, the sites are regular and fail the usability test.
   Thus \(|H_{ii}|< e^{-t_0 n}\) and at most 12 positive axes have \(|f_i^0 g_i^p-g_i^0 f_i^p|\ge e^{-t_0 n}\).
   This gives the modified second hypothesis with exponent \(t\).
3. At every corner \(|A_j-b(x)Hc(x)|=|\det M(x)/\det Y|\le e^{-a n+o(n)}\).
   Use \(G(x)=G\setminus\{j\}\) from that corner.
   Equation (3) gives the two coordinate lower bounds off \(o(n)\) sites.
   For each \(l\in G(x)\), outside \(o(n)\) other sites \(i\) of \(Y\), (4) fails for \((l,i)\).
   Dividing by \(|\det Y|/L\) gives the required bound \(e^{-t n}\).
4. If \(x_p=d\), all \(l\in J_p^d\) belong to \(G(x)\) by designation at that corner, with \(J_p^0\ne\varnothing\).

Consequently for some \(p\) and each \(l\in J_p^0\),
\[
                        |d_{jl}+d_{lj}g_l^0/f_l^0|
                                                   \le e^{-t n/2}.
\]
At the base (3) gives \(g_l^0/f_l^0=R_l/R_j+O(e^{-a n+o(n)})\), since all four vector coordinates have subexponential lower bounds.
Division by \(d_{jl}\) costs at most a polynomial and \(|d_{lj}/d_{jl}|=1\).
This contradicts (5) at the base, proving the marked assertion.

<a id="phase"></a>
## Deterministic phases and the annulus

Fix a deterministic minimizer \(q^{(n)}\) of the energy \(\mathcal E_n\) in the mark result for every size.
Use the [annulus exclusion](Yin_C_F0443_v1.md#statement) on \(r\le |z|\le R\) for this sequence of phases, obtaining the deletion fraction \(\delta_0>0\).
Fix an integer \(k_1\ge10\) with \(1/k_1<\delta_0/2\), and take \(K=\max(1,2K_{k_1})\) with the cap from (3) of the disk test.
Use the corresponding fixed tolerance and failure exponent of the annulus exclusion.

We can select one sample at each sufficiently large size of the subsequence meeting all the following requirements.

* It belongs to \(\mathcal F'_n\), with the left side of (5) tending to zero uniformly except for \(o(b_n n)\) ordered marks.
* The graph conclusions hold eventually for every fixed rational cut parameter between zero and \(1/10\).
* When the energy of \(q^{(n)}\) is at most the prescribed tolerance, the annulus exclusion holds.

Indeed use \(\gamma\downarrow0\) in steps and a finite initial list of the rational parameters increasing to the full list in steps.
For each fixed step, the additional removed probability is bounded by \(n^{-6}\) plus finitely many exponentially small terms.
Choose the beginning of each step so this is smaller than \(n^{-4}-n^{-6}\) thereafter.
This selection has no independence requirement across sizes.

By the [ratio conclusion](Yin_C_F0441_v1.md#ratios),
\[
                  \mathcal E_n(q^{(n)})\longrightarrow0,\qquad
                 |\mu_n R_i-q_i^{(n)}|=o(1)
                      \quad\text{uniformly off }o(n)\text{ sites}.
\]
Here \(\mu_n\ne0\) can be taken with \(|\mu_n|=e^{o(n)}\), using the median and the bounds on both coordinates at regular sites.
Take the set of the disk cap for \(k_1\) and further discard those \(o(n)\) exceptional sites and irregular sites, leaving \(I\).
The further deletion loses \(o(1)\) of the squared norm on the capped set by its pointwise bound.
Thus \(|I^c|\le\delta_0 n\), \(b=\|y_I\|\ge e^{-o(n)}\), and \(|y_i|\le K b/\sqrt n\) on \(I\).
Use \(y/b,\ \mu_n w/b\) in the annulus test at \(z_n\).
The two residuals are \(e^{-a n+o(n)}\) or smaller by the disk estimate, and the difference on \(I\) after the prescribed phase is \(o(1)\) in norm by the uniform ratio estimate.
This contradicts the chosen exclusion for all sufficiently large sizes.

<a id="limits"></a>
## From the first logarithm to the Brown measure

We have proved the first assertion in (2).
Intersect its event with that of the [tail starting at index two](Yin_C_F0436_v1.md#statement).
Equation (3) there now gives the second assertion in (2).
Countably many integer exponents and radii suffice by restriction and Hölder's inequality.
The planar distributional Laplacian divided by \(2\pi\) annihilates \(d_n\) and gives the empirical probability by factoring the determinant, and the Brown probability by its defining potential, as in the [planar transfer](Yin_C_F0418_v1.md#two).
Testing first against smooth compactly supported functions therefore gives weak convergence, since all measures and the limit have mass one.
Indeed a smooth cutoff containing all but a prescribed small mass of the limit yields tightness, and uniform approximation on compact sets finishes the argument.
Bounded convergence gives weak convergence of the means.
Finally the norm on any disk of the constant function \(d_n\) equals the \(p\)-th root of its area times \(d_n\).
The triangle inequality in both directions proves the last equivalences.

## Current assessment

[Selected decision](#decision-affine-reviewed)

## Assessment history

### Decision affine-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:49 |
| status | open |
| reason | Two applications of the central cube estimate would force a deterministic skew phase for the two near kernels on an annulus, contradicting the simultaneous exclusion. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First singular value and offset](#statement) | Almost sure in every finite local planar norm under (1), with weak convergence and the unshifted criterion. |
| argument | [Central selection](#proof) | Full argument beginning with the exceptional event, the filtration and the order of parameters. |
| support | [Ordinary pairs](#pairs) | A first cube bounds the exceptional set for two-site principal minors. |
| support | [Actual marks](#marked) | A second cube, the separate exceptional fractions and cancellation at the removed positions. |
| support | [Annulus](#phase) | One deterministic minimizer and a capped near-kernel pair contradict the uniform estimate. |
| support | [Brown limit](#limits) | Removal of the first loss, weak and mean convergence, and the constant comparison. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size laws and diagonal and off-diagonal assumptions. |
| dependency | [F0012, Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine case with arbitrary directions and coupling subject to (1). |
| dependency | [Deterministic disk test](Yin_C_F0444_v1.md#statement) | The failure event, uniform disk bounds, cofactor coordinates and cap. |
| dependency | [Two row classes](Yin_C_F0437_v1.md#statement) | Choice of the usability exponent before fixing any cube parameters. |
| dependency | [Two candidates and independent marks](Yin_C_F0441_v1.md#statement) | Representation, uniform cuts and incidents, direction weights and energy. |
| dependency | [Exterior probability estimate](Yin_C_F0445_v1.md#statement) | Exterior event estimate after the common central row is fixed. |
| dependency | [Reserved sets and visibility tests](Yin_C_F0439_v1.md#statement) | Exposures, sizes and simultaneous bounds on the allowed rows. |
| dependency | [Cube retaining designated positions](Yin_C_F0442_v1.md#statement) | Common cube and designation at every occupied end. |
| dependency | [Response](Yin_C_F0439_v1.md#response) | Disjoint forcing columns and single-coordinate tests. |
| dependency | [Basis](Yin_C_F0439_v1.md#basis) | Polynomial normalization of column pairs on ordinary sites. |
| dependency | [Central cofactor computation](Yin_C_F0445_v1.md#proof) | Coordinate ratios at each regular corner. |
| dependency | [Two-site cancellation argument](Yin_C_F0440_v1.md#statement) | The four hypotheses and the cancellation conclusion with a modified second fraction. |
| dependency | [Selection of three directions](Yin_C_F0440_v1.md#minor) | The common row count and the three-corner argument. |
| dependency | [Comparison of the two ends](Yin_C_F0440_v1.md#change) | Loss for a single changed group and the resulting cancellation. |
| dependency | [Annulus exclusion](Yin_C_F0443_v1.md#statement) | Uniform exclusion at a fixed deterministic phase for each size. |
| dependency | [Ratio conclusion](Yin_C_F0441_v1.md#ratios) | Transfer of ratios on the actual marks to the fixed deterministic minimizer. |
| dependency | [Tail starting at index two](Yin_C_F0436_v1.md#statement) | All remaining normalized singular logarithms and the centered determinant identity there. |
| dependency | [Planar transfer](Yin_C_F0418_v1.md#two) | Laplacian and probability mass in the transfer to weak convergence. |

### Decision affine-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:55 |
| status | proved |
| reason | The independent review confirms both applications of the common cube argument and the deterministic phase contradiction under the combined diagonal condition (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [First singular value and offset](#statement) | Almost sure in every finite local planar norm under (1), with weak convergence and the unshifted criterion. |
| argument | [Central selection](#proof) | Full argument beginning with the exceptional event, the filtration and the order of parameters. |
| support | [Ordinary pairs](#pairs) | A first cube bounds the exceptional set for two-site principal minors. |
| support | [Actual marks](#marked) | A second cube, the separate exceptional fractions and cancellation at the removed positions. |
| support | [Annulus](#phase) | One deterministic minimizer and a capped near-kernel pair contradict the uniform estimate. |
| support | [Brown limit](#limits) | Removal of the first loss, weak and mean convergence, and the constant comparison. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size laws and diagonal and off-diagonal assumptions. |
| dependency | [F0012, Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine case with arbitrary directions and coupling subject to (1). |
| dependency | [Deterministic disk test](Yin_C_F0444_v1.md#statement) | The failure event, uniform disk bounds, cofactor coordinates and cap. |
| dependency | [Two row classes](Yin_C_F0437_v1.md#statement) | Choice of the usability exponent before fixing any cube parameters. |
| dependency | [Two candidates and independent marks](Yin_C_F0441_v1.md#statement) | Representation, uniform cuts and incidents, direction weights and energy. |
| dependency | [Exterior probability estimate](Yin_C_F0445_v1.md#statement) | Exterior event estimate after the common central row is fixed. |
| dependency | [Reserved sets and visibility tests](Yin_C_F0439_v1.md#statement) | Exposures, sizes and simultaneous bounds on the allowed rows. |
| dependency | [Cube retaining designated positions](Yin_C_F0442_v1.md#statement) | Common cube and designation at every occupied end. |
| dependency | [Response](Yin_C_F0439_v1.md#response) | Disjoint forcing columns and single-coordinate tests. |
| dependency | [Basis](Yin_C_F0439_v1.md#basis) | Polynomial normalization of column pairs on ordinary sites. |
| dependency | [Central cofactor computation](Yin_C_F0445_v1.md#proof) | Coordinate ratios at each regular corner. |
| dependency | [Two-site cancellation argument](Yin_C_F0440_v1.md#statement) | The four hypotheses and the cancellation conclusion with a modified second fraction. |
| dependency | [Selection of three directions](Yin_C_F0440_v1.md#minor) | The common row count and the three-corner argument. |
| dependency | [Comparison of the two ends](Yin_C_F0440_v1.md#change) | Loss for a single changed group and the resulting cancellation. |
| dependency | [Annulus exclusion](Yin_C_F0443_v1.md#statement) | Uniform exclusion at a fixed deterministic phase for each size. |
| dependency | [Ratio conclusion](Yin_C_F0441_v1.md#ratios) | Transfer of ratios on the actual marks to the fixed deterministic minimizer. |
| dependency | [Tail starting at index two](Yin_C_F0436_v1.md#statement) | All remaining normalized singular logarithms and the centered determinant identity there. |
| dependency | [Planar transfer](Yin_C_F0418_v1.md#two) | Laplacian and probability mass in the transfer to weak convergence. |
| review | [Independent review](../audits/reviews/Yin_R_F0450_v1.md#finding) | Full implication, including the two exceptional fractions, the selection at every size, the annulus, both limits and the ordinary potential criteria. |
