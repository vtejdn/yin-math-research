---
author: Yin
---

# Planar control down to logarithmically many singular values for a complex Wigner sum

<a id="statement"></a>
## An estimate with arbitrary support geometry

Use the independent [triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model).
Write
\[
     X=\sum_j c_j W_j^{(n)},\qquad x=\sum_j c_j s_j,\qquad
         \sum_j|c_j|^2=1,\qquad D_i=X_{ii},
\]
where \(s_j\) are free standard semicirculars.
For the active colors \(c_j\ne0\) assume (L-off), and assume
\[
                       n^{-1}\sum_i\log(1+|D_i|)\longrightarrow0          \tag{1}
\]
almost surely.
The condition on the combined normalized diagonal allows nonzero means.
It holds under bounded average raw diagonal second moments, as shown below.
All conclusions are for each coupling across sizes meeting the indicated hypothesis.

Write \(s_i(z)\) in increasing order for the singular values of \(M=X-zI\),
\(h=\lceil20\log n\rceil\) and let \(D_R\) denote the disk of radius \(R\).
Almost surely for every finite \(R\),
\[
       \lim_{L\to\infty}\limsup_n\frac1n\int_{D_R}
         \sum_{i>h}(\log^-s_i(z)-L)^+\,d^2z=0.                           \tag{2}
\]
There are no assumptions on pseudovariances, supports or atoms here.
On one event of probability one the following conditions on a sample sequence are equivalent.

* The eigenvalue laws tend weakly to the Brown measure of \(x\).
* The ordinary potentials \(n^{-1}\log|\det M|\) tend to \(\tau\log|x-z|\) in \(L^q_{\rm loc}\) for some or every finite \(q\ge1\).
* For every \(R<\infty\),
\[
                 \frac1n\int_{D_R}\sum_{i\le h}\log^-s_i(z)\,d^2z
                    \longrightarrow0.                                   \tag{3}
\]

<a id="smoothing"></a>
## Sufficient conditions on individual edges

Suppose in addition that for deterministic \(0<\delta_n\le n^{-10}\),
\[
                    \log(1/\delta_n)=o(n/\log n),                       \tag{4}
\]
the following condition holds at every unordered pair of distinct sites.
Use either of the two alternatives, allowed to depend on the pair.

1. In one active color the normalized strict upper is \(v+\gamma_1 t_1+\gamma_2 t_2\), where \(\gamma_\nu\) are complex units, \(|\Im(\bar\gamma_1\gamma_2)|\ge\delta_n\), and each real coordinate \(t_\nu\) has conditional concentration at most \(n^{-6}\) on every interval of radius \(\delta_n\).
2. In every active color the normalized strict upper is \(\sum_{\nu=1}^l\gamma_\nu t_\nu\), \(l=1\) or \(2\), with unit directions, \(\sum_\nu|t_\nu|\le 2|W_{j,ab}^{(n)}|\), and the same conditional concentration for each real coordinate.

In each case one conditions on the other real coordinates, directions and offset in the representation and on all other entries, apart from the determined conjugate.
Representations may use extra independent randomness at each entry and are independent between entries.
The conditional bounds are almost sure.
In particular the second case allows a different line through zero at every position.
The first permits a single active color with an independent planar Gaussian perturbation, of standard deviation \(\exp(-o(n/\log n))\) or a fixed inverse power of \(n\), subject to the input hypotheses.
One can add the Gaussian and normalize the variance of that color.

Then (3) holds almost surely.
Consequently under these edge conditions and (1), weak Brown convergence holds almost surely under (L-off).
If each active diagonal separately satisfies (1), the [product converse](Yin_C_F0397_v1.md#statement) makes (L-off) also necessary even for mean weak convergence.
In particular, with bounded average raw diagonal second moments the following are equivalent under the edge conditions.

* Every active color satisfies (L-off).
* The mean eigenvalue measures converge weakly to the Brown law.
* The empirical measures converge weakly in probability.
* They converge weakly almost surely under every coupling.

In that case the [array tail theorem](Yin_C_F0393_v1.md#statement) gives every finite positive moment of the local \(L^q\) norm error tending to zero for every finite \(q\ge1\).
Weak convergence and the corresponding potential conclusion with the same diagonal moment assumption also hold for every fixed scalar polynomial of \(X\) when (L-off) holds.
Here nonconstant polynomials in the single matrix \(X\) can already be nonnormal polynomials of several selfadjoint letters.

<a id="proof"></a>
## The positive logs and the independent row estimates

We adapt the [verified proof of Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001), specifically [Sections 4.1–4.3](../literature/pdf/BCH24--arxiv-v2.pdf#page=8) and [Section 4.7](../literature/pdf/BCH24--arxiv-v2.pdf#page=21).
In our model row entries are independent within a row, and the two directions of one edge can be dependent.
We describe all uses of independence, in particular the different deletion in the counting step.

Set \(A=X-\operatorname{diag}D\).
Both directions of each edge have second moment \(1/n\) by independence and centering of the colors.
The sum has the averaged (L-off) property in either direction, by bounding a sum by a fixed multiple of its largest summand.
The [pathwise input estimate](Yin_C_F0393_v1.md#paths) on the zero-diagonal colors gives bounded normalized singular moments of order \(1/2\) for \(A\) almost surely, by the singular-value inequality for sums.
Under bounded average raw diagonal second moments the same estimate on the diagonal alone gives (1) for each color.
Indeed the sum of normalized squared diagonal entries of size at most one divided by \(n\) tends to zero almost surely by Bernstein with mean \(O(1/n)\), and the large part has vanishing normalized \(1/2\)-power sum by the same truncation proof.
For general (1), write \(s_i^\downarrow\) for decreasing singular values.
We obtain
\[
  \lim_{\rho\downarrow0}\limsup_n\ \sup_{z\in D_R}
       \frac1n\sum_{i\le\rho n}\log^+s_i^\downarrow(M)=0                  \tag{5}
\]
by grouping equal indices in the sum inequality, using \(\log^+ t=o(\sqrt t)\) at infinity on the off-diagonal part.
The same holds for \(X\), and the normalized positive log sums are bounded.
This proof does not bound the maximum of the diagonal by a polynomial.

Use either \(B=X\) or \(X^*\) and write \(B^\circ\) for the corresponding zero-diagonal matrix.
For every small fixed \(\theta>0\), all but \(o(n)\) rows are good, with the following uniform bound.
For any deterministic set of at least \(\theta n\) off-diagonal coordinates with coefficients of modulus at least \(a>0\), a linear combination of the row with those and arbitrary remaining deterministic coefficients has concentration in any complex disk of radius \(ua\) at most
\[
                         C\theta^{-1/2}(u+\eta_n),\qquad \eta_n\to0.       \tag{6}
\]
One may add any fixed vector to the row.
Choose \(\eta_n\downarrow0\) slowly enough, \(\eta_n\ge n^{-1/4}\), and \(\beta_n\downarrow0\) so that except at \(o(n^2)\) positions the second moment above \(\eta_n\) is at most \(\beta_n/n\).
Remove rows having more than \(o(n)\) such exceptions by the square-root threshold on their proportion.
At a remaining nonexceptional entry \(Y\), its difference \(d\) with an independent copy has
\(\mathbb E |d|^2\mathbf1_{|d|\le2\eta_n}\ge1/n\) for large \(n\), by deleting the event that a copy exceeds \(\eta_n\) and using independence and Markov.
Use the [linear concentration inequality (4.8)](../literature/pdf/BCH24--arxiv-v2.pdf#page=9) on the independent summands.
Each of at least \(\theta n/2\) terms contributes at least \(1/(n(u^2+4\eta_n^2))\) to the sum of truncated difference squares there.
This proves (6), also on any remaining sublist carrying the indicated many coordinates.

If an orthogonal projection \(Q\) on the remaining sites has at least \(\theta n\) diagonal entries at least \(a^2\), a good row \(m_i\) on the same sites obeys
\[
              \mathbb P\{\|m_i Q\|\le ua\}\le C_\theta(\sqrt u+\eta_n)
                    \qquad(0<u<1),                                     \tag{7}
\]
when the site \(i\) is excluded and the projection is independent of the row.
In fact for an independent standard complex Gaussian \(g\), except with probability \(2u\) at least half of the indicated entries of \(Qg\) have modulus at least \(a\sqrt u\) by Markov.
Condition on \(g\) in (6) at radius \(ua\).
Conditional on a row with \(\|m_iQ\|\le ua\), the probability of \(|m_iQg|\le ua\) is at least \(1-e^{-1}\).
Combining proves (7).
All constants in (6) are absolute and no uniform bound on the densities of the original entries is used.

<a id="spread"></a>
## A common exceptional set without row independence

For each fixed sufficiently small \(\vartheta>0\) put \(m=\lfloor\vartheta n\rfloor\).
Almost surely eventually for \(B=X,X^*\) separately there is a coordinate set \(S_B\), of size at most \(2m\), containing every index with \(|D_i|>1\), with the following property.
For every matrix \(Z\) with \(n\) rows, \(1\le q\le m\) and \(J\subset S_B^c\), \(q\le |J|\le4q\), write \(u\) for the \(q\)-th largest row norm of \(Z\) on \(J\).
With an absolute \(c>0\),
\[
        \|\pi_{(S_B\cup J)^c}Z\|_{\rm HS}^2+
        \|\pi_{(S_B\cup J)^c}B Z\|_{\rm HS}^2
                                \ge c q u^2 .                            \tag{8}
\]
Here \(\pi_F\) restricts to a coordinate set \(F\).
The absolute constant, independent of \(\vartheta\), is important in the final limit.

First there is an absolute \(K\) such that, almost surely eventually, for every vector \(y\), fewer than \(n/8\) entries of \(B^\circ y\) exceed \(K\|y\|/\sqrt n\) in modulus.
Split into strict upper and strict lower triangles and use the independent rows **within each triangle separately**.
For one triangle \(T\), consider the supremum over \(\|y\|\le1\) of the average of \(\min(1,\sqrt n|\Re(Ty)_i|/K')\).
Its expectation is at most \(C/K'\).
For each \(y\) the average expectation is bounded by \(1/K'\) by the row variance.
Symmetrizing the centered averages with independent copies and signs, the Lipschitz contraction inequality bounds the expected supremum of the difference by
\(4\,\mathbb E\|T^*\varepsilon\|/(\sqrt n K')\) with independent signs \(\varepsilon_i\).
The numerator before the constant is at most \(\sqrt n\) by the Frobenius second moment.
This is the [symmetrization estimate in Lemma 4.1](../literature/pdf/BCH24--arxiv-v2.pdf#page=10), with the same variance upper bound for triangular rows.
Changing one row changes this supremum by at most \(1/n\).
Bounded differences at a fixed tolerance, also for the imaginary parts, give the assertion on choosing \(K'\) large and combining the four bounds.
No independence between the triangles is used.

Second, almost surely eventually, for every \(F\) of size at most \(6m\) and \(y\) supported in \(F\) with at least \(m/10\) entries of modulus at least \(1/2\), more than \(n/3\) sites outside \(F\) have
\[
                            |(B^\circ y)_i|>c_1\sqrt\vartheta .
\]
Only rows outside the prescribed support are tested.
For each fixed \(F\) their restricted data are independent by disjoint unordered pairs.
Here are details of the uniformity argument of [Lemma 4.1, pp. 10–11](../literature/pdf/BCH24--arxiv-v2.pdf#page=10) in this setting.
Test a countable dense set of vectors with at least \(m/10\) moduli above \(1/3\), counting rows where both parts are at most \(2c_1\sqrt\vartheta\) in absolute value.
Each good row has probability at most \(1/20\) by (6), taking \(c_1\) sufficiently small absolutely and then \(n\) large for this \(\vartheta\).
If any count reaches \(n/2\), the first witness has count at most \(n/4\) on independent copied restricted rows with conditional probability at least \(1/2\), by Markov.
Swap the two copies independently at each tested row.
For any fixed pattern the probability of a difference of counts at least \(n/4\) is at most \(e^{-n/32}\) by the independent sign bound.
There are at most \(\sum_{j\le 2|F|}\binom{8n}{j}\) patterns on the two samples, by the hyperplane region bound in \(2|F|\) real variables.
All thresholds are positive, so a tiny common contraction handles equalities for the closed tests.
This count and the choice of \(F\) together cost \(\exp(O(\vartheta\log(1/\vartheta))n)\).
For all sufficiently small fixed \(\vartheta\) the resulting failure is summable.
Approximation using the spare thresholds and subtraction of the \(6m\) sites give the claim.

Consequently, if \(F\) includes all \(|D_i|>1\), \(|F|\le6m\), and \(y\) has that many large entries on \(F\) with arbitrary other entries, then
\[
                      \|\pi_{F^c}y\|^2+\|\pi_{F^c}By\|^2\ge c_2 m .
\]
Otherwise the first estimate bounds the off-diagonal leakage of \(\mathbf1_{F^c}y\) by \(K\sqrt{c_2\vartheta}\) except on at most \(n/8\) rows.
On \(F^c\) the diagonal leakage and the full output each exceed \(c_1\sqrt\vartheta/4\) on at most \(16c_2 n/c_1^2\) rows.
For small absolute \(c_2\) this contradicts the second estimate.

Start \(S_B\) with the indices \(|D_i|>1\), fewer than \(m/2\) eventually by (1).
Whenever (8) fails take a witness with \(u=1\) by rescaling, and append its \(J\).
Stop if at least \(m\) sites have been added.
In that case the union \(F\) so far has size at most \(6m\), and the selected witnesses \(Z_l\) have \(\sum_l q_l\) between \(m/4\) and \(5m\).
Form \(y=\sum_l Z_l g_l\) with independent standard complex Gaussian vectors of the appropriate column dimensions.
At least \(m/4\) entries in \(F\) have variance at least one by disjointness.
With probability greater than \(1/2\) at least \(m/10\) entries there have modulus at least \(1/2\), by Markov on the failures among these entries.
Yet the expected sum of the two squared norms off \(F\) is at most \(5cm\) by the failing inequalities and independence.
This contradicts the preceding bound for small enough \(c\).
Thus the process terminates with (8).
Only existence on a sample is used.

<a id="compression"></a>
## From few visible coordinates to a fixed compression

Choose \(K_\vartheta\) large enough that \(X\) has at most \(m\) singular values above it eventually, using (5) and bounded normalized positive log.
Let \(U\) be the sum of the coordinate spaces \(S_X,S_{X^*}\) and both high singular subspaces of \(X\) at that cutoff.
Then \(\dim U\le6m\), and both \(X\) and \(X^*\) restricted on the right to \(U^\perp\) have norm at most \(K_\vartheta\).
Write \(M_U=\pi_U M|_U\) for orthogonal compression, \(k_Y(\ell)=\#\{i:s_i(Y)\le e^{-\ell}\}\).

We record the deterministic implication of [Lemma 4.2](../literature/pdf/BCH24--arxiv-v2.pdf#page=12).
If \(B=X\) or \(X^*\), \(w=z\) or \(\bar z\) respectively, \(|z|\le R\), and
\(\|(B-wI)|_V\|\le e^{-\ell}\) on a subspace of dimension \(d\ge1\), then for
\(\ell\ge C_R\log(en/d)+C_{R,\vartheta}\) either
\[
       k_{M_U}(\alpha\ell)\ge d/2
       \quad\text{or}\quad
       \#\{i:(\pi_V)_{ii}\ge e^{-\ell/5}\}\ge m                         \tag{9}
\]
for some \(\alpha>0\) depending only on \(R\).
Here \(\pi_V\) denotes the orthogonal projection.

Indeed list in decreasing order the row norms \(u_j\) outside \(S_B\) of an isometry onto \(V\).
Put \(f(q)=\sum_{j>q}u_j^2+d e^{-2\ell}\).
Apply (8) to the top \(q\) rows outside \(S_B\), using the residual bound to get \(f(q-1)\le(1+C/q)f(q)\) for \(1\le q\le m\) with \(C=C(R)\).
If the second alternative fails, \(f(m)\le2n e^{-\ell/5}\).
The sum \(\sum_j u_j^2\) is at most \(d e^{-4\alpha\ell}\) for sufficiently small \(\alpha\) depending only on \(C\).
Otherwise, with \(j_0=\lfloor d e^{-4\alpha\ell}/2\rfloor\), each \(u_j\le1\) gives \(f(j_0)>d e^{-4\alpha\ell}/2\).
Iteration or monotonicity bounds it above by
\[
                    2n e^{-\ell/5}(2en e^{4\alpha\ell}/d)^C.
\]
This is impossible for \(4(1+C)\alpha<1/10\) and sufficiently large \(C_R\).
Projection to \(U^\perp\) on \(V\) therefore has squared Hilbert--Schmidt norm at most \(d e^{-4\alpha\ell}\).
On a subspace of dimension at least \(d/2\) it has norm at most \(\sqrt2 e^{-2\alpha\ell}\).
Projection into \(U\) there is injective, and the compressed residual divided by the projected norm is at most
\((e^{-\ell}+(K_\vartheta+R)\sqrt2e^{-2\alpha\ell})/(1-\sqrt2 e^{-2\alpha\ell})\).
Increasing \(C_{R,\vartheta}\) gives (9), using the adjoint compression for \(B=X^*\).

<a id="deletion"></a>
## Successive removal of principal sites

Fix \(R,\vartheta\).
For dyadic \(\ell=2^r\), \(r\ge0,\ \ell\le n^2\), outside a set of \(z\) of area tending to zero almost surely, the following holds simultaneously for all sufficiently large levels with \(k=k_M(\ell)\ge h\).
\[
                 k\le C_R n e^{-\ell/C_R}
                       \quad\text{or}\quad
                 k\le4 k_{M_U}(\alpha\ell).                              \tag{10}
\]
The starting level may depend on \(\vartheta\).
Assume both bounds fail, taking \(C_R\) sufficiently large that (9) applies with every \(d\ge k/2\), once \(\ell\) exceeds twice its additive threshold.
Use the left and right singular subspaces at level \(e^{-\ell}\).
Every subspace of either one of dimension at least \(k/2\) satisfies the coordinate conclusion of (9).

Choose \(d_0=\lfloor10\log n\rfloor\) distinct good row sites successively.
At step \(j\) take the left space with all previously selected coordinates zero, of dimension at least \(k/2\).
At least \(m/2\) choices remain for a good site \(i_j\) at which some unit vector in this space has modulus at least \(e^{-\ell/10}\).
Let \(J_j\) be the complement of **all** sites selected through this step.
Use the principal square matrix \(M_{J_j,J_j}\), and its right singular projection \(Q_j\) up to \(e^{-\ell/2}\).
In the original right space set all coordinates selected **through this step** to zero.
This leaves dimension at least \(k/2\).
For each remaining unit vector the restriction to \(J_j\) lies within \(e^{-\ell/2}\) of the range of \(Q_j\), by the original residual and the singular value cutoff.
Thus at least \(m\) diagonal entries of \(Q_j\) are at least \(e^{-\ell/5}/4\), by testing the projected vectors coordinate by coordinate.

Restrict the left residual to \(J_j\) and multiply by \(Q_j\).
The previous sites contribute zero, and the term from the principal square matrix costs at most \(e^{-\ell/2}\).
The coefficient of the current row therefore gives
\[
                  \|M_{i_j,J_j} Q_j\|\le2 e^{-2\ell/5}.                 \tag{11}
\]
For a fixed ordered list, expose the last remaining principal matrix first and restore sites in reverse order.
At each restoration \(Q_j\) is known and the edges from \(i_j\) into \(J_j\) are still independent of it.
Their opposite entries are restored at this same step.
Use (7) with \(\theta=\vartheta/2,\ a=e^{-\ell/10}/2,\ u=4 e^{-3\ell/10}\).
For all large \(n\) and large enough fixed starting level the conditional probability of both projection tests at a step is at most \(\vartheta e^{-12}/4\).
The tests here are the diagonal count and (11), measurable using the entries restored so far.
No original singular space or random \(U\) is conditioned upon.

For fixed \(z,\ell\) the expected number of successful lists is at most \((n\vartheta e^{-12}/4)^{d_0}\).
Failure of both alternatives above would give at least \((m/2)^{d_0}\) lists.
The event of this many successful lists has probability at most \(e^{-10d_0}\) for large \(n\).
Integrating this measurable count test and summing over \(O(\log n)\) levels gives an almost surely vanishing exceptional area by summability.
The exceptional set can thus be defined without a measurable selection of \(U\).
This proves (10).

<a id="integral"></a>
## Summation and the exact residual criterion

Let \(L_Y=\sum_i\log^-s_i(Y)\).
For any fixed subspace \(V\) of dimension at most \(\rho n\), which may depend on the sample but is constant in \(z\),
\[
       L_{M_V}\le\sum_{i\le\rho n}\log^+s_i^\downarrow(M)
                         +\sum_{j=1}^{\dim V}\log^-|\lambda_j(X_V)-z| .
\]
This follows by compression of singular values and factoring the characteristic polynomial of \(X_V\).
Each scalar negative log has bounded integral on the disk, uniformly over its center.
Therefore (5) bounds the limsup of the normalized integrated loss uniformly on these subspaces by a quantity tending to zero with \(\rho\).
For \(V\) the whole space the same argument gives a bounded disk \(L^2\) norm of \(L_M/n\), since every scalar negative log has bounded disk \(L^2\) norm as well.

Discard the preceding exceptional area and \(\{L_M>n^2\}\).
The latter has vanishing area by the \(L^2\) bound and the discarded normalized integral is negligible by Cauchy--Schwarz.
On the remainder the sum in (2) equals
\(\int_L^{n^2}(k_M(t)-h)^+\,dt\).
Take \(L\) dyadic and large.
By monotonicity and (10), dyadic summation bounds this integral by
\[
       C_R n\sum_{\ell\ge L}^{\rm dyadic}\ell e^{-\ell/C_R}
                  + (8/\alpha)L_{M_U}.
\]
Indeed \(\sum_{\ell}^{\rm dyadic}\ell k_{M_U}(\alpha\ell)\le(2/\alpha)L_{M_U}\) by summing each singular value separately.
Divide by \(n\), integrate and send \(L\to\infty\), then \(\vartheta\downarrow0\), using \(\dim U\le6\vartheta n\) and the independence of \(\alpha\) from \(\vartheta\).
This proves (2), with only integer radii and countably many choices of the other parameters needed.

For almost every \(z\) simultaneously almost surely, the singular laws of \(M\) tend weakly to the free singular law of \(x-z\).
Apply the [array comparison](Yin_C_F0397_v1.md#weak) to the zero-diagonal inputs, restore the combined diagonal by (1) and the rank and norm comparison, and use Fubini.
Equation (5) allows all upper log cutoffs to be removed in disk \(L^1\).
For each fixed lower cutoff use bounded convergence first with an upper cutoff.
For the free limit use monotone convergence on the negative part as the lower cutoff tends to zero.
Its integral is finite by the [Brown potential formula](../literature/pdf/HS07--author.pdf#page=8), Theorem 2.7, the boundedness of \(x\) and the scalar negative log integral.
Consequently (2) and (3) imply convergence of the potentials in disk \(L^1\).
Conversely, if the potentials converge in disk \(L^1\), the integrated lower clipping error for all singular values, normalized by \(n\), tends for fixed \(L\) to the corresponding free clipping error by subtraction.
Its limsup vanishes as \(L\to\infty\).
The difference between the bottom \(h\) contribution to (3) and its contribution to this error is at most \(|D_R|Lh/n\).
This proves necessity of (3).

The distributional Laplacian gives weak convergence from potential convergence because the target is a probability.
Conversely (5) bounds the positive eigenvalue log tails by the [exterior-power inequality](Yin_C_F0393_v1.md#proof).
Indeed to test \(|\lambda|>K^2\) use \(\log^+|\lambda|\le2\log^+(|\lambda|/K)\) there, and the number of singular values above \(K\) is at most \(C n/\log K\).
The [centered kernel](Yin_C_F0393_v1.md#kernel) now upgrades weak convergence to all finite local potential norms.
This proves the equivalence.

<a id="derivatives"></a>
## Bounds from one-edge perturbations

We prove (3) under (4) and the two edge alternatives.
For almost every \(z\) the inverse \(G=M^{-1}\) exists for each sample.
Freeze one real coordinate \(t\) as the variable and all other represented data as coefficients.
The polynomial \(f(t)=\det M\) has degree at most two, since changing \(t\) changes just two opposite entries.
For fixed remaining data the identically zero polynomial can occur only at finitely many \(z\), by evaluating at \(t=0\).
The conditional probability of coming within \(\delta_n\) of any complex root is at most \(2n^{-6}\).
Else
\[
               |f'/f|\le2/\delta_n,\qquad |f''/(2f)|\le\delta_n^{-2}
\]
by factorization, including constant and linear polynomials.
For each disk the expected area of the union of the exceptional sets is \(O_R(n^{-4})\), by Fubini over the conditioning and the \(O(n^2)\) tests.
Thus almost surely the exceptional area tends to zero.
Remove also the disks of radius \(n^{-3}\) around every \(D_i\), of total area at most \(\pi n^{-5}\).
The original off-diagonal entries of all inputs have modulus at most \(n^2\) eventually almost surely by the second moments and a summable union bound.

For edge \(a<b\) the direction in color \(j\) gives by the two-entry determinant identity
\[
 \begin{split}
  f'/f&=c_j(\gamma G_{ba}+\bar\gamma G_{ab}),\\
  f''/(2f)&=-c_j^2(G_{aa}G_{bb}-G_{ab}G_{ba}).
 \end{split}                                                            \tag{12}
\]
In the first alternative solve the two first-derivative equations to bound both entries \(G_{ba},G_{ab}\) by \(C\delta_n^{-2}\).
In the second multiply the first equation for each coordinate by its actual \(t_\nu\) and sum over coordinates and colors.
In either case
\[
            |M_{ab}G_{ba}+M_{ba}G_{ab}|\le C n^2\delta_n^{-2}.
\]
Now \((MG+GM)_{aa}=2\) and \(|D_a-z|\ge n^{-3}\) give \(|G_{aa}|\le C n^6\delta_n^{-2}\).
The second equation in (12) bounds \(|G_{ab}G_{ba}|\le C n^{12}\delta_n^{-4}\).
One first-derivative equation with unit directions then bounds both entries individually by \(C n^6\delta_n^{-2}\), since the smaller modulus is bounded by the square root of the product.
This uses the same reflected edge in the two derivatives.

We obtain \(\log^-\!s_1(z)\le C+7\log n+2\log(1/\delta_n)\) off the exceptional area.
The \(h/n\) multiple tends to zero by (4).
On the exceptional set use the bounded disk \(L^2\) norm of \(L_M/n\) proved above.
This proves (3).
All asserted weak and potential implications now follow by the equivalence, the converse and the tail theorem already cited.
For a scalar polynomial of \(X\), use ordinary spectral mapping and Brown spectral mapping by factoring \(p(y)-z\) and applying [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) to the potential formula.
For a constant polynomial the result is immediate.
For positive degree the same array tail theorem applies to the polynomial in the original colors.

## Current assessment

[Selected decision](#decision-reflected-reviewed)

## Assessment history

### Decision reflected-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:13 |
| status | open |
| reason | The principal deletion argument gives a candidate bound above a logarithmic number of indices. The edge derivative calculation treats the remaining indices under additional conditional interval assumptions. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Integrated bound](#statement) | Arbitrary complex linear forms and supports under (L-off) and the combined diagonal condition, with an equivalent residual test. |
| support | [Edge assumptions](#smoothing) | Extra hypotheses giving sufficiency, equivalence, potential moments and scalar functions of a single matrix. |
| argument | [Positive logs and concentration](#proof) | Complete proof through the logarithmic integral and derivative argument. |
| support | [Common exceptions](#spread) | Triangular split, restricted independent rows and the simultaneous witness argument. |
| support | [Fixed compression](#compression) | One subspace for all shifts and both sides with a uniform exponent. |
| support | [Principal deletion](#deletion) | Restoring both directions at once while retaining the two dimension budgets. |
| support | [Integration](#integral) | Uniform integrals, the residual criterion and the potential and weak implications. |
| support | [Perturbations](#derivatives) | Two-entry identities and conditional interval bounds. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper normalizations and independence within each size. |
| dependency | [Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | ArXiv v2, Sections 4.1–4.3 and 4.7, independent estimates and deterministic compression argument with the indicated changes for reflected edges. |
| dependency | [Weak singular laws](Yin_C_F0397_v1.md#weak) | Lindeberg and rank perturbations on the original inputs. |
| dependency | [Converse](Yin_C_F0397_v1.md#statement) | Necessary active-color conditions from mean weak convergence. |
| dependency | [Tails](Yin_C_F0393_v1.md#statement) | Potential moments under bounded average raw diagonal second moments. |
| dependency | [Paths](Yin_C_F0393_v1.md#paths) | Singular power tails of zero-diagonal inputs and large diagonal entries. |
| dependency | [Products](Yin_C_F0393_v1.md#proof) | Exterior powers and singular lists. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | From weak to local potentials with log tails. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, potential and Laplacian. |
| dependency | [Multiplication](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Brown spectral mapping by factorization. |

### Decision reflected-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:22 |
| status | proved |
| reason | The two orientations are exposed together in the reverse restoration of principal sites. Independent inspection confirms the common compression, the exact residual criterion and the additional derivative argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Integrated bound](#statement) | Arbitrary complex linear forms and supports under (L-off) and the combined diagonal condition, with an equivalent residual test. |
| support | [Edge assumptions](#smoothing) | Extra hypotheses giving sufficiency, equivalence, potential moments and scalar functions of a single matrix. |
| argument | [Positive logs and concentration](#proof) | Complete proof through the logarithmic integral and derivative argument. |
| support | [Common exceptions](#spread) | Triangular split, restricted independent rows and the simultaneous witness argument. |
| support | [Fixed compression](#compression) | One subspace for all shifts and both sides with a uniform exponent. |
| support | [Principal deletion](#deletion) | Restoring both directions at once while retaining the two dimension budgets. |
| support | [Integration](#integral) | Uniform integrals, the residual criterion and the potential and weak implications. |
| support | [Perturbations](#derivatives) | Two-entry identities and conditional interval bounds. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper normalizations and independence within each size. |
| dependency | [Bai, Cui and Hu](../audits/literature/BCH24/Yin_U001.md#bch24-u001) | ArXiv v2, Sections 4.1–4.3 and 4.7, independent estimates and deterministic compression argument with the indicated changes for reflected edges. |
| dependency | [Weak singular laws](Yin_C_F0397_v1.md#weak) | Lindeberg and rank perturbations on the original inputs. |
| dependency | [Converse](Yin_C_F0397_v1.md#statement) | Necessary active-color conditions from mean weak convergence. |
| dependency | [Tails](Yin_C_F0393_v1.md#statement) | Potential moments under bounded average raw diagonal second moments. |
| dependency | [Paths](Yin_C_F0393_v1.md#paths) | Singular power tails of zero-diagonal inputs and large diagonal entries. |
| dependency | [Products](Yin_C_F0393_v1.md#proof) | Exterior powers and singular lists. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | From weak to local potentials with log tails. |
| dependency | [Brown formula](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7, potential and Laplacian. |
| dependency | [Multiplication](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Brown spectral mapping by factorization. |
| review | [Independent review](../audits/reviews/Yin_R_F0402_v1.md#finding) | Full proof including both support alternatives, the independent inputs to each restoration and the separate diagonal conditions for sufficiency and necessity. |
