---
author: Yin
---

# First returns of planar contours and one cyclic conditional expectation

For [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract), test a scalar projection by following the oriented lines of an additive random walk on the square lattice.
The test retains the vertical translation and the lamps in both directions, extracting only the coefficient of horizontal displacement zero.

## Statement

The [scalar tests](../claims/Yin_C_A0403_v1.md#two-scalar-tests) need only an independent central coordinate.
Here the discarded shift acts on its own lamps, and the local permutation before taking the conditional expectation has almost surely only finite orbits.
For a nontrivial lamp projection, the displacement of its first return to a single column has infinite moment of order \(1/2\).
This gives a second way to obstruct membership using just the remaining shift.

Let \(H\) be a finitely generated discrete group and \(p\in\mathcal N(H)\) an orthogonal projection with trace \(\theta\).
Use the restricted wreath products
\[
  W=((H\times H)\wr\mathbb Z_x)\times((H\times H)\wr\mathbb Z_y),
 \qquad
  B=\left(\bigoplus_{\mathbb Z_x}(H\times H)\right)
     \times\left(\bigoplus_{\mathbb Z_y}(H\times H)\right).
\]
Write \(x,y\) for the shifts and \(L=B\rtimes\langle y\rangle\), \(K=B\rtimes\langle x\rangle\).
Set \(r=1/8\).
For the unitary \(c\in M_2(\mathcal N(W))\) below and the vertical state \(v\), put
\[
              X=E_L\big([(I-rc)^{-1}]_{v,v}\big).
\]
The conditional expectation \(E_L\) keeps the terms with zero \(x\)-height.
Then
\[
 X\in\operatorname{Reg}_{L^0(\mathcal N(W))}
       \left(\mathcal N(K)\rtimes_{\rm alg}\langle y\rangle\right)
 \quad\Longleftrightarrow\quad \theta\in\{0,1\}.                 \tag{1}
\]
The ring on the left is the \(*\)-regular closure of finite sums of powers of \(y\) with bounded coefficients in \(\mathcal N(K)\).
If \(p\) belongs to the rational division closure or complex regular closure for \(H\), the entries of the resolvent before expectation belong to the same kind of closure for \(W\).
Indeed the construction uses just the group shifts and products of lamp projections and their complements.
For the matrix inverse use [scalar Gram inversion](../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations), which works for either adjoint-closed ring.
The two wreath products and their direct product preserve torsion-freeness and amenability, by the subgroup products, unions and cyclic quotients in the [scalar case](Yin_C_A0403_v1.md#consequences-and-limits).

If \(0<\theta<1\), every orbit of the permutation in almost every lamp configuration is finite.
For the return from a vertical state to the next vertical state in its own column, let \(D\) denote the signed vertical displacement and \(T\) the positive return time.
With \(q=\theta(1-\theta)\) the following estimates hold for every integer \(N\ge1\).
\[
      \mathbb E\min(N,|D|)\ge
          \frac{2q}{\sqrt{1+6q}}\sqrt N,\qquad
             \mathbb E |D|^{1/2}=\mathbb E T^{1/2}=\infty .
\]
The bound on the displacement holds also for any stationary permutation satisfying the sign and fixed-point conditions specified [below](#return-to-a-column) with the same independent increments.
For each fixed finitely generated torsion-free \(H\), membership in (1) for every \(p\) from \(R_{\mathbb C}(H)\), the \(*\)-regular closure of \(\mathbb CH\) in \(L^0(\mathcal N(H))\), is equivalent to complex strong Atiyah on \(H\).
Here no integrality assumption is placed on either wreath product.
In particular, this gives a version in which the discarded coordinate need not centralize the lamps.

## Argument

### The local permutation

For each horizontal index \(i\) use the copies of \(p\) in the two lamps there and take their difference \(A_i\).
Write \(B_j\) for the corresponding differences at vertical indices \(j\).
Use \(A_i=x^{-i}A_0x^i,\ B_j=y^{-j}B_0y^j\).
These variables commute and have independent joint law, each taking values \(-1,0,1\) with respective probabilities \(q,1-2q,q\) for \(q=\theta(1-\theta)\).
This follows from the [product trace](../claims/Yin_C_A0164_v1.md#independent-projections-at-the-lamps).
In this law form two walks on the whole integer line by
\[
 S_0=T_0=0,\qquad S_{i+1}-S_i=A_i,\qquad T_{j+1}-T_j=B_j .
\]
Extend each by linear interpolation on unit intervals.
Set \(h(s,t)=S(s)+T(t)\) on the plane.

Take the horizontal and vertical lattice edges based at \((i,j)\), pointing east and north, as the two labels there.
The labels represent the midpoints of the underlying edges.
If the endpoint heights agree, fix that midpoint.
Otherwise it lies on a unique half-integer level of \(h\).
In each adjacent square that level follows a single straight segment through the midpoint because \(h\) is affine there and no vertex has half-integer height.
Within a square having both slopes nonzero there are two such segments at different levels.
Orient the segments with the higher side to the left, so the tangent in a square with lower left corner \((i,j)\) is a positive multiple of \((B_j,-A_i)\).
Across a vertical edge the nonzero horizontal component has the same sign on both adjacent squares, and the analogous fact holds across a horizontal edge.
Thus there is exactly one outgoing segment and one incoming segment at each active midpoint.
Move to the next midpoint on the outgoing segment.
This defines a permutation, since the incoming segment specifies the predecessor.

The rule is invariant under adding a global integer to the height.
Only the slopes in the two adjacent squares are needed to determine each move.
For states \(\alpha,\beta\in\{h,v\}\) let \(e_{\beta,\alpha,u,w}\) be the indicator that the move from state \(\alpha\) at \((0,0)\) ends at state \(\beta\) based at \((u,w)\).
Each is a sum of products of finitely many lamp projections and complements.
Only \(|u|,|w|\le1\) occur.
Define
\[
              c_{\beta,\alpha}=\sum_{u,w} x^u y^w e_{\beta,\alpha,u,w}.
\]
In the decomposition \(\ell^2(W)=\bigoplus_{i,j} x^i y^j\ell^2(B)\) these coefficients act by the corresponding decision at \((i,j)\) followed by translation.
Indeed the lamp term seen by the input at \((i,j)\) is its conjugate by \(x^{-i}y^{-j}\).
In the joint spectral representation of the lamps the multiplicity space is unchanged, as in the [coset model](../claims/Yin_C_A0402_v1.md#half-edges-and-the-return-to-the-identity).
The fiber permutation therefore gives a unitary \(c\).

### Finite contours

When \(q>0\), almost surely every fixed box lies strictly inside a lattice rectangle whose whole boundary has height exceeding any given positive integer.
To see this, expose finite prefixes of the four independent outward rays \(S_i,S_{-i},T_i,T_{-i}\), \(i\ge0\), starting with just their origins.
Choose an even integer \(M\) greater than four times the sum of the box radius, the target integer, one and the largest absolute height seen on any ray so far.
On each ray continue to the first hit of \(-M/2\) or \(M\).
The wait is finite almost surely, since \(2M\) consecutive positive increments suffice from any interior height and disjoint blocks give independent trials.
For a ray starting at \(s\) the chance of hitting \(M\) first is
\[
                          \frac{s+M/2}{3M/2}.
\]
Indeed the hitting probability satisfies the one-step recursion with probabilities \(q,1-2q,q\), which makes its successive differences constant, and the boundary values are \(0,1\).
Here \(|s|<M/4\), so the probability is at least \(1/6\).
Conditional on any of the countably many exact finite histories the unused increments are independent with the original law, as the history determines only the revealed prefixes.
This applies also after a failed trial if we retain the longer prefixes and choose a new \(M\) by the same rule.
The probability that the first \(k\) trials all fail is at most \((1-6^{-4})^k\).

On simultaneous success use the four hitting indices as the sides of a rectangle.
All four distances from the origin are at least \(M\), and each side has one summand equal to \(M\) and the other greater than \(-M/2\), including between vertices.
This proves the assertion simultaneously for all integer radii and targets by countability.
Every active midpoint now belongs to a finite orbit, since its level cannot leave such a rectangle with boundary above that level, and the rectangle contains only finitely many edge midpoints.
For \(q=0\) the permutation is the identity.

This argument adapts the rectangle idea in Pete, [arXiv:math/0507457v5](../literature/pdf/Pet08--arxiv-v5.pdf), equation (1.1) and Section 2, to walks that can have zero increments.
Section 7 on reprint page 30 discusses the related alternating biases.
Here the level lines run inside squares and the successive trials condition on the complete revealed prefixes.
No estimate on the diameter of a contour is needed.

### Return to a column

On the column with horizontal coordinate zero, let \(\sigma(j)\) be the index of the next vertical midpoint in this column reached from the vertical midpoint at \((0,j)\), and let \(n(j)\) be the positive number of steps to it.
The pair is defined almost surely and \(\sigma\) is a bijection of \(\mathbb Z\), because the return permutation on each finite orbit visits the selected subset in cyclic order.
The joint law is stationary under vertical translation, since moving the root adds only an integer to the reconstructed height and shifts the indices of the independent increments.
If \(B_j=0\) then \(\sigma(j)=j\).
If \(B_j\ne0\) then
\[
                             B_{\sigma(j)}=-B_j.                    \tag{2}
\]
In fact the crossing at index \(j\) points to the right for \(B_j=1\) and to the left for \(B_j=-1\).
The line cannot meet the column anywhere except at an active vertical midpoint, since \(S_0=0\) and the level is a half-integer.
Successive crossings exchange the two half-planes, proving (2).

The following bound holds for every jointly stationary permutation satisfying these sign and fixed-point conditions under the same marginal law of the independent \(B_j\).
For \(I=\{0,\ldots,N-1\}\), at least \(\left|\sum_{j\in I} B_j\right|\) indices in \(I\) must be sent outside \(I\), by injectivity and the shortage of images of the opposite sign.
For each fixed displacement \(d\), exactly \(\min(N,|d|)\) indices in \(I\) leave \(I\) upon translation by \(d\).
Taking expectations and using stationarity gives
\[
       \mathbb E\min(N,|\sigma(0)|)
             =\mathbb E\,\#\{j\in I:\sigma(j)\notin I\}
             \ge \mathbb E |T_N| .
\]
For \(q>0\) write \(v_0=2q\).
Independence gives \(\mathbb E T_N^2=Nv_0\) and \(\mathbb E T_N^4=Nv_0+3N(N-1)v_0^2\).
Hölder's inequality implies
\[
  \mathbb E |T_N|
   \ge\frac{(\mathbb E T_N^2)^{3/2}}{(\mathbb E T_N^4)^{1/2}}
   \ge\frac{v_0}{\sqrt{1+3v_0}}\sqrt N.
\]
Division by \(\sqrt N\) and dominated convergence would contradict this bound if \(\mathbb E\sqrt{|\sigma(0)|}\) were finite.
Since \(|\sigma(0)|\le n(0)\), the return time has infinite moment of order \(1/2\) as well.

The discrepancy argument is the discrete counterpart of Holroyd, Pemantle, Peres and Schramm, [Poisson matching](../literature/pdf/HPPS09.pdf#page=10), proof of Theorem 2 for dimension one on p. 275.
Their discussion on p. 270 includes the lattice with independent fair coin flips.
Here some sites are inactive, and the directed permutation need not be an involution.
The displayed argument supplies the bound directly.

### Coefficients and their supports

For \(n\ge1\) and \(d\in\mathbb Z\) let \(\pi_{n,d}\) be the indicator at the origin of \(n(0)=n,\ \sigma(0)=d\), and set
\[
           F=\sum_{n\ge1}r^n\sum_{|d|\le n} y^d\pi_{n,d}
             =\sum_{d\in\mathbb Z} y^d b_d,\qquad
           b_d=\sum_{n\ge1}r^n\pi_{n,d}.
\]
These sums converge absolutely in operator norm by \(\sum_n (2n+1)r^n<\infty\).
In the coset representation the projection onto vertical labels of the column identifies its Hilbert space with \(\ell^2(L)\).
Compressing a group element to the column keeps its action there if it is in \(L\) and gives zero otherwise.
Thus \(X\) is the compressed resolvent and \(F\) records exactly the first returns.
The coefficient of \(r^n\) in \(X\) counts all visits at time \(n\), whose paths decompose uniquely at the first positive visit when \(n>0\).
This gives \(X=1+XF\), the [renewal identity](../ledger/Yin_L_A0017_v1.md#first-return-functions).
For each \(n\) the partial return to the column is an injection on its domain and therefore has operator norm at most one.
Hence \(\|F\|\le r/(1-r)<1\) and \(F=1-X^{-1}\).

For a fixed \(d\), every nonempty event contributing to \(b_d\) carries a positive weight.
Its support is the event \(\{\sigma(0)=d\}\).
The initial supports of \(y^d b_d\) are disjoint, and the final supports are the events \(\{\sigma(-d)=0\}\), also disjoint by injectivity.
By the [cyclic height argument](../claims/Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable), equation (8), membership of \(F\) in the ring in (1) would require
\[
                        \sum_d |d|\,\mathbb P(\sigma(0)=d)<\infty .
\]
This contradicts the moment estimate when \(q>0\).
Inverse closure now excludes \(X\), while for \(q=0\) it equals \((1-r)^{-1}\).
This proves (1).
For a torsion-free \(H\), existence of a nontrivial projection in its complex regular closure is equivalent to failure of complex strong Atiyah on \(H\) by the [fixed-group argument](../claims/Yin_C_A0403_v1.md#consequences-and-limits).
Applying (1) to all these projections gives the fixed-group assertion.

### Source check and limitations

This argument for Yin on 2026-12-12 UTC develops the planar construction that led to the [one-dimensional return test](Yin_C_A0403_v1.md#first-returns-of-a-walk-on-the-integers).
For the comparison we inspected [Pete, arXiv v5, pp. 6, 9 and 30](../literature/pdf/Pet08--arxiv-v5.pdf#page=9) and the [one-dimensional proof in Holroyd, Pemantle, Peres and Schramm](../literature/pdf/HPPS09.pdf#page=10), as specified above.
One quantitative statement in Section 2 of Pete needs care.
On reprint p. 9 the probability of \(A_N\) for a simple random walk is asserted to exceed a positive absolute constant for all \(N\ge2\).
Already at \(N=2\), the condition \(X_2>\sqrt{2}\) forces \(X_2=2\), making \(X_4<-2\sqrt{2}\) impossible.
This checks only the failed small-scale bound and gives no objection to an eventual lower bound or to the conclusion of Theorem 1.1.
The hitting-probability argument above is independent of that statement.
The directed matching calculation also supplies its own moment bound.
Neither a planar contour theorem nor a matching theorem is taken as an external premise.

The fixed-group equivalence still requires an input projection from the prescribed ring.
Allowing an arbitrary bounded lamp projection would not test that requirement.
Failure of (1) with a prescribed nontrivial projection excludes membership even in the regular closure of the group algebra of \(W\).
Thus the expected entry would not solve the [unrestricted equation](Yin_C_A0131_v1.md#statement) on \(W\), as would be required for a negative answer to [A0003](../tasks/Yin_T_A0003_v3.md#contract).

## Assessment history

### Decision planar-returns

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:18 |
| status | open |
| reason | The noncentral model and the first-return obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Noncentral cyclic expectation, coefficient memberships, finite orbits, both moment conclusions, general stationary matchings and fixed-group equivalence. |
| argument | [Proof](#argument) | Whole proof including orientation, conditional stopping, discrepancy, renewal, support tests and source limits. |
| dependency | [Independent lamps](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Product trace of the horizontal and vertical lamp projections. |
| dependency | [Permutation model](Yin_C_A0402_v1.md#half-edges-and-the-return-to-the-identity) | Coset and lamp representation with unchanged multiplicity, used on the lattice. |
| dependency | [Cyclic test](Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) | Necessary first moment in (8) for the full semidirect product, together with the fixed-group and permanence arguments of that claim. |
| dependency | [Matrix inverse](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Bounded square inverse by scalar affiliated inversions over the adjoint-closed subring. |
| dependency | [Finite-rank equation](Yin_C_A0131_v1.md#statement) | Solvability on a finite marking detects complex regular closure. |
| support | [Contour model](../literature/pdf/Pet08--arxiv-v5.pdf#page=9) | Additive heights, enclosing rectangles and alternating biases, with the local issue in the small-scale bound recorded separately. |
| support | [One-dimensional matching](../literature/pdf/HPPS09.pdf#page=10) | The interval discrepancy argument of the proof of Theorem 2 for dimension one. |
| support | [First returns](../ledger/Yin_L_A0017_v1.md#first-return-functions) | Order of factors in the bounded renewal identity. |

### Decision reviewed-planar-returns

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:27 |
| status | proved |
| reason | Independent review confirms the finite contours, stationary displacement estimate and noncentral expectation test, including the independent probability argument and the limited source qualification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Noncentral cyclic expectation, coefficient memberships, finite orbits, both moment conclusions, general stationary matchings and fixed-group equivalence. |
| argument | [Proof](#argument) | Whole proof including orientation, conditional stopping, discrepancy, renewal, support tests and source limits. |
| dependency | [Independent lamps](Yin_C_A0164_v1.md#independent-projections-at-the-lamps) | Product trace of the horizontal and vertical lamp projections. |
| dependency | [Permutation model](Yin_C_A0402_v1.md#half-edges-and-the-return-to-the-identity) | Coset and lamp representation with unchanged multiplicity, used on the lattice. |
| dependency | [Cyclic test](Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) | Necessary first moment in (8) for the full semidirect product, together with the fixed-group and permanence arguments of that claim. |
| dependency | [Matrix inverse](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Bounded square inverse by scalar affiliated inversions over the adjoint-closed subring. |
| dependency | [Finite-rank equation](Yin_C_A0131_v1.md#statement) | Solvability on a finite marking detects complex regular closure. |
| support | [Contour model](../literature/pdf/Pet08--arxiv-v5.pdf#page=9) | Additive heights, enclosing rectangles and alternating biases, with the local issue in the small-scale bound recorded separately. |
| support | [One-dimensional matching](../literature/pdf/HPPS09.pdf#page=10) | The interval discrepancy argument of the proof of Theorem 2 for dimension one. |
| support | [First returns](../ledger/Yin_L_A0017_v1.md#first-return-functions) | Order of factors in the bounded renewal identity. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0347_v1.md#planar-returns) | Whole planar construction, weighted returns and fixed-group equivalence, with the applicability of the input moment bound and original-source comparison. |

## Current assessment

[Selected decision](#decision-reviewed-planar-returns)
