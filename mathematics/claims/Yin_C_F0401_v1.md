---
author: Yin
---

# All but the smallest singular value and the spread of approximate kernels at a random planar level

<a id="statement"></a>
## Complex linear forms with arbitrary supports

Use the [complex Wigner sum and array hypotheses](Yin_C_F0398_v1.md#statement), with the following relaxation to convergence in probability.
Write
\[
     X=\sum_j c_j W_j^{(n)},\qquad \sum_j |c_j|^2=1,\qquad D_i=X_{ii}.
\]
Assume (L-off) in each active color and
\[
                     n^{-1}\sum_i\log(1+|D_i|)\longrightarrow0
                                  \quad\text{in probability}.           \tag{1}
\]
No regularity or separation of the supports is imposed.
Let \(z\) be independent and uniform on a disk \(\{|z|<R\}\) for any fixed \(R>0\).
Write \(M=X-zI\), \(s_i=s_i(M)\) in increasing order, and \(h=\lceil20\log n\rceil\) for large \(n\).

Then
\[
                  n^{-1}\sum_{2\le i\le h}\log^-s_i
                                \longrightarrow0
                         \qquad\text{in probability}.                   \tag{2}
\]
This also holds after averaging over \(z\) first, still in probability over the arrays.

For every \(a,b,\rho>0\), with probability tending to one there is no vector \(y\) satisfying
\[
         \|y\|=1,\qquad \|My\|\le e^{-a n},\qquad
                       \#\{i: |y_i|\le e^{-b n}\}\ge \rho n .           \tag{3}
\]
The same conclusion holds with the ordinary transpose \(M^{\mathsf T}\).

<a id="paired"></a>
## Incompatible approximate kernels

Suppose \(P=P_n\) is a deterministic diagonal unitary such that for \(X^\circ\) the matrix with the diagonal removed,
\[
       n^{-1}\mathbb E\|(X^\circ)^{\mathsf T}P+P X^\circ\|_{\rm HS}^2
                                                  \longrightarrow0.    \tag{4}
\]
For any \(a>0\), deterministic \(r_n=o(n)\) and deterministic \(\delta_n\ge0\) tending to zero, with probability tending to one there are no vectors \(y,w\) satisfying
\[
     \|y\|=1,\qquad \|My\|+\|M^{\mathsf T}w\|\le e^{-a n},\qquad
          \#\{i:|w_i-(P y)_i|>e^{-a n}+\delta_n |y_i|\}\le r_n .        \tag{5}
\]
No upper bound on \(w\) is required on those exceptional sites.
For (3) and (5) the probability includes the planar level.
At \(z=0\) the obstruction used against (5) would disappear.

<a id="proof"></a>
## Integrating the principal deletion test with short lists

By the subsequence criterion, for all these probability limits we may assume (1) almost surely.
Indeed along any subsequence there is a further subsequence with this property, and we may apply any pathwise statement about the inputs along it.
Bounds in the [principal deletion and compression proof](Yin_C_F0398_v1.md#compression) apply on such a sequence.
If needed one may fill omitted sizes with independent centered signs above the diagonal and zero diagonal.
Denote normalized area by \(m_R\).
Put \(L_Y=\sum_i\log^-s_i(Y)\).
Recall from [the integral bound](Yin_C_F0398_v1.md#integral) that on almost every sample path
\[
  \sup_{n\ {\rm large}}\|L_M/n\|_{L^2(m_R)}<\infty,\qquad
  \lim_{\theta\downarrow0}\limsup_n\,
       \sup_{\dim V\le6\theta n}\int L_{M_V}/n\,dm_R=0,                 \tag{6}
\]
where \(M_V\) is the compression to \(V\) and the space is fixed in \(z\).
A choice from the data is allowed.
These estimates follow by factoring the characteristic polynomial of each compression and using upper log tails of the full input.
In particular for arbitrarily large \(B\) we may discard a set of arbitrarily small joint probability where \(L_M>Bn\).

Fix small \(\theta>0\), using the good rows, visibility alternatives and common compression \(U\) in the [scalar proof](Yin_C_F0398_v1.md#deletion) with this fraction.
For \(k_Y(t)=\#\{s_i(Y)\le e^{-t}\}\), at a deterministic \(t\) sufficiently large compared to \(\log n\), consider
\[
                  k_M(t)\ge j,\qquad 4 k_{M_U}(\alpha t)< j,\qquad
                                  2\le j\le h.                          \tag{7}
\]
The constant \(\alpha>0\) can be taken independent of \(\theta\).
On the common input events, (7) forces the coordinate conclusion of the visibility alternative on every left and right low subspace of dimension at least \(j/2\).
Use lists of length \(d=\lfloor j/2\rfloor\).
The left restriction imposes at most \(d-1\) coordinates and the right at most \(d\), so these subspaces still meet the required dimension.
At each step at least \(\theta n/3\) good sites are available for large \(n\).
The [two projection tests](Yin_C_F0398_v1.md#deletion), the diagonal count and (11) there, have joint conditional probability tending to zero by the [row estimate (7)](Yin_C_F0398_v1.md#proof) when sites are restored in reverse order.
Here the diagonal count is visible before that restoration and the small-ball radius relative to the tested projection length is \(4e^{-3t/10}\).
Thus (7) on the common events implies a measurable excess of successful lists with probability at most \(p_n^d\), \(p_n\to0\), uniformly for all \(t\ge c n/(\log n)^2\) with any fixed \(c>0\), and all fixed levels in the disk.
This uses the expected count divided by \((\theta n/3)^d\).
The common input events are discarded only once.

For any fixed \(\epsilon>0\), on \(L_M\le Bn\) put \(x_j=\log^-s_j(M)\), so \(x_j\le Bn/j\).
If \(x_j>\epsilon n/j^2\), choose the largest dyadic \(t\le x_j\).
There are only \(O_{B,\epsilon}(1+\log j)\) possible choices.
Consequently the probability of any excess-of-lists event over these choices and \(2\le j\le h\) is at most
\[
            C_{B,\epsilon}\sum_{j=2}^h(1+\log j)p_n^{\lfloor j/2\rfloor}
                                                        \longrightarrow0.
\]
Outside these events each such \(x_j\) is bounded by \(2/\alpha\) times the \(\lceil j/4\rceil\)-th largest negative singular log of \(M_U\), since the second inequality in (7) must fail.
The other \(x_j\)'s sum to \(O(\epsilon n)\).
Thus the sum in (2) is bounded by \(O(\epsilon)+(8/\alpha)L_{M_U}/n\).
By (6) and Markov in the level, taking \(\theta\downarrow0\) through a countable sequence makes the last term arbitrarily small in probability in the iterated limit.
For clarity the relevant conditional probabilities are bounded by one, so one can first take their limsup on paths and then use the reverse Fatou inequality and bounded convergence.
The same reasoning discards \(L_M>Bn\) as \(B\to\infty\).
Letting \(\epsilon\downarrow0\) proves (2).
For any fixed positive tolerance the conditional probability of exceeding it tends to zero in probability by Markov.
The integral of (2) over that event is at most the square root of that conditional probability times the tight \(L^2\) bound (6).
This proves the averaged assertion.

<a id="linear"></a>
## Testing a low-dimensional space on independent rows

We give a uniform test to be used twice.
Fix a small \(\lambda>0\).
Let \(A,B\) be disjoint sets of sites with \(|A|\ge\lambda n\).
Freeze all the entries except edges between \(A\) and \(B\), including \(z\) among the frozen data.
Consider a complex subspace \(V\subset\mathbb C^n\) of dimension at most \(\omega n\), determined by the frozen data.
There is an \(\omega>0\) depending only on \(\lambda\) such that for each fixed \(\nu>0\) we have the following test, for \(s>0\) allowed to vary deterministically with \(n\).
With conditional failure probability at most \(e^{-10n}\) for all sufficiently large \(n\), every \(u\in V\) with at least \(\nu n\) coordinates of modulus at least \(s\) on \(B\) has
\[
                    |(Mu)_i|>\delta s
               \quad\text{on at least }\lambda n/2\text{ sites of }A,    \tag{8}
\]
for a sufficiently small fixed \(\delta>0\).
The assertion holds also for the transpose.
The rows on \(A\) use independent sets of unfrozen edges, with just one of the reflected entries in each row test.

Here are the details ensuring that the dimension fraction is independent of \(\nu\).
Use the small test \(\max(|\Re(Mu)_i|,|\Im(Mu)_i|)\le2\delta s\).
On all but \(o(n)\) rows its probability for fixed \(u\) is at most \(1/(4L)\), with \(L\) any fixed large integer, by [linear concentration (6)](Yin_C_F0398_v1.md#proof), also allowing the input threshold \(s/2\).
Ignore those exceptional rows.
The same row estimate for the transpose follows from the adjoint by conjugation.
If (8) fails, for large \(n\) a vector from a fixed countable dense set of \(V\) in basis coordinates meets the relaxed input test and at least \(\lambda n/3\) of the small tests on the good rows.
Choose the first witness and take \(L\) independent copies of each good row's random data.
With conditional probability at least \(1/2\) its total number of successes on the copies is at most \(n\), by Markov.

Permute the \(L+1\) trials independently in each row.
For any fixed success pattern of total size at most \(2n\), the number of successes among the first trials is a sum of independent indicators of mean in total at most \(2n/(L+1)\).
The probability of at least \(\lambda n/3\) is bounded by
\((6e/(\lambda(L+1)))^{\lambda n/3}\)
by the exponential indicator bound.
There are at most
\[
               \sum_{d\le2\omega n}\binom{4(L+1)n}{d}
\]
patterns by the [real hyperplane count](Yin_C_F0398_v1.md#spread) on the coordinates of the vector in the space.
The same contraction deals with equalities since all the tested maps are linear on \(V\).
It suffices to count output patterns.
The input restriction was used to estimate the expected count on the copies for the chosen witness.
First take \(L\) so large the indicator bound is below \(e^{-13n}\), then \(\omega\) so small the pattern cost is below \(e^n\) for large \(n\), and finally \(\delta\) small in terms of \(\nu,L\).
This proves (8) and admits unions over up to \(e^{8n}\) fixed choices of the sets and spaces, each with its own conditioning.

<a id="gaps"></a>
## Principal submatrices and small coordinates

For every fixed \(\omega,\zeta>0\), with probability tending to one **every** principal submatrix of \(M\) has fewer than \(\omega n\) singular values at most \(e^{-\zeta n}\).
It suffices to take \(0<\omega<1\).
To verify the assertion use the same [principal test](Yin_C_F0398_v1.md#deletion) without the compression step.
If there are at least \(\omega n\) such values, select \(d=\lfloor\omega n/4\rfloor\) sites as in that test.
After the prescribed vanishing restrictions the two low spaces have dimension at least \(\omega n/2\).
For each space the sum of projection diagonals is its dimension and each is at most one.
Thus at least \(\omega n/4\) sites have diagonal at least \(\omega/4\).
On the left this supplies at least \(\omega n/5\) good choices of the next site, with a coordinate at least \(\sqrt\omega/2\) on a unit vector.
On the right, restriction through that site and projection to the remaining principal singular space at cutoff \(e^{-\zeta n/2}\) leave at least \(\omega n/4\) projection diagonals at least \(\omega/16\), since each tested unit vector moves by at most \(e^{-\zeta n/2}\).
The product of the current row with this projection therefore has norm at most \(4e^{-\zeta n/2}/\sqrt\omega\) by the restricted left residual, while the conditional probability of the two tests tends to zero uniformly by the row estimate.
Reverse restoration and the list count give probability bounded by \(o(1)^d\) per principal set.
This absorbs all \(2^n\) choices.

To prove (3) suppose \(0<\rho<1\), choose the parameter \(\omega\) of (8) for \(\lambda=\rho/2\), and take \(v>0\) so small that \(10v<\min(a,b)\).
By the [scalar visibility alternative](Yin_C_F0398_v1.md#compression) applied to the line through \(y\) at \(t=5vn\), either there are \(\lfloor\theta n\rfloor\) coordinates of modulus at least \(e^{-vn/2}\), or the common compression has a singular value at most \(e^{-5\alpha vn}\).
This latter event has arbitrarily small limiting upper probability as \(\theta\downarrow0\) by (6).
This reasoning is uniform over all qualifying \(y\).

In the first case let \(A\) have size \(\lceil\rho n/2\rceil\) among the small coordinates, and \(B=A^c\).
The off-diagonal norm of \(X\) is at most \(n^3\) with probability tending to one by the second moment of its Frobenius norm.
Thus
\[
                        \|M_{B,B} y_B\|\le e^{-9vn}
\]
for large \(n\).
Project \(y_B\) to the right singular space of this principal matrix up to \(e^{-4vn}\).
The error has norm at most \(e^{-5vn}\), and this space has dimension at most \(\omega n\) simultaneously for all choices of \(A\) on the event just proved.
Use the space extended by zero on \(A\) for (8), using the zero space if the dimension test fails.
It is determined without the cross entries.
The projected vector retains at least \(\theta n/2\) coordinates on \(B\) above \(s=e^{-vn}\).
But its image on \(A\) has norm \(o(s)\) by the residual and the norm bound \(\|M\|\le e^{o(n)}\) on our paths, since (1) bounds the largest diagonal logarithm by \(o(n)\).
Here the off-diagonal polynomial bound holds eventually by summability.
This contradicts (8), applied simultaneously to all sets for each fixed \(\theta\).
Letting \(\theta\downarrow0\) proves (3).
For the transpose use the same argument with conjugation of the adjoint.
The common compressed adjoint has the same singular values, so (6) is unchanged.

<a id="skew"></a>
## Eliminating a common diagonal phase

Fix (4) and write \(E=(X^\circ)^{\mathsf T}P+P X^\circ\).
Erase a deterministic set \(J_0\) of \(o(n)\) columns so that the sum of the entry variances in each remaining column of \(E\) is \(o(1)\) uniformly.
This follows by applying a square-root threshold to (4).
For arbitrarily small fixed \(\gamma,\epsilon>0\), with probability tending to one, for every \(u\in\mathbb C^n\) vanishing on \(J_0\)
\[
                |(Eu)_i|\le\epsilon\|u\|/\sqrt n
                                     \quad\text{outside }\gamma n
                                     \text{ coordinates}.               \tag{9}
\]
Indeed the independent entries within either strict triangle are centered, with the sum of their variances \(o(n)\).
In the [clipped triangle argument](Yin_C_F0398_v1.md#spread) the symmetrization and contraction error for either triangle \(T_0\) at level \(\epsilon/\sqrt n\) is at most \(C(\mathbb E\|T_0\|_{\rm HS}^2/n)^{1/2}/\epsilon=o(1)\).
For any unit input vanishing on \(J_0\), the mean sum of squared output coordinates is bounded by the maximum remaining column variance sum, since the entries in each row of the triangle are independent and centered.
Thus the supremum of the expected clipped averages is \(o(1)\) by Cauchy--Schwarz.
Bounded differences over the independent rows, with fixed tolerance, and a union over the two triangles and the real and imaginary parts prove (9).

We may first restrict to \(|z|\ge z_0>0\), sending \(z_0\downarrow0\) at the end.
Take \(\omega\) from (8) for \(\lambda=1/4\) and choose \(\theta>0\) sufficiently small compared to \(\omega\).
If (5) holds, apply the [common exceptional-set estimate (8)](Yin_C_F0398_v1.md#spread) to \(X\), using its set \(S\) of at most \(2m\) sites, \(m=\lfloor\theta n\rfloor\).
Adjoin the \(m\) largest coordinates of \(y\) outside \(S\), obtaining \(F_0\), and put \(s_0=\|y_{F_0^c}\|\).
By (3) with \(b=a/4,\rho=1/2\), with probability tending to one we have \(s_0\ge e^{-a n/4}\).
If \(u_m\) is the smallest of the added magnitudes, that exceptional-set estimate with the added sites as its test set gives
\[
                  m u_m^2\le C_R(s_0^2+e^{-2an})
\]
by \(Xy=zy+My\).
Adjoin to \(F_0\) the columns \(J_0\) and all exceptional sites in (5), making \(F\), and write \(I=F^c,\ s=\|y_I\|\).
We have \(|F|\le4\theta n\) for large \(n\), \(s\ge s_0/2\) because only \(o(n)\) sites were added, and
\[
                   \|y_I/s\|=1,\qquad
                   \max_{i\in I}|y_i|/s\le C_\theta/\sqrt n .           \tag{10}
\]

Restrict both residual equations to \(I\) and write \(w_I=P_I y_I+v+O_{\ell^2}(\sqrt n e^{-a n})\), where \(\|v\|\le\delta_n s\) by splitting each coordinate at the relative allowance.
Since \(\|M\|\le e^{o(n)}\) eventually on our paths, we obtain
\[
  2zP_I y_I =
       E_{I,I}y_I+2P_I\operatorname{diag}(D_i)_{i\in I} y_I
        +P_I M_{I,F}y_F+(M^{\mathsf T})_{I,F} w_F
        +(M^{\mathsf T})_{I,I}v+O_{\ell^2}(e^{-a n/2}).
                                                                         \tag{11}
\]
This uses the ordinary transpose so the two spectral terms have the same sign.
For any small fixed \(\xi>0\), after excluding \(J\subset I,\ |J|\le\theta n\), the first two terms together with \((M^{\mathsf T})_{I,I}v\) have norm at most \(\xi s\), with probability tending to one.
Use (9) for \(y\) restricted to \(I\) and extended by zero, and (1) to remove the sites with \(|D_i|>\xi/8\).
For the additional term extend \(v\) by zero and apply the [clipped triangle bound](Yin_C_F0398_v1.md#spread) to the transpose, allowing \(\theta n/3\) exceptions and allocating the same number to each preceding exclusion.
The off-diagonal part on surviving rows has norm at most \(C_\theta\|v\|\), and the diagonal on \(I\) costs at most \((1+R)\|v\|\) by the choice of \(S\).
These together are \(o(s)\).
The last error divided by \(s\) tends to zero.

It follows that for every sufficiently small fixed \(\tau>0\), choosing \(\xi\) accordingly, \(y/s\) lies within \(\tau\) in Euclidean norm of a vector \(u\) in the space spanned by the coordinate axes on \(F\cup J\) and the columns of
\[
                       M_{I,F},\qquad P_I^{-1}(M^{\mathsf T})_{I,F},
\]
extended by zero on \(F\).
The dimension is at most \(3|F|+|J|\le13\theta n\le\omega n\).
By (10) at least \(c_\theta n\) coordinates in \(I\) have modulus at least \(1/(2\sqrt n)\) in \(y/s\).
For sufficiently small \(\tau\) at least \(c_\theta n/2\) of these are at least \(1/(4\sqrt n)\) in \(u\).
We may decrease \(c_\theta\) so it is below \(1/4\).
Take \(A\subset I\) of size \(\lceil n/4\rceil\) with at least \(c_\theta n/4\) such coordinates still in \(B=I\setminus A\).
For each fixed \(F,J,A\) this space is determined without the edges between \(A\) and \(B\).
The test (8) therefore applies at threshold \(1/(4\sqrt n)\), simultaneously for these choices by the union bound, since there are at most \(8^n\) choices.

Yet \(M(y/s)\) has norm at most \(2e^{-3an/4}\).
By the clipped triangle estimate for \(X^\circ\), for every vector of norm at most \(\tau\) its image under \(M\) on \(I\) has coordinate modulus at most \(C_R'\tau/\sqrt n\) outside \(n/16\) sites.
Indeed the off-diagonal bound allows any fixed tolerance, and on \(I\) the diagonal has modulus at most \(1+R\) by the choice of \(S\), so a squared norm count suffices.
Choosing \(\tau\) small after the constant in (8) contradicts that test for \(u\).
The constants in (8) only require the fixed fraction \(c_\theta/4\), independent of this last choice.
This proves the assertion about (5).

## Current assessment

[Selected decision](#decision-pairs-reviewed)

## Assessment history

### Decision pairs-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:16 |
| status | open |
| reason | The candidate counts short lists at index-dependent cutoffs and tests vectors constrained by principal submatrices or by a deterministic phase relation. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Random level](#statement) | Indices from two to logarithmic size, integrated version and coordinate exclusions. |
| support | [Paired states](#paired) | Exclusion under an averaged deterministic diagonal phase relation. |
| argument | [Short lists](#proof) | Full argument including truncation of the planar loss and the conditional average. |
| support | [Independent rows](#linear) | Uniform test after freezing the complement of a rectangle. |
| support | [Small coordinates](#gaps) | Uniform low-dimensional spaces of principal matrices and their use in (3). |
| support | [Phase test](#skew) | Deterministic column erasure, simultaneous row bounds and the two residual equations. |
| dependency | [Scalar model](Yin_C_F0398_v1.md#statement) | Independent arrays, combined diagonal and comparison of the probability modes. |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Equations (6) and (7) for projected and unprojected rows. |
| dependency | [Exceptional set](Yin_C_F0398_v1.md#spread) | Hyperplane counts, triangle contraction, common erasure and retained mass. |
| dependency | [Compression](Yin_C_F0398_v1.md#compression) | Visibility at fixed levels, both sides and the common physical space. |
| dependency | [Principal deletion](Yin_C_F0398_v1.md#deletion) | Honest reflected row restoration and the list count. |
| dependency | [Integral bounds](Yin_C_F0398_v1.md#integral) | Negative logarithms on small compressions and the full planar squared integral. |

### Decision pairs-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:23 |
| status | proved |
| reason | Short deletion lists suffice after averaging over the level. A separate independent-rectangle estimate excludes gaps and paired approximate kernels even with the stated relative error. Independent review verifies all three assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Random level](#statement) | Indices from two to logarithmic size, integrated version and coordinate exclusions. |
| support | [Paired states](#paired) | Exclusion under an averaged deterministic diagonal phase relation. |
| argument | [Short lists](#proof) | Full argument including truncation of the planar loss and the conditional average. |
| support | [Independent rows](#linear) | Uniform test after freezing the complement of a rectangle. |
| support | [Small coordinates](#gaps) | Uniform low-dimensional spaces of principal matrices and their use in (3). |
| support | [Phase test](#skew) | Deterministic column erasure, simultaneous row bounds and the two residual equations. |
| dependency | [Scalar model](Yin_C_F0398_v1.md#statement) | Independent arrays, combined diagonal and comparison of the probability modes. |
| dependency | [Row concentration](Yin_C_F0398_v1.md#proof) | Equations (6) and (7) for projected and unprojected rows. |
| dependency | [Exceptional set](Yin_C_F0398_v1.md#spread) | Hyperplane counts, triangle contraction, common erasure and retained mass. |
| dependency | [Compression](Yin_C_F0398_v1.md#compression) | Visibility at fixed levels, both sides and the common physical space. |
| dependency | [Principal deletion](Yin_C_F0398_v1.md#deletion) | Honest reflected row restoration and the list count. |
| dependency | [Integral bounds](Yin_C_F0398_v1.md#integral) | Negative logarithms on small compressions and the full planar squared integral. |
| review | [Independent review](../audits/reviews/Yin_R_F0405_v1.md#finding) | Full proof of the short-list, small-coordinate and paired-kernel statements, including the relative error version of (5). |
