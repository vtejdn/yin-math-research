---
author: Yin
---

# Exact spectral reach of colored paths and prescribed determinants of polynomials of a linear form

<a id="statement"></a>
## The exceptional levels

For fixed complex coefficients with at least one \(c_j\ne0\) put
\[
      X=b+\sum_j c_j x_j,\qquad
      E=b+\operatorname{span}_{\mathbb R}\{c_j\},\qquad P=q(X)
\]
where \(q\) is an ordinary complex polynomial of degree \(k\ge1\).
Write \(X_n=X(W)\), \(x=X(s)\) for Hermitian inputs and a free standard semicircular tuple respectively.
Then \(E\) is exactly the set of possible eigenvalues of \(X\) on finite Hermitian tuples.
It is already attained on **paths with zero diagonal** of the kind in the [finite tree criterion](Yin_C_F0464_v1.md#statement).
Only one color is used on each edge.
Consequently the corresponding set for \(P\) is \(q(E)\).
In particular with two noncollinear coefficients both sets are the whole plane.

Use the [independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), (D-trunc) and centered strict uppers of second absolute moment \(1/n\).
Consider [prescribed scalar levels](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) and write
\[
  L_n(z)=n^{-1}\log|\det(q(X_n)-zI)|,\qquad
  L(z)=\tau\log|q(x)-z|,\qquad
  R_n(z)=e^{L_n(z)},\qquad R(z)=e^{L(z)}.
\]
The free log is finite by the [scalar determinant theorem](Yin_C_F0385_v15.md#scalar), since the highest power of a letter with \(c_j\ne0\) has nonzero coefficient.

* For \(z\in q(E)\) there are arrays with zero diagonals for which \(L_n(z)=-\infty\) eventually almost surely in every coupling.
  Alternatively take any \(b_n\to\infty\).
  There are arrays with a joint density and uniformly vanishing raw diagonal entries such that \(-\infty<L_n(z)\le-b_n\) eventually almost surely in every coupling, and \(R_n(z)\to0\) in all positive finite moments.
  In each construction the normalized strict uppers have a deterministic bound tending to zero.
  One pair of constructions works simultaneously on any prescribed countable list of levels in \(q(E)\), allowing even different \(q,X\) with the same number of colors.
* For \(z\notin q(E)\) every size is invertible for every Hermitian input.
  If in addition
  \[
                   \sup_n n^{-1}\sum_{i,j}\mathbb E|W_{j,ii}|^2<\infty     \tag{1}
  \]
  on the active colors, using the **normalized** diagonal entries, then under every coupling \(L_n(z)\to L(z)\) almost surely and in all positive finite absolute means, and the same holds for \(R_n(z)\to R(z)\).
  This includes bounded average raw diagonal second moments.

Thus with bounded average raw diagonal second moments, or even (1), being outside \(q(E)\) is necessary and sufficient for a guarantee over the whole triangular model of any of these limits, including logarithmic convergence in probability and almost-sure equality of the limsup.
The negative examples apply also just on the even or just on the odd dimensions.
This is a uniform classification over laws.
An individual law can have convergence at a level in \(q(E)\).

<a id="unbounded"></a>
## Removing the diagonal moment assumption

For \(z\notin q(E)\) define
\[
     u_{ni}=n^{-1}\log^+|(X_n)_{ii}-b|,\qquad D_n=\sum_i u_{ni}.
\]
Use \(\log^+0=0\).
Without (1) we have
\[
          L_n(z)-L(z)-kD_n\longrightarrow0
                   \quad\text{almost surely and in every positive finite absolute mean}.       \tag{2}
\]
For the unadjusted log and root limits at this level, the exact conditions are as follows.

* Each limit holds in probability exactly when
  \[
                      \sum_i\mathbb E\min(u_{ni},1)\longrightarrow0.      \tag{3}
  \]
* Each holds almost surely in the chosen coupling exactly when \(D_n\to0\) almost surely, hence in every coupling exactly when \(\sum_n\mathbb P\{D_n>\epsilon\}<\infty\) for every \(\epsilon>0\).
* For each \(r>0\), the log limit holds in \(r\)-th absolute mean exactly when (3) holds and \(\sum_i\mathbb E[u_{ni}^r\mathbf1_{u_{ni}>1}]\to0\).
  The root limit holds in \(r\)-th absolute mean exactly when
  \[
                   \sum_i\mathbb E\left(e^{rk u_{ni}}-1\right)\to0.       \tag{4}
  \]

The test (4) only needs expectations of powers of order \(rk/n\) for the large diagonal entries of the linear form.
Bare (D-trunc) need not imply (3).
One diagonal of any active color can be an independent symmetric sign times \(e^n\) in normalized units with all other diagonals zero, giving \(D_n\to1\).

<a id="matrix"></a>
## A matrix polynomial in the same letter

For a fixed \(m\)-square polynomial matrix \(F(t)\), set \(q_0(t)=\det F(t)\).
The corresponding determinant conclusions for \(F(X)\), including the triangular model classification, are those for \(q_0(X)\) at zero with logs divided by \(m\) and roots taken to power \(1/m\).
For nonconstant \(q_0\), (4) then uses \(k/m\) in place of \(k\), where \(k=\deg q_0\).
For constant \(q_0\) the finite normalized determinant root and the free Fuglede–Kadison determinant are identically \(|q_0|^{1/m}\), including zero.
The statement applies separately to each shifted matrix polynomial, in particular each affine pencil in that letter.
For the speed in the negative examples one can request \(mb_n\) in place of \(b_n\) before dividing.

<a id="proof"></a>
## Reaching a prescribed complex number by a path

For any unit eigenvector its quadratic form gives an eigenvalue of \(X\) in \(E\), since the inputs are Hermitian.
The value \(b\) occurs on one isolated vertex.
A nonzero displacement \(\lambda\in E-b\) with \(\lambda/c_j\) real for some active color is attained on two vertices joined by an edge of that color of weight \(|\lambda/c_j|\).
This suffices if the coefficients are collinear.

For two or more noncollinear directions, consider any remaining target \(b+\lambda\).
For each active \(j\) put
\[
                      \phi_j=\arg(c_j^2/\lambda^2)\in(0,2\pi).
\]
There are at least two distinct phases and none is zero.
Write \(p=\min\phi_j,\ q'=2\pi-\max\phi_j\), so that \(0<p+q'<2\pi\).
On a path compute the pivots of \(\lambda I-\sum c_j B_j\) from one end, dividing each pivot by \(\lambda\).
The first is \(v=1\).
Adding an edge of color \(j\) and weight \(s>0\) gives the next normalized pivot
\[
                  v'=1-\frac{\alpha e^{i\phi_j}}{v},\qquad
                         \alpha=s^2 |c_j/\lambda|^2>0                    \tag{5}
\]
as long as \(v\ne0\), by scalar Schur elimination.
Here the same coefficient multiplies the edge in both orientations.
If \(\arg v=\phi_j\) modulo \(2\pi\), choosing \(\alpha=|v|\) makes the next pivot zero and the path determinant zero.

Suppose no pivot attains any such phase.
Starting at angle zero, lift reachable arguments to \((-q',p)\).
Indeed if \(\theta\) lies there then \(0<\phi_j-\theta<2\pi\).
As \(\alpha\) increases from zero to infinity, the next pivot moves on the ray from one with direction angle
\(\phi_j-\theta-\pi\in(-\pi,\pi)\).
Its continuous argument starting at zero tends to this angle.
To leave \((-q',p)\) it would have to reach a boundary phase at a finite step.
This proves the assertion by induction.

Let \(r_l\) and \(-s_l\) be the supremum and infimum of reachable angles with at most \(l\) edges, including zero from the initial vertex.
Choosing the maximal and minimal phase in (5) and taking suprema or infima gives
\[
             r_{l+1}\ge\pi-q'+s_l,\qquad
             s_{l+1}\ge\pi-p+r_l .
\]
In particular \(r_l+s_l\ge l(2\pi-p-q')\), contradicting \(r_l+s_l\le p+q'\).
This yields a finite path for every target.
Polynomial triangularization now gives the claimed set \(q(E)\).
For each \(z\in q(E)\), apply the finite tree criterion to \(q(X)-z\) at a path realizing one of its roots in \(E\), including its density construction.
This proves both negative assertions.

<a id="line"></a>
## The logarithm off the attainable set

If \(z\notin q(E)\), all coefficients lie on a common real line through zero by the fundamental theorem of algebra.
In particular \(X_n-bI\) and \(x-b\) are rotated selfadjoint.
Let \(\nu_n,\nu\) be the empirical probability of \(X_n\) and Brown probability of \(x\).
They are supported on \(E\), with \(\nu_n\Rightarrow\nu\) almost surely by the [affine weak limit](Yin_C_F0455_v1.md#statement).
The same free law is the spectral law by normality.
On \(E\) the function
\[
                 y\longmapsto\log|q(y)-z|-k\log^+|y-b|
\]
is bounded continuous, by the absence of zeros and the leading coefficient.
Thus \(L_n(z)-L(z)=k h_n+o(1)\), with \(h_n=\int\log^+|y-b|\,d(\nu_n-\nu)(y)\), and the error is deterministically bounded and tends to zero almost surely.

The [diagonal comparison for collinear coefficients](Yin_C_F0447_v1.md#proof) gives \(h_n-D_n\to0\) almost surely.
To pass from the normalized coefficients there to the present ones, put \(a=(\sum |c_j|^2)^{1/2}\).
The change of log test \(\log^+(a|t|)-\log^+|t|\) is bounded continuous, vanishes at zero, and thus contributes a vanishing error both to the weak comparison and to the diagonal average.
For the latter use the empirical convergence of the combined diagonal after removing \(b\) to \(\delta_0\), by (D-trunc) and bounded concentration as in the cited proof.
This proves (2) almost surely.

We need control of the moments of the error even for very large diagonals.
Rotate \(X_n-bI\) to a Hermitian matrix and let \(Z\) be its zero-diagonal part.
By the [positive singular logarithm bound (7)](Yin_C_F0398_v2.md#proof) for all \(n\) singular values, normality and the bounded test used above,
\[
       |L_n(z)-L(z)-kD_n|\le C+k\log H_n,\qquad
         H_n=\exp\left(n^{-1}\sum_{j=1}^n\log(1+s_j(Z))\right),          \tag{6}
\]
where \(s_j\) are decreasing.
The random variable \(H_n\ge1\) is independent of \(D_n\).
For the strict upper part \(U\) of \(Z\), since \(Z=U+U^*\) we have \(s_{2j-1}(Z)\le2s_j(U)\) whenever the left side occurs, by keeping only the first \(j-1\) singular terms in each summand.
Thus
\[
   H_n^n\le \prod_{j=1}^n(1+2s_j(U))^2
      \le 5^n\det(I+UU^*)\le 5^n\prod_{i=1}^n(1+\|U_{i,*}\|_2^2).
\]
The last inequality is the Gram volume bound for the rows of \((I,U)\), by orthogonalization.
These rows are independent, and \(\mathbb E\|U_{i,*}\|_2^2\le a^2\).
For any fixed \(p>0\), taking powers \(p/n\le1\) gives \(\mathbb E H_n^p\le 5^p(1+a^2)^p\) eventually by concavity.
This proves the moment assertion in (2) by uniform integrability.

<a id="modes"></a>
## The conditions on the diagonals

Equation (2) and \(R(z)>0\) reduce the almost-sure and probability conclusions to vanishing of \(D_n\) in the corresponding mode.
For all couplings use both Borel–Cantelli assertions, taking independent sizes for necessity.
In probability the condition is equivalently \(\mathbb E e^{-D_n}\to1\) by boundedness and nonnegativity of \(D_n\).
By independence this is the product of the \(\mathbb E e^{-u_{ni}}\) tending to one, equivalently the sum of the deficits tending to zero since \(1-\sum a_i\le\prod(1-a_i)\le e^{-\sum a_i}\) for \(0\le a_i\le1\).
Use \(1-e^{-u}\asymp\min(u,1)\) on \(u\ge0\) to get (3).

For logarithms in \(r\)-th absolute mean, (2) requires exactly \(\mathbb E D_n^r\to0\).
This implies (3).
Under (3) the sum of the terms at most one tends to zero in all positive finite moments since its exponential moment at parameter one is bounded by
\[
                       \exp\big((e-1)\sum_i\mathbb E\min(u_{ni},1)\big)
                                      \longrightarrow1
\]
by independence and the chord bound on \([0,1]\).
Indeed this yields convergence in probability and uniform integrability of all fixed powers asymptotically.
For terms above one the disjoint events of exactly one such term give
\[
          \mathbb E D_n^r\ \ge\
           (1-\textstyle\sum_i\mathbb P\{u_{ni}>1\})
                   \sum_i\mathbb E[u_{ni}^r\mathbf1_{u_{ni}>1}]
\]
for large \(n\).
Conversely the \(r\)-th power of their sum is bounded by
\[
                  \sum_i u_{ni}^r\mathbf1_{u_{ni}>1}
                  \left(1+\sum_{j\ne i}\mathbf1_{u_{nj}>1}\right)^{(r-1)^+}.
\]
The last factor is independent of the indicated \(i\)-th term and has uniformly bounded expectation eventually by the same exponential bound for the counts.
This proves the log test.

For roots put \(J_n=e^{kD_n}\ge1\).
By (6), for constants \(c,C'>0\)
\[
                    cJ_n H_n^{-k}\le R_n(z)\le C'J_n H_n^k .           \tag{7}
\]
If \(R_n(z)\to R(z)\) in \(r\)-th absolute mean then \(J_n\to1\) in probability and \(R_n(z)^r\) are asymptotically uniformly integrable.
In particular \(\mathbb E[R_n(z)^r\mathbf1_{J_n>2}]\to0\).
This controls \(\mathbb E[J_n^r\mathbf1_{J_n>2}]\) by the lower bound in (7), independence and a fixed positive lower bound on \(\mathbb E H_n^{-kr}\), the latter following from the uniform first moment bound.
Thus \(\mathbb E J_n^r\to1\).
Conversely \(\mathbb E J_n^r\to1\) gives \(J_n^r\to1\) in absolute mean as \(J_n\ge1\).
This gives convergence of the roots in probability, and the upper bound in (7) gives asymptotic uniform integrability of their \(r\)-th powers.
Indeed the contribution on \(J_n>2\) tends to zero by independence and the uniform bound on \(\mathbb E H_n^{kr}\), and on its complement use the higher moments of \(H_n\).
This proves the desired root convergence.
By independence \(\mathbb E J_n^r\) is a product of terms at least one, so convergence to one is equivalent to (4), by bounding the product of \(1+a_i\) between \(1+\sum a_i\) and \(\exp(\sum a_i)\) for \(a_i\ge0\).

Under (1), write \(Y_i=|(X_n)_{ii}-b|\).
Then \(n^{-1}\sum_i\mathbb E Y_i^2=O(1)\) by Cauchy–Schwarz and \(n^{-1}\sum_i\mathbb P\{Y_i>1\}=o(1)\) by diagonal truncation.
Hence \(n^{-1}\sum_i\mathbb E(Y_i-1)^+=o(1)\) by Cauchy–Schwarz again.
Independence gives \(\mathbb E e^{nD_n}=\prod_i\mathbb E\max(1,Y_i)\le e^{o(n)}\).
The probabilities of all fixed positive thresholds for \(D_n\) are summable by Markov's inequality.
Moreover \(\mathbb E e^{pD_n}\to1\) for every fixed \(p>0\) by concavity applied at power \(p/n\).
This supplies every asserted moment test.

<a id="reduction"></a>
## Matrix determinant reduction

At finite size triangularizing \(X_n\) gives
\[
                    \det F(X_n)=\det q_0(X_n)
\]
by ordering first by the physical coordinate.
On the free side, for nonzero \(q_0\) use the [elimination over the rational function field](Yin_C_F0463_v1.md#proof), applied directly to \(F\) at \(x\).
Every nonzero scalar rational pivot has finite free log determinant with inverse in the logarithmic class because all affine shifts do.
This gives \(m\tau_m\log|F(x)|=\tau\log|q_0(x)|\) with normalized traces.
For the zero polynomial \(q_0\), take a nonzero polynomial kernel column of \(F\) by clearing denominators.
At least one entry evaluates to an injective operator at \(x\) by scalar factorization.
The evaluated column has nonzero range annihilated by \(F(x)\), giving free determinant zero by faithfulness.
For nonconstant \(q_0\), apply the earlier comparison to the scalar determinant and divide (2) by \(m\).
In (7) use powers \(1/m\) of both bounds.
This gives the stated matrix version.

## Current assessment

[Selected decision](#decision-paths-reviewed)

## Assessment history

### Decision paths-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:27 |
| status | open |
| reason | The pivot phases on a finite path distinguish the attainable exceptional set. Off it the independent diagonal and upper parts yield separate moment tests. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exceptional levels](#statement) | Exact finite spectral sets, counterexamples and universal classification under the diagonal moment bound. |
| argument | [Pivots on paths](#proof) | Angle recursion, finite termination and simultaneous negative examples. |
| support | [Diagonal tests](#unbounded) | Log and root criteria for all modes without a moment assumption. |
| support | [Matrix conclusion](#matrix) | Constant, identically singular and nonconstant determinant cases. |
| support | [Off the reachable set](#line) | Almost-sure shift and integrability of the logarithmic error. |
| support | [Moment equivalences](#modes) | Independent sums, comparison of roots and the normalized diagonal bound. |
| support | [Matrix determinant argument](#reduction) | Both determinant reductions and trace normalization. |
| dependency | [Finite tree criterion](Yin_C_F0464_v1.md#statement) | Embedding arbitrary finite paths, with singular and continuously perturbed laws. |
| dependency | [Independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, Lindeberg and diagonal truncation. |
| dependency | [Prescribed scalar levels](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Quantifiers and determinant hypotheses for shifted polynomials. |
| dependency | [Scalar determinant theorem](Yin_C_F0385_v15.md#scalar) | Positive free determinant of every shift of a nonconstant scalar polynomial. |
| dependency | [Affine weak limit](Yin_C_F0455_v1.md#statement) | One-event weak convergence for the input form. |
| dependency | [Diagonal comparison for collinear coefficients](Yin_C_F0447_v1.md#proof) | Vanishing error after subtracting the normalized positive diagonal log. |
| dependency | [Positive singular logarithm bound (7)](Yin_C_F0398_v2.md#proof) | Bound for the total positive singular logarithm under an additive perturbation. |
| dependency | [Elimination over the rational function field](Yin_C_F0463_v1.md#proof) | Free elimination over scalar rational functions, including determinant normalization. |

### Decision paths-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:32 |
| status | proved |
| reason | The angle recursion reaches a prescribed phase after finitely many pivots. Off the polynomial image a bounded log remainder and independence yield exact diagonal tests. The separate review checks both reductions and the matrix normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exceptional levels](#statement) | Exact finite spectral sets, counterexamples and universal classification under the diagonal moment bound. |
| argument | [Pivots on paths](#proof) | Angle recursion, finite termination and simultaneous negative examples. |
| support | [Diagonal tests](#unbounded) | Log and root criteria for all modes without a moment assumption. |
| support | [Matrix conclusion](#matrix) | Constant, identically singular and nonconstant determinant cases. |
| support | [Off the reachable set](#line) | Almost-sure shift and integrability of the logarithmic error. |
| support | [Moment equivalences](#modes) | Independent sums, comparison of roots and the normalized diagonal bound. |
| support | [Matrix determinant argument](#reduction) | Both determinant reductions and trace normalization. |
| dependency | [Finite tree criterion](Yin_C_F0464_v1.md#statement) | Embedding arbitrary finite paths, with singular and continuously perturbed laws. |
| dependency | [Independent triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, Lindeberg and diagonal truncation. |
| dependency | [Prescribed scalar levels](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Quantifiers and determinant hypotheses for shifted polynomials. |
| dependency | [Scalar determinant theorem](Yin_C_F0385_v15.md#scalar) | Positive free determinant of every shift of a nonconstant scalar polynomial. |
| dependency | [Affine weak limit](Yin_C_F0455_v1.md#statement) | One-event weak convergence for the input form. |
| dependency | [Diagonal comparison for collinear coefficients](Yin_C_F0447_v1.md#proof) | Vanishing error after subtracting the normalized positive diagonal log. |
| dependency | [Positive singular logarithm bound (7)](Yin_C_F0398_v2.md#proof) | Bound for the total positive singular logarithm under an additive perturbation. |
| dependency | [Elimination over the rational function field](Yin_C_F0463_v1.md#proof) | Free elimination over scalar rational functions, including determinant normalization. |
| review | [Independent review](../audits/reviews/Yin_R_F0469_v1.md#finding) | All path choices, counterexamples, probability and pathwise equivalences, finite moment criteria and matrix cases. |
