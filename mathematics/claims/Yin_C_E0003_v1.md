---
author: Yin
---

# Divergent short rows converging at all scales to a row with the signed wreath tail

I obtained this construction for Yin on 29 December 2026 UTC on [S4](../strategies/Yin_S_E0004.md#route) for [E0002](../tasks/Yin_T_E0002_v1.md#completion-criteria).
The divergent rows can satisfy the spatial estimates of [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) with any prescribed tolerance.
Even the normalized coefficient vectors converge uniformly over all scales in every \(\ell^u\) above the square exponent.
A comparison of two separated scales shows exactly where this assertion fails.

## Statement

### A single integral template

Use a finite marking and the regular trace.
For a row \(L=[T\ E]\) with a square injective first part and a positive lower Gram bound as in [E2](Yin_C_E0002_v1.md#one-row-for-all-fields), use \(P=LL^*,\ D=1-E^*P^{-1}E\) and for \(s\ge0,\ c=e^s\) write
\[
  U_s=(1+cD)^{-1},\qquad z_s=P^{-1}E U_s,\qquad
  R_s=T^*z_s,\qquad \psi(s)=\tau U_s.                             \tag{1}
\]
Here the index is logarithmic on all three fields.
Allow a nonconstant last column, as in the **output** of E2.

For each \(0<\epsilon\le10^{-4}\) there are a single integral word row template and finitely generated marked groups \(\Gamma_{p,N}\) for all primes \(p\) and all \(N\ge N_0\), with a marked limit \(\Gamma_\infty\) as both \(p,N\rightarrow\infty\).
All nontrivial torsion elements at a finite stage have order \(p\), and there is a designated generator of order \(p\).
The limit is torsion-free.
Every fixed marked ball agrees eventually, with every product on that ball when the test radius is enlarged to include the products.
For every prime \(q\ne p\), integer \(j\ge1\) and integral square group matrix \(F\), the summed trace satisfies
\[
             \mathrm t(F^{qj})\equiv \mathrm t(F^j)
                                   \pmod{q^{1+v_q(j)}} .          \tag{2}
\]
This holds at every prime in the limit and fails at \(q=p\) on the designated generator at a finite stage.

Every evaluation, including the limit, has \(T\) square injective, \(D\) injective and \(0<\lambda I\le P\le K I\) for common constants.
The three types of fields in E2 (2) for the output row satisfy E2 (3) and (4) simultaneously.
Writing \(\xi_{p,N}=p^{-N-2},\ \xi_\infty=0\), there is a uniform estimate for large \(s\),
\[
 \left|\psi(s)-\frac{\pi^2}{6s^2}\right|
         \le C\left(s^{-5/2}\sqrt{\log s}+\xi\right).               \tag{3}
\]
The term \(\xi\) in the error is needed only in the upper bound.
Moreover, for some \(\gamma>0\) and \(c_p>0\), for all sufficiently large \(s\) depending on \(p\),
\[
         \psi_{p,N}(s)\ge c_p\,\xi_{p,N}\,s^{-1+\gamma}.            \tag{4}
\]
Thus every finite stage has infinite integral and the limit has finite integral.

### Uniform data and the two endpoints

Identify the coefficient sets by any bijections respecting increasing marked balls.
For a field \(X_s\) in (1), let \(x_s=X_s\delta_e\), using Euclidean norms at each site.
Then, uniformly on **all** \(s\ge0\), the lists
\[
           x_s/\|x_s\|_2^\theta
\]
converge in \(\ell^2\) for each fixed \(0\le\theta<1\).
For \(\theta=1\) they converge in each \(\ell^u,\ 2<u\le\infty\).
All three fields are nonzero at every finite scale in every model.
The same assertions hold with fixed marked left and right translations, inversion of the site and complex conjugation.

For \(k\ge2\) multiply \(k\) such lists at a common site by a fixed bounded multilinear map between finite dimensional spaces.
The scales, columns and indicated site operations may be different in every slot.
There is uniform convergence over the entire scale tuple in the following norms.

* With all exponents \(\theta<1\), use \(\ell^1\).
* Allowing full normalization, use \(\ell^u\) for \(1\le u\le\infty\) with \(ku>2\).

There is also uniform convergence of the following sums of fully normalized products.
Take any fixed finite graph as in [E1 v2](Yin_C_E0001_v2.md#definition-of-the-graph-sums-and-their-integer-comparison).
At each edge \((v,w)\) use at least two factors at \(x_v^{-1}x_w\) with the fixed operations just described.
Allow fixed multilinear contractions of the entire product, and sum over all labels, with some vertices fixed at marked words.
Adjoin a vertex joined by one edge to each fixed vertex.
Require this enlarged graph to be connected and each original edge to lie on a cycle there.
The result includes arbitrary finite windows by finite sums, returns of products of two or more walks, and the box
\[
                  \sum_g p_{z_s}(g)p_{z_t}(g) .                   \tag{5}
\]
The probabilities use the [normalization of E2](Yin_C_E0002_v1.md#definition-of-the-normalized-coefficient-products).

Both excluded endpoints, \(\ell^2\) for one fully normalized coefficient list and \(\ell^1\) for a pair, fail already for the scalar resolvent.
In fact write
\[
      C(s,t)=\frac{\tau(U_s U_t)}{\|U_s\|_2\|U_t\|_2}.
\]
For every fixed \(b>1\),
\[
 \lim_{s\rightarrow\infty} C_\infty(s,bs)=b^{-1},\qquad
 \limsup_{s\rightarrow\infty} C_{p,N}(s,bs)\ \ge\ b^{-1/2}.          \tag{6}
\]
The second inequality holds for every positive injective contraction with divergent integral in any finite tracial probability space.

## Argument

### Combining the two spectral scales

Take the fixed square word matrix \(B\) of [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) and
\[
           Y=1-(1-x_0)U\quad\text{over}\quad
           W=\mathbb Z\wr\mathbb Z
\]
from [C2170 v2, part 2](Yin_C_A2170_v2.md#statement).
On the direct product of the corresponding marked group of C2179 with \(W\), form
\[
                     A=(B/h)\oplus (Y/3)\oplus I,
\]
padding to a power of two \(n\), with a fixed positive integer \(h\) bounding the coefficient sum of \(B\).
Then \(A\) is a contraction and is injective at every stage, including the limit.
Let \(\mathrm t\) sum the regular trace along the diagonal, and set
\(F_A(v)=\mathrm t\mathbf1_{[0,v]}(A^*A)\).
Choose a common \(v\in(0,1)\) small and \(N_0\) large so that \(F_A(v)\le1/2\).
Indeed the \(Y\) contribution tends to zero by injectivity and the \(B\) contribution is at most \(C(h\sqrt v)^{1/16}+C\xi\) by C2179 (2) when \(h\sqrt v\le1\).

Pass to the free product with a free group of rank two.
Adjoin the last column of the unitary \(W_n\) in [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis).
By [C1699 (1)–(2)](Yin_C_A1699_v1.md#statement) with one new column, cutoff \(\sqrt v\) and margin \(1/2\), the row has common Gram bounds \(aI,2I\) with \(a>0\).
Its last kernel projection entry \(D_0\) is injective and
\[
          F_A(au)\ \le\ \tau\mathbf1_{[0,u]}(D_0)\
                       \le\ F_A(2u) \qquad(0\le u<1).             \tag{7}
\]
Multiply the row on the left by \(W_n^*\).
The last column is now constant, the square part is injective and the projection is unchanged.
The dyadic size gives common rational coefficients.
Apply [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) to this row, using the given \(\epsilon\) and its same auxiliary markings at every stage.
This yields the asserted integral rows with all the spatial estimates.
The final \(D\) has exactly the law in (7).

The product with \(W\) and the free products preserve agreement on every fixed list of words by projecting to factors and reducing alternating words, respectively.
All words in a reduction to be tested within an original factor have length at most the initial length.
C2179 supplies the original agreement, torsion assertion and marked letter of order \(p\).
The restricted wreath group \(W\) is torsion-free by projection to its infinite cyclic shift followed by restriction to the direct sum of cyclic groups.
A cyclically reduced free product word with at least two syllables has powers of unbounded length.
This proves the group assertions.

For (2) we use the cyclic count in [C2274](Yin_C_A2274_v1.md#passing-to-two-letters), which needs only absence of elements of order \(q\).
A primitive cyclic string of labeled matrix entries of length \(d\mid qj\), with matching matrix indices, coefficient product \(a'\) and group product \(g\), contributes \(d(a')^{qj/d}\) precisely for \(g^{qj/d}=1\).
If \(d\nmid j\), \(q^{1+v_q(j)}\) divides \(d\).
Otherwise the return condition agrees at lengths \(qj,j\), and \((a')^{qj/d}-(a')^{j/d}\) is divisible by \(q^{1+v_q(j/d)}\), by Fermat's congruence and successive \(q\)-th powers.
At \(j=1,q=p\) the marked element of order \(p\) has traces zero and one.

### Why the leading constant is unchanged

Write \(H_A(s)=\mathrm t(1+e^s A^*A)^{-1}\).
Integrating the distribution functions in (7) against \(e^s(1+e^s u)^{-2}\,du\) gives
\[
           H_A(s-\log a)-\frac{n}{1+e^s}
                      \le\psi(s)\le H_A(s-\log 2).
\]
Above \(u=1\) the upper bound holds since \(A\) is a contraction, and the discarded lower integral costs at most the indicated error.
In the **summed** trace each diagonal block contributes with coefficient one.

For the \(Y\) block the comparison short row \([Y\ 1]\) has last projection entry \(YY^*/(1+YY^*)\) between \(YY^*/10\) and \(YY^*\).
The laws of \(YY^*\) and \(Y^*Y\) agree by traciality.
Consequently the contribution of \(Y/3\) lies between the resolvent traces of that row at two fixed shifts of \(s\).
[C2170 v2 (4)](Yin_C_A2170_v2.md#statement) gives the same leading term and error in (3) after either shift, since changing \(s\) by a constant changes \(s^{-2}\) by \(O(s^{-3})\).

For the \(B\) block split at \(|B|=h e^{-s/4}\).
The mass below the cutoff is \(O(e^{-s/64}+\xi)\) by C2179 (2).
Above it the integrand is at most \(e^{-s/2}\).
The identity blocks give \(O(e^{-s})\).
This proves (3), including the better lower estimate obtained by retaining just the wreath contribution and subtracting the discarded integral.
C2179 (1) at \(t=s/2-\log(h\sqrt a)\) gives the additional lower bound (4) by (7) at \(u=e^{-s}\), where the resolvent on the lower spectral interval is at least \(1/2\).

### Comparing the fields

On any compact \(s\)-interval, the three columns are approximable in operator norm uniformly in the models by finite word polynomials with coefficients continuous in \(s\).
First approximate \(P^{-1}\) on the common spectral interval, and use the resolvent formula in (1), approximating the scalar resolvent uniformly for \(0\le D\le1\) and bounded \(c\).
For instance truncate the geometric series in \(c(1-D)/(1+c)\) and then approximate the occurrences of \(P^{-1}\) in that polynomial.
The approximants agree as coefficient lists on increasing balls, including fixed site operations.
The corresponding trace square norms and full lists in \(\ell^2\) thus converge uniformly on compact intervals.

Write \(X_s=H U_s\) with \(H=1,P^{-1}E\) or \(T^*P^{-1}E\).
The operators \(H\) are uniformly bounded, and
\[
  E^* z_s=(1-D)U_s,\qquad
  (T^*P^{-1}E)^*(T^*P^{-1}E)=D(1-D).
\]
The lower estimate in (3) implies \(D\ne1\) in every model.
Together with injectivity this proves nonvanishing of all three columns.
Thus compact convergence holds with any of the stated normalizations.

The norm \(\|X_s\|_2\) decreases to zero in each model, by the trace formula \(\tau(H^*H U_s^2)\) for its square.
Fixing a sufficiently late scale in the limit and then using compact convergence gives uniform smallness on the entire remaining half-line for all sufficiently late models.
This proves the assertion for \(\theta<1\).

For full normalization the opposite monotonicity of \(c\|X_s\|_2\) is useful.
This quantity increases without bound in the limit model.
Indeed \(\tau D^{-1}=\infty\) there by (3), since otherwise \(\psi(s)\le e^{-s}\tau D^{-1}\).
For the residual the limiting square is \(\tau((1-D)/D)\) by monotone convergence.
For \(U_s\) it is \(\tau D^{-2}\), and for \(z_s\) use the lower bound \(K^{-1}\tau((1-D)^2 D^{-2})\) for the limit of the squares.
The same compact-interval argument therefore gives arbitrarily large common lower bounds on \(c\|X_s\|_2\) at sufficiently large scales in all sufficiently late models.

Writing \(\pi=\mathbf1_{[0,\delta]}(D)\), we have
\[
       \sqrt{\alpha_{X_s}}
         \le \sqrt{\tau\pi}+\frac{\|H\|}{c\delta\|X_s\|_2}.
\]
Use Cauchy–Schwarz on the first piece of \(\tau|X_s|\), and
\(\||X_s|(1-\pi)\|_2=\|X_s(1-\pi)\|_2\le\|H\|/(c\delta)\)
on the second.
The trace of \(\pi\) can be made arbitrarily small in the limit and all sufficiently late models by fixing \(\delta>0\) small, since it is at most \(2\psi(\log(1/\delta))\).
Then take the scale sufficiently large.
The normalized coefficient lists have supremum norm at most \(\sqrt{\alpha_{X_s}}\) and square norm one.
Their \(\ell^u\) norms tend uniformly to zero in this joint tail for every \(u>2\), by bounding the extra powers by the supremum.
This and compact convergence prove the single-list assertions.

### Products and sums

For the common-site products telescope and use Hölder with each factor in \(\ell^{ku}\), or in \(\ell^k\) for the first assertion.
Uniform boundedness is immediate since each unnormalized factor has bounded square norm and \(\theta\le1\).

For the graph statement take norms in each factor.
Each original edge has a weight on the group of sum at most one by Cauchy–Schwarz as in E2 (1).
Pin the added vertex at the identity, using the point constraints as edges to it of mass one.
Keeping only a spanning tree and summing leaves first bounds the sum by one, apart from the fixed contraction norm.
Any specified original edge can be left out of such a tree.
If any one scale is sufficiently large, omit its edge and retain the extra bound by the supremum of that factor, uniformly small as just proved.
On a compact box of scales all coefficient lists can be truncated to fixed balls with arbitrarily small square norm error uniformly for sufficiently late models, by the polynomial approximation.
Every edge containing an error in the expansion has small \(\ell^1\) norm of the product of factor norms by Cauchy–Schwarz.
More explicitly, when a factor is replaced by its error, keep its edge outside the tree and bound the whole error edge by the supremum of its product of norms, at most its \(\ell^1\) sum.
With the truncations, the tree constraints force all labels into a fixed ball around the marked pins.
Word agreement there and compact convergence prove the claim.
For (5) take two parallel edges between a pinned vertex and a free one.
For norms squared the corresponding inner products are contractions with conjugates.

### The critical pair

For \(t>s\), direct multiplication gives
\[
           \tau(U_s U_t)
                 =\frac{\psi(t)-e^{s-t}\psi(s)}{1-e^{s-t}}.
\]
At the limit \(\psi(s+1)/\psi(s)\rightarrow1\) by (3).
Since \(\tau(U_sU_{s+1})\le\tau U_s^2\le\psi(s)\), the middle term is asymptotic to \(\psi(s)\).
The displayed formula at \(t=bs\) and (3) now give \(C_\infty(s,bs)\rightarrow b^{-1}\).

For a divergent profile we necessarily have
\(\limsup_{s\rightarrow\infty}\psi(bs)/\psi(s)\ge1/b\).
An eventual upper bound \(q<1/b\) on this ratio would make the integrals on successive intervals \([b^j s_0,b^{j+1}s_0]\) bounded by a constant times \((bq)^j\), using monotonicity.
Along a sequence on which the ratio approaches its upper limit, use \(\tau U_s^2\le\psi(s)\) and the displayed identity to get the second part of (6).

In the regular representation \(C(s,t)\) is the inner product of the two fully normalized lists.
It is also the sum of their sitewise product with one factor conjugated.
Under any common identification of the sites, the uniform difference of the two correlations is at most twice the uniform square-norm distance of the lists and at most the uniform \(\ell^1\) distance of the mixed products.
Equation (6) bounds this difference from below by \(b^{-1/2}-b^{-1}\), independently of the stage.
This proves both endpoint failures.

## Current assessment

[Selected decision](#decision-reviewed-wreath-limit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:04 |
| status | open |
| reason | The uniform template, the norm comparisons at all scales and the two endpoint failures await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common template, prime tests, wreath asymptotics, all-scale fields, graph sums and sharp norm endpoints. |
| argument | [Argument](#argument) | One free column after adding the wreath block, spectral transfer, uniform approximation and the dilation correlation. |
| dependency | [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Integral row change, preservation of the scalar law, coefficient caps and spatial estimates. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Uniformly marked divergent input, word tests, torsion, injectivity and estimates (1) and (2). |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Injective signed wreath, its short row and resolvent asymptotic (4). |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Dyadic rational unitary with a fixed word formula. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Projection comparison (1) and one-column lower bound (2). |
| dependency | [C2274](Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) | The proof of (2) uses only absence of torsion of the specified prime order. |

### Decision reviewed-wreath-limit

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:10 |
| status | proved |
| reason | The independent review verifies the common spectral gap, the leading term in summed trace, all-scale convergence and the obstruction at both excluded exponents. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common template, prime tests, wreath asymptotics, all-scale fields, graph sums and sharp norm endpoints. |
| argument | [Argument](#argument) | One free column after adding the wreath block, spectral transfer, uniform approximation and the dilation correlation. |
| dependency | [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Integral row change, preservation of the scalar law, coefficient caps and spatial estimates. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Uniformly marked divergent input, word tests, torsion, injectivity and estimates (1) and (2). |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Injective signed wreath, its short row and resolvent asymptotic (4). |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Dyadic rational unitary with a fixed word formula. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Projection comparison (1) and one-column lower bound (2). |
| dependency | [C2274](Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) | The proof of (2) uses only absence of torsion of the specified prime order. |
| review | [R3](../audits/reviews/Yin_R_E0003_v1.md#finding) | Independent inspection of the full construction and convergence argument, including every direct dependency at use. |
