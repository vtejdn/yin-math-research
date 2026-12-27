---
author: Yin
---

# A rectangular estimate with several classes of diagonal entries

## Scope

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider recovery from an observation on one class of ordinary sites.
The intended application has the same array of scalar noise variables on every class and different drift matrices.

The point is to allow arbitrary maps between the channels of two classes, including maps which vanish for most pairs of classes.
We extend the [two-class rectangular estimate](Yin_C_F0494_v1.md#statement) and the [first inverse with omitted columns](Yin_C_F0680_v1.md#first).
The weighted dimension inequality is an input to this argument.

<a id="statement"></a>
## Linear recovery outside a small set

Fix \(k\) classes of sites and \(g\) independent Hermitian matrices \(W_j\) in the [triangular array model](../tasks/Yin_T_F0013_v2.md#input-model).
Assume centered strict upper entries with second absolute moment \(1/n\), (L-off) and (D-trunc).
Write \(X_j\) for \(W_j\) with its diagonal set to zero.
Use finite-dimensional complex Hilbert spaces \(V_t,H_t,L_t\) for \(1\le t\le k\), with Euclidean direct sum norms on arrays.
Consider a compact family of tuples of linear maps and weights
\[
  D_t:V_t\longrightarrow H_t,\qquad
  T_t:V_t\longrightarrow L_t,\qquad
  B_{sjt}:V_t\longrightarrow H_s,\qquad
  v_s>0,\quad\sum_s v_s=1 .
\]
Here \(1\le j\le g\), and \(s,t\) run over the classes.
For each \(t\), assume \(T_t\) and all the \(B_{sjt}\) together are injective on \(V_t\).
Individual observations \(T_t\) may vanish.
Assume that for all \(E_t\subseteq\ker T_t\) not all zero,
\[
 \sum_s v_s\left(\dim\left(D_s E_s+\sum_{j,t}B_{sjt}E_t\right)
                    -\dim E_s\right)\ \ge\ \mu>0                     \tag{1}
\]
with a common \(\mu\).
In fact strict positivity suffices on this compact family.
Otherwise take a sequence of positive gains tending to zero, passing to limits of tuples and planes at fixed dimensions.
The limiting planes still satisfy the observation constraints and each image dimension can only drop at the limit, contradicting strict positivity.
Condition (1) also implies the stated injectivity by testing a line in a putative joint kernel at just one input class.

Allow auxiliary data jointly independent of \((X_j)_j\), including the diagonals.
For each labelled partition
\[
       [n]=P\sqcup O_1\sqcup\cdots\sqcup O_k,\qquad
       O=[n]\setminus P,\quad s(i)=s\ \text{on } O_s ,
\]
prescribe a bounded finite number of tests given the auxiliary data.
Each uses one tuple from the compact family.
It also uses a linear subspace \(\mathcal E\subseteq\bigoplus_s H_s^{O_s}\), which can additionally depend on the entries of all \(X_j\) incident to \(P\).
Take measurable specifications.
For \(x_i\in V_{s(i)}\) and \(f\in\mathcal E\), let
\[
 \mathcal A(x,f)=
 \left(
 \left(D_{s(i)}x_i+\sum_{j=1}^g\sum_{l\in O}W_{j,il}B_{s(i)j s(l)}x_l+f_i\right)_{i\in O},
 \left(T_{s(i)}x_i\right)_{i\in O}
 \right).                                                           \tag{2}
\]
The same scalar \(W_{j,il}\) acts on all channels of the indicated map.

For every fixed \(0<\theta<1\) there are \(\alpha,c,c'>0\) such that, except with probability \(O(e^{-c'n})\), the following holds simultaneously for all prescribed tests and partitions satisfying
\[
  |P|\le\alpha n,\qquad \dim\mathcal E\le\alpha n,\qquad
  \max_s\left|v_s-|O_s|/|O|\right|\le\alpha .                         \tag{3}
\]
For every \(x,f\) we have
\[
  \#\{i\in O:\|x_i\|\ge1\}\ge\theta n
      \quad\Longrightarrow\quad \|\mathcal A(x,f)\|\ge c\sqrt n .      \tag{4}
\]
For each test there are \(R_0\subseteq O\) with \(|R_0|\le\theta n\) and a linear map \(L\) of norm at most \(n^2\) such that
\[
             x|_{O\setminus R_0}=L\mathcal A(x,f)
           \quad\left(x\in\bigoplus_s V_s^{O_s},\ f\in\mathcal E\right).   \tag{5}
\]
No bound on \(f\) or on \(x|_{R_0}\) is required.
The partition and the test from its list can be selected using the sample.
The constants are uniform on the compact family, with a separate inverse for each tested map.
The assertion makes no simultaneous test over unlisted choices of maps after seeing the entries.

In particular any sublinear number of sites may be omitted, with no restriction on how they are selected.
For the [omitted spans in (1) of the all-site estimate](Yin_C_F0680_v1.md#statement) take \(P\) to include the original omissions, the endpoint set and any further deleted sites, including the sparse forces.
Given the auxiliary space \(\mathcal L\subseteq\mathbb C^n\) and the fixed finite list of diagonal multipliers \(D_h^{\rm aux}\) there, take
\[
 \mathcal E=\bigoplus_s\left(
  \pi_{O_s}\left(\mathcal L+\sum_{j,h}D_h^{\rm aux}
             (X_j\mathbb C^P+\bar X_j\mathbb C^P)\right)\otimes H_s\right).
                                                                        \tag{6}
\]
Here \(\mathbb C^P\) denotes the coordinate subspace and \(\pi_{O_s}\) restricts to \(O_s\).
Separate coefficients are allowed for different output classes.
The endpoint coordinate space restricts to zero, and (6) has dimension \(O(\dim\mathcal L+|P|)\).
It contains the output terms from the deleted input sites for arbitrary maps \(B_{sjt}\) when the list includes the identity, by expanding each deleted column in output coordinates on each class.
Weights computed before \(o(n)\) deletions differ from the retained proportions by \(o(1)\).
Thus (3) applies eventually whenever these sizes are sublinear, and the conclusion holds almost surely eventually under arbitrary coupling across sizes by summability.
The result also holds on deterministic subsequences and for a fixed finite list of tests using \(W_j\) or \(\pm\bar W_j\) with fixed signs.
Each such array satisfies the same hypotheses, the pairs of omitted spans in (6) are unchanged, and the failures can be summed without any independence between tests.

<a id="argument"></a>
<a id="margin"></a>
## A uniform rank margin for small observations

Write \(d=\sum_t\dim V_t\) and assume \(d>0\), since for \(d=0\) the assertion holds with \(L=0\).
If every \(H_s\) is zero, all observations are injective with uniformly bounded left inverses by compactness, so both conclusions follow directly for all large \(n\).
For arbitrary subspaces \(E_t\subseteq V_t\), write \(\Pi_t\) for their orthogonal projections and \(r_t=\dim E_t\).
Define on \(H_s\)
\[
 \Phi_s=\sum_{j,t}B_{sjt}\Pi_t B_{sjt}^*,\qquad
 C_s=D_s\Pi_s D_s^*+\Phi_s .
\]
There are positive constants \(\omega,\lambda,\zeta\) such that for any nonzero collection of planes with \(\max_t\|T_t\Pi_t\|\le\omega\), the counts \(d_s\) of eigenvalues of \(C_s\) at least \(\lambda\) satisfy
\[
             \sum_s v_s(d_s-r_s)\ge 6\zeta .
\]
Indeed take \(6\zeta<\mu\).
If this fails for \(\omega,\lambda\) tending to zero, pass to limits of the tuples and projections with fixed plane dimensions.
The limiting planes lie in the kernels of the limiting observations.
The rank of each limiting \(C_s\) equals the corresponding image dimension in (1), since its range is the sum of the indicated ranges.
Every positive limiting eigenvalue is eventually counted, contradicting (1).
This argument allows changes in the dimensions of \(\ker T_t\).
For \(\alpha\) sufficiently small, (3) therefore gives
\[
              \sum_s |O_s|(d_s-r_s)\ge 4\zeta n                         \tag{7}
\]
since all dimensions are fixed or bounded.
Also choose \(0<\beta<1/4\) so that \(|O_s|\ge 4\beta n\) for every \(s\) by compactness and (3).

Use items 1 and 3 of the [uniform input estimates](Yin_C_F0399_v1.md#proof) on the zero-diagonal model.
At each fixed \(\tau>0\), outside exponentially small failure, for every scalar vector \(y\) each \(X_j y\) has entries bounded by \(C_\tau\|y\|/\sqrt n\) outside \(\tau n\) sites.
For arbitrary partitions and channel vectors supported on any subset of \(O\), the same estimate holds for the sum in (2) with \(X_j\) in place of \(W_j\).
Apply it to each input coordinate restricted to each input class, decreasing the exceptional fraction for the fixed number of terms, and use the bounded coefficient norms.
For any fixed \(\nu>0\) each \(X_j\) and every principal restriction have at most \(\nu n\) singular values above 3, with exponentially small failure.
At any fixed positive cutoff, the number of sites exceeding it in any diagonal entry is below any prescribed positive fraction of \(n\) with exponentially small failure, by (D-trunc) and the exponential Markov bound on independent indicators of total mean \(o(n)\).

In the two rectangle arguments below we fix a partition and a test and condition on the auxiliary data and all unordered pairs meeting \(P\).
This determines the whole space \(\mathcal E\), including both orientations in (6), and leaves the original product law on the strict upper edges within \(O\).
We use the common input estimates only for implications from a putative witness and count their failures once.
We never condition the rectangles on these estimates or on the sample having selected a particular partition.

<a id="cap"></a>
## Bounding the largest remaining input

In the [reduction to bounded coordinates](Yin_C_F0494_v1.md#cap), one must now choose an output class on which many large inputs are visible.
Fix \(A_0=20+2\log(k+1)\) to pay for all choices of sets.
We first prove (4) for a prescribed fraction \(\theta\).
Take \(0<\delta<\min(\theta/2,\beta)\) sufficiently small.
The requirements below on \(\delta,\alpha\) are independent of any bound on the largest input.

Suppose at least \(\theta n\) sites have norm at least one and \(\|\mathcal A(x,f)\|\le c\sqrt n\).
Let \(F\) comprise the \(\lfloor\delta n\rfloor\) largest input sites in \(O\), and \(a=\min_{l\in F}\|x_l\|\ge1\).
By compactness and joint injectivity, for all \(t\) and \(u\in V_t\)
\[
 \max\left(\|T_tu\|,\max_{s,j}\|B_{sjt}u\|\right)\ge b_0\|u\|
\]
with a fixed \(b_0>0\).
At most \(c^2 n/(b_0a)^2\) sites have observation norm at least \(b_0 a\).
Thus for sufficiently small \(c\), at least \(\delta n/2\) sites in \(F\) have a noise image of norm at least \(b_0 a\).
For a single output class \(s\) we have
\[
       \#\{l\in F:\max_j\|B_{sj s(l)}x_l\|\ge b_0a\}
                                     \ge \delta n/(2k) .              \tag{8}
\]
In particular \(q=\dim H_s>0\).
Take \(J\subseteq O_s\setminus F\) with \(m=\lfloor\beta n\rfloor\) sites.

We use the [independent rectangle estimate](Yin_C_F0428_v1.md#rows) with translations as in the [omitted-column argument](Yin_C_F0680_v1.md#first).
For fixed sets and output class, test on \(J\) the expressions
\[
           \sum_{j=1}^g\sum_{l\in F}W_{j,il} u_{j,l}+z_i,\qquad
           u_{j,l}=B_{sj s(l)}p_l,\quad z\in\pi_J\mathcal E ,
\]
where \(p_l\in V_{s(l)}\).
The complex dimension of the joint parameter space is at most \((\delta d+\alpha)n\).
There is a \(\gamma>0\) depending only on \(A_0,\beta,g\) and the finite output sizes such that, if \(\delta d+\alpha\le\gamma\), the following failure has conditional probability at most \(e^{-A_0 n}\) for all large \(n\).
Some parameters have at least \(\delta n/(2k)\) columns with \(\max_j\|u_{j,l}\|\ge b_0/\sqrt n\), while at least \(m/2\) rows give norm at most \(b_1/\sqrt n\), for sufficiently small fixed \(b_1>0\).

Here are details of the dimension and translation dependence.
For any fixed parameters with the column threshold halved, a single color and scalar output component have at least \(\delta n/(2kgq)\) coefficients of modulus at least \(b_0/(2\sqrt{qn})\).
Condition on the other colors in each row.
By the [scalar concentration bound (6)](Yin_C_F0398_v1.md#proof) the probability of passing all real and imaginary component tests at threshold \(2b_1/\sqrt n\) is as small as desired on every row outside a deterministic \(o(n)\) exceptional set, by choosing \(b_1\) small and then \(n\) large.
The estimate is uniform in the center, including \(z_i\).

Take \(M_0\) independent copies of each good row including the original, with the same linear function \(z_i\) in all copies.
In case of failure choose the first witness from a countable dense parameter set with the relaxed column count and relaxed component tests on at least \(m/3\) good original rows.
Such an approximation exists by continuity.
With single-row probability below \(1/(2M_0)\), Markov's inequality gives conditional probability at least \(1/2\) of at most \(m\) further successes.
Given the sampled rows, a pattern with at most \(2m\) successes has probability at most
\[
             \binom{2m}{\lceil m/3\rceil}M_0^{-\lceil m/3\rceil}
\]
of placing at least \(m/3\) successes in the original positions under independent permutations within rows.
A chosen collection of successes must use distinct rows, each selected with probability \(1/M_0\).
The component forms are homogeneous in the joint parameters, so a small contraction removes boundary equalities without changing the pattern of passes and failures.
By the hyperplane count in the rectangle estimate there are at most \(\sum_{a'\le2\gamma n}\binom{4qM_0n}{a'}\) patterns, without imposing the column count.
First take \(M_0\) large for exponent \(A_0+2\) in the permutation bound, then \(\gamma\) small for at most \(e^n\) patterns.
Only after fixing \(\delta,\alpha\) within this dimension bound do we need \(b_1\).
Permutation invariance and the factor two prove the conditional assertion.
All these choices work for the finitely many positive \(q\).

Apply this assertion to \(p_l=x_l/(a\sqrt n)\), \(z_i=f_i/(a\sqrt n)\).
By (8), more than half the rows in \(J\) satisfy
\[
          \left\|\sum_{j=1}^g\sum_{l\in F} W_{j,il}B_{sj s(l)}x_l+f_i\right\|
                                  > b_1 a .
\]
Outside at most \(\beta n/8\) rows the contribution from \(O\setminus F\), including the drift, has norm at most \(C_\beta\|x|_{O\setminus F}\|/\sqrt n\).
Indeed apply the common row bound to the zero-diagonal part, discard sites with diagonal modulus above one and use the squared norm estimate for the remaining diagonal and drift, dividing the exception allowance among these steps.
Outside another \(\beta n/8\) rows the first residual in (2) has norm at most \(C_\beta c\).
A row satisfying all three bounds gives
\[
                 \|x|_{O\setminus F}\|\ge b\sqrt n\, a
\]
for fixed \(b>0\) and sufficiently small \(c\), since \(a\ge1\).
The conditional rectangle failures can be summed over at most \((k+1)^n 2^{2n}\) choices of partition, \(F,J\), times a fixed factor for the class and list.

Divide both \(x\) and \(f\) by \(\|x|_{O\setminus F}\|\).
To conclude (4) it suffices to exclude, for any fixed \(M<\infty\), simultaneous solutions of
\[
  \|x|_{O\setminus F}\|=1,\qquad
  \max_{i\in O\setminus F}\|x_i\|\le M/\sqrt n,\qquad
  \|\mathcal A(x,f)\|\le a_*                                      \tag{9}
\]
for some \(F\subseteq O\) of size at most \(\delta n\), with \(a_*>0\) sufficiently small.
Indeed take \(M=1/b\) and \(c<b a_*\).
There is no bound on \(x|_F\).

<a id="planes"></a>
## Covariances on the different input classes

We adapt the [choice of planes and old projection](Yin_C_F0494_v1.md#ranks) by keeping separate covariances throughout.
For a putative witness to (9), form the covariance on \(\bigoplus_t V_t\)
\[
              Q=\bigoplus_t Q_t,\qquad
              Q_t=\sum_{l\in O_t\setminus F}x_lx_l^* .
\]
It has trace one.
Use an integer \(h\) to be chosen large and thresholds \(\eta_1=1/(2d)\), \(\eta_{a+1}=\eta_a/h^2\) through \(d+1\).
For decreasing eigenvalues with an appended zero, take the first index \(r\ge1\) for which the next eigenvalue is below \(\eta_{r+1}\).
The top eigenvalue is at least \(1/d\), so the first \(r\) eigenvalues are at least \(\eta_r\).
Their spectral projection is \(\bigoplus_t\Pi_t\) for some planes \(E_t\), since \(Q\) is block diagonal and there is a gap.
The observation residual gives
\[
       \eta_r\sum_t\|T_t\Pi_t\|_{\rm HS}^2
       \le\sum_t\operatorname{Tr}(T_t Q_t T_t^*)\le a_*^2 .           \tag{10}
\]
Using the actual inputs in \(Q\) thus suffices, without projecting first to exact observation kernels.

Split \(O\setminus F\) into \(h\) groups of size at most \(\lceil n/h\rceil\).
Some union \(U\) of at most \(d^2+1\) groups has covariance at least \(Q/h\) in positive semidefinite order.
Indeed the average of their covariances is \(Q/h\).
A convex representation of this average of minimal support uses affinely independent terms, since otherwise a dependence allows a weight to be reduced to zero.
This bounds the support by \(d^2+1\) in the real space of Hermitian matrices, and the unweighted sum dominates the convex combination.

Put \(\sigma=\eta_r/h\), \(\epsilon=c_1\sigma\) for small \(c_1>0\).
Use \(\epsilon\)-nets of planes of the respective dimensions in projection norm, and of the unit ball of vectors on \(U\) with site norms at most \(M/\sqrt n\), in Euclidean distance.
Take centers within the indicated sets.
By packing in the ambient real vector spaces the joint size is at most \((C/\epsilon)^{C(1+|U|)}\).
Write \(\Pi'_t\) for the approximating projections, \(E'_t\) for their ranges, and \(w\) for the approximation to \(x|_U\).
We need only centers satisfying
\[
   \max_t\|T_t\Pi'_t\|\le\omega,\qquad
   \sum_{l\in U\cap O_t} w_l w_l^*
       \succeq \sigma\Pi'_t-3\epsilon I_{V_t}\quad(1\le t\le k).       \tag{11}
\]
The first bound follows from (10) once \(C\epsilon\le\omega/2\) and \(a_*/\sqrt{\eta_r}\le\omega/2\).
For the second, the covariance on each input class in \(U\) dominates \(\sigma\Pi_t\).
Replacing the input by \(w\) changes that covariance by at most \(2\epsilon\) in operator norm by Cauchy–Schwarz, and changing the projection costs at most \(\sigma\epsilon\).

<a id="old"></a>
## Projecting the old equations and estimating the drift

For fixed choices of sets and centers satisfying (11), let \(I=O\setminus U\), \(I_t=I\cap O_t\).
Freeze the old principal blocks \(X_j^I=(X_j)_{I,I}\) in addition to the data already fixed.
The old output space is \(\mathcal H_I=\bigoplus_s H_s^{I_s}\).
For each \(t\), let \(J_t:\mathbb C^{I_t}\longrightarrow\mathbb C^I\) be the coordinate inclusion, and let \(D_t^I:V_t^{I_t}\longrightarrow\mathcal H_I\) apply \(D_t\) on \(I_t\) with zero extension.
For each input class define a map on all old row indices by
\[
   N_{jt}:V_t^I\longrightarrow\mathcal H_I,\qquad
       (N_{jt}y)_i=B_{s(i)jt}y_i .
\]
Thus the old operator \(A\) with the random diagonals removed has column block on \(V_t^{I_t}\)
\[
                     A_t=D_t^I+\sum_j N_{jt}
                           (X_j^I J_t\otimes I_{V_t}) .
\]
This factors the multiplication by the scalar matrix before the choice of output channels.

Let \(S_j\) be the left singular space of \(X_j^I\) above 3 and let \(X_j^{\rm low}\) retain only singular values at most 3 in that block.
For each \(R\subseteq I\) of size at most \(4\tau n\), let \(\mathcal P_R\) be the orthogonal projection in \(\mathcal H_I\) onto the orthogonal complement of the sum of the following spaces.

* The image under \(A\) of \(\bigoplus_t (E'_t)^{I_t}\).
* The image under \(A\) of all input coordinates on \(F\).
* All output coordinates on \(F\cup R\) and the restriction \(\pi_I\mathcal E\).
* The spaces \(N_{jt}(S_j\otimes V_t)\) for every \(j,t\).

All these subspaces are determined by the frozen data for fixed sets and centers.
In particular no entry between \(I\) and \(U\) is used.
The last spaces allow replacement of \(X_j^I\) by \(X_j^{\rm low}\) after projection, so \(\|\mathcal P_R A\|\le C\) uniformly.

Write \(q_*=\max_s\dim H_s\).
On the old singular count event \(\dim S_j\le\nu n\), the total cost of the last three items is at most
\[
             \big(d\delta+q_*(\delta+4\tau)+\alpha+gd\nu\big)n .
\]
Take \(\alpha,\delta,\tau,\nu>0\) small enough to make this at most \(\zeta n\), respecting the earlier restrictions, and \(h\) large enough for \(q_*|U|\le\zeta n\) for large \(n\).
In particular all requirements on \(\delta,\alpha\) can be met before choosing the threshold \(b_1\) and the resulting cap \(M\).
Use \(C'_s,\Phi'_s\) for the matrices defined from the approximating planes, and let \(C^I,\Phi^I\) be their respective direct sums over \(i\in I\) according to \(s(i)\).
By (7) for those planes,
\[
                   \operatorname{Tr}(\mathcal P_R C^I)
                                    \ge 2\zeta\lambda n .             \tag{12}
\]
Indeed the spectral projection at threshold \(\lambda\) on all \(O\) has rank at least \(\sum_t |O_t|r_t+4\zeta n\).
Dropping \(U\) costs at most \(\zeta n\), the first item costs at most \(\sum_t |O_t|r_t\), and the other items cost at most \(\zeta n\).
Each removed dimension decreases the trace of the spectral projection by at most one.

To retain a lower bound from the noise alone, apply the first and last annihilations to each input class.
They give
\[
 \mathcal P_R D_t^I(I_{I_t}\otimes\Pi'_t)
     =-\sum_j\mathcal P_R N_{jt}(I_I\otimes\Pi'_t)
                          (X_j^{\rm low}J_t\otimes I_{V_t}) .
\]
The rightmost factors have norm at most 3, and squaring the sum costs a factor of \(g\) by Cauchy–Schwarz.
Taking squared Hilbert–Schmidt norms and summing over \(t\) yields
\[
 \begin{split}
 \operatorname{Tr}\big(\mathcal P_R(C^I-\Phi^I)\big)
 &\le 9g\sum_{j,t}\|\mathcal P_R N_{jt}(I_I\otimes\Pi'_t)\|_{\rm HS}^2\\
 &=9g\operatorname{Tr}(\mathcal P_R\Phi^I).
 \end{split}
\]
For the last equality, \(N_{jt}(I_I\otimes\Pi'_t)N_{jt}^*\) is block diagonal with block \(B_{s(i)jt}\Pi'_t B_{s(i)jt}^*\) at site \(i\).
The corresponding identity for the drift follows by summing \(D_t^I(I_{I_t}\otimes\Pi'_t)(D_t^I)^*\).
Together with (12) we obtain
\[
           \operatorname{Tr}(\mathcal P_R\Phi^I)
                       \ge 2\zeta\lambda n/(1+9g) .                   \tag{13}
\]
In particular a class with no noise in its own output is allowed.
Only the sum over all output classes enters (13).

<a id="cross"></a>
## The independent rectangle from the new columns

In the [comparison of cross rows](Yin_C_F0494_v1.md#cross), both the dimension and the covariance of a row may now depend on its class.
For each retained center on \(U\) put
\[
            Z_i=\sqrt n\sum_{j=1}^g\sum_{l\in U}
                   W_{j,il}B_{s(i)j s(l)}w_l,\qquad i\in I .
\]
The rows are independent given the frozen data because their unordered pairs are disjoint.
They are centered, and the factor \(\sqrt n\) cancels the entry variance \(1/n\) in the complex covariance.
For \(s=s(i)\), (11) gives
\[
 \mathbb E[Z_i Z_i^*\mid\text{frozen data}]
   =\sum_{j,t} B_{sjt}
         \left(\sum_{l\in U\cap O_t}w_l w_l^*\right)B_{sjt}^*
      \succeq \sigma\Phi'_s-C\epsilon I_{H_s}.
\]
This uses a separate covariance for each input class, even when two of the spaces \(V_t\) are identical.

The projected operator \(\mathcal P_R\Phi^I\mathcal P_R\) has bounded norm and dimension at most \(q_*n\).
By (13) at least \(b_2n\) eigenvalues are at least \(b_2>0\) for a fixed sufficiently small \(b_2\).
Consequently for \(c_1\) small enough, the complex covariance of \(\mathcal P_R Z\) has at least \(b_2 n\) eigenvalues at least \(b_2\sigma/2\), uniformly in \(h,r\).
Take independent centered real Gaussian rows \(G_i\) with the actual real covariances of the \(Z_i\) under realification.
For the real covariance \(\Sigma\) of \(\mathcal P_R G\), the sum \(\Sigma+\mathcal J\Sigma\mathcal J^*\), with \(\mathcal J\) multiplication by \(i\), is the realification of the complex covariance of \(\mathcal P_R Z\).
Indeed testing a complex scalar product gives the sum of its real and imaginary second moments.
Intersecting the two spectral spaces below \(b_2\sigma/4\) shows that \(\Sigma\) has at least \(b_2 n/2\) eigenvalues at least \(b_2\sigma/4\).
This permits arbitrary pseudovariances.

For a fixed \(R\), conditional on the frozen data satisfying the old singular count,
\[
        \mathbb P\{\|\mathcal P_R G\|\le b_3\sqrt{n\sigma}
                         \mid\text{frozen data}\}\le e^{-A_0 n}         \tag{14}
\]
for a sufficiently small \(b_3>0\) independent of \(h,r\).
In fact the exponential Markov bound on the corresponding sum of independent standard normal squares is
\(\exp(4u b_3^2 n/b_2)(1+2u)^{-b_2 n/4}\).
Take \(u\) large and then \(b_3\) small.

We use the [fixed-accuracy coupling of rows](Yin_C_F0399_v1.md#cross).
By (L-off), for some cutoff tending slowly to zero the sum of the second moment tails of \(W_{j,il}\) over all off-diagonal entries and colors is \(o(n)\).
Discarding \(o(n)\) deterministic row indices makes each remaining row sum \(o(1)\) uniformly.
Each summand of \(Z_i\) has norm at most \(CM|W_{j,il}|\), and the covariance norms are bounded since \(\|w\|\le1\).
Thus the real vectors satisfy the Lindeberg condition uniformly on these rows.
The cited comparison applies for each of the finitely many output dimensions.
Indeed along any sequence with convergent real covariances, projections of positive limiting variance have the normalized scalar Lindeberg limit and projections of zero limiting variance tend to zero in second moment.
The row and the matching Gaussian have the same weak limit, so matching their masses in finitely many small continuity sets covering all but a small tail gives the coupling.
Compactness of the covariances yields uniformity, including singular limits.

For fixed \(h,r,M\) and all large \(n\), couple independently on the good rows, at accuracy \(b_3\sqrt{\sigma}/8\) with fixed failure probability at most \(p\) per row.
Take \(p\) so small that the probability of more than \(\tau n\) failures is at most \(2^np^{\tau n}\le e^{-A_0 n}\).
The coupling is chosen for each fixed partition, test, \(F,U\) and centers, before the choice of \(R\).

Suppose (9) holds on the common input events and choose approximations as above.
Erase at most \(\tau n\) old sites with diagonal modulus above \(a_*\) in some color.
By the common row bound erase at most another \(\tau n\) old sites so the unscaled error from replacing \(x|_U\) by \(w\) has norm at most \(C_\tau\epsilon\) off these sites.
Let \(R'\) denote this union.
For \(\mathcal P_{R'}\), the old image on \(F\), all diagonal outputs on \(F\) and the entire old restriction of \(f\) vanish.
The retained diagonal term has norm at most \(C a_*\) by (9).
The part of \(x|_{I\setminus F}\) perpendicular to the approximating planes has norm at most \(\sqrt{d\eta_{r+1}}+\epsilon\), by the discarded eigenvalue bound on \(Q\) and the projection mesh.
Since \(\|\mathcal P_{R'} A\|\le C\), projecting the first residual gives
\[
       \|\mathcal P_{R'} Z\|/\sqrt n
              \le C_\tau(a_*+\epsilon+\sqrt{d\eta_{r+1}}) .
\]
The right side is at most \(b_3\sqrt{\sigma}/2\) for suitable choices.
After the rank and rectangle allowances, take \(c_1\) small, then \(h\) large, then \(a_*\) small for every \(r\le d\), also meeting (11).
Indeed \(\epsilon/\sqrt{\sigma}=c_1\sqrt{\sigma}\) and \(\sqrt{\eta_{r+1}/\sigma}=1/\sqrt h\).

We have reduced the failure for fixed sets and centers to a condition on \(Z\) for some \(R'\) of size at most \(2\tau n\).
In its coupling with \(G\), enlarge \(R'\) to \(R\) by all deterministic bad rows and coupling failures.
Outside the stated failure probability, \(|R|\le4\tau n\).
The range of \(\mathcal P_R\) is contained in the range of \(\mathcal P_{R'}\) and is orthogonal to the added coordinates.
Hence
\[
        \|\mathcal P_R G\|/\sqrt n
               \le \|\mathcal P_{R'} Z\|/\sqrt n+b_3\sqrt{\sigma}/8
               \le b_3\sqrt{\sigma}.
\]
Sum (14) over all \(R\), without conditioning on the erasures.
This costs at most \(2^n e^{-A_0 n}\) in addition to the coupling failure.

There are at most \((k+1)^n 2^{2n}\) choices of partition, \(F,U\).
For each, the logarithm of the number of centers and choices of dimensions and \(r\) is \(O((\log h)n/h)+O_h(1)\) since \(|U|\le(d^2+1)\lceil n/h\rceil\) and \(d\) is fixed.
Take \(h\) sufficiently large above for this to be at most \(n\) eventually.
The choice of \(A_0\) covers all these costs and the fixed list size.
Only the common input failures remain to be added once.
This excludes (9) with exponentially small failure and completes (4).

<a id="inverse"></a>
## One exceptional set for all inputs

Use (4) with fraction \(\theta/8\), which also gives (4) for \(\theta\).
For a fixed realized test give \(\mathcal E\) its induced Euclidean norm and form
\[
            B=[\mathcal A^\dagger,\ u\pi_{\ker\mathcal A}]
\]
with \(u>0\), using the Moore–Penrose inverse and the orthogonal kernel projection.
We apply the [inverse row argument](Yin_C_F0494_v1.md#inverse) just to the output blocks of \(B\) giving \(x_i\).
Indeed for a standard complex Gaussian vector \(G\) in the domain of \(B\),
\[
         \mathbb E\|\mathcal A B G\|^2
              =\|\mathcal A B\|_{\rm HS}^2
              =\operatorname{rank}\mathcal A\le Cn .
\]
If at least \(\theta n\) of those blocks have Hilbert–Schmidt norm above \(n\), each such block gives \(\|(BG)_i\|\ge n/2\) with probability at least \(9/32\).
For the squared norm \(Y\) of that component, diagonalizing its covariance gives \(\mathbb E Y^2\le2(\mathbb E Y)^2\).
Use Cauchy–Schwarz on the contribution from \(Y\ge\mathbb E Y/4\) to obtain the probability bound.
By expectation and the upper bound \(n\) on the success count, with probability at least \(5\theta/32\) at least \(\theta n/8\) blocks reach \(n/2\).
Applying (4) to \(2BG/n\) on this event forces \(\|\mathcal A B G\|^2\ge c^2n^3/4\), contradicting the mean bound for large \(n\).

Choose \(u\) so large that every nonzero \(x_i\) block of \(u\pi_{\ker\mathcal A}\) has Hilbert–Schmidt norm above \(n\).
Let \(R_0\) consist of the \(x_i\) blocks of \(B\) above this threshold.
On the remaining sites the kernel projection vanishes and the restriction of \(\mathcal A^\dagger\) has norm at most \(n^{3/2}\).
Restricting \(\mathcal A^\dagger\mathcal A=I-\pi_{\ker\mathcal A}\) to these output blocks proves (5).
This gives a single linear map for all inputs, without recovering the free parameters.

The vector failures used in the proof are measurable.
For each fixed partition one can use orthonormal coordinates on the free space, chosen measurably by rank and a fixed ordering of pivot columns.
Restrict the unknown vectors to integer norm bounds and then take a countable union.
At each bound the non-strict inequalities and equalities in the witness tests project over compact sets, and a strict bound can use a countable union of closed bounds.
The inverse construction is deterministic on the resulting event.

<a id="scope-check"></a>
## Specialization and remaining scope

For the [two types in the initial recovery](Yin_C_F0680_v1.md#first), name the classes zero and one and use \(V_0=K^\perp,\ V_1=V\), observation zero on class zero and \(T'\) on class one.
Use \(D_s=P_sD'_0|_{V_s}\), \(B_{sjt}=P_sD'_j|_{V_t}\) with \(H_s=P_sH\).
Since \(P_1=I\), the joint injectivity follows from the definition of \(K\) and \(K\cap\ker T'=0\).
The tested class-one planes lie in \(\ker T'\), so (1) is precisely the weighted condition there.
For a varying second system, the [constant dimensions and injectivity assumptions](Yin_C_F0680_v1.md#criteria) make the projections onto \(K^\perp\) and \(P_0H=(D'_0K)^\perp\) continuous.
Indeed the kernels have constant dimension and \(D'_0\) is injective on \(K\), so any limiting spaces obtained along a convergent subsequence have the required dimensions and equal the corresponding spaces of the limiting tuple.
Allowing all orthonormal frames of these spaces gives a compact family of maps on fixed coordinate spaces, from which a measurable choice can be made before the entries are tested.
With \(P\) the enlarged omission set and \(\theta=\xi/2\), (6) contains the projected free terms and (5) gives the required first inverse.
As a check with only one nonzero noise map, take two scalar classes \(1,2\), zero drifts, \(T_1=0,\ T_2=I\) and \(B_{2,1,1}=I\).
The only nonzero collection of test planes is \((\mathbb C,0)\), and its gain is \(v_2-v_1\).
Thus (1) can hold even when class one has no noise output and contributes negative gain.
The cap argument then uses rows of class two, exactly the rows of the rectangular matrix from the unobserved inputs.

This result treats only the initial linear recovery.
Constructing finite maps satisfying (1) in a particular application and recovering the exceptional sites by further estimates are separate questions.

## Current assessment

[Selected decision](#decision-rectangular-classes-reviewed)

## Assessment history

### Decision rectangular-classes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:17 |
| status | open |
| reason | The argument uses a common margin for the sum of the class contributions, with distinct covariance maps from each input class. Independent examination of the probability estimates and the universal inverse on each test is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Several classes](#statement) | All prescribed simultaneous tests, exponential failure bound and the common linear recovery away from a small set. |
| argument | [Proof](#argument) | Whole argument for the input bound and common inverse, including the two specializations. |
| support | [Largest sites](#cap) | Finding a suitable output class and the copied rectangle with free translations. |
| support | [Old projection](#old) | Joint rank margin and drift control with different channel maps. |
| support | [Real covariance](#cross) | Fixed accuracy comparison and erased coordinates. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different site classes in the Moore–Penrose comparison. |
| dependency | [two-class rectangular estimate](Yin_C_F0494_v1.md#statement) | Two-type rectangular statement and scope of the extension. |
| dependency | [two types in the initial recovery](Yin_C_F0680_v1.md#first) | Allowed translations and specialization of the two-type first inverse. |
| support | [triangular array model](../tasks/Yin_T_F0013_v2.md#input-model) | Scale, triangular independence and tail assumptions. |
| dependency | [omitted spans in (1) of the all-site estimate](Yin_C_F0680_v1.md#statement) | Omitted and supplementary span convention. |
| dependency | [uniform input estimates](Yin_C_F0399_v1.md#proof) | High singular count and row bounds off fixed site fractions. |
| dependency | [reduction to bounded coordinates](Yin_C_F0494_v1.md#cap) | Comparison with the original cap test. |
| dependency | [independent rectangle estimate](Yin_C_F0428_v1.md#rows) | Independent copies and dimension cost with translations. |
| dependency | [scalar concentration bound (6)](Yin_C_F0398_v1.md#proof) | Row concentration uniformly in the chosen center. |
| dependency | [choice of planes and old projection](Yin_C_F0494_v1.md#ranks) | Plane choices, small rectangle and projection in the two-type proof. |
| dependency | [comparison of cross rows](Yin_C_F0494_v1.md#cross) | Realification and erasure in the comparison. |
| dependency | [fixed-accuracy coupling of rows](Yin_C_F0399_v1.md#cross) | Finite-dimensional Gaussian coupling at fixed accuracy. |
| dependency | [inverse row argument](Yin_C_F0494_v1.md#inverse) | Linear inverse from the vector lower bound. |
| dependency | [constant dimensions and injectivity assumptions](Yin_C_F0680_v1.md#criteria) | Compatibility with the two-type application in a compact family. |

### Decision rectangular-classes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:26 |
| status | proved |
| reason | The independent review verifies the classwise cap, the common rank margin, the projection removing the large singular components and the conditional row comparison. Each prescribed test has one inverse outside its exceptional set, simultaneously for all the inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Several classes](#statement) | All prescribed simultaneous tests, exponential failure bound and the common linear recovery away from a small set. |
| argument | [Proof](#argument) | Whole argument for the input bound and common inverse, including the two specializations. |
| support | [Largest sites](#cap) | Finding a suitable output class and the copied rectangle with free translations. |
| support | [Old projection](#old) | Joint rank margin and drift control with different channel maps. |
| support | [Real covariance](#cross) | Fixed accuracy comparison and erased coordinates. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different site classes in the Moore–Penrose comparison. |
| dependency | [two-class rectangular estimate](Yin_C_F0494_v1.md#statement) | Two-type rectangular statement and scope of the extension. |
| dependency | [two types in the initial recovery](Yin_C_F0680_v1.md#first) | Allowed translations and specialization of the two-type first inverse. |
| support | [triangular array model](../tasks/Yin_T_F0013_v2.md#input-model) | Scale, triangular independence and tail assumptions. |
| dependency | [omitted spans in (1) of the all-site estimate](Yin_C_F0680_v1.md#statement) | Omitted and supplementary span convention. |
| dependency | [uniform input estimates](Yin_C_F0399_v1.md#proof) | High singular count and row bounds off fixed site fractions. |
| dependency | [reduction to bounded coordinates](Yin_C_F0494_v1.md#cap) | Comparison with the original cap test. |
| dependency | [independent rectangle estimate](Yin_C_F0428_v1.md#rows) | Independent copies and dimension cost with translations. |
| dependency | [scalar concentration bound (6)](Yin_C_F0398_v1.md#proof) | Row concentration uniformly in the chosen center. |
| dependency | [choice of planes and old projection](Yin_C_F0494_v1.md#ranks) | Plane choices, small rectangle and projection in the two-type proof. |
| dependency | [comparison of cross rows](Yin_C_F0494_v1.md#cross) | Realification and erasure in the comparison. |
| dependency | [fixed-accuracy coupling of rows](Yin_C_F0399_v1.md#cross) | Finite-dimensional Gaussian coupling at fixed accuracy. |
| dependency | [inverse row argument](Yin_C_F0494_v1.md#inverse) | Linear inverse from the vector lower bound. |
| dependency | [constant dimensions and injectivity assumptions](Yin_C_F0680_v1.md#criteria) | Compatibility with the two-type application in a compact family. |
| review | [Independent review](../audits/reviews/Yin_R_F0704_v1.md#finding) | Independent review of the rectangular estimate for arbitrary maps between finitely many site classes. |
