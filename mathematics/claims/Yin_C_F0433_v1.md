---
author: Yin
---

# Almost-sure disappearance of the second singular logarithm on the plane

<a id="statement"></a>
## A fixed singular index under averaged Lindeberg

Let \(W_1,\ldots,W_g\) be [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc).
Use any coupling across sizes and put
\[
        X=\sum_j c_j W_j,\qquad \sum_j|c_j|^2=1,\qquad
              D_i=X_{ii},\qquad M(z)=X-zI .
\]
The coefficients are fixed and complex.
Discard any inactive colors.
Assume in this coupling that almost surely
\[
                  n^{-1}\sum_i\min(\log^+|D_i|,\log n)\to0.             \tag{1}
\]
In particular bounded average raw diagonal second moments suffice, and (1) also allows arbitrarily large values on \(o(n/\log n)\) sites with the other diagonal moduli bounded by one.
Use increasing singular values, \(\log^-0=\infty,\ \log^+0=0\), and planar area on disks.

Then on one event of probability one
\[
          \left\|\frac1n\log^-s_2(X-zI)\right\|_{L^p(D_R)}
                           \longrightarrow0
                           \qquad(0<R<\infty,\ 1\le p<\infty).          \tag{2}
\]
Here \(D_R\) is centered at zero.
This controls the sum over any fixed finite number of indices starting at two.
It gives no estimate for index one or for the total over a growing list of indices.
The conclusion for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) concerns one affine form without assumptions on the entry directions or a rate of (L-off).

<a id="compression"></a>
## Uniform estimates for small physical compressions

Write
\[
 X^\circ=X-\operatorname{diag}(D_i),\qquad
 d_n=n^{-1}\sum_i\log^+|D_i|,\qquad
 e_n=n^{-1}\sum_i\min(\log^+|D_i|,\log n).
\]
Almost surely the fraction of sites with \(|D_i|>1\) tends to zero by (D-trunc) and concentration of independent indicators.
For the second moment example, the expectation of the sum of the raw diagonal squares is \(O(n)\), so the expected fraction with \(|D_i|>1\) is \(O(1/n)\).
The probability their count exceeds \(\sqrt n\) is summable by independence and the binomial exponential bound with bounded total mean, proving (1) there.
By the [pathwise half-power bound](Yin_C_F0393_v1.md#paths) on the zero-diagonal inputs and the singular value inequality for sums, almost surely eventually, with some finite \(K\),
\[
                \|X^\circ\|\le n^2,\qquad
              n^{-1}\sum_i s_i(X^\circ)^{1/2}\le K .                   \tag{3}
\]
The norm bound follows also by summability from the squared Hilbert–Schmidt expectation \(n-1\).

Fix \(K\) and a disk \(D\) with normalized area measure \(m_D\).
For every subspace \(L\) fixed in \(z\) containing the axes with \(|D_i|>1\), let \(X_L\) denote its orthogonal compression and \(M_L=X_L-zI_L\).
Here \(L\) may depend on the matrix.
Whenever (3) holds and \(\dim L\le u n\), \(0<u\le1\), one has
\[
        \int_D \frac1n\sum_i\log^-s_i(M_L)\,dm_D
                     \le 5 e_n+\psi_{D,K}(u)+o(1),                     \tag{4}
\]
where \(\psi_{D,K}(u)\downarrow0\) as \(u\downarrow0\) and the error is uniform.
For dimension zero use the empty sum.

This is the [truncated-log compression argument](Yin_C_F0398_v2.md#compression).
Indeed write \(X_L\) as the diagonal of all entries above modulus one padded by zeros, plus \(E\) of norm at most \(n^2+1\).
The sum of singular half-powers of \(E-zI_L\) divided by \(n\) is bounded in terms of \(D,K\), by compression and the bound on the remaining diagonal.
The [positive-log perturbation inequality (7)](Yin_C_F0398_v2.md#proof) therefore bounds the sum of positive singular logs of \(M_L\) by
\[
                    n d_n+n\,\psi^+_{D,K}(u),
                    \qquad \psi^+_{D,K}(u)\to0 .
\]
One can bound the sum of \(\log(1+s_i(E-zI_L))\) by first fixing a large clip, above which the log is arbitrarily small compared with the half-power, and then using the dimension fraction below the clip.
The eigenvalues can be matched to the padded diagonal within \(4n^3\) by following the homotopy adding \(t E\) in the union of diagonal disks of radius \(n^2+1\).
The entries above \(n^5\) contribute at least \(n d_n-5n e_n-O_D(1/n)\) to the **positive** eigenvalue logs after the shift.
Each negative eigenvalue log has bounded disk integral uniformly in its center.
Subtracting the log absolute determinant proves (4).
These arguments also apply to the full matrix.

<a id="disk"></a>
## From a fixed index to adjacent exterior products

Define for fixed \(j\ge0,\ n>j\)
\[
             f_j(z)=n^{-1}\log\|\textstyle\bigwedge^{n-j} M(z)\|-d_n .
\]
These are subharmonic, since the operator norm is attained in scalar matrix coefficients and those of the exterior power are holomorphic.
On each bounded disk they have a common upper bound for fixed \(K\) by the positive-log estimate.
For each fixed \(j\), along paths satisfying (1), (3) and the vanishing fraction of large diagonal sites, the \(f_j\)'s are bounded in every finite disk \(L^p\) norm.
For \(f_0\) this follows from the full-size positive eigenvalue lower bound above and the uniform disk \(L^p\) bound on the negative log of each shifted eigenvalue.
For larger \(j\) use
\[
                  f_j-f_{j-1}= -n^{-1}\log s_j(M)                       \tag{5}
\]
off the finite spectrum, and note that each fixed bottom singular value is bounded uniformly on compact disks eventually.
Indeed, outside the large diagonal sites the diagonal is bounded, and (3) bounds the number of singular values of \(X^\circ\) above a sufficiently large constant by \(n/4\).

The \(f_j\)'s are relatively compact locally in \(L^1\) for each fixed \(j\).
For completeness use a smooth nonnegative radial averaging kernel of radius \(r\).
The averaged function dominates the original by submean.
Its \(L^1\) difference on a compact disk is therefore bounded by integrating the difference against a smooth nonnegative compactly supported function equal to one on that disk.
Moving the averaging onto the test function gives \(O(r)\) by the local \(L^1\) bound, uniformly along the sequence.
For fixed \(r\) the averaged functions are uniformly bounded and equicontinuous there by the same bound.
This proves the compactness by finite approximation.

If (2) fails on such a path, one can first pass to a subsequence with the \(L^1\) norm on some integer disk bounded away from zero, by the higher norm bounds and (5).
Extract local \(L^1\) limits \(F_j\) for all fixed \(j\).
They are nondecreasing in \(j\) almost everywhere by (5), bounded above on each disk by a common constant, and have nonincreasing increments by singular ordering.
On a set of positive area the second increment is positive.
At some common Lebesgue point of all the \(F_j\)'s there is consequently a finite \(j\ge2\) with
\[
               F_j-F_{j-1}> F_{j+1}-F_j\ge0 .
\]
Indeed the increments at almost every such point have finite sum.
Fix positive rational \(a>b>0\) strictly between the two increment values at that point, and put
\[
             \alpha=(a-b)/1000,\quad \xi=10^{-6}\alpha,\quad
                         \rho=\xi/100,\quad \epsilon=10^{-7}\rho .
\]
There is a rational \(v\) arbitrarily close to \(F_j\) at the point and a fixed disk \(D\) of rational radius and rational real and imaginary center coordinates such that along the extracted sequence eventually
\[
 \begin{split}
     &f_{j-1}\le v-a,\qquad f_j\le v+\epsilon,\qquad f_{j+1}\le v+b
                                                    \quad\text{on }D,\\
     &m_D\{f_j<v-\epsilon\}\le 10^{-15}.                                \tag{6}
 \end{split}
\]
In fact take \(v\) within \(\epsilon/4\) and also sufficiently close for both strict margins.
On a sufficiently small disk around the Lebesgue point the mean deviations of the limits from their values there are arbitrarily small.
Take \(D\) inside its concentric half with radius at least a quarter of the original radius.
Local \(L^1\) convergence and the submean inequality on disks of half the original radius at each point of \(D\) give all three upper bounds.
The last bound follows by Markov on \(D\) using its comparable area.

We show that for each fixed set of these countably many specifications and integer \(K\), (6) together with (3) and \(e_n\le e_*\) has summable probabilities, for some \(e_*>0\) depending on the specifications.
This will contradict the pathwise reduction outside one null set.

<a id="inputs"></a>
## Preserving independent ordinary edges

Write \(D_u'\) for the concentric disk of radius \(u\) times that of \(D\).
Choose a sufficiently small \(0<\eta<10^{-3}\) and then \(e_*>0\) such that under (3), \(e_n\le e_*\), every subspace as in (4) of dimension at most \(6\eta n\) satisfies for all large \(n\)
\[
         \int_D n^{-1}\sum_i\log^-s_i(M_L)\,dm_D<10^{-6}\rho,\qquad
         \int_{D_{1/4}'} n^{-1}\sum_i\log^-s_i(M_L)\,dm_{D_{1/4}'}
                                                    <\alpha/100.        \tag{7}
\]
Use the [simultaneous changes theorem](Yin_C_F0430_v1.md#statement) with \(B=4,\ \delta=\chi=1/10,\ \zeta=1/200\), this \(\eta\), and precision \(\alpha\).
Use its \(\lambda\) and a permitted site loss \(\varepsilon<\min(\eta,\lambda)\), decreasing that loss if necessary.
Take the [two-column normalization](Yin_C_F0432_v1.md#statement) at \(\kappa=\varepsilon/20\), radius covering \(D\), with residual exponent \(a/2\) and parameter \(\rho\) above.
Choose the reserved fraction \(\sigma\) and the subsequent fraction \(\theta\) so small that \(\sigma+2\theta<\kappa\).
It provides a common reserved set \(A\), exceptional set \(T\) and uniform estimates.
Require their high-probability conclusions, including the conditional implications of the normalization for both orientations, throughout the event under consideration.
The failed conclusions cost exponentially small probability.
Tests (1) of that normalization will be checked only where the columns are used.

Reveal the diagonals and all entries on edges touching \(A\), so \(T\) is known.
Use the remaining sites \(V_0=[n]\setminus(A\cup T)\).
In one active color use the following [candidate representation](../ledger/Yin_L_F0080_v3.md#fibers) on its still unexposed upper entries between sites in \(V_0\).
It will give the graph with the required weights independently of the mark choices.
For a normalized entry \(Y\) with independent copy \(Y'\), let \(p=\mathbb P\{|Y-Y'|\ge1/n\}\).
By (L-off), \(np\to\infty\) uniformly outside a deterministic \(o(n^2)\) set of positions.
Indeed, at a cutoff \(u_n\downarrow0\) chosen sufficiently slowly, each of the other entries has tail second moment \(o(1/n)\) above \(u_n\), uniformly by averaging.
For their differences the second moment on \(1/n\le|Y-Y'|\le 2u_n\) is \((2+o(1))/n\) by independence, centering and the elementary two-term tail bound.
Dividing by \(4u_n^2\) proves the assertion.

Use as the second candidate law \(\mu^1\) the distribution of \(Y\) conditional on the difference event of probability \(p\).
It charges any disk of radius \(1/(3n)\) by at most one half.
Indeed the two copies have equal conditional laws and cannot both be in that disk.
Also \(\mu^1\le\mu/p\), where \(\mu\) is the original law.
Choose common \(b_n\to\infty,\ b_n\le\log n\) so that \(p_n=b_n/n\le p\) at all retained positions.
Thus
\[
                         \mu=(1-p_n)\mu^0+p_n\mu^1
\]
for a probability law \(\mu^0\).
At each retained position sample two independent candidates \(Y^0,Y^1\) from the respective laws and use \(Y^1\) exactly when marked by an independent Bernoulli variable of mean \(p_n\).
Use independent data at different positions.
An edge is eligible if both candidates have modulus at most \(n^2\) and their separation is at least \(1/(3n)\).
This has probability at least \(0.49\) eventually by the disk bound and the second moment bounds \(1/(n(1-p_n)),1/(np)\) for the candidates.

Reveal both candidates, the marks at ineligible positions, and all other data except the eligible marks.
Except with probability exponentially small in \(n^2\), the graph of eligible edges satisfies the ordered cut bounds of the simultaneous changes theorem.
Indeed conditional on the reserved data each cut of sizes at least \(\lambda n\) loses just \(o(n^2)\) positions deterministically, including coinciding sites.
Its ordered count is then a sum of independent indicators with weights at most two, and the bounded variable inequality beats the \(4^n\) choices.
For the active color \(\beta\), weight the upper orientation by \(c_\beta(Y^1-Y^0)\) and the reverse by \(c_\beta\overline{(Y^1-Y^0)}\).
These have polynomial upper and reciprocal bounds.

If the probability in question were at least \(n^{-3}\) for infinitely many \(n\), then for each such sufficiently large \(n\) some frozen data as above would give a family \(\mathcal F\) of mark configurations of probability at least \(n^{-4}\).
Include the good graph, the conclusions for the reserved and exceptional sites, (3), the bound on \(e_n\) and (6) in success.
This follows by averaging after removing the stated exponentially small failures.
All requirements involving unexposed entries remain tests on the configurations.
The product law used to count their probability has independent eligible marks.

Use the simultaneous changes theorem with the constants \(c,C\) chosen sufficiently small and large respectively for the normalization bounds below and the weights above.
Fix its successful configuration, common pool and moves.
Each successful alternative in a move at \(i\) agrees with this configuration off row and column \(i\).
All have the same \(d_n\).

<a id="columns"></a>
## Holomorphic columns and good sites

Work at the chosen configuration.
Write \(r=n-j\).
Take \(z_*\in D'_{10^{-6}}\) with \(f_j(z_*)\ge v-\epsilon\), possible by (6).
There is an \(r\)-square submatrix \(H\) of \(M\) with
\[
                    |\det H(z_*)|\ge e^{n(v+d_n-2\epsilon)}
\]
since the exterior matrix has order \(\binom nj\le n^j\).
Use two distinct column positions outside this pivot to form a holomorphic \(n\)-by-two matrix \(P\).
Before scaling, in the columns of \(P\) use the two corresponding coordinate vectors times \(\det H\) on the nonpivot positions.
On the pivot positions use minus the adjugate of \(H\) applied to the respective outside column on the selected rows.
Scale by \(e^{-n(v+d_n)}\).
Thus the entries of \(P\) and \(MP\) are zero or signed scaled minors of orders \(r\) and \(r+1\) respectively, including at zeros of the pivot.
By (6), throughout \(D\),
\[
                  \|P\|\le e^{2\epsilon n},\qquad
                         \|MP\|\le e^{-n(a-\epsilon)}.                  \tag{8}
\]

Let \(\Omega\subset D\) be the set on which
\[
       e^{-n(v+d_n)}|\det H|\ge e^{-\rho n},\qquad
       s_{\min}(M_{T,T})\ge e^{-\rho n},\qquad f_j\ge v-\epsilon .
\]
Use the empty convention for \(T\), and omit the finite spectrum of \(X\).
Then \(m_D(\Omega)\ge0.999\).
Indeed for the scaled pivot the log modulus is bounded above by \(\epsilon n\) on \(D\), and its mean deficit from this upper bound is at most \(3\epsilon n\) on the disk centered at \(z_*\) with radius \(1-10^{-6}\) times that of \(D\), by submean.
Use Markov there, (7) on the span of the axes in \(T\), and (6).
On \(\Omega\) the two nonpivot coordinates give \(s_{\min}(P)\ge e^{-\rho n}\).
By (5) and (6) there,
\[
           s_j(M)\le e^{-n(a-\epsilon)},\qquad
                   s_{j+1}(M)\ge e^{-n(b+\epsilon)}.                    \tag{9}
\]

Apply the normalization to \(P\) to get rows \(t_i=(PC(z))_i\), with \(\|C(z)\|,\|C(z)^{-1}\|\le e^{4\rho n}\).
On \(V_0\) these rows have polynomial upper bounds.
Apply the one-column cases also to a unit bottom right and a unit bottom left singular vector of \(M\) for \(s_1\).
For each such vector, outside \(T\) at most \(\kappa n\) coordinates can have modulus below \(e^{-5\rho n}\).
Indeed the rescaled coordinates obey the lower bound of that normalization with a fixed constant except at that many sites.
All choices can be made measurably, for example by projecting coordinate vectors onto the corresponding singular subspaces and normalizing the first nonzero projection.

Take \(G_z\) inside \(V_0\) deleting the two sets of small coordinates and the sites where \(\|t_i\|\) is above the fixed upper bound of the normalization or below its lower constant.
For the latter deletion test on a single unit vector.
This leaves at least \((1-\varepsilon)n\) sites.
The directional bound required in (2) of the simultaneous changes theorem follows by testing the normalization with \((u_2,-u_1)^t\) for each unit \(u\).

<a id="row"></a>
## A principal submatrix common to the changes

Fix \(z\in\Omega,\ i\in G_z\), and let \(Y=M_{i^c,i^c}\) with \(i^c=[n]\setminus\{i\}\).
Then
\[
            \|\textstyle\bigwedge^r Y\|\ge e^{n(v+d_n-12\rho)}.         \tag{10}
\]
Indeed in \(\bigwedge^r M\) keep the leading rank-one term, of norm \(e^{n(f_j+d_n)}\).
The remainder has relative norm at most \(s_j(M)/s_{j+1}(M)\), exponentially small by (9).
On projecting off axis \(i\), the unit exterior vector of the top \(r\) right singular vectors loses a factor equal to the length of the projection of that axis onto the bottom \(j\) right subspace.
In fact the squared new norm is the determinant of the identity minus the rank-one Gram matrix of the removed components.
The factor is at least \(e^{-5\rho n}\) since the unit bottom vector used above is in that subspace.
The same lower bound holds on the left.
Compressing the rank-one term and subtracting the remainder gives (10).

The smallest of the top \(r\) singular values of \(Y\) is at least \(e^{-n(b+13\rho)}\), by (10) and the upper bound for \(\|\bigwedge^{r-1}M\|\) in (6).
Consider the off-diagonal row \(h\) at \(i\) in **any** of the successful alternatives in a move there.
It has norm at most \(n^2\) by (3).
Its restriction to the remaining \(j-1\) right singular directions of \(Y\) has norm at most \(e^{-n(a-12\rho)}\).
To see this, use as inputs the top \(r\) right singular vectors of \(Y\) and any unit vector orthogonal to them in \(\mathbb C^{i^c}\).
As outputs use the matching \(r\) left singular vectors and axis \(i\).
The absolute determinant of this compression is \(\|\bigwedge^r Y\|\) times the absolute value of \(h\) on the extra input.
It is bounded above by the alternative's exterior norm at order \(r+1\), at most \(e^{n(v+d_n-a)}\) by (6).

Put \(u_l=t_i\wedge t_l\) for all \(l\in[n]\), using the full rows of \(PC(z)\).
Then \(u_i=0\) and
\[
                        \|u\|\le e^{6\rho n},\qquad
                     \|Mu\|\le e^{-n(a-6\rho)}
\]
by (8), the change of basis and the fixed bound at \(i\).
Since \(Y u_{i^c}=(Mu)_{i^c}\), the projection of \(u_{i^c}\) onto the top \(r\) right singular directions of \(Y\) has norm at most \(e^{-n(a-b-19\rho)}\).
Using both bounds on the row \(h\) gives
\[
                            |h u_{i^c}|\le e^{-n(a-b)/2}.
\]
Subtract the rows of the two alternatives for each chosen move at \(i\) with distinguished neighbor \(l\).
After division by its weight \(d_{il}\), the signed differences give exactly
\[
                    |t_i\wedge(t_l-p_{il})|\le e^{-10\alpha n}
\]
with the convention (1) of the simultaneous changes theorem.
The reflected column has disappeared because the inputs used on the principal matrix have coordinate \(i\) zero.

<a id="contradiction"></a>
## Compression on one disk

Apply the simultaneous changes conclusion with normalized area on \(\Omega\).
Every pair of subsets of \(V_0\) of sizes at least \(\eta n\) has at least \(n^{2-\chi}\) ordered pairs with a fixed list each giving the required wedge bound \(e^{-\alpha n/4}\) on at least \(0.995\) of this area.
All coefficients have fixed polynomial bounds by the weights and the fixed length of a move.

Choose \(z_0\in D'_{1/16}\cap\Omega\), which exists by area.
The [two row sets criterion](Yin_C_F0431_v1.md#panels) applies by the bounds on \(G_{z_0}\).
Consequently the [holomorphic compression theorem](Yin_C_F0431_v1.md#statement) applies with the stated \(\xi,\alpha,\delta,\chi,\eta\), by (8) and the bounds on \(C(z)\).
It gives one subspace \(L\) containing the axes outside \(V_0\), of dimension at most
\[
                 n-|V_0|+3\eta n+O_\eta(n^{\delta+2\chi})\le6\eta n,
                  \qquad
         \sup_{D'_{1/4}}\|(1-\pi_L)P(z)\|\le e^{-\alpha n/10}.
\]
On \(L^\perp\) the norm of \(M(z)\) as a map to the full space is at most \(n^2+1+\sup_D|z|\), since \(L\) contains the large diagonal axes.
On \(D'_{1/4}\cap\Omega\) a projected column of \(P\) has norm at least \(e^{-\rho n}/2\), and by (8) its image under \(M_L\) has norm at most
\[
                e^{-n(a-\epsilon)}+(n^2+1+\sup_D|z|)e^{-\alpha n/10}.
\]
Thus \(s_{\min}(M_L)\le e^{-\alpha n/12}\) there.
This holds on more than \(0.9\) of the smaller disk and contradicts (7).

This proves the summability for each fixed specification.
The first Borel–Cantelli lemma and the countable disk reduction now give (2) on all integer disks in \(L^1\), hence for all the stated disks and powers by the pathwise bounds above.
No independence between sizes was used.

## Current assessment

[Selected decision](#decision-second-reviewed)

## Assessment history

### Decision second-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:53 |
| status | open |
| reason | The common principal matrix transfers successful row changes to two holomorphic columns on a disk. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The second singular logarithm](#statement) | Fixed-index planar conclusion under the combined truncated diagonal logarithm. |
| argument | [Compression estimates](#compression) | Positive and negative logarithms uniformly over small subspaces containing exceptional axes. |
| support | [Adjacent products](#disk) | Countable summability target by subharmonic compactness. |
| support | [Random inputs](#inputs) | Product marks on a dense graph with fixed weights and a polynomial probability of success. |
| support | [Holomorphic columns](#columns) | One pivot with simultaneous lower and upper tests on most of the disk. |
| support | [Principal matrix](#row) | Transfer the row tests by exterior products and inputs vanishing at a site. |
| support | [Fixed compression](#contradiction) | The analytic estimates contradict the uniform integral bound. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance scale and diagonal conventions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Formal research scope of this affine result. |
| dependency | [Pathwise half-power bound](Yin_C_F0393_v1.md#paths) | Bound on the normalized sum of singular half-powers. |
| dependency | [Truncated-log compression argument](Yin_C_F0398_v2.md#compression) | Uniform small-compression estimate with exceptional diagonal entries. |
| dependency | [Positive-log perturbation inequality (7)](Yin_C_F0398_v2.md#proof) | Perturbing positive singular logarithms. |
| dependency | [Simultaneous changes theorem](Yin_C_F0430_v1.md#statement) | A common pool and candidate tests on a parameter space. |
| dependency | [Two-column normalization](Yin_C_F0432_v1.md#statement) | Reserved set and simultaneous two-column normalization in either orientation. |
| dependency | [Candidate representation](../ledger/Yin_L_F0080_v3.md#fibers) | Origin of the conditional candidate construction proved here. |
| dependency | [Two row sets criterion](Yin_C_F0431_v1.md#panels) | Obtaining two sets of separated directions at one parameter. |
| dependency | [Holomorphic compression theorem](Yin_C_F0431_v1.md#statement) | Confinement of both columns to one subspace of small dimension. |

### Decision second-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:58 |
| status | proved |
| reason | A fixed adjacent gap yields row tests on a common disk. Projection of the holomorphic columns then contradicts the integral estimate for a small compression. Independent inspection verifies this chain including the conditioning. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The second singular logarithm](#statement) | Fixed-index planar conclusion under the combined truncated diagonal logarithm. |
| argument | [Compression estimates](#compression) | Positive and negative logarithms uniformly over small subspaces containing exceptional axes. |
| support | [Adjacent products](#disk) | Countable summability target by subharmonic compactness. |
| support | [Random inputs](#inputs) | Product marks on a dense graph with fixed weights and a polynomial probability of success. |
| support | [Holomorphic columns](#columns) | One pivot with simultaneous lower and upper tests on most of the disk. |
| support | [Principal matrix](#row) | Transfer the row tests by exterior products and inputs vanishing at a site. |
| support | [Fixed compression](#contradiction) | The analytic estimates contradict the uniform integral bound. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, variance scale and diagonal conventions. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Formal research scope of this affine result. |
| dependency | [Pathwise half-power bound](Yin_C_F0393_v1.md#paths) | Bound on the normalized sum of singular half-powers. |
| dependency | [Truncated-log compression argument](Yin_C_F0398_v2.md#compression) | Uniform small-compression estimate with exceptional diagonal entries. |
| dependency | [Positive-log perturbation inequality (7)](Yin_C_F0398_v2.md#proof) | Perturbing positive singular logarithms. |
| dependency | [Simultaneous changes theorem](Yin_C_F0430_v1.md#statement) | A common pool and candidate tests on a parameter space. |
| dependency | [Two-column normalization](Yin_C_F0432_v1.md#statement) | Reserved set and simultaneous two-column normalization in either orientation. |
| dependency | [Candidate representation](../ledger/Yin_L_F0080_v3.md#fibers) | Origin of the conditional candidate construction proved here. |
| dependency | [Two row sets criterion](Yin_C_F0431_v1.md#panels) | Obtaining two sets of separated directions at one parameter. |
| dependency | [Holomorphic compression theorem](Yin_C_F0431_v1.md#statement) | Confinement of both columns to one subspace of small dimension. |
| review | [Independent review](../audits/reviews/Yin_R_F0437_v1.md#finding) | All finite planar powers at the second singular index under the stated diagonal condition. |
