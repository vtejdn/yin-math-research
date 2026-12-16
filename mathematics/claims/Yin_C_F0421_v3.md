---
author: Yin
---

# Relative alignment and the last singular loss with singular drift

<a id="statement"></a>
## The signed ratio at the achieved precision

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/N\), (L-off) and (D-trunc) in all colors.
Let
\[
         M=D\otimes1_N+\sum_{j=1}^g B_j\otimes W_j
\]
have coefficients in a compact family satisfying [strict expansion](Yin_C_F0424_v1.md#statement), \(q\) channels and a fixed set of active letters reindexed as \(1,\ldots,g\), \(g\ge1\), with active norms bounded below.
The coefficients may be fixed Borel functions of a uniform level on a fixed bounded Borel patch of positive area, independent of the arrays.
Assume
\[
     d_N(\sigma)\to0,\quad K_0=S D,\quad K_j=S B_j,\qquad
           K_0^{\mathsf T}=\tau K_0,\quad K_j^{\mathsf T}=\tau\sigma_j K_j
                                                                         \tag{1}
\]
for fixed signs \(\sigma,\tau\), in the distance convention of the strict expansion statement.
Require \(S,S^{-1}\) bounded and Borel in the same level.
There is no prescribed transpose sign for \(S\) itself.
Assume the [basis and subsystem bounds](#basis) below.

Assume for some fixed \(n_0\) that all physical principal restrictions on at least \(n_0\) sites are invertible almost surely at the independent level.
Take an [ordinary elimination](Yin_C_F0417_v2.md#statement) \(T_0\) independent jointly with the inputs of that level, with initial sites including the first \(n_0\) sites and every site with some diagonal above one in modulus.
Other colors may be included in the preparation with coefficient zero.
Use the indicated spread and restoration conclusions, also for any new elimination \(T\) used below with the same initial requirements.
Write
\[
      L(T)=M_{O,O}-M_{O,T}M_{T,T}^{-1}M_{T,O},\qquad
             O=T^c,\qquad t(T)=s_1(L(T)),
\]
with value one for the least singular value on an empty ordinary square or a null failure.

Fix \(b>0,\ 0<\epsilon<b/4\).
Suppose on a subsequence there are events of probability bounded below positively with \(t(T_0)\le e^{-bN}\).
Other variables may enter these events.
Then \(\tau=-1\).
Moreover on a further subsequence there is a second choice \(T\), independent jointly with the inputs of the level, with the following property on subevents still of probability bounded below positively.
Use a deterministic diagonal unitary \(\widehat U\) on the physical sites, real shifts \(d_j\) determined by the input diagonals and deterministic data alone and tending to zero in probability, and the [rational formula](#basis) \(C\).
Put
\[
             A=C\widehat U_O^* L(T)\widehat U_O,\qquad
             k=\min(q|T|,q|O|),\qquad d=q|O|.
\]
With the [ratio for both parities](Yin_C_F0422_v2.md#statement) we have
\[
         e^{-\epsilon N}t(T_0)\le\rho(A,k)\le e^{\epsilon N}t(T_0).      \tag{2}
\]
The construction may use the joint law of the threshold below, and uses no realized value of the spectral parameter in the choices of sites, gauge or shifts.
The assertion allows odd \(q\).

<a id="basis"></a>
## Channel choices

Fix a basis \(P\) of \(q\) columns of the horizontal stack of the \(K_j,\ j\ge1\), with \(P,P^{-1}\) bounded.
For \(K_j'=P^{-1}K_jP^{-\mathsf T}\), require each nonzero entry of any \(K_j'\), including \(j=0\), bounded below positively in modulus.
Let
\[
               D_1=K_0+\sum_j d_j K_j,\qquad
           \widetilde D_1=K_0+\sum_j\sigma_j d_j K_j .
\]
Take a fixed choice of \(2q^2-1\) scalar equations in
\[
                   K_j R_*=G_* K_j,\qquad
                   D_1 R_*=G_*\widetilde D_1                           \tag{3}
\]
which together with \((R_*)_{11}=1\) give an invertible system with uniformly bounded inverse at zero shifts.
For small shifts solve this square system, then average the pair with \((G_*^{\mathsf T},R_*^{\mathsf T})\), writing \(R_*,G_*\) for the result.
Set
\[
                                C=G_*^{-1} S .                         \tag{4}
\]
Use \(C=S\) outside the chosen small-shift bounds in probability tests.
For small shifts (4) is rational in \(K_0,K_j,S,d_j\), and \(C,C^{-1}\) are uniformly bounded since both solution matrices tend uniformly to the identity as the shifts tend to zero.

These choices are possible on a countable exhaustion.
The joint noise margins give the basis, and the [pair argument](Yin_C_F0424_v1.md#pairs) for the tuple \((K_0,K_1,\ldots,K_g)\) gives the scalar kernel of the equations at zero shifts.
Indeed this tuple satisfies strict expansion since \(S\) is invertible.
One can fix the two finite selections and positive lower margins by countable Borel tests.
For coefficients and \(S\) over a fixed finite extension of \(\mathbb C(w)\) that specialize with (1) and strict expansion on all sheets off finitely many points, one can use **one** choice over the field.
A nonzero determinant at any regular point is nonzero in the field.
The [zero test](Yin_C_F0423_v1.md#curve) gives the required bounds above every compact set after excluding the finitely many additional zeros and poles of the determinants and nonzero entries.

<a id="preparation"></a>
## Two ordinary sets and one conditional median

Write \(O_*(u)\) for errors of norm at most \(u e^{o(N)}\), allowing deterministic rates and finite products of subexponential factors.
Use the threshold
\[
                     \theta=t(T_0)e^{\epsilon N/2},\qquad a=b/2 .
\]
Follow the [preparation for a random threshold](Yin_C_F0421_v2.md#preparation).
The [common space and shift theorem](Yin_C_F0412_v2.md#statement) uses only the active \(K_j\) for \(j\ge1\) with bounded norms above and below, and permits the joint law of this \(\theta\).
Include its deterministic exceptional set in the initial sites.
Include the same hatted subspace, endpoint set and square of the deterministic gauge in the [extra lists](Yin_C_F0419_v1.md#statement) for the new choice \(T\), with the strict-drift extensions from the ordinary elimination.
These lists use only deterministic data, the diagonals and individual edge tests for membership at reserved rows.
In particular neither \(\theta\) nor the observed \(T_0\) has to be revealed in the new construction.

For any two such choices one has
\[
       N^{-1}\big(\log^-t(T)-\log^-t(T_0)\big)\to0
                                          \quad\text{in probability}. \tag{5}
\]
Indeed [the inverse comparison](Yin_C_F0418_v3.md#intersection) applies directly.
The inverse Schur complements agree on the common ordinary restriction by invertibility, the remaining inverse after the bottom term has norm at most \(e^{o(N)}\) in probability by the second index, and both vectors retain mass \(e^{-o(N)}\) there by spread.
The latter two properties are the [ordinary estimates with drift](Yin_C_F0417_v2.md#spread).
At an exponentially small value the compressed bottom term therefore supplies a reciprocal lower bound within subexponential factors.
Interchanging the choices proves (5), also without (1).

Choose two deterministic ordinary sites as in [the preparation for fresh rows](Yin_C_F0418_v2.md#preparation).
This uses the deletion list costs of the identity-multiplier enlargement, good defect rows for the minimizing phases in (1), and the additional trace cost of the [full correction space](Yin_C_F0421_v2.md#ordinary) \(\mathcal D\) formed with the current common space and gauge.
It is conjugation invariant and has dimension \(o_{\mathbb P}(N)\), by the same formula there with the \(q\)-channel factor.
Thus by trace averaging the sites erase squared Hilbert–Schmidt norm \(o(1)\) in probability from an orthonormal frame of that space.
They avoid the reserved and eliminated sites outside vanishing probability.
The additional deterministic diagonal conjugation using the first active color changes no frame costs.
It gives the [median phases](Yin_C_F0406_v4.md#phase) \(p_{ij}\) with \(p_{i1}=1\), \(\sum_{i,j}|p_{ij}-1|^2=o(N)\) and signed mean squared discrepancy \(o(N)\) of the zero-diagonal parts.
Use primes for the resulting combined gauge \(U\), unitarily conjugating the physical inputs.

Take the conditional experiment with this pair and put \(I=O\) minus the two sites.
Use \(M_0\) for the original principal pencil on the \(n=N-2\) old sites including \(T\), in the primed gauge.
Let \(F_0\) be the old principal matrix of the bounded enlargement in that gauge and \(\widehat F\) its restoration.
The [conditional median argument](Yin_C_F0418_v3.md#selection) applies with the following inputs.

* By (5) we may impose \(t(T)=t(T_0)e^{o(N)}\) on the given events after discarding vanishing probability.
  Thus \(t(T)\le e^{-bN/2}\) there.
  Retain frozen data on which the conditional probability of the events stays bounded below positively, including the old second-index and spread estimates with their required fixed-prefix and countable tests.
* The [old normalization and probe setting](Yin_C_F0417_v2.md#signed) gives both ordinary inverse-polynomial norm retention and a cap with positive covariance margin after a separate subexponential normalization on the old sites.
  These tests use the original equations extended through \(T\), with no bound on the extended entries there.
  The fresh experiment still uses second moments \(1/N\).
  When a test on the original old inputs uses \(1/n\), apply the reciprocal real rescaling in the old normalization proof.
* Let \(t_*\) be a conditional median of \(t(T)\) on the retained event given the frozen data.
  It is positive.
  The conditional probability before imposing that event of \(s_1(\widehat F)\le t_*\) is bounded below positively by lifting the half below or equal to the median.
  Keep the half of the event above or equal to the median.
  The conditional law used in the [relative two-site test](Yin_C_F0407_v2.md#statement) still has all the independent fresh edges, with the drift entering the frozen internal block only.
  Consequently \(s_1(F_0)=O_*(t_*)\), and the \(q+1\) probe columns have least singular value \(O_*(t_*)\) with probe probability tending to one.
  As in the median argument these bounds hold uniformly after imposing sufficiently slow deterministic rates, since otherwise some sequence of frozen data would violate a fixed-exponent test.

All tests in the ambient law of the inputs and coefficients may be imposed by discarding vanishing probability after these restrictions.
The events involving other variables are used only for conditional probability and intersection.
The subevents still have probability bounded below positively.

<a id="rows"></a>
## Applying the row constraints with two different channel maps

Correct the bottom right and left vectors of \(F_0\) and extend them through \(T\) to \(Y',W'\), respectively, as in [the ordinary correction](Yin_C_F0417_v1.md#adjust) with the drift change proved above.
Set
\[
       y=Y',\quad z=S^{-\mathsf T}\bar W',\qquad
                  A_1=S M_0,\quad U_1=\tau A_1^{\mathsf T}.
\]
In particular \(A_1\) has drift \(K_0\) and so does \(U_1\), by (1).
The two original residuals \(A_1y,U_1z\) are \(O_*(t_*)\), as are those on \(I\) for \(S L(T)'_{I,I}\) and its transpose on \(y_I,z_I\), by the exact eliminated equations.
The ordinary norms are between inverse polynomial and constant bounds.
The corrected probes have the form
\[
                       \binom{\omega K_j y_i}
                               {\sigma_j\bar\omega K_j z_i}
\]
for the weighted difference directions \(\omega\).
Indeed \(B_j^{\mathsf T}S^{\mathsf T}=\tau\sigma_j K_j\), with no transpose restriction on \(S\) alone.
The correction costs \(O_*(t_*)\) in each ordinary probe and the changes of channels are boundedly invertible.

Apply [the relative row argument](Yin_C_F0418_v3.md#rows).
We detail the transfers since \(K_0\) can be singular.

* Both projected bases have subexponential inverse cost with the positive probe probabilities at fixed small exponents used there, by spread, the joint noise margins and the [basis selection](Yin_C_F0407_v1.md#witnesses).
  The volume estimate uses only the two bases, the bounded probes and the \(q+1\) test.
  It gives \(G,G^{-1}\) of subexponential norm and \(\|K_j y_i-p_{ij}G K_j z_i\|=O_*(t_*)\) off \(o(n)\) sites by the same median comparison.
  Define
\[
               T_i=\left(\sum_j K_j^* K_j\right)^{-1}
                           \sum_j p_{ij} K_j^*G K_j .
\]
  Thus \(y_i-T_i z_i=O_*(t_*)\) there.
* The [frozen constraints with drift](Yin_C_F0417_v2.md#frozen) apply to \(M_0^{\mathsf T}\) and \(v=\bar W'/r\) with the subexponential normalization \(1/r\) and fixed cap above.
  Use precisely the two polynomial families in the relative row argument.
  First use \((K_jT_i-p_{ij}G K_j)S^{-\mathsf T}\) set to zero on the exceptional set.
  Its output is \(O_*(t_*)\) by the preceding two estimates and \(S^{-\mathsf T}v=z/r\).
  The rank count implies after adding \(o(n)\) sites to the exceptional set
\[
                       K_jT_i=p_{ij}G K_j+O_*(t_*).                    \tag{6}
\]
* Write \(\mathcal T=\operatorname{diag}_i T_i\).
  For the second family use \(A_c,U_c\) obtained from \(A_1,U_1\) by cutting diagonal inputs above one in modulus.
  On each cell \(J\) of the fixed partition, stack the rows of \(U_c,A_c\mathcal T\), each group projected off the ranges of the corresponding cut and uncut pencil columns on the enlarged exceptional set, and multiply on the right by \(S^{-\mathsf T}\) at all sites.
  Include \(T\) and all cut sites in the exceptional set.
  Its columns vanish identically for each candidate set because the maps \(T_i\) are sitewise.
  The cell partition keeps a positive covariance margin away from the cell by the cap.
  All sets are enumerated and the families use only permitted data, since a row involves only its incident edges and diagonal, and the dependence on \(G\) is linear in the second group.
  On the actual set the two outputs on \(v\) have norm \(O_*(t_*)\) by the original residuals and the vector alignment off that set.
  Indeed the cut and uncut columns agree there, with polynomial norm outside vanishing probability, and contributions on the set are projected out.
  The relative count, removal of the right multiplier, undoing projections of rank \(o(n)\) and multiplying the second group by \(G^{-1}\) give
\[
            \nu_{t_* e^{o(n)}}\binom{(U_c)_{J,:}}
                               {(G^{-1} A_c\mathcal T)_{J,:}}
                                                     \le q|J|+o(n).
\]
  Here \(\nu_t\) counts singular values above \(t\).
  All allowances can use deterministic rates by taking the fixed excess fractions down to zero slowly.
  No bound or prior measurability of the achieved threshold is required.

Replace the off-diagonal blocks of \(G^{-1}A_c\mathcal T\) on old sites \(i,l\) by \(\sum_j p_{lj}(W_j')_{il}K_j\), at rank cost \(o(n)\) on exceptional columns and error \(O_*(t_*)\) elsewhere by (6).
The off-diagonal blocks of \(U_c\) have coefficients \(\sigma_j K_j\) on the reflected entries.
Thus the [stacked row estimate](Yin_C_F0414_v2.md#statement) gives bounded site matrices \(D_i\), with \(\mathcal D_1=\operatorname{diag}_i D_i\), such that
\[
 \begin{split}
           D_i K_j&=p_{ij}K_j+O_*(t_*)\quad\text{off }o(n)\text{ sites},\\
    \nu_{t_*e^{o(n)}}(G^{-1}A_c\mathcal T-\mathcal D_1 U_c)&=o(n).
 \end{split}                                                           \tag{7}
\]
Indeed the signed mean discrepancy and phase requirements hold in the primed gauge, the dual joint margin holds for \(K_j\), and the actual cut pencil products have subexponential norms.
Use a sufficiently fine fixed cell partition for both tests and the reciprocal rescaling as above, returning to the original product by (6).
The estimate allows arbitrary diagonal blocks.

<a id="connectivity"></a>
## A constant channel pair

We extend the [coordinate comparison](Yin_C_F0415_v2.md#coordinates) to drift \(K_0\).
For the basis \(P\) let \(\Lambda_i\) be diagonal, with entry \(\lambda_{ih}=p_{ij}\) when column \(h\) comes from \(K_j\).
On the good sites (7) gives \(D_i=P\Lambda_i P^{-1}+O_*(t_*)\) and by the transpose sign \(K_j D_i^{\mathsf T}=p_{ij}K_j+O_*(t_*)\).
Both \(D_i\) and \(D_i^{-1}\) are bounded there.
Also \(T_i,T_i^{-1}\) have subexponential norms by (6) with the stacked noise kernel margin and the bounds on \(G^{\pm1}\).
For example on any unit vector, the stacked norm of the right sides in (6) is bounded below by \(e^{-o(n)}\), since \(t_*\) has a fixed exponential upper bound.
It follows by the same margin that for one fixed good product \(T_*=T_iD_i^{-\mathsf T}\) we have
\[
                  T_l=T_*D_l^{\mathsf T}+O_*(t_*)\quad
                          \text{on every good site }l .
\]
Indeed multiplying the products by each \(K_j\) on the left gives \(G K_j+O_*(t_*)\).

In (7) restrict to good sites and use channel congruence by \(P^{-1}\) as in the basis choice.
Set \(B=G^{-1}K_0 T_*\) and \(B'=P^{-1}B P^{-\mathsf T}\).
If every \((K_j')_{hl}=0\) for \(j\ge1\), the test on output channel \(h\) and input channel \(l\) reduces, up to \(O_*(t_*)\), to a diagonal test with entries
\[
                        B'_{hl}\lambda_{il}-\lambda_{ih}(K_0')_{hl}.
\]
Indeed all noise terms after (6)–(7) are linear combinations of the \(K_j'\), including on the diagonal.
Every error multiplied by a cut input or a channel map costs at most a subexponential factor.
Thus these diagonal entries are \(O_*(t_*)\) off \(o(n)\) further sites, simultaneously for all such \(h,l\).

Join indices linked by a nonzero entry of some \(K_j'\), including \(K_0'\).
The graph is connected.
Indeed otherwise the span of a proper nonempty component is mapped into itself by every transformed coefficient, contrary to strict expansion, which is preserved under separate invertible left and right changes.
For a good reference site \(r\) compare \(u_h=\lambda_{ih}/\lambda_{rh}\) at a remaining site \(i\).
On a noise edge both diagonal phases agree with the same \(p_{ij}\) up to \(O_*(t_*)\) by the two equations for \(D_i\), the congruence and the positive entry margins.
On a drift-only edge subtract the reference diagonal test times \(u_l\) from the test at \(i\).
This gives \((u_h-u_l)\lambda_{rh}(K_0')_{hl}=O_*(t_*)\).
Consequently all \(u_h\) agree at this precision.
At a nonzero entry of \(K_1'\), possibly diagonal, \(p_{i1}=p_{r1}=1\), so all \(u_h=1+O_*(t_*)\).
This is the [connected index argument](Yin_C_F0415_v2.md#connectivity) without a drift inverse.

Put \(R=T_r,\ G_1=G D_r\).
Thus \(T_i=R+O_*(t_*)\), \(D_i=D_r+O_*(t_*)\) on the remaining sites.
Replace both site maps by their constant values in (7), at rank cost \(o(n)\) and error \(O_*(t_*)\).
Using \(K_j R=G_1 K_j+O_*(t_*)\) from (6)–(7) and multiplying on the left by \(D_r^{-1}\), we obtain
\[
 \begin{split}
      \|\pi_{I\setminus F}(y-Rz)\|+\max_j\|K_jR-G_1K_j\|&=O_*(t_*),\\
      \nu_{t_*e^{o(n)}}\left((G_1^{-1}K_0 R-K_0)\otimes1_N+
                 \sum_j K_j\otimes(W'_j-\sigma_j W_j'{}^{\mathsf T})\right)
                                                          &=o(N)
 \end{split}                                                           \tag{8}
\]
with \(|F|=o(n)\).
Restoring the cut diagonals and the two sites here costs rank \(O(q|T|+q)\).
The vector bound uses only the ordinary norms.
Normalize \(y_I,z_I\) together by \(\|y_I\|^{-1}\), and henceforth use \(y,z\) for the normalized ordinary restrictions.
On the retained events \(t_*e^{o(N)}\le t(T)e^{o(N)}\le\theta\) for all the finitely many costs by (5) and the definition of \(\theta\).

<a id="alignment"></a>
## Gauge and rational channel formula

Apply the common space and shift theorem at \(\theta\) using (8).
We have \(\theta\le e^{-aN}\), and its constant test uses \(H=G_1^{-1}K_0R-K_0\).
Its first shift bound gives
\[
                         D_1 R-G_1\widetilde D_1=O_*(\theta)
\]
by the noise estimates in (8).
Therefore the [square-system argument](Yin_C_F0421_v2.md#preparation) works for (3).
Explicitly \((R,G_1)\) differs by \(O_*(\theta)\) from \(R_{11}\) times the normalized solution before averaging.
The scalar and its reciprocal have subexponential bounds by invertibility of \(R\) with that cost.
The unaveraged solution then satisfies all equations with error \(O_*(\theta)\), as does its transposed interchange by \(D_1^{\mathsf T}=\tau\widetilde D_1\) and the signs in (1).
By the same square inverse the interchange agrees with a multiple of the solution at that precision.
The multiple tends to one and its square differs from one by \(O_*(\theta)\), by applying the interchange twice.
Hence averaging changes the pair by \(O_*(\theta)\).

Let \(\Gamma=\widehat U^* U\).
The gauge conclusion gives \(\Gamma_{ii}^2=\lambda+O_*(\theta)\) off \(o(N)\) sites for a unit scalar \(\lambda\).
Use \(\widehat y=\Gamma y,\ z_0=G_*^{\mathsf T}R_{11}\lambda\bar\Gamma z\).
With hats on matrices denoting conjugation by \(\widehat U\) on sites, (4), (8) and the two ordinary residuals give
\[
     \|C\widehat L_{I,I}\widehat y\|+
     \|(C\widehat L_{I,I})^{\mathsf T}z_0\|+
            \|\pi_{I\setminus F}(\widehat y-z_0)\|=O_*(\theta),           \tag{9}
\]
enlarging \(F\) by the exceptional sites.
Here \(L=L(T)\).
Only the vector alignment uses the approximation \(R=R_{11} G_*^{\mathsf T}+O_*(\theta)\).
The residuals are transformed by exact multiplication, with no norm cost for the Schur complement.

Write \(P_1=C\widehat M_{O,O},\ P_0=(P_1+\tau P_1^{\mathsf T})/2\).
The approximate equations (3) give
\[
 P_1-P_0=
     \tfrac12 G_*^{-1}\sum_j K_j\otimes
       (\widehat W_j-\sigma_j\widehat W_j^{\mathsf T}
                            -(1-\sigma_j)d_j1_N)_{O,O}+O_*(\theta).    \tag{10}
\]
Indeed \(K_jR_*^{-1}=G_*^{-1} K_j+O_*(\theta)\) and
\(K_0 R_*^{-1}=G_*^{-1}(K_0+\sum_j(1-\sigma_j)d_j K_j)+O_*(\theta)\).
Insert these in \(\tau P_1^{\mathsf T}\) using \(R_*=G_*^{\mathsf T}\).
The inputs on \(O\) have polynomial norm outside vanishing probability by the diagonal cutoff and the off-diagonal second moments.

Use [the ordinary square construction](Yin_C_F0421_v2.md#ordinary) on (10).
It depends only on the defect formula there.
In detail the medians with true values on marked edges and the actual diagonals give an expression within \(O_*(\theta)\) since the recording cutoff is at most \(N^{12}\theta\).
The common space estimate projects this sum into \(\mathcal D\) on the left with error \(O_*(\theta)\).
The same holds on the right by the transpose sign of \(P_1-P_0\) and conjugation invariance.
Project the recorded expression on both sides to get \(R_0\) of polynomial norm.
Thus
\[
              C\widehat L=P_0+H_0+E,\qquad
     H_0=R_0-C\widehat M_{O,T}\widehat M_{T,T}^{-1}\widehat M_{T,O},
                             \qquad E=O_*(\theta).
\]
Both ranges of \(H_0,H_0^*\) lie in \(\mathcal D\).
They use the [permitted records](Yin_C_F0420_v1.md#data) and revealed data, since the nondefault edge endpoints are among the prepared sites, and the space, cutoff and recorded expression do not use the observed threshold.

On \(I\), (9) puts \(\widehat M_{I,I}(\widehat y-z_0)\) within \(O_*(\theta)\) of the restricted output space \(\mathcal D_I=\pi_I\mathcal D\), by the sign of \(P_0\), the two ranges, bounded inversion of \(C\) and the subexponential norm of \(z_0\).
Thus \(\|\widehat y-z_0\|=O_*(\theta)\).
Indeed on a violation by a factor \(e^{\delta N}\) divide by the norm of the difference.
The unit vector then has residual at most \(e^{-\delta N/2}\) modulo the output space and norm at most that amount off \(F\), contrary to extended spread with detection exponent \(\delta/4\).
Use each fixed positive \(\delta\) and let it decrease sufficiently slowly.
This argument uses [the strict spread conclusion](Yin_C_F0417_v2.md#statement), after pulling the hatted output space back by the deterministic gauge as in its preparation.

<a id="parity"></a>
## The parity of the ordinary size plus the vertical dimension

Use [the recorded graph test with drift](Yin_C_F0417_v2.md#records) on \(I\) with \(P_0,H_0\) restricted there.
The two deleted sites may be frozen with their incident edges in these tests as in [the tests after deletion](Yin_C_F0421_v1.md#extension).
The spread statement permits these deletions and the later unrecorded edges have their original independent laws in the default-record experiment.
The vector pair just obtained satisfies the two residual tests there to \(O_*(\theta)\) and agrees within \(O_*(\theta)\), using (9) and the sign of \(P_0\).
The unrestricted errors on \(I\) have fixed exponential decay on the event since \(a>0\).
This excludes \(\tau=1\).
For \(\tau=-1\), let \(\mathcal G\) be the graph of the restricted correction on \(\mathcal D_I\) and
\[
                     \delta_0=\|\pi_{\mathcal G}J|_{\mathcal G}\|,
                              \qquad J(x,v)=(\bar v,\bar x).
\]
At exponent \(a/2\) the test gives \(\delta_0\le e^{-aN/8}\) and an isotropic polar modification of the full graph with vertical dimension \(h_0\) satisfying \(q|I|+h_0\) odd.
Since two sites were deleted, \(d+h_0\) is odd.

For completeness the [relative pairing argument](Yin_C_F0421_v2.md#pairing) now gives \(\delta_0=O_*(\theta)\) regardless of the parity of \(q\).
On a violation \(\delta_0>\theta e^{\delta N}\) for fixed \(\delta>0\), choose the cutoff \(\xi=\min(e^{-aN/8},\delta_0/2)\) from the **recorded** graph.
Its pairing space of singular values at most \(\xi\) is proper.
The pair \((\widehat y,-(P_0)_{I,I}\widehat y)\) has subexponential norm and is within \(O_*(\theta)\) of both required graphs by (9) and the full vector comparison, testing them at their respective inputs.
The [projection and bounded border argument](Yin_C_F0420_v1.md#relation) projects the correction component to the small pairing space at cost \(O_*(\theta)/\xi\), followed by polar modification at cost \(O(\xi)e^{o(N)}\).
Both costs are exponentially small since \(\theta/\xi\le e^{-7aN/8}+2e^{-\delta N}\).
The [extension of a proper space](Yin_C_F0420_v1.md#extension) allows either vertical parity.
Choose the parity making \(q|I|\) plus that dimension even.
The resulting bounded skew border has an exponentially small first value, excluded by the recorded test.
This proves the claimed relative bound, including \(\delta_0=0\).

Hence the full polar frame is within \(O_*(\theta)\) of the graph frame with the parity already obtained.
Extend by zero on \(\mathcal D_I^\perp\).
Use the [real change for the restriction](Yin_C_F0418_v2.md#return) and the frame erasure imposed before conditioning.
The restriction from \(\mathcal D\) to \(\mathcal D_I\) has least singular value at least \(1/2\) with probability tending to one.
Extending the restricted relation to the full ordinary set and undoing this real change preserve vertical dimension and cost only bounded factors.
Adding \(P_0\) by a skew shear and adding \(E\) as in the relative pairing argument thus put the graph of \(A\) within \(O_*(\theta)\) of an isotropic relation with \(d+h_0\) odd.
The ordinary part of \(A\) has polynomial norm and the Schur correction has rank at most \(k\).
Apply [both signed ratio inequalities](Yin_C_F0422_v2.md#statement) to get
\[
                   e^{-o(N)}\min(1,t(T))\le\rho(A,k)
                                                   \le\theta e^{o(N)}
\]
by bounded invertibility of \(C\).
Together with (5) on the retained events and the choice of \(\theta\) this proves (2).

## Current assessment

[Selected decision](#decision-drift-reviewed)

## Assessment history

### Decision drift-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:46 |
| status | open |
| reason | The drift multiplied by the signed form replaces the form in the rank and channel equations. The two sites preserve the parity of the ordinary dimension, so either sign of the output determinant is allowed. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative loss](#statement) | Both signs, precise relative comparison and common choices independent of the level. |
| argument | [Channel choices](#basis) | Full proof beginning with the basis and square system. |
| support | [Independent choices](#preparation) | Inverse comparison, gauge lists, fresh rows and the conditional median. |
| support | [Row constraints](#rows) | Two polynomial families and the simultaneous comparison. |
| support | [Constant pair](#connectivity) | Drift-only edges and rank estimates on the original inputs. |
| support | [Alignment](#alignment) | Relative errors in the two residuals and the recorded graph. |
| support | [Parity](#parity) | Full polar space, both possible ordinary parities and the signed ratio. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry laws and both truncation conditions. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Strict tuples, sign convention, distance and kernel margins. |
| dependency | [Ordinary elimination](Yin_C_F0417_v2.md#statement) | Elimination, ordinary estimates and extended lists with arbitrary drift. |
| dependency | [Ratio for both parities](Yin_C_F0422_v2.md#statement) | Numerator signs and both estimates for either parity. |
| dependency | [Pair argument](Yin_C_F0424_v1.md#pairs) | Scalar kernel on the channel pair at zero shifts. |
| dependency | [Zero test](Yin_C_F0423_v1.md#curve) | Global choices on the algebraic surface. |
| dependency | [Preparation for a random threshold](Yin_C_F0421_v2.md#preparation) | Preparation and normalized square-system argument. |
| dependency | [Common space and shift theorem](Yin_C_F0412_v2.md#statement) | Random threshold, gauge, recorded defects, shifts and relative estimates. |
| dependency | [Extra lists](Yin_C_F0419_v1.md#statement) | Membership data and physical spaces. |
| dependency | [The inverse comparison](Yin_C_F0418_v3.md#intersection) | Shared inverse compression and two independent choices. |
| dependency | [Ordinary estimates with drift](Yin_C_F0417_v2.md#spread) | Second index and ordinary spread for the comparison. |
| dependency | [The preparation for fresh rows](Yin_C_F0418_v2.md#preparation) | Low trace costs and placement of the fresh pair. |
| dependency | [Full correction space](Yin_C_F0421_v2.md#ordinary) | Formula for the space on all ordinary sites and the recorded expression. |
| dependency | [Median phases](Yin_C_F0406_v4.md#phase) | Deterministic phases after two conjugations. |
| dependency | [Conditional median argument](Yin_C_F0418_v3.md#selection) | Conditioning, joint event and half above the median. |
| dependency | [Old normalization and probe setting](Yin_C_F0417_v2.md#signed) | Original old equations and admissible normalizations. |
| dependency | [Relative two-site test](Yin_C_F0407_v2.md#statement) | Threshold precision of one old value and the probe columns. |
| dependency | [The ordinary correction](Yin_C_F0417_v1.md#adjust) | Ordinary vector correction linear in the residual. |
| dependency | [The relative row argument](Yin_C_F0418_v3.md#rows) | Probe recovery and the two polynomial families. |
| dependency | [Basis selection](Yin_C_F0407_v1.md#witnesses) | Both projected bases from spread and the weighted law. |
| dependency | [Frozen constraints with drift](Yin_C_F0417_v2.md#frozen) | Relative constraints for the transpose with this drift. |
| dependency | [Stacked row estimate](Yin_C_F0414_v2.md#statement) | Simultaneous conclusion at the random threshold. |
| dependency | [Coordinate comparison](Yin_C_F0415_v2.md#coordinates) | Site products and equations on entries absent from the noise. |
| dependency | [Connected index argument](Yin_C_F0415_v2.md#connectivity) | Propagation through the support graph. |
| dependency | [Permitted records](Yin_C_F0420_v1.md#data) | Endpoint restrictions and measurability of the graph. |
| dependency | [The recorded graph test with drift](Yin_C_F0417_v2.md#records) | Common pair and transpose tests with arbitrary drift. |
| dependency | [The tests after deletion](Yin_C_F0421_v1.md#extension) | Tests after a bounded deterministic deletion. |
| dependency | [Relative pairing argument](Yin_C_F0421_v2.md#pairing) | Adaptive cutoff, Gram comparison and shear. |
| dependency | [Projection and bounded border argument](Yin_C_F0420_v1.md#relation) | Projection to a pairing space and bounded realization. |
| dependency | [Extension of a proper space](Yin_C_F0420_v1.md#extension) | Isotropic extension with a spare direction. |
| dependency | [Real change for the restriction](Yin_C_F0418_v2.md#return) | Return to the full ordinary set preserving vertical dimension. |

### Decision drift-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:53 |
| status | proved |
| reason | The channel system uses the signed drift even when that matrix has kernel. Independent inspection verifies the two-site comparisons, projection errors and parity of the ordinary plus vertical dimension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Relative loss](#statement) | Both signs, precise relative comparison and common choices independent of the level. |
| argument | [Channel choices](#basis) | Full proof beginning with the basis and square system. |
| support | [Independent choices](#preparation) | Inverse comparison, gauge lists, fresh rows and the conditional median. |
| support | [Row constraints](#rows) | Two polynomial families and the simultaneous comparison. |
| support | [Constant pair](#connectivity) | Drift-only edges and rank estimates on the original inputs. |
| support | [Alignment](#alignment) | Relative errors in the two residuals and the recorded graph. |
| support | [Parity](#parity) | Full polar space, both possible ordinary parities and the signed ratio. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry laws and both truncation conditions. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Strict tuples, sign convention, distance and kernel margins. |
| dependency | [Ordinary elimination](Yin_C_F0417_v2.md#statement) | Elimination, ordinary estimates and extended lists with arbitrary drift. |
| dependency | [Ratio for both parities](Yin_C_F0422_v2.md#statement) | Numerator signs and both estimates for either parity. |
| dependency | [Pair argument](Yin_C_F0424_v1.md#pairs) | Scalar kernel on the channel pair at zero shifts. |
| dependency | [Zero test](Yin_C_F0423_v1.md#curve) | Global choices on the algebraic surface. |
| dependency | [Preparation for a random threshold](Yin_C_F0421_v2.md#preparation) | Preparation and normalized square-system argument. |
| dependency | [Common space and shift theorem](Yin_C_F0412_v2.md#statement) | Random threshold, gauge, recorded defects, shifts and relative estimates. |
| dependency | [Extra lists](Yin_C_F0419_v1.md#statement) | Membership data and physical spaces. |
| dependency | [The inverse comparison](Yin_C_F0418_v3.md#intersection) | Shared inverse compression and two independent choices. |
| dependency | [Ordinary estimates with drift](Yin_C_F0417_v2.md#spread) | Second index and ordinary spread for the comparison. |
| dependency | [The preparation for fresh rows](Yin_C_F0418_v2.md#preparation) | Low trace costs and placement of the fresh pair. |
| dependency | [Full correction space](Yin_C_F0421_v2.md#ordinary) | Formula for the space on all ordinary sites and the recorded expression. |
| dependency | [Median phases](Yin_C_F0406_v4.md#phase) | Deterministic phases after two conjugations. |
| dependency | [Conditional median argument](Yin_C_F0418_v3.md#selection) | Conditioning, joint event and half above the median. |
| dependency | [Old normalization and probe setting](Yin_C_F0417_v2.md#signed) | Original old equations and admissible normalizations. |
| dependency | [Relative two-site test](Yin_C_F0407_v2.md#statement) | Threshold precision of one old value and the probe columns. |
| dependency | [The ordinary correction](Yin_C_F0417_v1.md#adjust) | Ordinary vector correction linear in the residual. |
| dependency | [The relative row argument](Yin_C_F0418_v3.md#rows) | Probe recovery and the two polynomial families. |
| dependency | [Basis selection](Yin_C_F0407_v1.md#witnesses) | Both projected bases from spread and the weighted law. |
| dependency | [Frozen constraints with drift](Yin_C_F0417_v2.md#frozen) | Relative constraints for the transpose with this drift. |
| dependency | [Stacked row estimate](Yin_C_F0414_v2.md#statement) | Simultaneous conclusion at the random threshold. |
| dependency | [Coordinate comparison](Yin_C_F0415_v2.md#coordinates) | Site products and equations on entries absent from the noise. |
| dependency | [Connected index argument](Yin_C_F0415_v2.md#connectivity) | Propagation through the support graph. |
| dependency | [Permitted records](Yin_C_F0420_v1.md#data) | Endpoint restrictions and measurability of the graph. |
| dependency | [The recorded graph test with drift](Yin_C_F0417_v2.md#records) | Common pair and transpose tests with arbitrary drift. |
| dependency | [The tests after deletion](Yin_C_F0421_v1.md#extension) | Tests after a bounded deterministic deletion. |
| dependency | [Relative pairing argument](Yin_C_F0421_v2.md#pairing) | Adaptive cutoff, Gram comparison and shear. |
| dependency | [Projection and bounded border argument](Yin_C_F0420_v1.md#relation) | Projection to a pairing space and bounded realization. |
| dependency | [Extension of a proper space](Yin_C_F0420_v1.md#extension) | Isotropic extension with a spare direction. |
| dependency | [Real change for the restriction](Yin_C_F0418_v2.md#return) | Return to the full ordinary set preserving vertical dimension. |
| review | [Independent review](../audits/reviews/Yin_R_F0425_v3.md#finding) | Relative estimate and symmetric exclusion for strictly expanding blocks of either parity, on the stated subsequences and events. |
