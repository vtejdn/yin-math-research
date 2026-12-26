---
author: Yin
---

# Joint polynomial observations in the original and transposed orientations

<a id="statement"></a>
## Separation from every signed transpose

Use the [ordinary sites and array assumptions](Yin_C_F0502_v1.md#statement) for independent Hermitian triangular arrays under (L-off), (D-trunc) and any coupling of sizes.
Use a [strictly expanding tuple](Yin_C_F0424_v1.md#statement)
\[
      A_0,\ldots,A_g\in M_q(\mathbb C),\qquad A_j\ne0\quad(1\le j\le g),\quad g\ge1 ,
\]
at a fixed regular evaluation.
Write \(M=I_n\otimes A_0+\sum_{j=1}^g W_j\otimes A_j\).
Let \(\Sigma\) consist of all signs \(\sigma_j=\pm1\) for which an invertible \(S\) and a **common** \(\tau\in\{1,-1\}\) satisfy
\[
             (SA_0)^{\mathsf T}=\tau SA_0,\qquad
             (SA_j)^{\mathsf T}=\tau\sigma_j SA_j .
\]
Put \(\rho_{il,j}=n\mathbb E[(W_j)_{il}^2]\) for \(i\ne l\).
Assume
\[
          \liminf_n\min_{\sigma\in\Sigma,\ |\lambda_i|=1}
                \frac1{n^2}\sum_{i\ne l,j}
                   (1-\operatorname{Re}(\sigma_j\bar\lambda_i\lambda_l
                                                   \rho_{il,j}))>0,     \tag{1}
\]
including \(\Sigma=\varnothing\).
Use \(b=\log n\), the ordinary sites \(O=T^c\), interval \(A\), and \(\mathcal J=\sum_j\operatorname{ran}W_{j,O,T}\).
Fix widths \(h_+,h_-\ge1\), maximum source count \(k\), homogeneous degree \(d\ge1\) and \(0<\eta<1\).
Allow arbitrary corrections in the two orientations with ranges in \(\mathcal J\otimes\mathbb C^q\) and \(\overline{\mathcal J}\otimes\mathbb C^q\), respectively.
No relation between the two corrections is needed.

Almost surely eventually, take **any** two isometries \(Z^+,Z^-\) on the ordinary input of the corresponding widths, with
\[
   \left\|((M_{O,O}-K_+) Z^+)_{O\setminus J_+}\right\|\le e^{-b^4},
   \quad
   \left\|((M_{O,O}^{\mathsf T}-K_-) Z^-)_{O\setminus J_-}\right\|\le e^{-b^4},
         \qquad J_\pm\subseteq O\setminus A,\quad |J_\pm|\le k .
\]
Then every complex homogeneous polynomial \(f\) of degree \(d\) and Euclidean coefficient norm one in the entries of **both** site blocks satisfies
\[
              \#\{i\in O:|f(Z_i^+,Z_i^-)|\le e^{-b^3}\}<\eta n .       \tag{2}
\]
One may work on any deterministic subsequence with (1).
For a tuple over the fixed algebraic extension of \(\mathbb C(z)\) take \(\Sigma\) at generic evaluations.
On compact regular regions the assertion holds almost surely off base sets of area tending to zero, simultaneously on all sheets at retained points.

This extends the [separate polynomial tests](Yin_C_F0539_v1.md#statement) for the [almost-sure planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
For example it tests the determinant of eight vectorized pairs of two by two blocks in the two orientations, using sixteen columns in each frame.
No active rank assumption is used.
The separation test includes both values of \(\tau\), unlike a test for a skew obstruction alone.
The theorem gives no converse under failure of (1).

<a id="argument"></a>
## The site covariance to be controlled

Vectorize the site matrices on
\[
          \mathcal H=\mathcal H_+\oplus\mathcal H_-,
   \qquad \mathcal H_\pm=\mathbb C^q\otimes\mathbb C^{h_\pm},
   \qquad p=\dim\mathcal H .
\]
Use column copies in the second factors.
Put
\[
        D=\operatorname{diag}(A_0\otimes I_{h_+},A_0^{\mathsf T}\otimes I_{h_-}),
   \quad
        B_j(w)=\operatorname{diag}(w A_j\otimes I_{h_+},
                                       \bar w A_j^{\mathsf T}\otimes I_{h_-}).
\]
Write \(X_{il}=\sum_j B_j((W_j)_{il})\) off the diagonal, with \(X_{ii}=0\).
For \(i\ne l\) let
\[
     \mathcal B_{il}(H)=\sum_j \mathbb E[B_j(\xi_{il,j})H B_j(\xi_{il,j})^*],
                             \qquad \xi_{il,j}=\sqrt n(W_j)_{il}.
\]
This linear map and its trace adjoint depend only on the deterministic \(\rho_{il,j}\).
For \(i=l\) use the same second moment formula with zero pseudovariances.
This artificial diagonal will have negligible contribution to the row tests.
Write \(\mathcal B_{il}^*(H)=\sum_j \mathbb E[B_j(\xi_{il,j})^*H B_j(\xi_{il,j})]\), with the same diagonal convention.

For either orientation perform the [capping and covariance argument](Yin_C_F0539_v1.md#whitening), with a common erasure \(F\) consisting of \(T,J_+,J_-\) and \(m=\lfloor\theta n\rfloor\) additional ordinary sites.
Here \(\theta>0\) can be arbitrarily small and fixed.
Minimize the **product** of the two remaining Gram determinants over the additional sites.
Both Gram matrices \(R_\pm\) are bounded between \(e^{-C b^2}I\) and \(I\) by the [ordinary recurrence](Yin_C_F0502_v1.md#spread) separately.
Use \(Y^\pm=Z^\pm R_\pm^{-1/2}\).
At least one additional site \(l\) satisfies \(\|Y_l^+\|_{\rm HS}^2+\|Y_l^-\|_{\rm HS}^2\le C/m\).
Indeed in the [second exterior range](Yin_C_F0502_v1.md#ordinary) take index \(\lfloor m/3\rfloor\) in each orientation with this same erasure, of size below four times the index after excluding \(T\).
The estimate on the stacked inputs in the two equations bounds all but fewer than that index of the \(m\) norms in each orientation by \(C/m\) in square, by the joint noise margins.
On the transposed inputs this also follows by conjugating the exterior test.
The two determinant swap inequalities multiplied together now bound the sum of the two squared norms at every remaining site by that at \(l\).

Write \(y_i=(\operatorname{vec}Y_i^+,\operatorname{vec}Y_i^-)\) for \(i\notin F\) and put \(y_i=0\) on \(F\).
The [fixed-width comparison with drift](Yin_C_F0417_v2.md#flat) in the two separate arguments gives
\[
     \sum_i\|y_i\|^2=h_++h_-,\qquad \max_i\sqrt n\|y_i\|\le L_\theta,
       \qquad \sum_i y_i^\pm(y_i^\pm)^*\succeq \kappa I_{\mathcal H_\pm}.  \tag{3}
\]
The lower bound \(\kappa>0\) is independent of sufficiently small \(\theta\), as the erasure allowance precedes the cap in that comparison.
These conclusions hold almost surely eventually for each such fixed \(\theta\).
The equations imply, with \(D\) acting sitewise,
\[
                     (D+X)y=e+r,\qquad \|e\|=o(1),                     \tag{4}
\]
where \(r\) lies in the sum of the axes at \(F\), the images of those axes under \(D+X\), and the column spans from \(F\) of each individual zero-diagonal \(W_j,\bar W_j\) tensored with \(\mathcal H\).
The columns from \(F\) are allowed arbitrary coefficients.
Indeed the pre-erasure vectors satisfy the equations off the sources and \(T\) up to the two corrections, and deleting the entries of those vectors on \(F\) costs the stated images.
The diagonal contribution off \(F\) has norm \(o(1)\) by the cap and the vanishing normalized squared sum on ordinary sites at fixed \(\theta\).

Put
\[
                             Q_i=\sum_l\mathcal B_{il}(y_l y_l^*) .
\]
These are uniformly bounded positive matrices by (3), and **both diagonal blocks** are uniformly positive definite by (3) and \(\sum_j A_j A_j^*,\sum_j A_j^*A_j>0\).
We prove that for any fixed \(0<\beta<1\) some sufficiently small fixed \(\theta\) and some \(\gamma>0\) give, almost surely eventually for every such pair,
\[
                            \#\{i: Q_i\nsucceq\gamma I\}<\beta n .      \tag{5}
\]
The bound can use \(\theta\) below any given positive upper allowance.

<a id="fresh"></a>
## A uniform consequence of fresh rows

For each \(n\) allow a deterministic dictionary of \(e^{o(n)}\) arrays of orthogonal projections \(E_l\) on \(\mathcal H\).
We specify it below.
For each fixed small rational \(s>0\), use a cross group \(J\subseteq F^c\) with \(|J|\le 2sn\), and \(I=J^c\).
For an additional set of rows \(R\subseteq I\) let \(\Pi\) be the orthogonal projection on \(\mathcal H^I\) perpendicular to

* the image of \(\bigoplus_{l\in I}\operatorname{ran}E_l\) under \(D+X_{I,I}\),
* the restrictions of the residual spaces in (4), the axes on \(R\), and
* the high left singular spaces of every old zero-diagonal \(W_j,\bar W_j\) on \(I\) above singular value three, in every channel.

All these spaces for fixed \(F,J,R,E\) are specified by the old entries on \(I\), since \(F\subset I\).
By the [weak input laws](Yin_C_F0397_v1.md#weak) and restriction, the high spaces cost \(o(n)\) almost surely, uniformly in \(I\).
The norm of \(\Pi(D+X_{I,I})\) is bounded by a fixed constant.

We record the following pathwise use of the projection.
Suppose along a subsequence we have (3), (4), projections from the dictionary and
\[
  \sum_l\|(I_p-E_l)y_l\|^2=o(1),\qquad
  \max_i\Big\|\sum_{l\in J}\mathcal B_{il}(y_l y_l^*)-sQ_i\Big\|=o(1).   \tag{6}
\]
The cap in (3) may be fixed first at each stage as specified below.
For any fixed small \(\epsilon>0\) we may choose \(s\) arbitrarily small subject to a sufficiently small upper bound depending on \(\epsilon\), so that almost surely eventually **some** \(R\) of size at most \(2\epsilon n\) gives
\[
                    \operatorname{Tr}\Pi\operatorname{diag}_{i\in I} Q_i
                                                      \le\epsilon n .   \tag{7}
\]
The constants in the test at a fixed cap may require a late start, but the upper bound on \(s\) is independent of the cap.

Indeed take a net of mesh \(c s\) in the allowed Euclidean ball with the indicated site cap on \(J\), using centers in it.
The log cost is \(O(sn\log(C/(cs)))\), with \(c>0\) chosen small depending on \(\epsilon\).
For a fixed center \(v\) the random vector
\[
                         \sqrt n X_{I,J}v
\]
has independent centered rows of covariance \(\sum_{l\in J}\mathcal B_{il}(v_l v_l^*)\).
For a center approximating the witness these matrices differ from \(sQ_i\) by at most \(Ccs+o(1)\), uniformly, by (6) and Cauchy–Schwarz.
If (7) fails for all allowed \(R\), the projected covariance at this center therefore has trace at least \(s\epsilon n/2\) and norm at most \(Cs\) for each such \(R\), including ones erasing failures of a row comparison.

Use the [Gaussian coupling of cross rows](Yin_C_F0399_v1.md#cross) on the realified joint coordinates.
Each summand has norm bounded by \(C L_\theta |(W_j)_{il}|\).
At every fixed accuracy the comparison to matching centered Gaussian rows thus holds uniformly for each prescribed center outside \(o(n)\) exceptional rows, under (L-off).
The proof uses the fixed-dimensional Lindeberg comparison in each real direction and allows singular covariances.
Use accuracy \(cs\) and erase at most \(\epsilon n\) rows including coupling failures and exceptional rows, outside probability at most \(e^{-B n}\) for any prescribed fixed \(B\) at sufficiently large sizes.
On a further at most \(\epsilon n\) rows erase the leakage in changing \(y|_J\) to \(v\), by the [uniform estimate](Yin_C_F0399_v1.md#proof) also on the transpose.
Off them this scaled error has norm at most \(C_\epsilon cs\sqrt n\).
Fixing the erasures in the projection, (4) and (6) would imply for the matched Gaussian \(G\)
\[
                     \|\Pi G\|\le (C'_\epsilon cs+o(1))\sqrt n .
\]
This follows because the unrestricted old inputs are within \(o(1)\) of the product space in (6), and the projected old operator is bounded.
All \(o(1)\) requirements here can be replaced at fixed test by sufficiently small deterministic positive tolerances.

The real covariance of the projected Gaussian has trace at least \(s\epsilon n/2\) and norm at most \(Cs\), using the variance bound by the second absolute moment of a complex linear functional.
Hence it has at least \(c_\epsilon n\) eigenvalues above \(c_\epsilon s\).
By the Gaussian square lower tail used in the cross-row comparison, the last display has probability at most \(e^{-B n}\) for \(c\) small and \(s\) sufficiently small.
Here \(B\) can be taken larger than the log cost per site of all choices of \(F,J,R\) plus four.
This is applied conditionally on the old variables, on the stated covariance test for the fixed center and projection only.
The centers, dictionary and row sets can all be enumerated, with log net cost less than \(n\) for \(s\) small.
The resulting summable bound proves (7).
No actual row erasure or witness is conditioned on in the Gaussian law.

At a fixed cap a suitable \(J\) in (6) always exists with error tending to zero.
Sample sites off \(F\) independently at rate \(s\).
The summands have norm at most \(C L_\theta^2/n\), so bounded differences for each real coordinate, followed by a union over all \(i\), give the assertion, including the size bound.
For varying caps we will require this deterministic conclusion at each of a growing finite list of fixed tests.

<a id="old"></a>
## Uniform control of the old entries

Here is another almost-sure input, needed even though the directions below can be selected using the entire array.
Let \(X^c\) be \(X\) with each color entry set to zero when its normalized modulus exceeds \(a_n\downarrow0\) chosen sufficiently slowly.
Almost surely \(X-X^c\) has rank \(o(n)\), and uniformly over orthogonal projections \(N_i,E_l\) on \(\mathcal H\),
\[
 \frac1n\sum_{i,l}\|N_i X^c_{il}E_l\|_{\rm HS}^2
       \le \frac1{n^2}\sum_{i,l}\operatorname{Tr}
                (N_i\mathcal B_{il}(E_l))+o(1).                        \tag{8}
\]
In fact choose \(a_n\) so the expected total squared norm discarded over all entries and colors is \(o(n a_n^2)\), by (L-off).
The number of discarded pairs has mean \(o(n)\) and is \(o(n)\) almost surely by independent indicator concentration at fixed fractions.
The change of expected squared norms in (8) costs \(o(n)\) before normalization by Cauchy–Schwarz and the second moment bound.
For fixed projections the summands grouped by unordered pairs are independent, bounded by \(C a_n^2\), with sum of variances \(O(n a_n^2)\).
Bernstein's inequality at any fixed positive multiple of \(n\) gives failure at most \(\exp(-c n/a_n^2)\).
The same bound for the identity projections gives \(\sum_{i,l}\|X^c_{il}\|_{\rm HS}^2=O(n)\) almost surely.
At every fixed accuracy the projection nets have size \(\exp(O(n))\), since \(p\) is fixed.
Approximating every projection to that accuracy costs at most a constant times the accuracy in the normalized quantities.
Taking countably many accuracies proves (8).

<a id="dictionary"></a>
## The input directions lost to a row covariance kernel

Suppose (5) cannot be attained with sufficiently small fixed erasure fraction and a fixed positive lower bound.
More precisely, if no fixed pair \(\theta,\gamma\) within an allowed range has the asserted almost-sure eventual property, take \(\theta_m\downarrow0,\gamma_m\downarrow0\).
For each \(m\) choose a realization at some \(n=n(m)\) tending strictly to infinity witnessing failure on at least \(\beta n\) sites.
The realizations may be chosen so all common inputs above hold with errors tending to zero and the fixed tests for (7) and the sampling conclusion hold for a growing list of rational tolerances, \(s\)'s and accuracies, with the cap fixed at \(L_{\theta_m}\) before choosing this size.
Indeed for each \(m\) there is positive probability of infinitely many failures and the finitely many tests in use hold eventually almost surely.
Include \(L_{\theta_m}^2/n=o(1)\) and the small equation errors at those choices.
Use \(\mathbb E_i\) for uniform averaging over sites, distinct from expectation over the entry laws.

Take a subsequence on which the empirical laws of the bounded \(Q_i\) converge.
Choose \(N_i\) to project onto the eigenvalues of \(Q_i\) below a sufficiently slowly vanishing positive cutoff such that in the limiting joint law of \((Q_i,N_i)\), \(N_i\) projects onto the entire kernel.
This is possible by taking fixed continuity levels first and decreasing by stages, using convergence of the mean rank and \(Q_i N_i\to0\).
Choose the cutoff above \(\gamma_m\).
Thus the limiting mean rank of \(N_i\) is at least \(\beta\).
For each input site \(l\) set
\[
                H_l=\mathbb E_i\mathcal B_{il}^*(N_i).
\]
These bounded positive matrices satisfy
\[
           \sum_l y_l^* H_l y_l=\mathbb E_i\operatorname{Tr}(N_i Q_i)=o(1).          \tag{9}
\]

We use dictionary elements \(E_l\) that project onto the small eigenvalues of approximations to \(H_l\).
The following construction specifies the dictionary without knowing these projections.
Use averages over lists of \(\lceil\log n\rceil\) indices \(i\) with repetition, replacing \(N_i\) on each draw by a member of a fixed \(1/\log n\)-net of projections.
Use all the spectral cutoffs \(1/a,\ 1\le a\le n\) with \(a\) integral.
The log dictionary size is \(O((\log n)^2)\).
For some list the approximate matrices \(H_l'\) satisfy
\[
             \mathbb E_l\|H_l-H_l'\|+
                         \sum_l\|y_l\|^2\|H_l-H_l'\|=o(1).
\]
Indeed independent uniform draws have expected error \(O((\log n)^{-1/2})\) at each \(l\) by bounded variance in fixed dimension, and the total weights are bounded.
Pass to a further subsequence for the joint empirical law with \(H_i\).
Take the spectral cutoff on \(H_l'\) tending to zero sufficiently slowly to include the full limiting kernel as before and so that (9) with \(H_l'\) is little-oh of the cutoff.
For the first requirement one can use \(1/a\) between two continuity points tending to zero and sandwich the ranks.
The resulting \(E_l\) satisfy (6)'s first condition and, writing \(K_l=I_p-E_l\), in the limiting joint law \(K_l\) projects onto the range of \(H_l\).
In particular
\[
       \mathbb E_{i,l}\operatorname{Tr}(N_i\mathcal B_{il}(E_l))
                          =\mathbb E_l\operatorname{Tr}(H_l E_l)=o(1). \tag{10}
\]
All subsequences here and below refer to the realizations just chosen.
The fresh-row estimates were uniform over this entire dictionary.

<a id="trace"></a>
## The surviving projection and the drift

Apply (7) for a sufficiently slowly decreasing sequence of rational \(\epsilon>0\), taking an allowed fixed rational \(s\) at each step and sending it to zero as well.
To spell out the diagonal choice, for each fixed test (6) holds eventually with errors as small as required, using the dictionary choices above and the sampling conclusion with that \(s\).
Thus all requirements at each fixed step hold on a tail of the chosen sequence.
There is no need to specify a joint rate for the cutoffs, \(s\) and the caps.
Extend \(\Pi\) by zero to the cross group.
Writing \(E,N\) for the corresponding site diagonal projections gives
\[
  \operatorname{Tr}\Pi\ge \sum_i\operatorname{rank} K_i-o(n),
       \qquad
           \operatorname{Tr}(\Pi\operatorname{diag}_i Q_i)=o(n) .       \tag{11}
\]
Indeed the old image removes at most \(\sum_{i\in I}\operatorname{rank} E_i\) dimensions.
The cross group, \(R\), high directions and all losses at \(F\) now cost \(o(n)\).

In particular \(\|\Pi(I-N)\|_{\rm HS}=o(\sqrt n)\).
For example take the limiting empirical law including the diagonal blocks \(\Pi_{ii}\) of the contraction \(\Pi\), on a further subsequence.
Almost surely in this limiting law the positive contraction \(C\) representing \(\Pi_{ii}\) has \(\operatorname{Tr}(C Q)=0\), hence range in \(\ker Q=\operatorname{ran} N\).
This gives the norm estimate by averaging \(\operatorname{Tr}(\Pi_{ii}(I_p-N_i))\).

By (8) and (10), \(\|N X^c E\|_{\rm HS}=o(\sqrt n)\).
On the old sites replace each zero-diagonal input and its conjugate by its part of singular values at most three, giving \(X^{\rm low}\) of bounded norm, extended by zeros on the cross group.
This changes the restriction of \(X^c\) by rank \(o(n)\) by the two rank estimates, and \(\Pi X^{\rm low}=\Pi X_{I,I}\) in the same padding convention.
Consequently
\[
          \|N X^{\rm low}E\|_{\rm HS}=o(\sqrt n).
\]
In fact the first \(o(n)\) singular values needed to pay for a rank perturbation are bounded by the fixed norm bound, and the sum of squares beyond them is bounded by the preceding squared norm for \(X^c\), by restriction and singular interlacing.
Thus \(\|\Pi X^{\rm low} E\|_{\rm HS}=o(\sqrt n)\), by splitting on \(N\) and its complement.
Since the old column image is annihilated, this gives
\[
                          \|\Pi D E\|_{\rm HS}=o(\sqrt n).
\]
Here the drift is site diagonal, so the omitted cross columns contribute zero exactly.

Use \(\mathbb E_*\) for integration against the limiting site law of \(Q,N,H,E,K,C\), dropping site indices on these variables.
In subspace notation we sometimes use \(N,K,E\) also for their ranges.
From (11) and the last bound we obtain
\[
  \mathbb E_* \dim K\ \le\ \mathbb E_* \operatorname{Tr} C
             \ \le\ \mathbb E_* \dim (N\cap (D E)^\perp).               \tag{12}
\]
Indeed \(\mathbb E_*\operatorname{Tr}(C D E D^*)=0\) in projection notation.
This forces the range of \(C\) into the displayed intersection.
This step is needed when expansion uses the drift.

<a id="graph"></a>
## Equality forces a signed tuple

Let \(N_+\) and \(N_-\) be the projections of the subspace \(N\) onto the two summands of \(\mathcal H\).
Both coordinate projections are injective on \(N\), with uniformly bounded inverses on their images.
In fact \(N=\ker Q\), \(Q\) is bounded and its two diagonal blocks have uniform positive lower bounds.
The two block equations \(Q(u,v)=0\) give uniform comparability of \(\|u\|\) and \(\|v\|\).
Let \(U\) be the smallest fixed subspace containing \(N_+\) almost surely for the limiting site law.
Equivalently it is the range of the expectation of the upper left block of the projection \(N\).

The projection of \(K\) onto the first summand is exactly
\[
                    \mathcal U=\sum_{j\ge1}(A_j^*\otimes I_{h_+})U .
\]
Indeed the upper left block of \(H_l\) is independent of \(l\) by the variance normalization including the artificial diagonal.
It is the sum of congruences of the averaged upper left block of \(N_i\) by \(A_j^*\otimes I_{h_+}\).
For a positive matrix the range of that corner is the projection of the range onto the first summand, by a square root factorization.
Use \(K=\operatorname{ran}H\) in the limit.

Almost surely we have
\[
 \begin{split}
 \dim K-\dim(N\cap(D E)^\perp)
    &=\dim(K+D^*N)-\dim N\\
    &\ge\dim\big(\mathcal U+(A_0^*\otimes I_{h_+})N_+\big)-\dim N_+\\
    &\ge0 .                                                           \tag{13}
 \end{split}
\]
The equality is rank-nullity for the map \(N\to E\) given by projecting \(D^*\) onto \(E=K^\perp\).
For the last inequality use \(N_+\subseteq U\) and [amplified expansion](Yin_C_F0424_v1.md#amplification) for the adjoint tuple on \(N_+\).
By (12) all inequalities are equalities almost surely.
In particular amplified expansion on \(N_+\) is equality, so it has the form \(\mathbb C^q\otimes V_i\) for a subspace of the copy coordinates, allowing zero.
The noise images of \(N_+\) alone therefore span \(N_+\) by the joint noise margins.
Since \(\mathcal U\) contains those images and the middle difference vanishes, \(N_+=\mathcal U\) almost surely.
It follows that \(U=\mathcal U=\mathbb C^q\otimes V\) with \(V\) fixed and nonzero by the mean rank lower bound.
Also \(K\) projects onto this space and \(\dim(K+D^*N)=\dim N=\dim U\).
Thus \(D^*N\subseteq K\), and \(N,K\) are graphs over \(U\) in the first summand.

We detail the passage to the test for the original pseudovariances.
Choose bounded maps \(B_i,T_i:U\to\mathcal H_-\) representing the two graphs \(N_i,K_i\) up to mean squared projection error \(o(1)\).
Here for a finite site the error means the squared distance between the corresponding orthogonal projections.
For existence, both inverse projection norms on the limiting graphs are uniformly bounded.
For \(N\) this was proved above.
For \(K\) use the fixed positive restriction of the upper left block of \(H\) to \(U\) and the uniform bound on \(H\).
For example \(u\) lifts through \(H\) by applying it to the inverse corner applied to \(u\) in the first summand.
In fixed closed balls of maps larger than these bounds, minimize the two distances at each site.
The minimum distances are continuous functions of the projections and vanish in the limiting law.
The limiting graphs for \(N\) also give
\(\liminf_n\mathbb E_i\|B_i\|_{\rm HS}^2>0\), by comparability on \(N\) and compactness.
All these maps need only be chosen on the selected realizations.

From \(D^*N\subseteq K\) the mean squared errors in
\[
        T_i(A_0^*\otimes I_V)
                       =(\bar A_0\otimes I_{h_-})B_i
\]
tend to zero, using an orthonormal basis of \(V\).
By (10) the same holds, in average over ordered pairs and with the auxiliary expectation in \(\mathcal B\), for each noise equation
\[
        \bar\xi_{il,j} T_l(A_j^*\otimes I_V)
                       =\xi_{il,j}(\bar A_j\otimes I_{h_-}) B_i .       \tag{14}
\]
Indeed the summands in (10) are the mean squared norms of \(E_l B_j(\xi_{il,j})^*N_i\), summed over colors, with deterministic projections in this expectation.
Replacing the projections by their graph approximations costs \(o(1)\) in average square by the second moments and bounded coefficients.
Distance to the graph of \(T_l\) controls the error of its defining equation by a uniform factor.
The first components in (14) remain in \(U\).
The artificial diagonal can be dropped.

Choose a fixed pair of copy indices for a \(q\)-square block of \(B_i\) with mean squared norm bounded below on a further subsequence, and use the same pair for \(T_i\).
Take the adjoints of these blocks as \(H_i',T_i'\), respectively.
The drift equation gives \(A_0 T_i'-H_i'A_0^{\mathsf T}\to0\) in mean square.
Expanding the second moment in (14) and taking adjoints gives
\[
 \frac1{n^2}\sum_{i\ne l,j}
  \left(\|A_jT_l'-\bar\rho_{il,j}H_i'A_j^{\mathsf T}\|_{\rm HS}^2
       +(1-|\rho_{il,j}|^2)\|H_i'A_j^{\mathsf T}\|_{\rm HS}^2\right)\to0 .
\]
These bounded blocks meet exactly [the site-map implication (3)–(4)](Yin_C_F0424_v1.md#statement).
It gives vanishing distance along a subsequence to one compatible sign pattern, contradicting (1).
This proves (5).

<a id="polynomial"></a>
## The two frames in one polynomial

Take \(\beta<\eta/(100p)\) and choose \(\theta\) sufficiently small in (5), also with \(p(2g+3)2\theta<\eta/100\).
Use the [polynomial zero argument](Yin_C_F0539_v1.md#cross) on \(z_i=\sqrt n\,y_i\) off \(F\).
Here are the changes to that argument.
Failing (2) gives a common unit coefficient polynomial on the combined \(p\) coordinates with value at most \(e^{-b^3+C_d b^2}\) on at least \(4\eta n/5\) sites off \(F\), by substituting the two separate \(R_\pm^{1/2}/\sqrt n\) and normalizing.
Select a sufficiently small fixed sampling fraction \(s\) and the cross group as for (6)'s second condition.
On \(I=J^c\) retain \(\lfloor\eta n/2\rfloor\) such sites for imposing the polynomial equations.
In the old linear map use arbitrary \(p\) entries at every old site, including \(F\), and at most \(2gp|F|\) extra variables for the input column ranges from \(F\) in (4).
The image of the axes under \(D+X\) already uses the arbitrary old variables at \(F\).
Erase the output rows at \(F\), the fewer than \(\beta n\) exceptional rows in (5) and at most \(3\tau n\) further rows for leakage, approximation and row comparison at small fixed \(\tau\).
The polynomial equations are on the input variables, so erasure of an output does not cancel such an equation.
Here the equation (4) can use its actual column coefficients on \(F\) as the corresponding free input variables, since \(y\) itself vanishes there.
If \(N_0\) denotes the complex output dimension after erasure, the remaining complex parameter dimension is at most
\[
             p|I|+2gp|F|-\lfloor\eta n/2\rfloor\le N_0-\eta n/4 .
\]

As there, move the small polynomial values to zeros of a common nearby polynomial in a fixed finite net at cost at most \(c s\) in each block.
This uses a direction with a uniformly large leading coefficient and the product of the moduli of the roots of the line restriction.
Take a net of mesh \(c s\) for the cross inputs, of log size \(O(sn\log(C/(cs)))\).
Off the erased rows the errors in scaled norm including the Gaussian coupling are at most \(C_\tau c s\sqrt n+o(\sqrt n)\).
At this net center the independent Gaussian rows have complex covariance between \(s\gamma I_p/2\) and \(Cs I_p\) by the second test of (6), (5) and a sufficiently small \(c\).
Apply the [volume estimate](Yin_C_F0539_v1.md#volume) and its [real covariance version](Yin_C_F0539_v1.md#gaussian) after division by \(\sqrt s\).
They apply to the old linear image of the common polynomial zero sets with unconstrained remaining inputs, with arbitrary fixed exponential rate by using small enough \(c,s\).
Choose that rate larger than the log cost per site of all row and site set choices plus four, then take \(s\) small enough also for the cross net to cost less than \(e^n\).
The polynomial net has fixed size.
The actual covariance test only selects retained row sets and centers, which are enumerated before applying the estimate with the old inputs fixed.
This gives a summable failure bound and proves (2).

The finite tests are jointly measurable in the array and the evaluation on each sheet by the [range and rank-stratum formulation](Yin_C_F0539_v1.md#area) in each orientation, with a single polynomial coefficient sphere.
The [specialization assertion](Yin_C_F0424_v1.md#flag) makes (1) unchanged off a fixed finite set.
Fubini and bounded convergence on bounded patches now give the asserted area version.

## Current assessment

[Selected decision](#decision-joint-reviewed)

## Assessment history

### Decision joint-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:10 |
| status | open |
| reason | The proposed joint observation, including the empirical kernel and drift argument, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint visibility](#statement) | All fixed widths, homogeneous degrees and bounded sources in both orientations under (1), including area. |
| argument | [Covariance](#argument) | Whole proof, starting with common capping and the target covariance inequality. |
| support | [Fresh rows](#fresh) | Projection, comparison, dictionary costs and sampling. |
| support | [Old entries](#old) | Truncation and uniform concentration for arbitrary site projections. |
| support | [Input space](#dictionary) | Approximate covariance kernels, deterministic dictionaries and subsequences. |
| support | [Drift](#trace) | Low singular part of the old inputs and surviving trace. |
| support | [Graphs](#graph) | Amplified expansion, equality, graph maps and the original signed test. |
| support | [Polynomials](#polynomial) | Simultaneous visibility for homogeneous polynomials and the area conclusion. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar question. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Hypotheses, erasures and orientations. |
| dependency | [Expansion](Yin_C_F0424_v1.md#statement) | Tuple hypotheses, joint margins and the site-map implication (3)–(4). |
| dependency | [Separate observations](Yin_C_F0539_v1.md#statement) | Frame and polynomial conventions. |
| dependency | [Capping](Yin_C_F0539_v1.md#whitening) | Gram minimization, covariance, residuals and fixed-cap quantifiers. |
| dependency | [Recurrence](Yin_C_F0502_v1.md#spread) | Inverse stretch after erasure. |
| dependency | [Exterior estimate](Yin_C_F0502_v1.md#ordinary) | Stacked bound on the erased set. |
| dependency | [Repeated columns](Yin_C_F0417_v2.md#flat) | Individual covariance lower bound with general drift. |
| dependency | [Input laws](Yin_C_F0397_v1.md#weak) | High singular counts on old submatrices. |
| dependency | [Cross rows](Yin_C_F0399_v1.md#cross) | Real covariance comparison, conditional couplings and Gaussian lower tails. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform erasure under changes of inputs. |
| dependency | [Amplification](Yin_C_F0424_v1.md#amplification) | Equality subspaces for the adjoint. |
| dependency | [Polynomial zeros](Yin_C_F0539_v1.md#cross) | Moving to zeros, old linear images and cross net costs. |
| dependency | [Volume](Yin_C_F0539_v1.md#volume) | Affine image bound for disjoint polynomial constraints. |
| dependency | [Real covariances](Yin_C_F0539_v1.md#gaussian) | Gaussian rows of arbitrary real rank. |
| dependency | [Measurability](Yin_C_F0539_v1.md#area) | Simultaneous measurable tests. |
| dependency | [Specialization](Yin_C_F0424_v1.md#flag) | Common generic signs. |

### Decision joint-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:16 |
| status | proved |
| reason | The independent review verifies the common erasure, empirical kernels, old drift comparison, amplified equality case, phases and final polynomial argument. Both transpose signs must be excluded in the simultaneous distance test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint visibility](#statement) | All fixed widths, homogeneous degrees and bounded sources in both orientations under (1), including area. |
| argument | [Covariance](#argument) | Whole proof, starting with common capping and the target covariance inequality. |
| support | [Fresh rows](#fresh) | Projection, comparison, dictionary costs and sampling. |
| support | [Old entries](#old) | Truncation and uniform concentration for arbitrary site projections. |
| support | [Input space](#dictionary) | Approximate covariance kernels, deterministic dictionaries and subsequences. |
| support | [Drift](#trace) | Low singular part of the old inputs and surviving trace. |
| support | [Graphs](#graph) | Amplified expansion, equality, graph maps and the original signed test. |
| support | [Polynomials](#polynomial) | Simultaneous visibility for homogeneous polynomials and the area conclusion. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar question. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Hypotheses, erasures and orientations. |
| dependency | [Expansion](Yin_C_F0424_v1.md#statement) | Tuple hypotheses, joint margins and the site-map implication (3)–(4). |
| dependency | [Separate observations](Yin_C_F0539_v1.md#statement) | Frame and polynomial conventions. |
| dependency | [Capping](Yin_C_F0539_v1.md#whitening) | Gram minimization, covariance, residuals and fixed-cap quantifiers. |
| dependency | [Recurrence](Yin_C_F0502_v1.md#spread) | Inverse stretch after erasure. |
| dependency | [Exterior estimate](Yin_C_F0502_v1.md#ordinary) | Stacked bound on the erased set. |
| dependency | [Repeated columns](Yin_C_F0417_v2.md#flat) | Individual covariance lower bound with general drift. |
| dependency | [Input laws](Yin_C_F0397_v1.md#weak) | High singular counts on old submatrices. |
| dependency | [Cross rows](Yin_C_F0399_v1.md#cross) | Real covariance comparison, conditional couplings and Gaussian lower tails. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform erasure under changes of inputs. |
| dependency | [Amplification](Yin_C_F0424_v1.md#amplification) | Equality subspaces for the adjoint. |
| dependency | [Polynomial zeros](Yin_C_F0539_v1.md#cross) | Moving to zeros, old linear images and cross net costs. |
| dependency | [Volume](Yin_C_F0539_v1.md#volume) | Affine image bound for disjoint polynomial constraints. |
| dependency | [Real covariances](Yin_C_F0539_v1.md#gaussian) | Gaussian rows of arbitrary real rank. |
| dependency | [Measurability](Yin_C_F0539_v1.md#area) | Simultaneous measurable tests. |
| dependency | [Specialization](Yin_C_F0424_v1.md#flag) | Common generic signs. |
| review | [Independent review](../audits/reviews/Yin_R_F0564_v1.md#finding) | Independent review of joint polynomial observations outside simultaneous signed transpose symmetry. |
