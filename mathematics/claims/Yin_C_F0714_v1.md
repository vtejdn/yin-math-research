---
author: Yin
---

# An obstruction when the covariance of the two components loses rank

<a id="statement"></a>
## Dependence on the lower bound

Consider [the two observation results for entry vectors](Yin_C_F0710_v1.md#statement) used for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Keep their array assumptions and even the exact off-diagonal signs, but allow the least eigenvalue of the normalized covariance to tend to zero.
For every sequence \(0\le\epsilon_n\le1/2,\ \epsilon_n\to0\), there are two such components with least eigenvalue
\[
                  1-\sqrt{1-\epsilon_n^2}
\]
at **every** strict upper position and with the following failures.

1. For a fixed compact family and one prescribed test per size, [the rectangular estimate (4)](Yin_C_F0700_v1.md#statement) fails with probability tending to one for any fixed proposed positive lower constant and \(\theta=1/10\).
   This uses one deterministic translation direction and empty initial deletion.
   When \(\epsilon_n=o(n^{-2})\), the common linear recovery (5) there with norm at most \(n^2\) fails with probability tending to one as well.
2. With the convention \(\log(1/0)=+\infty\), if \(\log(1/\epsilon_n)/(\log n)^2\to\infty\), the [positive observation estimate (3)](Yin_C_F0706_v1.md#statement) fails deterministically on the bounded support of the arrays for all sufficiently large \(n\), for every fixed proposed exponent constant.
   This works against any sublinear ordinary omission and sublinear reserved interval, including adaptive choices, with a single sparse site and both extra spaces zero.

Thus even a covariance positive definite at every size need not suffice for these uniform statements.
These counterexamples concern the auxiliary equations.
They do not give a failure of Brown convergence or a necessary condition on a physical affine realization.

<a id="argument"></a>
## A triangular combination

Take two independent families \(U_{il},V_{il}\), \(i<l\), of independent uniform real variables on \([-\sqrt{3/n},\sqrt{3/n}]\).
Suppress \(n\) and put \(r=\sqrt{1-\epsilon^2}\).
Use strict upper entries
\[
            (Y_1)_{il}=U_{il},\qquad
            (Y_2)_{il}={\rm i}(r U_{il}+\epsilon V_{il})
\]
with Hermitian reflection and zero diagonal.
These have independent unordered pairs, the prescribed signs \(+1,-1\), strict upper variances \(1/n\), and both truncation conditions by boundedness at scale \(n^{-1/2}\).
The complex covariance multiplied by \(n\) is
\(\begin{pmatrix}1&-{\rm i}r\\ {\rm i}r&1\end{pmatrix}\), of eigenvalues \(1\pm r\).
Let \(L\) be the strictly lower triangular matrix with \(L_{li}=U_{il}\) for \(i<l\), and \(S\) the real skew symmetric matrix with \(S_{il}=-V_{il}\) there.
Then
\[
                H=I+Y_1+\frac{{\rm i}}{r}Y_2
                            =I+2L+\frac{\epsilon}{r}S .               \tag{1}
\]
The two random matrices on the right are independent.

<a id="rectangle"></a>
## A single old translation and many unobserved values

Take the first \(\lfloor n/2\rfloor\) sites for the first class and the rest for the second.
Use weights \(1/2,1/2\), no omitted sites, scalar inputs and outputs, observation identity in the first class and zero in the second.
At both classes take drift one and noise coefficients \(1,{\rm i}/r\) on every ordered pair of classes.
These lie in the compact family for \(\sqrt3/2\le r\le1\).
The only nonzero tuple of input subspaces in the observation kernel uses the full second input and zero first input.
Its noise images span both outputs, giving weighted gain \(1/2\).
The noises are jointly injective.
With \(k=\lfloor n/2\rfloor+1\), use the fixed translation space \(\mathbb C e_k\).
All size requirements hold for any fixed positive tolerance eventually.

Set \(x=(I+2L)^{-1}e_k\).
It vanishes before \(k\) and \(x_k=1\).
For \(l>k\),
\[
         x_l=-2\sum_{j=k}^{l-1} U_{jl}x_j .
\]
Conditional on the earlier rows of \(L\), the conditional second moment equals \(4\sum_{j<l}|x_j|^2/n\).
Hence \(\mathbb E\|x\|^2=(1+4/n)^{n-k}\le e^4\).
Also conditional on the earlier rows and on all variables of row \(l\) except \(U_{kl}\), the term \(-2U_{kl}\) gives a uniform translate.
Thus the conditional probability of \(|x_l|<1/\sqrt n\) given the earlier rows is at most \(1/(2\sqrt3)\).
With exponentially high probability at least \(n/5\) sites satisfy \(|x_l|\ge1/\sqrt n\).
Indeed the exponential moment at one of the number of these failures after \(k\) is at most
\((1+(e-1)/(2\sqrt3))^{n-k}\) by iteration.
Markov's inequality at \((n-k)/2\) gives an exponential bound since the logarithm of the base is less than \(1/2\).

Since \(\mathbb E S^*S=(n-1)I/n\), independence gives \(\mathbb E\|Sx\|^2\le e^4\).
The output of the rectangular test at \((\sqrt n x,-\sqrt n e_k)\) has norm \(\sqrt n(\epsilon/r)\|Sx\|\) by (1) and the missing first class input.
Dividing by \(\sqrt n\) gives convergence to zero in probability, proving the first failure.
Even after discarding \(n/10\) sites the retained norm of the **unscaled** \(x\) is at least \(1/\sqrt{10}\) on the same large count event.
At \((x,-e_k)\) the test output multiplied by \(n^2\) tends to zero in norm in probability when \(\epsilon=o(n^{-2})\).
This precludes every simultaneous recovery map of the asserted norm and every allowed exceptional set.

<a id="sparse"></a>
## One sparse force after adaptive omissions

Now use one class, scalar order, drift one and the same two noise coefficients.
Take scalar auxiliary substitution with both noise variables set to zero.
Its value and inverse are one.
The first normalized noise is one so the idempotent and tested positive product can both be one, and the terminal lists can all use one.
The bounds on the coefficients and lists are uniform.

Take any ordinary set \(O\) omitting \(o(n)\) sites and any reserved interval of size \(o(n)\).
Choose \(k\in O\) beyond \(n/2\) outside that interval and take \(J=O\cap[1,\lfloor n/3\rfloor]\).
Use \(S_0=\{k\}\) as the sparse support, \(U=Z'=0\) as extra spaces and any allowed translations.
In the original site order take
\[
       x=(I+2L_{O,O})^{-1}e_k,\qquad f=H_{O,O}x ,
\]
using one column and scalar row one.
The observation vanishes on \(J\), whose size is at least \(n/4\) eventually.
The force differs from \(e_k\) by \((\epsilon/r)S_{O,O}x\).
Thus the error \(\Delta\) of (2) in the positive observation statement is at most
\(2\sqrt{3n}\,\epsilon\|x\|\), by the Hilbert–Schmidt bound on \(S\).
The recovered site space would have dimension zero, while the tested product gives \(x\ne0\).
The proposed bound would imply
\[
                  1\le 2\sqrt{3n}\,\epsilon\, e^{C(\log n)^2},
\]
which is impossible eventually under the stated decay condition.
This calculation is deterministic for each sample in the support and uses only the cardinalities of the two omitted sets.

## Current assessment

[Selected decision](#decision-covariance-loss-reviewed)

## Assessment history

### Decision covariance-loss-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:38 |
| status | open |
| reason | The proposed triangular example tests recovery with one free force at a vanishing covariance eigenvalue. Its probability bounds and the scope of the obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Failure without a uniform lower bound](#statement) | Both failures and the exact hypotheses on the rate. |
| argument | [Proof](#argument) | Whole proof for signed components. |
| support | [Rectangular test](#rectangle) | One unobserved triangular column on many coordinates. |
| support | [Sparse test](#sparse) | Every sublinear omission and a single sparse support. |
| dependency | [the two observation results for entry vectors](Yin_C_F0710_v1.md#statement) | The covariance assumption being tested. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Boundary of the method for singular evaluations. |
| dependency | [the rectangular estimate (4)](Yin_C_F0700_v1.md#statement) | The precise rectangular test, weighted dimension condition and allowed norm. |
| dependency | [positive observation estimate (3)](Yin_C_F0706_v1.md#statement) | The error definition and common residual dimension in the scalar test. |

### Decision covariance-loss-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:41 |
| status | proved |
| reason | The independent review verifies the weighted dimension assumption, the triangular solution with one prescribed force, its failure rates and the sparse test under every allowed omission. The obstruction concerns these auxiliary estimates only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Failure without a uniform lower bound](#statement) | Both failures and the exact hypotheses on the rate. |
| argument | [Proof](#argument) | Whole proof for signed components. |
| support | [Rectangular test](#rectangle) | One unobserved triangular column on many coordinates. |
| support | [Sparse test](#sparse) | Every sublinear omission and a single sparse support. |
| dependency | [the two observation results for entry vectors](Yin_C_F0710_v1.md#statement) | The covariance assumption being tested. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Boundary of the method for singular evaluations. |
| dependency | [the rectangular estimate (4)](Yin_C_F0700_v1.md#statement) | The precise rectangular test, weighted dimension condition and allowed norm. |
| dependency | [positive observation estimate (3)](Yin_C_F0706_v1.md#statement) | The error definition and common residual dimension in the scalar test. |
| review | [Independent review](../audits/reviews/Yin_R_F0718_v1.md#finding) | Independent review of the loss of the two uniform observation estimates as covariance degenerates. |
