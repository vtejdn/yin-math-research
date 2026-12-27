---
author: Yin
---

# The quadratic correction on the doubled example

<a id="scope"></a>
## Actual diagonal and completion

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [first derivative of the Boolean polynomial](Yin_D_F0100.md#linear) leaves a specific difference of two diagonal expressions.
The question is whether the doubled example obstructs that actual contraction on the admissible selections, after allowing the bounded coordinate deletions and the angular choices of the interpolation.

This working argument concerns the [nine-channel example](Yin_D_F0100.md#example) on the odd sizes where the obstruction was found.
All the parameters may be fixed separately in their stated intervals.
The [cyclicity choice](Yin_D_F0100.md#nonzero) can be imposed as well.
For each fixed nonreal level the entire three-block inverse has polynomial norm outside summable probabilities on these sizes.
This yields [a polynomial bound relative to the centered corner maximum](#completion).
The direction with zero primary change [separates the desired coefficient](#joint) even with both derivative terms present.
Thus no exact cancellation is needed at the [disk height scale](#area).
The probability estimate will concern the actual base, with no arbitrary conditioning on the selected Boolean sections.

<a id="star"></a>
## The exceptional site

Write \(m=n-1\) and reserve site \(1\), retaining normalization \(n^{-1/2}\) on the other sites.
Write \(M=M_z\) and \(A=Q^*=Q_0^*\oplus Q_0\).
In the notation of the [two inverse representations](../claims/Yin_C_F0621_v1.md#border) use
\[
        H=\begin{pmatrix}A&0&0\\-J&M&0\\0&-P&A\end{pmatrix},
        \qquad J=\binom{0}{I},\qquad P=J^{\mathsf T}.
\]
Write \(H_j\) for the noise coefficients, \(H_{\rm d}\) for the drift, and \(r,c,u\) for the groups of sizes \(8,9,8\).
In \(r,u\) use the labels \(\ell,k\) for the two four-channel summands in that order.
Set the first-letter column and row at site \(1\) to zero provisionally.
At that site add the border from \(u_{\ell,1},u_{k,1}\) to \(r_{\ell,1},r_{k,1}\) by the identity of order two, writing \(T\) for the bordered drift there.
Subscripts after \(\ell,k\) denote channels.
For invertible \(H\) on the old sites put \(G^o=H(W_{\rm old})^{-1}\), partitioned by sites.
The remaining Schur complement is
\[
       S=T-n^{-1}\sum_{a,b}\sum_{j,l=2}^{21}
                    x_{aj}x_{bl} H_jG^o_{ab}H_l .                    \tag{1}
\]
Here \(x\) consists of the real raw entries to site \(1\).
All entries used in (1) before applying the inverse have uniformly bounded raw laws, even though the original first-letter column had no such bound.

Let \(\mathcal T\) be the real span of the possible differences \(S-T\), allowing all old sizes with regular old inputs of the indicated real and imaginary types and arbitrary real \(x\).
There is a fixed real direction \(B_*\) in this space with the following property.
For every \(v\in\mathcal T\) the determinant of \(T+v+t B_*\) as a polynomial of the real parameter \(t\) has degree nine and leading coefficient of modulus one.
In addition, the high frequencies in this direction can be tested using the nonpolynomial part of the old inverse.

Here is the determinant calculation.
In the absence of the border the three groups are lower triangular in block order, including after the Schur elimination.
Each outer diagonal block splits into two summands.
Their site matrices are lower triangular for \(\ell\) and upper triangular for \(k\), with diagonal \(0,1,1,1\).
Indeed a noise at either end of the outer product in (1) is strictly triangular on its summand, since letter \(1\) is omitted there.
The old diagonal inverses preserve triangularity.
Also the entire column \(r_{k,1}\) of the correction vanishes and so does the entire row \(u_{\ell,1}\), by the same omitted letter.
These linear constraints hold on the whole span.
Eliminate the twelve nonfirst outer coordinates, six in each outer group, with determinant one.
The two remaining first-group rows have just the two border entries.
After those pivots the column \(r_{k,1}\) has just \(-1\) in row \(c_6\), and row \(u_{\ell,1}\) has just \(-1\) in column \(c_2\).
They were already single entries before elimination, away from the border.
After these pivots the nine remaining rows and columns are
\[
   \mathcal R=\{c_i:i\ne6\}\cup\{u_{k,1}\},\qquad
   \mathcal C=\{c_i:i\ne2\}\cup\{r_{\ell,1}\}.                         \tag{2}
\]
Take \(B_*\) to be any permutation between these lists and zero elsewhere.
All the eliminations leave its contribution unchanged, proving the leading coefficient assertion once membership in the span is shown.

<a id="words"></a>
### A direction detected by long products

For a real linear functional \(\theta\) on the complex channel matrices consider the real site kernels
\[
       f_{\theta,jl}(W)_{ab}
          =\theta(H_j G^o_{ab}H_l+H_l G^o_{ba}H_j),\qquad j,l\ge2.
                                                                        \tag{3}
\]
Use the [four formal symbols](../claims/Yin_C_F0607_v1.md#symbols) with the sign \(-1\) on letter \(1\) only in the transposed and conjugated symbols.
Let \(V\) be the real annihilator of the space of \(\theta\) for which all the scalar expressions (3) are polynomials in the formal letters.
Then \(V\subset\mathcal T\).
Indeed if \(\theta\) annihilates \(\mathcal T\), polarization of (1) gives zero in (3) at every regular old input.
For this inclusion it is necessary to justify passage from the actual symmetry to formal identities.
At any regular even input, take identical copies of that input in successive summands.
Vary the blocks between successive summands by arbitrary real matrices in the real colors and imaginary matrices in the imaginary color, with Hermitian reflection.
Reading the block from the first to the last summand in the mixed coefficient, the shortest path uses each edge exactly once in the forward direction.
Thus the formal Taylor coefficients at that matrix base vanish on all choices of forward matrix units, each multiplied by the corresponding nonzero phase.
The constant term also vanishes.
The four symbols already encode all reflections, so these are the coefficients in independent complex matrix increments by multilinearity.
The formal series is zero at all amplifications of the base by nilpotent word shifts and the inverse expansion.
Equivalently the analytic identity near each amplification extends by clearing determinants.
Taking increments to replace the amplified base by copies of an arbitrary regular finite substitution proves the formal zero identity.
Regular even inputs exist, for example use the direct sum of invertible two-site first-letter blocks and all other letters zero, at \(z\ne0\).

We show that \(V\) contains every complex matrix supported on the rows and columns in (2), as a real space.
Fix \(z\notin\mathbb R\).
Use the common scalar base
\[
                       x_1=1,\qquad x_4=-1,\qquad x_j=0\quad(j\ne1,4).
\]
In particular \(Y=0\) in the original symbol.
The fourth coordinate of this base is essential to obtain identity outer blocks because \(Y\) includes letter \(1\).
The other three symbols are also regular, since their first-letter values up to conjugation and transpose are \(1\) or \(-1\), and their middle output drift is \(-z\) or \(-\bar z\).
Write \(K\) for the direct sum of the four inverses at this base, and \(L_j\) for their corresponding four pencil coefficients before inversion.
Use products
\[
                         K L_{i_1} K\cdots L_{i_d} K .                  \tag{4}
\]
Consider their complex span for arbitrarily large minimum \(d\).
If all (3) are polynomial then each sufficiently long product is killed by the corresponding complex coefficient functional of (3).
In detail, write \(\theta=\operatorname{Re}\Lambda\) for a complex linear \(\Lambda\).
The functional on the original summand of (4) is \(X\mapsto\Lambda(H_jXH_l)/2\).
The other three terms come from the reversed product with channel transposition and the two conjugations.
The inverse expansion has the common sign \((-1)^d\), and nilpotent word shifts isolate each ordered word.
In particular a product combination supported only on the original symbol tests \(\Lambda\) there with no reflected contribution.

Write \(F_{ab}\) for \(L_j-L_4\) using the letter adding the first-row or first-column unit \(E_{ab}\) in the middle.
It is a pure middle unit on the original and conjugate summands and the transposed unit on the other two.
The product
\[
                       K F_{11}K F_{13}K F_{31}K F_{11}K
\]
vanishes on the transposed and adjoint summands, because the middle inverse separates its first coordinate from every other coordinate.
On the original and conjugate summands it equals \(a^2 K F_{11}K\) with \(a=-1/z\) and \(a=-1/\bar z\), respectively.
The third middle diagonal inverse entry is one in either case.
Additional \(F_{11}K\) factors multiply by the corresponding \(a\).
The two values are distinct and nonzero.
Two consecutive lengths therefore isolate \(K F_{11}K\) on the original summand alone at arbitrarily large minimum length.
Prepending \(K F_{i1}\) and appending \(F_{1j}K\) now give, up to a nonzero factor, \(K E_{ij}^{c}K\) for every middle unit, still on that summand alone.

In the original symbol put \(D=\operatorname{diag}(-z,I_8)\).
The column and row factors of these products span independently the graphs
\[
              \begin{pmatrix}0\\w\\Pw\end{pmatrix},\qquad (hJ,h,0),
\]
where \(w\) is a column and \(h\) a row.
Indeed the middle block column of this summand of \(K\) is \(\begin{pmatrix}0\\I\\P\end{pmatrix}D^{-1}\) and its middle block row is \(D^{-1}(J,I,0)\).
At the left multiply the graph at \(w=e_9\) by \(K L_3\) and subtract the graph with the resulting middle component.
This leaves the pure last-group coordinate \(u_{k,3}\), because the third noise in \(Q_0\) maps its fourth coordinate to the third.
Multiplication by \(K L_4\) gives \(u_{k,2}\).
At the right start with \(h=e_5^{\mathsf T}\), multiply by \(L_3 K\), and subtract the corresponding row graph.
This leaves the pure first-group row on \(r_{\ell,3}\), and multiplication by \(L_4 K\) gives the row on \(r_{\ell,2}\).
All these operations on the two sides can be performed independently by linear combinations of products.
The exterior letter \(2\) now gives \(u_{k,1}\) at the left and \(r_{\ell,1}\) at the right, using the \(X\) entries.
Exterior differences \(H_j-H_4\) applied to the graphs give all pure middle coordinates at either end.
All exterior letters used are available in (3).
Consequently \(\Lambda\) vanishes on the entire rectangle (2), which proves the assertion about \(V\) and hence \(B_*\).

<a id="regular"></a>
## Two uses of the same conditional estimate

We also use (1) with \(H\) replaced by \(M\), on old prefixes of \(n-O(1)\) ordinary sites, in order to restore one ordinary site.
The interactions with the first letter at that new site can be exposed in advance.
They contribute a constant and a linear function of the other entries.
One may also expose all links from that site to a fixed bounded number of old sites in advance, with the same effect on the degree.
Only the old sites preceding all terminal sites are needed for the unexposed real edges.
Use \(\mathcal T\) equal to the full complex matrix space in this application, and use \(B_*=I_9\).
In fact every real functional for which the real-endpoint kernels (3) are polynomials is zero.
The proof by \(F_{11},F_{13},F_{31}\) in [the long products](#words) applies verbatim to the middle symbol, stopping at the middle units and using the exterior differences to reach all rows and columns.
Thus the polynomial in \(t\) again has leading coefficient of modulus one on every translate, including every possible value of the linear part.

In both uses, for each fixed exponent \(A_1>0\), there is an \(A_2>0\) such that
\[
   \mathbb P\{\text{old matrix invertible},\quad
            \|G^o\|\le n^{A_1},\ |\det S|\le n^{-A_2}\}=O(n^{-4}).       \tag{5}
\]
The incoming matrices are on deterministic lists of sites.
For \(M\) the last bounded number of labels in the old list may be omitted from the fresh panels.
For \(H\) the old input is the full ordinary complement of site \(1\).
The bound is joint with the old tests, so it can be used on each deterministic order before choosing an order.
The estimate does not invoke a fixed-law conclusion on a changing family of laws.
Here are the changes in the proof of the [last-star estimate](../claims/Yin_C_F0610_v1.md#argument).

<a id="old"></a>
### The required old tests

For either pencil take the simultaneous [row representation](../claims/Yin_C_F0607_v1.md#independence) and [polynomial quotient](../claims/Yin_C_F0607_v1.md#polynomial) of (3).
Write \(L,L'\) for the reduced matrix and its quotient, \(c_0\) for the observation row, \(b_{jl}(\theta)\) for the columns, and \(\Pi,\Pi_o\) for the domain and target projections to the quotient.
There is just one family of formal variables since all letters are axial with zero diagonal.
No diagonal scaling is needed.
Only the exterior indices \(j,l\ge2\) are used, while all letters occur in the old matrices.
The representation can still use the full list of inverse rows for the four symbols.
Both original pencils have invertible substitutions by [the chosen base](#words).
By the definition of the polynomial subspace, a zero list \((\Pi_o b_{jl}(\theta))_{j,l\ge2}\) forces polynomial kernels and hence \(\theta(B_*)=0\).
Thus for functionals on \(\mathcal T\) extended by orthogonal projection,
\[
              \sum_{j,l\ge2}\|\Pi_o b_{jl}(\theta)\|^2
                                   \ \ge\ c|\theta(B_*)|^2 .           \tag{6}
\]
The quotient's joint noise kernel is zero in either orientation, since the two lists of coefficients differ by signs only.
In particular there is no invisible quotient space or site projection loss.
Let \(r_*\) be the vanishing length in the polynomial block.

The following finite tests suffice.
The old size is \(m'=n-O(1)\), and a finite number of powers, intervals and periods are fixed in the course of the argument.

* Each old letter has bounded operator norm outside exponential failure.
  For a fixed unit vector the Hermitian quadratic form has tails \(2\exp(-c n t^2)\) by the bounded centered independent summands, since the sum of squares of the raw coefficients is \(O(1/n)\).
  A \(1/4\)-net of cardinality at most \(9^{2m'}\) gives the assertion at a large fixed threshold.
* For each fixed \(\rho>0\) the number of singular values below \(2(m')^{-\rho}\) is \(o(m'/\log m')\) for \(M\) and the old first letter, with deterministic upper bounds outside \(O(n^{-4})\).
  In the [power-scale count](../claims/Yin_C_F0399_v2.md#statement) take \(d_{m'}=\lfloor m'/16\rfloor\) and no exceptions.
  Indeed after passing to native normalization all raw differences have modulus at most four, and the sum of their normalized second moments in a column tends to two.
  Put the ratio \(\sqrt{m'/n}\) in the pencil coefficients, which stay in a compact strict family by [strictness of the numerator](Yin_D_F0100.md#example).
  A dyadic threshold between \(\rho\log(m')/4\) and \(\rho\log(m')/2\) suffices.
  On the incoming invertibility event the same count holds for \(L,L'\).
  In the case of \(H\), its inverse uses a fixed number of sums and products of the triangular denominator inverses and the middle inverse, hence only old letters, the inverse first letter and the inverse of \(M\).
  The inverse first letter exists there by block triangularity.
  In either case the reduced inverse is a fixed compression of the simultaneous inverse with polynomial entries appended, and the quotient inverse is a subblock.
  In the products replace each inverse factor by its truncation at a sufficiently small positive power of \(m'\).
  The norm of the resulting sum is below \((m')^\rho/2\) and the cumulative rank loss is \(o(m'/\log m')\).
  The same compression gives a polynomial bound for the full inverses on \(\|G^o\|\le n^{A_1}\).
* The [two fixed-accuracy interval margins](../claims/Yin_C_F0608_v1.md#nonzero) are unchanged for the reduced systems, including on odd ordinary prefixes of \(M\).
  The free tests there concern exactly these formal rows and quotients, with no derivative part.
  For the transfer use the [bounded comparison](../claims/Yin_C_F0396_v1.md#finite).
  Every strict edge has centered real raw coordinate, variance one and bound two on its phase line.
  Terms other than paired trees in each fixed trace expansion vanish in the limit by the same uniform bounds.
  On a tree the two traversals have opposite directions, giving exactly the fixed covariance factors for the four symbols, and the normalization ratio tends to one.
  Deterministic interval and periodic labels have the same limits.
  Hence the fixed-height comparisons and their rank concentration under independent upper-row replacement apply with exponential failure.
  Passing to a small fixed singular cutoff and then a small fixed height as in the interval proof gives the stated margins for the power truncations.
  No parity assumption enters the truncated comparison.
  Removing a bounded number of output labels from a periodic panel only loses bounded rank.

<a id="lattice"></a>
### The frequency test with varying two-point gaps

For a real edge of color \(j\) into the new site write \(w_{ij}=b_{ij}+b_{ij}^{-1}\), so \(2\le w_{ij}\le5/2\).
For a periodic output panel \(I\) put \(C_I=\pi_I(c_0\otimes I_{m'})\).
We use the [frequency estimate](../claims/Yin_C_F0609_v1.md#statement) with the conclusion
\[
   \operatorname{dist}\big(r\,\operatorname{diag}(w_{ij})_{i\in I}
                            C_I y,\mathbb Z^I\big)>\log m',
        \qquad (m')^{r_*+2}\le r\le (m')^{B_1}.                        \tag{7}
\]
Here \(Ly\) lies in a bounded-dimensional source space independent of the old matrix and supported on at most \(\alpha m'\) sites.
The norm of \(y\) has any prescribed polynomial upper bound, and we normalize by \(\|\Pi y\|=1\).
Indeed each list \(T_{a,b}y\) of that estimate has norm comparable to \(\|\Pi y\|\) because the two oriented maps are individually injective on the quotient and their observed site sets cover the whole list.
One fixed rational nested interval pair suffices.
Divide by the inner list norm and multiply the frequency by it.

For precision, (7) with the indicated quotient normalization follows by running the same proof with a constant enlargement of the frequency range at each end.
The lower exponent \(r_*+2\) still has room above \((r_*+1)/4+1/8\) in the [mesh of frequencies](../claims/Yin_C_F0609_v1.md#difference), and one can increase the upper exponent by one.
The failure beyond the old tests can be \(O(n^{-D_1})\) for any prescribed fixed \(D_1\), jointly over the old matrix and the independent source.
The following points justify this use for the varying laws.

1. In the [spread bound](../claims/Yin_C_F0609_v1.md#spread) the site projections are identity.
   The independent row sums on each fixed sparse state have second moment equal to the sum of squared coefficient norms times \(1/n\), and fourth moment bounded by a fixed multiple of its square by independence and the uniform raw bounds.
   Thus the row lower probability is uniform by the second moment inequality.
   The paired row swaps for the hyperplane count use an independent copy of each row with its own law.
   They require no common law between rows.
   The row norm bound is the one proved above.
2. In the [base construction](../claims/Yin_C_F0609_v1.md#base) take every ball indicator equal to one.
   Each replacement uses the law of its own edge.
   All mask means on a rectangle are therefore the same, and the independent centered sparse arrays still have raw moments of each fixed order at least two bounded by a constant times \((m')^{-1/2}\).
   Thus the walk bound for the norm tests, the base perturbation estimate and the transfer of the old counts hold with the same powers.
   The polynomial block is the unscaled one above.
3. Use the unweighted observation until the final lattice test.
   Its diagonal multiplier is deterministic and has norm at most \(5/2\), so the net errors, the signed sum of observations and the \(o(m')\) support bound for the nearest lattice vector are unchanged up to constants.
   After deleting that support the weighted norm dominates twice the unweighted norm there.
   Thus the [two oriented rectangle estimates](../claims/Yin_C_F0609_v1.md#compression) and the [last projection estimate](../claims/Yin_C_F0609_v1.md#return) need only the usual unweighted singular margins.
   Every active real difference has variance two and a uniform bound, so the projection lower bound for independent bounded coordinates applies also conditionally on the masks and base draws.
   The successive compression, net sizes and Cauchy–Schwarz powers are unchanged.
   One takes a union over the fixed list of exterior colors for (7).
   No site-dependent factor has been put into the source by this argument.

<a id="smoothing"></a>
### The last draw

Condition on the old data and any preobserved links to the new site.
The conditional characteristic function of the Schur correction in \(\mathcal T\) is \(\phi(\theta)\).
For any large fixed \(B_2,D_2\), outside summable additional old failures of order \(O(n^{-5})\), on the old tests and incoming norm bound we have
\[
        |\phi(\theta)|\le n^{-D_2}
           \quad\text{for }\|\theta\|\le n^{B_2},
                          \quad |\theta(B_*)|\ge n^{A_0},               \tag{8}
\]
with a fixed \(A_0\) independent of \(B_2,D_2\).
To see this take two disjoint periodic panels \(I,J_0\) omitting the prescribed terminal labels, with period sufficiently large that \(|J_0|\le\alpha m'\).
Take independent differences \(\Delta_l\) of the real raw new edges on \(J_0\), padded by zero.
By Cauchy–Schwarz resampling this panel as in [the conditional calculation](../claims/Yin_C_F0610_v1.md#argument), the scalar coefficients on \(I\) in the difference of the phases are \(-Z_{ij}/n\), where
\[
           Z_{\cdot j}=C_I y_j,\qquad
           L y_j=\sum_{l\ge2} b_{jl}(\theta)\otimes\Delta_l .
\]
The extra linear part for \(M\) disappears from these coefficients.
The source space of all target columns tensored with the span of the differences meets the independence and dimension requirements.
The fixed-size Gram matrix of \((\Delta_l)\) is at least \(c n I\) outside exponential failure by independent bounded concentration and the common variance two.
Thus (6) gives at least one \(j\) with
\[
                             \|\Pi y_j\|\ge c'\sqrt n\,|\theta(B_*)|
\]
by the bounded norm of \(L'\).
The full norms of all the \(y_j\) are polynomial by the incoming bound, with exponent fixed from \(A_1,B_2\) before choosing the period.
Choose \(A_0>r_*+4\).
The frequency \(\|\Pi y_j\|/(2\pi n)\) then lies in the range of (7) for sufficiently large \(B_1\).
All power exponents in the state and frequency test can be chosen before \(\alpha\) and the period, since the Gram constant only affects a fixed factor.
Each \(Z_{\cdot j}\) is real by (3).
Using \(|\sin(\pi t)|\ge2\operatorname{dist}(t,\mathbb Z)\) gives
\[
             \sum_{i\in I}\sin^2\big(w_{ij} Z_{ij}/(2n)\big)
                                         \ge c''(\log n)^2 .
\]
For one two-point draw the squared modulus of the characteristic function at frequency \(s\) is \(1-4p(1-p)\sin^2(w_{ij}s/2)\), where the two probabilities are \(p,1-p\) and \(p(1-p)\) is bounded below.
Independence gives an \(\exp(-c(\log n)^2)\) bound on the product from the panel.
The squared modulus of \(\phi\) is at most the expectation over the differences of that product of absolute values.
All estimates hold simultaneously in the indicated frequency range.
Taking \(D_1>2D_2+10\) in (7) and applying Markov's inequality to the exceptional conditional probability over the differences proves (8).

Use the orthogonal splitting of \(\mathcal T\) into the real line through \(B_*\) and its complement.
On the current old tests the Schur corrections have norm at most \(n^{a_0}\) for a fixed \(a_0\), for every new draw.
On any line parallel to \(B_*\) the determinant has degree nine and fixed nonzero leading coefficient in the unit coordinate.
Thus its sublevel \(|\det|\le 2n^{-A_2}\) on this line has length \(O(n^{-A_2/9})\) by factoring over the complex numbers and taking the union of the nine root neighborhoods.
Choose \(A_2>9(A_0+8)\).
Apply the [Gaussian smoothing proof](../claims/Yin_C_F0610_v1.md#smoothing) to this line, taking \(B_2\) sufficiently large after \(a_0,A_2\).
The added Gaussian of coordinate standard deviation \(n^{-B_2/2}\) changes the determinant by at most \(n^{-A_2}\) except with probability \(O(n^{-10})\), by the polynomial derivative bound on the enlarged ball.
The joint density there is at most \(C n^{A_0}\) times its marginal density on the complement, plus \(n^{-D_4}\) for any fixed \(D_4\), taking \(D_2\) sufficiently large last.
Indeed invert first along the line, using its marginal up to the threshold in (8), and use full Fourier inversion and (8) beyond that threshold with the Gaussian tail outside the frequency ball.
Integration using the length bound gives \(O(n^{-6})\) conditional failure for \(D_4>a_0\dim\mathcal T+8\).
Including the old exceptions gives (5).

For later simultaneous use the exponent four in (5) may be replaced by any fixed \(D_0\), increasing \(A_2\).
In the old counts the deterministic \(o(m'/\log m')\) bound with failure \(O(n^{-4})\) first implies an expectation \(o(m'/\log m')\), since the counts are at most \(9m'\).
Changing one independent upper-row group changes a count by at most twice the channel dimension.
The [bounded differences estimate](../claims/Yin_C_F0186_v4.md#row-concentration) therefore adds only \(m'/(\log m')^2\) to this expectation outside \(\exp(-c m'/(\log m')^4)\).
All other old tests above already have exponential failure or allow any prescribed failure power.
In (8) increase \(D_1\) for the Markov step, and in the smoothing estimate increase \(A_2,D_4\) and the Gaussian error exponent before the final choice of \(B_2,D_2\).

<a id="start"></a>
## Starting the ordinary prefix

We still need an incoming polynomial inverse bound for \(M\).
For this step all sites are ordinary, with the original \(n^{-1/2}\) normalization and raw amplitudes at most two.
For each fixed \(D_0\) the bound holds with failure \(O(n^{-D_0})\) for the full ordinary complement of site \(1\), with a norm exponent allowed to depend on \(D_0,z\).
I detail the inputs to the [fixed-index proof](../claims/Yin_C_F0604_v1.md#argument) because its statement assumes fixed laws.
Only one ordinary active coordinate per site and the initial groups are needed here.
The ratio steps then use (5).

First consider \(M\) on \(m_0=n-O(1)\) ordinary sites, with singular values in increasing order.
The bounds below are independent of any fixed codimension once \(n\) is sufficiently large.

1. The [low-space observations](../claims/Yin_C_F0385_v12.md#low) apply to \(M\) and its adjoint outside exponential failure.
   The strict expansion and joint kernel tests are the ones in [the example](Yin_D_F0100.md#example).
   To check the probabilistic input in the [mixed domain argument](../claims/Yin_C_F0385_v11.md#branches), use the full row norm bound in [the old tests](#old) instead of deleting high rows.
   The sparse and noise-rich tests use the [projected cross estimate](../claims/Yin_C_F0385_v10.md#cross).
   On each prescribed rectangle the independent raw real coordinates, with their phases in the coefficient map, are bounded by two and have covariance identity.
   The leading complex input projection of rank \(d\) restricted to these phase lines has real Gram a positive contraction of trace \(d\) and rank at most \(2d\).
   Thus at least \(c d\) real directions have a fixed singular floor.
   The [bounded-product projection argument](../claims/Yin_C_F0395_v1.md#probability) gives the exponential estimate at a fixed multiple of \(\sqrt d\) in raw units with no common law required.
   This is independent of the positive threshold of the complex singular directions after dividing by that threshold.
   The old count and cross row energy estimates there use only second moments and independent upper-row groups, and the coordinate rounding, rank tiers and [order of the entropies](../claims/Yin_C_F0385_v11.md#order) are deterministic.
   The drift branch is unchanged.
   In particular every sufficiently low unit right singular-space vector has at least \(c m_0\) sites with observation of modulus at least \(c/\sqrt{m_0}\) in some color against any unit output channel.
   The left low space gives the analogous site norm bound.
2. The reverse principal deletion in the fixed-index proof now gives fixed \(h,A>0\) with
   \[
                          s_{2h+1}>n^{-A}                              \tag{9}
   \]
   outside \(O(n^{-D_0})\).
   Indeed two independent normalized copies differ by at least \(m_0^{-1}\) with probability bounded below in every color and pair.
   Use [the separated restoration](../claims/Yin_C_F0399_v2.md#fast) with \(\kappa=1/2\), the observation threshold above and \(A\) large as in (4) of the fixed-index proof.
   Each reverse step then has conditional probability \(O(m_0^{-c_9})\) on its projection tests, for a fixed \(c_9>0\).
   Choose a fixed number \(d_0\) of deletions with \(c_9d_0>D_0+2\) and \(2h>9d_0+81\).
   On failure of (9) with the low-space tests, at least \((c m_0)^{d_0}\) ordered lists pass, by vanishing on earlier choices.
   The expected number is at most \((C m_0^{1-c_9})^{d_0}\) by restoration in reverse order.
3. Use the [ordinary one-site targets](../claims/Yin_C_F0385_v14.md#one-site) on the real phase lines.
   Their output space here is the full complex matrix space as a real space.
   Indeed the two noises with coefficients \(M_4\) and \(M_4+E_{14}\) have the same kernel and their transposes have distinct kernels.
   This rules out transposed and adjoint equivalences, including signs.
   The untransposed conjugate comparison on all first-row and first-column units would require inverse scalar changes, impossible at \(z\notin\mathbb R\) by the drift.
   Alternatively, [the isolated word](#words) for \(M\) shows directly that a nonzero real functional has a nonscalar paired kernel.
   The fixed-height comparisons on disjoint periodic panels use the same paired-tree transfer as above.
   It supplies the uniform positive singular fraction and floor after a bounded gap cut, with exponential failure at fixed accuracy.
   The complementary target \(I_9-ee^*\) for a coordinate \(e\) is therefore available, together with the two low-space observations.

Now fix an integer \(a>16(D_0+2)\) and take \(m_0=m-a(4h+4)\).
Use \(a\) disjoint terminal groups of \(4h+4\) ordinary sites each, exposing all edges internal to the terminal list.
Take the largest gap \(s_j<n^{-A_*h}s_{j+1}\) at \(1\le j\le2h\), or \(j=0\) if there is none, choosing \(A_*\) sufficiently large.
By (9) every retained value above the cut is at least an inverse power of \(n\).
For a positive gap all lower vectors are in the low spaces just used.
The [initial comparison](../claims/Yin_C_F0385_v17.md#start) applied to the first \(j\) sites of any one group gives
\[
        |\det M_{\rm first}|\ \ge\ n^{-C}\prod_{i>j}s_i
                                                                        \tag{10}
\]
except with conditional probability \(n^{-1/16+o(1)}\) on these common old tests.
Here \(M_{\rm first}\) uses those \(j\) extra sites, with \(j=0\) automatic.
To specify the transfer, the [disjoint initial alternatives](../claims/Yin_C_F0186_v46.md#initial) and the [ordinary slot construction](../claims/Yin_C_F0385_v2.md#terminal) are deterministic given the two observations, the complementary target and the norm and gap bounds.
Use \(\lfloor m_0^{1/8}\rfloor\) alternatives per site, with \(O((h m_0^{1/8})^2)=o(m_0)\) exclusions.
The fixed \(h\) makes the lower bound on the selected top coefficients a fixed inverse power relative to the product above the cut, with the lower singular terms absorbed by the chosen gap as in the initial comparison.
For the [reverse evaluation](../claims/Yin_C_F0362_v9.md#many-power-original-return), each raw site vector has 21 independent real coordinates on the prescribed phase lines.
Its two-copy difference is uniformly bounded and has covariance \(2I\).
Thus for an order-\(d\) coefficient tensor on \(d\) distinct sites, the expected squared modulus of its contraction with the differences is \(2^d\) times the squared Hilbert–Schmidt norm.
The modulus is bounded by a fixed multiple of that norm since \(d\le18\).
This gives a uniform positive probability for a fixed fraction of the norm, independently on disjoint tuples, in the [whole-site comparison](../claims/Yin_C_F0376_v15.md#return).
The subsequent independent fair endpoint selections have exactly the original individual laws.
Hence the same fixed-degree sign estimate and reverse evaluation give the stated exponent for changing parameters.
All the groups have independent cross edges given the old sample and internal links.
Their simultaneous failure is \(O(n^{-D_0})\).

For a successful group, (10) gives a polynomial inverse bound.
In fact, padded by \(9j\) zeros, the old matrix changes by rank at most \(18j\).
For the product of all but the smallest singular value of the enlarged matrix use polynomial bounds on the first \(18j\) decreasing values.
The remaining product is at most that of the first \(9m_0-9j-1\) decreasing old values.
Relative to (10) the missing \(8j+1\) factors are all bounded below by an inverse power.
Division proves the bound, also for the empty start.

For each group and each possible \(j\) use a deterministic order beginning there and continuing with one remaining site at a time.
Apply (5) with failure exponent \(D_0\) to every such step.
The incoming polynomial bound supplies a polynomial bound on the Schur matrix by its formula.
Its fixed dimension and determinant bound give a polynomial bound on its inverse, hence on the enlarged inverse by block elimination.
Choose exponents successively along the fixed finite number of steps.
The fresh links to the first \(m_0\) sites are independent of each incoming matrix.
Charge failures on the deterministic lists before choosing any successful group.
This proves the claimed old inverse estimate.

<a id="border"></a>
## The actual rank-two border and nearby configurations

The old first letter on \(m=n-1\) sites is \(\mathrm i/\sqrt n\) times a real skew-symmetric matrix with independent fair signs above the diagonal.
It is always invertible by [the parity calculation](Yin_D_F0100.md#example).
The [ambient fixed-law estimate](../claims/Yin_C_F0604_v1.md#statement) for this letter gives a polynomial inverse outside a summable sequence of probabilities.
Reserve this single event in common for all changes of the real letters.
The other first-letter event is that all entries at site \(1\) take the small value, again with summable exceptions.

On these events, outside additional probability \(O(n^{-D_0})\), the old inverse of \(H\) is polynomial by triangularity and [the ordinary prefix](#start).
Use (5) for (1) with failure exponent \(D_0\).
Block elimination gives a polynomial bound on the inverse with the coordinate border.
Restoring the original first-letter column and row at site \(1\) changes the full matrix by \(O(e^{-n^3})\) in norm, so the inverse remains polynomial by the Neumann series.
The denominator has nullity two on the odd sizes.
Replace the coordinate border by the independent rank-two Gaussian \(UV^*\) of [the three-block system](../claims/Yin_C_F0661_v1.md#slots).
Use isometries \(U_K,U_L\) onto \(\ker Q,\ker Q^*\).
The [border determinant formula](../claims/Yin_C_F0621_v1.md#coordinates) gives a lower bound on the absolute determinant ratio by
\[
                        |\det(U_K^* U)\det(V^*U_L)| .
\]
Indeed the corresponding factors for the coordinate isometries are at most one.
The same expansion works for arbitrary rank-two factors.
These two Gaussian projections have polynomially bounded inverse norms and the full factors have polynomial norms outside \(O(n^{-D_0})\) after enlarging the exponents.
For a two-column square Gaussian projection one can condition on either column and bound the distance of the other to its span using one complex Gaussian coordinate.
The product of the new matrix with the inverse of the coordinate-bordered matrix differs from identity by rank at most four.
All but at most eight singular values are one by applying the rank bound to its squared modulus.
Its polynomial norm and determinant lower bound thus give polynomial inverse norm.
Write \(G\) for this actual full inverse.

In particular, for any fixed \(k_0\) we may enforce polynomial inverse bounds simultaneously on the base and **all** configurations obtained by flipping at most \(k_0\) real strict upper entries, outside summable probabilities at fixed \(z\notin\mathbb R\).
There are \(O_{k_0}(n^{2k_0})\) possible index lists.
For each deterministic list the probability measure after flipping is dominated by \(4^{k_0}\) times the original measure, since the odds in either direction are at most four.
The two first-letter exceptions are common and are charged only once.
Take \(D_0>2k_0+3\) for the other exceptions.
The Gaussian border can be the same throughout.
For a change of rank at most a fixed \(r\) and polynomial norm, both the determinant ratio and its reciprocal are polynomially bounded on this event.
Indeed apply the norm bound to identity plus the corresponding rank-\(r\) change times the initial inverse and then reverse the comparison.

<a id="slots"></a>
## A choice of the two observation maps

Use the [modified slot convention](../claims/Yin_C_F0661_v1.md#slots) with an output idempotent on each orientation whose range is exactly the middle group.
This is available here.
In the original symbol at the base in [the word calculation](#words), write \(J_c\) for middle insertion and \(K_+\) for its inverse at the base.
Then
\[
                        J_c D J_c^{\mathsf T}K_+
\]
belongs to the stable output noise ideal in that summand, with zero component in the transposed summand.
Indeed the isolated products (4) preceded by a pure middle first-column unit give every \(J_c E_{ij}J_c^{\mathsf T}K_+\) by linear combinations, using the corresponding row of the isolated middle products.
Only separation of the two orientations is needed for this assertion.
The product with \(F_{13},F_{31}\) separates them already, over \(\mathbb C(z)\), with no conjugated coefficients needed.
For the reversed transposed orientation take the base \(x_1=-1,x_4=-1\), other entries zero, so its signed substitution has identity outer blocks.
Interchange \(F_{13}\) and \(F_{31}\) to isolate it.
The opposite summand is regular also at this base, and the [invariance of the noise ideal](../claims/Yin_C_F0661_v1.md#slots) allows the two choices.
In each triangular order the selected idempotent is
\[
                    \begin{pmatrix}0&0&0\\J&I&0\\0&0&0\end{pmatrix}.
\]
Thus \(B_\pm=J_c\), \(C_\pm=J_c^{\mathsf T}\), and the input graph in either triangular order is \(\iota_\pm w=(0,w,Pw)\) in groups.
For the fourth mark take \(v_0=\iota_+e_4\).
The full coefficient \(A_*=H_4\) gives
\[
                          v=A_* v_0=e_{c_3},                            \tag{11}
\]
because \(P e_4\) is the third channel of the first outer summand, killed by the lower triangular noise there.
The opposite input lift of \(e_3\) pairs to one with \(v\).
The middle readout is the actual \(G_z\) of [the smaller bordered equations](../claims/Yin_C_F0621_v1.md#border).

Let \(O_1\) be the mask of available sites, \(T_1=O_1^c\), with \(1\in T_1\) and \(|T_1|=o(n)\).
Use the same mask on all middle channels and the same mask when comparing configurations.
Let \(I\) include the masked middle space in all middle slots.
Take independent standard circular Gaussian probes \(f_0,g_0\) on this space after the mask, and set
\[
              f=J_c I f_0,\qquad g=g_0^* I^* J_c^{\mathsf T},
                 \qquad \mathcal B=I^*G_z I .
\]
Use any fixed finite list of such pairs.
The tests below are uniform in the indicated center and leaf choices.
The mask may depend on the input but is chosen independently of these last probes.

<a id="joint"></a>
### Separating the coefficient with both actual orientations present

Use \(\xi=(1,0)\), or its entire complex line.
This belongs to [the homogeneous restrictions (1)](Yin_D_F0100.md#asymmetric) and to any further homogeneous restrictions on \(x\).
Here \(\delta'_i(0)=0\), while \(\gamma'_i(0)=0\) need not reproduce \(\gamma_i\) as required in (2) there.
For a real mark the genuine derivative now has both terms
\[
                      -\gamma_i u_yGf-gGv_y\delta_i ,
       \quad \gamma_i=gG I_i A_*,\quad \delta_i=A_*\pi_i Gf .            \tag{12}
\]
Here \(I_i,\pi_i\) insert and extract all three groups at the site.
The two lists of edge weights are identical, including after complex-linear extension of the real axes.
The joint direction for the ordered pair of leaf rows
\[
                          (gG I_l,\ (\pi_lG f)^{\mathsf T})
\]
is \((\delta_i,\gamma_i^{\mathsf T})\), with a common minus sign in (12).
The target is \((v,0)\).

In this example the following lower estimate holds simultaneously for **every** pair of complex rows \(\lambda,\nu\) with \(\lambda v=1\), without a bound on either row.
For each fixed \(\kappa>0\), outside summable failures at fixed \(z\), fewer than \(\kappa n\) available sites have
\[
                       |\lambda\delta_i+\nu\gamma_i^{\mathsf T}|
                                                       < n^{-1}.       \tag{13}
\]
To see this take a variable column \(w\) on \(O_1\), extending it by zero to the other sites.
Write \(W_{ab}^{\rm out}\) for the real letter adding \(E_{ab}\) in the middle.
Set
\[
       c=e_4\otimes w,\qquad
       u_\ell=(0,0,w,-Zw),\qquad u_k=0,\qquad r=0 .
\]
Impose \((Yw)_{T_1}=(W_{14}^{\rm out}w)_{T_1}=0\) and \(V^*u=0\) for the actual Gaussian border.
This gives a linear space \(\mathcal W\) of codimension at most \(2|T_1|+2\) in the available site space.
Then \(M c\) is supported on \(O_1\) and the bordered matrix sends \((0,c,u)\) to the pure middle source \(M c\), since \(Q^*u=P c\).
Put \(F w=I^*M c\).
Its fourth coordinate is \(w\), and \(\|F\|\le C\) on the bounded letter tests, since only \(W_{14}^{\rm out},Y,I\) enter.
Here and below the small-value first column preserves the letter bounds used on the old sample.
At each site this solution gives \(A_*\pi_i(0,c,u)=v w_i\).

Condition on the array, the border, \(g_0\) and the projection of \(f_0\) off \(F\mathcal W\).
The remaining contribution to \(\delta\) is \(v\otimes w\) with \(w\) a circular Gaussian on \(\mathcal W\) of covariance \((F^* F)^{-1}\ge C^{-2}I\) there.
All other contributions to the row in (13) belong to a fixed subspace of site dimension at most \(50\), even allowing the two rows to vary after observing \(w\).
On any prescribed set of \(\lceil\kappa n\rceil\) available sites, project onto the subspace supported there, inside \(\mathcal W\) and orthogonal to these at most \(50\) columns.
Its dimension is at least \(\lceil\kappa n\rceil-2|T_1|-52\).
The event of (13) on this whole set forces the projected Gaussian norm below \(n^{-1/2}\).
Bounding by the product of the one-coordinate disk probabilities in a covariance eigenbasis gives \(\exp(-c_\kappa n\log n)\).
A union over at most \(2^n\) sets proves (13).
One may run this argument whenever \(|T_1|\le \kappa n/8\), without imposing a rate on eventual mask validity.

This verifies a joint visibility estimate where the second term in (12) is retained.
In particular even a row depending on the entire sample and the probes cannot eliminate the specified target on a positive fraction of the available centers.
The argument uses the Gaussian probes themselves.
The adjustable \(w\)'s merely exhibit a subspace in their conditional distribution.

<a id="corners"></a>
### Comparing with the actual centered corner maximum

There is a stronger comparison than a bound on a disk with the exponential height allowance.
Fix any bound \(k_0\) on the number of entries in one real fourth-letter change at a center \(i\in O_1\), with all changed leaves in \(O_1\).
Write the genuine change as \(D_i=e_i d^{\mathsf T}+d e_i^{\mathsf T}\) on sites, with \(d_i=0\) and \(\operatorname{supp} d=L_i\), and assume it is nonempty.
Here \(D_i\) denotes the change of \(W_4\), so \(\|d\|\ge 2/\sqrt n\).
Use a prime on the changed evaluations.
Then, outside summable failures at fixed nonreal \(z\),
\[
                         \|\mathcal B'-\mathcal B\|
                                      \ge c\|d\|                         \tag{14}
\]
simultaneously for these choices.

For the proof use the horizontal rectangle on rows \(O_1\setminus(\{i\}\cup L_i)\) and columns \(T_1\) of the real letters \(2,\ldots,21\), together with the columns \(T_1\setminus\{1\}\) of the first letter.
It has a uniform positive lower stretch outside exponential failure for all the indicated sets.
Indeed after rotating the imaginary columns this is the [independent rectangle calculation](Yin_D_F0100.md#positive).
For each real unit input every row has second moment \(1/n\) and fourth moment \(O(n^{-2})\).
The fixed-input lower bound follows by the second and fourth moments and independent rows, and the upper norm bound follows from bounded independent entries on a pair of fixed nets.
Then use a sufficiently fine fixed net on the input sphere.
For \(|T_1|\le\eta n\) the total entropy for that net and all such sets is \(O(\eta\log(1/\eta))n+O_{k_0}(\log n)\), paid by a sufficiently small fixed \(\eta\).
Real and imaginary parts give the complex estimate.
The omitted first-letter column has norm \(O(e^{-n^3})\) on the small-value event.
Consequently the sublists of columns corresponding to \(Y,W_{14}^{\rm out}\), and also to \(Y,W_{31}^{\rm out},X\), have the same kind of lower bound.
Indeed the indicated color combinations have a fixed least stretch on the real-letter coordinates alone and the first letter only adds further columns to the tested independent list before taking the combination.

In particular one can choose \(w\) supported on \(O_1\), with \(w_i=1,\ w_{L_i}=0,\ \|w\|\le C\) and \((Yw)_{T_1}=(W_{14}^{\rm out}w)_{T_1}=0\).
Solve for the remaining entries by the adjoint rectangle with the two color combinations, since \(Y\) and \(W_{14}^{\rm out}\) are Hermitian.
The right side from site \(i\) is bounded by the letter norms.
For \(c=e_4\otimes w\), both \(P c\perp\ker Q\) and \(P c\perp\ker Q'\) hold since the first summand has kernel only on its first channel and \(P c\) uses only its third.
The equations for \(G_z,G'_z\) give
\[
       (\mathcal B'-\mathcal B)I^* M c
                  =-I^*G'_z(e_3\otimes d),\qquad \|M c\|\le C .
\]
Write \(c'=G'_z(e_3\otimes d)\), and let \(u_0\) span the first-letter kernel with first site value one.
It differs from the first site vector by at most \(e^{-n^3/2}\) in norm.
The third channel of the equation \(M' c'-(e_3\otimes d)\in J\ker (Q')^*\) gives, for some \(\alpha\in\mathbb C\),
\[
             W_{31}^{\rm out}c'_1+c'_3+Y'c'_4
                                      =d-\alpha X u_0 .
\]
On \(O_1\setminus(\{i\}\cup L_i)\), use the second rectangle above with inputs \(c'_{1,T_1},c'_{4,T_1}\) and \(\alpha e_1\) on the \(X\) columns.
The \(Y'\) crossing columns are unchanged.
Absorb the exponentially small error from \(u_0-e_1\).
It follows that
\[
             \|c'_{1,T_1}\|+\|c'_{4,T_1}\|+|\alpha|
                                        \le C\|I^*c'\| .
\]
The same third row on the leaves now gives \(\|d\|\le C'\|I^*c'\|\), proving (14).

For each pair of probes the centered scalar difference is \(g_0^*(\mathcal B'-\mathcal B)f_0\).
Condition on the array, border and mask and use a top right singular vector first, then the scalar product with \(g_0\).
Two one-dimensional Gaussian lower bounds and a union over the polynomially many lists show that these differences all have modulus at least \(n^{-C}\) outside summable failures.
By [the determinant ratio bounds](#border), the same holds after multiplication by the actual determinant ratio.
Thus in the notation of [the centered polynomial](Yin_D_F0100.md#asymmetric), with one pairing and \(p(N)=N\), every group containing even one such nonzero axis satisfies
\[
                     \max_Y |P(0,Y)|\ge n^{-C}                         \tag{15}
\]
when the single-axis corner is among the choices.
The number of groups need not be fixed.
Every nonzero change of a given entry in the two-point model is its unique flip.

<a id="completion"></a>
## The actual diagonal difference

For a secondary group let \(u_j,v_j\) be the leaf extraction and insertion for one of its axes, with the oriented real weights included.
We use disjoint packets of bounded length, with any growing number of disjoint groups.
In fact the diagonal bound below also applies to polynomially many axes in one list.
Write
\[
  B_{jk}=u_jGv_k+u_kGv_j\quad(j\ne k),\qquad
  D_0(y)=\sum_j y_j u_jGv_j,\qquad
  D_H(y)=\tfrac12\sum_j y_j H_{jj}.
\]
The \(H_{jj}\) here denote the diagonal outputs of the [final quadratic interpolation](../claims/Yin_C_F0570_v1.md#argument), separate from the coefficient matrices of the three-block pencil.
On the polynomial inverse event all \(B_{jk}\) and all raw diagonal terms have norm at most \(C k_0\|G\|/n\), since each packet has at most \(k_0\) weights of modulus at most \(5/(2\sqrt n)\).
For the actual interpolation on the retained indices
\[
                  H_{jj}=\sum_{p\in P_0,\ q\in Q_0}
                                       \lambda_{jp}\mu_{jq}B_{pq} .
\]
The two pivot sets are disjoint, of bounded size depending only on the fixed dimensions and degree, and both coefficient lists have moduli at most one.
These facts survive every allowed subsequential choice of the angular data.
Thus each such diagonal has the same order bound up to a fixed factor.
This argument permits every prior bounded deletion and every further deletion made in the weighted descent.
Earlier completions have no linear contribution, as in [the derivative reduction](Yin_D_F0100.md#linear).

Even if one keeps just the low rank and the off-diagonal error bound of the interpolation, a further bounded deletion suffices.
For a scalar coordinate of the completion of rank at most \(r\), let \(b\) bound the off-diagonal entries on the permitted indices.
At most \(r\) diagonal entries can exceed \(r b\) in modulus.
Otherwise a principal block of size \(r+1\) is strictly diagonally dominant and invertible.
Apply this to each of the fixed number of coordinates.
The off-diagonal bound is polynomial for the interpolation constants there, since the rank-zero comparison bounds \(e(w)\) by the maximum off-diagonal test, and the two bounded pivot sets give a dimension-dependent error constant in (2) of that interpolation.
For the explicit formula no extra deletion is needed.

For the whole line \(\xi=(\xi_0,0)\), the actual residual from [the proposed test](Yin_D_F0100.md#limits) therefore satisfies
\[
    |\xi_0\gamma_i(D_0(y)-D_H(y))\delta_i|
                    \le n^C\|\xi\|\,\|y\|                               \tag{16}
\]
on every surviving axis space, simultaneously over centers, groups and the indicated completions.
Indeed use the two probe norms, the norm of \(G\) three times and the square root of the number of axes for the linear sum.
The probe norms are polynomial outside summable failures.
By (15) the right side is at most \(n^{C'}\max_Y|P(0,Y)|\,\|\xi\|\|y\|\) when there is an available nonzero single-axis corner.
The same is true with the joint maximum including the primary changes.
The constants can depend on the fixed packet length and on \(z\).
This gives a polynomial loss relative even to the centered maximum.
It does not assert a size-independent ratio to the smallest possible corner bound, or an exact zero of the residual.
The polynomial loss fits in the height allowance below.
If all the changes vanish then (16) holds with zero left side for the explicit interpolation.

The estimate is a bound for the actual scalar contraction.
For the cyclicity choices in the example the [failure of full matrix cancellation](Yin_D_F0100.md#obstruction) still holds on the same odd sizes and probes.
Thus the free cancellation requirement is strictly stronger than this control for the specified direction line.
A failure of that requirement alone does not force the scalar residual above the Boolean budget.

<a id="area"></a>
## Event and level quantifiers

At each fixed \(z\notin\mathbb R\) all the probability estimates above are for the unconditioned sample, with arbitrary coupling across sizes.
Where a mask size is used, the estimate applies jointly with the stated size bound.
In particular the estimates apply simultaneously to choices of the packets from the actual configuration on the resulting good event.
They do not give a conditional probability bound on every prescribed rare section.
The claims about determinants at the alternatives use boundedly many flips per comparison.
There is no bound here on the inverse at every corner of an unrestricted cube with growing support.
The bound (16) itself needs only the base inverse.

For a fixed coupling use Borel–Cantelli at each fixed nonreal level and then Fubini.
Almost surely on each fixed compact chart, for almost every level, all the displayed polynomial bounds hold eventually through the odd sizes.
The exponents can vary with the level.
For measurability one can use the union over integer powers in these eventual bounds and the finite lists of possible changes, using the explicit norm estimates for the completions.
Hence outside area tending to zero any such polynomial cost is below \(e^{g_1/1000}\) eventually, with \(g_1=n/(\log n)^6\).
This use of Fubini requires no uniform inverse estimate on a chart.

For comparison with [the direction test on disks](Yin_D_F0100.md#direction), let \(t,\Delta,\phi\) be the log height ratio, base determinant and normalized base determinant there.
In particular
\[
     e^t=\frac{\sup_{8D}\|\Delta\mathcal B\|_{\max}}
                   {\sup_{8D}|\Delta|},\qquad
     \phi=\Delta/\sup_{8D}|\Delta| .
\]
There is a deterministic lower bound \(e^t\ge c/n\) on the bounded letter and mask tests.
In fact \(\mathcal B Fw=I^*(e_4\otimes w)\) for every \(w\in\mathcal W\) from [the joint direction](#joint), with \(\|F\|\le C\) and \(\mathcal W\ne0\).
Thus the maximum entry is at least \(c/n\) at every invertible level, in particular at a determinant maximum.
Consequently (16) fits the \(e^{t+6g_1}\) budget on the stated levels.

For an upper bound on \(t\), use the [height disk comparisons](../claims/Yin_C_F0637_v1.md#heights) for the two polynomial lists \(\Delta,\Delta\mathcal B\).
The degrees are \(O(n)\) by cofactors.
Off disks of total area tending to zero the relative area with either log deficit greater than \(w_n=n^{1-1/1000}\) tends to zero, by the integrated deficit bound there and bounded overlap.
The same disk discard applies to any of the preceding area exceptions by bounded overlap and Markov's inequality.
At a passing point with \(\|\mathcal B\|\le e^{g_1/1000}\) the second deficit gives \(t\le g_1/1000+w_n\).
On the retained levels \(|\phi|\ge e^{-w_n}\).
Thus for the joint polynomial direction
\[
             \xi_0\longmapsto
                     \xi_0 e^{-t}\phi\,(\delta_i,\gamma_i^{\mathsf T})
\]
every row normalized on \((v,0)\) has supremum at least \(e^{-g_1/20}\) on the unit ball at all but the allowed fraction of centers by (13).
The fixed-coordinate target in the leaf rows is exactly \(gG I_l A_*v_0\) by (11) and (12).
The direct inverse estimate already bounds this coordinate by a polynomial at almost every fixed level, simultaneously for all leaves.
No additional matching prescription is necessary for this example.

There is also a spectral consequence **on these odd sizes**.
Use the [strict numerator criterion](../claims/Yin_C_F0621_v1.md#statement) with cutoff \(h+2=O(\log n)\).
The middle block of \(G\) is \(G_z\).
Its polynomial norm implies that the normalized correction \(J_{h+2}/n\) tends to zero almost everywhere, including after the allowed projections.
For local \(L^1\) convergence use (3) of that criterion in \(L^2\) on a fixed disk.
The monic potential minus the scalar \(\int\log^+|\lambda|\,d\mu_n(\lambda)\) has uniformly bounded \(L^2\) norm there, since \(\log|z-\lambda|-\log^+|\lambda|\) does uniformly in \(\lambda\).
This follows by translation on bounded \(\lambda\) and the uniform large-\(\lambda\) bound.
Consequently \(J_{h+2}/n\) differs from a scalar by a uniformly \(L^2\)-bounded term.
Those scalars are bounded since \(J_{h+2}/n\to0\) in measure.
The resulting uniform \(L^2\) bound gives \(L^1\) convergence and hence weak Brown convergence along the odd sizes by that criterion.

The test uses the specific double triangular structure, the available first-row and first-column units, the zero diagonal axial laws, and uniform boundedness and variance on the ordinary complement.
It leaves open the unrestricted singular evaluation question.
In particular the deterministic joint direction exhibited by the adjustable \(w\)'s need not exist for a general strict numerator, and the probability proof needs ordinary old inverse control as well as a direction for the remaining determinant.
Thus the example supplies no negative test against the actual first derivative at the required scale.
