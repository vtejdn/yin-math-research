---
author: Yin
---

# The diagonal contribution to the exposed determinant

<a id="statement"></a>
## A truncated variance bound in each column

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling across sizes.
Take a compact family of size-\(q\) tuples \(D,B_1,\ldots,B_g\), with a subset \(\mathcal J\) of colors such that for each tuple
\[
             \bigcap_{j\in\mathcal J}\ker B_j
                     =\bigcap_{j\in\mathcal J}\ker B_j^* = 0 .           \tag{1}
\]
Use the [column hypothesis](Yin_C_F0399_v2.md#statement) with **no exceptional columns**, only for \(j\in\mathcal J\).
Thus for an independent copy denoted by a prime, assume eventually for every such color and every column \(l\)
\[
 \sum_{i\ne l}\mathbb E\big[
   |W_{j,il}-W'_{j,il}|^2
     \mathbf 1_{\{|W_{j,il}-W'_{j,il}|\le d_n^{-1/2}\}}\big]\ge\eta>0,
                           \quad K\log n\le d_n\le n .                 \tag{2}
\]
Here \(K\) is a sufficiently large constant depending only on \(q,g,\eta\).
Strict expansion is not required in this first statement.
Write
\[
             M=I_n\otimes D+\sum_j W_j\otimes B_j,\qquad
             A_i=\sum_j W_{j,ii} B_j .
\]
For any \(T\subseteq[n]\) put \(t=q|T|\), \(C_T=M_{*,T}\) and \(R_T=M_{T,*}\), where the star in a subscript denotes all sites.
Use \(B_T\) from [the exposed minor identity (1)](Yin_C_F0516_v1.md#statement).

Almost surely eventually, for **all** tuples in the family and **all** \(T\) with \(|T|\le\theta n\), with fixed sufficiently small \(\theta>0\),
\[
      s_i(C_T),\ s_i(R_T)
               \ \ge\ \exp(-C\log^2(e q n/i))\qquad(1\le i\le t),       \tag{3}
\]
in increasing order of the \(t\) singular values on either side.
In particular \(B_T>0\).
For every sequence of sets with \(|T|=o(n)\) containing all sites with any diagonal of modulus above one, on this same event uniformly on the compact family,
\[
                \log B_T=\sum_{i=1}^n\sum_{k=1}^q
                                    \log^+s_k(A_i)+o(n).              \tag{4}
\]
Use \(\log^+0=0\).
These assertions include sets selected from the whole sample.

<a id="strict"></a>
## Application to the full determinant

Take a [strictly expanding tuple with an active noise coefficient](Yin_C_F0502_v1.md#statement), numerical or over a fixed finite extension of \(\mathbb C(z)\).
Require (1) over the field or numerically and (2) as above.
All active colors together always satisfy (1) by [duality](Yin_C_F0424_v1.md#pairs).
Suppose also that the [direction tests](Yin_C_F0515_v1.md#statement) hold for one active color, possibly outside \(\mathcal J\).
Almost surely \(M\) is eventually invertible, over the field or numerically, even with no growth restriction on \(a_n\).

For algebraic coefficients choose a finite set \(E\) of regular evaluations separating the complex linear span of all products of at most \(q\) noise coefficient entries, including the empty product.
Thus an element of that span vanishing at every point of \(E\) is zero.
Use the singleton evaluation for numerical data.
Put
\[
       \Phi(y)=\max_{\omega\in E}
                 \sum_{k=1}^q\log^+s_k\left(\sum_j y_j B_j(\omega)\right).
\]
If \(a_n=o(n/\log n)\), then
\[
     \frac1n\log|\det M|-q l-\frac1n\sum_{i=1}^n
                      \Phi\big((W_{j,ii})_j\big)\longrightarrow0 .      \tag{5}
\]
Here \(l\) is the free normalized logarithm at the current parameter.
Convergence is in all finite \(L^v_{\rm loc}\), \(1\le v<\infty\), of the maximum absolute error over the sheets, or ordinary convergence for numerical data.
This identifies a scalar term for the [fixed determinant problem](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and the [local potential problem](../tasks/Yin_T_F0012_v4.md#axis-c-modes) without a positive log moment hypothesis on the diagonals.

<a id="propagation"></a>
## Propagating from the very first index

We use the [row test (5)](Yin_C_F0399_v2.md#proof) and [propagation estimates (6)–(8)](Yin_C_F0399_v2.md#propagate).
We specify the uniformity needed here and the change at small dimensions.
Use a sufficiently small fixed column fraction \(c_0\) in the row test depending only on \(q,g\), as in its Gaussian selection argument.
Set \(r_n=0\) there.
Taking \(K\) large makes \(l_0=1\) in its (4).
The row test holds for all scalar inputs in all colors with the witnessing coordinates chosen in \(\mathcal J\).
Indeed the lower bound for the sum of truncated variances there is needed only on the chosen edges, and every additional term is allowed in the conditional sign estimate.
The two-sample count already uses all colors.
Neither that test nor its constants depend on the coefficient tuple.
The estimate (6) there holds simultaneously in the compact family.
For the triangle tests take the finite collection of colors and scalar input coordinates first, combine with the bounded coefficients, and use the same bounds for drift and available diagonals.
The Frobenius estimate at small \(p_l\) there likewise only uses the zero-diagonal inputs.
These events hold eventually almost surely by their summable failure bounds.

Now let an isometry \(Z\) of width \(d\) have residual \(\|MZ\|\le\sigma\).
Write \(u_i\) in decreasing order for the Hilbert–Schmidt norms of its site blocks, and put
\[
            f(l)=\sum_{i>l}u_i^2+d\sigma^2,\quad
        p_l=\min(1,l d_n/n),\quad m=\lfloor\theta n\rfloor .
\]
For sufficiently small fixed \(\theta\), the cited propagation argument gives simultaneously
\[
            f(h)\ge c p_l^{65} l u_l^2
                         \quad (1\le l\le h\le\min(2l,m)).              \tag{6}
\]
In detail one selects a Gaussian combination of the columns at which a fixed fraction of the first \(l\) site norms exceed \(u_l/2\), and the squared residual plus squared mass after \(h\) is at most a fixed multiple of \(f(h)\).
For \(u_l>0\) this selection follows from the second and fourth Gaussian moments and Markov's inequality as there.
By (1) and compactness one common output coordinate among the \(B_j\) with \(j\in\mathcal J\) sees a fixed multiple of \(u_l\) at a fixed fraction depending only on \(q,g\) of the first \(l\) sites.
The row test on the first \(h\) sites and the leakage bound on the remaining input give (6), with the same exponent since only the threshold constants change.
No tuple-dependent probability estimate occurs afterwards.
For \(M^*\) the same holds by (1), using Hermitian inputs.

Take \(1\le d\le t\), with \(Z\) extended by zero from the first \(d\) right singular vectors of \(C_T\) in increasing order and \(\sigma=s_d(C_T)\).
Then \(f(m)=d\sigma^2\).
For \(d\ge2q\) start with \(l=\lfloor d/(2q)\rfloor\), where \(f(l)\ge d/2\) since \(u_i^2\le q\).
For \(d<2q\), (6) with \(h=l=1\) gives
\[
              d\le f(0)=f(1)+u_1^2\le C n^{65}f(1).
\]
In either case double \(l\) until reaching \(m\), stopping the last step at \(m\).
Each step has \(f(l)\le C(n/l)^{65}f(\min(2l,m))\) by (6) and ordering.
There are \(O(\log(e q n/d))\) steps and the logarithm of each factor is \(O(\log(e q n/d))\), including the extra factor in the small case.
This proves the first bound (3).
Apply the same argument with \(M^*\) for the second.

<a id="diagonal"></a>
## Evaluating the two volumes

On \(|T|=o(n)\), summing (3) and using integrability of \(\log^2(e q/x)\) on \((0,1]\) shows that the sum of the negative singular logarithms in either rectangle is \(o(n)\).
Write \(J(A)=\sum_k\log^+s_k(A)\) with all its singular values.
The off-site rectangles \(U,V\) in [the volume bounds (9)](Yin_C_F0516_v1.md#volumes) have sums of \(\log(1+s_k)\) equal to \(o(n)\).
In fact the full off-diagonal input contribution has uniformly integrable positive singular logs with weight \(1/n\), as in [the compact positive tail argument](Yin_C_F0509_v1.md#ordinary-limit), using the zero-diagonal estimates only.
The same holds after adding the bounded drift.
A restriction to at most \(t\) rows or columns can use at most the first \(t\) singular values in decreasing order.
These facts are uniform for the whole compact family.
In (9) the logarithm of \(c_T\) equals \(2J(C_T)+o(n)\), cancelling the logarithm of the product in the denominator.
The two bounds using \(r_T\) therefore give
\[
                          \log B_T=J(R_T)+o(n).
\]

For a rectangular matrix with \(t\) singular values the quantity
\(f(A)=\frac12\sum_{k=1}^t\log(1+s_k(A)^2)\)
differs from \(J(A)\) by at most \(t\log 2\).
Under an addition \(E\), \(f\) changes by at most \(\sum_k\log(1+s_k(E))\), by the [rank-one minor argument](Yin_C_F0508_v1.md#variation) with no prescriptions at regularization one, padding by zero to a square.
Use this to remove both the drift and the off-site contributions in \(R_T\).
The remaining singular logs sum to \(\sum_{i\in T}J(A_i)\).
On \(T^c\) all \(A_i\) are bounded uniformly.
Their sum of \(J(A_i)\) is \(o(n)\) because for each fixed positive threshold the count of sites with a diagonal above it in modulus is \(o(n)\) almost surely by (D-trunc) and independent bounded concentration.
A sufficiently small fixed threshold makes \(J(A_i)=0\) when all diagonals are below it.
This proves (4).

<a id="sheets"></a>
## A finite test independent of level

Take the exposed sites of the ordinary construction.
The numerical statement now follows from [the rank equivalence and comparison (4)](Yin_C_F0516_v1.md#statement).
In the algebraic case exhaust the regular coefficients with (1) by countably many compact sets, excluding at most finitely many base values.
They have joint rank on all these sheets by nonzero minors over the field.
One such region with positive area suffices for the eventual full ranks over the field, giving eventual invertibility as before.

Evaluations at regular points separate the finite-dimensional product span in the statement, since a nonzero field element vanishes at only finitely many regular points.
A finite subset suffices by finite dimension.
For \(A(\omega,y)=\sum_j y_j B_j(\omega)\), write \(F_y\) for the vector of all minors, including the empty one, with norm the maximum over orders of the exterior operator norm.
Then \(\log\|F_y\|=J(A(\omega,y))\), and the log of the maximum norm on \(E\) is \(\Phi(y)\).
This maximum defines a norm on vectors with components in the product span.
It is equivalent, on this fixed finite-dimensional space, to the maximum coefficient norm used in the [algebraic area estimate and its proof](Yin_C_F0506_v1.md#product), taking one common degree bound and denominator.
Thus by [the exponential estimate (1)](Yin_C_F0506_v1.md#statement) the difference \(J(A(\omega,y))-\Phi(y)\) has all finite local norms bounded uniformly in \(y\), using the maximum over sheets.

Summing this replacement over \(i\in T\) costs \(o(n)\) in each stated norm.
The sum of \(\Phi\) outside \(T\) is \(o(n)\) by the same bounded diagonal argument, with finitely many evaluations.
Formula (4) on regular compact sets therefore gives
\[
               \frac{\log B_T-\sum_i\Phi((W_{j,ii})_j)}n\to0
\]
in area measure on each bounded disk.
Since \(B_T\) is the Euclidean norm of algebraic minors of degree \(O(1+t)\) in fixed generators, its log divided by \(n\) differs from a scalar by errors tending to zero in every asserted norm by the same exponential estimate.
Convergence in area on one disk identifies this scalar up to \(o(1)\), proving the replacement in all those norms.
The strict comparison gives (5).

## Current assessment

[Selected decision](#decision-diagonal-reviewed)

## Assessment history

### Decision diagonal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:02 |
| status | open |
| reason | Propagation down to one coordinate estimates all thin row and column restrictions. This leaves only the positive logarithms of the diagonal symbol and a finite evaluation test for algebraic data. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exposed determinant](#statement) | Truncated variances, rectangular bounds and uniform formula. |
| argument | [Smallest dimensions](#propagation) | Full proof starting with the uniform tests and one-site initial step. |
| support | [Consequences](#strict) | Eventual invertibility, finite evaluation set and full determinant limit. |
| support | [Two volumes](#diagonal) | Removing off-site entries, drift and bounded diagonals. |
| support | [Finite samples](#sheets) | Identifying the scalar offset across the sheets. |
| support | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses including the normalized diagonal convention. |
| dependency | [Column hypothesis](Yin_C_F0399_v2.md#statement) | Truncated symmetrized column variance at a specified scale. |
| dependency | [The exposed minor identity (1)](Yin_C_F0516_v1.md#statement) | Definition of the minor norm, rank equivalence and strict comparison. |
| dependency | [Strictly expanding tuple with an active noise coefficient](Yin_C_F0502_v1.md#statement) | Pencils, parameter and choice of exposed sites. |
| dependency | [Duality](Yin_C_F0424_v1.md#pairs) | Joint kernels for the active coefficients. |
| dependency | [Direction tests](Yin_C_F0515_v1.md#statement) | Scale and one-color condition. |
| support | [Fixed determinant problem](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Numerical application. |
| support | [Local potential problem](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential application. |
| dependency | [Row test (5)](Yin_C_F0399_v2.md#proof) | Row tests using witnesses among the specified colors. |
| dependency | [Propagation estimates (6)–(8)](Yin_C_F0399_v2.md#propagate) | Leakage estimate, Gaussian selection and iteration. |
| dependency | [The volume bounds (9)](Yin_C_F0516_v1.md#volumes) | Two-sided bounds for the exposed determinant. |
| dependency | [The compact positive tail argument](Yin_C_F0509_v1.md#ordinary-limit) | Uniform integrability of positive singular logs of the off-site part. |
| dependency | [Rank-one minor argument](Yin_C_F0508_v1.md#variation) | Perturbations of the regularized determinant. |
| dependency | [Algebraic area estimate and its proof](Yin_C_F0506_v1.md#product) | Coefficient normalization on finite spans. |
| dependency | [The exponential estimate (1)](Yin_C_F0506_v1.md#statement) | Exponential area bounds for a single diagonal site and for the full exposed minor vector. |

### Decision diagonal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:06 |
| status | proved |
| reason | The initial propagation step covers even one-dimensional subspaces. Independent inspection confirmed the uniform rectangular bounds, cancellation of volume factors and the finite test for algebraic coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exposed determinant](#statement) | Truncated variances, rectangular bounds and uniform formula. |
| argument | [Smallest dimensions](#propagation) | Full proof starting with the uniform tests and one-site initial step. |
| support | [Consequences](#strict) | Eventual invertibility, finite evaluation set and full determinant limit. |
| support | [Two volumes](#diagonal) | Removing off-site entries, drift and bounded diagonals. |
| support | [Finite samples](#sheets) | Identifying the scalar offset across the sheets. |
| support | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses including the normalized diagonal convention. |
| dependency | [Column hypothesis](Yin_C_F0399_v2.md#statement) | Truncated symmetrized column variance at a specified scale. |
| dependency | [The exposed minor identity (1)](Yin_C_F0516_v1.md#statement) | Definition of the minor norm, rank equivalence and strict comparison. |
| dependency | [Strictly expanding tuple with an active noise coefficient](Yin_C_F0502_v1.md#statement) | Pencils, parameter and choice of exposed sites. |
| dependency | [Duality](Yin_C_F0424_v1.md#pairs) | Joint kernels for the active coefficients. |
| dependency | [Direction tests](Yin_C_F0515_v1.md#statement) | Scale and one-color condition. |
| support | [Fixed determinant problem](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Numerical application. |
| support | [Local potential problem](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential application. |
| dependency | [Row test (5)](Yin_C_F0399_v2.md#proof) | Row tests using witnesses among the specified colors. |
| dependency | [Propagation estimates (6)–(8)](Yin_C_F0399_v2.md#propagate) | Leakage estimate, Gaussian selection and iteration. |
| dependency | [The volume bounds (9)](Yin_C_F0516_v1.md#volumes) | Two-sided bounds for the exposed determinant. |
| dependency | [The compact positive tail argument](Yin_C_F0509_v1.md#ordinary-limit) | Uniform integrability of positive singular logs of the off-site part. |
| dependency | [Rank-one minor argument](Yin_C_F0508_v1.md#variation) | Perturbations of the regularized determinant. |
| dependency | [Algebraic area estimate and its proof](Yin_C_F0506_v1.md#product) | Coefficient normalization on finite spans. |
| dependency | [The exponential estimate (1)](Yin_C_F0506_v1.md#statement) | Exponential area bounds for a single diagonal site and for the full exposed minor vector. |
| review | [Independent review](../audits/reviews/Yin_R_F0522_v1.md#finding) | The complete argument from (1)–(2) to (3)–(5) and the separate growth regimes. |
