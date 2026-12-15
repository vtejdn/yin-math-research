---
author: Yin
---

# A planar logarithmic criterion for matrix polynomials and regular rational functions of Lindeberg arrays

<a id="statement"></a>
## The last few singular values

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off) and (D-trunc) for each color.
For the coupling in question suppose also that almost surely for each color
\[
       \frac1n\sum_{a=1}^n \log(1+|W^{(n)}_{j,aa}|)\longrightarrow0.       \tag{1}
\]
The two diagonal assumptions hold under bounded average raw diagonal second moments in each color, for every coupling.
The higher moments of the entries and the pseudovariances are unrestricted.

Take a fixed matrix polynomial, or more generally the fixed expression
\[
      R=D-CQ^{-1}B,\qquad
      L_w=\begin{pmatrix}D-wI&C\\B&Q\end{pmatrix},\qquad b=m+h,
\]
in the selfadjoint letters, with affine blocks of compatible sizes and square \(D,Q\) of sizes \(m,h\).
Assume \(Q(X)\) is invertible on **every** finite Hermitian tuple (R1).
The [unit triangular word chains](Yin_C_F0394_v1.md#planar) give such a realization for every matrix polynomial.
Use normalized traces on all square corners.
Let \(T_n=R(W^{(n)})\), \(T=R(s)\) for the standard free semicircular system with faithful normal tracial state, \(\mu_n\) the eigenvalue probability of \(T_n\) with algebraic multiplicities, and \(\mu\) the Brown probability of \(T\).
Write \(U_\nu(w)=\int\log|y-w|\,d\nu(y)\) and \(D_\rho=\{|w|<\rho\}\).

There is an integer \(a_b\) depending only on \(b\) such that with \(H_n=\lceil a_b\log n\rceil\) and \(s_i\) in **increasing** order, almost surely for every finite \(\rho>0\)
\[
 \lim_{A\to\infty}\limsup_{n\to\infty}
     \int_{D_\rho}\frac1n\sum_{H_n<i\le mn}
              \big(\log^-s_i(T_n-wI)-A\big)^+\,d^2w=0.                   \tag{2}
\]
On this same event the following are equivalent.

1. \(\mu_n\Rightarrow\mu\).
2. \(U_{\mu_n}\rightarrow U_\mu\) in \(L^q(D_\rho)\) for all finite \(q\ge1\) and all finite \(\rho>0\).
3. For all finite \(\rho>0\)
\[
       \int_{D_\rho}\frac1n\sum_{1\le i\le \min(H_n,mn)}
                         \log^-s_i(T_n-wI)\,d^2w\longrightarrow0 .        \tag{3}
\]

<a id="planar"></a>
## A sufficient condition with atoms allowed outside the specified edges

For each color occurring in \(L_w\), assume the [two real directions and conditional interval bound](Yin_C_F0400_v1.md#statement), equation (2) there, on deterministic sets with at least \(pn\) neighbors of every site for some \(p>0\).
Use \(0<\delta_n\le n^{-10}\) there with
\[
                        \log(1/\delta_n)=o(n/\log n).                    \tag{4}
\]
Then all three conclusions hold almost surely, and the mean measures converge weakly.
This permits a vanishing planar perturbation on the indicated edges.
For instance, a separately sampled circular complex Gaussian of normalized standard deviation \(n^{-K}\), with fixed \(K\ge1\), followed by variance normalization, works with \(\delta_n=n^{-K-11}\).
Here the unperturbed normalized entries have variance \(1/n\).
The new arrays still obey (L-off) when the old ones do, by the squared norm bound for the difference averaged over the entries.

If the average raw diagonal second moments are bounded, every positive finite power of each norm in 2 for the **difference** tends to zero in expectation.
For any \(k>0\) with
\[
                 \|R(X)\|\le C(1+\max_j\|X_j\|)^k                        \tag{5}
\]
on finite Hermitian tuples, the conclusions also hold for integrals of continuous tests of growth \(O(1+|y|^r)\), almost surely for all \(0<kr<1\) and in mean absolute error for each test with \(0<kr\le2\).
Here the conclusion for integrals is convergence against \(\mu_n\) to the corresponding integral against \(\mu\).
One can take the degree for every nonconstant polynomial.
A finite exponent exists in R1.
These additional modes under the moment condition require only almost-sure weak convergence in place of the edge hypothesis.

<a id="regularized"></a>
## A consequence for more general denominators

With bounded average raw diagonal second moments and the same edge assumptions including (4), suppose now only that \(Q(s)\) is injective.
The finite \(Q\) is invertible eventually almost surely for every coupling.
The [slow deterministic regularization conclusion](Yin_C_F0394_v3.md#regularized) holds in full for
\[
                       R_t=D-C(Q^*Q+tI)^{-1}Q^*B.
\]
In particular almost-sure weak convergence, all finite local potential norms, all finite logarithmic powers as tests and the stated mean conclusions there hold with a sufficiently slow deterministic \(t_n\downarrow0\) and the Brown target of \(R(s)\) in the affiliated algebra.
The claim about limiting measures in this paragraph concerns the regularized evaluations.
Eventual invertibility by itself gives no control on the logarithmic contribution of the exact denominator.

<a id="proof"></a>
## Singular convergence and positive tails

Throughout, discard finitely many small sizes as needed.
The [R1 growth argument](Yin_C_F0394_v2.md#growth) gives (5), a bound of the same form for \(Q^{-1}\), and bounded invertibility at the free tuple.
The [Brown formula and Schur identity](Yin_C_F0394_v1.md#proof) apply.
For the diagonal moment implication in (1), the normalized diagonal entries have total expected squared norm \(O(1)\).
The probability that their squared norm exceeds \(n^2\) is summable.
The average of their absolute values truncated at one tends to zero almost surely by bounded independent concentration and Cauchy--Schwarz on the expectations.
The number exceeding one has bounded expectation and is at most \(O(\log n)\) eventually almost surely by the exponential moment bound for sums of independent indicators.
These estimates imply (1) and the expected truncation condition.

At each fixed \(w\) the singular law of \(T_n-wI\) converges weakly almost surely to that of \(T-wI\).
Here are details of the extension of the [polynomial comparison](Yin_C_F0397_v1.md#weak).
Choose lower and upper cuts \(0<l<L\) outside the free singular support of \(Q\), enclosing that support in their interior.
On the squared interval \([l^2,L^2]\) approximate \(x^{-1}\) uniformly by polynomials with error going to zero.
The inverse of \(Q\) differs from the corresponding polynomial in \(Q^*Q\) multiplied by \(Q^*\) by an error of rank \(o(n)\) off the interval and norm at most \(L\) times the approximation error on the interval.
Cutting the two finite ports \(C,B\) at fixed norms larger than their free norms costs rank \(o(n)\) as well, by polynomial singular convergence after padding rectangular blocks with zeros.
The norm error for the bounded factors tends to zero with the approximation error.
Apply polynomial convergence for each approximant and then pass to the limit by these rank and norm comparisons, using norm convergence in the free algebra.
Fubini gives the assertion simultaneously for almost every \(w\) on a probability-one event.

In the sequel a decreasing list is denoted by \(s_i^\downarrow\).
For every color,
\[
   \lim_{\eta\downarrow0}\limsup_n
        \frac1n\sum_{i\le\eta n}\log(1+s_i^\downarrow(W_j^{(n)}))=0
                       \qquad\text{almost surely}.                      \tag{6}
\]
For the zero-diagonal input use the [pathwise bounds](Yin_C_F0393_v1.md#paths) at any exponent strictly between zero and one.
For the diagonal use (1) and combine by the two-term singular inequality at indices \(2i-1\).
The full sums divided by \(n\) stay bounded by monotonicity.
Compression to any physical subspace preserves these bounds, with the same normalization \(n\).

They pass also to \(T_n-wI\), \(Q^{-1}\), and affine blocks with bounded coefficients, uniformly on bounded \(w\)-sets and also when evaluated on the compressed tuple.
Indeed the [rank comparison for (5)](Yin_C_F0394_v2.md#growth) bounds the singular value at \(1+B_0(i-1)\) by a fixed polynomial in \(1+\max_j s_i^\downarrow(W_j^{(n)})\) for a fixed integer \(B_0\) at least the output size in channels.
It erases \(i-1\) largest absolute eigenvalues of each compressed input before evaluation, keeping all tuples Hermitian and hence in the domain.
Group the resulting lists in batches of \(B_0\).
This proves (6) for those evaluations and bounds their full sums by \(O(n)\).

<a id="compression"></a>
## One characteristic polynomial for all the compressed blocks

For a finite matrix \(Y\) set \(J^\pm(Y)=\sum_i\log^\pm s_i(Y)\).
By factoring the characteristic polynomial and applying (6),
\[
 J^-(T_n-wI)\le J^+(T_n-wI)+\sum_{y\in\operatorname{spec}(T_n)}
                                          \log^-|y-w|,                  \tag{7}
\]
with multiplicities.
Each scalar negative log has a uniformly bounded disk \(L^2\) norm by translation and integration over the unit disk.
Thus \(J^-(T_n-wI)/n\) is bounded in disk \(L^2\) on our event.

Outside the finite spectrum of \(R(0)\), put \(M(w)=L_w(0)\), normalize on the left by \(M(w)^{-1}\), and choose a [Borel unitary composition flag](Yin_C_F0186_v46.md#blocks) for the normalized noise coefficients.
Call the monic diagonal blocks \(P_a(w)\), retaining multiplicities.
They have irreducible noise tuples, so they have strict expansion and both joint noise kernels trivial, except for constant identity blocks.
Indeed equality on a proper nonzero space would make that space invariant.
A common noise kernel on either side would give a proper invariant line or hyperplane in dimension greater than one.

Exhaust the disk up to the excluded points by increasing Borel sets on which \(M,M^{-1}\) and the coefficients are bounded and all the nonconstant diagonal tuples lie in fixed compact families satisfying the [compression hypotheses](Yin_C_F0399_v1.md#statement).
For example impose a bound on each norm and a positive lower bound on the two joint least singular values and the expansion margins.
In dimension \(q\), for each \(1\le d<q\), use the minimum over rank \(d\) orthogonal projections \(\pi\) of the \((d+1)\)-st largest singular value of the concatenation of \(\pi\) and the noise coefficients times \(\pi\).
The minima are continuous by compactness and positive for these tuples.
There are only finitely many dimension and block patterns.

Work on one such set \(E\).
Compress all the inputs to the same physical space \(V\) of dimension \(u\), fixed in \(w\) but possibly chosen from the sample.
Write \(X\) for this tuple.
The Schur identity and the flag give
\[
       \prod_a|\det P_a(w)(X)|
        =|\det M(w)|^{-u}|\det Q(X)|\,|\det(R(X)-wI)|.
\]
Hence
\[
 \begin{split}
   \sum_a J^-(P_a(w)(X))
       &\le \sum_a J^+(P_a(w)(X))+u\log^+|\det M(w)|+J^+(Q(X)^{-1})\\
       &\quad+\sum_{y\in\operatorname{spec}(R(X))}\log^-|y-w| .          \tag{8}
 \end{split}
\]
For \(u=0\) use zero losses.
For \(u=n\) the left side divided by \(n\) is bounded in \(L^2(E)\).
For \(u\le\eta n\), the limsup of its integral divided by \(n\) tends to zero as \(\eta\downarrow0\), uniformly in these choices of \(V\).
Indeed apply (6) to the finitely many positive terms and integrate the last \(mu\) scalar logs.
Using one space for the entire family is essential to this last step.

Apply the [strict-block estimate](Yin_C_F0399_v1.md#statement) with the same \(U\), \(\dim U\le4\theta n\), for all the compact families on \(E\).
Write \(P=P_a(w)(W^{(n)})\) and \(H'_n=\lceil40b\log n\rceil\).
For each sufficiently small fixed \(\theta\), the exceptional area tends to zero almost surely, as does the area where \(\sum_a J^-(P_a(w)(W^{(n)}))>n^2\) by (8).
The normalized loss on their union has vanishing integral by Cauchy--Schwarz.
For dyadic \(A\) above the fixed threshold depending on \(\theta\), on the remaining set use the decreasing count \(k_P(t)=\#\{s_i(P)\le e^{-t}\}\).
Then
\[
 \begin{split}
  \sum_{i>H'_n}(\log^- s_i(P)-A)^+
    &=\int_A^{n^2}(k_P(t)-H'_n)^+\,dt\\
    &\le Cn\sum_{\ell\ge A}^{\rm dyadic}\ell e^{-\ell/C}
                               +(8/\alpha)J^-(P_U).                     \tag{9}
 \end{split}
\]
Here \(P_U\) is the block at the compressed tuple.
For the second term sum \(\ell k_{P_U}(\alpha\ell)\) over the dyadic left endpoints, bounding the contribution of each singular value by \(2/\alpha\) times its negative logarithmic part.
The two constants are independent of \(\theta\).
Divide by \(n\), integrate on \(E\), send \(A\) to infinity and then send \(\theta\) to zero through a countable sequence, using (8).
This proves (2) on \(E\) separately for each diagonal block with \(H'_n\).

<a id="transfer"></a>
## The triangular inverse and the corner

At each size omit the finite spectrum of \(T_n\), so that \(L_w\) and all the blocks are invertible there.
The inverse of \(T_n-wI\) is the top left corner of the inverse of \(L_w\).
By the [triangular inverse construction](Yin_C_F0187_v32.md#triangular) it is a sum of at most \(2^b\) products, with each path using at most \(b\) diagonal inverses and \(b-1\) affine upper blocks, followed or preceded by bounded deterministic factors on \(E\).
Indeed the paths are the nonempty increasing subsequences of the diagonal block indices and the deterministic factors include the unitary changes, the normalizer and the corner maps.
Set \(B_*=(2b+2)2^b\).
For \(1\le i\le n\) the singular value of this corner at decreasing index \(1+B_*(i-1)\), when present, is at most
\[
      C_E\prod_F\max(1,s_i^\downarrow(F)),                                \tag{10}
\]
where \(F\) runs over the occurrences of diagonal inverses and affine upper blocks in all paths.
For each occurrence, deleting the first \(i-1\) singular directions changes the sum by rank at most \(i-1\) by telescoping.
The remainder has the displayed norm bound.
The number of occurrences is at most \(B_*\), and \(B_*\ge m\).

Taking positive logs in (10), grouping by \(B_*\) and using
\((\sum_{\nu=1}^d x_\nu-A)^+\le\sum_\nu(x_\nu-A/d)^+\)
gives (2) on \(E\) for \(H_n\ge B_*H'_n\) at large \(n\).
One may take \(a_b=(40b+2)B_*\).
Indeed (9) treats each diagonal inverse.
For each upper block (6) makes its entire normalized positive log tail vanish as the cutoff grows, since the number of entries in the singular list above \(e^A\) is \(O(n/A)\).
The constant term is bounded on the set.
Exhausting the disk by these sets proves (2) by (7) and Cauchy--Schwarz.

Under the extra edge assumption, for each fixed \(w\) off the excluded points the [mixed derivative estimate](Yin_C_F0400_v1.md#statement) gives
\[
               \log^+\|P^{-1}\|\le 4\log(1/\delta_n)+O_w(\log n)
\]
eventually almost surely for each nonconstant block.
All its active colors have the required edges, and a constant identity needs no estimate.
By Fubini the bound holds for almost every \(w\) on a single event.
Grouping the **first** \(H_n\) values in (10) now costs \(o(n)\) pointwise almost everywhere for diagonal inverses and deterministic factors by (4).
For the affine upper blocks sum their first \(\lceil H_n/B_*\rceil\) positive logs by (6).
This step permits large diagonal entries whose individual logarithms need not be \(o(n/\log n)\).
The \(L^2\) bound (7) gives (3) on the disk by uniform integrability.

<a id="limits"></a>
## The measure, potential and test conclusions

For fixed lower and upper logarithmic cutoffs, the normalized singular traces converge in disk \(L^1\) by the almost-everywhere singular convergence and bounded convergence.
The upper cutoff can be removed by (6), and the free negative log is integrable on the disk by boundedness of \(T\) and the Brown formula.
Thus (2) and (3) give disk \(L^1\) convergence of the potentials.
Conversely disk \(L^1\) convergence implies convergence of the integrated lower clipping error at every fixed cutoff by subtraction, and the free error vanishes as the cutoff grows.
For the first \(H_n\) singular values the difference between their full negative log contribution in (3) and the corresponding clipped loss is at most \(|D_\rho|AH_n/n\).
This proves the reverse implication to (3).

The distributional Laplacian yields weak convergence since the target has mass one.
Conversely weak convergence gives every stated potential norm by the [centered kernel argument](Yin_C_F0393_v1.md#kernel).
The required positive log tails of eigenvalues follow from (6) by the [exterior-power inequality](Yin_C_F0393_v1.md#proof), testing \(\log^+(|y|/K)\) to control \(\log^+|y|\) on \(|y|>K^2\).
Use integer disk radii and exponents for simultaneity.
Mean weak convergence follows by bounded convergence when weak convergence holds almost surely.

For (5) under the extra moment assumption, the singular comparison in the proof of (6) with that exponent and the same exterior-power argument transfer the [pathwise powers below one](Yin_C_F0393_v1.md#paths) and the [expected second-power tails](Yin_C_F0393_v1.md#mean) of the inputs to the asserted ranges by cutoff.
In particular the expected \(2/k\)-power integrals stay bounded.
By Jensen this bounds every fixed moment of the positive log integral uniformly.
The centered kernel then gives uniform integrability of every positive power of the potential norm differences, proving their convergence in mean.

Finally, with merely injective free denominator, \(Q\) has no shrunk subspace by the [free Schur argument](Yin_C_F0394_v1.md#proof), so the block conclusion of the mixed derivative estimate gives eventual exact invertibility.
Use the [Tikhonov realization and diagonal selection](Yin_C_F0394_v3.md#tikhonov).
The free conclusions there use only the fixed free tuple and the coefficients, so remain unchanged.
For each \(t=1/j\) the new denominator is universally invertible, with no additional input colors, and we have proved the needed almost-sure and mean convergences for every coupling in R1.
In particular for each fixed \(j\) the probabilities of errors above \(1/j\) for the finite list there are summable by the [independent-coupling criterion](Yin_C_F0190_v1.md#statement).
The same tail sums, expectation bounds and higher logarithmic powers give the stated simultaneous slow scales and mean assertions.

## Current assessment

[Selected decision](#decision-planar-reviewed)

## Assessment history

### Decision planar-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:48 |
| status | open |
| reason | The candidate integrates the determinant of a common compression, then transfers the remaining indices through the triangular inverse. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Planar criterion](#statement) | Integrated bound and equivalent conditions for matrix polynomials and R1. |
| support | [Extra edge condition](#planar) | Sufficient hypothesis, higher moments and power tests. |
| support | [Regularization](#regularized) | Consequences for denominators with a free affiliated inverse. |
| argument | [Upper and singular estimates](#proof) | Complete proof through the measure and test conclusions. |
| support | [Simultaneous compression](#compression) | One characteristic polynomial, uniform integration and dyadic losses for strict blocks. |
| support | [Triangular inverse](#transfer) | Products, exceptional indices and the least singular estimates. |
| support | [Limits](#limits) | Clipping, equivalence, upgrades and slow scales. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance and truncation hypotheses. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | R1 realization of matrix polynomials. |
| dependency | [Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated and finite factorizations, Brown formula and free fullness. |
| dependency | [R1 growth](Yin_C_F0394_v2.md#growth) | Uniform inverse bound, bounded free inverse and singular grouping. |
| dependency | [Singular comparison](Yin_C_F0397_v1.md#weak) | Matrix polynomials and rank and norm errors. |
| dependency | [Path estimates](Yin_C_F0393_v1.md#paths) | Positive log and power tails for inputs under (L-off). |
| dependency | [Mean estimates](Yin_C_F0393_v1.md#mean) | Uniform integrability of input second powers. |
| dependency | [Exterior powers](Yin_C_F0393_v1.md#proof) | Eigenvalue comparisons with singular values. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | Simultaneous finite disk norms and moments. |
| dependency | [Borel flags](Yin_C_F0186_v46.md#blocks) | Measurable choice at varying spectral levels. |
| dependency | [Intermediate singular values](Yin_C_F0399_v1.md#statement) | Same compression at every level and every block, with exceptional area control. |
| dependency | [Mixed derivatives](Yin_C_F0400_v1.md#statement) | Summable least singular bound for individual blocks and eventual exactness. |
| dependency | [Triangular inverse](Yin_C_F0187_v32.md#triangular) | Path products and singular indices. |
| dependency | [Regularized limits](Yin_C_F0394_v3.md#regularized) | Exact modes claimed under sufficiently slow deterministic regularization. |
| dependency | [Tikhonov proof](Yin_C_F0394_v3.md#tikhonov) | Free continuity, realization and deterministic sequence selection. |
| dependency | [Coupling](Yin_C_F0190_v1.md#statement) | Summability from almost-sure bounds under every coupling. |

### Decision planar-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:53 |
| status | proved |
| reason | A common compression turns all strict block losses into one characteristic polynomial estimate. The mixed derivative bound pays the remaining indices under the stated edge conditions. Independent inspection verifies the integral and the transfers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Planar criterion](#statement) | Integrated bound and equivalent conditions for matrix polynomials and R1. |
| support | [Extra edge condition](#planar) | Sufficient hypothesis, higher moments and power tests. |
| support | [Regularization](#regularized) | Consequences for denominators with a free affiliated inverse. |
| argument | [Upper and singular estimates](#proof) | Complete proof through the measure and test conclusions. |
| support | [Simultaneous compression](#compression) | One characteristic polynomial, uniform integration and dyadic losses for strict blocks. |
| support | [Triangular inverse](#transfer) | Products, exceptional indices and the least singular estimates. |
| support | [Limits](#limits) | Clipping, equivalence, upgrades and slow scales. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance and truncation hypotheses. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | R1 realization of matrix polynomials. |
| dependency | [Schur identity](Yin_C_F0394_v1.md#proof) | Affiliated and finite factorizations, Brown formula and free fullness. |
| dependency | [R1 growth](Yin_C_F0394_v2.md#growth) | Uniform inverse bound, bounded free inverse and singular grouping. |
| dependency | [Singular comparison](Yin_C_F0397_v1.md#weak) | Matrix polynomials and rank and norm errors. |
| dependency | [Path estimates](Yin_C_F0393_v1.md#paths) | Positive log and power tails for inputs under (L-off). |
| dependency | [Mean estimates](Yin_C_F0393_v1.md#mean) | Uniform integrability of input second powers. |
| dependency | [Exterior powers](Yin_C_F0393_v1.md#proof) | Eigenvalue comparisons with singular values. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | Simultaneous finite disk norms and moments. |
| dependency | [Borel flags](Yin_C_F0186_v46.md#blocks) | Measurable choice at varying spectral levels. |
| dependency | [Intermediate singular values](Yin_C_F0399_v1.md#statement) | Same compression at every level and every block, with exceptional area control. |
| dependency | [Mixed derivatives](Yin_C_F0400_v1.md#statement) | Summable least singular bound for individual blocks and eventual exactness. |
| dependency | [Triangular inverse](Yin_C_F0187_v32.md#triangular) | Path products and singular indices. |
| dependency | [Regularized limits](Yin_C_F0394_v3.md#regularized) | Exact modes claimed under sufficiently slow deterministic regularization. |
| dependency | [Tikhonov proof](Yin_C_F0394_v3.md#tikhonov) | Free continuity, realization and deterministic sequence selection. |
| dependency | [Coupling](Yin_C_F0190_v1.md#statement) | Summability from almost-sure bounds under every coupling. |
| review | [Independent review](../audits/reviews/Yin_R_F0398_v4.md#finding) | Full proof of the residual equivalence, sufficient condition, moment upgrades and slow regularization for the stipulated arrays. |
