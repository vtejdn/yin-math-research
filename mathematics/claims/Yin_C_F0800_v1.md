---
author: Yin
---

# Almost sure Brown convergence for sparse letters of arbitrarily slowly growing degree

<a id="statement"></a>
## The singular samples

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the fixed affine realization
\[
 M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
 R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
 R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(D,Q\) have orders \(m,q\), and \(s\) is a free standard semicircular family in a finite von Neumann algebra with a faithful normal tracial state.
Assume \(Q(s)\) injective and use the affiliated inverse there.
Use the Moore–Penrose inverse on the specified realization at every finite size.
Use the [independent Hermitian input arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off), (D-trunc) and arbitrary coupling across sizes.

**Proposition.**
Suppose the diagonals vanish and in each letter the independent strict upper entries have the following laws for \(i<h\)
\[
       W_{j,ih}=\theta_j\frac{\epsilon_{j,ih}}{\sqrt{n p_{j,ih}}},
       \qquad
       \Pr\{\epsilon_{j,ih}=1\}=\Pr\{\epsilon_{j,ih}=-1\}
                   =p_{j,ih}/2,\qquad
       \Pr\{\epsilon_{j,ih}=0\}=1-p_{j,ih},
\]
where \(\theta_j\in\{1,{\rm i}\}\) and \(d_n\le n p_{j,ih}\le C_0 d_n\) with fixed \(C_0\) and \(d_n\rightarrow\infty\).
All probabilities and the choice of sign of transposition may vary with size.
The empirical eigenvalue probabilities of \(R_n\) converge weakly almost surely through all sizes to the Brown probability of \(R_\infty\), with algebraic multiplicities, weights \(1/(mn)\) and normalized free output trace.
The mean probabilities converge weakly.
Logarithmic potentials centered by their respective unit disk averages converge almost surely in all local \(L^v\), \(1\le v<\infty\), with convergence to zero of every positive finite moment of the centered norm error on each disk.
These conclusions allow every fixed strict flag, including repetitions, arbitrary triangular extensions and layers without noise.
They hold more generally under the [sufficient conditions below](#conditions).

A development agent for Yin obtained the quantile argument and the sparse graph estimates on 2026-12-27.
The [earlier concentration argument](Yin_C_F0657_v1.md#statement) compares the maximum over all sites with a positive quantile.
Here the maximum can occur on isolated vertices.
We compare two quantiles, then use the fact that the expansion through the layers without noise has bounded length.
This leaves a vanishing fraction of failed centers in the first matching on the original solution columns.
That fraction is admissible in [the marked coordinate test](Yin_C_F0635_v1.md#statement).
In particular no return estimate for two extra leaf equations on a rare event is used.

<a id="conditions"></a>
## Conditions on the concentration and the nonzero entries

Use either orientation hypothesis of [the almost sure comparison](Yin_C_F0659_v1.md#statement), before its concentration and maximum-diagonal conditions.
Thus we allow exact off-diagonal signs after common deterministic diagonal unitary conjugation, or pairwise separation on **all noisy strict types** in the three groups, including the noisy constant ones.
Use the signed coordinates after conjugation in the first case.
Choose a mark active on each nonconstant type, the same for transposed partners in the signed case.
In the concentration and graph conditions an active letter means one whose coefficient in the full tuple being tested is nonzero, including a letter acting only in an extension.
Use the [joint flag and level conventions](Yin_C_F0628_v1.md#statement) throughout, including regular charts on a finite extension and the fixed exclusions in each application.
We can work on deterministic subsequences.
The [empty comparison](Yin_C_F0627_v1.md#assembly) already gives the conclusion when there is no nonconstant type, so we consider a nonempty list.

Put \(g=n/(\log n)^6\).
Take deterministic parameters
\[
  1\le\lambda_n\le\log n,\qquad t_n\rightarrow\infty,\qquad
  t_n=o(\lambda_n),\qquad a_n=\lceil n e^{-t_n}\rceil,\qquad
  v_n\ge1,\qquad (v_n+\log n)\log n=o(g).
\]
Use the following two conditions.

1. For a deterministic set \(B_n\) of at most \(a_n\) sites and a constant \(c>0\), assume for every \(h\notin B_n\) and every active letter \(j\) that
   \[
     \sum_{i\ne h} p'_{ihj}\ge c\lambda_n,\qquad
     p'_{ihj}=\min\left\{\frac{\lambda_n}{n},\quad
       1-\sup_{u\in\mathbb C}\Pr\{|W_{j,ih}-u|\le e^{-v_n}\}\right\}.
                                                                    \tag{1}
   \]
   The test is on the normalized entries and is unchanged by conjugating entries or applying the site phases.
   One can instead require the sum over \(i\ne h\) **and** \(j\in R'\) for each of the [sets of colors whose removal destroys spanning](Yin_C_F0657_v1.md#partial), for each marked tuple used below.
2. Start with \(\mathcal S\) equal to all active letters.
   Join \(i\ne h\) in a graph if \(W_{j,ih}\ne0\) for some \(j\in\mathcal S\).
   Let \(N_R(E)\) consist of all sites at graph distance at most \(R\) from a set \(E\), including \(E\) itself.
   Let \(J_n\) contain all sites with any diagonal of modulus above \(e^{v_n}\) and, for the signed option, every nonzero diagonal site of a negative-sign letter.
   Require almost surely
   \[
                 \max_{|E|\le a_n}|N_R(E\cup J_n)|=o(n).              \tag{2}
   \]
   It suffices to impose this for one fixed \(R\) specified by the [channel calculation](#paths).
   That calculation also permits using just some letters in \(\mathcal S\).
   Take the union of the required letters and the largest required \(R\) over the finitely many marked tuples, or test each separately.

The second condition uses the original samples, without dropping any positions from the actual matrices.
It applies with \(C_1a_n\) in place of \(a_n\) for every fixed \(C_1\) by partitioning \(E\).
For negative signs its control of exceptional diagonal sites includes their entire indicated neighborhood.
All assertions with signs or flag choices from a finite list can be applied on the respective deterministic subsequences.

<a id="rates"></a>
### What qualitative Lindeberg decay supplies

Condition (1) alone is automatic for some choice of these sequences under (L-off).
The difficulty is to satisfy (2) at the **same** parameters.
Indeed use \(v_n=4\log n\).
By [the truncated difference estimate (5)](Yin_C_F0441_v1.md#sampling), for a deterministic \(u_n\downarrow0\) and all but \(o(n^2)\) pairs in each letter,
\[
        \mathbb E\big[|W-W'|^2
           \mathbf 1_{\{1/n\le |W-W'|\le 2u_n\}}\big]\ge 1/n ,
\]
where \(W,W'\) are independent copies of the given normalized entry.
If both copies belong to a common ball of radius \(n^{-4}\), the indicator vanishes.
The expectation is thus at most \(8u_n^2\) times the probability outside that ball, for every center.
Discard the columns with more than \(n/4\) exceptional pairs in at least one active letter, a deterministic set \(B_n\) of size \(o(n)\).
Choose \(\lambda_n\rightarrow\infty\) bounded above by \(\log n\) and \(1/(8u_n^2)\), slowly enough that \(|B_n|\le n\exp(-\sqrt{\lambda_n})\).
Taking \(t_n=\sqrt{\lambda_n}\) proves (1) with \(c=1/2\).
The [failure of full matching in the presence of a dense letter](Yin_C_F0663_v1.md#dynamic) illustrates the separate issue of propagating the exceptional sites.

<a id="argument"></a>
<a id="paths"></a>
## The depth needed for the graph

Use the [three groups alone](Yin_C_F0659_v1.md#slots) with diagonal \(Q^*,M_z,Q^*\).
As in that argument, write \(N_j\) for the unbordered channel coefficients, with \(j=0\) for the drift.
Use one tuple at a time for the two separate orientations, or the [doubled tuple for exact signs](Yin_C_F0653_v1.md#signed) with second block \(\sigma_j A_j^{\mathsf T}\), \(\sigma_0=1\), if the first is \(A_j\).
Let \(N_*\) denote the marked coefficient of this tuple.
Use the [invertible substitution and stable noise ideal](Yin_C_F0657_v1.md#statement), with
\[
 U=\sum_{j\ge0} N_j\otimes U_j,\qquad U_0=I_b,\qquad
 L_{j,D'}=U^{-1}(N_j\otimes D').
\]
Here \(D'\) runs over auxiliary matrix units or their linear combinations.
In the algebra generated by these normalized actions let \(\mathscr I\) be the two-sided ideal generated by the \(L_{j,D'}\) for \(j>0\).
Use \(\mathscr I^0\) for the unital algebra.
The stable power is \(\mathscr I_\infty\).
Let \(\mathcal V\) and \(\mathcal T\) be the channel spaces of \(\mathscr I_\infty\) and \(\mathscr I_\infty U^{-1}\), respectively.
The [factorization (2)](Yin_C_F0657_v1.md#forcing) is
\[
                     \mathcal V=\sum_{j>0}\mathcal T N_j .             \tag{3}
\]
Take \(P\) to be the sum of the nonconstant output selectors.
The [ordinary common units](Yin_C_F0628_v1.md#units) or [signed units (S4)](Yin_C_F0653_v1.md#signed) give \(U^{-1}(P\otimes I_b)U\in\mathscr I_\infty\).
The input selectors also give \(N_*\mathcal V\ne0\) because the marked type carries this letter.

Work over the fixed level field.
For a proposed set \(\mathcal S\) of letters define increasing spaces of channel maps by
\[
 \begin{split}
 \mathcal L_0&=N_*\mathcal V,\\
 \mathcal L_{r+1}&=\mathcal L_r+
  \left\{H N_0:\ H P=0,\quad
          H N_j=0\ (j>0,\ j\notin\mathcal S),\quad
          H N_j\in\mathcal L_r\ (j\in\mathcal S)\right\}.
 \end{split}                                                         \tag{4}
\]
It suffices that \(N_*\in\mathcal L_R\).
This is a finite test, since equality at one step implies equality at all later steps.

When \(\mathcal S\) contains every active letter we can take any \(R\) with \(\mathscr I^R=\mathscr I_\infty\).
In fact the blocks of \((N_*\otimes I_b)A\) belong to \(\mathcal L_{R-l}\) for \(A\in\mathscr I^l\), by downward induction from \(l=R\).
For \(l<R\) write
\[
 (N_*\otimes I_b)A
   =(N_*\otimes I_b)A U^{-1}(P\otimes I_b)U
                 +H'(N_0\otimes I_b)+\sum_{j>0}H'(N_j\otimes U_j),
 \quad H'=(N_*\otimes I_b)A U^{-1}((I-P)\otimes I_b).
\]
The first term has blocks in \(\mathcal L_0\).
For \(j>0\) each \(H'(N_j\otimes D')\) is \((N_*\otimes I_b)\) times an element of \(\mathscr I^{l+1}\), since the middle normalized factor is \(I-U^{-1}(P\otimes I_b)U\).
Thus the induction hypothesis applies also to \(D'=I_b\).
Every block \(H\) of \(H'\) satisfies \(H P=0\) and \(H N_j\in\mathcal L_{R-l-1}\), which gives the drift term by (4).
Use \(l=0,\ A=I\) to conclude.

Let \(S_i\) be any one of the stacks of bounded length of actual solution columns used for the first directions in [the marked comparison](Yin_C_F0659_v1.md#stacks), repeating the channel maps on the copies.
Thus on every row outside \(J_n\),
\[
                  N_0 S_i+\sum_{j>0,h} W_{j,ih} N_j S_h=b_i',
                         \qquad P b_i'=b_i'.                          \tag{5}
\]
In the separate transpose use the transposed letters.
The full input list is retained on every such row.
For each fixed basis of \(\mathcal L_r\) and each \(A\) in it, (4) expresses \(A S_i\) in the vectors \(A' S_h\) for \(A'\) in a fixed basis of \(\mathcal L_0\), \(h\in N_r(\{i\})\), whenever \(i\notin N_r(J_n)\).
Indeed for a summand \(H N_0\) substitute (5), using \(H b_i'=0\).
Only the letters in \(\mathcal S\) occur, and a diagonal term stays at the same vertex.
The expansion terminates after \(r\) steps.
All change-of-basis coefficients are bounded on regular compact sets after excluding finitely many poles.
By the second moment and a union bound the maximum off-diagonal modulus is eventually at most \(n^3\) almost surely.
Thus at \(r=R\) the sum of absolute coefficients is at most \(\exp(O_R(\log n+v_n))\), since the number of terms is polynomial in \(n\).
The same conclusion holds for \(N_* S_i\) by the membership required after (4).
There is no bound here on the columns \(S_i\).

<a id="quantile"></a>
## Comparing two order statistics of the actual solutions

Choose a basis \(A_1',\ldots,A_{s_0}'\) of \(\mathcal L_0\) and a basis \(C_\mu'\) of \(N_*\mathcal T\), with uniform evaluation and rank bounds on the regular compact sets.
For any complex row \(\rho\) acting on the stack, set
\[
 Y_i=(\rho A_\nu' S_i)_{\nu=1}^{s_0},\qquad
 C_\mu' N_j=\sum_\nu (D_j)_{\mu\nu} A_\nu' .
\]
The drift expansion follows from stability, and the noise expansions use (3).
By [the full equations on the original slots](Yin_C_F0659_v1.md#slots), the forcing in (5) uses a fixed number of independent circular Gaussian columns of variance \(1/n\), with a common site mask and coefficients independent of the site.
Indeed on a pure middle drive the transverse border term vanishes by projection onto the kernel in the outer equation, in each orientation.
The raw drives use just the selected nonconstant positions after the channel changes.
In the signed stack the same probe can occur in either role with ordinary transpose.
Use each distinct Gaussian column once, before restriction.
All these columns are independent of the arrays.
As in [equation (6) for the actual columns](Yin_C_F0657_v1.md#sparse), on every row with all diagonal moduli at most one and with the required signs we have
\[
                 D_0Y_i+\sum_{j>0,h}W_{j,ih}D_jY_h=\chi_i G_i C',       \tag{6}
\]
where \(G_i\) is the corresponding Gaussian row and \(\chi_i\in\{0,1\}\).
The common coefficients \(C'\) and the mask may depend on the data.
The transpose convention for the right side is suppressed.
The stated rows comprise \(n-o(n)\) rows almost surely by (D-trunc), independence of diagonal indicators and (2).
For these rows the underlying signs and equations hold also when \(h\) is a removed site, since any sign exceptions are diagonal.

Let \(r_l\) be the \(l\)-th largest value of \(\|Y_i\|_\infty\).
For a fixed sufficiently small \(\xi>0\), almost surely eventually, simultaneously in \(\rho\) and the regular levels where the solutions exist,
\[
                     r_{2a_n}\le
                  \exp(O((v_n+\log n)\log n))\,r_{\lfloor\xi n/2\rfloor}.
                                                                         \tag{7}
\]
Use any of the \(O(1+(\log n)^{22})\) lists in the comparison, with the original independent probes for the estimates.
All statements about regular levels are on each fixed compact of the regular charts, with exhaustion as in the final comparison.
We give details of the change to [the sparse row estimate](Yin_C_F0657_v1.md#sparse), since the top value can be invisible to every exterior row.

Take \(2a_n\le l\le\xi n/2\) and \(E'\) of size \(2l\).
Select \(l\) sites in \(E'\), so at least \(l/2\) of them are outside \(B_n\).
On each such nonexceptional selected site \(h\) choose a set \(R_h'\) whose removal destroys spanning in (3) after left multiplication by \(N_*\).
For arbitrary rows \(u_{hj}\) of fixed bounded length on \(E'\), require \(\|u_{hj}\|_\infty\ge1\) for each of those sites and every \(j\in R_h'\).
Take
\[
                         Z_i=\sum_{h\in E',j>0} W_{j,ih} u_{hj}.
\]
We claim that for every compatible matrix \(C''\) some exterior row satisfying the diagonal tests in (6) has
\[
                  \min\{\|Z_i\|,\|Z_i+G_i C''\|\}>e^{-v_n} n^{-K}      \tag{8}
\]
for a sufficiently large fixed \(K\).
The claim is uniform in the indicated data and choices.

Use the independent two-point mixtures of the sparse row estimate, now with masses \(2p'_{ihj}\) and candidate separations greater than \(e^{-v_n}/2\).
They apply because of the concentration part of (1) and the cap \(p'_{ihj}\le\lambda_n/n=o(1)\).
For a fixed \(h,j\), if a Gaussian combination agrees within \(4e^{-v_n}n^{-K}\) with a signed candidate difference on more rows than the Gaussian width, the test on the width plus one rows in that estimate fails.
The same Gaussian union bound is summable for \(K\) larger than the maximum width plus eight.
It uses only the candidate differences before the fair choices and is valid for this choice of masses.

Restrict to diagonal data with at least \((1-\eta)n\) passing rows, for sufficiently small fixed \(\eta>0\).
For fixed sets, color choices and witnessing coordinates of the \(u_{hj}\), at each passing exterior row keep the first fair choice on the selected nonexceptional sites and colors \(j\in R_h'\), when one exists.
Its existence probability is
\[
          q_i\ge1-e^{-2s_i},\qquad
          s_i=\sum_{\substack{h\ {\rm selected},\,h\notin B_n\\
                              j\in R_h'}} p'_{ihj}.
\]
The existence indicators are independent over those rows since the two site sets are disjoint.
If \(d\) is the positive number of active letters, the cap and (1) give
\[
       \sum_i s_i\ge (c-d(\eta+\xi))\lambda_n l/2,\qquad
                        s_i\le d\lambda_n l/n.
\]
Take \(d(\eta+\xi)\le c/2\).
The elementary lower bound \(1-e^{-2x}\ge(1-e^{-2})\min(x,1)\) yields
\[
                 \sum_i q_i\ge c_1\min(\lambda_n l,n)                 \tag{9}
\]
for a fixed \(c_1>0\) independent of further decreases of \(\xi\).

For completeness, write \(m'\) for the number of retained fair choices.
Freeze the indicators, candidates, Gaussian rows and all other draws.
A choice is bad if for at least one mask bit all real and imaginary components of the corresponding sum in (8) are at most \(e^{-v_n}n^{-K}\) in absolute value.
Two choices at the same row cannot be bad for the same mask bit by separation in the witnessing coordinate.
If both are bad for opposite bits, subtraction in that coordinate and division by its coefficient gives the forbidden Gaussian approximation except at a bounded number of rows for each \(h,j\).
Thus at most \(O(l)\) rows can have both choices bad on the Gaussian test.
The possible patterns are determined by \(O(m')\) real affine hyperplanes in \(O(l)\) variables for the rows and \(C''\).
As in [the hyperplane count](Yin_C_F0398_v1.md#spread), contracting the variables slightly takes care of equality in the closed thresholds before counting.
The count is at most \(\exp(C_2 l+\gamma m')\) for any fixed \(\gamma>0\), with \(C_2\) depending on \(\gamma\), by the bound \(\exp(O(l\log(2+m'/l)))\).
Count only patterns arising from admissible variables before contraction.
The conditional probability per pattern is at most \(2^{O(l)-m'}\).
Take \(e^\gamma<2\), drop the Gaussian test indicator after estimating the fair choices and average over the existence indicators.
The probability on the required tests for the specified indices is at most
\[
             \exp(C_3 l-(1-e^\gamma/2)\textstyle\sum_i q_i).
\]
This bound has no dependence on the diagonal data satisfying the count above.

The choices of sets, colors and coordinates cost at most \(\exp(C_4 l\log(e n/l))\), since \(E'\) has size \(2l\).
If \(\lambda_n l\le n\), we have \(\log(e n/l)\le 1+t_n=o(\lambda_n)\).
If \(\lambda_n l>n\), choose \(\xi\) sufficiently small to absorb the entropy by (9), since \(x\log(e/x)\rightarrow0\) at zero.
This leaves \(\exp(-c_2\min(\lambda_n l,n))\) for some \(c_2>0\).
The bound is summable over \(l,n\) and all the probe lists because \(a_n=n^{1-o(1)}\).
Here \(t_n=o(\lambda_n)\) and \(\lambda_n\le\log n\) were used.
Together with the eventual diagonal and Gaussian tests this proves (8).

For (7) take the largest \(2l\) sites for \(E'\) and the largest \(l\) among them for the selected sites.
If \(r_l>0\), at a selected site use all colors with \(\|D_jY_h\|_\infty\ge c_3 r_l\) for \(R_h'\).
For sufficiently small fixed \(c_3>0\) these sets qualify, since the stack of \(D_j\)'s over any remaining spanning list is uniformly injective by (3) and the finite rank exclusions.
Use \(u_{hj}\) given by \(D_jY_h/(c_3r_l)\) in row notation and include the negative forcing at this scale.
By (6) the actual sum for the mask bit is bounded by \(n^{C_5} r_{2l+1}/(c_3 r_l)\), using the polynomial bound on all off-diagonal entries and the bounded diagonal at the exterior row.
Consequently \(r_l\le e^{v_n} n^{C_6} r_{2l+1}\), including the zero case.
Iterating from \(l=2a_n\) proves (7).
No estimate on the values at the first \(2a_n-1\) sites is needed.

<a id="selection"></a>
## Using the same exceptional sites on a disk

Fix a stack of height \(d_0\).
Use the disks \(D'\) of radius \(n^{-1/200}\) and the bounded overlap grid in [the selection by minors](Yin_C_F0643_v1.md#sites).
Let \(\Delta\) be the determinant of the actual bordered three-group system in the chosen coordinates.
On a disk use columns
\[
                 T_{i,\nu}=A_\nu' S_i,\qquad
                  \widetilde T_{i,\nu}=\Delta T_{i,\nu},
\]
clearing any further fixed poles by one common multiplier.
Here and below the same clearing is used on every column of a stack.
The cleared columns and all minors in question have polynomial expression degree \(O(n)\) by the adjugate formula and the fixed channel orders.
Use \(w=n^{1-1/1000}\) and \(\nu_n=n^{-1/2000}\).
At a test point \(z_*\in D'\) require that all nonidentically zero minors be nonzero and, at every order \(r\le d_0\), that at most \(\nu_n n^r\) nonzero minors have log modulus below their log supremum on \(8D'\) by more than \(w\).
Test all site and basis choices before selecting the pool.
The total area of failure tends to zero, including after summing over the polylogarithmic number of probe lists.
Indeed [the oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) on the larger fixed chart disks gives integrated deficit \(O(n^{1-1/400})\) per minor on the grid, using bounded overlap.
There are \(O(n^r)\) minors at order \(r\), so the area cost at that order is \(O(n^{1-1/400}/(w\nu_n))=O(n^{-1/1000})\).
The zero sets removed at each size have area zero.

Take any pool missing fewer than \(\xi n/4\) sites, where \(\xi\) is as in (7).
At \(z_*\) select columns \(T_{h_k,\nu_k}\) with distinct sites by successive distances from the span already selected.
Order the surviving sites by the **largest** residual length among their columns.
For fixed \(0<\delta<\xi/(16(d_0+1))\), if at least \(\lceil\delta n\rceil\) sites have positive length, choose a site among the first \(\lceil\delta n\rceil\) and a maximizing column there.
Remove all those first sites and continue.
If fewer sites have positive length, remove them and stop.
Pad with unused distinct sites from the pool to a total of \(d_0\) sites.
At each stage there are at least \(\delta n\) site choices, so at least \(c_4 n^{d_0}\) ordered lists result for a fixed \(c_4>0\).

For each selected list let \(r\) be the number of unpadded choices.
Write \(v_k\) for the normalized orthogonal residual of selected column \(k\) and \(b_k\) for its residual length.
Complete the \(v_k\)'s to an orthonormal basis, setting \(b_k=0\) for \(k>r\).
For \(\rho=v_k^*\), the order statistic \(r_{\lfloor\xi n/2\rfloor}\) in (7) is at most \(b_k\).
Indeed the missing and removed sites together number less than \(\xi n/2-1\) eventually, and the remaining residual lengths at step \(k\) are at most \(b_k\), with zero residuals after termination.
Therefore off a common set of at most \(2d_0a_n\) sites every column \(T_{i,\nu}\) satisfies
\[
                    |v_k^* T_{i,\nu}|\le e^{o(g)} b_k
                                  \qquad(1\le k\le d_0).
\]
Here (7) is used only \(d_0\) times on each list, with its uniform estimate.
The zero bounds put these columns exactly in the selected span.
For \(k<j\le r\), \(|v_k^* T_{h_j,\nu_j}|\le b_k\).
Back substitution in the selected triangular matrix after dividing each row by \(b_k>0\) thus gives coefficients bounded by \(e^{o(g)}\).
In particular the fixed fraction of sites temporarily removed by the selection does not have to be discarded in this conclusion.

As in the selection by minors we can avoid lists with a deficient pivot or with more than \(a_n\) sites giving some deficient replacement of a pivot column.
Include all possible choices of \(r\), basis indices and row minors.
A deficient selected minor rules out at most \(O(n^{d_0-r})\) completions, and a deficient replacement minor occurs in at most \(O(n^{d_0-r+1})\) pairs of a list and a replacement site.
Thus at most \(O((1+n/a_n)\nu_n n^{d_0})=o(n^{d_0})\) lists are forbidden.
The counts include the finite permutations of the selected positions.
Use one of the remaining lists and any nonzero pivot of its unpadded columns.
All exact span relations on the retained sites persist wherever the pivot is nonzero, since the larger minors vanishing at \(z_*\) vanish identically.
For \(r=0\) this uses the entries themselves and the empty pivot.
For \(r>0\) the replacement numerators in Cramer's rule are bounded on \(8D'\) by \(e^{w+o(g)}\) times the pivot modulus at \(z_*\).
For the denominator use submean at \(z_*\) on a disk containing \(D'\) and lying inside \(8D'\), after subtracting the log supremum on \(8D'\).
The pivot modulus is at least \(e^{-g/10^5}\) times its value at \(z_*\) off relative area \(O(w/g)\).
Consequently on the same good portion of \(D'\), for every \(\nu\) and every \(i\) outside one set \(E\) of at most \((2d_0+1)a_n\) sites,
\[
                 A_\nu' S_i=\sum_{k\le r} c_{i\nu k} A_{\nu_k}' S_{h_k},
                        \qquad |c_{i\nu k}|\le e^{g/10^4}.              \tag{10}
\]
There are at least \(c_4 n^{d_0}/2\) possible lists for large sizes.
For each such choice the sites and \(E\) are fixed across this disk on this member.
The estimates apply in each separate orientation with disjoint choices by avoiding the previously chosen bounded sets of sites.

<a id="matching"></a>
## The first matching and the spectral comparison

Now take any \(i\notin N_R(E\cup J_n)\).
Every site in the expansion from (4)–(5) belongs to the good set of (10).
Use (3) to write \(A_{\nu_k}'=\sum_{j>0}N_* K_{kj}N_j\) with \(K_{kj}\in\mathcal T\) bounded on regular compact sets.
Combining the coefficients gives
\[
              N_* S_i=\sum_{k=1}^r\sum_{j>0}N_* K_{ikj}'N_j S_{h_k},
                   \qquad K_{ikj}'\in\mathcal T,\qquad
                          \|K_{ikj}'\|\le e^{g/1000}.                  \tag{11}
\]
Indeed \(\log n+v_n=o(g)\), and a bounded number of expansion steps uses at most polynomially many terms.
Use zero coefficients on padding sites.
The channel actions are common to every column of the stack, including the two linked orientations when required.
By (2) the extra loss of comparison sites is \(o(n)\).
This is the only change in [the reproduction (4) used on the first lists](Yin_C_F0659_v1.md#stacks).
We explain its effect on the remaining proof.

Use the same [bordered inverse and physical slots](Yin_C_F0659_v1.md#slots), primary cuts, candidate records, identity drives and fixed axis counts as in [the second directions and probability comparison](Yin_C_F0659_v1.md#second), with our \(\xi\) decreased if needed.
The concentration estimate (1) is used for (7) alone.
We specify that the new graph conditions replace the earlier concentration and maximum-diagonal hypotheses only in the first matching.
In particular the independent marks of the cube argument use their own slowly growing intensities from (L-off).
On each first list at \(h_k\) for letter \(j\), prescribe the matrix \(K_{ikj}'\), zeroing the other orientation in the separated construction, using the [whole stable space for identity drives](Yin_C_F0643_v1.md#prescription) as applied to all noisy types in the marked comparison.
In the signed construction use the same coefficient on the two drive lists as in [the first equations with shared probes](Yin_C_F0655_v1.md#polynomials).
The forward and reflected changes differ by exactly the prescribed sign, already included in \(N_j\).
The small Gaussian border ranges and all omitted inputs in the drive equations are the ones in the cited proof.
Their hypotheses use (L-off), (D-trunc), the specified orientation assumptions and sublinear nullities, all unchanged.

Impose the common homogeneous equations on each individual list together with the additional row from any \(\ell=(1,\ell')\).
Summation of the solutions and (11) give both matching equations with first coordinate one and \(\ell'x=0\) for the stacked parameters \(x\).
The cost is at most \(e^{g/100}\) since the right inverses cost \(\exp(O((\log n)^3))\).
Neither \(E\) nor the coefficients of (11) enter the definition of the kernel of [the mixed derivative equations](Yin_C_F0636_v1.md#statement).
Thus normalization gives the lower bound \(e^{-g/20}\) on the restriction of \(\ell\) to this kernel.
For each \(\ell\) count the exceptions from the individual prescriptions and additionally the sites in \(N_R(E\cup J_n)\).
Take the center tolerance \(\kappa\) of [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) **after** the packet length and mark fraction have been fixed.
The new loss is then below \(\kappa n/3\) eventually, by (2).
Use the original small tolerances for the other losses with their total below \(2\kappa n/3\).
The center exception may depend on \(\ell\).
No requirement of successful matching on each actual ordered packet is made.

More explicitly, include (2) at this tolerance and the simultaneous estimate yielding (7) in the tests of the original member before taking any sections.
Use (2) here as a finite-size bound on the maximum over \(|E|\le (2d_0+1)a_n\).
The choices of \(h_k\) and the minor tests at \(z_*\) can be required on that member, along with the second site choices.
The polynomial cost of fixing all these primary indices and the nullity is unchanged.
Every retained corner has its own witnesses for (10).
The exceptional set \(E\) need never be fixed across corners or enumerated in the product experiment.
As in [the primary cube comparison](Yin_C_F0643_v1.md#selection), condition only on the indicated exterior records and use membership in the event of those tests on the remaining product.
The selection of one common base and a pair of alternatives at each distinguished mark uses the original heights and labels.
Each alternative needs only its own second prescription with its common equations and deletions.
At the base all kernels are still the original polynomial lists independent of those alternatives.
Hence [the mixed cancellation](Yin_C_F0636_v1.md#cancellation) and subtraction of the two alternatives give the same second test on the whole kernel ball at each successful mark, even if a particular kernel has zero first projection.
Only the first test uses (11).

This supplies the disk failure bound \(n^{-6}\) with the tests at \(z_*\) as in [the signed selection](Yin_C_F0655_v1.md#selection) or [the separate test](Yin_C_F0647_v1.md#cubes).
The new simultaneous tests hold almost surely eventually.
Their own exceptional probabilities need no summable rate, by [integration of the joint failure bound](Yin_C_F0637_v1.md#heights).
The extra integrated deficit cost was checked before (10), and the relative disk loss \(O(w/g)\) still tends to zero.
Thus [the transfer to all multiplicities](Yin_C_F0659_v1.md#conclusion) applies with the original exponents.
In particular the observation menus, level-independent exclusion spaces, shared probe variables and comparison with the completed middle inverse are unchanged.
The omitted neighborhoods in (11) do not require any additional final compression.
The paired case uses [the first derivative estimate with one unrestricted endpoint](Yin_C_F0655_v1.md#polynomials) and [the paired determinant criterion](Yin_C_F0654_v1.md#statement).
It does not need to change any of the probe domains after selecting the original matrix.
The centered and mean assertions follow from [the centered logarithmic kernel bound](Yin_C_F0510_v1.md#centering) and bounded convergence.
This proves the stated sufficient conditions for any coupling.

<a id="graph"></a>
## Sufficient conditions in terms of the entry laws

Suppose \(|J_n|\le a_n\) almost surely eventually and put
\[
       D_n=\max_h\sum_{j\in\mathcal S,i\ne h}\Pr\{W_{j,ih}\ne0\}.
\]
Then \(\log(2+D_n)=o(t_n)\) suffices for (2) at every fixed depth.
Indeed for a fixed set of size \(l\ge a_n\), the number of crossing nonzero entries, counting colors separately, is a sum of independent indicators with total mean at most \(l D_n\).
Its exponential moment at one is bounded by \(\exp((e-1)l D_n)\).
There are at most \(\exp(l(1+t_n))\) sets of this size.
Thus simultaneously for all these sets their closed neighborhoods of radius one have size at most \(10l(1+t_n+D_n)\) eventually almost surely, by the exponential bound and summation over \(l,n\).
Pad smaller sets to size \(a_n\).
Iterating gives
\[
              |N_R(E\cup J_n)|
              \le 2a_n [10(1+t_n+D_n)]^R=o(n)
                           \qquad(|E|\le a_n),
\]
since \(R\) is fixed.
This use of the support graph permits arbitrary dependence of the set on the entries.

For the laws of the proposition take \(v_n=4\log n\).
Distinct atoms are at distance at least \(1/\sqrt n\) and the mass outside the largest atom is at least \(p_{j,ih}/2\).
On sizes with \(d_n<8\log n\) take \(\lambda_n=\min(\log n,d_n/2)\), \(t_n=\sqrt{\lambda_n}\) and \(B_n=J_n=\varnothing\).
Condition (1) holds with \(c=1/2\) and \(D_n\le d C_0 d_n\), so the graph test holds.
Here (L-off) follows from the uniform entry bound \(d_n^{-1/2}\).
On all remaining sizes apply [the earlier concentration theorem](Yin_C_F0659_v1.md#statement) with \(\alpha_n=4\log n/n\).
Intersect the events for the two deterministic subsequences.

More generally for the smaller degrees one may allow unequal discrete or continuous nonzero laws subject to the original input assumptions and the orientation and graph tests.
For instance one can use \(v_n=4\log n\), lower bounds \(c_0 d_n/n\) on the probability outside each ball of radius \(n^{-4}\), and \(\log(2+D_n)=o(d_n)\) when \(d_n\rightarrow\infty\), \(d_n\le8\log n\) and \(J_n\) is empty.
Use \(\lambda_n=\min(\log n,c_0d_n)\) and \(t_n=\sqrt{\lambda_n\log(2+D_n)}\).

<a id="example"></a>
## A nonconstant numerator with growing nullity

Use [the thirteen-letter realization](Yin_C_F0663_v1.md#obstruction), in particular
\[
      X=W_2,\qquad Y=\sum_{j=1}^{13}W_j,\qquad Z=W_3,\qquad
      Q=\begin{pmatrix}
              W_1& X&0&0\\0&I&Y&0\\0&0&I&Z\\0&0&0&I
         \end{pmatrix}.
\]
Use the same numerator there, of order five with one output channel.
It is strictly expanding and inequivalent to a constant tuple.
The denominator has a freely injective evaluation by triangularity and the semicircle law.
The cited algebraic obstruction rules out the original identity \(N_*\sum_j K_j N_j=N_*\) with stable \(K_j\) at every mark, even with the literal kernel replacements considered there.

Take the laws in the proposition with common \(p=d_n/n\), \(d_n\rightarrow\infty\), \(d_n=o(\log n)\), \(\theta_1={\rm i}\) and the other phases one.
The old logarithmic concentration test fails even when summing over all the colors.
Odd sizes have an alternating first letter, and in fact on the full sequence
\[
                 \dim\ker Q(W)\ge(1-o(1))n(1-p)^{n-1}
                                           \longrightarrow\infty
\]
almost surely for any coupling.
Indeed each isolated site of the first letter gives a kernel vector in the first denominator channel.
Their count \(H_n\) has mean \(m_n=n(1-p)^{n-1}=n^{1-o(1)}\).
Expose the independent support indicators of the first letter one at a time.
The increments in the martingale of conditional expectations of \(H_n\) have form \(u(M-p)\) with \(M\) the next indicator and \(|u|\le2\) determined by the past, since an edge changes at most two isolation indicators.
For \(|t|\le1/2\), the conditional exponential moment of \(t u(M-p)\) is at most \(\exp(C t^2p)\) by Taylor's inequality.
Multiplying the conditional bounds and using exponential Markov in both directions gives
\[
     \Pr\{|H_n-m_n|>\epsilon m_n\}
       \le 2\exp\left(-c_5\min\left(\frac{\epsilon^2 m_n^2}{n d_n},
                                           \epsilon m_n\right)\right)
\]
for each fixed \(\epsilon>0\), by choosing \(|t|\) a sufficiently small constant times \(\min(1,\epsilon m_n/(n d_n))\).
These bounds are summable and the assertion follows by taking a countable sequence of \(\epsilon\)'s.
Thus the conclusion concerns the actual nonconstant spectral problem on singular samples, without a lower bound on the growth rate of \(d_n\).

The example uses zero as the value at an absent edge.
Subtracting the nonzero mean of a single Bernoulli indicator at every off-diagonal entry can instead give a complete support graph, even at the same expected degree of the indicator graph.
In the [failure on the actual columns](Yin_C_F0663_v1.md#dynamic), a dense letter propagates the effect of one isolated site to almost every site.
The passage from (10) to (11) would then require a separate argument for the transported entries.
Neither qualitative (L-off) alone nor a projection of exceptional *sites* before performing the expansion justifies that passage.
The [general almost sure question](../tasks/Yin_T_F0012_v4.md#contract) remains open under arbitrary laws.

## Current assessment

[Selected decision](#decision-slow-sparse-reviewed)

## Assessment history

### Decision slow-sparse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:54 |
| status | open |
| reason | The candidate uses two quantiles of actual solutions and finite propagation through silent factors to obtain an almost sure comparison with growing sparse support. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse almost sure limit](#statement) | All sizes for actual Moore–Penrose outputs at arbitrarily slowly growing degrees, and the general criterion specified in the next section. |
| support | [General conditions](#conditions) | Concentration, support graph and diagonal exceptions, with the specified orientation hypotheses. |
| argument | [Qualitative input](#rates) | The concentration part of the assumptions and its separation from the graph condition. |
| argument | [Depth](#argument) | Stable power, finite propagation and the permitted restriction of the graph. |
| argument | [Actual quantiles](#quantile) | Uniform mixture comparison with the actual physical solutions and common Gaussian masks. |
| argument | [Minor estimates](#selection) | Simultaneous site choices and exceptional sets on the spectral disk. |
| argument | [First matching](#matching) | Reproduction off small neighborhoods, center exceptions, sections and transfer to the limit. |
| argument | [Input laws](#graph) | Sufficient degree and site bounds and the stated distribution of the entries. |
| support | [Growing nullity](#example) | Nonconstant numerator, failure of a previous algebraic test, and many isolated vertices on actual samples. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose outputs at singular denominators. |
| support | [independent Hermitian input arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, moment and truncation hypotheses. |
| dependency | [invertible substitution and stable noise ideal](Yin_C_F0657_v1.md#statement) | Notation for the substitution and stable ideal and the previous maximum comparison. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Permitted exceptional centers for each extra row in the marked test. |
| dependency | [the earlier concentration theorem](Yin_C_F0659_v1.md#statement) | Orientation assumptions, and the earlier conclusion above the logarithmic degree threshold. |
| dependency | [joint flag and level conventions](Yin_C_F0628_v1.md#statement) | Strict flags on the physical groups and the regular-level conventions. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Case with no nonconstant layer. |
| dependency | [sets of colors whose removal destroys spanning](Yin_C_F0657_v1.md#partial) | Sets of letters whose removal destroys spanning and the interpretation of marked concentration. |
| dependency | [the truncated difference estimate (5)](Yin_C_F0441_v1.md#sampling) | Difference probabilities at the truncated scale. |
| dependency | [failure on the actual columns](Yin_C_F0663_v1.md#dynamic) | Propagation of an isolated defect by a dense letter. |
| dependency | [bordered inverse and physical slots](Yin_C_F0659_v1.md#slots) | Bordered system and the allowed physical forcing and Gaussian slots. |
| dependency | [signed units (S4)](Yin_C_F0653_v1.md#signed) | Simultaneous units in the signed subcase. |
| dependency | [factorization (2)](Yin_C_F0657_v1.md#forcing) | Factorization by a final noise and expansion of the stable power. |
| dependency | [ordinary common units](Yin_C_F0628_v1.md#units) | Ordinary input and output selectors. |
| dependency | [the reproduction (4) used on the first lists](Yin_C_F0659_v1.md#stacks) | First prescribed lists and the change to the set of allowable target failures. |
| dependency | [the sparse row estimate](Yin_C_F0657_v1.md#sparse) | Two-point mixtures, uniform comparison with the Gaussian term and the modified entropy range. |
| dependency | [the hyperplane count](Yin_C_F0398_v1.md#spread) | Patterns at closed affine thresholds and their count. |
| dependency | [the selection by minors](Yin_C_F0643_v1.md#sites) | Disk and minor selection with the given fixed sheet restrictions. |
| dependency | [the oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated deficit of the nonzero minors. |
| dependency | [the second directions and probability comparison](Yin_C_F0659_v1.md#second) | Selection of the second directions and use of the primary cuts. |
| dependency | [whole stable space for identity drives](Yin_C_F0643_v1.md#prescription) | Whole stable target for fixed-width identity drives. |
| dependency | [the first derivative estimate with one unrestricted endpoint](Yin_C_F0655_v1.md#polynomials) | Use of the same column variables and both orders in the signed comparison. |
| dependency | [the mixed derivative equations](Yin_C_F0636_v1.md#statement) | Mixed derivative equations on the selected sites. |
| dependency | [the primary cube comparison](Yin_C_F0643_v1.md#selection) | Tests at the member, choices of indices and positive cube. |
| dependency | [the mixed cancellation](Yin_C_F0636_v1.md#cancellation) | Mixed subtraction and test on the whole kernel ball. |
| dependency | [the signed selection](Yin_C_F0655_v1.md#selection) | Signed cube choices after the modified first matching. |
| dependency | [the separate test](Yin_C_F0647_v1.md#cubes) | Separated array version of the simultaneous probability argument. |
| dependency | [integration of the joint failure bound](Yin_C_F0637_v1.md#heights) | Joint failure bound and almost surely eventual tests. |
| dependency | [the transfer to all multiplicities](Yin_C_F0659_v1.md#conclusion) | Rank reduction and passage to the Brown probability for arbitrary flags. |
| dependency | [the paired determinant criterion](Yin_C_F0654_v1.md#statement) | Signed paired determinant test with the original domains. |
| dependency | [the centered logarithmic kernel bound](Yin_C_F0510_v1.md#centering) | Subtraction of disk averages and bounded moment transfer. |
| dependency | [the thirteen-letter realization](Yin_C_F0663_v1.md#obstruction) | Realization and algebraic obstruction on a nonconstant numerator. |
| support | [general almost sure question](../tasks/Yin_T_F0012_v4.md#contract) | Remaining generality of the almost sure question. |

### Decision slow-sparse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:04 |
| status | proved |
| reason | The independent proof check confirms that comparing two nonextreme quantiles leaves only a vanishing fraction of failed centers after the propagation of bounded length. The original force columns then give the marked comparison in both orientation cases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse almost sure limit](#statement) | All sizes for actual Moore–Penrose outputs at arbitrarily slowly growing degrees, and the general criterion specified in the next section. |
| support | [General conditions](#conditions) | Concentration, support graph and diagonal exceptions, with the specified orientation hypotheses. |
| argument | [Qualitative input](#rates) | The concentration part of the assumptions and its separation from the graph condition. |
| argument | [Depth](#argument) | Stable power, finite propagation and the permitted restriction of the graph. |
| argument | [Actual quantiles](#quantile) | Uniform mixture comparison with the actual physical solutions and common Gaussian masks. |
| argument | [Minor estimates](#selection) | Simultaneous site choices and exceptional sets on the spectral disk. |
| argument | [First matching](#matching) | Reproduction off small neighborhoods, center exceptions, sections and transfer to the limit. |
| argument | [Input laws](#graph) | Sufficient degree and site bounds and the stated distribution of the entries. |
| support | [Growing nullity](#example) | Nonconstant numerator, failure of a previous algebraic test, and many isolated vertices on actual samples. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose outputs at singular denominators. |
| support | [independent Hermitian input arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, moment and truncation hypotheses. |
| dependency | [invertible substitution and stable noise ideal](Yin_C_F0657_v1.md#statement) | Notation for the substitution and stable ideal and the previous maximum comparison. |
| dependency | [the prescribed-coordinate test](Yin_C_F0635_v1.md#statement) | Permitted exceptional centers for each extra row in the marked test. |
| dependency | [the earlier concentration theorem](Yin_C_F0659_v1.md#statement) | Orientation assumptions, and the earlier conclusion above the logarithmic degree threshold. |
| dependency | [joint flag and level conventions](Yin_C_F0628_v1.md#statement) | Strict flags on the physical groups and the regular-level conventions. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | Case with no nonconstant layer. |
| dependency | [sets of colors whose removal destroys spanning](Yin_C_F0657_v1.md#partial) | Sets of letters whose removal destroys spanning and the interpretation of marked concentration. |
| dependency | [the truncated difference estimate (5)](Yin_C_F0441_v1.md#sampling) | Difference probabilities at the truncated scale. |
| dependency | [failure on the actual columns](Yin_C_F0663_v1.md#dynamic) | Propagation of an isolated defect by a dense letter. |
| dependency | [bordered inverse and physical slots](Yin_C_F0659_v1.md#slots) | Bordered system and the allowed physical forcing and Gaussian slots. |
| dependency | [signed units (S4)](Yin_C_F0653_v1.md#signed) | Simultaneous units in the signed subcase. |
| dependency | [factorization (2)](Yin_C_F0657_v1.md#forcing) | Factorization by a final noise and expansion of the stable power. |
| dependency | [ordinary common units](Yin_C_F0628_v1.md#units) | Ordinary input and output selectors. |
| dependency | [the reproduction (4) used on the first lists](Yin_C_F0659_v1.md#stacks) | First prescribed lists and the change to the set of allowable target failures. |
| dependency | [the sparse row estimate](Yin_C_F0657_v1.md#sparse) | Two-point mixtures, uniform comparison with the Gaussian term and the modified entropy range. |
| dependency | [the hyperplane count](Yin_C_F0398_v1.md#spread) | Patterns at closed affine thresholds and their count. |
| dependency | [the selection by minors](Yin_C_F0643_v1.md#sites) | Disk and minor selection with the given fixed sheet restrictions. |
| dependency | [the oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated deficit of the nonzero minors. |
| dependency | [the second directions and probability comparison](Yin_C_F0659_v1.md#second) | Selection of the second directions and use of the primary cuts. |
| dependency | [whole stable space for identity drives](Yin_C_F0643_v1.md#prescription) | Whole stable target for fixed-width identity drives. |
| dependency | [the first derivative estimate with one unrestricted endpoint](Yin_C_F0655_v1.md#polynomials) | Use of the same column variables and both orders in the signed comparison. |
| dependency | [the mixed derivative equations](Yin_C_F0636_v1.md#statement) | Mixed derivative equations on the selected sites. |
| dependency | [the primary cube comparison](Yin_C_F0643_v1.md#selection) | Tests at the member, choices of indices and positive cube. |
| dependency | [the mixed cancellation](Yin_C_F0636_v1.md#cancellation) | Mixed subtraction and test on the whole kernel ball. |
| dependency | [the signed selection](Yin_C_F0655_v1.md#selection) | Signed cube choices after the modified first matching. |
| dependency | [the separate test](Yin_C_F0647_v1.md#cubes) | Separated array version of the simultaneous probability argument. |
| dependency | [integration of the joint failure bound](Yin_C_F0637_v1.md#heights) | Joint failure bound and almost surely eventual tests. |
| dependency | [the transfer to all multiplicities](Yin_C_F0659_v1.md#conclusion) | Rank reduction and passage to the Brown probability for arbitrary flags. |
| dependency | [the paired determinant criterion](Yin_C_F0654_v1.md#statement) | Signed paired determinant test with the original domains. |
| dependency | [the centered logarithmic kernel bound](Yin_C_F0510_v1.md#centering) | Subtraction of disk averages and bounded moment transfer. |
| dependency | [the thirteen-letter realization](Yin_C_F0663_v1.md#obstruction) | Realization and algebraic obstruction on a nonconstant numerator. |
| support | [general almost sure question](../tasks/Yin_T_F0012_v4.md#contract) | Remaining generality of the almost sure question. |
| review | [Independent review](../audits/reviews/Yin_R_F0804_v1.md#finding) | Independent review of the two quantiles, propagation through the silent layers and almost sure sparse limit. |
