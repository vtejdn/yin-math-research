---
author: Yin
---

# DoS — Can cancellation between paths produce an infinitely generated Fourier support subgroup?

As a delegated researcher for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I tested signed path sums with uniformly bounded numbers of paths per group element.
The test lets group relations identify paths of different lengths.
The restriction comes from grading the paths before summation and does not require the group to have any nontrivial character.
In particular it applies without the quotient or action hypotheses of [C1596](../claims/Yin_C_A1596_v1.md#statement) and [C2735](../claims/Yin_C_A2735_v1.md#intersection).

## From paths to an actual fraction

Assume complex strong Atiyah throughout the torsion-free class, since [C1114](../claims/Yin_C_A1114_v1.md#statement) already gives individual divergence if it fails.
For a finitely generated torsion-free group \(G\), use left convolution, regular probability trace, and the division closure \(D_G(\mathbb Q)\) of \(\mathbb QG\) in \(L^0(\mathcal N(G))\).
It is a division ring by [the criterion used in C1943](../claims/Yin_C_A1943_v1.md#coefficients-in-larger-groups).

In a finite directed graph take paths \(P\) from a fixed vertex \(s\) to a fixed vertex \(t\), with repetitions allowed.
The case of no paths is trivial, so assume one exists and discard vertices and edges on no such path.
Each edge \(e\) has weight \(w_e\in\mathbb Q^\times\) and label \(g_e\in G\).
Multiply in path order to obtain \(w(P),g(P)\), including empty products if \(s=t\).
Suppose
\[
  \sum_P |w(P)|^2<\infty,\qquad
  \sup_{g\in G}\#\{P:g(P)=g\}\le k<\infty .
\]
Write \(y_g=\sum_{g(P)=g}w(P)\), \(Y=\sum_g y_g g\) and \(H=\langle g:y_g\ne0\rangle\).

The [square norm argument of C2138](../claims/Yin_C_A2138_v1.md#recovering-all-entries-of-the-linear-system) applies directly with rational coefficients.
For each pair \(i,j\), prepend a fixed path from \(s\) to \(i\) and append one from \(j\) to \(t\).
This injection from \(i\)-to-\(j\) paths multiplies weights by a fixed nonzero constant and translates labels on both sides.
Thus square summability and the fiber bound hold for each pair.
For \(T_{ij}=\sum_{e:i\to j}w_e g_e\), Cauchy–Schwarz bounds the squared \(L^2\)-norm of each entry of \(\sum_{n=m}^N T^n\) by \(k\) times the corresponding sum of squared path weights over those lengths.
The series converges in \(L^2\), and multiplying on either side by \(I-T\) gives the identity by telescoping.
Consequently \(Y=((I-T)^{-1})_{st}\in D_G(\mathbb Q)\) by elimination over the division ring.
No bound on the inverse in operator norm is assumed.

Even an unbounded \(Y\) would suffice here.
The two bounded rational elements \(B=(1+Y^*Y)^{-1}\) and \(YB\) have joint smallest supporting subgroup \(H\), since \(Y=(YB)B^{-1}\) in the affiliated algebra and subgroup expectation restricts Fourier coefficients.
If \(H\) were infinitely generated, at least one of the two would have infinitely generated smallest supporting subgroup.
Exhaust that element's smallest supporting subgroup by increasing finitely generated subgroups.
On the corresponding torsion-free doubles the difference of the two copies is nonzero in the division closure, hence has rank one.
The distances to the increasing subgroup algebras tend to zero in square norm by Fourier restriction.
Thus [C1127 (4)](../claims/Yin_C_A1127_v1.md#integral-tests-on-marked-pairs) would refute the uniform bound in question (2), since the size and coefficient sum of the fixed integral template bound its positive logarithmic part.
This would leave individual finiteness undecided by this argument.

## A finite generation test before summation

In each fiber with \(y_g=0\), partition its paths into sets with weight sum zero.
Allow finitely many exceptional zero fibers with no condition.
Suppose real costs \(d_e\) can be assigned to edges such that

* every directed simple cycle has strictly positive total cost,
* all paths in each set of the partition have the same total cost.

Then \(H\) is finitely generated.

Indeed the equalities are homogeneous integral linear equations in finitely many unknowns, so finitely many span them.
One can approximate the costs by rational solutions preserving the finitely many strict inequalities.
Choose a positive rational \(\epsilon\) less than every simple cycle mean, arbitrary if there are no cycles.
For edge costs \(d_e-\epsilon\) there is no negative cycle, so shortest costs \(p_i\) from \(s\) exist by removing cycles.
Replacing \(d_e\) on \(i\to j\) by \(d_e+p_i-p_j\) makes it at least \(\epsilon\) and changes all accepted path costs by the same constant.
Scale to positive integers.

Let \(m_n\in\mathbb QG\) be the sum of weighted labels at total cost \(n\), omitting the exceptional zero fibers.
These omissions affect finitely many paths.
Every other zero fiber vanishes at each cost, and every nonzero \(y_g\) contributes at some cost.
Thus \(H=\langle\bigcup_{n\ge0}\operatorname{supp}m_n\rangle\).
Subdivide each edge into as many edges as its cost, placing its weighted label on the first and the identity on the others.
Then \(m_n=uA^n v\) for a finite square matrix \(A\) of size \(r\) over \(\mathbb QG\) and a row and column over the same ring.
For the finite omissions add disjoint chains with the negated contributions, using an isolated vertex for degree zero.

In fact the first \(2r\) terms generate \(H\).
Let \(K\) be the subgroup generated by their supports.
Over \(D_G(\mathbb Q)\), the first \(r\) rows \(uA^i\), \(0\le i<r\), span all later ones on the left, since the first dependence persists by right multiplication by \(A\).
Likewise the first \(r\) columns \(A^jv\) span all later ones on the right.
Hence the equations
\[
    m_{i+r}=\sum_{j=0}^{r-1}m_{i+j}b_j,\qquad 0\le i<r,
\]
have a solution over \(D_G(\mathbb Q)\).
All entries of this system lie in \(\mathbb QK\), so elimination gives a solution over \(D_K(\mathbb Q)\), which embeds by right coset decomposition.
The row span assertion applied to \(A^rv-\sum_j A^jv b_j\) extends these equalities to every \(i\ge0\).
Induction puts all \(m_n\) in \(D_K(\mathbb Q)\cap\mathbb QG=\mathbb QK\), the last equality by Fourier restriction.
This proves \(K=H\).

## Where a construction must break the test

If all but finitely many zero fibers cancel in opposite pairs, take \(d_e=-\log |w_e|\).
Each pair has equal cost.
Repeating a cycle between fixed entrance and exit paths shows that its weight has modulus strictly below one by square summability.
This excludes every example with \(k\le2\), even with different rational weights on every edge and unequal lengths in each pair.

More generally, for a fixed choice of partitions let \(V\) be the real span of differences of edge count vectors of paths in the same part.
An infinitely generated \(H\) would force \(V\) to meet the convex hull of the directed simple cycle count vectors, even after deleting any finite list of zero fibers.
Indeed otherwise the orthogonal projection of that hull onto \(V^\perp\) has a closest point to zero of positive norm.
Taking the inner product with that point gives a strictly positive cost on all cycles by minimizing along each segment from the closest point.
It vanishes on \(V\), contradicting the test.
The acyclic case has only finitely many paths.
Thus for each choice of partitions an obstruction must already occur on finitely many fibers and must recur outside any finite list.

For the concrete weights \(w_e=\pm a/b\), \(0<a<b\) coprime integers, the ordinary length grading works if \(k<a+b\).
Indeed in a zero fiber write \(c_n\) for the signed path count at length \(n\).
If the first and last nonzero counts occur at \(l<m\), clearing denominators in \(\sum c_n(a/b)^n=0\) gives \(a\mid c_l\) and \(b\mid c_m\) by reduction at the two ends.
This requires at least \(a+b\) paths.
At equality there are exactly \(a\) paths of one sign and \(b\) of the opposite sign, with \(m=l+1\) by the same equation.
For \(a/b=1/2\) and \(k=3\), a counterexample therefore needs infinitely many such triples and must also obstruct every alternative positive cycle grading as above.
The identity \(2^{-l}=2\cdot 2^{-l-1}\) alone gives no such obstruction.
I found no realization with infinitely generated \(H\).
The unresolved step is to force these incompatible cancellations by group relations while ensuring that no finitely generated subgroup of \(H\) contains all surviving labels.
