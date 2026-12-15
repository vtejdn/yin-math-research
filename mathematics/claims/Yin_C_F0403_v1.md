---
author: Yin
---

# The weak Brown law in probability for complex linear forms of independent Lindeberg Wigner arrays

<a id="statement"></a>
## Arbitrary discrete supports and arbitrary pseudovariances

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict uppers of raw second absolute moment one.
Set
\[
       X_n=\sum_j c_j W_j^{(n)},\qquad x=\sum_j c_j s_j,\qquad
                   \sum_j|c_j|^2=1,\qquad D_i=(X_n)_{ii},
\]
where \(s_j\) are free standard semicirculars with faithful normal tracial state \(\tau\).
Assume (L-off) in each active color and
\[
                n^{-1}\sum_i\log(1+|D_i|)\longrightarrow0
                                           \quad\text{in probability}. \tag{1}
\]
The eigenvalue probability \(\mu_n\) of \(X_n\), counting algebraic multiplicities, tends weakly **in probability** to the Brown probability \(\mu\) of \(x\).
For \(U_\nu(z)=\int\log|y-z|\,d\nu(y)\), every \(R>0\) and \(1\le q<\infty\),
\[
                      \|U_{\mu_n}-U_\mu\|_{L^q(D_R)}
                            \longrightarrow0\quad\text{in probability},
                 \qquad D_R=\{z:|z|<R\}.                                \tag{2}
\]
The mean measures converge weakly.
The statements pass by translation and scaling to arbitrary fixed scalar affine forms.
They admit arbitrary dependence over sizes and require no small-ball assumption on the entries.

If (1) is assumed individually for the normalized diagonals of each active color, then the following are equivalent.

* (L-off) holds on every active color.
* The stated weak convergence in probability holds.
* The mean measures converge weakly to \(\mu\).

Under bounded average raw diagonal second moments in each color, the sufficiency conclusion also gives convergence to zero in expectation of every positive finite power of the norm in (2).
Every continuous test of growth \(O(1+|y|^r)\), \(0<r\le2\), has integrals converging in mean absolute error.
The hypotheses of the converse hold then as well.

This is a probability result in the triangular-array part of [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It leaves the almost-sure conclusion under arbitrary couplings unresolved, as well as general noncommutative products.

<a id="proof"></a>
## The smallest singular value at a random planar level

Take \(z\) independent and uniform on \(D_R\), let \(M=X_n-zI\) and order singular values increasingly.
We claim that for every \(a>0\),
\[
                         \mathbb P\{s_1(M)\le e^{-an}\}\longrightarrow0. \tag{3}
\]
For coefficients on one real line through zero, rotation makes \(X_n\) Hermitian and a strip of width \(2e^{-an}\) contains the entire exceptional set.
Otherwise fix two colors with coefficients linearly independent over \(\mathbb R\).
All colors used below are active.

Suppose along a subsequence the event in (3) has probability bounded below positively.
All subsequent limits may be taken on this subsequence.
With probability one \(M\) and every principal submatrix are invertible by polynomial dependence on the independent level.
Use
\[
       G=M^{-1}=s_1^{-1}y w^{\mathsf T}+E,\qquad
       \|y\|=\|w\|=1,\quad
       \|My\|=\|M^{\mathsf T}w\|=s_1,\qquad \|E\|\le1/s_2 .
\]
Thus \(w\) is the conjugate of a left singular vector.
By [the second singular value and the coordinate exclusion](Yin_C_F0401_v1.md#statement), after removing events of probability tending to zero we may assume on the remaining event that
\[
      \|E\|\le e^{o(n)},\qquad
               |y_i|,|w_i|\ge e^{-o(n)}\quad\text{off }o(n)\text{ sites}. \tag{4}
\]
Call the retained sites regular for now.
All occurrences of \(o(1)\) and \(o(n)\) in bounds on this event can be taken deterministic and uniform there.
Indeed (4) follows by diagonal selection at a countable sequence of fixed positive tolerances, decreasing them sufficiently slowly.
If needed, choose the two singular vectors by the first nonzero coordinate projection onto the least singular space and the singular vector equations.

For regular sites \(i,j\), the ratio \(G_{ji}/G_{ii}\) equals \(y_j/y_i\) up to \(e^{-an+o(n)}\), and \(G_{ij}/G_{ii}\) equals \(w_j/w_i\) up to the same error.
In particular all these ratios, and more generally ratios between entries on regular sites, have moduli between \(e^{-o(n)}\) and \(e^{o(n)}\).

<a id="row"></a>
## Testing a Schur complement in each color

For \(I=\{1,\ldots,n\}\setminus\{i\}\) set
\[
                 H^{(i)}=M_{I,I}^{-1},\qquad
             f_i=M_{ii}-M_{i,I}H^{(i)}M_{I,i}=1/G_{ii}.
\]
For fixed \(i\) this is a quadratic polynomial in the real and imaginary parts of the independent row entries \(W_{\alpha,ij}\) for \(j\ne i\).
We use entries oriented from \(i\) to \(j\), conjugating the upper entry whenever \(j<i\).
All coefficients depend only on the independent level, the principal data and the diagonal at \(i\).
In the zero-probability case of singular principal data define this polynomial to be zero.
For \(l=(\alpha,j)\), a change \(d\) of this entry also changes the reflected entry by \(\bar d\).
Block inversion gives the exact identity
\[
    \partial_{l,d}f_i
       =c_\alpha\left(d\,\frac{G_{ji}}{G_{ii}}
                  +\bar d\,\frac{G_{ij}}{G_{ii}}\right)
                    -c_\alpha^2|d|^2 H^{(i)}_{jj}.                      \tag{5}
\]
For \(k\ne j,i\) the mixed change with coordinate \((\beta,k)\) and increments \(\theta,\phi\) is
\[
          -c_\alpha c_\beta
            \left(\theta\bar\phi H^{(i)}_{jk}
                          +\phi\bar\theta H^{(i)}_{kj}\right).          \tag{6}
\]
These identities use the same coefficient on both orientations of a color.

By (L-off), choose \(\eta_n\downarrow0,\ \eta_n\ge n^{-1/4}\) sufficiently slowly that, except at \(o(n^2)\) pairs in the finite set of colors, the normalized tail above \(\eta_n\) is \(o(1/n)\) uniformly.
This follows by averaging and a square-root threshold.
Exclude \(o(n)\) rows so that each remaining row has only \(o(n)\) such exceptions uniformly.
Use the [quadratic row estimates](Yin_C_F0402_v1.md#statement) with this common cutoff, the small-value threshold \(e^{-an/2}\) and change threshold \(u=e^{-an/3}\).
At regular sites \(|f_i|\le e^{-an+o(n)}\).
The expected fraction of rows where the small-value event holds but the estimates fail tends to zero, with no independence between row tests required.
By Markov and a further deterministic tolerance, after removing events of vanishing probability and \(o(n)\) more sites, every remaining regular site has those conclusions.

Consequently for all but \(o(n^2)\) ordered pairs of distinct regular sites \(i,j\), the following hold in every color \(\alpha\).
Let \(G_{ij,\alpha}^{\rm dir}\) denote the direction set in (3) of that row estimate for coordinate \((\alpha,j)\), a subset of the unit circle.

* There exists \(d\) with \(1/n\le |d|\le2\eta_n,\ d/|d|\in G_{ij,\alpha}^{\rm dir}\), for which (5) has modulus at most \(u\).
  In fact for a fresh entry of this law and \(d=W'_{\alpha,ij}-W_{\alpha,ij}\) the conditional expected \(|d|^2\) on the changes failing the listed tests is \(o(1/n)\), holding the sample fixed.
* For each \(\theta\in G_{ij,\alpha}^{\rm dir}\) and any fixed active color \(\beta\), (6) has modulus at most \(u\) for all but \(o(n)\) other sites \(k\), outside a set of \(\phi\) of measure \(o(1)\) for the direction distribution at \((\beta,k)\) in that row.
  This follows from the averaged bound (3) there by a square-root threshold and the exclusion of \(o(n)\) row coordinates.
  The size bounds are uniform in \(\theta\), even though the exceptional sites may depend on it.

Discard pairs for which either orientation fails the conclusions.
There are still only \(o(n^2)\) discarded pairs including those with nonregular sites.

<a id="diagonal"></a>
## Eliminating the quadratic term by comparing the two orientations

For each retained pair we show
\[
                            |H^{(i)}_{jj}|\le e^{-an/12+o(n)} .          \tag{7}
\]
Put \(\epsilon=e^{-an/12}\).
For orientation \(i,j\) form the union over colors of the squared directions
\(\{\theta^2:\theta\in G_{ij,\alpha}^{\rm dir}\}\).

First suppose this union has diameter at most \(\epsilon\).
Take the changes \(d_1,d_2\) in the two fixed colors with real-linearly independent coefficients \(c_1,c_2\), relabeling those colors here.
Divide their inequalities from (5) by \(c_\alpha d_\alpha\).
The coefficients of \(G_{ij}/G_{ii}\) differ by at most \(\epsilon\), and the coefficients of \(G_{ji}/G_{ii}\) agree.
Moreover
\[
              |c_1\bar d_1-c_2\bar d_2|
                    \ge c\max(|d_1|,|d_2|)\ge c/n
\]
for some \(c>0\) at large sizes.
Indeed their unit directions agree up to sign with error \(O(\epsilon)\), and the real map \((p,q)\mapsto c_1p-c_2q\) is invertible.
Subtracting gives (7).
If the same diameter bound holds in just the reverse orientation, apply that proof there and use the exact identity
\[
                   G_{ii} H^{(i)}_{jj}
              =G_{ii}G_{jj}-G_{ij}G_{ji}=G_{jj} H^{(j)}_{ii} .
\]
The diagonal ratio costs only \(e^{o(n)}\).

It remains that both diameters exceed \(\epsilon\).
Choose two directions at \(i,j\) whose squares differ by more than \(\epsilon\), allowing different colors.
For all but \(o(n)\) regular sites \(k\), choose a common direction \(\phi\) in one fixed active color such that both mixed estimates (6) hold.
Indeed each excludes \(o(1)\) of the same probability at those sites.
After dividing by the color factors and by \(\bar\theta\bar\phi\), the resulting two inequalities have the form
\[
              |\theta^2 H^{(i)}_{jk}+\phi^2 H^{(i)}_{kj}|\le C u .
\]
Hence \(|H^{(i)}_{jk}|\le2C u/\epsilon\) at all those \(k\).
The reverse orientation gives \(|H^{(j)}_{ik}|\le2C u/\epsilon\) on another such set.
Take a common regular \(k\).
The exact minor identity
\[
          H^{(i)}_{jk}+\frac{G_{ji}}{G_{ii}}H^{(j)}_{ik}
                           =\frac{G_{jk}}{G_{jj}}H^{(i)}_{jj}           \tag{8}
\]
follows by expanding each deleted inverse as \(G\) minus its pivot outer product on the complementary sites.
Using the entry ratios proves (7) also in this case.

<a id="phase"></a>
## A deterministic phase from the pseudovariances

Write \(T_i=w_i/y_i\) on regular sites.
By (5), (7) and (4), for each of the permitted changes in each active color on the retained pairs we have
\[
                         |d+(T_j/T_i)\bar d|\le e^{-an/12+o(n)} .        \tag{9}
\]
This follows by replacing the two ratios of inverse entries by their singular vector ratios and dividing by \(c_\alpha y_j/y_i\).
Since at least one such change has \(|d|\ge1/n\),
\[
                         \big||T_j/T_i|-1\big|\le e^{-an/12+o(n)} .
\]
The excluded changes have conditional squared mass \(o(1/n)\).
Thus for \(t=T_j/T_i\) the fresh copy satisfies
\[
                  n\mathbb E' |d+t\bar d|^2=o(1)
\]
on each retained pair uniformly.
Centering the fresh variable can only decrease this second moment, so for the deterministic pseudovariance \(\rho_{\alpha,ij}=n\mathbb E W_{\alpha,ij}^2\) we obtain
\[
         1-|\rho_{\alpha,ij}|^2+|t+\rho_{\alpha,ij}|^2
          = n\mathbb E'|W'_{\alpha,ij}
                             +t\overline{W'_{\alpha,ij}}|^2=o(1).       \tag{10}
\]
In particular all the active colors agree to \(o(1)\) in these oriented pseudovariances, and the common value is close to a unit complex number.
No direction was specified in advance.

Choose for each size in the subsequence **one** reference realization on the remaining positive-probability event and put
\[
                       P_i=T_i^{\rm ref}/|T_i^{\rm ref}|
\]
on its regular sites, extending arbitrarily by unit values elsewhere.
This defines a deterministic diagonal unitary \(P\), fixed before the next use of probability bounds.
On all but \(o(n^2)\) ordered pairs its ratios \(P_j/P_i\) satisfy (10) simultaneously in all active colors by the estimate on the moduli for the reference realization.
Each exceptional pair costs at most \(4/n\) per color in the corresponding squared expectation for the normalized entries.
Summing over pairs and using the fixed linear combination gives
\[
              n^{-1}\mathbb E\|(X_n^\circ)^{\mathsf T}P+P X_n^\circ
                                      \|_{\rm HS}^2=o(1),               \tag{11}
\]
where the circle removes the diagonal.
This expectation uses the original array law, since the matching of \(P\) to its deterministic pseudovariances has already been obtained.

For **every** realization in the remaining event, (10) for that sample and for the reference gives \(T_j/T_i=P_j/P_i+o(1)\) outside \(o(n^2)\) pairs.
Choose \(i\) with only \(o(n)\) failures and put \(\lambda=T_i/P_i\).
Then \(|\lambda|,|\lambda|^{-1}\le e^{o(n)}\) and
\[
                     |w_j/\lambda-P_j y_j|\le o(1)|y_j|
                                     \quad\text{off }o(n)\text{ sites}.
\]
The deterministic error and cardinality bounds can be chosen uniformly by a square-root threshold on the fraction of failed pairs.
Thus \(y,w/\lambda\) have combined residual at most \(e^{-an/2}\) and satisfy the [paired-state exclusion](Yin_C_F0401_v1.md#paired) hypotheses by (11), with the level still sampled independently of the arrays under the original law and \(P\) deterministic.
The exclusion applies also along this subsequence, since its proof uses only the hypotheses on the tested sizes.
It says the event has probability tending to zero.
This contradicts its positive lower bound and proves (3).

<a id="limits"></a>
## The planar limit and its converse

Take \(h=\lceil20\log n\rceil\).
By (3) and the [other bottom indices](Yin_C_F0401_v1.md#statement),
\[
                    \frac1n\sum_{i\le h}\log^-s_i(M)
                          \longrightarrow0
                      \quad\text{in joint probability}.
\]
This gives the same convergence in probability after averaging over the level first.
Indeed along any subsequence take a further one on which (1) holds almost surely.
The [full negative log bound](Yin_C_F0398_v1.md#integral) on that sequence gives a tight disk \(L^2\) norm for the displayed variable.
The conditional area of the set where it exceeds a fixed tolerance tends to zero in probability by Markov applied to its expectation.
The product of the square root of this area and the tight bound tends to zero in probability, so the integral tends to zero in probability by Cauchy--Schwarz and arbitrary tolerance.

Take a further subsequence with almost-sure convergence of the integrals on all integer disks by diagonal selection.
Use the [scalar residual criterion](Yin_C_F0398_v1.md#statement) on this subsequence, whose proof applies verbatim along it with (1) almost sure.
All path estimates and the weak singular limit in that proof still hold, since their failure sums restrict to the tested sizes.
This gives the weak convergence and local norms almost surely on the further subsequence.
The subsequence criterion proves the claimed convergences in probability on the original sequence.
For the weak topology one can use any bounded metric for weak convergence of probabilities on the plane.
Bounded continuous tests then give mean weak convergence.
Under the individual diagonal hypotheses the [product converse](Yin_C_F0397_v1.md#statement) at length one proves necessity from mean weak convergence.

Under the moment hypothesis the [mean second-power tails](Yin_C_F0393_v1.md#mean) pass to eigenvalues by [the singular and exterior-power bounds](Yin_C_F0393_v1.md#proof) for degree one.
Bounded continuous cutoffs converge in mean absolute error by boundedness and convergence in probability, so truncation proves the test range.
Finally the [centered kernel estimate](Yin_C_F0393_v1.md#kernel) bounds the potential norms by a disk constant plus the positive log moment.
The uniform expected second moments of the eigenvalue measures bound every fixed moment of this latter integral by Jensen.
This gives uniform integrability for every finite positive power of the norm differences, proving the expectation assertion.

## Current assessment

[Selected decision](#decision-affine-probability-reviewed)

## Assessment history

### Decision affine-probability-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:23 |
| status | open |
| reason | The candidate uses two noncollinear coefficients to suppress the diagonal quadratic term before recovering a deterministic phase from the actual row changes. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Affine Brown law](#statement) | Sufficiency, necessity with individual diagonal controls and the expectation upgrades. |
| argument | [Rank-one inverse](#proof) | Entire proof of the smallest singular estimate and the limit results. |
| support | [Row changes](#row) | Principal Schur polynomial with actual reflected entries and the exceptional sets. |
| support | [Minor comparison](#diagonal) | Two color coefficients on one edge and the exact two-pivot identity. |
| support | [Phase](#phase) | Conditional second moments, deterministic reference and paired exclusion. |
| support | [Limits](#limits) | Integrated criterion, converse and moments. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and (L-off). |
| dependency | [Other singular values](Yin_C_F0401_v1.md#statement) | Random-level estimates on indices above one and on the coordinates of the two singular vectors. |
| dependency | [Paired kernels](Yin_C_F0401_v1.md#paired) | Exclusion after a deterministic diagonal phase and subexponential rescaling. |
| dependency | [Quadratic row](Yin_C_F0402_v1.md#statement) | Weighted directional changes and the actual one-coordinate conditional losses. |
| dependency | [Planar square integral](Yin_C_F0398_v1.md#integral) | Averaging the bottom singular logs. |
| dependency | [Scalar residual](Yin_C_F0398_v1.md#statement) | Pathwise equivalence on a further subsequence. |
| dependency | [Product converse](Yin_C_F0397_v1.md#statement) | Necessity at length one under individual diagonal assumptions. |
| dependency | [Mean input tails](Yin_C_F0393_v1.md#mean) | Second-power tails under bounded average raw diagonal second moments. |
| dependency | [Exterior powers](Yin_C_F0393_v1.md#proof) | Passing the power tails to eigenvalue measures. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform integrability of every fixed power of the local error. |

### Decision affine-probability-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:28 |
| status | proved |
| reason | The Schur complement comparisons force a deterministic phase on the active pseudovariances if an exponential singular loss has nonvanishing probability. The paired-kernel exclusion contradicts this. Independent inspection verifies the proof, the converse and the expectation upgrades. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Affine Brown law](#statement) | Sufficiency, necessity with individual diagonal controls and the expectation upgrades. |
| argument | [Rank-one inverse](#proof) | Entire proof of the smallest singular estimate and the limit results. |
| support | [Row changes](#row) | Principal Schur polynomial with actual reflected entries and the exceptional sets. |
| support | [Minor comparison](#diagonal) | Two color coefficients on one edge and the exact two-pivot identity. |
| support | [Phase](#phase) | Conditional second moments, deterministic reference and paired exclusion. |
| support | [Limits](#limits) | Integrated criterion, converse and moments. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and (L-off). |
| dependency | [Other singular values](Yin_C_F0401_v1.md#statement) | Random-level estimates on indices above one and on the coordinates of the two singular vectors. |
| dependency | [Paired kernels](Yin_C_F0401_v1.md#paired) | Exclusion after a deterministic diagonal phase and subexponential rescaling. |
| dependency | [Quadratic row](Yin_C_F0402_v1.md#statement) | Weighted directional changes and the actual one-coordinate conditional losses. |
| dependency | [Planar square integral](Yin_C_F0398_v1.md#integral) | Averaging the bottom singular logs. |
| dependency | [Scalar residual](Yin_C_F0398_v1.md#statement) | Pathwise equivalence on a further subsequence. |
| dependency | [Product converse](Yin_C_F0397_v1.md#statement) | Necessity at length one under individual diagonal assumptions. |
| dependency | [Mean input tails](Yin_C_F0393_v1.md#mean) | Second-power tails under bounded average raw diagonal second moments. |
| dependency | [Exterior powers](Yin_C_F0393_v1.md#proof) | Passing the power tails to eigenvalue measures. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform integrability of every fixed power of the local error. |
| review | [Independent review](../audits/reviews/Yin_R_F0407_v1.md#finding) | Whole affine probability theorem, including the conditional single changes, two-pivot comparison, phase selection, residual criterion and converse. |
