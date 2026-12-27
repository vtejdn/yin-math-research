---
author: Yin
---

# Concentration of responses of an actual singular inverse at logarithmic average degree

<a id="statement"></a>
<a id="scope"></a>
## Question and conclusion of the test

A development agent prepared the response and concentration argument for Yin on 2026-12-27.
For the [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [power bound on a conditional fluctuation](Yin_C_F0725_v1.md#statement) permits pure Bernoulli laws with \(np_n\ge n^\delta\) for any fixed \(\delta>0\), \(p_n\le1/2\).
The [growing level theorem](Yin_C_F0737_v1.md#statement) reaches some smaller degrees using [row sampling on a growing tuple](Yin_C_F0736_v1.md#table).
We test its uniform cube probability input at logarithmic degree, for which the theorem makes no claim.

Here is an obstruction involving the [actual three-group inverse](Yin_C_F0681_v1.md#targets).
The [earlier concentration example](Yin_C_F0719_v1.md#limit) uses arbitrary solutions on ordinary sites and free corrections on omitted columns.
The example below uses an actual singular denominator, the response of the original inverse, and even entries of the matrix with the marked noise coefficient on both sides.
The denominator has a bounded free inverse and a finite-sample kernel of dimension tending to infinity in probability.

Take any fixed number \(b\ge1\) of primary axes.
Take a deterministic sequence \(u=u_n\rightarrow\infty\), \(u=o(\log n)\), and let \(1\le h=h_n=o(u)\) be the number of levels.
We give a fixed affine realization with exact signed Bernoulli entries and zero diagonals, of expected degree before centering asymptotic to \((\log n)/8\).
For the responses use any deterministic list at each size of nonreal levels with nonreal, pairwise distinct squares, avoiding any fixed exclusions for changes of channel basis.
The high probability estimate is uniform for a prescribed list of such levels.
For any fixed \(\lambda>0\), with probability tending to one the following holds for the indicated primary list and **every** retained set \(J\) of at least \(\lambda n\) sites.

* There are \(bh\) independent linear functionals on the complex span of the stacked noise columns on \(J\).
  The vector of all their values has a common partition into \(O(u)\) classes, apart from \(o(n)\) exceptional sites.
  On the exceptional sites we will use a count of \(O(u\log n)\).
* In a fresh row with the list frozen, the joint image under these functionals has at least a fixed positive mass on only \(n^{o(1)}\) points.
  This remains true with independent entry records exposed as in the conditional experiment, on all but \(o(n)\) rows.
* If one discards \(k'<bh\) complex dimensions before sampling, the [small-box estimate](#boxes) at side \(1/L\) loses at least
  \[
                 (bh-k')\log L-O(R)-o(\log n)
  \]
  in the logarithm relative to \(L^{-R}\), where \(R=O(bh)\) is the retained real dimension.
  In particular for fixed \(h\) and \(L=n^a\), \(a>0\), this rules out the polynomial box estimate even after any such projection.
  Taking \(u=(\log n)/\sqrt{\log\log n}\) also permits \(h\) of order \((\log n)/\log\log n\), with a loss of order \(\log n\) at \(L=(\log n)^a\) if \(k'\le(1-c)bh\) for a fixed \(c>0\).

These high probability obstructions also hold eventually almost surely along a deterministic subsequence under any coupling, by choosing summable failure probabilities.
This tests the uniform sampling estimate on the full response space with the [dimension charge at each row](Yin_C_F0725_v1.md#count).
It leaves open a method which eliminates these components without that charge.
In fact the [spectral conclusion](#spectrum) holds in this example for every coupling across sizes.

<a id="argument"></a>
<a id="pencil"></a>
## A pencil which detects the common isolated vertices

Use \(m_0=4\), \(p=p_n=d_n/n\) with
\[
 d_n=\frac{\log(n/u)}{2m_0},\qquad
                  a_n=\frac1{\sqrt{np(1-p)}}.
\]
Only sufficiently large sizes matter.
For every letter take strict upper entries \(\theta a_n(M-p)\) with independent Bernoulli indicators \(M\) of parameter \(p\), zero diagonal and Hermitian reflection.
Here \(\theta=1\) except for one letter \(V\) with \(\theta=\mathrm i\).
The entries are centered with second absolute moment \(1/n\), and their moduli are at most \(1/\sqrt{d_n}\), giving (L-off).
Use \(2m_0\) real letters in disjoint pairs, with \(D_j\) the first minus the second in pair \(j\).
Use three additional independent letters \(A,V,Y\), marking the real letter \(Y\).

Let \(D\) be the vertical stack of the \(D_j\), \(E\) the inclusion of the first channel, and put
\[
           Q=\begin{pmatrix}0&D^*\\ D&I\end{pmatrix},\qquad
           \Pi=I-E^*Q^\dagger Q E .
\]
Then \(\ker Q=E\ker D\) by the two equations of the block matrix and positivity of \(D^*D\), so \(\Pi\) is the orthogonal projection onto \(\ker D\).
In fact in the free model
\[
                        D(s)^*D(s)\ge 2(\sqrt{m_0}-1)^2 I .
\]
To see this represent the semicirculars by the sums of left creation and annihilation on the full Fock space over orthonormal vectors, using the vacuum state.
The marginal vacuum moments count pairings without crossings by matching each annihilation to the most recent unmatched creation when reading the product from right to left.
Equivalently the polynomials \(P_0=1,\ P_1=x,\ P_{k+1}=xP_k-P_{k-1}\) in one such sum send the vacuum, or any word starting in another letter, to that vector prefixed by \(k\) copies of the given letter.
This follows by the recurrence and the action of the adjoint creation operator on the first tensor factor.
Thus these monic polynomials of positive degree have zero vacuum mean and span all centered polynomials in that letter.
Alternating centered products have zero vacuum mean by the same prefix property, verifying freeness.
The marginal moments are the semicircle moments since all pairings without crossings of a single color contribute one and the other terms vanish.

The normalized differences use the left creations \(L_j\) on the orthonormal differences of the two vectors in each pair divided by \(\sqrt2\).
They are isometries with mutually orthogonal ranges.
For any vector \(z\),
\[
 \left(\sum_j\|(L_j+L_j^*)z\|^2\right)^{1/2}
 \ge \sqrt{m_0}\|z\|-\left(\sum_j\|L_j^*z\|^2\right)^{1/2}
 \ge (\sqrt{m_0}-1)\|z\|.
\]
Restoring the factor \(\sqrt2\) gives the bound.
Equality of the spectral measures of the bounded positive operators in the two models follows by equality of the moments and polynomial approximation.
Faithfulness of the given trace then gives the same operator inequality there.
The Schur complement of the identity in \(Q(s)\) is \(-D(s)^*D(s)\), so \(Q(s)\) has bounded inverse and \(\Pi(s)=0\).
At the all-zero tuple \(Q\) is singular, placing the denominator in the bounded free tier without universal Hermitian invertibility.

Use output channels numbered \(0,\ldots,7\) and let the actual evaluation be
\[
 R_n x=\big(0,\;Yx_0,\; A x_1,\;V x_2,\;
       \Pi(x_3+x_5),\; Vx_4,\;Yx_5,\;Y(x_6+x_7)\big)^{\mathsf T}.       \tag{1}
\]
This is one affine realization \(D_{\rm out}-C Q^\dagger B\).
Use \(D_{\rm out}\) given by (1) with \(\Pi\) replaced by \(I\), \(B x=Q E(x_3+x_5)\), and \(C\) inserting \(E^*\) in output channel 4.
The scalar diagonal factor \(Y-z\) in channel 7 is nonconstant.
The other rows have no input from channel 7.

Let \(K\) be the common isolated sites of the \(m_0\) graphs in which an edge is present when the two indicators of that pair differ.
Write \(k=|K|\).
The edge probability in each graph is \(q=2p(1-p)\).
Then
\[
                 k/u\longrightarrow 1\quad\text{in probability},
       \qquad \Pr\{\ker D=\mathbb C^K\}\longrightarrow1 .              \tag{2}
\]
Indeed \(\mathbb E k=n(1-q)^{m_0(n-1)}\sim u\), and the ratio of the two-site isolation probability to the square of the one-site probability is \((1-q)^{-m_0}=1+o(1)\).
For the kernel divide \(D\) by \(a_n\) and reduce the integer entries modulo two.
The resulting stack consists of the graph adjacency matrices over \(\mathbb F_2\).
It suffices to show that every vector in its kernel is supported on \(K\) with probability tending to one, since a nonzero minor modulo two gives a nonzero real minor.

For an indicator vector of support \(S\) of size \(s\), each graph must have even counts into \(S\) at the exterior vertices.
Put \(r_s=(1+(1-2q)^s)/2\).
The exterior probability is \(r_s^{m_0(n-s)}\).
For \(s\le n^{1/4}\) this equals \((u/n)^s e^{o(1)}\) uniformly, by \(\log r_s=-qs+O(q^2s^2)\).
Conditionally on these parities, a support meeting the complement of \(K\) requires either an internal edge or at least two edges in one exterior count.
The conditional probability is \(O(s^2 q+ns^2 q^2)\) by a union bound, using \(r_s\ge1/2\).
Summing over the supports in this range therefore costs at most
\[
               O\big((\log n)^2/n\big)
                          \sum_{s\ge1}s^2u^s/s!=n^{-1+o(1)}.
\]
For \(n^{1/4}<s\le\epsilon/q\), with a small fixed \(\epsilon>0\), the probability of exactly one edge in an exterior count is at least \(0.9 sq\).
The exterior bound is at most \(\exp(-0.85s\log n)\) eventually, whereas \(\binom ns\le(en/s)^s\).
For \(\epsilon/q<s\le\eta n\) the exterior bound is \(\exp(-c_\epsilon n)\) for \(\eta<1/2\), absorbing the support count if \(\eta\) is sufficiently small.
Finally for \(s>\eta n\) fix \(F\subset S\) of size \(\lfloor s/2\rfloor\) and expose everything except the edges between \(F\) and \(F^c\).
At each row outside \(F\) the required parity on edges to \(F\) has conditional probability at most \(r_{|F|}=1/2+o(1)\), independently over rows and graphs.
The bound \((1/2+o(1))^{m_0 n/2}\) absorbs all \(2^n\) supports.
This proves (2).

<a id="response"></a>
## The step functions in the physical response

Take disjoint primary sources \(f_\alpha=e_{a_\alpha}-e_{b_\alpha}\), \(1\le\alpha\le b\), in the primary leaf interval of the [two cuts](Yin_C_F0681_v1.md#cuts).
Their common nonzero normalization can be changed without affecting the assertions below.
The indices can first be fixed independently of \(D,A,V\).
Use \(h\) prescribed nonreal levels \(z_j\) with nonreal, pairwise distinct squares, as is the case for almost every tuple.
For the actual [bordered inverse](Yin_C_F0621_v1.md#border), the response on the output channels from a source in output channel 1 is exactly \((R_n-z)^{-1}\) on that source.
This holds for every transverse border by the middle equations there.
The levels used here avoid the finite spectrum, since the nonzero eigenvalues of the feedback block on 4 and 5 have squares in the spectrum of the Hermitian compression of \(V\), and \(Y\) is Hermitian.

Solve \((R_n-z)x=(0,f_\alpha,0,\ldots,0)^{\mathsf T}\).
The first four inputs are \(0,-f_\alpha/z,-A f_\alpha/z^2,-V A f_\alpha/z^3\).
On (2) we have
\[
       x_4\in\mathbb C^K,\qquad
       (z^2I-V_{K,K})(x_4)_K=-(V A f_\alpha)_K/z^2,\qquad
                                x_5=Vx_4/z .                           \tag{3}
\]
The coefficient of \(Y\) in the physical system takes the channel 0 input into output 1, and its output 6 reads input 5.
Thus the scalar \(x_{5,l}\) is read by the two marked coefficients on this response.
It is also a row on the stacked noise columns \(w_{lj}=\theta_j\mathbb H_j x_l^{\rm stack}\) of [the simultaneous test](Yin_C_F0724_v1.md#system), returning zero on \(j\ne Y\).
Use the first orientation and the identity drive column for channel 1 at the selected axis and level.
The fixed input and output basis changes there preserve this assertion by taking linear combinations of the identity drive columns and of the output coordinates.
In detail, for changed matrices \(U H_j F\), the noise applied to the inverse with identity drives becomes \(U H_j G U^{-1}\) in site blocks, so apply the inverse basis changes to the chosen row and column.

Order the \(k\) sites of \(K\) and index the \(k+1\) gaps by \(r=0,\ldots,k\) according to the number of sites of \(K\) to their left.
Let \(S_{lt}=\operatorname{sgn}(t-l)\), \(T=S_{K,K}\), and let \(B_*\) have rows
\[
           (B_*)_{rt}=\begin{cases}-1&t\le r,\\1&t>r,\end{cases}
                                \qquad 1\le t\le k .
\]
These are the rows of \(S\) from a gap to \(K\), including the same formal definition for empty gaps.
Write \(c=-\mathrm i p a_n\).
With probability tending to one, \(A f_\alpha\) is supported on \(O(\log n)\) sites off \(K\) for every \(\alpha\).
Indeed the centered parts cancel outside the source sites, the degrees there are \(O(\log n)\) by the exponential moment bound, and \(K\) is an independent uniform set given \(k\).
There are also no successes of \(V\) inside \(K\) or between \(K\) and these supports with probability tending to one, by independence and \(p\,O(k^2+k\log n)=o(1)\).
Put
\[
             \xi^\alpha_r=\sum_{l\ {\rm in\ gap}\ r}(A f_\alpha)_l/a_n .
\]
Then \(V_{K,K}=cT\), \((V A f_\alpha)_K=-c a_n B_*^{\mathsf T}\xi^\alpha\).
Outside the set \(\mathcal E\) consisting of \(K\) and its neighbors in the success graph of \(V\), equation (3) gives exactly
\[
        x_{5,l}(z,\alpha)=
          \frac{c^2 a_n}{z^3}
             \big[B_*(z^2I-cT)^{-1} B_*^{\mathsf T}\xi^\alpha\big]_r
                        \qquad(l\ {\rm in\ gap}\ r).                   \tag{4}
\]
We have \(|\mathcal E|=O(k\log n)\) with probability tending to one by the same degree bound.

<a id="independence"></a>
## Independence on every fixed positive fraction of sites

We show that the \(bh\) vectors in (4) are linearly independent on every \(J\setminus\mathcal E\) for \(|J|\ge\lambda n\), with probability tending to one.
This is rank over \(\mathbb C\), with no lower bound required on the least stretch.
The estimates also apply to any fixed number of disjoint primary differences per axis, summed with signs and with all supports disjoint.
In that case take the corresponding signed sum as \(f_\alpha\).

Condition on \(K\) of size \(k\sim u\).
The gap sizes are uniform compositions of \(n-k\) into \(k+1\) nonnegative parts before the locations of \(K\) are specified.
Here are two properties of this composition that hold with probability tending to one.

1. All but \(o(k)\) gaps have length at least \(\lfloor \zeta n/k\rfloor\) where \(\zeta=\sqrt{u/\log n}\).
   For a fixed gap the probability that its length is at least \(l\) is \(\binom{n-l}k/\binom nk\).
   The expected fraction of shorter gaps at the indicated threshold is \(O(\zeta)\), so Markov's inequality suffices.
2. Every set of gaps containing at least \(\lambda n/2\) sites has at least \(\epsilon k\) members for some fixed \(\epsilon>0\).
   Otherwise round their lengths down to multiples of \(\lfloor n/k\rfloor\).
   If \(\epsilon<\lambda/4\), the total of these lower bounds is at least \(\lambda n/4\).
   For any one list of lower bounds of total \(l\) the probability is again \(\binom{n-l}k/\binom nk\), at most \((1-\lambda/4)^k\) here.
   The number of lists is at most \(\exp(O(\epsilon\log(1/\epsilon)k))\) for large \(k\), by choosing at most \(\epsilon k\) locations and allocating at most \(2k\) units among them.
   Choose \(\epsilon\) sufficiently small.

Now fix such gap locations and expose the entries of \(A\) between the boundedly many source indices.
In the long gaps the \(\xi^\alpha_r\) are independent over gaps and axes, up to fixed translations by the exposed data.
Indeed all unexposed summands come from edges between a site outside all sources and a source of the indicated axis.
Their maximal atom tends to zero uniformly.
One may keep just the summands from one source index, giving up to sign a binomial variable with at least \(\lfloor\zeta n/k\rfloor-O(1)\) trials.
Its mean is at least a constant times \(\sqrt{\log n/u}\rightarrow\infty\), and its maximum atom is \(O((Np(1-p))^{-1/2})\) for \(N\) trials.
For instance integrate \(|1-p+p e^{\mathrm i t}|^N\le \exp(-c_0 Np(1-p)t^2)\) on \([-\pi,\pi]\) in Fourier inversion.
Freeze the short gaps as well.
We have imposed no condition on the support of \(A f_\alpha\) or on \(V\) for this calculation.
The formula (4) is used on intersecting the resulting rank event with the previous high probability events.

Take any set \(F\) of at least \(\epsilon k\) gap indices.
The matrix \(B_*\) has rank \(k\) since successive row differences read the individual coordinates up to the factor \(-2\).
Consequently its restriction to \(F\) has rank at least \(|F|-1\).
The skew-Hermitian \(T\) has simple spectrum.
For an eigenvector with eigenvalue \(t\), subtraction of successive equations gives \((t+1)v_{j+1}=(t-1)v_j\), and \(t+1\ne0\).
Each eigenspace thus has dimension at most one, and \(T\) is normal.

A dependence on \(F\) among the columns of (4), absorbing their nonzero scalar factors, would give
\[
  \sum_{\alpha=1}^b (B_*)_{F,:}
     \left(\sum_{j=1}^h a_{j\alpha}(z_j^2 I-cT)^{-1}\right)
                          B_*^{\mathsf T}\xi^\alpha=0                 \tag{5}
\]
with one coefficient normalized to one.
In that axis the rational function \(\sum_j a_{j\alpha}/(z_j^2-c t)\) is nonzero by distinctness of the poles.
Its numerator has degree at most \(h-1\).
The middle matrix has nullity at most \(h-1\) by the simple spectrum.
Thus the rank of the differential in the long-gap variables alone is at least
\[
                  |F|-1-(h-1)-o(k)\ge q_*:=\lfloor\epsilon k/2\rfloor .
\]
This holds for every possible choice of the remaining dependence coefficients.

For completeness a polynomial count handles those continuous choices.
There are \(N=O_b(k)\) long-gap variables, each with a finite law of maximal atom at most \(1/M\) for an integer \(M\rightarrow\infty\).
Each such law is a mixture of uniform measures on \(M\) distinct values.
Indeed a probability vector with entries at most \(1/M\) and two entries strictly between the bounds is a convex combination of two vectors obtained by moving those two entries in opposite directions up to the first reached bound.
Iteration reaches the uniform vectors, since one strictly intermediate entry alone is impossible.
Condition independently on these sets.

Keep one choice of normalized coefficient and \(q_*\) independent equations at the witnesses, costing at most \(bh\,2^{k+1}\) choices.
For each successful grid point keep one witness with its \(bh-1\) additional parameters.
Tensor products of the ordinary univariate Lagrange polynomials on the grids give independent evaluations at these witnesses, at degree at most \(NM\).
Multiply each polynomial by all monomials of total degree at most \(NM\) in the \(q_*\) equations of (5).
These products are independent by [the argument with independent differentials](Yin_C_F0715_v1.md#rank).
Indeed the least order in a relation, at each witness, has independent monomials in the differentials with coefficients the corresponding combinations of grid evaluations.
The total degrees are at most \(3NM\).
Hence the number of grid points for this choice is at most
\[
       \binom{3NM+N+bh-1}{N+bh-1}\bigg/\binom{NM+q_*}{q_*}.
\]
Dividing by \(M^N\) gives \(\exp(O_b(k))M^{bh-1-q_*}\) as an upper bound, by the binomial product bounds and \(N\) comparable to \(k\).
This tends to zero even after the indicated choices and the union over \(2^{k+1}\) possible sets \(F\), since \(bh=o(k)\).
The gap properties and \(|\mathcal E|=o(n)\) now prove the independence assertion.
In particular the \(bh\) functionals reading (4) are independent on the span of the noise columns on any retained \(J\).

The sources can be actual disjoint exchanges at a primary center in \(Y\).
Choose a uniform center in its interval and sample the bounded number of distinct success and failure positions uniformly from the leaf interval, independently of \(D,A,V\).
There are enough with probability tending to one since \(d_n\rightarrow\infty\).
For availability in the [ordinary test](Yin_C_F0631_v1.md#gaussian), the center misses the unavailable set with probability tending to one by its size \(o(n)\).
The same holds for the selected leaves even if this set depends on the array.
Indeed only \(o(n)\) centers have fewer than \(c_1 d_n\) successes or fewer than \(c_1 n\) failures there with high probability by the binomial tails and Markov's inequality for the fraction.
All leaf degrees are \(O(d_n)\) with high probability by the exponential moment bound since \(d_n\) is comparable to \(\log n\).
Thus the fraction of selected success positions in any \(o(n)\) unavailable set, averaged over the remaining centers, tends to zero, and the same follows immediately for failure positions.
The resulting increments have common modulus \(a_n\) and disjoint supports, hence the required polynomial lower bound for the least stretch.
This does not require the exchanges to lie inside a prescribed rare event.

<a id="boxes"></a>
## A loss of dimensions in the conditional small-box test

Write \(B_J\) for the complex span of the \(w_{lj}\), \(l\in J\), with \(j\) now indexing the letters.
Let \(A_*:B_J\rightarrow\mathbb C^r\) be any surjection with kernel dimension \(k'<bh\).
Put \(v_{lj}=A_*w_{lj}\), and take any
\[
                           s_*=bh-k'
\]
orthonormal rows of a matrix \(\Lambda\) in \(\mathbb C^r\) whose compositions with \(A_*\) belong to the span of the functionals reading (4).
Such a choice exists since vanishing on \(\ker A_*\) imposes at most \(k'\) conditions.
Thus \(\Lambda v_{lj}=0\) for letters other than \(Y\), and for \(j=Y\) the vector \(\Lambda v_{lj}\) is constant on each gap outside \(\mathcal E\).
This holds for every permitted change of coordinates, including the nominal covariance normalization.

Freeze these coefficients and test a fresh row \(i\notin J\).
One can use the full entry laws or any fixed independent record experiment of [the conditional sampling form](Yin_C_F0724_v1.md#table), writing the raw variable as offset plus \(\eta_n Z\) with common \(\eta_n>0\).
We need only that the fresh conditional draw of each entry recovers its two original values after this affine change, with fresh draws conditionally independent.
For the \(Y\) entries let \(p'_{il}\) be the conditional success probabilities.
With probability tending to one every row and column sum of these probabilities over the full off-diagonal array is \(O(\log n)\).
Indeed the entries in one such sum are independent in \([0,1]\) of expectation \(p\), so exponential Markov at one gives a bound \(e^{(e-1)d_n-t}\) at threshold \(t\).
This test holds before any choices of \(J,\mathcal E\) or coefficients.
Since \(|\mathcal E|=O(k\log n)\), on all but \(O(k(\log n)^2)=o(n)\) rows the conditional expected number of fresh successes to \(\mathcal E\) is at most \(1/16\).

On any remaining row the conditional probability of no such successes and at most \(C\log n\) total successes in \(Y\) is at least \(3/4\) for a sufficiently large \(C\).
On this event the image under \(\Lambda\) of
\[
                  Z_i^*=\frac1{\sqrt n}\sum_{l\in J,j>0}
                                      Z_{il,j}v_{lj}
\]
has at most
\[
         N_n=\binom{\lceil C\log n\rceil+k+1}{k+1}
                   =\exp(o(\log n))                                   \tag{6}
\]
possible values.
The offset is fixed on each edge, and the difference of the two raw values in \(Y\) is common to all positions because \(Y\) is real.
Thus only the counts of successes by gap matter.
The last estimate follows from \(k=o(\log n)\) and \(x\log(1+1/x)\rightarrow0\) at zero.

Consider any representation at a scale \(L\ge1\),
\[
 Z_i^*=L_0 z_i+e_i,\qquad z_i\in\mathbb R^R,\qquad L_0L_0^*\ge I_r/2,
 \qquad
 \mathbb E_i\|z_i\|^2\le C_0 R,\qquad
 \mathbb E_i\|e_i\|^2\le C_0 R L^{-4},                               \tag{7}
\]
where \(\mathbb E_i\) is for fresh draws conditional on the records.
These are the bounds used with the nominal real decomposition and conditional covariance tests, with \(C_0\) fixed.
Here \(R\le 2\dim B_J=O(bh)\) in that application.
By Markov's inequality and (6), on a set of conditional probability at least \(1/2\),
\(\|z_i\|\le C_3\sqrt R\) and \(\Lambda L_0 z_i\) is within \(C_3\sqrt R/L\) of one of those \(N_n\) values.

The real linear map \(v\mapsto\Lambda L_0 v\) on \(\mathbb R^R\) has at least \(s_*\) singular values at least \(1/2\).
Indeed on any \(s_*-1\) real directions take a complex unit row annihilating their images.
Its composition with \(\Lambda L_0\) has complex Euclidean norm at least \(1/\sqrt2\), so its real or imaginary part has norm at least \(1/2\) and kills those directions.
Apply the singular value characterization.
For each value in (6) the top \(s_*\) right singular coordinates therefore lie in a ball of radius \(2C_3\sqrt R/L\) about a fixed point.
All other coordinates remain in a ball of radius \(C_3\sqrt R\).
The number of disjoint grid cubes of side \(1/L\) meeting this region is at most \(C_4^R L^{R-s_*}\).
To see this enlarge the two radii by \(\sqrt R/L\), compare volumes to \(L^{-R}\), and use the ball volume bound \((C_5/\sqrt j)^j\) in dimension \(j\), obtained by integrating a Gaussian on the unit ball.
The remaining factor \((R/s_*)^{s_*/2}(R/(R-s_*))^{(R-s_*)/2}\) is at most \(2^{R/2}\), with empty factors one.
We obtain
\[
         \sup_{\text{cubes }D\text{ of side }1/L}
         \Pr_i\{z_i\in D\}\ \ge\
                   \frac{L^{-(R-s_*)}}{2N_n C_4^R}.                    \tag{8}
\]

Thus the loss persists for natural growing level counts whenever \(s_*\log L\) is at least a fixed positive multiple of \(\log n\).
For the [count with a kernel charge](Yin_C_F0725_v1.md#count), discarding \(k'\) dimensions costs \(k'\) variables per row.
The worst box bound alone would lose an additional \(bh-k'\) powers of \(L\) per row up to the indicated errors.
Their sum already matches the maximum \(bh\) variations even if every site and level pair were available.
In particular projecting away all obstructed directions at that cost cannot restore the rank surplus.
This compares the inputs of that proof.
It gives no lower bound on the probability of an actual failed assignment, and does not exclude using a different row statistic or algebraically removing the affected channels.

<a id="spectrum"></a>
## The spectral limit in the example

The [rank and selfadjoint limits](Yin_C_F0477_v1.md#arrays) give \(\dim\ker D=o(n)\) and weak convergence of the eigenvalue probabilities of \(Y\) to the standard semicircle law almost surely for any coupling.
The first assertion also follows from the rank of \(Q\).
In (1) the square of the diagonal block on 4 and 5 has rank at most \(2\dim\ker D\).
Thus at most that many of its eigenvalues can be nonzero, counted algebraically.
The remaining diagonal blocks contribute zeros and the spectrum of \(Y\).
The limit is consequently seven eighths of the atom at zero plus one eighth of the semicircle probability.
This equals the free Brown probability since \(\Pi(s)=0\) and the free output is lower triangular.
Indeed at nonreal shifts use [multiplicativity and elimination by shears](Yin_C_F0394_v1.md#proof) with invertible diagonal entries, giving the indicated weighted log potential almost everywhere.
The obstruction concerns the uniform response test for this realization and leaves the general almost sure question at subpower degrees unresolved.

## Current assessment

[Selected decision](#decision-logarithmic-response-reviewed)

## Assessment history

### Decision logarithmic-response-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:25 |
| status | open |
| reason | The proposed bounded free example uses the common isolated sites and the response of the actual bordered inverse to test the uniform sampling estimate. Its spectral limit is calculated separately. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Response concentration](#statement) | A bounded free denominator with an increasing sample kernel, and loss of dimensions in the uniform fresh row test at logarithmic degree. |
| argument | [Fixed affine realization](#argument) | Free lower bound, common isolated vertices and the step functions from the physical inverse. |
| support | [Rank on each large subset](#independence) | Arbitrary fixed primary width and growing lists of prescribed levels. |
| support | [Small cubes](#boxes) | Loss after arbitrary projection with the stated second moment bounds, also with conditional records. |
| support | [Spectral limit](#spectrum) | Almost sure agreement in this example and the distinction from a spectral obstruction. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention, denominator tiers and normalized output. |
| dependency | [power bound on a conditional fluctuation](Yin_C_F0725_v1.md#statement) | Scope of the power bound for signed inputs. |
| dependency | [growing level theorem](Yin_C_F0737_v1.md#statement) | Benchmark for successful subpower degrees. |
| dependency | [row sampling on a growing tuple](Yin_C_F0736_v1.md#table) | Uniform cube probability input being tested outside the theorem hypotheses. |
| dependency | [actual three-group inverse](Yin_C_F0681_v1.md#targets) | Full response with the two marked noise maps. |
| dependency | [earlier concentration example](Yin_C_F0719_v1.md#limit) | Distinction from earlier arbitrary solutions. |
| dependency | [count with a kernel charge](Yin_C_F0725_v1.md#count) | Scope of the per-row charge for omitted dimensions. |
| dependency | [two cuts](Yin_C_F0681_v1.md#cuts) | Location of primary sites and possible disjoint exchanges. |
| dependency | [bordered inverse](Yin_C_F0621_v1.md#border) | Identification of the actual output responses at nonreal levels. |
| dependency | [the simultaneous test](Yin_C_F0724_v1.md#system) | Noise columns of the stacked equations. |
| dependency | [the argument with independent differentials](Yin_C_F0715_v1.md#rank) | Evaluation rank by multiplication with equations of independent differential. |
| dependency | [ordinary test](Yin_C_F0631_v1.md#gaussian) | Availability of marked supports and Gaussian prefix conditions. |
| dependency | [the conditional sampling form](Yin_C_F0724_v1.md#table) | Conditional draws, real decomposition and discarded errors. |
| dependency | [rank and selfadjoint limits](Yin_C_F0477_v1.md#arrays) | Normalized asymptotic nullities and the semicircle limit for the selfadjoint letter. |
| dependency | [multiplicativity and elimination by shears](Yin_C_F0394_v1.md#proof) | Free determinant of the triangular output away from the real line. |

### Decision logarithmic-response-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:36 |
| status | proved |
| reason | The independent review verifies the physical response and its independence on every large retained set, the conditional cube bound and the separate spectral limit. Its attribution query for the locally proved Fock model is resolved by the checked journal statement linked below. The obstruction is to the indicated row estimate, without a failure of spectral convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Response concentration](#statement) | A bounded free denominator with an increasing sample kernel, and loss of dimensions in the uniform fresh row test at logarithmic degree. |
| argument | [Fixed affine realization](#argument) | Free lower bound, common isolated vertices and the step functions from the physical inverse. |
| support | [Rank on each large subset](#independence) | Arbitrary fixed primary width and growing lists of prescribed levels. |
| support | [Small cubes](#boxes) | Loss after arbitrary projection with the stated second moment bounds, also with conditional records. |
| support | [Spectral limit](#spectrum) | Almost sure agreement in this example and the distinction from a spectral obstruction. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention, denominator tiers and normalized output. |
| dependency | [power bound on a conditional fluctuation](Yin_C_F0725_v1.md#statement) | Scope of the power bound for signed inputs. |
| dependency | [growing level theorem](Yin_C_F0737_v1.md#statement) | Benchmark for successful subpower degrees. |
| dependency | [row sampling on a growing tuple](Yin_C_F0736_v1.md#table) | Uniform cube probability input being tested outside the theorem hypotheses. |
| dependency | [actual three-group inverse](Yin_C_F0681_v1.md#targets) | Full response with the two marked noise maps. |
| dependency | [earlier concentration example](Yin_C_F0719_v1.md#limit) | Distinction from earlier arbitrary solutions. |
| dependency | [count with a kernel charge](Yin_C_F0725_v1.md#count) | Scope of the per-row charge for omitted dimensions. |
| dependency | [two cuts](Yin_C_F0681_v1.md#cuts) | Location of primary sites and possible disjoint exchanges. |
| dependency | [bordered inverse](Yin_C_F0621_v1.md#border) | Identification of the actual output responses at nonreal levels. |
| dependency | [the simultaneous test](Yin_C_F0724_v1.md#system) | Noise columns of the stacked equations. |
| dependency | [the argument with independent differentials](Yin_C_F0715_v1.md#rank) | Evaluation rank by multiplication with equations of independent differential. |
| dependency | [ordinary test](Yin_C_F0631_v1.md#gaussian) | Availability of marked supports and Gaussian prefix conditions. |
| dependency | [the conditional sampling form](Yin_C_F0724_v1.md#table) | Conditional draws, real decomposition and discarded errors. |
| dependency | [rank and selfadjoint limits](Yin_C_F0477_v1.md#arrays) | Normalized asymptotic nullities and the semicircle limit for the selfadjoint letter. |
| support | [Full Fock space model in Miyagawa, Section 2.1, pp. 3–5](../audits/literature/Miy22/Yin_U001.md#mathematical-setting) | Attribution for the standard creation and annihilation realization of free variance-one semicirculars, verified locally in the argument. The checked journal source states the vacuum law on p. 5 and refers to its references 15 and 18, whose proofs were not inspected here. |
| dependency | [multiplicativity and elimination by shears](Yin_C_F0394_v1.md#proof) | Free determinant of the triangular output away from the real line. |
| review | [Independent review](../audits/reviews/Yin_R_F0744_v1.md#finding) | Independent review of the logarithmic degree obstruction on the actual inverse and its separate spectral limit. |
