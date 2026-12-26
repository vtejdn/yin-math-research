---
author: Yin
---

# Lifting a numerical skew test of a scalar Schur complement to all channels

<a id="statement"></a>
## A fixed regular evaluation

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
Fix a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) of \(q\)-square matrices \(K_0,\ldots,K_g\) with all \(K_j\ne0\) for \(j\ge1\).
Assume
\[
  K_d=e_1e_1^{\mathsf T},\quad K_0^{\mathsf T}=-K_0,\quad
       K_j^{\mathsf T}=-\sigma_j K_j,\qquad
           \sigma_j\in\{1,-1\},\quad
      \sum_j\mathbb E\|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2
                                                           =o(n),       \tag{1}
\]
where the circle removes the diagonal and color sums use \(j\ge1\).
In particular \(\sigma_d=-1\).
Write
\[
    P=I_n\otimes K_0+\sum_j W_j\otimes K_j
       =\begin{pmatrix}A&b\\ c&D\end{pmatrix},\qquad
        P'=-P^{\mathsf T},\qquad S=A-bD^\dagger c .
\]
Use all first coordinates in the first block, the Moore–Penrose inverse and the empty auxiliary convention.

For every fixed \(a>0\), almost surely the following holds along every subsequence of sample sizes.
Suppose \(0<\theta\le e^{-a n}\), possibly chosen on the sample at each size, and
\[
                        \nu_\theta(S+S^{\mathsf T})=o(n),              \tag{2}
\]
where \(\nu_u\) counts singular values strictly above \(u\).
Then there are invertible \(q\)-square \(R,G_1\) of norms and inverse norms \(e^{o(n)}\) such that
\[
 \begin{split}
 \|G_1 e_1-e_1\|+\|e_1^{\mathsf T}R-e_1^{\mathsf T}\|
              +\max_j\|K_j R-G_1 K_j\|&\le\theta e^{o(n)},\\
 \nu_{\theta e^{o(n)}}\left(
       I_n\otimes(G_1^{-1}K_0R-K_0)
       +\sum_j(W_j-\sigma_j W_j^{\mathsf T})\otimes K_j\right)&=o(n).
 \end{split}                                                          \tag{3}
\]
The exponents in this conclusion allow any positive fixed tolerance times \(n\), eventually, with the exceptional rank fraction tending to zero.
There is no lower restriction on the positive threshold.
This is a numerical statement at a fixed tuple for the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The conclusion permits a change of drift.
It makes no assertion that the fitted matrices are independent of the level if the tuple is evaluated at several levels.

<a id="argument"></a>
## Rank errors and probability conventions

For \(q=1\) use \(R=G_1=1\) in (2), so take \(q\ge2\).
Use \(E\simeq F\) to mean that their difference is a sum of rank \(o(n)\) and norm at most \(\theta e^{o(n)}\).
This permits addition and multiplication on either side by matrices of norm \(e^{o(n)}\), a fixed number of times.
We can compare several realizations by first taking the largest of their thresholds.
At a prescribed error tolerance we use a rank allowance \(\delta n\) and a norm allowance \(\theta e^{\delta n}\).
Every use of the asymptotic notation with a fixed number of operations can be made with these tolerances by taking the input tolerances sufficiently small.

Here are details on the simultaneous probability convention in the proof.
A conclusion under (2) along all subsequences is equivalent on a path to the following for each positive rational output tolerance.
There is a positive input rank fraction such that eventually every parameter satisfying the fixed exponential bound and the input count at this fraction satisfies the conclusion at the output tolerance.
Indeed otherwise one can take a subsequence at fractions \(1/j\), and the reverse follows by decreasing tolerances.
If the asserted pathwise implication fails with positive probability, fix a failed output tolerance and take successive deterministic finite intervals on which, on this event except for probability \(2^{-j}\), some failure occurs at input rank fraction \(1/j\).
This gives a deterministic sequence of input rank bounds \(r_n=o(n)\) witnessing infinitely many failures with positive probability.
It therefore suffices to prove the assertion for each prescribed deterministic input bound \(r_n\), simultaneously over all thresholds meeting it.
When this is proved, intersect the fixed output tests and take the tolerances to zero.

For these prescribed bounds one may impose further good tests holding eventually almost surely.
All such tests below are single-size events.
If a sequence of positive error fractions or normalized log losses tends to zero almost surely, choose a deterministic sequence tending to zero sufficiently slowly to dominate it eventually almost surely, using tail probabilities below \(2^{-j}\) at successive fixed tolerances.
On a subsequence of eligible sizes put the loss zero off eligibility.
For several simultaneous choices of a threshold use the supremum of the required losses on the eligible data, or test rational output tolerances for all choices.
Successive selections in a finite argument use this convention.
All choices at a size can use finite-dimensional Borel tests and selectors by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field), using numerical thresholds as parameters.
For example to select a violating threshold for a prescribed rank count one may take the smallest threshold admitted by that count if positive, since the conclusion weakens as the threshold increases.
If that value is zero test a decreasing countable sequence.
Bounded closed witness conditions can be tested at rational tolerances, or by lexicographic minimization on compact sets.

We will contradict a failure probability at least \(n^{-B_*}\) along a subsequence, for fixed \(B_*>2\), for each required fixed output tolerance on the good tests.
Earlier almost-sure tests are intersected with the alleged failures before making this argument.
They need not have exponentially small failure probabilities.
Independent repetitions on the remaining data are required to lie in the same event, including those earlier tests.
The Jensen lower bounds on their joint probability are then polynomial, so that exponentially small exceptional sets for new independent rectangles can be discarded.
This proves eventual implications by summation.
The same reasoning will be used at intermediate conclusions, which concern selected finite block data at one size only.

Cut diagonal entries of modulus above one to zero, in both orientations.
This costs rank \(o(n)\) almost surely by independent bounded concentration and (D-trunc).
The input norms can be taken polynomially bounded on the cut matrices by the off-diagonal second moments and summation.
For the auxiliary block on the whole size or on a prescribed set of a fixed positive fraction of sites, there is no shrunk space by the [one-coordinate deletion argument](Yin_C_F0548_v1.md#argument).
Its free singular law has no atom at zero by [free finiteness](Yin_C_F0385_v17.md#statement).
On a subset of size \(N\) use the coefficient multiplier \(\sqrt{N/n}\) on the noises after renormalizing to variance \(1/N\).
We use only sets with a positive limiting fraction.
Such restrictions satisfy the same truncation hypotheses, and the varying multiplier converges to a positive constant.
The [weak singular laws](Yin_C_F0397_v1.md#weak) apply, with the change in multiplier tending to zero in singular measure by tightness.
Consequently one can repair the auxiliary matrix to an invertible \(\breve D\) with norm and inverse norm \(e^{o(n)}\) by raising only \(o(n)\) singular values below a sufficiently slowly vanishing deterministic cutoff.
Use the negative transpose for the other orientation.
The inverse of such a repair differs from the original pseudoinverse by rank \(o(n)\), since multiplying their difference by the repaired matrix gives an error of that rank, including the original kernel and the diagonal cut.
This also compares different repairs and justifies using the repaired Schur matrix in (2).
All ordinary estimates below use the cut data and specified repairs.
No absolute size bound on the uncut diagonal entries or the original pseudoinverse is needed.

<a id="rectangle"></a>
## Independent boundary rows of a repaired lift

Take a deterministic cell \(I\) of size \(\lfloor\alpha n\rfloor\), for any fixed sufficiently small \(\alpha>0\), and \(H=I^c\).
Use the old data on \(H\) and denote the repaired old lifts by
\[
        U=\binom{I_H}{-\breve D_H^{-1}c_H},\qquad
        U'=\binom{I_H}{-(\breve D'_H)^{-1}c'_H}.
\]
Here \(I_H\) is the identity on the first coordinates and \(D_H,c_H\) are the indicated old blocks before repair.
Inputs meeting \(I\) other than the diagonals are fresh.
Write
\[
         X=P_{I,H}U,\qquad Z=P'_{I,H}U',
\]
with subscripts \(1,\perp\) for the first and auxiliary rows.

For a fixed small fraction \(\epsilon>0\), on old tests holding eventually almost surely, each \(Y=U,U'\) has at most \(\epsilon n\) singular values above \(C_\epsilon\) and every unit channel row \(v\) has at most \(\epsilon n\) singular values of \(vY\) below \(c_\epsilon>0\), where \(v\) is applied at all sites.
The upper count follows by the two factors, using tight singular laws of the inputs and repaired inverse.
For the lower count replace the first row of the old pencil by \(v\) on the drift and zero on the noises.
There is no shrunk space.
Indeed for proper nonzero input spaces the last \(q-1\) outputs already suffice by strict expansion.
For full input the noise images span all last channels by the [joint margins](Yin_C_F0424_v1.md#pairs) and the replaced drift has nonzero first row.
Use the same free finiteness and weak laws as for \(D_H\), and a finite covering of the \(v\)-sphere.
The replaced pencil is Lipschitz in \(v\) with constant one, and repair costs \(o(n)\) in rank.
Applied to \(Yf\) it gives \((vYf,0)\), while \(\|Yf\|\ge\|f\|\).
This proves the count by the minimum principle.
The argument applies also on further deterministic restrictions of a positive limiting fraction.
Old tests on finitely many such sets will be imposed before resampling.

Consider one of the orientations and the vertical stack of the corresponding \(X\)'s, or of \(Z\)'s, on up to three independent fillings of the rectangle.
One may also use just subsets of their rows specified before exposure.
With conditional failure tending to zero faster than any power at each fixed tolerance, the stack has a right inverse of norm \(e^{o(n)}\) modulo rank \(o(n)\), on the polynomial input norm tests for the individual samples.
Here and below this means one may take, for every fixed \(\delta>0\), a loss of \(\delta n\) rows in singular count at threshold \(e^{-\delta n}\).
For the conditional argument the only failures charged are those occurring together with the norm tests, without conditioning on them.

Indeed consider a row group of the form
\[
                    V_i=\sum_{j=1}^g\sum_{l\in H} w_{j,il}K_j Y_l ,
\]
where the sum uses every color \(j\) and \(l\in H\), \(Y_l\) is the \(q\)-row block of the lift and the coefficients \(w_{j,il}\) use the original or the reflected signed entries according to the orientation.
Project the column space of inputs orthogonally off the high right singular directions of \(Y\) and off the adjoint rows already exposed.
Use \(Q\) for the remaining projection and allow any further prescribed loss of \(o(n)\) directions known before this row.
The total codimension is at most \(\epsilon n+3q|I|+o(n)\).
For \(\epsilon,\alpha\) sufficiently small this leaves
\[
  \mathbb E(\|vV_i Q\|^2\mid\text{old and earlier data})
         =n^{-1}\sum_j\|(vK_j)YQ\|_{\rm HS}^2\ge c>0,\qquad \|YQ\|\le C_\epsilon
                                                                         \tag{4}
\]
for every unit channel row \(v\), by the preceding singular counts and the joint margins.

For each such \(v\) the random row is \(w M_v\) with \(\|M_v\|\) bounded uniformly by (4) and the fixed coefficients.
Except on \(o(n)\) deterministic row indices, the sum of the second moments above a suitable \(\eta_n\downarrow0\) is \(o(1)\), by (L-off).
Truncate at this cutoff and center.
The expected squared difference of the two input rows is \(o(1)\).
For the centered truncation the variance of the squared output norm is \(O(\eta_n^2+1/n)\).
In the diagonal part this follows from the fourth moment sum \(O(\eta_n^2)\).
In the off-diagonal part only identical and reversed index pairs survive, with cost at most \(2n^{-2}\|M_v M_v^*\|_{\rm HS}^2\).
A fixed list of channel rows for polarization now gives
\[
                              V_i Q V_i^*\succeq(c/2) I_q
\]
with conditional probability \(1-o(1)\), uniformly on the old tests, for each projection fixed before this row.
Thus the probability of at least \(\delta n\) failures at good rows is at most \(2^{3n}o(1)^{\delta n}\) by successive conditioning.
On the successful groups the Gram determinant is at least \((c/2)^{qk}\) for \(k\) groups by successive orthogonal projections.
The norm of the stack on the indicated tests is \(e^{o(n)}\).
A fixed positive fraction of singular values below \(e^{-\delta n}\) would make their product at most \(\exp(-c' n^2+o(n^2))\), impossible.
Restoring failed groups costs only the corresponding row count, which can be made arbitrarily small as a fraction.
This proves the stack assertion.

<a id="old"></a>
## Row blocks inside the old lift

We will need that for every orthogonal projection \(\Pi\) of codimension \(o(n)\) on the input of the old lift, all but \(o(n)\) of the row blocks \(U_l\Pi,U'_l\Pi\) have minimum **row** stretch \(e^{-o(n)}\) or larger.
Partition \(H\) into finitely many sufficiently small nearly equal cells \(J\).
For \(U\) restricted to \(J\), the first rows are the identity on \(J\) and zero off \(J\).
The auxiliary rows on the inputs in \(H\setminus J\) are
\(-\breve D_J^{-1}X_{\perp,J}\) modulo rank \(o(n)\), using the preceding boundary matrix for that cell with old set \(H\setminus J\).
Here \(\breve D_J\) is the auxiliary Schur block after eliminating the old auxiliary coordinates and repairing its small directions.
To justify the formula, first repair the auxiliary block on \(H\setminus J\).
The auxiliary matrix of \(H\) still has at most \(o(n)\) small singular values at a subexponential threshold by rank comparison.
The two elimination matrices and their inverses have norms \(e^{o(n)}\).
Thus the same lower count applies at a possibly smaller subexponential threshold to the remaining Schur block by the block diagonal identity.
Repairing those directions changes the full auxiliary matrix by rank \(o(n)\).
The standard block equations on the twice repaired matrix now give the formula, and its inverse differs from the original repair's inverse by rank \(o(n)\).
The boundary estimate and subexponential norms give the required row count for the lower block on \(H\setminus J\), hence for all the rows in \(J\) by using the first identity rows to eliminate the other entries on \(J\).
Use the same argument for \(U'\).
These estimates hold eventually almost surely by the fixed-fraction probability bounds and the old tests.

Right multiplication by \(\Pi\) costs \(o(n)\) in rank.
If many individual blocks in a cell had smaller stretch, unit row witnesses at distinct sites would be orthogonal in row coefficient space and the entire map on their span would have norm at most \(\sqrt n\) times the individual bound.
Apply the cell estimate with this extra factor to prove the assertion uniformly in \(\Pi\).

<a id="three"></a>
## Three fillings with common old data

Denote the repaired scalar Schur matrix on \(H\) by \(S_H\).
After eliminating the auxiliary coordinates on \(H\), the signed pair becomes
\[
                 \begin{pmatrix} B_I&X\\ -Z^{\mathsf T}&S_H\end{pmatrix}
                    \quad\text{and its negative transpose}.
\]
In fact the lower left block is
\((I_H,-b_H\breve D_H^{-1})P_{H,I}=-Z^{\mathsf T}\).
Inside \(B_I\) write \(b_I,D_I\) for the first-to-auxiliary block in row order and the auxiliary square, and use primes for the corresponding blocks of \(-B_I^{\mathsf T}\).
Repair \(D_I\) and \(D'_I\) as in the preceding elimination with \(\breve D'_I=-\breve D_I^{\mathsf T}\).
All repairs on the full array together cost rank \(o(n)\), in particular in the final scalar Schur matrix since the inverses of two invertible repairs differ by that rank.
Thus (2) on \(H,H\) and \(I,H\) gives
\[
 \begin{split}
 \Delta&=Z_\perp^{\mathsf T}\breve D_I^{-1}X_\perp+
                  X_\perp^{\mathsf T}\breve D_I^{-\mathsf T}Z_\perp
                                          \simeq -S_H-S_H^{\mathsf T},\\
 X_1-b_I\breve D_I^{-1}X_\perp
                &\simeq Z_1-b'_I(\breve D'_I)^{-1}Z_\perp .             \tag{5}
 \end{split}
\]

We claim that almost surely under the premise there is a matrix \(\mathcal G\) on the \(q|I|\) cell coordinates, fixing the first coordinate vector at each site, with norms of itself and inverse at most \(e^{o(n)}\), such that
\[
                         X\simeq\mathcal G Z,\qquad
                         S_H+S_H^{\mathsf T}\simeq0 .                   \tag{6}
\]
Suppose a fixed output tolerance fails at polynomial probability, on the good tests.
Condition on the old data and diagonals, and take three independent fillings of the entries meeting \(I\).
All three failures have probability at least the cube of the single failure probability by Jensen.
Use the boundary stack estimates with losses sufficiently small, and label by 0 the member of largest threshold.
The other two members also obey (5) at this threshold.
For such a triple consider \(s=1,2\).
Project \(\Delta_0-\Delta_s\) on the left off the two ranges of \(Z_{0,\perp}^{\mathsf T},Z_{s,\perp}^{\mathsf T}\).
On the right use an approximate right inverse of the stacked \(Z_{0,\perp},Z_{s,\perp}\), selecting its first block.
Since the first terms of both \(\Delta\)'s have been killed, the surviving expression gives the projected \(X_{0,\perp}^{\mathsf T}\breve D_{I,0}^{-\mathsf T}\simeq0\).
Undo this last factor.
The removed ranges have a concatenated basis matrix of subexponential left inverse cost modulo rank \(o(n)\).
More explicitly, project the two-column-block matrix onto its singular directions of size at least \(e^{-o(n)}\), discard the other range directions at rank \(o(n)\) and use the truncated inverse.
This yields
\[
              X_{0,\perp}^{\mathsf T}\simeq
                       Z_{0,\perp}^{\mathsf T}A_s+Z_{s,\perp}^{\mathsf T}B_s
\]
with subexponential coefficients.
Subtract the two representations and use the left inverse modulo rank of the concatenation for all three choices.
This gives \(B_s\simeq0\) and \(X_{0,\perp}\simeq G_\perp Z_{0,\perp}\).
The matrix \(G_\perp\) can be taken invertible with both norms subexponential.
Indeed a right inverse modulo rank for \(X_{0,\perp}\) produces such a right inverse for \(G_\perp\) up to a further exponentially small norm error, so at most \(o(n)\) singular values need be raised to achieve this conditioning.

The second equation of (5) now gives the first comparison of (6) with
\[
             \mathcal G=\begin{pmatrix}
              I_I & b_I\breve D_I^{-1}G_\perp-b'_I(\breve D'_I)^{-1}\\
              0&G_\perp
                        \end{pmatrix}.
\]
For the other comparison repeat the preceding subspace calculation on each fill at the common threshold.
Then each \(\Delta_s\) is \(Z_{s,\perp}^{\mathsf T} C_s Z_{s,\perp}\) modulo the indicated errors.
The difference for two fillings is small.
Using the two truncated inverses on the concatenation of the transposed rows and its transpose isolates one diagonal block and gives \(C_s\simeq0\).
Thus \(S_H+S_H^{\mathsf T}\simeq0\).
All this contradicts failure at the largest threshold, proving (6) by the probability convention above.

<a id="cuts"></a>
## Separate maps on the sites of the cell

Select \(\mathcal G\) in (6) at the deterministic error and norm rates as discussed above.
Then for every disjoint pair \(A_0,B_0\subseteq I\),
\[
                             \mathcal G_{A_0,B_0}\simeq0               \tag{7}
\]
simultaneously.
Indeed suppose a choice has \(\lceil\delta n\rceil\) singular values above \(b_0=\theta e^{\delta n}\) for fixed \(\delta>0\).
A random fair bipartition \(A,B\) of \(I\) retains at least \(c\delta n\) singular values above \(c b_0\) in \(\mathcal G_{A,B}\) with probability bounded below by an absolute positive constant.
First on the high right singular space of the indicated dimension \(k\), the trace of the coordinate mask of \(B_0\cap B\) has expectation \(k/2\), so with probability at least \(1/3\) it exceeds \(k/4\).
Then at least a fixed fraction of the compression eigenvalues exceed \(1/8\).
Compression of the lower bound \(b_0^2\) times the high projection for the squared operator gives the singular count after column selection.
Repeat with the high left directions for the resulting matrix and \(A_0\cap A\), independent of the first mask.
Enlarging both selected sets to \(A,B\) preserves the lower bounds.

On failures of polynomial probability, include the successful random mask and refresh just the edges from \(B\) to \(H\).
Keep the internal cell data and the other rows fixed.
Jensen gives polynomial probability of two such failures with the same cut.
Use the stack estimate for \(Z_A,Z_B,Z_B^{\rm new}\), whose site rows are independent given the old data and the random cut before the success tests.
Subtract on rows \(A\) in (6) at the larger threshold.
Since both \(X_A,Z_A\) are common, a right inverse of that three-part stack modulo rank gives \(\mathcal G_{A,B}\simeq0\) for the larger-threshold member.
This contradicts the retained singular count.
There is no union over adaptive cuts.

By the [disjoint pivot estimate](Yin_C_F0414_v2.md#pivot), (7) permits replacing \(\mathcal G\) by a site diagonal \(\operatorname{diag}(G_i)\) modulo the indicated errors.
Indeed at a common bound \(b_*=\theta e^{o(n)}\) outside \(o(n)\) high directions on every cut, maximize the absolute determinant times \(((q|I|+1)b_*)^{-k}\) on square scalar submatrices of order \(k\) with disjoint row and column site sets.
The inverse entry test by row and column deletion forces \(k=o(n)\).
Subtract the rank-\(k\) completion through the pivot.
Every entry outside the diagonal site blocks and pivot sites is at most \((q|I|+1)b_*\) in modulus by adjoining it.
Discarding the pivot sites costs \(O(qk)\) in rank.
The resulting site blocks inherit subexponential conditioning except at \(o(n)\) sites by singular comparison.
The restriction to the first columns also gives \(G_i e_1=e_1+O(\theta e^{o(n)})\) off \(o(n)\) sites, since the column errors of this block diagonal test have disjoint supports.
Correct these columns and use identity blocks on the exceptional sites.
Thus
\[
          X\simeq\operatorname{diag}(G_i) Z,\qquad
          G_i e_1=e_1,\qquad \|G_i\|+\|G_i^{-1}\|\le e^{o(n)}.          \tag{8}
\]

<a id="validation"></a>
## Directions of the boundary changes

We prove a consequence on the old data.
For one cell row \(i\), let \(p_{lj}\) be the nearest unit number to the coordinate medians of \(\sigma_j\overline\Delta/\Delta\) under the [weighted difference law](Yin_C_F0414_v1.md#directions) of \(W_{j,il}\).
Use one at the deterministic excluded positions.
By (1) these lists satisfy \(p_{lj}=1+o(1)\) off \(o(n)\) old sites for all but \(o(n)\) choices of \(i\), by restricting to a deterministic set of typical rows with the weighted cutoff and mean estimates uniform off those exceptions.
The phases use no actual entry data.

We claim that for some typical index \(i\), some \(G\) fixing \(e_1\) and of subexponential norm and inverse norm, and an orthogonal projection \(\Pi\) of codimension \(o(n)\),
\[
          \|(K_j U_l-p_{lj}G K_j U'_l)\Pi\|
                       \le\theta e^{o(n)}
                \quad\text{for all }j\text{ off }o(n)\text{ sites }l.   \tag{9}
\]
Suppose a fixed tolerance fails with polynomial probability on the preceding good tests.
Write the error in (8) as a matrix \(E\) of rank \(o(n)\) plus a norm error.
Take rows of \(E\) spanning its row space with maximal Euclidean volume.
Every remaining row is a combination of them with coefficients of modulus at most one by replacement.
Let \(I_0\) be the sites of the selected rows, and let \(\Pi\) project off all adjoint rows of \(X,Z\) there.
The selected rows of \(E\Pi\) are bounded by the norm error since (8) before subtracting the errors vanishes there after projection.
Thus for all other sites in the cell
\[
             \|(X_i-G_i Z_i)\Pi\|\le\theta e^{o(n)},\qquad
                                G_i e_1=e_1 ,                           \tag{10}
\]
with the stated bounds on \(G_i,G_i^{-1}\).
The loss of dimension is at most \(2q|I_0|=o(n)\).

Restrict to one set \(I_0\) at cost \(\exp(o(n))\), since the size bound is deterministic and sublinear.
Then choose a fiber fixing the old, internal cell and pivot row data with conditional probability at least \(\exp(-o(n))\) for the event.
This fixes \(\Pi\) and the old lifts.
Take a median \(\theta_*\) of the selected positive threshold on this conditional event.
By using its lower half, under the original remaining law the probability that all nonpivot rows have a fit as in (10) at threshold \(\theta_*\) is at least \(\exp(-o(n))\).
Here each test asks only for the existence of its own matrix with the deterministic norm bounds.
These tests are independent across the remaining rows.
Taking logarithms therefore shows that all but \(o(n)\) rows have individual success probability \(1-o(1)\).
Fix one such typical \(i\).
The conditioning is on a fiber before imposing its success, so all entries of this new row have their original law.

For each color \(j\) choose uniformly one good \(l\) in \(H\) and two **fresh** independent versions \(w,w'\) at this position tilted by
\[
          h_{il,j}/m_{il,j},\qquad
             h_{il,j}=|\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}},
                  \quad m_{il,j}=\mathbb E h_{il,j}=(2+o(1))/n
\]
with \(\Delta=w'-w\) and the cutoff of the direction law.
Independently sample an ordinary row and replace its entry at this position successively by the two fresh endpoints.
Each changed row has law within \(o(1)\) in total variation of the ordinary row **after averaging over** \(l\).
In fact the density is the average over the good positions of independent mean-one functions of the corresponding entry, each of second moment at most \(4\eta_n^2/m_{il,j}\).
The variance of the average is \(O(\eta_n^2)\).
Thus all three rows pass the individual test with probability \(1-o(1)\), and their norms and lifted row norms may also be taken subexponential by the second moments and old norm bounds.

Use a further projection \(Q\) inside \(\Pi\) annihilating the rows of \(U_l,U'_l\) and removing the high directions of the old primed lift as in (4).
The projected \(X_i,Z_i\) are identical on the three versions.
The test (4) and its concentration give a fixed positive minimum row stretch of \(Z_i Q\) with probability \(1-o(1)\), also after the tilted choice since this matrix does not use either fresh endpoint.
Comparing (10) on \(Q\) shows that the two fitted matrices for the new versions differ from the fit \(G\) of the original ordinary row by at most \(\theta_* e^{o(n)}\).
Subtract on \(\Pi\) and divide by \(\Delta\), losing at most a factor \(n\), to obtain
\[
             \|(K_j U_l-(\sigma_j\bar\Delta/\Delta)G K_j U'_l)\Pi\|
                                                   \le\theta_*e^{o(n)}
\]
with probability \(1-o(1)\).
The ordinary row and its measurable fit were chosen independently of the fresh endpoints.
Averaging therefore gives one common ordinary row and fit with this estimate on at least \(3/4\) of the weighted directions at all but \(o(n)\) positions for every color.
For matrices \(A,B\) with \(\|A-\omega B\|\le e\) on such a set, the successful phases have diameter at most \(2e/\|B\|\) when \(B\ne0\).
The coordinate medians and projection to the circle thus satisfy the estimate up to an absolute factor, and \(B=0\) is immediate.
This gives (9) with \(\theta_*\).
On any member in the upper median half of the same event these old data and the comparison give (9) at its own threshold.
This contradicts failure and proves (9).

<a id="maps"></a>
## Computing the site maps on the old sites

Use
\[
       T_l=T_l(G)=\left(\sum_j K_j^*K_j\right)^{-1}
                      \sum_j p_{lj}K_j^*G K_j,\qquad
                         \mathcal T=\operatorname{diag}_{l\in H}T_l .
\]
Then \((U_l-T_l U'_l)\Pi\) has norm at most \(\theta e^{o(n)}\) off \(o(n)\) sites by (9).
Substitute into (9) and use the minimum row stretch of \(U'_l\Pi\).
Its first row agrees with the first row of \(U_l\Pi\).
It follows that
\[
       \max_j\|K_j T_l-p_{lj}G K_j\|
                +\|e_1^{\mathsf T}T_l-e_1^{\mathsf T}\|
                                         \le\theta e^{o(n)}             \tag{11}
\]
off \(o(n)\) sites.
In particular \(p_{ld}=1+O(\theta e^{o(n)})\) by \(G e_1=e_1\).
The stacked equations and the joint noise margins bound \(T_l,T_l^{-1}\) subexponentially there.
Summing the errors and restoring the removed directions gives \(U\simeq\mathcal T U'\).
The repaired old equations give \(P_{H,H}U\simeq E_1 S_H\) and \(P'_{H,H}U'\simeq-E_1 S_H^{\mathsf T}\) for insertion \(E_1\) in the first channels.
By (6) it follows that
\[
                   (P_{H,H}\mathcal T-P'_{H,H})U'\simeq0 .             \tag{12}
\]
Here (6) holds on the actual member under test with deterministic vanishing tolerances, so the use of (9) after the conditional argument requires no assertion that the artificially sampled row is this member.

<a id="forcing"></a>
## Enough test vectors for the old equations

We need row comparisons on a fixed partition into sufficiently small nearly equal cells of \(H\).
Put \(N=|H|\).
First we prove on such a partition that for every cell \(C\)
\[
      \nu_{\theta e^{o(n)}}\binom{(P'_{H,H})_{C,:}}
                                      {(P_{H,H}\mathcal T)_{C,:}}
                                              \le q|C|+o(n).           \tag{13}
\]
The following choice permits the same partition for arbitrarily small losses in rank.

Use a small fixed fraction \(\mu>0\), then take an arbitrarily small fixed \(\beta>0\) relative to \(\mu\) and a deterministic set \(J\subset H\) of \(\lfloor\beta N\rfloor\) sites.
On first-coordinate inputs \(f\) annihilate every rank error of (12) and of the repaired old equations and require \((-S_H^{\mathsf T} f)_{H\setminus J}=0\).
The resulting subspace has dimension at least \(\lfloor\beta N\rfloor-o(n)\).
Thus for \(u=U'f\) on this subspace
\[
           (P'_{H,H}u)_{H\setminus J}=0,\qquad
           \|(P_{H,H}\mathcal T u)_{H\setminus J}\|
                                        \le \theta e^{o(n)}\|f\|.
\]
Choose \(f\) maximizing the Euclidean norm subject to \(\|f\|_\infty\le1\).
At least as many entries as the dimension have modulus one.
Otherwise there is a nonzero variation zero on the saturated entries and two sufficiently small opposite changes are feasible, contradicting maximality by the parallelogram identity.
Since \(u\) has first coordinates \(f\), at least \(\lfloor\beta N\rfloor-o(n)\) site norms are at least one.
All norms are at most \(e^{o(n)}\).

For \(\lfloor\beta N/2\rfloor\le l\le\lfloor\mu N\rfloor\), let \(F_l\) consist of \(J\) and the \(l\) largest site norms outside \(J\).
Write \(a_l=\|u_{H\setminus F_l}\|^2\) and let \(r_l\) be the \(l\)-th largest site norm on \(F_l\).
This is also the global \(l\)-th largest norm.
Use the [whole-complement exterior estimate](Yin_C_F0502_v1.md#ordinary) on the old sites in its range valid for every small eliminated set, here empty, with \(F_l\) the tested set.
It has between \(l\) and \(4l\) sites.
Renormalize old arrays by \(\sqrt{n/N}\) and put the reciprocal into the coefficients, which does not change the margins except by fixed factors.
Use the signed transposed inputs on the stacked \(K_j u\).
Their site norms dominate those of \(u\) by the joint margin.
Outside \(F_l\) the noise output is bounded by the cut diagonal and drift times the local site norm.
It follows that
\[
                    a_l\ge c l r_l^2,\qquad
                        a_{l-1}\le(1+C_0/l)a_l
\]
since the removed site has norm at most \(r_l\).
At the initial \(l\) we have \(r_l\ge1\).
Iteration gives \(a_{\lfloor\mu N\rfloor}\ge c_{\beta,\mu}N\).
Divide \(u\) by the square root of this final mass.
On the final complement it has norm one and site norms at most \(C/\sqrt{\mu N}\), with \(C\) independent of \(\beta\).

For sufficiently small fixed \(\mu\), the [fixed-width rectangular estimate](Yin_C_F0411_v1.md#flat) with [general drift](Yin_C_F0417_v2.md#flat) gives covariance at least \(\kappa I_q\) outside this set, independently of \(\beta\).
Indeed the sole column has zero residual outside \(J\), the diagonal contribution on the capped sites is \(o(1)\) by (D-trunc) and bounded concentration, and the inputs on the erased sites are unrestricted.
The erasure allowance precedes the cap in that estimate.
Its exponential bounds at fixed tolerances hold on the common input tests by the [fixed-width proof with summation](Yin_C_F0539_v1.md#whitening).
Choose the partition small enough that removing one cell leaves covariance at least \(\kappa I_q/2\), using the cap, and with sufficiently many cells for the relative row comparison below.
Now \(\beta\) can be arbitrarily small at this partition.

Apply the relative frozen estimate at width one on the old sites with arbitrary drift, as in the [frozen constraints](Yin_C_F0417_v2.md#frozen).
Freeze entries meeting \(C\) and enumerate the at most \(n\) possible validating indices \(i\).
The tested constraint is the stack in (13) restricted to rows over \(C\setminus J\).
Its coefficients are frozen, with \(G\) a fixed-size unknown in the linear formulas for \(T_l(G)\).
The test allows the missing rows in the equation of \(u\) at cost \(q|J|\) in dimension.
For precision, in the [old projection proof](Yin_C_F0409_v1.md#test) remove the outputs on \(J\) also, and in the new-row test choose the cross columns in the capped covariance set outside \(C\cup J\).
The arbitrary exponential rate of the [Gaussian comparison](Yin_C_F0409_v1.md#comparison) is unchanged when \(q|J|\) is small compared with the fixed rank tolerance times \(N\).
The [finite parameter filter](Yin_C_F0409_v2.md#filter) uses only the full norm bound \(e^{o(n)}\), with no zero columns required since its exceptional input set can be empty.
The cut diagonal terms may stay in the old operator, with uniformly bounded norm, and are absent from its fresh rectangle.
The common high singular counts used for old projection hold eventually by the weak laws.
Thus at each fixed tolerance the additional tests have summable failure, since the finite filter has at most exponential size and the conditional comparison can pay any fixed exponent.
The tested output norm is at most \(\theta e^{o(n)}\).
By the relative estimate the singular count at this threshold with another subexponential multiplier is at most \(q|C|\) plus the prescribed rank tolerance times \(N\), before restoring up to \(2q|J|\) rows.
Taking \(\beta\) sufficiently small for each rational tolerance establishes (13).

<a id="constant"></a>
## A common channel matrix

Multiply the second group of rows in (13) on the left by \(G^{-1}\) at every site.
By (11) replace its off-diagonal blocks by
\[
                            \sum_j p_{lj} (W_j)_{kl} K_j
                                 \qquad(k\ne l).
\]
The modification on the good columns costs norm at most \(\theta e^{o(n)}\), by the polynomial input bounds, and the exceptional columns cost rank \(o(n)\).
Keep the actual diagonal blocks of \(G^{-1}P_{H,H}\mathcal T\), with sitewise multiplication understood.
Set \(p_{ld}=1\) at the same costs.
The hypotheses of the [relative row comparison](Yin_C_F0414_v2.md#statement) now hold for the two groups of rows, with first group \(P'_{H,H}\), after renormalizing the old entries as before.
Use its uniformity over the diagonal blocks and all positive thresholds bounded above by a fixed exponential, here for instance \(e^{-a n/2}\).

We justify the almost-sure version used in this application.
For the [training rectangle](Yin_C_F0414_v1.md#rectangle) and its independent differences at fixed rank tolerance the copied-column estimate is exponential after fixing the cell size small enough, including with a smaller fixed stretch, and then the trace argument gives the singular count.
Charge the common polynomial norm event only once.
In fact the [cut comparison](Yin_C_F0414_v2.md#cuts) needs a norm bound on the original training and tested sample only.
In the test on the maximizing training cut the two successes have probability at least the square of the failure probability by conditional resampling.
The independent difference rectangle violates its fixed tolerance only with exponentially small probability, without imposing a polynomial norm event on an untested copy.
The [disjoint pivot step](Yin_C_F0414_v2.md#pivot) is deterministic.
In the [validation step](Yin_C_F0414_v2.md#validation) at fixed tolerances the matching failure is at most \(2^{2N}\exp(-c\delta N/\eta_N^2)\), and a small switched count costs \(\exp(-c'\delta N)\).
Conditional squaring again gives exponential failure.
These bounds pay for all at most \(n\) prescribed typical phase lists.
On those lists the deterministic phase convergence is uniform, and the same cutoff calculations hold under the fixed positive scaling on the old sites.
If the old size repeats, the fixed-fraction counts and probability bounds are taken in \(n\).
The rank losses and norm exponents in (13) may be taken at deterministic vanishing rates on the earlier eventual tests.
Applying the proof at each fixed tolerance, then decreasing tolerances, proves the asserted almost-sure use.
We have obtained a site diagonal \(\mathcal D=\operatorname{diag}(D_l)\) with
\[
        G^{-1}P_{H,H}\mathcal T\simeq\mathcal D P'_{H,H},\qquad
                    D_l K_j=p_{lj}K_j+O(\theta e^{o(n)})               \tag{14}
\]
on the good sites for the second relation, meaning all but \(o(n)\) sites.

Now use the [connected channel argument](Yin_C_F0421_v3.md#connectivity).
Here are the substitutions.
Take a basis \(B\) of columns from the horizontal stack of the noises.
The good \(D_l\) are \(B\Lambda_l B^{-1}+O(\theta e^{o(n)})\), with diagonal entries of \(\Lambda_l\) the corresponding \(p_{lj}\), and are uniformly invertible.
By transposition \(K_jD_l^{\mathsf T}=p_{lj}K_j+O(\theta e^{o(n)})\).
Thus (11) and the joint margins give \(T_l=T_*D_l^{\mathsf T}+O(\theta e^{o(n)})\) for one fixed good product \(T_*=T_{l_0}D_{l_0}^{-\mathsf T}\).
In the congruence by \(B^{-1}\) write \(\widehat K_j=B^{-1}K_jB^{-\mathsf T}\).
For a channel entry \((r,s)\) where all noise entries vanish, the corresponding scalar site component of (14) is a diagonal test on
\[
             (B^{-1}G^{-1}K_0T_*B^{-\mathsf T})_{rs}(\Lambda_l)_{ss}
                                -(\Lambda_l)_{rr}(\widehat K_0)_{rs}.
\]
It is \(O(\theta e^{o(n)})\) off \(o(n)\) sites by the numerical rank bound on that diagonal.
On any noise edge the two diagonal phases agree with the corresponding \(p_{lj}\) at the same precision by (14) and its transpose.
Consequently the ratios to the reference phases at \(l_0\) agree across every noise edge and drift-only edge, taking the reference after all finite exceptions are removed.
For drift edges subtract the reference test multiplied by the ratio at \(s\) and divide by the fixed nonzero drift entry.
The graph is connected by strict expansion, and on a marked edge the ratios are one since \(p_{ld}=1\).
This gives a common \(D_l,T_l\) up to the stated errors.

Take \(R=T_{l_0}\) and \(G_1=G D_{l_0}\).
By (11), (14) and \(G e_1=e_1\) the first inequality of (3) follows.
Substitute the common values into (14) and multiply by the inverse of the common \(D_l\) to obtain the second part of (3) on \(H\).
Restoring the rows and columns over \(I\) costs at most \(2q|I|\) in rank and restoring the cut diagonal sites costs only \(o(n)\).
For any fixed final tolerance take \(\alpha>0\) sufficiently small for that cost at the outset.
Using countably many such choices proves (3).

## Current assessment

[Selected decision](#decision-lift-reviewed)

## Assessment history

### Decision lift-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:43 |
| status | open |
| reason | The proposed numerical implication uses three independent boundary fillings, row validation and the old lifted equations. The full argument including its probability quantifiers awaits isolated review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Schur comparison](#statement) | All sample subsequences at a fixed tuple, positive scales, fitted channels and drift. |
| argument | [Conventions](#argument) | Deterministic rates, polynomial events, diagonal cuts and singular auxiliary matrices. |
| support | [Boundary rectangle](#rectangle) | Replaced row estimates, concentration, conditioning and singular count on repeated fillings. |
| support | [Old blocks](#old) | Subcell restriction and projections of small codimension. |
| support | [Three fillings](#three) | Schur products, comparison with old data, subspace intersections and orientation. |
| support | [Separate maps](#cuts) | Random bipartition, refreshing and reducing to site matrices. |
| support | [Validation](#validation) | Pivot rows, median fibers, tilted copies and directional data. |
| support | [Site identities](#maps) | Passing from rows to channel constraints and (12). |
| support | [Forcing](#forcing) | Common test vector, fixed cap, covariance after erasure, polynomial parameters and rank. |
| support | [Constant pair](#constant) | Almost-sure row comparison, connectivity and return to all sites. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Dimension inequality on proper subspaces. |
| dependency | [Margins](Yin_C_F0424_v1.md#pairs) | Joint kernels and image spans. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Finite-dimensional Borel tests and selections. |
| dependency | [Auxiliary deletion](Yin_C_F0548_v1.md#argument) | No shrunk subspace after one coordinate deletion. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Zero-atom exclusion. |
| dependency | [Singular laws](Yin_C_F0397_v1.md#weak) | Weak limits, rank repair and norm tails on prescribed restrictions. |
| dependency | [Disjoint pivots](Yin_C_F0414_v2.md#pivot) | Small-rank reduction of mixing between site rows. |
| dependency | [Weighted directions](Yin_C_F0414_v1.md#directions) | Cutoffs, direction medians, total mass and concentration near the prescribed sign. |
| dependency | [Exterior estimate](Yin_C_F0502_v1.md#ordinary) | Whole-complement inequality at a fixed positive fraction. |
| dependency | [Fixed width](Yin_C_F0411_v1.md#flat) | Arbitrary inputs on erased sites. |
| dependency | [Drift](Yin_C_F0417_v2.md#flat) | Uniform cap and positive channel covariance. |
| dependency | [Summation](Yin_C_F0539_v1.md#whitening) | Fixed tolerance exponential estimates on common events. |
| dependency | [Frozen constraints](Yin_C_F0417_v2.md#frozen) | Relative test for general drift. |
| dependency | [Old projection](Yin_C_F0409_v1.md#test) | Paying for erased output coordinates. |
| dependency | [Gaussian comparison](Yin_C_F0409_v1.md#comparison) | Exponential room for the filters. |
| dependency | [Parameter filter](Yin_C_F0409_v2.md#filter) | Fixed-dimensional parameters and relative scale. |
| dependency | [Row comparison](Yin_C_F0414_v2.md#statement) | Stacking implications, training and validation quantifiers. |
| dependency | [Lower count](Yin_C_F0414_v1.md#rectangle) | Wide rectangles and independent differences. |
| dependency | [Cut test](Yin_C_F0414_v2.md#cuts) | Conditional square at fixed tolerance. |
| dependency | [Validation probability](Yin_C_F0414_v2.md#validation) | Matching and switch costs. |
| dependency | [Connected channels](Yin_C_F0421_v3.md#connectivity) | Common phase ratios and the drift component. |

### Decision lift-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:52 |
| status | proved |
| reason | The three independent fillings and the site comparisons retain a common relative tolerance up to subexponential factors at each fixed tuple. The independent review verifies the repairs, rank costs, concentration and subsequent channel identifications. The drift correction and the pointwise quantifier remain essential. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Schur comparison](#statement) | All sample subsequences at a fixed tuple, positive scales, fitted channels and drift. |
| argument | [Conventions](#argument) | Deterministic rates, polynomial events, diagonal cuts and singular auxiliary matrices. |
| support | [Boundary rectangle](#rectangle) | Replaced row estimates, concentration, conditioning and singular count on repeated fillings. |
| support | [Old blocks](#old) | Subcell restriction and projections of small codimension. |
| support | [Three fillings](#three) | Schur products, comparison with old data, subspace intersections and orientation. |
| support | [Separate maps](#cuts) | Random bipartition, refreshing and reducing to site matrices. |
| support | [Validation](#validation) | Pivot rows, median fibers, tilted copies and directional data. |
| support | [Site identities](#maps) | Passing from rows to channel constraints and (12). |
| support | [Forcing](#forcing) | Common test vector, fixed cap, covariance after erasure, polynomial parameters and rank. |
| support | [Constant pair](#constant) | Almost-sure row comparison, connectivity and return to all sites. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Dimension inequality on proper subspaces. |
| dependency | [Margins](Yin_C_F0424_v1.md#pairs) | Joint kernels and image spans. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Finite-dimensional Borel tests and selections. |
| dependency | [Auxiliary deletion](Yin_C_F0548_v1.md#argument) | No shrunk subspace after one coordinate deletion. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Zero-atom exclusion. |
| dependency | [Singular laws](Yin_C_F0397_v1.md#weak) | Weak limits, rank repair and norm tails on prescribed restrictions. |
| dependency | [Disjoint pivots](Yin_C_F0414_v2.md#pivot) | Small-rank reduction of mixing between site rows. |
| dependency | [Weighted directions](Yin_C_F0414_v1.md#directions) | Cutoffs, direction medians, total mass and concentration near the prescribed sign. |
| dependency | [Exterior estimate](Yin_C_F0502_v1.md#ordinary) | Whole-complement inequality at a fixed positive fraction. |
| dependency | [Fixed width](Yin_C_F0411_v1.md#flat) | Arbitrary inputs on erased sites. |
| dependency | [Drift](Yin_C_F0417_v2.md#flat) | Uniform cap and positive channel covariance. |
| dependency | [Summation](Yin_C_F0539_v1.md#whitening) | Fixed tolerance exponential estimates on common events. |
| dependency | [Frozen constraints](Yin_C_F0417_v2.md#frozen) | Relative test for general drift. |
| dependency | [Old projection](Yin_C_F0409_v1.md#test) | Paying for erased output coordinates. |
| dependency | [Gaussian comparison](Yin_C_F0409_v1.md#comparison) | Exponential room for the filters. |
| dependency | [Parameter filter](Yin_C_F0409_v2.md#filter) | Fixed-dimensional parameters and relative scale. |
| dependency | [Row comparison](Yin_C_F0414_v2.md#statement) | Stacking implications, training and validation quantifiers. |
| dependency | [Lower count](Yin_C_F0414_v1.md#rectangle) | Wide rectangles and independent differences. |
| dependency | [Cut test](Yin_C_F0414_v2.md#cuts) | Conditional square at fixed tolerance. |
| dependency | [Validation probability](Yin_C_F0414_v2.md#validation) | Matching and switch costs. |
| dependency | [Connected channels](Yin_C_F0421_v3.md#connectivity) | Common phase ratios and the drift component. |
| review | [Independent review](../audits/reviews/Yin_R_F0561_v1.md#finding) | Independent review of the fixed-level lift from one scalar Schur equation to all channels, including the drift correction. |
