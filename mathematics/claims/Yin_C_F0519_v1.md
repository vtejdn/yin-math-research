---
author: Yin
---

# Exact logarithmic offsets and every root moment for prescribed determinants

<a id="statement"></a>
## The two levels of entry hypotheses

Use [the independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and arbitrary coupling across sizes.
Consider either [a fixed affine pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) of channel size \(m\), or [a nonconstant scalar polynomial at a prescribed shift](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) \(P-z\), in which case \(m=1\).
Use \(X_n,X\) for the finite and free evaluations, and put
\[
  x_n=\frac1{mn}\log|\det X_n|,\qquad x=\tau_m\log|X|,\qquad
             R_n=\Delta_{mn}(X_n),\qquad R=e^x .
\]
Here \(\tau_m\) uses normalized matrix trace, \(\log0=-\infty\) and \(R_n=e^{x_n}\).
For a constant polynomial the answer is the exact constant evaluation.

Use the given affine pencil or the [word-chain pencil](Yin_C_F0385_v15.md#linearization) of the polynomial, including the shift.
A [shrunk subspace](Yin_C_F0385_v15.md#blocks) gives \(x_n=x=-\infty\) always.
Otherwise \(x\) is finite, in particular for every nonconstant scalar polynomial.
Take fixed orthonormal domain and range bases reducing the pencil to strictly expanding diagonal blocks.
In each noisy block \(\alpha\), of size \(q_\alpha\), denote the noise coefficients by \(B_{\alpha j}\), and require [the sparse direction tests](Yin_C_F0515_v1.md#statement) in one active color.
The choice can vary between blocks and with size.
For the limit assertions below require \(a_n=o(n/\log n)\) in these tests.

For each such block use \(T\) from [the exposed determinant comparison](Yin_C_F0516_v1.md#statement), with the corresponding \(B_T\), writing
\[
                        Y_n=\left(\prod_\alpha B_T\right)^{1/(mn)} .
\]
Products and sums indexed by \(\alpha\) use only the noisy blocks.
Almost surely eventually
\[
  R_n=0\ \Longleftrightarrow\ Y_n=0,\qquad
  R_n=R\,Y_n e^{o(1)} .                                                   \tag{1}
\]
The first equivalence holds without a growth bound on \(a_n\).
In particular for every \(\varepsilon>0\) the two failures of
\(e^{-\varepsilon} R Y_n\le R_n\le e^\varepsilon R Y_n\)
have summable probabilities under the stated growth bound.
This applies without a truncated variance lower bound at the exceptional sites.

<a id="column"></a>
## A formula involving the diagonals alone

For the rest require also [the two joint kernels and column hypothesis (1)–(2)](Yin_C_F0518_v1.md#statement) for each noisy block.
These can use different subsets of colors.
Write
\[
 \begin{split}
     y_i&=(W_{j,ii})_j,\qquad
       F(y)=\sum_\alpha\sum_{k=1}^{q_\alpha}
                               \log^+s_k\left(\sum_j y_jB_{\alpha j}\right),\\
     u_i&=F(y_i)/(mn),\qquad S_n=\sum_i u_i,\qquad G_n=e^{S_n}.
 \end{split}
\]
Use \(\log^+0=0\).
Almost surely \(R_n>0\) eventually and
\[
                   x_n=x+S_n+o(1),\qquad R_n=R G_n e^{o(1)}.             \tag{2}
\]
Eventual positivity again needs no growth bound on \(a_n\).
For (2) and its consequences use the stated growth bound.

Convergence of logarithms to \(x\) or of roots to \(R\) has the following necessary and sufficient conditions.
Each criterion works also along any prescribed infinite set of sizes, including each parity separately.

* For convergence almost surely under the given coupling require \(S_n\to0\) almost surely.
  For almost-sure convergence under every coupling require \(\sum_n\mathbb P\{S_n>\varepsilon\}<\infty\) for every \(\varepsilon>0\).
  The upper limits of the logarithms and roots on each path satisfying (2) are \(x+\limsup S_n\) and \(R\exp(\limsup S_n)\).
* For convergence in probability require
\[
                       \sum_i\mathbb E\min(u_i,1)\longrightarrow0.       \tag{3}
\]
* For convergence of the **roots** in \(p\)-th absolute mean for any fixed \(0<p<\infty\) require
\[
                      \sum_i\mathbb E(e^{p u_i}-1)\longrightarrow0.      \tag{4}
\]
  In particular no moments of the negative logarithms are assumed or inferred.

Under \(\sup_n n^{-1}\sum_{i,j}\mathbb E|W_{j,ii}|^2<\infty\) with the normalized entries, all these criteria hold.
This includes bounded average raw diagonal second moments.
The direction and column assumptions still apply.

<a id="blocks"></a>
## Combining the strictly expanding blocks

The pencil reduction and [free logarithm normalization](Yin_C_F0385_v19.md#proof) give the sum of the unnormalized channel logarithms, with the same divisor \(m\) for the finite and free problems, including the polynomial case.
In particular the auxiliary coordinates of the word chains add no term.
Noiseless blocks contribute the same constant on both sides.
In a noisy block the exposed comparison gives eventual coincidence of the zero tests and, along invertible sizes, (4) of that comparison.
This proves (1), assigning zero error in the exponent on eventual common zeros.
The site selections are functions of the single-size data and the marginal laws, the same under every coupling.
Thus independent sizes and the second Borel–Cantelli lemma give the summability assertion.

Under the additional hypothesis, [the diagonal formula (5)](Yin_C_F0518_v1.md#strict) and its eventual full rank assertion give (2) by the same normalization.
Nonnegativity, \(R>0\) and the two Borel–Cantelli lemmas now give the path and upper limit assertions.
The variables \(u_i\) are independent within a size.
The [Laplace transform argument](Yin_C_F0465_v1.md#modes) gives (3) since \(\mathbb E e^{-S_n}=\prod_i\mathbb E e^{-u_i}\) and \(1-e^{-u}\) is comparable to \(\min(u,1)\) for \(u\ge0\).
Likewise by independence
\[
                        \mathbb E G_n^p=\prod_i(1+\mathbb E(e^{p u_i}-1))
\]
tends to one exactly under (4).

<a id="upper"></a>
## An upper bound independent of the diagonals after division

There is a nonnegative variable \(Z_n\) depending only on the off-diagonal entries with
\[
                R_n\le G_n Z_n,\qquad
        \limsup_n\mathbb E Z_n^r<\infty\qquad(0<r<\infty).             \tag{5}
\]
For each noisy block rotate the rows and columns within every site by unitary singular bases for \(\sum_j y_{i,j} B_{\alpha j}\).
In these coordinates divide each row by the maximum of one and the corresponding singular value.
This removes exactly the factor \(G_n\) in the root of the full product.
All remaining row norms at site \(i\) are bounded by
\[
                 H_i=C\left(1+\sum_j\sum_{l\ne i}|W_{j,il}|^2\right)^{1/2}
\]
for a fixed \(C\ge1\), by bounded drift, contraction of the scaling and unitary invariance of the block norms.
The same bound can include the noiseless blocks.
For total channel size \(b_0\), Hadamard gives \(Z_n=(\prod_i H_i)^{b_0/(mn)}\).
Each independent upper entry enters only two sites.
The [row moment bound](Yin_C_F0385_v16.md#moments) by successive Cauchy–Schwarz therefore gives
\(\mathbb E Z_n^r\le\prod_i(\mathbb E H_i^{2r b_0/(mn)})^{1/2}\).
For large \(n\) the uniform bound on the second moments gives (5) by concavity.

Under (4), \(G_n^p\to1\) in absolute mean since it is at least one.
In particular (2) gives root convergence in probability.
On \(G_n\le2\) use (5) at \(2p\) for uniform integrability of the \(p\)-th powers.
On \(G_n>2\) their expectations tend to zero by (5), independence and convergence of \(G_n^p\) in absolute mean.
This proves root convergence in \(p\)-th absolute mean.

<a id="lower"></a>
## Why one arbitrary diagonal vector suffices for necessity

For each fixed \(\varepsilon>0\) write
\[
                     \mathcal E_n=\{R_n\ge R G_n e^{-\varepsilon}\}.
\]
Its failure probability tends to zero **uniformly** when replacing the diagonal vector at any one site by any deterministic real vector.
Indeed, if uniformity failed, a deterministic sequence of such choices along a subsequence would violate (2).
These choices preserve the original model and all off-diagonal tests, and cost at most \(1/n\) per color in (D-trunc).
No moment or magnitude restriction on the replacement is used.

Write \(\delta_n\to0\) for the uniform bound on these failure probabilities.
By independence the conditional probability of \(\mathcal E_n\) given \(y_i\) is at least \(1-\delta_n\) almost surely, separately for each \(i\).
The same bound holds unconditionally.
Consequently
\[
 \begin{split}
       \mathbb E R_n^p
       &\ge R^p e^{-p\varepsilon}
                    \mathbb E\big[G_n^p\mathbf1_{\mathcal E_n}\big]\\
       &\ge R^p e^{-p\varepsilon}(1-\delta_n)
                    \left(1+\sum_i\mathbb E(e^{p u_i}-1)\right) .
 \end{split}
\]
The second inequality expands just the constant and the single-site terms of the product, all terms being nonnegative.
It is valid for infinite expectations by truncation.
Root convergence in \(p\)-th absolute mean gives \(\mathbb E R_n^p\to R^p\), by the triangle inequality for \(p\ge1\) and the power difference bound for \(p<1\).
Let \(\varepsilon\downarrow0\) to obtain (4).
This argument avoids integrability assumptions on a separate dominating product over colors.

<a id="second"></a>
## The second moment case

For fixed constants \(C_1,C_2\ge1\),
\[
                F(y_i)\le C_1\log^+(C_2\max_j |W_{j,ii}|).
\]
Write \(Y_i=C_2\max_j|W_{j,ii}|\).
The second moment assumption bounds \(n^{-1}\sum_i\mathbb E Y_i^2\), while (D-trunc) gives \(n^{-1}\sum_i\mathbb P\{Y_i>1\}=o(1)\).
Cauchy–Schwarz gives \(\sum_i\mathbb E(Y_i-1)^+=o(n)\).
Thus \(\mathbb E\exp(mn S_n/C_1)\le\prod_i\mathbb E\max(1,Y_i)\le e^{o(n)}\).
Exponential Markov gives summability at every positive threshold, and concavity gives \(\mathbb E G_n^p\to1\) for every fixed \(p>0\).

## Current assessment

[Selected decision](#decision-offset-reviewed)

## Assessment history

### Decision offset-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:06 |
| status | open |
| reason | The exposed comparison yields a summable two-sided test. A column lower bound makes the offset depend only on the diagonals. Uniform comparison after one deterministic replacement gives necessity even for unbounded root moments. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed determinants](#statement) | Affine and scalar scope, input conditions and exposed ratios. |
| argument | [Block product](#blocks) | Full proof starting with the pencil normalization, zero sizes, paths and Laplace transforms. |
| support | [Diagonal criteria](#column) | Explicit logarithmic error, probability and all positive root moments. |
| support | [Independent bound](#upper) | Row scaling by diagonal singular values and uniform integrability. |
| support | [One site](#lower) | Uniform deterministic replacements and necessity. |
| support | [Second moments](#second) | Summability and exponential moments of the offset. |
| support | [The independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| support | [A fixed affine pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Matrix scope. |
| support | [A nonconstant scalar polynomial at a prescribed shift](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar scope. |
| dependency | [Word-chain pencil](Yin_C_F0385_v15.md#linearization) | Polynomial pencil, determinant identities and nonconstant case. |
| dependency | [Shrunk subspace](Yin_C_F0385_v15.md#blocks) | Shrinkage and orthonormal two-sided flags. |
| dependency | [The sparse direction tests](Yin_C_F0515_v1.md#statement) | Component law assumptions and rate. |
| dependency | [The exposed determinant comparison](Yin_C_F0516_v1.md#statement) | Singularity criterion and ratio on invertible sizes. |
| dependency | [The two joint kernels and column hypothesis (1)–(2)](Yin_C_F0518_v1.md#statement) | Additional variance and joint kernel assumptions. |
| dependency | [Free logarithm normalization](Yin_C_F0385_v19.md#proof) | Finite and free factor normalizations. |
| dependency | [The diagonal formula (5)](Yin_C_F0518_v1.md#strict) | Explicit offset in each strict block. |
| dependency | [Laplace transform argument](Yin_C_F0465_v1.md#modes) | Laplace transforms and products of independent factors. |
| dependency | [Row moment bound](Yin_C_F0385_v16.md#moments) | Hadamard and successive Cauchy–Schwarz over the rows. |

### Decision offset-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:12 |
| status | proved |
| reason | The exposed factors give an almost-sure multiplicative approximation. Independent review confirmed the deterministic single-site replacements, the necessity and sufficiency of each root moment test and the two normalizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed determinants](#statement) | Affine and scalar scope, input conditions and exposed ratios. |
| argument | [Block product](#blocks) | Full proof starting with the pencil normalization, zero sizes, paths and Laplace transforms. |
| support | [Diagonal criteria](#column) | Explicit logarithmic error, probability and all positive root moments. |
| support | [Independent bound](#upper) | Row scaling by diagonal singular values and uniform integrability. |
| support | [One site](#lower) | Uniform deterministic replacements and necessity. |
| support | [Second moments](#second) | Summability and exponential moments of the offset. |
| support | [The independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| support | [A fixed affine pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Matrix scope. |
| support | [A nonconstant scalar polynomial at a prescribed shift](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar scope. |
| dependency | [Word-chain pencil](Yin_C_F0385_v15.md#linearization) | Polynomial pencil, determinant identities and nonconstant case. |
| dependency | [Shrunk subspace](Yin_C_F0385_v15.md#blocks) | Shrinkage and orthonormal two-sided flags. |
| dependency | [The sparse direction tests](Yin_C_F0515_v1.md#statement) | Component law assumptions and rate. |
| dependency | [The exposed determinant comparison](Yin_C_F0516_v1.md#statement) | Singularity criterion and ratio on invertible sizes. |
| dependency | [The two joint kernels and column hypothesis (1)–(2)](Yin_C_F0518_v1.md#statement) | Additional variance and joint kernel assumptions. |
| dependency | [Free logarithm normalization](Yin_C_F0385_v19.md#proof) | Finite and free factor normalizations. |
| dependency | [The diagonal formula (5)](Yin_C_F0518_v1.md#strict) | Explicit offset in each strict block. |
| dependency | [Laplace transform argument](Yin_C_F0465_v1.md#modes) | Laplace transforms and products of independent factors. |
| dependency | [Row moment bound](Yin_C_F0385_v16.md#moments) | Hadamard and successive Cauchy–Schwarz over the rows. |
| review | [Independent review](../audits/reviews/Yin_R_F0523_v1.md#finding) | All fixed determinant, summability and moment assertions under the respective hypotheses. |
