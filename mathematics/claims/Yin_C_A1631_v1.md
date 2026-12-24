---
author: Yin
---
# A trace formula for the entropy of a determinantal process in an invariant order

The probability of a finite pattern for a determinantal process is the determinant of a matrix choosing either a column of the correlation kernel or the corresponding column of its complement.
On an arbitrary countable group use the same choice at all the sites.
The negative logarithmic Fuglede–Kadison determinant of that operator equals a sum of conditional entropies for every invariant order independent of the process given the kernel.
It also bounds the entropy of any competing law using the same column rule.
This yields a linear estimate for the small singular values of the sampled matrix.

I obtained the result for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I use the [pattern matrix of Lyons, (8.3)](../audits/literature/Lyo03/readme.md#yin), taking its adjoint.
For an independent uniform ordering the entropy used here is that of [Mészáros, §2.7](../audits/literature/Mes20b/readme.md#yin).
The proof uses [the transport of closed walks in C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) with an operator which need not be selfadjoint.
There is no group approximation assumption.

## Statement

### Law, order and pattern matrix

Let \(I=G\times\{1,\ldots,n\}\) for a countable group \(G\), and \(o_i=(1,i)\).
Use a probability space with a measure preserving right action of \(G\).
Take a random positive contraction \(K\) on \(\ell^2(I)\), a random total order \(\prec\) on \(I\) and a random subset \(S\) of \(I\), all covariant for the action and right translations of the indices.
Use any invariant factor \(\mathcal B\) containing \(K\) and the order, in the sense of a translation stable sigma field with respect to which they are measurable.
One can simply use the law of the data with simultaneous translations and take \(\mathcal B=\sigma(K,\prec)\).
For uniformly bounded covariant operators take the finite trace \(\mathrm t\) given by the expected diagonal sum at \(o_i\), and use
\[
       \ell(Z)=\mathrm t\log|Z|
\]
with value \(-\infty\) in the presence of a kernel of positive trace.
Let \(E\) be the diagonal projection on \(S\), write \(I_{\rm op}\) for the identity and put
\[
             Z=K E+(I_{\rm op}-K)(I_{\rm op}-E)
               =\tfrac12(I_{\rm op}+W),\qquad
             W=(2K-I_{\rm op})(2E-I_{\rm op}).
\]
Thus \(\|W\|\le1\).

Write \(X_x=\mathbf1_{\{x\in S\}}\).
Let \(p_x\) be the conditional probability of \(X_x=1\) given \(\mathcal B\) and the values \(X_y\) for \(y\prec x\).
The entropy used here is
\[
            h=\sum_{i=1}^n\mathbb E H(p_{o_i}),\qquad
                 H(p)=-p\log p-(1-p)\log(1-p)
\]
with \(0\log0=0\).
Say that \(S\) is determinantal with kernel \(K\) given \(\mathcal B\) if
\[
        \mathbb P(F\subseteq S\mid\mathcal B)=\det K[F,F]
                                \quad(F\subseteq I\text{ finite}).
\]
Such a sampling always exists on an extension.

### Entropy and singular values

For every law of \(S\),
\[
                     \boxed{\quad h\le -\ell(Z).\quad}              \tag{1}
\]
There is equality for the conditional determinantal law.
Consequently in that case the conditional entropy sum is independent of the choice of order, provided the conditional law with the indicated information is still determinantal with kernel \(K\) and the joint law of \(K,S\) is unchanged.

For that law \(Z\) is injective with dense range.
For every \(s>0\),
\[
 \boxed{\quad
     \mathrm t\log(I_{\rm op}+s^2 |Z|^{-2})
                           \le 2n\,\operatorname{arsinh}s,\qquad
     \mathrm t\mathbf1_{[0,s]}(|Z|)
                           \le\frac{2n\,s}{\log 2}.\quad}             \tag{2}
\]
These estimates use no bound on \(K^{-1}\) or on the inverse of its complement.

## Argument

### Finite probabilities

For \(0\le r\le1\) set
\[
   K_r=(1-r)I_{\rm op}/2+rK,\qquad
                  Z_r=(I_{\rm op}+rW)/2 .
\]
On a finite set \(F\), the determinant of \(Z_r[F,F]\) gives the probability of the indicated pattern for the determinantal law of \(K_r\).
Indeed give that pattern this weight, choosing a \(K_r\) column at each one and a complementary column at each zero.
All weights are nonnegative.
For \(r<1\) the real part of the matrix is strictly positive in quadratic form, so the determinant is nonzero.
It is real since in the decomposition into ones and zeros the diagonal blocks are selfadjoint and the off-diagonal blocks are negatives of each other's adjoints.
Conjugation by the diagonal signs therefore gives the adjoint.
Continuity from \(r=0\) gives the positive sign, and continuity to \(r=1\) gives nonnegativity.
Summing out a site inserts an identity column by multilinearity and deletes that site in the determinant.
This proves consistency, total mass one and the inclusion formula.
Conversely inclusion-exclusion determines the pattern probabilities.
One may sample the countable set successively in a fixed enumeration from these finite probabilities, with arbitrary transitions on histories of probability zero.
Uniqueness gives covariance in law, so adjoining this sample with the simultaneous translation action preserves the probability measure.

### A conditional probability with strictly positive regularization

Now fix \(0\le r<1\) and any law of \(S\).
For a site \(x\) and a finite subset \(A\) of its predecessors put
\[
        b_{x,A}(r)=\frac{\det Z_r[A\cup\{x\},A\cup\{x\}]}
                            {\det Z_r[A,A]} .
\]
It is the probability assigned to the observed bit by the law of \(K_r\) on observing that past pattern.
The ratio is the last scalar after eliminating the past block.
In particular it is at least \((1-r)/2\).
Indeed the inverse of the larger compression has norm at most \(2/(1-r)\) by the geometric series, and its \(x,x\) entry is the reciprocal of the ratio.
The same bound for the other bit gives \(b_{x,A}(r)\le (1+r)/2\).

The limit \(b_x(r)\) on exhausting the predecessors exists at every configuration.
In the scalar elimination formula, extend the inverse of \(I_A+rW[A,A]\) by the identity off \(A\), where \(I_A\) is the identity on that subset.
This extension converges strongly by the geometric series since the coordinate projections converge strongly and \(\|rW\|\le r<1\).
Thus the two limits for the two possible current bits are \(q_x(r),1-q_x(r)\) with \(q_x(r)\) measurable in \(\mathcal B\) and the observed past.
When sampling from the conditional determinantal law of \(K_r\), this \(q_x(r)\) is its conditional probability of a one.
For an increasing exhaustion obtained by intersecting the past with a deterministic exhaustion of \(I\), the finite conditional expectations converge in \(L^2\) by projection onto increasing subspaces whose union spans the limiting information space.
Indeed the finite coordinate events together with \(\mathcal B\) generate that information, and bounded simple functions on the resulting algebra are dense by monotone approximation of events.

### Computing the summed cost

For every stationary choice as above,
\[
                 \ell(Z_r)=\sum_i\mathbb E\log b_{o_i}(r).          \tag{3}
\]
To see this take \(D_x\) the diagonal projection onto the predecessors together with \(x\), and \(D_x^-=D_x-\delta_x\delta_x^*\).
For \(k\ge1\) set
\[
 c_k(x)=\operatorname{Tr}\left[(D_x W D_x)^k
                                  -(D_x^- W D_x^-)^k\right],
\]
where \(\operatorname{Tr}\) is the ordinary Hilbert space trace of the difference.
It exists and \(|c_k(x)|\le 2k\) by telescoping the powers, since the base difference is the sum of two rank-one or zero terms of norm at most one.
These traces depend continuously on uniformly bounded strong convergence of the operators and their adjoints with the projections held fixed.
In fact the two terms in the base difference are
\[
        (\delta_x\delta_x^*)W D_x,\qquad
                   D_x^- W(\delta_x\delta_x^*),
\]
and after cycling the traces of the telescoped products each is just a matrix coefficient at \(x\).
The same reasoning allows strong convergence of the two projections when their difference stays \(\delta_x\delta_x^*\).

Expand the finite log absolute determinants in the definition of \(b_{x,A}\) and exhaust the past.
The preceding bound gives
\[
         \log b_x(r)=-\log 2+
                \operatorname{Re}\sum_{k\ge1}
                     \frac{(-1)^{k-1}r^k}{k}\,c_k(x).
\]
We have
\[
                      \sum_i\mathbb E c_k(o_i)=\mathrm t(W^k).
\]
First take a field with propagation in a fixed finite set of displacements.
Each rooted closed walk of length \(k\) sends its complex weight to the largest site it visits.
At that receiving site the sum is exactly the trace difference, since deleting the site removes precisely those walks.
Each walk with specified starting position counts once even when its largest site is visited repeatedly.
Expected incoming and outgoing sums over the root types agree by translating the other end to the root, as in [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
The number of possible walks at either end is bounded for fixed \(k\).

For general \(W\) take the [bounded finite propagation approximations of C1625](Yin_C_A1625_v1.md#removing-the-propagation-bound) with \(\mathrm t\)-square norm convergence.
A subsequence converges strongly together with adjoints almost surely.
Indeed take summable squared errors and apply stationarity at each of the countably many basis vectors for both operators, using cyclicity for the adjoint error and uniform norm bounds to extend from the basis.
For fixed \(k\) the trace differences for these approximations have the same telescoping bound multiplied by a common norm bound to the power \(k\).
The coefficient description and dominated convergence prove the identity for \(W\).

Finally
\[
   \ell(Z_r)=-n\log2+\operatorname{Re}\sum_{k\ge1}
                       \frac{(-1)^{k-1}r^k}{k}\,\mathrm t(W^k).
\]
For \(A=I_{\rm op}+rW\), differentiate \(\mathrm t\log(A^*A)/2\).
The trace derivative of the positive logarithm is the trace against the inverse, by integrating the resolvent derivative and cycling.
On compact subintervals of \(0\le r<1\) a uniform positive lower bound gives domination by a constant times \((1+t)^{-2}\) in the resolvent parameter \(t\ge0\).
This gives \(\operatorname{Re}\mathrm t(A^{-1}W)\), whose series integrates to the displayed formula.
It also justifies the finite expansions above.
This proves (3).

Taking conditional expectations now gives the identity
\[
 -\ell(Z_r)-h=\sum_i\mathbb E
    \left[p_{o_i}\log\frac{p_{o_i}}{q_{o_i}(r)}
             +(1-p_{o_i})\log\frac{1-p_{o_i}}{1-q_{o_i}(r)}\right]
              \ \ge\ 0.                                            \tag{4}
\]
This is the binary relative entropy inequality, immediate from \(\log t\le t-1\).
Equality holds for the conditional determinantal law of \(K_r\).

### Passing to arbitrary positive contractions

First hold the law of \(K,S\) fixed.
Put \(\delta=(1-r)/2\).
Then \(Z_r=rZ+\delta I_{\rm op}\) and \(\operatorname{Re} Z\ge Z^*Z\) since \(W^*W\le I_{\rm op}\).
Consequently
\[
                   Z_r^*Z_r\ \ge\ r Z^*Z+\delta^2 I_{\rm op}.        \tag{5}
\]
It follows that \(\ell(Z_r)\to\ell(Z)\) as \(r\uparrow1\).
Indeed the full logarithm is upper semicontinuous by decreasing positive regularizations and norm continuity at each regularization.
For a finite value the reverse limit bound follows from (5) and monotonicity of the trace logarithm, which follows by the same positive derivative formula or regularization.
Thus (4) gives (1).

Next suppose \(S\) has the conditional determinantal law of \(K\).
Obtain \(S_r\) by flipping each of its bits independently with probability \(\delta\), independently of the original data.
This gives the conditional determinantal law of \(K_r\).
For a finite set \(F\) the conditional probability of including \(F\) is the conditional expectation of
\(\prod_{x\in F}(\delta+rX_x)\) given \(\mathcal B\), which is \(\det K_r[F,F]\) by expanding in principal minors.
Keep the same order and the original conditioning field \(\mathcal B\).
Write \(Z'_r\) for the matrix of \(K_r\) with these new bits and \(h_r\) for their entropy sum.
Then
\[
                  -\ell(Z'_r)=h_r,\qquad
                  \limsup_{r\uparrow1} h_r\le h .
\]
For the last inequality truncate each past to a fixed finite set.
This increases each conditional entropy by concavity of \(H\).
The resulting finite conditional distributions given \(\mathcal B\) converge as \(r\uparrow1\), since the conditional probability of a flip on a fixed set tends uniformly to zero.
Finite conditional entropy is continuous there by writing it as a difference of two joint entropies for each value of the conditioning data.
Take expectations, then exhaust the past, using convergence of the conditional expectations and bounded continuity of \(H\).

The fields \(Z'_r\) converge to \(Z\) in trace square norm since the diagonal projections differ with squared \(L^2(\mathrm t)\) norm equal to \(n\delta\).
All norms are at most one.
The full logarithm is upper semicontinuous also for this convergence by polynomial approximation at each positive regularization and cyclicity.
Hence \(-\ell(Z)\le\liminf h_r\le h\), proving equality in (1).
In particular \(\ell(Z)\) is finite since \(h\le n\log2\).
Thus \(Z\) is injective with dense range by finiteness of the trace.

### A consequence of comparison with the flipped law

Continue with the original determinantal sample \(S\), using its unchanged bits in \(Z_r\).
By (4), \(\ell(Z_r)\le-h=\ell(Z)\).
From (5) and functional calculus on \(|Z|\),
\[
         \mathrm t\log(I_{\rm op}+(\delta^2/r)|Z|^{-2})
                         \le -n\log r\qquad(0<r<1).
\]
Here subtraction of the full logarithm of \(|Z|\) is legitimate by its finiteness.
Taking \(s=\delta/\sqrt r=\sinh(-\tfrac12\log r)\) proves the first inequality of (2).
The second follows since the integrand is at least \(\log2\) through \(s\) and \(\operatorname{arsinh}s\le s\).

## Current assessment

[Selected decision](#decision-reviewed-determinantal-entropy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:27 |
| status | open |
| reason | The infinite past, conditional comparison, two limiting laws and singular estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy comparison for a stationary pattern using any invariant order, equality for conditional determinantal sampling, independence of that order and linear small singular mass. |
| argument | [Argument](#argument) | Identify the regularized log determinant with the expected conditional log probability by transferring closed walks, flip bits to prove equality at the boundary, and compare the unflipped law with the regularized kernel. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Covariant algebra with the finite root trace and transport of closed walks. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Bounded finite propagation approximation in the trace square norm. |
| support | [Lyons](../audits/literature/Lyo03/readme.md#yin) | Inclusion and pattern probability conventions, with the finite determinant calculation supplied here. |
| support | [Mészáros](../audits/literature/Mes20b/readme.md#yin) | Random past entropy convention at an independent uniform order. |

### Decision reviewed-determinantal-entropy

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:30 |
| status | proved |
| reason | I accept the proof after checking the past compression for both bits, the trace differences without a propagation bound, the directions of the two semicontinuity arguments and the unchanged-sample bound against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy comparison for a stationary pattern using any invariant order, equality for conditional determinantal sampling, independence of that order and linear small singular mass. |
| argument | [Argument](#argument) | Identify the regularized log determinant with the expected conditional log probability by transferring closed walks, flip bits to prove equality at the boundary, and compare the unflipped law with the regularized kernel. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Covariant algebra with the finite root trace and transport of closed walks. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | Bounded finite propagation approximation in the trace square norm. |
| support | [Lyons](../audits/literature/Lyo03/readme.md#yin) | Inclusion and pattern probability conventions, with the finite determinant calculation supplied here. |
| support | [Mészáros](../audits/literature/Mes20b/readme.md#yin) | Random past entropy convention at an independent uniform order. |
| review | [R1591](../audits/reviews/Yin_R_A1591_v1.md#finding) | Independent inspection of the full statement and proof, including arbitrary orders, both limiting laws and the behavior at zero. |
