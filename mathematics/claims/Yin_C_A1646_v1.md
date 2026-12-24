---
author: Yin
---
# An entropy gap for a projection of nonintegral trace on a torsion-free group

A projection in a matrix algebra over a group von Neumann algebra defines a stationary determinantal process.
For trace at distance \(a\) from the integers, the sum of the conditional entropies at the roots is at least \(-a\log a\).
Torsion-freeness adds an absolute positive multiple of \(a\), independent of the number of types.
For a cyclic group of order \(k\ge2\) the rank one averaging projection attains the first bound with \(a=1/k\).

I developed the gap for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1632](Yin_C_A1632_v1.md#projection-sampling) and a product set argument on the translates of one projected coordinate.
The gap is proportional to the distance even as that distance decreases to zero.

## Statement

Let \(P\) be an orthogonal projection in \(M_n(\mathcal N(G))\) for a countable group \(G\).
Use the summed group trace \(\mathrm t\), also writing \(\mathrm t\) for its extension by expectation on stationary fields.
Let \(h(P)\) be the [entropy of the determinantal sample of \(P\)](Yin_C_A1631_v1.md#law-order-and-pattern-matrix) using independent uniform priorities and trivial original background.
Set
\[
       a=\operatorname{dist}(\mathrm t(P),\mathbb Z),\qquad
       f(t)=-t\log t,\qquad f(0)=0,\qquad \delta=10^{-6}.
\]
Then \(h(P)\ge f(a)\), and for torsion-free \(G\),
\[
                     \boxed{\quad h(P)\ge f(a)+\delta a.\quad}      \tag{1}
\]
In particular if \(T\) is an integral group-ring matrix satisfying the [cutting hypothesis of C1645](Yin_C_A1645_v1.md#graph-and-determinant) on a torsion-free group, its omitted-zero logarithm satisfies
\[
             \mathcal P(T)\ge f(a)+\delta a,\qquad
             a=\operatorname{dist}(r(T),\mathbb Z),                 \tag{2}
\]
where \(r(T)\) is its trace rank.
Thus under that hypothesis a zero logarithm forces integral rank.
The entropy statement (1) needs no graph hypothesis or group approximation.

## Argument

### Concentration on one type

Suppose \(a>0\).
Complement \(P\) if necessary so that its trace is \(k+a\) with \(k\) integral.
This preserves the entropy by the complementary determinantal law.
Order the root diagonals \(p_i\) decreasingly and write
\[
        p=p_{k+1},\qquad c=\sum_{i\le k}(1-p_i),\qquad
        b=\sum_{i>k+1}p_i,\qquad p+b=a+c .
\]
Let \(E\) be the diagonal selection with determinantal kernel \(P\).
By [C1632 (1)](Yin_C_A1632_v1.md#projection-sampling),
\[
            h(P)=-\mathrm t_E\log(EPE)
                   \ \ge\ S_0:=\sum_i f(p_i)\ \ge\ f(a).           \tag{3}
\]
The trace is restricted to \(E\), and the first inequality applies scalar Jensen at each chosen site.
For the second, the vector consisting of \(k\) ones, \(a\) and zeros majorizes the diagonals.
Indeed moving mass from a smaller to a larger entry until one reaches a boundary decreases the sum of any concave function.
Applying this also to \(f(x)+x^2/2\), concave on the unit interval, gives
\[
  2(S_0-f(a))\ge k+a^2-\sum_i p_i^2\ge (1-a)c+ab .
\]
For the last inequality bound \(p_i^2\) by \((1+p)p_i-p\) on the first \(k\) entries and by \(p p_i\) elsewhere.

Assume \(S_0<f(a)+\delta a\), so \(c\le4\delta a\).
The entropy sum on entries from \(k+1\) onwards is at least
\[
          f(a+c)+(a+c)\log((a+c)/p)
                         \ge f(a)-c+b
\]
since their maximum is \(p\), \(f'\ge-1\) and \(-\log u\ge1-u\).
It follows that
\[
      b\le5\delta a,\qquad (1-5\delta)a\le p\le(1+4\delta)a.          \tag{4}
\]

### Correlations of one orbit

Let \(S\) be the compression of \(P\) to type \(k+1\), writing \(o\) for the identity on this copy of \(G\).
Its diagonal is \(p\) and \(0\le S\le1\).
Since \(P^2=P\), the mass outside this type in the chosen root column is
\[
             p-\sum_g |S_{go}|^2\le
                        \sum_{i\ne k+1}p_i(1-p_i)\le b+c.            \tag{5}
\]
Indeed the total squared entries going from one type to another equal the reverse total by adjunction and translation, and each other type has at most \(p_i-p_i^2\) available after its own diagonal.

Put \(u_g=|S_{go}|^2/p^2\).
This is the squared absolute inner product of the normalized projected root vector and its translate by \(g\).
In particular \(u_o=1\), \(u_{g^{-1}}=u_g\), and \(\sum u_g\le1/p\).
Let \(A=\{g:u_g\ge1-1/32\}\).
The distance \(\sqrt{1-u_g}\) is the Hilbert–Schmidt distance of the two rank one projections divided by \(\sqrt2\).
The triangle inequality and translation invariance give \(u_g\ge7/8\) on \(A^2\).

Now assume \(G\) torsion-free.
We give the intersection argument for the symmetric case of [Freiman, §2, Theorem (a)](../audits/literature/Fre12/readme.md#unaudited-discovery-overview).
If the finite symmetric set \(A\) has more than one element, then \(|A^2|\ge3|A|/2\).
Otherwise any \(x,y\in A\) give \(|xA\cap yA|>|A|/2\) since the union is in \(A^2\).
Consequently \(|A\cap gA|>|A|/2\) for every \(g\in A^2\).
For \(g,h\in A^2\) this gives \(gA\cap hA\ne\varnothing\), so \(g^{-1}h\in A^2\).
The resulting nontrivial finite subgroup is impossible.
It follows that \(|A|\le16/(21p)\) by summing \(u_g\) on \(A^2\).
The same bound holds when \(A\) is a singleton by (4).
We obtain
\[
  \sum_{g\notin A}|S_{go}|^2
       \ge p-b-c-16p/21\ge p/5,\qquad
  \sum_g |S_{go}|^2(1-u_g)\ge p/160.                               \tag{6}
\]

### A normalized sampled Gram matrix

Use \(D\) for the restriction of \(E\) to this type, with determinantal kernel \(S\), and set \(B=DSD/p\) on \(D\).
The root contribution of this type to (3) is at least
\[
             f(p)+\mathrm t_D\phi(B),\qquad \phi(t)=t-1-\log t .
\]
Indeed the diagonal of \(-\log(EPE)\) on that selected site is at least the corresponding one for \(-\log(DSD)\) after compression.
This follows by integrating the inverse comparison for positive shifts, since the inverse quadratic form of the compression takes a supremum over fewer vectors.
One can first add a positive regularization and then pass to the limit.
Also \(\mathrm t_D B=p=\mathrm t_D I_D\) by the one-site probability.
By the pair probabilities \(p^2-|S_{go}|^2\) at distinct sites,
\[
              \mathrm t_D(B-I_D)^2
                  =\sum_g |S_{go}|^2(1-u_g)\ge p/160.             \tag{7}
\]

We claim the uniform third moment bound \(\mathrm t_D B^3\le5p\).
Condition on selecting \(o\) and put \(v=S\delta_o\).
Off the root the conditional determinantal kernel is the restriction of \(K=S-vv^*/p\), by the Schur complement of each inclusion determinant.
Thus all other conditional means are at most \(p\), and the conditional covariance matrix of the bits is at most \(p I\).
Indeed on any finite set off the root the covariance is the diagonal matrix of \(K_{gg}\) minus the positive matrix with entries \(|K_{gh}|^2\), positive by the tensor product Gram formula.
The root bit is constant.
Now \(\|v\|^2\le p\), and under this conditioning
\[
    \left\|S^{1/2}\mathbb E[Dv\mid o\in D]\right\|\le2p^{3/2}.
\]
The root component before multiplication by \(S^{1/2}\) is \(p\delta_o\), and the rest has norm at most \(p\|v\|\).
The expected squared norm of the centered part after multiplication by \(S^{1/2}\) is at most
\[
             p\sum_g |v_g|^2 S_{gg}\le p^3
\]
by the covariance bound, first for finite truncations and then by norm convergence with uniform bounds.
This proves the claim since
\[
         \mathrm t_D B^3
              = p\,p^{-3}\mathbb E[\|S^{1/2}D v\|^2\mid o\in D].
\]

Integrating \(1-1/t\) from one gives \(\phi(t)\ge(t-1)^2/(2(1+t))\) for \(t>0\).
Cauchy–Schwarz in the spectral measure, (7) and
\[
          \mathrm t_D((B-I_D)^2(B+I_D))
                      \le \mathrm t_D B^3+p\le6p
\]
yield
\[
         \mathrm t_D\phi(B)\ge\frac{(p/160)^2}{12p}
                             >\delta a
\]
by (4).
The other root types retain their original bounds in (3).
This proves (1), and [C1645 (1)](Yin_C_A1645_v1.md#graph-and-determinant) applied with the two supports of equal trace gives (2).

Finally on a cyclic group of order \(k\) the averaging projection selects exactly one uniform site by the first two inclusion probabilities.
The entropy sum divided by the group order, equivalently \(h(P)\) for its single type by stationarity and the finite entropy chain rule, is \((\log k)/k\).
This gives the stated equality without torsion-freeness.

## Current assessment

[Selected decision](#decision-reviewed-entropy-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:52 |
| status | open |
| reason | The constant, the single-type argument and the use of torsion-freeness await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute linear improvement to the entropy bound for distance from the integers in the torsion-free case and the determinant consequence. |
| argument | [Argument](#argument) | Concentration on one type, the product set of highly correlated translates, a third moment bound and the cyclic example. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction and its entropy identity. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite inclusion probabilities and complementary law. |
| dependency | [C1645](Yin_C_A1645_v1.md#decision-reviewed-graph-cuts) | Passage to the logarithm under the cutting hypothesis. |

### Decision reviewed-entropy-gap

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:57 |
| status | proved |
| reason | I accept the proof after independent inspection of the constants, the product set and the normalized moment bounds. I added the attribution to Freiman requested in the review, keeping the local proof unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Absolute linear improvement to the entropy bound for distance from the integers in the torsion-free case and the determinant consequence. |
| argument | [Argument](#argument) | Concentration on one type, the product set of highly correlated translates, a third moment bound and the cyclic example. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction and its entropy identity. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite inclusion probabilities and complementary law. |
| dependency | [C1645](Yin_C_A1645_v1.md#decision-reviewed-graph-cuts) | Passage to the logarithm under the cutting hypothesis. |
| review | [R1606](../audits/reviews/Yin_R_A1606_v1.md#finding) | Independent inspection of the full statement and proof, including both applications and the small product set attribution. |
