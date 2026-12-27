---
author: Yin
---

# A rectangular estimate with different upper and lower coefficients

<a id="statement"></a>
## Scalar measurements in an ordered array

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) let \(X_j\), \(1\le j\le g\), be independent real symmetric arrays with zero diagonal and independent centered strict upper entries of variance \(1/n\) satisfying [(L-off)](../tasks/Yin_T_F0013_v2.md#input-model).
Their full records are independent over unordered pairs and independent of auxiliary data.
Use arbitrary coupling across sizes.

On fixed finite-dimensional complex Hilbert spaces \(V,H,L\) use a compact family of maps
\[
  D:V\to H,\qquad B_j^+,B_j^-:V\to H,\qquad T:V\to L .
\]
Each of the two stacks \((B_j^+)_{j>0}\), \((B_j^-)_{j>0}\) is injective.
For \(E\subseteq V\) put \(G(E)=DE+\sum_{j,\pm} B_j^\pm E\).
Assume
\[
 \dim G(E)\ge\dim E,\qquad
       \dim G(E)>\dim E\quad\text{if }0\ne E\subseteq\ker T.          \tag{1}
\]
The two signs in these coefficients refer only to the order of the endpoints.
The matrices need not arise from transposes.

Delete a set \(P\), write \(O=P^c\), and take \(J\subseteq O\) of size at least \(\eta n\), with fixed \(\eta>0\).
For \(x\in V^O\) consider the two outputs
\[
  (\mathcal A x)_i=D x_i+
           \sum_{j=1}^g\sum_{l\in O,\ l\ne i}X_{j,il} B_j^{[i,l]} x_l,\quad
      i\in O,\qquad
  \mathcal T x=(T x_i)_{i\in J}.                                      \tag{2}
\]
Write \([i,l]=+\) when \(i<l\) and \([i,l]=-\) when \(i>l\).
For each \(P,J\) prescribe at most \(\exp(C_1n)\) tests, given the auxiliary data and all full records meeting \(P\).
A test specifies the tuple of maps above and a subspace \(\mathcal E\subseteq H^O\oplus L^J\), with measurable choices.

For every fixed \(0<\theta<1\) there are constants \(\alpha,c,c'>0\) such that outside probability \(O(e^{-c'n})\), simultaneously for all these tests with \(|P|,\dim\mathcal E\le\alpha n\),
\[
 \#\{i\in O:\|x_i\|\ge1\}\ge\theta n
 \quad\Longrightarrow\quad
     \operatorname{dist}\big((\mathcal A x,\mathcal T x),\mathcal E\big)
                                                \ge c\sqrt n .         \tag{3}
\]
One also has the [linear inverse outside \(\theta n\) sites](Yin_C_F0700_v1.md#statement) for each test, with norm at most \(n^2\) on the orthogonal projection of the two outputs off \(\mathcal E\).
In particular \(\mathcal E\) may contain all prescribed directions in the observation from a set of \(o(n)\) exposed centers.
No restriction is imposed on the magnitudes of \(x\) on any sites.
There is no assertion of a single inverse over all choices of tuples.

<a id="argument"></a>
## Why neighboring planes suffice

Set \(d=\dim V\), \(q=\dim H+\dim L\), taking \(d>0\) since the zero case is immediate.
Pad with zero observation outputs outside \(J\).
Use \(D_i=(D,T)^{\mathsf T}\) on \(J\) and \(D_i=(D,0)^{\mathsf T}\) elsewhere, meaning vertical concatenation.
Extend all noise maps by zero on the last coordinates and retain their notation.
At an observed site we have
\[
             \dim\left(D_i E+\sum_{j,\pm} B_j^\pm E\right)
                           \ge\dim E+1\qquad(E\ne0).                  \tag{4}
\]
Indeed the image projects onto \(TE\), and the intersection with the old output contains \(G(E\cap\ker T)\).
If \(E\cap\ker T=0\) use instead that some noise image is nonzero.
The corresponding inequality without the extra one holds on all sites by (1).

Here is a quantitative rank bound that also fixes the order of constants.
Partition the ordered sites into \(k\) consecutive nearly equal intervals, and partition \(O\) into cells by interval and membership of \(J\).
Write \(t(i)\) for the cell of \(i\) and \(O_t\) for cell \(t\).
Use arbitrary planes with orthogonal projections \(\Pi_t\) in \(V\), of ranks \(r_t\).
For \(i\in O\) form
\[
  \Phi_i=\sum_{\substack{t\ {\rm in\ a\ different}\\{\rm interval\ from}\ i}}
      \frac{|O_t|}{n}\sum_j B_j^{[i,t]}\Pi_t (B_j^{[i,t]})^*,
     \qquad
  C_i=D_i\Pi_{t(i)}D_i^*+\Phi_i,                                     \tag{5}
\]
where \([i,t]\) is constant for all members of that cell.
For a fixed \(M\ge1\) suppose the nonzero planes occupy at least \(n/M^2\) sites.
There is \(\zeta>0\) independent of \(M\), and there are \(\lambda>0\) and \(k_*\) allowed to depend on \(M\), such that for every fixed \(k\ge k_*\), all sufficiently large \(n\), and \(|P|\le n/10\),
\[
        \sum_{i\in O}\#\{\text{eigenvalues of }C_i\ge\lambda\}
                   \ge \sum_t |O_t| r_t+6\zeta n .                    \tag{6}
\]

To prove this choose \(\lambda_0>0\) so the matrix
\[
      D_i\Pi D_i^*+\sum_{j,\pm} B_j^\pm\Pi(B_j^\pm)^*
\]
for a nonzero projection \(\Pi\) of rank \(r\) has at least \(r+\mathbf1_J(i)\) eigenvalues at least \(\lambda_0\).
This follows from (4) and compactness over the finitely many ranks and two observation choices.
Choose a finite partition of the nonzero projections into groups of equal rank with sufficiently small diameter that replacing the projections in the two noise sums by any two averages of projections in the same group loses at most \(\lambda_0/2\) in operator norm.
For every such group, except on its first and last \(\lceil 2\beta n\rceil\) sites, at least \(\beta n\) of its sites lie in distinct intervals from the present site on each side, once \(k\) is sufficiently large.
Here each side can use many intervals and at most \(\lceil n/k\rceil\) sites share the present interval.
Choose \(\beta\) so the total exception count costs at most \(\eta n/4\) in the rank sum, including the factor \(d+1\).
Thus the required rank at threshold \(\beta\lambda_0/2\) holds on all other sites of nonzero planes by positive semidefinite order.

For every site with zero plane there is still at least one eigenvalue above a fixed positive threshold.
Indeed at least \(n/(2M^2)\) sites with nonzero planes are outside the current interval for large \(k\).
By compactness and injectivity of each separate stack their contributions give a trace lower bound \(c_2/M^2\) in \(\Phi_i\).
Take the smaller threshold including this bound divided by \(q\).
We have gained one on the observed nonzero sites and at least one on all zero sites, before paying for the exceptions.
These together include all of \(J\), proving (6) with, for example, \(\zeta=\eta/10\).

<a id="cap"></a>
## Large input coordinates

Use the [uniform marginal estimates](Yin_C_F0399_v1.md#proof) on both strict triangles of each \(X_j\).
Indeed the strictly upper part is half the sum of \(X_j\) and \(-{\rm i}\) times the Hermitian matrix with strict upper entries \({\rm i}X_{j,il}\).
Use the other difference for the lower part.
The two matrices meet the same marginal hypotheses.
Thus on a common event off exponentially small probability, at each fixed tolerance, every triangular part applied to a scalar vector of norm one has entries bounded by \(C/\sqrt n\) outside that fraction of rows.
Each part, also on every principal restriction, has at most \(\nu n\) singular values above \(4\) for any prescribed fixed \(\nu>0\), by restricting off both exceptional singular subspaces of the two matrices.
The constants can be chosen for any fixed finite list of such requirements.
The two observations of the same entries use no independence from one another.

For a fixed \(k\) also discard in old projections the output sites incident to any position above one in modulus in any letter.
Their number is below any fixed positive fraction of \(n\) off exponentially small probability by (L-off) and the exponential moment bound for independent indicators.
After this discard the sum of squares of the entries with both indices in one interval, summed over all intervals and letters, is at most \(C_g n/k\) off exponentially small probability.
Indeed the truncated squares in the upper triangle are bounded by one and have total expectation at most \(C'_g n/k\).
Use the exponential moment at one and reflection.
These common input estimates will only be used as implications on the original samples.
For a fixed test, condition on the data in the statement before any other exposure.
It suffices to obtain the separate conditional counting estimates below with arbitrarily large fixed exponential rate, as in [the proof with specified lists](Yin_C_F0700_v1.md#cap).
In particular all counts here can absorb \(e^{C_1 n}\) tests and \(3^n\) choices of \(P,J\).

Let \(F\) be the \(\lfloor\delta n\rfloor\) largest input sites for a violation of (3), where \(\delta<\theta/2\) is sufficiently small, and let \(a\) be their smallest norm, at least one.
At least half of \(F\) lies on one side of the midpoint.
Use a fixed positive fraction of rows in \(O\setminus F\) on the opposite side.
There the input from this half of \(F\) uses only one of the two directions.
By compactness and injectivity in that direction at least \(\delta n/3\) sites in \(F\) have a coefficient image of norm at least \(b_0a\), for a fixed \(b_0>0\).
The translated contribution from all of \(F\) to these rows has norm at least \(b_1 a\) in each of a fixed positive fraction of the rows, for a suitable fixed \(b_1>0\), with the conditional failure bound above.
In detail apply [the copied-row count](Yin_C_F0428_v1.md#rows) as in the cap estimate, using the scalar row bound for the color and component with a fixed positive fraction of the large images.
Other terms at that row from distinct positions and colors can be conditioned on.
The sets of large coefficients can be the same throughout these rows because of the location of the chosen half.
The parameters use at most \((d\delta+\alpha)n\) complex dimensions for the inputs on \(F\) and the translation, which we can take sufficiently small after choosing the exponent.
For the remaining sites of \(F\) the choice of direction can also depend on the row, leaving all the copied tests real linear in the same parameters.
Apply the estimates on a fixed set of rows for each choice of \(P,J,F\) and the half, then sum the failure probabilities.
There is no conditioning of an entry on its reflected copy.

Apply the marginal row bounds to the part of \(x\) on \(O\setminus F\), allowing a much smaller exception fraction.
The drift is bounded by the same norm divided by \(\sqrt n\) up to a constant outside such a fraction by summing squares.
On a remaining row also bounding the residual by its norm divided by a fixed multiple of \(\sqrt n\) gives
\[
                        \|x|_{O\setminus F}\|\ge c_3 a\sqrt n
\]
for sufficiently small \(c\) in (3).
Thus it suffices to exclude a test, a set \(|F|\le\delta n\), a translation \(f\in\mathcal E\) and input \(x\) with
\[
    \|x|_{O\setminus F}\|=1,\quad
    \max_{i\in O\setminus F}\|x_i\|\le M/\sqrt n,\quad
    \|\mathcal A' x+f\|\le a_*                                      \tag{7}
\]
for sufficiently small \(a_*>0\) and \(M=\max(1,c_3^{-1})\).
Here \(\mathcal A'\) denotes the combined padded output.
We may impose the further small bounds below on \(\delta,\alpha\) before choosing \(b_1,c_3,M\), because the rank gain \(6\zeta\) in (6) is independent of \(M\).

<a id="planes"></a>
## A small part of the columns with covariance in each cell

Use [the selection by covariances](Yin_C_F0700_v1.md#planes) on the cells.
For clarity we describe the constants, since only columns in other intervals will supply the lower bound.
Fix \(k\) after (6) as specified below, and write \(d_1=2kd\).
On the direct sum of the \(2k\) copies of \(V\), form
\[
                    Q=\bigoplus_t\sum_{l\in O_t\setminus F}x_lx_l^* .
\]
This has trace one.
With a large fixed integer \(h\) use \(\eta_1=1/(2d_1)\), \(\eta_{r+1}=\eta_r/h^2\) and the first gap as in that proof.
Thus for some \(1\le r\le d_1\) the top \(r\) eigenvalues are at least \(\eta_r\) and all others are below \(\eta_{r+1}\).
Write \(\oplus_t\Pi_t\) for the corresponding top projection.
The mass on its nonzero cells is at least \(1-d_1\eta_{r+1}\ge1/2\), requiring at least \(n/(2M^2)\) sites by (7).
Use (6) with \(\sqrt2 M\) throughout.
No condition on \(T\Pi_t\) is needed because the observations are among the output rows.

Partition \(O\setminus F\) into \(h\) groups of nearly equal size.
A union \(U\) of at most \(d_1^2+1\) groups has its corresponding block covariance at least \(Q/h\), by taking a minimum-support convex representation of their average and retaining its whole support.
Set \(\sigma=\eta_r/h,\ \epsilon=c_4\sigma\).
Use projections \(\Pi'_t\) of the same ranks and a vector \(w\) on \(U\) from \(\epsilon\)-nets of the projections and the allowed input vectors in operator and Euclidean norms respectively.
Use centers within those sets, so \(\|w_l\|\le M/\sqrt n,\ \|w\|\le1\).
Retain only centers with
\[
           \sum_{l\in U\cap O_t} w_l w_l^*
                      \succeq\sigma\Pi'_t-3\epsilon I\qquad(t=1,\ldots,2k).
                                                                        \tag{8}
\]
The chosen approximations satisfy (8) by Cauchy–Schwarz as in the cited proof.
The logarithmic count for all the nets and ranks is \(O_k((1+|U|)\log h)+O_{k,c_4}(1+|U|)\).
It is at most \(n\) for all sufficiently large fixed \(h\) and then all sufficiently large \(n\).

<a id="old"></a>
## Passing from drift and noise together to noise alone

Fix all sets and centers and put \(I=O\setminus U\).
Freeze the old principal blocks on \(I\) without exposing the pairs from \(I\) to \(U\).
Write \(A\) for the old operator, with the whole padded drift on \(I\).
Write \(X_{j,\pm}^I\) for the two strict triangles on \(I\), and \(S_{j,\pm}\) for their left singular spaces above 4.
Let \(B_{j,\pm}^I\) act on site columns by \(B_j^\pm\) at each site.
Use also the operators
\[
  (N_{jt}y)_i=
    \begin{cases}
       B_j^{[i,t]} y_i &\text{if the intervals of }i,t\text{ differ},\\
       0 &\text{otherwise}
    \end{cases}
\]
on \(I\), and let \(X_{jt}^I\) be the sum of the two triangular parts restricted as a scalar matrix to columns in cell \(t\), extended by zero on the other columns.
The left singular space \(S_{jt}\) of \(X_{jt}^I\) above 8 has dimension at most \(2\nu n\) on the same singular count event.

For each \(R\subset I\) of size at most \(4\tau n\), take the orthogonal projection \(\mathcal P_R\) off the following sum in the old output, as in [the projection of the old equations](Yin_C_F0700_v1.md#old).

* Include the image by \(A\) of the planes \({\rm ran}\,\Pi'_{t(i)}\) on all sites of \(I\).
* Include the image of all inputs supported on \(F\), all output coordinates on \(F\cup R\), the old restriction of \(\mathcal E\) and all output sites incident in the old square to entries above one in modulus.
* Include \(B_{j,\pm}^I(S_{j,\pm}\otimes V)\) and \(N_{jt}(S_{jt}\otimes V)\) for every \(j,\pm,t\) in the respective lists.

The projected operator \(\mathcal P_R A\) has norm at most a fixed constant by the first pair of singular truncations.
Take \(\delta,\alpha,\tau\) and the large-entry site allowance sufficiently small in terms of \(\zeta,d,q\) for the second item to cost at most \(\zeta n\).
After fixing \(k\), take \(\nu\) small so the last item costs at most \(\zeta n\).
Take \(h\) large so \(q|U|\le\zeta n\).
Then (6) on the approximating planes, with the corresponding direct sums \(C^I,\Phi^I\) of (5) on \(I\), gives
\[
                     \operatorname{Tr}(\mathcal P_R C^I)
                                         \ge 3\lambda\zeta n .        \tag{9}
\]
This follows by subtracting the ranks in the three items and the loss of \(U\) from the rank of the spectral projection at \(\lambda\).
The first item costs at most \(\sum_t|O_t|r_t\).

Set \(\Pi=\oplus_{i\in I}\Pi'_{t(i)}\).
Writing \(D^I\) for the site drift, the first item gives
\[
 \mathcal P_R D^I\Pi
   =-\mathcal P_R\sum_{j,t}N_{jt}
                     (X_{jt}^I\otimes\Pi'_t)-\mathcal P_R A_{\rm loc}\Pi ,
\]
where \(A_{\rm loc}\) consists just of the old noise terms with both indices in the same interval.
The final term has squared Hilbert–Schmidt norm at most \(C_5 n/k\).
Indeed the projection kills the large-entry rows, and on the rest the sum of the within-interval squares has the bound in the cap argument.
The constant \(C_5\) uses only the original norms and dimensions.
For the first sum use the last item to truncate at 8 and then Cauchy–Schwarz.
With \(k\) fixed, for \(n\ge2k\) every nonempty cell with weight \(w_t=|O_t|/n\) supplies the bound
\[
 \|\mathcal P_R N_{jt}(X_{jt}^I\otimes\Pi'_t)\|_{\rm HS}^2
       \le 64\,\|\mathcal P_R N_{jt}(I_I\otimes\Pi'_t)\|_{\rm HS}^2 .    \tag{10}
\]
The right sides times \(w_t\), summed over the pairs, equal \(64\operatorname{Tr}(\mathcal P_R\Phi^I)\).
To handle cells of small weight, omit all terms with \(w_t<\kappa\) from this use of (10).
Each omitted operator on the left has rank at most \(d\kappa n\) and bounded operator norm after projection by the same truncation.
Consequently
\[
 \operatorname{Tr}(\mathcal P_R(C^I-\Phi^I))
       \le 2C_5 n/k+C_k\kappa n+(C_k/\kappa)\operatorname{Tr}(\mathcal P_R\Phi^I).
\]
Choose \(k\ge k_*\) large after fixing \(\lambda,\zeta\) so \(2C_5/k\le\lambda\zeta/2\), and then choose \(\kappa>0\) for \(C_k\kappa\le\lambda\zeta/2\).
By (9) we obtain \(\operatorname{Tr}(\mathcal P_R\Phi^I)\ge c_6 n\) for a fixed \(c_6>0\).
This explains why the rank margin had to be independent of the number of intervals.
All constants of this paragraph precede the choices of \(c_4,h,a_*\).

<a id="cross"></a>
## The remaining independent rows

The fresh row vector at \(i\in I\) for the fixed center \(w\) is
\[
       Z_i=\sqrt n\sum_{j=1}^g\sum_{l\in U}
                        X_{j,il} B_j^{[i,l]}w_l .
\]
Use the original direction also on a pair inside the same interval.
Distinct rows use disjoint unordered pairs.
For the conditional complex covariance discard the positive contributions from such within-interval pairs.
Equation (8) gives
\[
        \mathbb E Z_i Z_i^*\succeq \sigma\Phi_i-C_k\epsilon I,
\]
because the orientation is constant for every other cell and its weight in (5) is at most one.
The projected covariance thus has at least \(c_7n\) eigenvalues at least \(c_7\sigma\), for \(c_4\) small, by the last trace lower bound and the uniform norm bound on \(\Phi_i\).
This is precisely the input to [the Gaussian comparison and lower tail test](Yin_C_F0700_v1.md#cross).
It permits arbitrary real covariances with this complex covariance bound.
Indeed adding the real covariance to its rotation by multiplication by \({\rm i}\) gives the realification of the complex one, so at least a fixed positive multiple of \(n\) real eigenvalues have a lower bound of order \(\sigma\).
For a Gaussian vector with this covariance the exponential Markov test gives
\(\|\mathcal P_R G\|\le c_8\sqrt{n\sigma}\) with probability at most \(e^{-A_0 n}\) for an arbitrarily large fixed exponent \(A_0\) and sufficiently small \(c_8\), independent of \(h,r\).

The fixed-accuracy row coupling in that proof applies since each summand in \(Z_i\) is bounded by \(CM|X_{j,il}|\), all row covariance norms are bounded, and (L-off) gives uniformly vanishing Lindeberg tails outside \(o(n)\) deterministic rows.
For each fixed center couple before choosing \(R\), at accuracy \(c_8\sqrt{\sigma}/8\) on each retained row and with failure probability per row small enough for more than \(\tau n\) mismatches to cost at most \(e^{-A_0 n}\).
This is for fixed \(h,r\) and then all sufficiently large \(n\).

Given a witness to (7), remove at most \(\tau n\) rows where the clipped marginal estimates on both triangles allow larger errors when replacing \(x|_U\) by \(w\).
Write \(R'\) for these rows.
The projected error from this replacement, in the unscaled equations, is at most \(C_\tau\epsilon\).
On \(I\setminus F\) the input off the approximating planes has norm at most \(\sqrt{d_1\eta_{r+1}}+\epsilon\).
Using the bounded projected old operator, the annihilation on \(F\), and (7), we obtain
\[
     \|\mathcal P_{R'} Z\|/\sqrt n
            \le C_\tau(a_*+\epsilon+\sqrt{d_1\eta_{r+1}}).
\]
Take \(h\) sufficiently large and then \(a_*\) sufficiently small for this to be at most \(c_8\sqrt{\sigma}/2\) for every \(r\), using \(\eta_{r+1}/\sigma=1/h\).
Enlarging \(R'\) to \(R\) by the mismatches and exceptional deterministic rows costs at most \(4\tau n\) in total.
The projection decreases and kills the added coordinates, so the Gaussian event just estimated must occur.
The union over \(R,F,U\) costs at most \(2^{3n}\), in addition to the test and net costs already stated.
Take \(A_0>C_1+20\) and sum over all these choices.
The same exponent may be used for the earlier copied-row argument.
The only remaining failures are the common input tests paid once.
This proves (3).

Finally apply [the common inverse row argument](Yin_C_F0700_v1.md#inverse) to the combined output projected off \(\mathcal E\), taking (3) at fraction \(\theta/8\).
Its argument uses only the norm lower bound at that fraction and the \(O(n)\) output dimension.
It gives the stated inverse outside at most \(\theta n\) sites.

## Current assessment

[Selected decision](#decision-ordered-coefficients-reviewed)

## Assessment history

### Decision ordered-coefficients-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:25 |
| status | open |
| reason | The proof groups the input planes by proximity to obtain large images on both sides in the order. The rank margin, the old projection and the conditional estimates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered array](#statement) | Both bounds under (1), separate injective stacks and the prescribed tests. |
| argument | [Proof](#argument) | Whole proof for upper and lower coefficients in increasing order of the sites. |
| support | [Largest inputs](#cap) | Each direction sees the input uniformly on the opposite half. |
| support | [Cell ranks](#planes) | Fixed grid and choice of cross columns. |
| support | [Projection](#old) | Truncation of old triangles, small edge intervals and passage to the noise. |
| support | [Cross rows](#cross) | Covariance, coupling and recovery. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for a pair of conjugate orientations. |
| support | [(L-off)](../tasks/Yin_T_F0013_v2.md#input-model) | Independent centered strict upper entries with unit raw second moment and the averaged tail condition. |
| dependency | [linear inverse outside \(\theta n\) sites](Yin_C_F0700_v1.md#statement) | Norm and meaning of the inverse on the measured image. |
| dependency | [uniform marginal estimates](Yin_C_F0399_v1.md#proof) | Clipped norms and singular counts on both triangles. |
| dependency | [the proof with specified lists](Yin_C_F0700_v1.md#cap) | Conditional parameters and size allowances in the large-coordinate reduction. |
| dependency | [the copied-row count](Yin_C_F0428_v1.md#rows) | Independent copies with real linear row tests. |
| dependency | [the selection by covariances](Yin_C_F0700_v1.md#planes) | Nets for a small union of groups with the same covariance lower bounds. |
| dependency | [the projection of the old equations](Yin_C_F0700_v1.md#old) | Old projections and the trace comparison adapted in (9)–(10). |
| dependency | [the Gaussian comparison and lower tail test](Yin_C_F0700_v1.md#cross) | Realification and fixed-accuracy row coupling. |
| dependency | [the common inverse row argument](Yin_C_F0700_v1.md#inverse) | Order statistic and simultaneous inverse outside the small set. |

### Decision ordered-coefficients-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:32 |
| status | proved |
| reason | The independent review verifies the rank margin on cells of fixed rank, the cap using either triangle, the rank and trace costs of the old projection and the conditional Gaussian comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered array](#statement) | Both bounds under (1), separate injective stacks and the prescribed tests. |
| argument | [Proof](#argument) | Whole proof for upper and lower coefficients in increasing order of the sites. |
| support | [Largest inputs](#cap) | Each direction sees the input uniformly on the opposite half. |
| support | [Cell ranks](#planes) | Fixed grid and choice of cross columns. |
| support | [Projection](#old) | Truncation of old triangles, small edge intervals and passage to the noise. |
| support | [Cross rows](#cross) | Covariance, coupling and recovery. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for a pair of conjugate orientations. |
| support | [(L-off)](../tasks/Yin_T_F0013_v2.md#input-model) | Independent centered strict upper entries with unit raw second moment and the averaged tail condition. |
| dependency | [linear inverse outside \(\theta n\) sites](Yin_C_F0700_v1.md#statement) | Norm and meaning of the inverse on the measured image. |
| dependency | [uniform marginal estimates](Yin_C_F0399_v1.md#proof) | Clipped norms and singular counts on both triangles. |
| dependency | [the proof with specified lists](Yin_C_F0700_v1.md#cap) | Conditional parameters and size allowances in the large-coordinate reduction. |
| dependency | [the copied-row count](Yin_C_F0428_v1.md#rows) | Independent copies with real linear row tests. |
| dependency | [the selection by covariances](Yin_C_F0700_v1.md#planes) | Nets for a small union of groups with the same covariance lower bounds. |
| dependency | [the projection of the old equations](Yin_C_F0700_v1.md#old) | Old projections and the trace comparison adapted in (9)–(10). |
| dependency | [the Gaussian comparison and lower tail test](Yin_C_F0700_v1.md#cross) | Realification and fixed-accuracy row coupling. |
| dependency | [the common inverse row argument](Yin_C_F0700_v1.md#inverse) | Order statistic and simultaneous inverse outside the small set. |
| review | [Independent review](../audits/reviews/Yin_R_F0721_v1.md#finding) | Independent review of the rectangular estimate with ordered coefficients and a prescribed space of translations. |
