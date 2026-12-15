---
author: Yin
---

# A relation between two approximate kernels forces the same relation on the Wigner coefficients

<a id="statement"></a>
## A family of site matrices with finitely many parameters

Use the [independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) at size \(n\), with (L-off) and (D-trunc).
Let \(X_j\) be \(W_j\) without the diagonal.
Take \(q\)-square coefficients in a compact family of nonzero irreducible tuples as in [joint spread](Yin_C_F0404_v1.md#statement), and write
\[
                      M=I+\sum_{j=1}^g B_j\otimes W_j .
\]
Use site order.
The coefficients are deterministic but may vary with \(n\).
Let \(T_i(t)\) be deterministic complex \(q\)-square matrices, one per site, uniformly bounded and uniformly Lipschitz in a parameter \(t\) ranging over a fixed compact subset of a finite-dimensional Euclidean space.
These functions too may vary with \(n\).
Write \(\mathcal T=\operatorname{diag}_i(T_i)\), including the dependence on \(t\).
Define
\[
      \mathcal E(t)=\frac1n\sum_{i\ne l}\sum_j
           \mathbb E\| (X_j)_{il} B_j T_l(t)
                     -\overline{(X_j)_{il}}T_i(t) B_j^{\mathsf T}
                       \|_{\rm HS}^2 .                                  \tag{1}
\]
This is a deterministic function, evaluated at \(t\) even when \(t\) is chosen from the data.

Fix \(\kappa>0\).
There is \(c>0\) independent of the site cap below, and for each \(\epsilon>0\) there exist \(\delta,\gamma>0\), such that for **every fixed** \(L<\infty\) the following implication holds with probability tending to one, simultaneously in \(t,F,u,v\).
Assume \(|F|\le\delta n\), and for vectors \(u,v\) with blocks of length \(q\) let
\[
 \begin{split}
         \kappa I_q\preceq\sum_{l\notin F} u_l u_l^*&\preceq I_q,\qquad
         \kappa I_q\preceq\sum_{l\notin F} v_l v_l^*\preceq I_q,\\
              \max_{l\notin F}(\|u_l\|+\|v_l\|)&\le L/\sqrt n,\\
       \|Mu\|+\|M^{\mathsf T}v\|
                    +\|\pi_{F^c}(u-\mathcal T v)\|&\le\gamma .           \tag{2}
 \end{split}
\]
The restriction \(\pi\) keeps all channels.
There is no upper bound on the values on \(F\).
Then
\[
            n^{-1}\sum_i\|T_i(t)\|_{\rm HS}^2\ge c,\qquad
                              \mathcal E(t)\le\epsilon .                 \tag{3}
\]
The probability bound is uniform for each deterministic choice with the given compact sets and bounds.
The random site set need not be independent of the inputs.

<a id="input"></a>
## Input estimates in squared norm

Throughout, constants in norm estimates may depend on the fixed compact sets, the bounds on the functions, the dimensions and \(\kappa\).
All such constants are independent of \(L\) unless otherwise stated.
Both joint coefficient kernels are trivial by irreducibility and nonvanishing, so
\[
                \sum_j B_j^*B_j\succeq c_1 I_q,\qquad
                \sum_j B_j B_j^*\succeq c_1 I_q
\]
uniformly.

We use three estimates with probability tending to one.
First, for all colors
\[
              X_j=X_j^{\rm lo}+E_j,\qquad
          \|X_j^{\rm lo}\|\le3,\qquad \sum_j\|E_j\|_{\rm HS}^2=o(n).
                                                                        \tag{4}
\]
Take spectral truncation of the zero-diagonal matrices above absolute value three.
This follows from [weak singular convergence](Yin_C_F0397_v1.md#weak) with semicircular support in \([-2,2]\), and [the expected second-power tails](Yin_C_F0393_v1.md#mean) for these same inputs.
It also applies after transposition.
The number of sites with any normalized diagonal exceeding one in absolute value is \(o(n)\) in probability, and the sum of their complementary squared diagonals is \(o(n)\) by (D-trunc).
All small errors in such events can be taken deterministic and tending to zero by imposing sufficiently slowly decreasing bounds.

Second, set
\[
          Z=\sum_j B_j\otimes X_j,\qquad
          D(t)=Z\mathcal T(t)-\mathcal T(t) Z^{\mathsf T}.
\]
We have
\[
                 \sup_t\left|
                       n^{-1}\|D(t)\|_{\rm HS}^2-\mathcal E(t)\right|
                                                                =o(1). \tag{5}
\]
For each fixed \(t\) the expectation of the first term is (1) by independence and centering.
Contributions to the squared norm from distinct unordered pairs are independent.
For one pair its nonnegative contribution is bounded by \(C\sum_j|(X_j)_{il}|^2\).
Thus above any fixed cutoff the tail expectations sum to \(o(n)\) by (L-off), since this sum of a fixed number of squares is bounded by a constant times the largest square.
Truncating the contributions at one leaves total variance \(O(n)\).
This proves convergence in probability for each fixed \(t\).
Both functions are Lipschitz with constants bounded in probability, using (4) or the second moments and the uniform Lipschitz bound.
Finite meshes give (5).

Third, use the [clipped row bounds](Yin_C_F0399_v1.md#proof) at arbitrarily small fixed row fractions.
In either component of \(\mathcal M=M\oplus M^{\mathsf T}\), for any vector on one side of a disjoint cross block, the norm of the image on the other side is at most a fixed multiple of the vector norm after discarding the indicated fraction of \(n\) rows.
Apply the scalar estimate on components also after conjugation and sum over finitely many colors and channels.
The estimate holds on the same events for all vectors extended by zero, even those selected from the data.

<a id="covariance"></a>
## The covariance seen at an old row

Use a small number \(a>0\) to measure the accuracy of a projected covariance test.
The order of choices will be given below.
For a putative witness in (2), write \(x_l=(u_l,v_l)\) off \(F\) and \(x_l=0\) on \(F\).
For \(i\ne l\) define the \(2q\)-square positive matrix
\[
   C_{il}(x)=\sum_j\mathbb E
           \binom{w B_j u_l}{\bar w B_j^{\mathsf T} v_l}
           \binom{w B_j u_l}{\bar w B_j^{\mathsf T} v_l}^{\!*},
                 \qquad w=\sqrt n (X_j)_{il},                           \tag{6}
\]
using zero for a removed column and treating the vectors as deterministic arguments in this formula.
At \(i=l\) define the same function using an auxiliary centered unit-variance scalar in each term, never used as data.
Put \(C_i=\sum_l C_{il}(x)\).
Each diagonal block of \(C_i\) is bounded above and below by fixed positive multiples of the identity by (2) and the two kernel margins.
Write
\[
          0\preceq C_i\preceq C I,\qquad
          C_i=\begin{pmatrix}U_i&D_i\\D_i^*&V_i\end{pmatrix},
                \qquad H_i=D_i V_i^{-1},\qquad
                G_i=\binom{H_i}{I_q}.
\]
The \(H_i\) have uniformly bounded norm.
The Schur identity gives \(C_i\succeq G_i V_i G_i^*\succeq c_2 G_iG_i^*\).
Thus every row has at least \(q\) directions of uniformly positive covariance, lying on the graph of a possibly different \(H_i\).

Take a small fixed fraction \(s>0\).
For any witness there exists \(J\subset F^c\) with \(|J|\le2sn\) such that
\[
          \sum_i\left\|\sum_{l\in J} C_{il}(x)-s C_i\right\|_{\rm HS}
                                                              =o(n).   \tag{7}
\]
Indeed sample sites of \(F^c\) independently with probability \(s\).
At each \(i\) the expected squared discrepancy is bounded by \(C\sum_l\|x_l\|^4\le C_q' L^2/n\).
Markov and the size bound give (7), with error uniform over witnesses at fixed \(s,L\).
Let \(I=J^c\).
This selection is used only in the deterministic implication, with a later union over possible \(J\).

<a id="projection"></a>
## A projected covariance must be small

For each candidate \(J,F\) take nets in \(t\) and in the ball of cross vectors \(x|_J\) of norm at most \(\sqrt{2q}\) with the site cap in (2).
Take mesh \(\eta\) with centers \(t',z\) in the indicated sets.
The total size is at most \((C/\eta)^{C(1+|J|)}\) by packing.
Freeze the principal inputs on \(I\).
On the \(2q\)-channel output over \(I\) let \(P\) be projection perpendicular to the following subspaces.

* The image of the direct sum of the graphs \(\binom{T_i(t')}{I_q}\), \(i\in I\), under \(\mathcal M_{I,I}\).
* The entire image under this matrix of all columns on \(F\).
* High left singular spaces of the zero-diagonal inputs on \(I\) and of their transposes, above three, with all channels, and the coordinates with any diagonal above one in modulus.
* All channels on a further set of at most \(3\tau n\) erased sites in \(I\).

The exceptional sites \(F\) are contained in \(I\).
The number of full zero-diagonal input singular values above three is \(o(n)\) in probability by weak convergence, hence the same holds uniformly on compressions by singular interlacing.
The rank and norm bounds on the common input events are therefore
\[
            \operatorname{rank}P\ge q|I|-C(\delta+\tau)n-o(n),
                  \qquad \|P\mathcal M_{I,I}\|\le C.                    \tag{8}
\]
For centers within \(\eta\) of the witness, the old term has norm after projection at most \(C(\gamma+\eta)\).
Indeed ignore the unrestricted columns on \(F\), use the graph with parameter \(t'\) on \(I\setminus F\), and apply (2) and the Lipschitz bound with \(\|v|_{F^c}\|\le\sqrt q\).

We claim that with probability tending to one for any witness there are choices as above, with (7), (8) and centers within the indicated errors, such that
\[
             \operatorname{Tr}\big(P\,\operatorname{diag}_{i\in I}(C_i)\big)
                                                         \le a n.        \tag{9}
\]
The test uses the distribution of the true cross entries between \(I,J\), without conditioning on a choice from the witness.

Indeed the centered vectors \(\sqrt n(\mathcal M_{I,J} z)_i\) are independent of the principal data and independent across \(i\).
Their complex covariances are \(C'_i=\sum_{l\in J}C_{il}(z)\) by (6).
For centers within \(\eta\) of a witness with (7),
\[
           \sum_{i\in I}\|C'_i-s C_i\|_{\rm HS}\le o(n)+C\eta n,
                    \qquad \max_{i\in I}\|C'_i\|\le C' s                \tag{10}
\]
if \(\eta\le s\).
The first estimate follows by Cauchy--Schwarz for the difference of the quadratic functions, since the entry second moments in (6) equal one.
For the second, the trace of \(\sum_{l\in J} C_{il}(x)\) is independent of \(i\), bounded below by \(c_1\|x|_J\|^2\), and \(O(s)\) by (7).
Use the norm error of the center and the coefficient bounds.
If (9) fails and \(\eta\) is sufficiently small compared to \(as\), then
\[
             \operatorname{Tr}(P\,\operatorname{diag}_{i\in I}(C'_i))
                                                    \ge asn/2 .         \tag{11}
\]
For the probability bound test (11) and the second bound of (10), which use only the centers and old data.

Apply the [real Gaussian comparison](Yin_C_F0399_v1.md#cross).
Take independent real Gaussians \(g_i\) with the full real covariances of these scaled row vectors in real dimension \(4q\).
The projection acts by realification.
By (11), the sum of the eigenvalues of the covariance of \(P g\) is at least \(asn/2\), since this sum is \(\mathbb E\|P g\|^2\).
The largest eigenvalue is at most \(C's\), because every real scalar projection is a real part of a complex one of equal coefficient norm.
Thus at least \(c_a n\) eigenvalues are at least \(c_a s\), for a fixed \(c_a>0\) independent of \(s,L,\delta,\tau\).
The Gaussian square lower tail gives constants \(d_a,e_a>0\) with the same independence such that
\[
                         \mathbb P\{\|P g\|\le d_a\sqrt{sn}\}
                                                          \le e^{-e_a n}.
\]
For example apply the exponential Markov bound to the negative sum of the corresponding independent standard real Gaussian squares.

As in the cited comparison, on all but \(o(n)\) deterministic rows (L-off) supplies a uniform vanishing tail at a slowly vanishing cutoff.
Each summand in a scaled cross row is bounded by \(C L|(X_j)_{il}|\).
Thus at any fixed accuracy the row admits a coupling to \(g_i\) with arbitrarily small error probability at sufficiently large sizes.
This works with the two correlated entries \(w,\bar w\) of (6), by real projections of the full joint row, including directions with limiting variance zero.
Couple independently for the rows at each fixed center and fixed \(J\).
Require error at most \(d_a\sqrt s/4\) per good row.
The probability of more than \(\tau n\) failed or excluded rows can be made at most \(e^{-n}\) by choosing the individual failure probability small enough.
A further set of at most \(\tau n\) rows suffices for the clipped image of the net error, of remaining norm at most \(C_\tau\eta\) in the original normalization.
Allow rounding within the \(3\tau n\) budget.
For the resulting choice of erased rows the small residual (2) and the old term estimate give
\[
                    \|P g\|/\sqrt n\le
               \gamma+C(\gamma+\eta)+C_\tau\eta+d_a\sqrt s/4 .
\]
This contradicts the Gaussian lower bound whenever (11) holds and the mesh and residual errors are sufficiently small.
The comparison does not condition on any successful erasure.
For each fixed \(J,z\) one can use the coupling to bound the event involving the actual cross sum, taking a union over all erased sets for the Gaussian estimate.
The common input failures used for the deterministic implications are discarded only once.

Here is the order for (9).
Take \(\delta,\tau\) small enough that the costs of \(F\) and erased sets in log cardinality total less than \(\min(e_a,1)n/4\), using the binomial bound.
Take \(s>0\) sufficiently small, setting \(\eta,\gamma\) equal to a sufficiently small fixed multiple of \(s\) depending on \(a,\tau\).
This gives the required error bounds, and the remaining costs of \(J\) and nets are \(O_{a,\tau}(s\log(1/s)n)+O_{a,\tau,s}(1)\).
Take this below another quarter of the same exponent.
No part of the choice depends on the cap \(L\).
This proves (9).
In particular one may take \(\delta,\tau,s,\eta\) all at most \(a\).

<a id="identify"></a>
## Identifying the graph using the diagonal of the pencil

Let \(\Pi_i\) be orthogonal projection onto the complement of the range of \(G_i\), and set \(\Pi=\operatorname{diag}_{i\in I}\Pi_i\).
By (9), \(C_i\succeq c_2 G_iG_i^*\) and \(G_i^*G_i\succeq I_q\),
\[
      \operatorname{Tr}(P(1-\Pi))\le C a n,\qquad
          \|P-\Pi\|_{\rm HS}^2
          =q|I|-\operatorname{rank}P+2\operatorname{Tr}(P(1-\Pi))
                                                         \le C a n+o(n).  \tag{12}
\]
It follows by Hilbert--Schmidt Cauchy--Schwarz and the upper bound on \(C_i\) that
\[
                  \sum_{i\in I}\operatorname{Tr}(\Pi_i C_i)
                                      \le C\sqrt a\,n+o(n).
\]
For every \(x,y\) the norm of \(x-H_i y\) is at most \(C\|\Pi_i(x,y)\|\), by subtracting the projection onto the graph and using boundedness of \(H_i\).
Since the top marginals \(U_i\) are bounded below and \(V_i\) bounded above, this implies
\[
                   \sum_{i\in I}\|H_i\|_{\rm HS}^2\ge c_3 n               \tag{13}
\]
for sufficiently small \(a\).
For instance, on vectors with second moment \(C_i\) take expectations in
\(\|x\|^2\le 2\|H_i y\|^2+2C^2\|\Pi_i(x,y)\|^2\) and sum.

Call a site regular if all its input diagonals are at most one in modulus.
Use the block diagonal matrix \(\mathcal G'\) on \(I\) with blocks \(\binom{T_l(t')}{I_q}\), keeping only its columns at regular sites.
Then \(P\mathcal M_{I,I}\mathcal G'=0\) by the definition of \(P\).
By (4) the product \(\mathcal M_{I,I}\mathcal G'\) is a bounded operator plus an error of Hilbert--Schmidt norm \(o(\sqrt n)\), because we have retained only regular columns and the graph factors are uniformly bounded.
Consequently (12) yields
\[
                    \|\Pi\mathcal M_{I,I}\mathcal G'\|_{\rm HS}
                                            \le C\sqrt{an}+o(\sqrt n). \tag{14}
\]
Apply \((x,y)\mapsto x-H_i y\) on each block row, which kills the complementary projection to \(\Pi_i\).
The diagonal entries of the two pencils are identities up to diagonal terms of total squared norm \(o(n)\) on regular sites.
Reading the diagonal blocks of (14) and using the Lipschitz bound for the net error thus gives
\[
                     \sum_{i\in I}\|T_i(t)-H_i\|_{\rm HS}^2
                                                   \le C a n+o(n) .      \tag{15}
\]
Here the \(o(n)\) irregular sites cost \(o(n)\) by boundedness of both families.
Together with (13) this proves the first inequality in (3) with some fixed \(c>0\).

Now read the off-diagonal blocks in (14).
Writing \(\mathcal H=\operatorname{diag}_{i\in I}H_i\), and restricting to regular columns, we obtain
\[
              \|Z_{I,I}\mathcal T_I(t')-\mathcal H(Z_{I,I})^{\mathsf T}
                      \|_{\rm HS}\le C\sqrt{an}+o(\sqrt n).
\]
Replace the two graph factors by \(\mathcal T_I(t)\).
For the error on the left of \((Z_{I,I})^{\mathsf T}\) use (15) on the bounded part of (4) and operator norm boundedness of the error factor on the small Hilbert--Schmidt part.
For the other term use \(\eta\le a\).
The resulting bound holds also after restoring the omitted rows and columns of \(D(t)\).
Indeed at most \(2sn+o(n)\) sites were omitted on either side, and restriction of the bounded part to \(k'\) sites costs \(O(\sqrt{k'})\) in Hilbert--Schmidt norm.
We have proved
\[
                    n^{-1}\|D(t)\|_{\rm HS}^2\le C a+o(1) .
\]
By (5), taking \(a\) sufficiently small in terms of the requested tolerance gives the second inequality in (3).
The constants applied in (12)–(15) to the projected trace and rank losses are independent of \(a\).
All input estimates were uniform over the indicated finite sets or compact parameter tests.
The existence tests are measurable, for instance by compact exhaustion of the unrestricted coordinates and continuity of the hypotheses and conclusion at each fixed size.

## Current assessment

[Selected decision](#decision-graph-reviewed)

## Assessment history

### Decision graph-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:31 |
| status | open |
| reason | A small projected covariance forces its graphs to approximate the images of the old columns. The diagonal blocks identify those graphs with the original site relations, and the off-diagonal blocks test the coefficient identities. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site relations](#statement) | Uniform probability implication for bounded Lipschitz families, with exceptional sites and unrestricted pseudovariances. |
| argument | [Input estimates](#input) | Whole proof from second-power truncation and uniform concentration through the expected identity. |
| support | [Row covariances](#covariance) | Graph lower bounds from the two marginal masses and sampling a common small set. |
| support | [Projection](#projection) | Unrestricted exceptional columns, nets, coupling, union bounds and parameter order. |
| support | [Identification](#identify) | From projection distance to coefficient comparison via the monic drift. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry dependence, moments, (L-off) and (D-trunc). |
| dependency | [Compact family](Yin_C_F0404_v1.md#statement) | Nontrivial irreducible noise hypotheses. |
| dependency | [Zero-diagonal convergence](Yin_C_F0397_v1.md#weak) | High singular counts for the inputs. |
| dependency | [Second powers](Yin_C_F0393_v1.md#mean) | Expected tails for the zero-diagonal inputs. |
| dependency | [Clipped rows](Yin_C_F0399_v1.md#proof) | Simultaneous row bounds for true cross images. |
| dependency | [Gaussian coupling](Yin_C_F0399_v1.md#cross) | Fixed-dimensional Lindeberg comparison, including singular limiting real covariance. |

### Decision graph-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:38 |
| status | proved |
| reason | The covariance comparison leaves almost the entire complementary graph after projection. Reading the diagonal and off-diagonal blocks then proves both conclusions, with the site cap fixed last. Independent inspection verifies this order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site relations](#statement) | Uniform probability implication for bounded Lipschitz families, with exceptional sites and unrestricted pseudovariances. |
| argument | [Input estimates](#input) | Whole proof from second-power truncation and uniform concentration through the expected identity. |
| support | [Row covariances](#covariance) | Graph lower bounds from the two marginal masses and sampling a common small set. |
| support | [Projection](#projection) | Unrestricted exceptional columns, nets, coupling, union bounds and parameter order. |
| support | [Identification](#identify) | From projection distance to coefficient comparison via the monic drift. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry dependence, moments, (L-off) and (D-trunc). |
| dependency | [Compact family](Yin_C_F0404_v1.md#statement) | Nontrivial irreducible noise hypotheses. |
| dependency | [Zero-diagonal convergence](Yin_C_F0397_v1.md#weak) | High singular counts for the inputs. |
| dependency | [Second powers](Yin_C_F0393_v1.md#mean) | Expected tails for the zero-diagonal inputs. |
| dependency | [Clipped rows](Yin_C_F0399_v1.md#proof) | Simultaneous row bounds for true cross images. |
| dependency | [Gaussian coupling](Yin_C_F0399_v1.md#cross) | Fixed-dimensional Lindeberg comparison, including singular limiting real covariance. |
| review | [Independent review](../audits/reviews/Yin_R_F0412_v1.md#finding) | Entire estimate, including uniformity in the fitted parameters, net and erasure costs and both norm comparisons. |
