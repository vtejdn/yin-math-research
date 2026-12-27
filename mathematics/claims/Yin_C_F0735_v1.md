---
author: Yin
---

# Recovery on the full square with a growing number of levels

<a id="statement"></a>
## Observing all but a small set of sites

For the [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take [the real arrays and rates (1)](Yin_C_F0733_v1.md#statement).
Thus \(\ell=\log n,\ v=\log\ell,\ 0<s\le\ell,\ s^2/(\ell v)\to\infty\), \(\rho=\sqrt{v/\ell}\) and \(\varepsilon=e^{-s/10}\).
Take [the padded input and terminal spaces with weighted norms](Yin_C_F0734_v1.md#statement), including the numerical bounds, fixed real auxiliary size and real auxiliary matrices there.
Allow every such choice with \(p=\dim_{\mathbb C} V\le C\ell/s\).
Use \(G\) with independent circular complex Gaussian entries of variance \(1/n\), independent of the arrays, of width at most \(C\rho n\).
One can use any prefix by adding zero coefficients for unused columns.

Let \(P\) be any set of at most a fixed number of sites.
For \(y_i\in V\), \(\psi_i\in H\), consider the full equations
\[
  D y_i+\sum_{j=1}^g\sum_l X_{j,il}B_j y_l=\psi_i,\qquad
       \psi_i=f_i+\sum_a G_{ia} z_a,\qquad
                 f_i=0\text{ on }P^c .                               \tag{1}
\]
Here \(z_a\in H,\ f_i\in H\) are unrestricted.
Require
\[
          |y_i(I)|\le 1
     \quad\text{off }P\text{ and at most }n/\ell^3\text{ other sites}. \tag{2}
\]
The following conclusions hold simultaneously almost surely eventually, with every coupling over the sizes.

First, there is a set \(F\) of size at most \(4n/\ell^2\), containing \(P\), with
\[
          \|y_i\|_V\le n^5\quad(i\notin F),\qquad
               \left(\sum_a\|z_a\|_H^2\right)^{1/2}\le n^9 .            \tag{3}
\]
No bound for \(z_a\) is imposed in advance.

For the next conclusion assume also that, apart from identical repetitions, the physical products act on a direct sum of at most \(C\ell/s\) blocks of bounded size \(d\).
Within each such block use an upper triangular flag for all the \(T_{abj}\).
On each diagonal factor either all these generators vanish or one common polynomial \(L\) in them with no constant term has invertible action.
Use the same \(L\) on the tuple, with fixed bounds on its degree and coefficients and on the inverses of those diagonal actions.
The padded scalar counts as a zero factor.
Then at **all** sites
\[
 \begin{split}
 \omega^{|w|}\big(|y_i(T_w)|+|\psi_i(T_w F_{ab})|\big)
                              &\le \exp(C_1\ell^2)\quad(|w|\ge d),\\
 y_i(I)&=u Y_i^\circ+e_i,\qquad
                  |e_i|\le\exp(C_1\ell^2).                           \tag{4}
 \end{split}
\]
Here \(Y_i^\circ\) is the column of values at \(i\) of
\[
              X_{j_1}\cdots X_{j_t} e_l,
                \qquad 0\le t\le d,\quad l\in P ,
\]
where \(e_l\) in the list denotes the site unit vector.
The coefficients in the common row \(u\) are unrestricted.
The length of this list does not grow with \(p\).
All constants may depend on the fixed bounds and orders and the chosen fixed weight \(\omega\).
No independence between the inputs of (1) and the arrays, the support or the Gaussians is required.

<a id="argument"></a>
<a id="exterior"></a>
## Scalar estimates outside a small set

Use \(\|X_j\|\le\ell^2\) by [the moment estimate](Yin_C_F0733_v1.md#fourier).
We record two tests on sets \(A\subseteq[n]\) of size \(a\le 5n/\ell^2\), simultaneous for all \(P\) as in the statement.

First on the rows \(J=[n]\setminus(A\cup P)\) project off the columns of \(X_{j,J,A}\) for all \(j\), using the orthogonal projection \(P_0\) onto their common range complement.
Then
\[
           \|G\|\le C',\qquad s_{\min}(P_0 G_{J,*})\ge c'>0             \tag{5}
\]
eventually almost surely, omitting the lower bound for an empty list.
Indeed condition on the arrays at this size.
The projection has rank \(n-o(n)\).
For a fixed complex unit vector of coefficients the squared norm after projection is the sum of that many independent exponentials of mean \(1/n\).
Its lower tail below a sufficiently small fixed constant is bounded by \(\exp(-2n)\) by the Laplace transform.
For the full \(G\) use the upper tail above a sufficiently large constant from the corresponding positive exponential moment and a half-net on the unit sphere.
The net has \(\exp(o(n))\) points by the width assumption, and the maximum on the net controls the norm up to a factor two by the triangle inequality.
A sufficiently fine fixed net now proves the lower bound on that norm test.
The choices of \(A,P\) have logarithmic count \(o(n)\).

For the second test suppose \(a>0,\ H_*>0\) and
\[
              \left|\sum_{j=1}^g\sum_{l\in A} X_{j,il} u_{jl}\right|\le H_*
                                \qquad(i\in J),                        \tag{6}
\]
where the \(u_{jl}\) are complex scalars.
With \(d_n=e^s\), fewer than \(a/\sqrt{d_n}\) sites \(l\in A\) can have
\(\|(u_{jl})_j\|>n^2 H_*\).
This holds for arbitrary complex coefficients simultaneously, almost surely eventually.

Here are the changes to [the two copied-row tests](Yin_C_F0724_v1.md#exterior).
Normalize \(H_*=1\).
For a fixed coefficient list with at least \(b=\lceil a/\sqrt{d_n}\rceil\) large sites and any row, absorb the orientation signs into that list for this row.
For each such site a unit complex combination of the real vector difference of two independent copies on the pair has second absolute moment at least \(2c\) and square at most \(4C^2n/d_n\).
Consequently its modulus is at least \(\sqrt c\) with probability at least \(c' d_n/n\).
Swap the first qualifying pair of whole vectors with a fair coin, as in [the vector argument](Yin_C_F0727_v1.md#full).
At most one of the two values can put both real components of the sum in \([-2,2]\), since the distance between the two possible sums is at least \(n^2\sqrt{c/n}\).
The swap preserves the law.
Thus the failure probability for the relaxed bounds is at least \(c''\min(1,b d_n/n)\).

As in the copied-row tests, a witness for (6) gives a rational witness for strict relaxed bounds with the large sites still large, by continuity.
Select the first one in a fixed enumeration.
On an independent copy of the tested rows, with probability at least half there are at least \(c_1\min(n,a\sqrt{d_n})\) failures for this witness for all sufficiently large \(n\), by independence over the rows and the variance bound by the mean.
All pairs used go from \(J\) to \(A\).
Exchange the two copies independently in each row.
For each pass pattern on both copies requiring all first rows to pass and this many second failures, the cost is at most \(2^{-c_1\min(n,a\sqrt{d_n})}\).
The pass patterns are bounded by the regions for \(8n\) real hyperplanes on \(2ga\) real variables, increasing by an arbitrarily small common factor first to move any equality to a strict failure while keeping the strict passes.
The logarithmic count including \(A,P\) is \(O(a\log(en/a)+\log n)\).
If \(a\sqrt{d_n}\le n\), the saving absorbs this since \(\sqrt{d_n}/\ell\to\infty\).
Otherwise the logarithmic count is \(o(n)\).
Summation over \(a,n\) proves the assertion.

<a id="regular"></a>
## Finding a restriction with a bounded largest row

Order the sites outside \(P\) and the exceptional sites in (2) by nonincreasing \(\|y_i\|_V\), resolving ties by the site indices.
Write \(b_j\) for the value at position \(j\) in this order and let \(k=\lceil n/\ell^2\rceil\).
We first show
\[
                            b_k\le n^{10}(1+b_{2k}).                   \tag{7}
\]
Use as \(A\) the first \(2k\) sites together with \(P\) and the exceptions in (2).
Put \(H_*=1+b_{2k}\).
Off \(A\) the inputs have norm at most \(H_*\).
On these rows project (1) off the columns from \(A\) as in (5), using an orthonormal basis of \(H\).
The drift and remaining noises have total Frobenius norm at most \(C'\sqrt n(1+\ell^2)H_*\), by the [uniform bounds on the actions](Yin_C_F0734_v1.md#actions).
By (5) the norm of the array of Gaussian coefficients and that of the Gaussian output are at most \(n^2 H_*\) eventually.
Returning to (1), the sum from \(A\) thus satisfies (6) in each of the \(p\) output coordinates with bound \(n^3 H_*\).
Except on fewer than \(p|A|/\sqrt{d_n}=o(k)\) sites of \(A\), all the noise images there have norms at most \(\sqrt p\,n^5 H_*\).
At each of the first \(2k\) sites in the order the empty word is bounded by one.
Equation (4) of the uniform action bounds therefore bounds the input norms by \(n^{10}H_*\) on all but \(o(k)\) of those sites.
This proves (7).

Suppose \(b_{2k}>n^5\).
By (7) the numbers at positions \(k,\ldots,2k\) lie in \(O(\ell)\) dyadic intervals.
There is a consecutive segment of length at least \(c k/\ell\) whose values lie between \(B\) and \(2B\) for \(B\ge b_{2k}/2\).
Drop all sites preceding this segment, as well as \(P\) and the original exceptions, and write \(I\) for all remaining sites.
Let \(Y'\) have rows the orthogonal projections of \(y_i\) onto \(\ker b_0\) on \(I\), where \(b_0 y=y(I_{\rm chan})\) denotes the empty-word functional with channel identity \(I_{\rm chan}\).
Each row changes by at most one by the norm-one right inverse and (2).
Thus
\[
        \|Y'\|_{\rm F}\ge c'\sqrt{k/\ell}\,B,\qquad
                  \max_i\|y_i'\|\le 2B+1.
\]
Realify all channel coordinates in orthonormal bases.
The normalized \(Y'/\|Y'\|_{\rm F}\) has maximum row norm at most \(C'\ell^{3/2}/\sqrt n\).

For each fixed \(I\) take as \(Z\) the span in real site coordinates on \(I\) of the columns from \(X_{j,I,I^c}\) and both real parts and imaginary parts of \(G_{I,*}\).
This is a prescribed space independent of the pairs within \(I\), with dimension at most \(C'\rho n\).
The unprojected inputs satisfy the real equations on \(I\) exactly modulo these columns.
Changing to the projected inputs costs at most \(C'\sqrt n(1+\ell^2)\) in norm.
After normalization the resulting error is below \(\varepsilon\) since \(B> n^5/2\) and \(\varepsilon\ge n^{-1/10}\).
On the other hand [the real dimension gain (2)](Yin_C_F0734_v1.md#statement) meets (3) of the rectangular estimate with a fixed sufficiently large \(C_0\), since \(p=O(\ell/s)\).
The real dimensions of both channel spaces are \(2p\).
Thus [the rectangular estimate (4)](Yin_C_F0733_v1.md#nets) excludes these inputs simultaneously, also when the set \(I\) was chosen by the order above.
This proves \(b_{2k}\le n^5\) eventually.
Use the previous \(A\) of size at most \(4n/\ell^2\) for \(F\) and the bound on the Gaussian coefficients with \(H_*=1+b_{2k}\) to obtain (3).

<a id="length"></a>
## Positive words beginning at the physical length

We verify a change of lengths with controlled cost.
As in [the simultaneous positive expression](Yin_C_F0727_v1.md#actions), take the product \(P_1\) of the characteristic polynomials of \(L\) on the nonzero diagonal actions, ignoring identical repetitions and using the constant polynomial one for an empty product.
Its degree is \(O(\ell/s)\).
Its sum of absolute coefficients is at most \(\exp(C'\ell/s)\) and \(|P_1(0)|\ge\exp(-C'\ell/s)\) by the fixed bounds and orders on the diagonal factors.
Let \(Q_1\) be the truncation of \(1/P_1\) at zero to degree \(d-1\).
Its coefficients are at most \(\exp(C''\ell/s)\) by recursion on these fixed degrees.
Consequently
\[
                        e=I-P_1(L)Q_1(L)
\]
has a positive-word expression of length at most \(C'''\ell/s\) with sum of absolute coefficients at most \(\exp(C'''\ell/s)\).
Indeed its scalar polynomial has zero constant term and one expands each of at most \(O(\ell/s)\) factors \(L\) using its bounded list.
The diagonal actions of \(e\) are the identity on the nonzero factors by Cayley–Hamilton, and zero on the others.

In every word of length exactly \(d\) insert \(e+(I-e)\) after every generator.
The term with only \(I-e\) vanishes because each \(T_{abj}(I-e)\) is strictly upper triangular in each flag and the length is at least the number of factors there.
Every other term expands into words of length at least \(d+1\), with total coefficient sum and the extra cost of the weight change both at most \(\exp(C'\ell/s)\) after adjusting the fixed constant.
Thus with
\[
             M_i=\sup_{|w|\ge d+1}\omega^{|w|}|y_i(T_w)|
\]
we have for all \(|w|\ge d\)
\[
 \omega^{|w|}|y_i(T_w)|\le e^{C'\ell/s}M_i,\qquad
 \omega^{|w|}|y_i(T_w F_{ab}N_0)|\le C''e^{C'\ell/s}M_i.               \tag{8}
\]
The second bound uses the diagonal and off-diagonal inverse identities (3) of the uniform action bounds.
All products here are physical matrices with the added scalar coordinate.
The argument only uses the diagonal actions of \(e\).

To shorten the list for \(M_i\), take a maximum absolute determinant basis of the weighted words \(\omega^{|w|}T_w\), \(|w|\ge d+1\), on their span.
Use any orthonormal coordinates on this span.
Such a maximum exists since the weighted matrices tend to zero in norm with length, so adjoining zero makes the set compact.
The list has length at most \(p\) and replacement of one column bounds each expansion coefficient by one.
If the span is zero there is no nonzero \(M_i\) to bound.
No lower bound on the determinant is used.

<a id="shrink"></a>
## Removing the last exceptional sites

By (3), \(M_i\le n^5\) off \(F\).
Suppose \(M_i\le H_*\) off a current nonempty set \(A\) of size \(a\le 4n/\ell^2\), with \(H_*\ge n^{10}\) also covering the Gaussian output norm by (3) and (5) for all large sizes.
Take any word in the chosen basis.
Write it as \(T_w F_{bc} N_{j_*}\) before weighting, \(|w|\ge d\).
Use the equation (1) evaluated on \(T_w F_{bc}\), multiplied by \(\omega^{|w|+1}\).
On \(i\notin A\cup P\) its drift is bounded by (8), its Gaussian term by the weighted norm, and its contribution from \(l\notin A\) by \(C'\sqrt n\,\ell^2 H_*\).
It gives (6) on \(A\) with
\[
           u_{jl}=\omega^{|w|+1}y_l(T_w F_{bc}N_j),
                     \qquad\text{output bound } n^{C_2}H_*
\]
for a fixed \(C_2\), since \(\ell/s\le\ell\).
In particular the component \(j_*\) controls the chosen basis evaluation.
Take the union of the exceptions for the at most \(p\) basis terms and use the determinant coefficient bound.
We get \(M_i\le n^{C_2+4}H_*\) off fewer than \(p a/\sqrt{d_n}\) sites.
The scalar test (6) is uniform even though the basis and the coefficients can depend on all the data.
Here \(A\) may contain sites of \(P\), since those are excluded only on the receiving side of the estimate.

As \(p/\sqrt{d_n}<1/2\) eventually, \(O(\ell)\) steps suffice and all \(M_i\) are bounded by \(\exp(C_3\ell^2)\).
Equation (8) gives the input bound in (4).
Use (1) once more for every \(T_w F_{ab}\), \(|w|\ge d\), now including all sites in \(P\).
The same bound with an increased constant gives the asserted terminal estimate.

Finally for a fixed auxiliary index \(a\) evaluate (1) at \(T_w F_{aa}\).
Using (3) of the uniform action bounds gives
\[
 \begin{split}
 y_i(T_w)={}&\psi_i(T_w F_{aa})
        +\sum_{j,c}(U_j)_{ca}\, y_i(T_w F_{ac}N_j)\\
       &-\sum_{j,l}X_{j,il}y_l(T_w F_{aa}N_j).
 \end{split}
\]
Start at the empty word and repeat to length \(d\) as in [the restoration from the full equations](Yin_C_F0727_v1.md#full).
At that length all remaining inputs are bounded by the first line of (4), with a fixed factor for the weight.
All Gaussian terms are bounded in (3).
The site matrix products used on these bounded terms cost at most a fixed power of \(n\).
The remaining supported terms are exactly combinations of the list in (4), with coefficients common to all sites.
This proves the second line of (4).

## Current assessment

[Selected decision](#decision-growing-recovery-reviewed)

## Assessment history

### Decision growing-recovery-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:58 |
| status | open |
| reason | The proposed proof finds a restriction with a controlled largest row, applies the quantitative rectangular estimate, and recovers the long products before restoring the bounded list from the source sites. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous recovery on the full square](#statement) | Gaussian coefficient and weighted positive word bounds from a scalar observation on all but a small number of sites, with fixed-length support terms in the remaining error. |
| argument | [Scalar tests](#argument) | Gaussian projection, copied pairs and avoidance of an input concentrated on a small set. |
| support | [Input normalization](#regular) | Choosing an interior restriction from consecutive comparable order statistics and applying the real rectangular estimate. |
| support | [Length and iteration](#length) | Expressing products at the physical length in longer products with controlled coefficients and reducing the count to the dimension. |
| support | [All sites](#shrink) | Eliminating the last exceptions before restoring the empty product. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention and operator scope. |
| dependency | [the real arrays and rates (1)](Yin_C_F0733_v1.md#statement) | Within-size independence, two order signs, vector covariance, rates and allowed independent translations. |
| dependency | [the real dimension gain (2)](Yin_C_F0734_v1.md#statement) | Weighted spaces, the scalar coordinate and the lower bound on real subspaces of its kernel. |
| dependency | [the moment estimate](Yin_C_F0733_v1.md#fourier) | Almost sure norm estimates on individual scalar matrices. |
| dependency | [the two copied-row tests](Yin_C_F0724_v1.md#exterior) | Uniform copied-row argument with two independent copies and real hyperplanes. |
| dependency | [the restoration from the full equations](Yin_C_F0727_v1.md#full) | Whole vector differences in the exterior test and restoration from a fixed number of full equations. |
| dependency | [uniform bounds on the actions](Yin_C_F0734_v1.md#actions) | The drift identity, weighted noise sum and inverse block maps. |
| dependency | [the rectangular estimate (4)](Yin_C_F0733_v1.md#nets) | Net estimate uniform over the allowed numerical data and missing sites. |
| dependency | [the simultaneous positive expression](Yin_C_F0727_v1.md#actions) | Positive words on the noisy factors with an upper triangular flag. |

### Decision growing-recovery-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:04 |
| status | proved |
| reason | The independent review verifies the Gaussian projection and order statistics, the real rectangular estimate after site selection, the weighted length change, and the iterative restoration including the primary source sites. The additional block and polynomial hypotheses are used only for the all-site estimates (4). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous recovery on the full square](#statement) | Gaussian coefficient and weighted positive word bounds from a scalar observation on all but a small number of sites, with fixed-length support terms in the remaining error. |
| argument | [Scalar tests](#argument) | Gaussian projection, copied pairs and avoidance of an input concentrated on a small set. |
| support | [Input normalization](#regular) | Choosing an interior restriction from consecutive comparable order statistics and applying the real rectangular estimate. |
| support | [Length and iteration](#length) | Expressing products at the physical length in longer products with controlled coefficients and reducing the count to the dimension. |
| support | [All sites](#shrink) | Eliminating the last exceptions before restoring the empty product. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample convention and operator scope. |
| dependency | [the real arrays and rates (1)](Yin_C_F0733_v1.md#statement) | Within-size independence, two order signs, vector covariance, rates and allowed independent translations. |
| dependency | [the real dimension gain (2)](Yin_C_F0734_v1.md#statement) | Weighted spaces, the scalar coordinate and the lower bound on real subspaces of its kernel. |
| dependency | [the moment estimate](Yin_C_F0733_v1.md#fourier) | Almost sure norm estimates on individual scalar matrices. |
| dependency | [the two copied-row tests](Yin_C_F0724_v1.md#exterior) | Uniform copied-row argument with two independent copies and real hyperplanes. |
| dependency | [the restoration from the full equations](Yin_C_F0727_v1.md#full) | Whole vector differences in the exterior test and restoration from a fixed number of full equations. |
| dependency | [uniform bounds on the actions](Yin_C_F0734_v1.md#actions) | The drift identity, weighted noise sum and inverse block maps. |
| dependency | [the rectangular estimate (4)](Yin_C_F0733_v1.md#nets) | Net estimate uniform over the allowed numerical data and missing sites. |
| dependency | [the simultaneous positive expression](Yin_C_F0727_v1.md#actions) | Positive words on the noisy factors with an upper triangular flag. |
| review | [Independent review](../audits/reviews/Yin_R_F0739_v1.md#finding) | Independent review of recovery from a scalar observation on almost all sites with growing channel dimensions. |
