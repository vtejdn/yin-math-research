---
author: Yin
---

# A scalar Hermitization estimate with independent additive noise and a matrix of small rank

<a id="statement"></a>
## Comparison with a bounded test of singular values

Use the [independent deformation model and sites](Yin_C_F0457_v1.md#statement),
\[
       Z=\sum_j c_j W_j^\circ,\qquad \sum_j|c_j|^2=1,\qquad X=Z+A+L .
\]
Thus the zero-diagonal noise has independent Hermitian colors with centered strict uppers of second absolute moment \(1/n\) and (L-off).
At each size \(A,L\) are jointly independent of these colors, \(\|A\|\le C\) with \(C\) fixed, and \(\operatorname{rank} L=o(n)\) almost surely.
For the singular logarithms put \(J^\pm(Y)=\sum_i\log^\pm s_i(Y)\).
Assume
\[
                           d_n=J^+(L)/n=o(\log n)
                                              \quad\text{almost surely}. \tag{1}
\]
Allow every coupling satisfying these assumptions.
For \(M=X-zI\), write
\[
   U_n(z)=n^{-1}\log|\det M|,\qquad
   T_{n,b_0}(z)=n^{-1}\sum_i\max(-b_0,\min(b_0,\log s_i(M))) .
\]
At zero use the lower endpoint for the bounded test.
On one event of probability one, for every \(0<R<\infty\), on \(D_R=\{|z|<R\}\),
\[
    \lim_{b_0\to\infty}\limsup_n
                 \inf_{0\le c\le d_n}
                \|U_n-c-T_{n,b_0}\|_{L^1(D_R)}=0 .                     \tag{2}
\]
No singular limit is needed for (2).
This is for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), in particular for the [conditional polynomial question](../ledger/Yin_L_F0080_v10.md#deformation).

<a id="proof"></a>
## The ordinary determinant and its logarithms

Work on each fixed positive integer disk radius, also using larger fixed disks.
In the site notation of the deformation result take
\[
 \begin{split}
          &H=M_{T,T},\quad O=T^c,\quad N=|O|,\quad k=|T|+\operatorname{rank} L,\\
          &P=(Z+A)_{O,O}-zI,\qquad
          K=X_{O,T}H^{-1}X_{T,O}-L_{O,O},\qquad S=P-K .
 \end{split}
\]
Then \(k=o(n)\) almost surely.
Exclude the spectra of \(X,X_{T,T}\), both finite, and use the empty-block conventions.
Write
\[
       b=\log n,\qquad h=\lceil200 b\rceil,\qquad
       \ell_i=\log^-s_i(S),\qquad L_h=\sum_{i=1}^h\ell_i
\]
with increasing singular values.

Almost surely the [pathwise input bound](Yin_C_F0393_v1.md#paths) gives
\[
                   n^{-1}\sum_i s_i(Z)^{1/2}=O(1)
\]
by the singular inequality for a fixed sum, and the same bound holds on adding \(A-zI\) uniformly on a bounded disk, or restricting to submatrices.
By the [positive log perturbation bound (7)](Yin_C_F0398_v2.md#proof), uniformly on the disk,
\[
                 J^+(M)\le n d_n+O_R(n) .
\]
Also \(n^{-1}\log^-|\det M|\) has bounded disk \(L^2\) norm by monicity, using the sum of the \(n\) negative log kernels divided by \(n\).
Since \(S^{-1}\) is a compression of \(M^{-1}\),
\[
                \left\|\sum_i\ell_i\right\|_{L^2(D_R)}
                                  \le\|J^-(M)\|_{L^2(D_R)}=o(nb) .      \tag{3}
\]
Thus assertion 2 of the deformation result gives the integrated negative log tail after \(h\).

Define
\[
                G_n=\big(J^+(S)-J^+(K)-J^-(S)+L_h\big)/n .
\]
It follows that
\[
           \lim_{b_0\to\infty}\limsup_n
                          \|G_n-T_{n,b_0}\|_{L^1(D_R)}=0 .             \tag{4}
\]
Indeed \(\operatorname{rank}K\le k\).
The first \(k\) largest positive logs of \(S\) sum to \(J^+(K)+o(n)\) uniformly by the same positive log perturbation bound since \(P\) has bounded normalized singular half-power sum.
The remaining positive logs have uniformly negligible normalized tails by interlacing with \(P\).
For fixed clipped tests, removing \(k\) positive terms and \(h\) negative ones costs \(o(1)\) after normalization.
Comparing the clipped singular laws of \(S,M\) costs \(o(1)\) as well by padding and rank at most \(k+2|T|\).
This proves (4) and asymptotic uniform integrability of \(G_n\) on the disk.

For \(I,J\subset O,\ |I|=|J|\le k\), take the polynomials
\[
                      p_{I,J}(z)=
         \det\begin{pmatrix}H&X_{T,J}\\ X_{I,T}&L_{I,J}\end{pmatrix}.
\]
Let \(a_n\) be \(1/n\) times the log of the maximum absolute coefficient.
Then
\[
 \begin{split}
             &0\le a_n\le d_n+o(1),\\
             &U_n-a_n+L_h/n-G_n\longrightarrow0
                                                    \quad\text{in }L^1(D_R).
 \end{split}                                                           \tag{5}
\]
For the lower bound include \(\det H\), and for the upper bound each matrix on the circle \(|z|=1\) is a restriction of \(L\) plus an error of size at most \(2k\) with singular half-power sum \(O(n)\) uniformly in \(I,J\).
This follows by splitting the error into the three blocks involving \(Z+A\) or the shift.
The perturbation bound and Cauchy give the stated upper estimate.

Each polynomial equals \(\det H\) times the corresponding minor of \(-K\), signed according to the order.
By the [bordered polynomial comparison](Yin_C_F0403_v2.md#minors) their log maximum differs from \(\log|\det H|+J^+(K)\) by \(o(n)\) uniformly, since the binomial factor has log \(o(n)\).
The maximum has log within \(o(n)\) of \(na_n\) in disk \(L^1\) by the degree bound \(|T|\), using the maximum coefficient polynomial for the lower bound.
Now \(\det M=\det H\det S\) gives (5).

<a id="mesh"></a>
## A subharmonic mesh and the second direction

Set \(m=\lceil b^6\rceil,\ w=n/b^{40}\), and
\[
              F_j=\log\big(|\det H|\ \|\textstyle\bigwedge^{N-j}S\|\big)
                                  \qquad(0\le j\le m+1).
\]
Use the [grid with enlarged disks](Yin_C_F0451_v1.md#disks), now with no subtraction of \(nd_n\) in \(F_j\).
Its estimates (2)–(3), including the restriction \(\max|v_j|=o(nb)\) after discarding disks of total area tending to zero, hold for these functions.
In fact the minors extend polynomially as full minors containing \(T\), so \(F_j/n\) is subharmonic and bounded above by \(J^+(M)/n=o(b)\).
Also \(F_0/n=U_n\) has disk \(L^1\) norm \(o(b)\) by monicity and the same upper bound.
As \(S\) differs by rank at most \(k\) from \(P\), whose normalized half-power sum is bounded, the bottom \(m+1\) singular values are bounded above by a fixed pathwise constant.
These are the hypotheses used in the [smoothing and rounding proof](Yin_C_F0451_v1.md#mesh).
All deterministic lists for a fixed number of indices still have cardinality \(n^{1/100+o(1)}\).

Use the [second-loss recovery](Yin_C_F0452_v1.md#statement) with sufficiently small fixed \(\eta>0\).
We justify the transfer here by checking the steps that use the random matrix model.

1. Condition on \(A,L\).
   All [marks](Yin_C_F0441_v1.md#statement) use the entries of \(Z\), so the two directional weights and cut conditions are unchanged.
   In the [pivot construction](Yin_C_F0452_v1.md#pivot), expose marks using \(D_0,T,V_0\) of the deformation result in place of the original reserved interval and sites.
   The independent product law before imposing the event is valid by this selection rule.
   In particular \(H,K\) are fixed in the remaining law.
   The upper event uses the displayed \(F_j,F_{j-1}\), and the scaled minors have multiplier \(e^{-v_j}\det H\).
   The lattice bounds and the upper event suffice for (4) of that construction, since the same bordered identity holds.
   Its submean step uses only this normalization.
2. The deformation result gives all the vector, row and direction tests on both sides, including the larger all-site bound.
   A change at an exterior star alters \(S\) only on that star by exactly the changed entries of \(Z\).
   Thus the [alternative-row estimate](Yin_C_F0452_v1.md#row) from exterior products, and hence its graph and analytic conclusion (5), are unchanged.
   The failure exponent \(20\) is available conditionally for the certificates, and for the prerequisite events with every fixed power along any deterministic sequence of rank fraction tending to zero.
   As in the deformation result these bounds apply eventually almost surely for the random rank condition, by uniformity for some fixed small rank fraction at each required power.
3. For [recovery on the true spaces](Yin_C_F0452_v1.md#common) the lift uses \(X_{T,O}\) as before.
   Use assertion 3 of the deformation result for varying exceptional axes, starting at \(T\), with parameter \(\lfloor10\eta n\rfloor\).
   Its bounds are exactly the same, giving at most \(25\eta n\) dimensions in each orientation.
   The discarded fraction test on \(\sum\ell_j\) follows from (3).
   The jump estimates and successive subtractions depend only on the singular data on \(O\).
   Hence for \(1\le i\le h\) with \(t_i=\ell_{\max(2,i)}\), unit vectors in the span of the first \(i\) right singular vectors have distance at most
\[
                         e^{-t_i+C_\eta(n/b^2+t_i/b)}                  \tag{6}
\]
   from the corresponding common space, for both \(S\) and \(S^{\mathsf T}\).
   This holds on all retained disks except relative area \(o(1)\) uniformly, allowing the further discarded disks in that proof.

<a id="isolated"></a>
## The first direction off a set of small area

Fix \(a>0,\ 0<\tau<a/10,\ \omega>0\).
In addition to the previous errors we may discard disks of total area at most \(C'\omega\), with an absolute overlap constant.
On the remaining disks where
\[
               t=v_1-v_0\ge2h_2+an,\qquad h_2=(v_2-v_1)^+ ,
\]
both first unit right singular directions, for \(S\) and \(S^{\mathsf T}\), admit respective common spaces of dimension at most \(25\eta n\), with distance at most \(e^{-\ell_1/2+\tau n}\) on relative area at least \(1-2/b\).
Here the same choice of the lattice values is used.
We give the changes to the [isolated first loss proof](Yin_C_F0454_v1.md#proof).

Choose phases \(p^{(n)}\) minimizing the energy of \(Z\) in the mark result.
Apply the [phase exclusion with a deformation](Yin_C_F0458_v2.md#statement) on \(D_{R+2}\).
Use its deletion allowance \(\delta_0\) first.
Then use the ordinary cap at a fixed tolerance below \(\min(\delta_0/10,1/100)\) and twice its cap constant, or one if larger, as \(K\) in the exclusion.
All constants are uniform for \(\|A\|\le C\) along the rank schedules, since the second range of exterior estimates uses fixed constants.
The exclusion supplies a bad set of area at most \(\omega\), fixed before sampling the noise.
Drop disks where it covers at least a quarter of the area.
Bounded overlap gives the asserted extra area bound.

For deterministic \(A,L\) along a sequence of rank fraction tending to zero, the single-disk failure bound \(n^{-5}\) in the isolated proof holds on any remaining deterministic disk and triple with \(t=o(nb)\).
In that proof require \(\|Z\|\le n^2\) as part of the event tested.
If the bound fails, averaging the good point test **outside** the bad set still leaves probability at least \(n^{-5}/2\) at some deterministic \(z_0\).
There is no lower bound on \(|z_0|\) needed here.

* The [central selection](Yin_C_F0454_v1.md#selection) works with the same order of choices, taking \(D_0\) for the reserved interval.
  All size, regularity and force hypotheses have the required uniform conditional failure powers, and the norm test on the noise was imposed on the success event.
  The multiplier is now \(e^{-v_1}\det H\).
  The exterior variables still change only the star entries of \(Z\) and the increments are the same on the ordinary matrix, since \(H,K\) are fixed.
  Hence all cofactor estimates and (4) there hold, with no norm bound on the central row or column.
* In the [exterior cube argument](Yin_C_F0454_v1.md#exterior) the two-sided row test applies with the same bounds.
  Its coefficients use scaled adjugates and increments alone.
  Lower bounds for the column combinations come from the central coordinate and the force bound of assertion 1 of the deformation result, using that all positions of the marked groups lie in \(V_0\).
  Thus both orientation tests and the selection with few usable sites apply.
* The [two uses of designations](Yin_C_F0454_v1.md#pairs) only need those conclusions, mark counts, regularity and the normalized minors.
  In the [cancellation argument](Yin_C_F0454_v1.md#change) use the deformation result again for visibility of forced columns and of ordinary inverse columns with the same bounded number of force sites.
  The inverse bound \(e^{h_2+o(n)}\) and the two errors \(e^{-t+2h_2+o(n)}, e^{-t/2+\delta n+h_2+o(n)}\) there depend only on the minor tests.
  Thus the marked ratio estimate is unchanged.
* Use the [phase selection](Yin_C_F0454_v1.md#phase) for the minimizing phases of the noise.
  In selecting a configuration impose the new exclusion whenever its deterministic energy requirement holds, at exponentially small cost.
  The ratio conclusion refers only to \(Z\).
  The vectors with the cap from the ordinary tests lift using the original \(X\), with the same residuals, so the contradiction now uses the new exclusion at the chosen \(z_0\).

This proves the probability bound along any such deterministic sequence.
Consequently it is uniform for some small positive rank fraction and \(t\le\alpha nb\) with a fixed \(\alpha>0\), by choosing a violating sequence through both fractions tending to zero otherwise.
Conditions on the disks before sampling the noise, including the area test, use only the fixed data.
As in the second-direction case, the counting and summability apply for random data satisfying the pathwise hypotheses.
Use the deformation result for removal of varying axes on both lifts.
This proves the stated common first-direction assertion.

<a id="variation"></a>
## In area up to an additive constant

We apply the [two projected measurements](Yin_C_F0448_v1.md#statement) with the new \(K\).
The extension needed is to allow a constant term of rank at most \(\operatorname{rank} L\) in \(K\).
We include its range in \(W\), along with \(\operatorname{ran} X_{O,T}\).
The norm comparison, triangular inverse, and half-precision argument there use only \(S=P-K\), \(\|P\|\le n^3\) eventually and \(K^*|_{W^\perp}=0\).
In the [degree bounds](Yin_C_F0448_v1.md#degrees), factor the extra term through \(\operatorname{rank} L\) coordinates with an identity as auxiliary matrix.
This gives presentation (5) there of size \(k\) by using the block sum with \(H\), so all polynomial bounds and integrated conclusions hold with this \(k\).

Sum the two spaces for right directions to form \(V\), enlarging to at least \(h\) dimensions if needed.
Use the conjugates of the two transpose spaces for the remaining summands in \(W\).
As in the [constant-in-area argument](Yin_C_F0455_v1.md#proof), both dimensions are at most \(50\eta n+o(n)\).
For the first test use \(u=an+C_\eta(n/b^2+\ell_2/b)\).
Indeed on disks outside the isolated case \(\ell_1\le 2\ell_2+an+6w\) at the good points, so (6) suffices.
For the other tests use \(u_j=C_\eta(n/b^2+\ell_j/b)\) for \(2\le j\le h\).
The necessary residual bounds hold on true singular spaces.
All error terms in \(2u+\sum_{j=2}^h u_j\) except \(2an\) integrate to \(o(n)\) by (3), and \(\ell_{h+1}/n\to0\) in disk \(L^1\) for the upper test by monotonicity and (3).
The variation bound for the projected measurements then gives
\[
        \limsup_n \inf_{d\in\mathbb R}
                     \int_{D_R}\min(1, |L_h/n-d|)\,d^2z
                                         \le C_R'(\eta+\omega+a).
\]
Here \(C_R'\) is independent of the three small parameters.
The terms arise respectively from the two dimensions, discarded area and first-direction precision.
Let the three parameters tend to zero through fixed sequences, intersecting their probability-one events, taking \(\tau=a/20\) throughout.
Since \(L_h\ge0\), there are pathwise \(d_n'\ge0\) with \(L_h/n-d_n'\to0\) in area.
By (5) this gives
\[
              U_n-(a_n-d_n')-G_n\longrightarrow0
                                                  \quad\text{in area}.  \tag{7}
\]

<a id="interval"></a>
## Why the constant belongs to the indicated interval

For \(e_n\) the average of \(\log^+|\lambda|\) over the eigenvalues of \(X\), \(U_n-e_n\) is bounded in disk \(L^2\) by the [centered kernel](Yin_C_F0393_v1.md#kernel).
Since \(G_n\) is uniformly integrable asymptotically, (7) first implies that \(a_n-d_n'-e_n\) is bounded, and then that the convergence is in disk \(L^1\).
Put \(c_n'=a_n-d_n'\), so \(c_n'\le d_n+o(1)\).
The choices of \(c_n'\) for any two fixed positive integer disks differ by \(o(1)\) by restricting to their common part.
We may use the choice from the first disk throughout.

On \(r\le|z|\le2r\), for each fixed \(r\ge1\) we have
\[
          G_n(z)\le n^{-1}J^+(P)+o(1)
                            \le\log|z|+C_*/\sqrt r+o(1).
\]
Indeed the top \(k\) comparison above leaves the remaining positive logs bounded by those of \(P\) by interlacing.
For the last inequality use \(s_i(P)\le |z|+s_i((Z+A)_{O,O})\) in decreasing order and \(\log(1+x)\le2\sqrt x\) for \(x\ge0\).
The pathwise \(C_*\) is independent of \(r\).
By monicity the circular mean of \(U_n(z)\) at any radius is at least its log radius, by factoring and taking the circular mean of each logarithm.
Average \(U_n-c_n'-G_n\) over the annulus and pass to the limit.
Then \(\liminf c_n'\ge-C_*/\sqrt r\), hence \(\liminf c_n'\ge0\) by taking integer \(r\to\infty\).
Clipping \(c_n'\) to \([0,d_n]\) thus costs \(o(1)\).
The \(L^1\) version of (7) and (4) prove (2).

## Current assessment

[Selected decision](#decision-additive-reviewed)

## Assessment history

### Decision additive-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:57 |
| status | open |
| reason | Independent noise controls variation of the negative singular logarithms after removal of a small-rank deformation, up to a nonnegative constant. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | Disk approximation by two-sided clipping, up to a constant between zero and the normalized positive logs of the small-rank term. |
| argument | [Ordinary square](#proof) | Negative tail, clipped tests, positive logs and bordered polynomials. |
| support | [Disk selection](#mesh) | Subharmonic inputs and recovery of the singular spaces from the second loss. |
| support | [Leading directions](#isolated) | Transfer of the first direction proof with a conditional exceptional area. |
| support | [Area](#variation) | Rational presentation and projected losses. |
| support | [Disk limit](#interval) | Uniform integrability and the two endpoint bounds. |
| dependency | [Independent deformation model and sites](Yin_C_F0457_v1.md#statement) | Conditional construction of the eliminated sites, normalization, integrated tail and removal of exceptions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar convergence under weak input assumptions. |
| dependency | [Conditional polynomial question](../ledger/Yin_L_F0080_v10.md#deformation) | Proposed conditional route. |
| dependency | [Pathwise input bound](Yin_C_F0393_v1.md#paths) | Almost-sure half-power control on the zero-diagonal terms. |
| dependency | [Positive log perturbation bound (7)](Yin_C_F0398_v2.md#proof) | Positive log cost of adding a perturbation over few or all singular directions. |
| dependency | [Bordered polynomial comparison](Yin_C_F0403_v2.md#minors) | Degree and exterior powers comparison for the bordered minors. |
| dependency | [Grid with enlarged disks](Yin_C_F0451_v1.md#disks) | Disk grid, lattice levels and upper and typical estimates. |
| dependency | [Smoothing and rounding proof](Yin_C_F0451_v1.md#mesh) | Subharmonic smoothing and rounding on the grid. |
| dependency | [Second-loss recovery](Yin_C_F0452_v1.md#statement) | Precision and target form of both flags. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Independent mark representation and phase criterion. |
| dependency | [Pivot construction](Yin_C_F0452_v1.md#pivot) | Conditioning, graph certificate and scaled pivots. |
| dependency | [Alternative-row estimate](Yin_C_F0452_v1.md#row) | Exterior volume and alternative test. |
| dependency | [Recovery on the true spaces](Yin_C_F0452_v1.md#common) | Common spaces, area and telescoping. |
| dependency | [Isolated first loss proof](Yin_C_F0454_v1.md#proof) | Single-disk probability reduction. |
| dependency | [Phase exclusion with a deformation](Yin_C_F0458_v2.md#statement) | Independent bad levels of small area and exclusion off them. |
| dependency | [Central selection](Yin_C_F0454_v1.md#selection) | Common exterior product event. |
| dependency | [Exterior cube argument](Yin_C_F0454_v1.md#exterior) | Labels, row test and the two orientations. |
| dependency | [Two uses of designations](Yin_C_F0454_v1.md#pairs) | Ordinary and marked pair argument. |
| dependency | [Cancellation argument](Yin_C_F0454_v1.md#change) | Control of the inverse factors and actual marked increments. |
| dependency | [Phase selection](Yin_C_F0454_v1.md#phase) | Minimizing phases and restriction to capped sites. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Projected losses and the two required precisions. |
| dependency | [Degree bounds](Yin_C_F0448_v1.md#degrees) | Auxiliary sizes with a direct low-rank term. |
| dependency | [Constant-in-area argument](Yin_C_F0455_v1.md#proof) | Combining both singular tests using disk overlap and sending the fixed tolerances to zero. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform planar norms of the centered logarithm. |

### Decision additive-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:02 |
| status | proved |
| reason | The deformation estimates yield a disk comparison up to one nonnegative offset with the stated upper bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparison](#statement) | Disk approximation by two-sided clipping, up to a constant between zero and the normalized positive logs of the small-rank term. |
| argument | [Ordinary square](#proof) | Negative tail, clipped tests, positive logs and bordered polynomials. |
| support | [Disk selection](#mesh) | Subharmonic inputs and recovery of the singular spaces from the second loss. |
| support | [Leading directions](#isolated) | Transfer of the first direction proof with a conditional exceptional area. |
| support | [Area](#variation) | Rational presentation and projected losses. |
| support | [Disk limit](#interval) | Uniform integrability and the two endpoint bounds. |
| dependency | [Independent deformation model and sites](Yin_C_F0457_v1.md#statement) | Conditional construction of the eliminated sites, normalization, integrated tail and removal of exceptions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar convergence under weak input assumptions. |
| dependency | [Conditional polynomial question](../ledger/Yin_L_F0080_v10.md#deformation) | Proposed conditional route. |
| dependency | [Pathwise input bound](Yin_C_F0393_v1.md#paths) | Almost-sure half-power control on the zero-diagonal terms. |
| dependency | [Positive log perturbation bound (7)](Yin_C_F0398_v2.md#proof) | Positive log cost of adding a perturbation over few or all singular directions. |
| dependency | [Bordered polynomial comparison](Yin_C_F0403_v2.md#minors) | Degree and exterior powers comparison for the bordered minors. |
| dependency | [Grid with enlarged disks](Yin_C_F0451_v1.md#disks) | Disk grid, lattice levels and upper and typical estimates. |
| dependency | [Smoothing and rounding proof](Yin_C_F0451_v1.md#mesh) | Subharmonic smoothing and rounding on the grid. |
| dependency | [Second-loss recovery](Yin_C_F0452_v1.md#statement) | Precision and target form of both flags. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Independent mark representation and phase criterion. |
| dependency | [Pivot construction](Yin_C_F0452_v1.md#pivot) | Conditioning, graph certificate and scaled pivots. |
| dependency | [Alternative-row estimate](Yin_C_F0452_v1.md#row) | Exterior volume and alternative test. |
| dependency | [Recovery on the true spaces](Yin_C_F0452_v1.md#common) | Common spaces, area and telescoping. |
| dependency | [Isolated first loss proof](Yin_C_F0454_v1.md#proof) | Single-disk probability reduction. |
| dependency | [Phase exclusion with a deformation](Yin_C_F0458_v2.md#statement) | Independent bad levels of small area and exclusion off them. |
| dependency | [Central selection](Yin_C_F0454_v1.md#selection) | Common exterior product event. |
| dependency | [Exterior cube argument](Yin_C_F0454_v1.md#exterior) | Labels, row test and the two orientations. |
| dependency | [Two uses of designations](Yin_C_F0454_v1.md#pairs) | Ordinary and marked pair argument. |
| dependency | [Cancellation argument](Yin_C_F0454_v1.md#change) | Control of the inverse factors and actual marked increments. |
| dependency | [Phase selection](Yin_C_F0454_v1.md#phase) | Minimizing phases and restriction to capped sites. |
| dependency | [Two projected measurements](Yin_C_F0448_v1.md#statement) | Projected losses and the two required precisions. |
| dependency | [Degree bounds](Yin_C_F0448_v1.md#degrees) | Auxiliary sizes with a direct low-rank term. |
| dependency | [Constant-in-area argument](Yin_C_F0455_v1.md#proof) | Combining both singular tests using disk overlap and sending the fixed tolerances to zero. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform planar norms of the centered logarithm. |
| review | [Independent review](../audits/reviews/Yin_R_F0463_v1.md#finding) | All transfers under conditioning, exterior signs, projected measurements, clipping, uniform integrability and both endpoints. |
