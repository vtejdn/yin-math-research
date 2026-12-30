---
author: Yin
---

# Periodic lines from a real polynomial with norm close to two

The hypothesis on the polynomial value in [C2440](Yin_C_A2440_v1.md#statement) includes integrality.
I investigated real polynomials on 30 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route).
Here the polynomial can have arbitrary real lower coefficients.
Two tests on shortest walks allow a fixed excess over two, independent of the degree and the matrix size.
The resulting periodic polynomials can differ between lines.
The distinction between them is respected by every commuting group matrix.

## Statement

Take a discrete group \(G\) and a selfadjoint \(A\in M_k(\mathbb ZG)\) acting by left convolution.
Form the undirected graph on the standard basis vectors indexed by \(\{1,\ldots,k\}\times G\).
Join different vertices \(x,y\) when the matrix element \(A_{xy}\ne0\).
Use graph distance, ignoring the diagonal.
Suppose \(d\ge1\) and on the infinite components
\[
        (A^m)_{xy}\ne0\quad\text{whenever }\operatorname{dist}(x,y)=m,
                                   \qquad m=d,2d .                    \tag{1}
\]
In particular this holds if the signs of the basis vectors can be chosen to make all off-diagonal entries nonnegative there.
Only shortest walks contribute in (1).

Suppose some real polynomial \(P\) of degree \(d\) with leading coefficient \(a\) satisfies \(|a|\ge1\) and
\[
                  \|P(A)\|<\sqrt{2+\frac{\sqrt{65}}4}.                 \tag{2}
\]
Every infinite component is a two-sided infinite path with edge weights of absolute value one.
Its diagonal sequence is periodic of period dividing \(d\).
If there is any infinite component, necessarily \(\|P(A)\|\ge2|a|\).
If the norm is exactly two and an infinite component occurs, then \(|a|=1\) and \(P/a\) is the same monic integral polynomial on every infinite component, given by (3) below.

On a path, choose signs making the edges positive and write \(v_i\) for the diagonal at site \(i\in\mathbb Z\).
With \(S e_i=e_{i+1}\) its shift, one has
\[
 Q(t)=\operatorname{Tr}\left(
     \begin{pmatrix}t-v_d&-1\\1&0\end{pmatrix}\cdots
     \begin{pmatrix}t-v_1&-1\\1&0\end{pmatrix}\right),\qquad
                  Q(A)=S^d+S^{-d}\quad\text{on that path}.            \tag{3}
\]
This is the unique monic polynomial of degree \(d\) with operator norm at most two on that path.
Group the coordinate indices by \(Q\), with one further part for all finite components.
Every matrix in \(M_k(\mathbb CG)\) commuting with \(A\) preserves the corresponding coordinate blocks in both directions.

### Commuting families

Let \(A_1,\ldots,A_s\) be commuting selfadjoint matrices in \(M_k(\mathbb ZG)\), each satisfying (1)–(2) with its own degree and polynomial.
Use the regular trace summed on matrix diagonals.
After a common partition into coordinate blocks, each input on each block has a nonconstant monic integral polynomial taking an integral value of norm at most two.
Consequently the following conclusions hold.

* For any sofic group \(J\), the logarithmic determinant omitting zero is nonnegative on every rectangular matrix polynomial over \(\mathbb ZJ\) in the \(A_i\), with independent coefficients acting by multiples of the identity over \(G\times J\).
* For a finite-rank free group \(F\), use expressions as in [C2440](Yin_C_A2440_v1.md#statement) over \(G\times F\), allowing complex scalars, the whole inputs, independent free letters, arithmetic, adjoints, generalized inverses and actual square inverses.
  Every scalar entry belongs to the division closure of \(\mathbb C[G\times F]\) in the affiliated algebra.
  For torsion-free \(G\) each such expression \(Y\) has integer rank and
  \[
      \mathrm t\,\mathbf1_{(0,u]}(|Y|)+
      \mathrm t\,\mathbf1_{[1/u,\infty)}(|Y|)\le C u^\beta
                         \qquad(0<u\le1),                            \tag{4}
  \]
  uniformly for fixed \(k\), degrees, upper bounds on \(\|A_i\|\), and expression with fixed scalar inputs.
  In particular one may fix the real polynomials in (2) instead of separately bounding the operator norms.

These assertions concern [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and the division-closure tests of [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The hypotheses allow arbitrary relations in the group and cancellation away from the two distances in (1).

## Argument

### Testing a diagonal entry along a geodesic

Every infinite component contains a two-sided infinite geodesic.
The graph is locally finite by finite support.
Within a component the right translations preserving the component have at most \(k\) orbits of vertices.
Indeed two sites with the same coordinate index in that component are related by a right translation, which then preserves the component.
Take geodesic segments of arbitrarily large length, translate their middle vertices to a fixed finite set and pass to a diagonal subsequence on successive finite balls.

Divide the polynomial by \(a\), writing \(p=P/a\) and \(B=p(A)\).
Then \(p\) is real monic and \(\|B\|\) satisfies the same strict bound as (2).
Write \((x_i)_{i\in\mathbb Z}\) for a geodesic in an infinite component.
Whenever \(\operatorname{dist}(x,y)=d\), \(B_{xy}=(A^d)_{xy}\), of absolute value at least one by (1).
Likewise the matrix elements of \(B^2\) at distance \(2d\) have absolute value at least one.
They vanish at all greater distances.

Compress \(B^2\) to the vertices \(x_{2di}\) and change signs along this subsequence to make the two successive off-diagonals positive.
This is a tridiagonal matrix with edges at least one and diagonals at least two by the two points \(x_{2di\pm d}\).
At \(i=0\) put \(s=\|B e_{x_0}\|^2-2\ge0\).
Testing nonnegative vectors on this line yields
\[
                        \|B\|^2\ge 2+\sqrt{4+s^2}.                   \tag{5}
\]
Indeed for \(s>0\), use \(u_i=r^{|i|}\) with \(r=(\sqrt{4+s^2}-s)/2\in(0,1)\).
This is an eigenvector at the displayed value for unit edges and diagonal two with the sole increase \(s\) at zero, since \(r^{-1}-r=s\).
For \(s=0\) use constant vectors on increasing intervals.
The same proof works with any choice of origin.

Consequently \(\|P(A)\|\ge2|a|\) and at every vertex of the geodesic
\[
                  0\le\|B e_{x_i}\|^2-2<1/4 .                       \tag{6}
\]
The sphere of radius \(d\) there consists of exactly the two indicated sites, with both matrix elements of absolute value one.
A third site or a larger absolute integer would violate (6).
No vertex outside this geodesic can be adjacent to it.
Such a vertex would have distance one to some \(x_i\) and unbounded distances to the \(x_j\) in the positive direction, with successive differences at most one.
It would therefore have distance exactly \(d\) to some \(x_j\).
This contradiction and connectivity give the asserted path.

### The diagonal and the polynomial of a path

On the path the distance-\(d\) entries are products of \(d\) nonzero integer weights.
Thus each edge has absolute weight one.
Choose the signs of successive basis vectors to make those weights one.
Writing \(p(t)=t^d+c t^{d-1}+\cdots\), the entry from \(i\) to \(i+d-1\) is
\[
                         c+\sum_{j=i}^{i+d-1} v_j .
\]
In a walk of length \(d\) to this site there is one stay and no backward step.
The formula also holds for \(d=1\), using the identity term for the constant.
By (6) the entry has absolute value strictly below \(1/2\), because the two distance-\(d\) entries already contribute two.
All the sums are integers in one open interval of length one, so they agree.
Subtracting successive sums gives \(v_{i+d}=v_i\).

The recurrence \(e_{i+1}=(A-v_i I)e_i-e_{i-1}\) implements one transfer matrix of (3).
The product of \(d\) transfers from \(i\) has determinant one over the commutative polynomial ring and trace \(Q(A)\) by cyclicity and periodicity.
Applied to the pair \((e_i,e_{i-1})^{\mathsf T}\), the product shifts by \(d\) and its inverse shifts by \(-d\), again by periodicity.
Their sum is the trace times the two-dimensional identity.
This proves (3), including monicity and integrality by expansion of the trace.
The norm of the resulting sum of shifts is two by testing long intervals.

For any real monic degree \(d\) polynomial \(q\) of norm at most two on this path, (5) with \(q(A)\) forces the corresponding \(s\) to vanish at every vertex.
The distance-\(d\) entries already exhaust the squared column norm, so \(q(A)=Q(A)\).
No nonzero polynomial can vanish on the path operator, by the nonzero outermost entry of its leading power.
This proves uniqueness, which also makes \(Q\) independent of the starting point and orientation.
If one allows complex monic polynomials in the uniqueness assertion, apply the real result to the coefficientwise real part and use the same squared column norm bound to force the imaginary part to vanish.

### Intertwiners between components

For one infinite path operator \(J\) after the change of signs, every nonzero vector \(v\) of finite support has
\[
       \overline{\operatorname{span}}\{S^{md}J^j v:
                                m\in\mathbb Z,\ 0\le j<d\}
                                      =\ell^2(\mathbb Z).             \tag{7}
\]
To see this, group the sites by residue modulo \(d\) and use the Laurent variable \(z\) for \(S^d\).
The periodic operator \(J\) becomes a \(d\)-square Laurent matrix.
Over \(\mathbb C(z)\) it satisfies \(Q(J)=(z+z^{-1})I\).
The polynomial \(Q(t)-z-z^{-1}\) is irreducible there.
Indeed \(z^2-Q(t)z+1\) is irreducible over \(\mathbb C(t)\) by its discriminant, since \(Q^2-4\) cannot be a rational square.
Such a square root would be polynomial and factoring the difference of the squares would make \(Q\) constant.
Primitivity in both variables now suffices, as in [C2498 (8)](Yin_C_A2498_v1.md#the-integral-coefficients).
Thus the first \(d\) iterates of the nonzero Laurent column \(v\) are independent over \(\mathbb C(z)\), since any shorter nonzero relation would be coprime to this annihilator.
The Laurent determinant is nonzero.
A vector orthogonal to the span in (7) would, by Fourier transformation, be orthogonal almost everywhere to all those columns, since all its inner products with the columns have vanishing Fourier coefficients.
The columns span except at finitely many points, proving (7).
In particular no nonzero polynomial in \(J\) can kill a nonzero finitely supported vector, since it commutes with the translations and would vanish on (7).

Take a component of a commuting group matrix between a source component of \(A\) and a target path \(J\).
This gives a bounded intertwiner \(T\) having finitely supported columns, also after changing signs.
If \(T\ne0\), take a nonzero column \(v\).
A finite source is impossible, since its characteristic polynomial would kill \(v\).
For a path source \(J'\) with polynomial \(Q'\), use \(\|Q'(J')\|\le2\) from (3).
The spectral projection of \(J\) on \(\{t:|Q'(t)|>2\}\) kills \(v\) by intertwining, using the bounded Borel functional calculus for selfadjoint operators.
It commutes with \(J\) and \(S^d\), so (7) forces this projection to vanish.
Uniqueness therefore gives \(Q'=Q\).
The adjoint deals with a finite target and infinite source.

Right translations identify components containing vertices with the same coordinate index, preserving the matrices and hence the indicated parts.
The partition is therefore a partition of the \(k\) coordinates.
On the finite part there are at most \(k\) types of finite components, so the product of their integer characteristic polynomials annihilates the restriction.
For torsion-free \(G\) any such finite component has at most \(k\) vertices.
A repeated index would give a nonidentity right translation preserving a finite nonempty set, forcing that group element to have finite order.

### The common partition

Every \(A_i\) respects the partition for every \(A_j\).
Take the common refinement and restrict the polynomials already obtained to its blocks.
The sign assertion now follows by [C2438 part 3](Yin_C_A2438_v1.md#decision-reviewed-finite-images) and additivity over the blocks.
The division closure, rank and tail assertions follow by [C2440](Yin_C_A2440_v1.md#decision-reviewed-root-choices), since all the operations, including the generalized inverse, respect this direct sum.
For torsion-free groups only finitely many output polynomials are needed under the stated bounds.
Indeed the diagonals on paths are integers bounded by the operator norm, and so are all entries of the finite components of size at most \(k\).
There are at most \(k\) blocks.
This gives uniformity in (4) by taking the smallest exponent and summing bounds over blocks.
For a fixed \(P\), (2) bounds the spectrum of the input by the compact real preimage of the corresponding closed interval.

## Current assessment

[Selected decision](#decision-reviewed-periodic-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:04 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, path and coordinate conclusions, uniqueness, sign, division closure, rank and uniform tails. |
| argument | [Argument](#argument) | Whole proof including (5)–(7), intertwining and the common refinement. |
| dependency | [C2438](Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Part 3 applied separately on the coordinate blocks for the logarithmic sign. |
| dependency | [C2440](Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Division closure, integer ranks and tail estimates on the refined blocks. |
| support | [C2498](Yin_C_A2498_v1.md#the-integral-coefficients) | Comparison with the irreducibility argument for a cosine variable, given directly in (7). |

### Decision reviewed-periodic-paths

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:11 |
| status | proved |
| reason | The tridiagonal estimate gives a strict quarter-unit bound on the defect and hence periodic diagonals. R2473 checks the proof including the common refinement. I verified the attribution of (3) in DKS10. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, path and coordinate conclusions, uniqueness, sign, division closure, rank and uniform tails. |
| argument | [Argument](#argument) | Whole proof including (5)–(7), intertwining and the common refinement. |
| dependency | [C2438](Yin_C_A2438_v1.md#decision-reviewed-finite-images) | Part 3 applied separately on the coordinate blocks for the logarithmic sign. |
| dependency | [C2440](Yin_C_A2440_v1.md#decision-reviewed-root-choices) | Division closure, integer ranks and tail estimates on the refined blocks. |
| support | [C2498](Yin_C_A2498_v1.md#the-integral-coefficients) | Comparison with the irreducibility argument for a cosine variable, given directly in (7). |
| support | [DKS10](../audits/literature/DKS10/readme.md#yin) | Theorem 3.1, equation (3.6) on p. 1949 with unit edges, for attribution of the periodic identity (3) proved here. |
| review | [R2473](../audits/reviews/Yin_R_A2473_v1.md#finding) | Independent inspection of the full statement and argument at the initial decision, including use of the stated interfaces. The requested citation for (3) is recorded here. |
