---
author: Yin
---

# Complex linear forms under truncated diagonal negligibility

<a id="statement"></a>
## Weak convergence and the scalar left by diagonal outliers

Throughout, including in the converse, use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) after normalization.
Set
\[
        X=\sum_\alpha c_\alpha W_\alpha^{(n)},\qquad
        x=\sum_\alpha c_\alpha s_\alpha,\qquad
        \sum_\alpha |c_\alpha|^2=1,\qquad D_i=X_{ii},
\]
with free standard semicirculars \(s_\alpha\).
Assume (L-off) on each active color and
\[
              n^{-1}\sum_i\min(1,|D_i|^2)\longrightarrow0
                                             \quad\text{in probability}.  \tag{1}
\]
This follows from (D-trunc) in every active color.
No diagonal centering, moment bound or log bound is needed.
Then the empirical eigenvalue probability \(\mu_n\) of \(X\), with algebraic multiplicities, converges weakly in probability to the Brown probability \(\mu\) of \(x\).
In particular the mean measures converge weakly.
These conclusions and the potential statements below also apply after any fixed nonzero scalar rescaling and translation, by changing the planar variable.
No dependence assumption across sizes or restriction on the geometry of the strict upper laws is needed.

Let \(U_\nu(z)=\int\log|y-z|\,d\nu(y)\), \(\ell(\nu)=\int\log^+|y|\,d\nu(y)\).
There is a nonnegative scalar \(b_n\), given [below](#minors) by coefficients of polynomials of degree \(o_{\mathbb P}(n)\) from an exceptional principal block and its incident edges, such that
\[
 \begin{split}
          U_{\mu_n}-b_n&\longrightarrow U_\mu
                    \quad\text{in probability in every finite }
                       L^p_{\rm loc}(\mathbb C),\quad p\ge1,\\
           \ell(\mu_n)-b_n&\longrightarrow \ell(\mu)
                                      \quad\text{in probability},\\
                0\le b_n&\le d_n+o_{\mathbb P}(1),\qquad
                        d_n=\frac1n\sum_i\log^+|D_i|.                   \tag{2}
 \end{split}
\]
In particular the ordinary potential convergence holds if and only if \(b_n\to0\) in probability, already for \(L^1\) on one disk of positive radius.
The centered potentials \(U_{\mu_n}-\ell(\mu_n)\) converge to \(U_\mu-\ell(\mu)\) in every indicated norm with every finite positive moment of the error tending to zero.
This expectation assertion does not require integrability of \(\ell(\mu_n)\).

<a id="converse"></a>
## Two classes admitting a diagonal formula and a converse

Suppose in addition to (1) that at least one of the following holds.

1. For some unit complex scalars \(\omega_n\), possibly sample dependent,
   \(\sum_i|\Im(\omega_n D_i)|^2=O_{\mathbb P}(n)\).
2. \(n^{-1}\sum_i\min(\log^+|D_i|,\log n)\to0\) in probability.

Under (L-off) we then have \(b_n=d_n+o_{\mathbb P}(1)\), so one can use \(d_n\) in (2).
Also within these classes (L-off) on all active colors is **necessary** for even the mean weak conclusion.
Thus this is an equivalence for weak convergence in probability and for mean weak convergence.
The second class includes \(o_{\mathbb P}(n/\log n)\) arbitrarily large complex spikes above modulus one.
The first includes arbitrary real diagonal spikes, or spikes on any one line through zero.
Under bounded average raw diagonal second moments the [ordinary expectation and power conclusions](Yin_C_F0403_v1.md#statement) still hold.

The proof concerns [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) in probability.
It does not establish summability of deviations or identify \(b_n\) with \(d_n\) for every complex diagonal in (1).

<a id="proof"></a>
## Eliminating the principal block

Write \(M=X-zI\) at an independent planar level \(z\) uniform on any disk \(\{|z|<R\}\).
Every principal submatrix is invertible almost surely by monicity up to sign.
Choose \(T_*= \{i:|D_i|>1\}\), and take the [reserved rows and exceptional set](Yin_C_F0416_v1.md#choice) \(A,T\) with this initial set and the active off-diagonal arrays.
Put \(O=T^c\), \(k=|T|\),
\[
       H=M_{T,T},\qquad K=M_{O,T}H^{-1}M_{T,O},\qquad S=M_{O,O}-K.
\]
Use the usual empty-block conventions.
We may discard events of probability tending to zero where \(k>n/2\).
Importantly \(T\) is independent of the level.

On each fixed annulus \(0<z_0\le |z|<R\), apply the [elimination estimate](Yin_C_F0416_v1.md#statement) to \(-S/z\) at \(q=1\), with coefficients \(-c_\alpha/z\) and bounded remaining diagonal \(-D_i/z\).
The uniform distribution restricted to the annulus is still independent of the inputs.
Both range conditions follow from Hermitian reflection before the scalar combination, and the correction is determined by the permitted data.
All choices of \(z_0,R\) use the same sets since the construction is independent of the fixed compact coefficient bounds.
In increasing singular order the normalized negative log excess of \(S\) above large fixed thresholds tends to zero in the iterated probability sense of that estimate, from the **second** index on.
The bounded rescaling only translates the threshold by a bounded amount on this annulus.
Thus for every \(a>0\) it remains to show
\[
                        \mathbb P\{s_1(S)\le e^{-an}\}\to0 .            \tag{3}
\]
For collinear coefficients a rotation makes \(X\) Hermitian, so
\(S^{-1}=(M^{-1})_{O,O}\) has norm bounded by the reciprocal distance of the level to the coefficient line.
This gives (3).
For other coefficients suppose (3) fails along a subsequence with probability bounded below positively.
We work on the annulus and may take \(z_0\) arbitrarily small at the end.

<a id="gaps"></a>
## Small coordinates of the extended vectors

On this event write
\[
            (M^{-1})_{O,O}=S^{-1}=s_1(S)^{-1}y w^{\mathsf T}+E,\qquad
           \|E\|\le1/s_2(S)\le e^{o(n)},
\]
where \(y,w\) are unit right and conjugated left singular vectors of \(S\) for \(s_1(S)\).
Here and below take deterministic error tolerances tending to zero sufficiently slowly after removing events of vanishing probability.
Extend \(y\) to \(\widetilde y\) by \(-H^{-1}M_{T,O}y\) on \(T\), and extend \(w\) to \(\widetilde w\) using \(M^{\mathsf T}\) in the same prescription.
Their residuals for \(M,M^{\mathsf T}\) have norms \(s_1(S)\), and their coordinates on \(T\) need no bound.

For each \(b,\rho>0\), with probability tending to one fewer than \(\rho n\) ordinary coordinates of each of these vectors have modulus at most \(e^{-bn}\).
Here ordinary refers to \(O\).
We spell out the changes to [the principal submatrix argument](Yin_C_F0401_v1.md#gaps).
For every fixed \(v,\omega>0\), the first paragraph there gives, with probability tending to one, at most \(\omega n\) singular values up to \(e^{-4vn}\) for **every** principal submatrix of \(M\).
That proof uses the projection trace, the independent reflected lists and the off-diagonal row test alone.
Diagonal terms are frozen without any size requirement, since the restored row is tested only on the remaining columns.

Take \(0<\rho<1\), \(10v<\min(a,b)\), and \(\omega\) from the [independent rectangle test](Yin_C_F0401_v1.md#linear) for fraction \(\rho/2\).
The spread in the elimination estimate gives a fixed positive fraction of ordinary coordinates above \(e^{-vn/2}\) in modulus.
If \(\widetilde y\) has the indicated small coordinates, choose a set \(J\) of \(\lceil\rho n/2\rceil\) of them in \(O\), and write \(B=J^c\) in the full space.
The off-diagonal part \(X^\circ\) has norm at most \(n^3\) with probability tending to one by its Frobenius second moment.
Then \(\|M_{B,B}\widetilde y_B\|\le e^{-9vn}\), so projection onto its right singular space up to \(e^{-4vn}\) costs at most \(e^{-5vn}\) in norm, regardless of \(\|\widetilde y_B\|\).
Extend this projection by zero on \(J\).
Its image under \(M\) on \(J\) has norm \(o(e^{-vn})\), since the omitted coordinates on \(J\) were small and \(|D_i|\le1\) there.
Yet the projection retains a fixed positive fraction of coordinates at least \(e^{-vn}\) in modulus on \(B\).
The rectangle test excludes this for all \(J\) at once, using the principal space or zero if its dimension exceeds \(\omega n\).
For a fixed \(J\) this choice uses no cross entries.
The same argument for the transpose gives the assertion for \(\widetilde w\).
In particular on all but \(o(n)\) sites we have
\[
                  i\in O,\qquad |y_i|,|w_i|\ge e^{-o(n)}.              \tag{4}
\]

<a id="phase"></a>
## The independent row test still uses the original matrix

Apply [the quadratic changes](Yin_C_F0403_v1.md#row), [two-orientation identities](Yin_C_F0403_v1.md#diagonal) and [pseudovariance argument](Yin_C_F0403_v1.md#phase) to \(G=M^{-1}\) at the sites of (4).
Here is the exact scope of that application.

* The approximation by the outer product is used only on entries of \(G_{O,O}\).
  There every ratio in the proof on sites of (4) costs at most \(e^{o(n)}\), and the entry ratios in a single pivot column or row have errors at most \(e^{-an+o(n)}\) relative to the corresponding vector ratios.
  In particular \(|1/G_{ii}|\le e^{-an+o(n)}\).
* The polynomial tested at a fixed site is the **original** single-site Schur complement, with the other \(n-1\) sites held fixed.
  It has the original independent entry laws before any choices of \(T\) or regular sites.
  The [quadratic row estimates](Yin_C_F0402_v1.md#statement) at small-value threshold \(e^{-an/2}\) and difference threshold \(e^{-an/3}\) exclude only \(o(n)\) rows in probability where the value is small but the estimates fail.
  We intersect the remaining sites with (4).
  The tests require no bound on the coefficients, including the frozen diagonal and principal inverse.
* For retained pairs \(i,j\) and a third regular site when needed, all inverse entries in the deleted-minor identities are given by the full matrix.
  Thus equations (5)–(8) of the cited proof still apply, including the use of two noncollinear colors for nearly coincident directions.
  The result is \(|(M_{i^c,i^c}^{-1})_{jj}|\le e^{-an/12+o(n)}\) off \(o(n^2)\) ordered pairs.
  The notation here means the inverse after deleting \(i\).
  Equations (9)–(11) of that proof now give one deterministic diagonal unitary \(P\) by using one reference realization at each size.

In detail the conclusion about \(P\) is
\[
        \frac1n\mathbb E\|(X^\circ)^{\mathsf T}P+P X^\circ\|_{\rm HS}^2
                       \to0,\qquad
       |\widetilde w_i/\lambda-P_i\widetilde y_i|
                   \le o(1)|\widetilde y_i|\quad\text{off }o(n)
                   \text{ sites},                                    \tag{5}
\]
for sample scalars \(|\lambda|,|\lambda|^{-1}\le e^{o(n)}\).
The first assertion is for the original laws since it compares deterministic pseudovariances with the reference phases.
The second follows by matching the ratios of \(w_i/y_i\) to these phases at all but \(o(n^2)\) pairs and fixing a good base site.
The combined residual of \(\widetilde y,\widetilde w/\lambda\) is at most \(e^{-an/2}\).

We use [the exclusion of a common phase](Yin_C_F0401_v1.md#skew) with the following modifications.
Choose \(\theta_0>0\) sufficiently small compared with the dimension fraction in the rectangle test there for \(\lambda_{\rm rows}=1/4\).
Let \(F_0\) consist of \(T\) and the largest \(m_0=\lfloor\theta_0 n\rfloor\) coordinates in modulus of \(y\) on \(O\).
By (4) the norm \(s_0\) outside \(F_0\) is at least \(e^{-o(n)}\).
The [large-scale recurrence](Yin_C_F0416_v1.md#visibility), equation (7) there at \(m_0\), bounds every remaining coordinate by \(C_{\theta_0}s_0/\sqrt n\).
Adjoin to \(F_0\) the \(o(n)\) exceptions in (5) and the deterministic exceptional columns of equation (9) of the phase exclusion.
Write \(F\) for this union, \(I=F^c\), \(s=\|\widetilde y_I\|\).
Thus \(|F|\le 4\theta_0 n,\ s\ge s_0/2\), and \(\widetilde y_I/s\) has norm one with a fixed cap times \(1/\sqrt n\).

In the two residual equations on \(I\) write \(\widetilde w_I/\lambda=P_I\widetilde y_I+v\), \(\|v\|=o(s)\).
Their sum after multiplying the first by \(P_I\) gives equation (11) of the exclusion with the two extended vectors and error \(O_{\ell^2}(e^{-an/2})\).
The phase error matrix on \(I\) obeys the clipped estimate (9) there by the first part of (5).
The diagonal contribution after dividing by \(s\) is \(o(1)\) by (1) and the cap, since \(|D_i|\le1\) on \(I\).
The term \((M^{\mathsf T})_{I,I}v\) after this division is \(o(1)\) off at most \(\theta_0 n/2\) rows by the clipped triangle estimate and the same diagonal bound.
The two terms using columns of \(F\) are kept in their entirety.

Since \(|z|\ge z_0\), this puts \(\widetilde y/s\) arbitrarily close in norm to the space spanned by the coordinate axes of \(F\) and at most \(\theta_0 n\) additional erased rows, together with the columns on \(I\) of \(M_{I,F},P_I^{-1}(M^{\mathsf T})_{I,F}\) extended by zero.
Its dimension is at most \(13\theta_0 n\).
The [last rectangle argument](Yin_C_F0401_v1.md#skew) now gives exactly the same contradiction.
Indeed a fixed positive fraction of ordinary retained coordinates exceed \(1/(2\sqrt n)\) by the cap, the space is fixed before the independent rectangle inside \(I\) is exposed for each fixed choice of sets, and the image of the approximation error on \(I\) is controlled by the clipped triangle bound and the bounded diagonal there.
The test allows arbitrary sizes of the coordinates on \(F\).
Thus neither unbounded extension nor unbounded diagonal on \(T\) requires a norm estimate for \(M\).
This proves (3).

<a id="minors"></a>
## The polynomial factor of small degree

Write \(J^\pm(B)=\sum_i\log^\pm s_i(B)\).
By (3) and the result from index two on, the negative singular logs of \(S\) have negligible normalized tails in joint probability on each annulus.
The weak singular limit for \(S\) is that of \(|x-z|\) at an independent level, in the sense that bounded continuous test differences tend to zero in joint probability.
Indeed [the zero-diagonal comparison](Yin_C_F0397_v1.md#weak) applies first at any fixed level and hence at the independent level by integration.
The combined diagonal adds a small-norm and a small-rank term by (1).
The compression and correction cost only \(O(k)\) in rank after padding.
Thus
\[
         n^{-1}J^-(S)-\tau\log^-|x-z|\longrightarrow0
                                               \quad\text{in probability}.
\]
One may first clip to bounded continuous tests and then remove the free clip, since the free log is finite almost everywhere by the [Brown potential formula](../literature/pdf/HS07--author.pdf#page=8).

Similarly,
\[
       \frac{J^+(S)-J^+(K)}n-\tau\log^+|x-z|
                          \longrightarrow0\quad\text{in probability}. \tag{6}
\]
In fact the top \(k\) positive singular logs of \(S\) sum to \(J^+(K)+o_{\mathbb P}(n)\) by [the perturbation estimate (7)](Yin_C_F0398_v2.md#proof), since \(K\) has rank at most \(k\), \(M_{O,O}\) has squared Hilbert--Schmidt norm \(O_{\mathbb P}(n)\) and \(k=o_{\mathbb P}(n)\).
For the rest use the rank inequality shifting the decreasing singular indices by \(k\) and the same squared norm bound for the upper tail.
This proves (6).

For \(0\le r\le\min(k,n-k)\) and \(I,J\subset O\) of size \(r\), form
\[
                p_{I,J}(z)=\det
       \begin{pmatrix}
            H & M_{T,J}\\ M_{I,T} & 0_{r,r}
       \end{pmatrix}.
\]
These polynomials have degree at most \(k\), and include \(\det H\).
Define \(b_n\) to be \(1/n\) times the logarithm of the largest absolute coefficient over all of them, including all powers from zero through \(k\).
It is finite and nonnegative by the leading coefficient of \(\det H\), also when \(k=0\).
At almost every level the largest entry magnitude \(P_{\max}(z)=\max_{I,J}|p_{I,J}(z)|\) satisfies
\[
      P_{\max}(z)
       \le |\det H|\exp J^+(K)
       \le P_{\max}(z)\max_{r\le\min(k,n-k)}\binom{n-k}{r}.             \tag{7}
\]
Indeed the matrix at size \(r\) of those entries is \((-1)^r\det H\) times the \(r\)-th exterior power of \(K\).
The maximum operator norm occurs at a product of the singular values above one.
The logarithm of the binomial factor is \(o_{\mathbb P}(n)\).

On each fixed disk, \(\log P_{\max}\le n b_n+\log(k+1)+k\log^+ R\).
For a polynomial attaining the defining coefficient, factor it as \(c\prod_{j=1}^l(z-a_j)\).
Then \(e^{n b_n}\le |c|\prod_{j=1}^l(1+|a_j|)\).
The functions \(\log|z-a|-\log(1+|a|)\) have uniformly bounded \(L^p\) norms there for every finite \(p\ge1\) by the [centered log kernel](Yin_C_F0393_v1.md#kernel).
Together these bounds and (7) imply
\[
          n^{-1}(\log|\det H|+J^+(K))-b_n\to0
\]
in probability in every such disk norm.
Also \(b_n\le d_n+o_{\mathbb P}(1)\).
For this last assertion each bordered matrix on \(|z|=1\) is the diagonal on \(T\) padded with zeros plus an error of squared Hilbert--Schmidt norm \(O_{\mathbb P}(n)\) uniformly in the choices.
The same perturbation estimate on at most \(2k\) singular values bounds its log absolute determinant above by \(n d_n+o_{\mathbb P}(n)\), uniformly.
Apply the coefficient bound on the circle.

By \(\det M=\det H\det S\) we have now proved \(U_{\mu_n}(z)-b_n-U_\mu(z)\to0\) in joint probability, first on each annulus and then on the disk by shrinking the inner radius.

<a id="limits"></a>
## Removing the random level

The centered potentials \(U_\nu-\ell(\nu)\) have deterministic uniform bounds on every fixed disk in every finite \(L^p,\ p\ge1\), by the centered kernel estimate.
In particular \(\ell(\mu_n)-b_n\) is tight, by subtracting the centered potential at the independent level from \(U_{\mu_n}(z)-b_n\).
Consequently the \(L^{2p}\) norms of the errors \(U_{\mu_n}-b_n-U_\mu\) are tight.
For any fixed tolerance the area of its exceedance tends to zero in probability by integration and Markov.
Cauchy--Schwarz on that area proves the first assertion of (2).

Applying the distributional Laplacian to smooth compactly supported tests removes the constant \(b_n\) and yields convergence of their integrals in probability.
This gives weak convergence in probability since the limit has full mass, for example by extracting almost-sure convergence for a countable determining class along further subsequences.
Bounded continuous tests give the mean assertion.
By [continuity of the centered kernel into disk norms](Yin_C_F0393_v1.md#kernel), weak convergence gives the centered norm limits in probability with uniform deterministic bounds.
These prove the centered moment assertion and, by subtraction, the second assertion of (2).
They also give the ordinary potential criterion.

<a id="outliers"></a>
## What the escaping eigenvalues must carry

Suppose now only the input model, (1) and one of the two additional hypotheses in [the converse](#converse), **without** assuming (L-off).
At every fixed \(K_0>1\), writing \(\lambda_i\) for the eigenvalues of \(X\), we have
\[
               \frac1n\sum_i\log^+(|\lambda_i|/K_0)
                                   \ge d_n-o_{\mathbb P}(1).          \tag{8}
\]
Under hypothesis 1 use a unitary Schur decomposition.
The strict upper part has squared Hilbert--Schmidt norm at most \(2\|\Im(\omega_n X)\|_{\rm HS}^2=O_{\mathbb P}(n)\) by the [two triangles of the imaginary part](Yin_C_F0398_v2.md#compression).
For \(h=\#\{|D_i|>1\}=o_{\mathbb P}(n)\), the sum of the top \(h\) positive singular logs therefore changes by \(o_{\mathbb P}(n)\) on passing from \(X\) to the Schur diagonal, by the perturbation estimate.
The same holds on passing from \(X\) to its original diagonal, by the Frobenius second moment of \(X^\circ\).
This proves (8) since \(h\log K_0=o_{\mathbb P}(n)\).

Under hypothesis 2 use the [connected components of the diagonal disks](Yin_C_F0398_v2.md#proof).
With probability tending to one \(\|X^\circ\|\le n^2\).
Following the eigenvalues of \(\operatorname{diag}(D_i)+tX^\circ\), \(0\le t\le1\), within the union of disks of radius \(n^2\) about the \(D_i\) matches eigenvalues to diagonal entries with displacement at most \(2n^3\).
The total log on \(1<|D_i|\le n^5\) is \(o_{\mathbb P}(n)\) by hypothesis 2.
Each larger entry contributes at least \(\log|D_i|-\log K_0-O(n^{-2})\) on its matched eigenvalue.
There are \(o_{\mathbb P}(n)\) of them, proving (8).

With (L-off), choose \(K_0>1+\|x\|\).
The integral of \(\log^+\min(|y|,K_0)\) tends in probability to \(\ell(\mu)\) by weak convergence.
Adding (8) and using (2) proves \(b_n=d_n+o_{\mathbb P}(1)\).

Conversely, if the mean measures tend weakly to \(\mu\), use \(0<\epsilon<1\) and the same \(K_0\).
With \(F_\epsilon(Y)=(2n)^{-1}\log\det(YY^*+\epsilon^2 I)\), [the exterior product bound](Yin_C_F0397_v1.md#test) before upper clipping gives
\[
 \begin{split}
    \frac1n\sum_i \log\min(K_0,\max(\epsilon,|\lambda_i|))
          &\le F_\epsilon(X)-\frac1n\sum_i\log^+(|\lambda_i|/K_0)\\
          &\le F_\epsilon(X^\circ)+o_{\mathbb P}(1).
 \end{split}
\]
Indeed the [single-entry bound](Yin_C_F0397_v1.md#proof) costs at most
\[
          \frac1n\sum_i\log(1+|D_i|/\epsilon)
                              \le d_n+o_{\mathbb P}(1)
\]
by (1), splitting at modulus one, and (8) cancels the unbounded part.
Since the left side is bounded and \(F_\epsilon(X^\circ)\ge\log\epsilon\), the mean hypothesis implies \(\liminf_n\mathbb E F_\epsilon(X^\circ)\ge-1/2\) by the [free log at zero](Yin_C_F0397_v1.md#test).
The [strict volume deficit](Yin_C_F0397_v1.md#volume) and [directed comparison](Yin_C_F0397_v1.md#proof) exclude failure of (L-off) on any active color by taking \(\epsilon\) sufficiently small along the failing subsequence.
The diagonal never enters that comparison.
This proves necessity.

## Current assessment

[Selected decision](#decision-truncation-reviewed)

## Assessment history

### Decision truncation-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:48 |
| status | open |
| reason | The eliminated determinant and the unbounded positive logarithms of the Schur correction combine into low-degree bordered minors. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Probability and mean](#statement) | Combined truncated diagonal, weak convergence, the potential offset and the ordinary potential criterion. |
| support | [Two subclasses](#converse) | Diagonal formula and necessity of off-diagonal Lindeberg for weak convergence. |
| argument | [Elimination](#proof) | Full argument through the lower bound on escaping eigenvalues. |
| support | [Extended vectors](#gaps) | Principal tests on ordinary sites with no norm bound on the eliminated sites. |
| support | [Opposite orientations](#phase) | Original row laws, deterministic phase and erasure of the exceptional block. |
| support | [Bordered minors](#minors) | Low degree, uniform coefficient comparison and singular logs. |
| support | [From area to measures](#limits) | Tightness of the offset difference and convergence in local norms. |
| support | [Large eigenvalues](#outliers) | Two lower bounds without off-diagonal Lindeberg and the regularized converse. |
| dependency | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization. |
| dependency | [Elimination estimate](Yin_C_F0416_v1.md#statement) | All indices after the first and spread on the retained part. |
| dependency | [Construction](Yin_C_F0416_v1.md#choice) | Level-independent exceptional sites. |
| dependency | [Recurrence](Yin_C_F0416_v1.md#visibility) | Cap after removing a fixed fraction of the ordinary sites. |
| dependency | [Independent rectangles](Yin_C_F0401_v1.md#linear) | Simultaneous tests with unrestricted coefficients. |
| dependency | [Principal dimensions](Yin_C_F0401_v1.md#gaps) | Uniform dimension bound from trace and reverse lists. |
| dependency | [Phase exclusion](Yin_C_F0401_v1.md#skew) | Clipped columns, prescribed phase and independent tests after erasure. |
| dependency | [Difference estimates](Yin_C_F0402_v1.md#statement) | Quadratic event and change tests before selecting regular sites. |
| dependency | [Row argument](Yin_C_F0403_v1.md#row) | Original single-site Schur complement and reflected differences. |
| dependency | [Pivot argument](Yin_C_F0403_v1.md#diagonal) | Two noncollinear colors and deleted minor identities. |
| dependency | [Phase extraction](Yin_C_F0403_v1.md#phase) | Pseudovariances and comparison with one realization. |
| dependency | [Earlier affine law](Yin_C_F0403_v1.md#statement) | Ordinary moment upgrades under raw diagonal second moments. |
| dependency | [Perturbations](Yin_C_F0398_v2.md#proof) | Top positive logs and connected disk matching. |
| dependency | [Schur estimate](Yin_C_F0398_v2.md#compression) | Strict upper part bounded by one imaginary part. |
| dependency | [Singular limit](Yin_C_F0397_v1.md#weak) | Zero-diagonal comparison and small-rank perturbations. |
| dependency | [Directed comparison](Yin_C_F0397_v1.md#proof) | Single-entry regularization cost and comparison with independent rows. |
| dependency | [Strict deficit](Yin_C_F0397_v1.md#volume) | Loss at small positive regularizer. |
| dependency | [Product inequality](Yin_C_F0397_v1.md#test) | Exterior power and free determinant at one factor. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity and uniform bounds in local norms. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7 identifies the limiting potential and yields almost-everywhere finiteness. |

### Decision truncation-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:55 |
| status | proved |
| reason | Independent inspection confirms the unrestricted extensions on the eliminated sites, the original row tests and the coefficient estimate for the scalar offset. The two stated diagonal classes also allow removal of the escaping logs in the converse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Probability and mean](#statement) | Combined truncated diagonal, weak convergence, the potential offset and the ordinary potential criterion. |
| support | [Two subclasses](#converse) | Diagonal formula and necessity of off-diagonal Lindeberg for weak convergence. |
| argument | [Elimination](#proof) | Full argument through the lower bound on escaping eigenvalues. |
| support | [Extended vectors](#gaps) | Principal tests on ordinary sites with no norm bound on the eliminated sites. |
| support | [Opposite orientations](#phase) | Original row laws, deterministic phase and erasure of the exceptional block. |
| support | [Bordered minors](#minors) | Low degree, uniform coefficient comparison and singular logs. |
| support | [From area to measures](#limits) | Tightness of the offset difference and convergence in local norms. |
| support | [Large eigenvalues](#outliers) | Two lower bounds without off-diagonal Lindeberg and the regularized converse. |
| dependency | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and normalization. |
| dependency | [Elimination estimate](Yin_C_F0416_v1.md#statement) | All indices after the first and spread on the retained part. |
| dependency | [Construction](Yin_C_F0416_v1.md#choice) | Level-independent exceptional sites. |
| dependency | [Recurrence](Yin_C_F0416_v1.md#visibility) | Cap after removing a fixed fraction of the ordinary sites. |
| dependency | [Independent rectangles](Yin_C_F0401_v1.md#linear) | Simultaneous tests with unrestricted coefficients. |
| dependency | [Principal dimensions](Yin_C_F0401_v1.md#gaps) | Uniform dimension bound from trace and reverse lists. |
| dependency | [Phase exclusion](Yin_C_F0401_v1.md#skew) | Clipped columns, prescribed phase and independent tests after erasure. |
| dependency | [Difference estimates](Yin_C_F0402_v1.md#statement) | Quadratic event and change tests before selecting regular sites. |
| dependency | [Row argument](Yin_C_F0403_v1.md#row) | Original single-site Schur complement and reflected differences. |
| dependency | [Pivot argument](Yin_C_F0403_v1.md#diagonal) | Two noncollinear colors and deleted minor identities. |
| dependency | [Phase extraction](Yin_C_F0403_v1.md#phase) | Pseudovariances and comparison with one realization. |
| dependency | [Earlier affine law](Yin_C_F0403_v1.md#statement) | Ordinary moment upgrades under raw diagonal second moments. |
| dependency | [Perturbations](Yin_C_F0398_v2.md#proof) | Top positive logs and connected disk matching. |
| dependency | [Schur estimate](Yin_C_F0398_v2.md#compression) | Strict upper part bounded by one imaginary part. |
| dependency | [Singular limit](Yin_C_F0397_v1.md#weak) | Zero-diagonal comparison and small-rank perturbations. |
| dependency | [Directed comparison](Yin_C_F0397_v1.md#proof) | Single-entry regularization cost and comparison with independent rows. |
| dependency | [Strict deficit](Yin_C_F0397_v1.md#volume) | Loss at small positive regularizer. |
| dependency | [Product inequality](Yin_C_F0397_v1.md#test) | Exterior power and free determinant at one factor. |
| dependency | [Centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity and uniform bounds in local norms. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7 identifies the limiting potential and yields almost-everywhere finiteness. |
| review | [Independent review](../audits/reviews/Yin_R_F0407_v2.md#finding) | Full proof conditional on the reviewed elimination estimate, including the direct Brown formula, both diagonal subclasses and the modes of convergence. |
