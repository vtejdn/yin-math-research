---
author: Yin
---

# Conditioning heights on tensor factors and a test for invariance

This draft retains conditioning on powers and the search for compatible twists.
The separately checked [finite twists in C730](../claims/Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations) and [comparison for all central covers in C751](../claims/Yin_C_A0751_v1.md#a-single-comparison-on-all-central-covers) have their own hypotheses.

A delegated researcher for Yin developed this calculation on 15 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S22](../strategies/Yin_S_A0022.md#next-discriminating-steps-and-decision-conditions).
The main researcher asked whether the heights of [C676](../claims/Yin_C_A0676_v1.md#statement) could be chosen invariant under a prescribed group of automorphisms and suggested testing stationarity after permuting tensor coordinates.
We give a sufficient test using heights on finite powers, an obstruction to arguments that use only one orbit of heights, and a separate way to impose invariance under finite representation twists.
The general fixed point question remains open in these arguments.

## The setting

Use the subspaces, dimensions \(d\), omitted-zero logarithm \(\mathcal P\) and heights of [C676, condition 2](../claims/Yin_C_A0676_v1.md#statement), in every finite number of coordinates.
In particular a subspace has its orthogonal projection over the actual \(*\)-regular closure of the rational group ring in the affiliated algebra.
For a group \(G\) write \(\mathcal H(G)\) for its space of heights.
They are nonnegative, additive on coordinate direct sums, unchanged by coordinate permutations and by orthogonal complementation, zero on zero and full subspaces, and satisfy
\[
           h(\ker(T|_W))+h(TW)-h(W)\le \mathcal P(TP_W)                \tag{1}
\]
for every integral matrix \(T\) on the ambient coordinates of \(W\).
Images are closed images and \(P_W\) is the orthogonal projection onto \(W\).
The space \(\mathcal H(G)\) is compact and convex for pointwise convergence, and it is nonempty exactly when \(D(G)\) holds, by C676.

An automorphism \(\beta\) acts on projections by applying the induced automorphism to each entry.
It preserves the prescribed class of subspaces, dimensions and logarithms, since the unitary change of basis \(g\mapsto\beta(g)\) implements it in the regular representation.
Thus \(h\mapsto h\circ\beta\) preserves the space of heights.
For a group \(L\) of automorphisms, the question concerns simultaneous invariance under \(L\).

Assume throughout the tensor calculation that \(D(G^n)\) holds for every finite \(n\ge1\).
In particular this holds for the group \(\Gamma\) of [C467](../claims/Yin_C_A0467_v1.md#finite-local-models-of-the-kernel), since a finite product of local embeddings on the coordinate projections gives a local embedding on any prescribed finite product table.
Hence the finite powers are sofic and satisfy the bound by the same theorem as there.
In taking tensor products below, each new factor always uses a separate copy of the group.

## Tensor conditioning

For \(W\) over \(G^a\) and \(K\) over \(G^b\), write \(W\boxtimes K\) for the subspace over \(G^{a+b}\) with projection \(P_W\otimes P_K\).
Its entries lie in the prescribed regular closure by the [subgroup inclusion and regular operations](../claims/Yin_C_A0417_v1.md#operations-and-limits) on each group of factors followed by multiplication.
The trace is the product trace, by the tensor product of the identity basis vectors.
In particular dimensions multiply.
For \(d(K)>0\) and \(h\in\mathcal H(G^{a+b})\) put
\[
                g_K(W)=\frac{h(W\boxtimes K)-d(W)h(K)}{d(K)}.        \tag{2}
\]
Here \(h(K)\) refers to the inclusion using the last \(b\) factors, with full scalar coordinate on the first \(a\).
If the factors are in another specified order, use those same inclusions throughout.

This function satisfies (1), the direct sum and permutation rules and the zero and full normalizations.
Indeed apply (1) to \(T\otimes I\) on \(W\boxtimes K\).
Its kernel inside the given subspace is \(\ker(T|_W)\boxtimes K\) and its image is \((TW)\boxtimes K\), by the tensor product operator.
The logarithm is \(d(K)\mathcal P(TP_W)\), using \(|TP_W|\otimes P_K\) and omitting zero.
All terms involving \(h(K)\) cancel by the dimension formula.
The remaining assertions follow from the corresponding identities of the tensor product.

The function in (2) need not be assumed symmetric under complements.
By the [complement calculation of C676](../claims/Yin_C_A0676_v1.md#complementing-the-height-inequalities), applied to this signed normalized assignment,
\[
                     \tfrac12\big(g_K(W)+g_K(W^\perp)\big)
                                     \in\mathcal H(G^a)
\]
as a function of \(W\).
Indeed the complement satisfies the same inequalities, and [the addition map](../claims/Yin_C_A0676_v1.md#submodularity-and-existence) gives nonnegativity after averaging.
For any \(W\) taken to \(W^\perp\) by a permutation of its ambient coordinates the average has the value \(g_K(W)\).
For later use put
\[
                 U(W)=W\oplus W^\perp,\qquad
                 d(U(W))=m,\qquad h(U(W))=2h(W)                     \tag{3}
\]
when the ambient width of \(W\) is \(m\).
The subspace in (3) has the permutation property by interchanging the two blocks.
So does a direct sum of such subspaces.

For positive-dimensional \(X\) put \(b_h(X)=h(X)/d(X)\).
Fix a finite list \(X_i\) over \(G\) with the permutation property and positive dimensions.
There is a finite \(C\) such that \(0\le b_g(X_i)\le C\) for all these \(i\) and all \(g\in\mathcal H(G)\), by compactness.
It follows from (2) that
\[
                  0\le b_h(X_i\boxtimes K)-b_h(K)\le C              \tag{4}
\]
for every context \(K\) on other factors, even when \(K\) does not have the permutation property.
The same bound holds for every automorphic image of every \(X_i\) since the automorphism can be absorbed in the height on \(G\).

## A strict comparison and its powers

Failure of simultaneous invariance under \(L\) is equivalent to the following finite comparison.
There are subspaces \(W_i\) of positive ambient widths \(m_i\), elements \(\beta_i\in L\), and \(\varepsilon>0\), for \(1\le i\le t\), such that
\[
 \begin{split}
 U_i&=U(W_i),\quad V_i=\beta_i U_i,\qquad
 U=\bigoplus_i U_i,\quad V=\bigoplus_i V_i,\quad
 d=d(U)=d(V)=\sum_i m_i,\\
                   b_h(V)-b_h(U)&\ge\varepsilon
                                  \qquad(h\in\mathcal H(G)).          \tag{5}
 \end{split}
\]
One direction follows from (3).
For the other, compactness first gives finitely many failed simultaneous conditions \(h(\beta W)=h(W)\).
The vectors of differences over all heights form a compact convex set missing zero.
At its point \(v\) of least norm every vector \(x\) in the set satisfies \(\langle v,x\rangle\ge\|v\|^2>0\), by differentiation on the segment from \(v\) to \(x\).
Approximate the coefficients by rationals keeping a strict margin and clear denominators.
A negative difference is a positive one at \(\beta W\) with automorphism \(\beta^{-1}\).
Repeat terms according to multiplicities and use (3), omitting zero-width terms.
This gives (5) after division by the common dimension.

For **every** \(h\in\mathcal H(G^n)\) it then follows that
\[
                 b_h(V^{\boxtimes n})-b_h(U^{\boxtimes n})
                                         \ge n\varepsilon .           \tag{6}
\]
Replace the factors of \(U^{\boxtimes n}\) one at a time by \(V\).
At each step (2) and the complement symmetry of the two test subspaces give a height on the single factor to which (5) applies.
The normalized contribution of the other factors cancels.
Summing gives (6).
In particular this step requires no multiplicative compatibility in the choice of heights of the powers.

### Reducing to one product at typical frequencies

Let \(\mathcal H_{\rm sym}(G^n)\) be those heights invariant under permuting the **group factors**.
This is a nonempty compact convex set by finite averaging.
Permutation of the group factors is an additional condition here.
Ordinary permutation of matrix coordinates is already part of the height axioms.

Set \(p_i=m_i/d\) and for each sufficiently large \(n\) choose nonnegative integers \(k_i\) with \(\sum_i k_i=n\) and \(|k_i-np_i|\le1\), by rounding down and distributing the remainder.
Take
\[
           T_U=\boxtimes_i U_i^{\boxtimes k_i},\qquad
           T_V=\boxtimes_i V_i^{\boxtimes k_i},
\]
in this fixed order.
For every \(h\in\mathcal H_{\rm sym}(G^n)\) we have
\[
 \begin{split}
    |b_h(U^{\boxtimes n})-b_h(T_U)|&\le C(t+\sqrt{nt}),\\
    |b_h(V^{\boxtimes n})-b_h(T_V)|&\le C(t+\sqrt{nt}),                \tag{7}
 \end{split}
\]
using \(C\) from (4) for the factors \(U_i\).
To verify this, expand the tensor power of a direct sum into its coordinate direct sums.
After normalizing by \(d^n\) the value is the average of \(b_h\) on words of \(n\) independent letters with probabilities \(p_i\).
The order of the letters does not change the value by the additional symmetry and the permutation of the matrix coordinates.
Changing a single letter costs at most \(C\), since both new and old contributions in (4) lie in the same interval.
For the counts \(N_i\) of letters, at most \(\sum_i|N_i-k_i|\) changes suffice after a permutation.
The expected sum is at most \(t+\sum_i\sqrt{np_i(1-p_i)}\le t+\sqrt{nt}\) by the variance formula and Cauchy–Schwarz.
This proves (7).

Consequently, to obtain an invariant height on \(G\) it suffices to prove, for every finite choice of the \(W_i,\beta_i\) as in (5),
\[
          \limsup_{n\to\infty}\ \inf_{h\in\mathcal H_{\rm sym}(G^n)}
              \frac{b_h(T_V)-b_h(T_U)}{n}\ \le 0                     \tag{8}
\]
In fact (6)–(7) show that a strict obstruction gives a strictly positive lower limit in (8) for one fixed list.
We have not deduced (8) from the existence of an invariant height on the single group.

### The symmetry required by the comparison

For each \(n\), \(T_V\) is obtained from \(T_U\) by the single automorphism
\(\theta=\prod_i\beta_i^{\times k_i}\) of \(G^n\) acting separately on the indicated factors.
There is always a height on \(G^n\) giving equal values on \(T_V,T_U\).
Indeed take a cluster point of the averages over the first \(m\) powers of \(\theta\) as \(m\to\infty\), using [product compactness](../claims/Yin_C_A0650_v1.md#choice-and-compactness).
The difference under \(\theta\) telescopes, and every fixed coordinate of a height has bounded range.
The resulting height need not have the symmetry used in (7).
Averaging it over permutations replaces the matched assignment in \(\theta\) by all assignments of the automorphisms among the factors.
The next example quantifies this issue.

## A stationary family without a fixed point in that family

### Choices on an elementary abelian group

Take any index set \(J\) and the group \(G=\bigoplus_{j\in J} C_2\), with nonidentity elements \(c_j\) on the single factors.
For every subset \(E\subseteq J\) there is a height \(h_E\in\mathcal H(G)\) with
\[
     h_E(P_j)=\eta\,\mathbf1_{j\in E},\qquad
     P_j=(1+c_j)/2,\qquad \eta=\tfrac14\log 2.                       \tag{9}
\]
Here and below a projection can denote its range.

We give the construction.
For a rational subspace \(W\) in a real Euclidean coordinate space let
\(b(W)=\log\operatorname{covol}(W\cap\mathbb Z^m)\) in its span, with \(b(0)=0\).
An integer basis of a rational subspace lattice extends to one of the whole lattice, and similarly for two nested such lattices, by integral diagonalization of the defining equations.
For example choose a nonzero entry of smallest possible positive absolute value under invertible integer row and column operations, move it first, clear its row and column by division with remainder and repeat on the smaller block.
A smaller nonzero remainder would contradict the choice.
The volume of an extended basis is the product of the original volume and the volume of the projections of the remaining vectors off the original span.

This gives \(b(W^\perp)=b(W)\).
Indeed projecting \(\mathbb Z^m\) onto \(W^\perp\) gives a lattice of covolume \(\exp(-b(W))\) by the extended basis calculation.
Its dual in \(W^\perp\) is \(W^\perp\cap\mathbb Z^m\), since a vector in \(W^\perp\) pairs equally with a vector and its projection.
Dual lattice covolumes are reciprocal by the inverse transpose formula for bases.
The function \(b\) is nonnegative by the integer Gram determinant of a basis, is additive on coordinate direct sums and satisfies (1) on rational subspaces for ordinary integer matrices with the unnormalized logarithm.
Indeed extend a basis of the kernel lattice to one of the domain subspace lattice.
The images of the added vectors are independent integer vectors spanning the image and their volume is at least the covolume there.
That volume also equals the volume of the added vectors projected off the kernel times the product of the positive singular values of the restriction.
Taking logarithms gives (1).

Every finite matrix projection in the regular closure for \(G\) is defined over a finite set \(J_0\subseteq J\).
In fact the union of the rational group rings of these finite subgroups is already closed under the required relative inverse operations.
On a finite subgroup identify its rational group algebra with a finite product of rational fields by the sign characters.
The inverse Fourier matrix has rational entries since the character rows are orthogonal with squared norm the order of the finite subgroup.
Matrix relative inverses in each component stay rational since a rational matrix is an isomorphism between the orthogonal complement of its kernel and its image, both rational, and one inverts there and extends by zero.
Subgroup inclusion preserves these operations.

On \(J_0\) represent each \(c_j\) by the two-by-two transposition matrix if \(j\in E\) and by \(\operatorname{diag}(1,-1)\) otherwise, taking the tensor product of the representations of the factors.
The resulting real representation is orthogonally equivalent to the regular one by the normalized sum and difference on each split factor.
Its matrices for group elements are integral orthogonal and its dimension is \(N=2^{|J_0|}\).
Evaluate the given projection there and use \(b/N\) on its range.
Enlarging \(J_0\) repeats the matrix in a coordinate direct sum up to permutation, so the value is consistent.
This defines \(h_E\).
All required conditions, including (1) with the group trace, follow by taking one finite set for all entries of the test, since the finite representation is equivalent to the regular one.
For a transposition the positive eigenspace is the line spanned by \((1,1)\), giving \(\log\sqrt 2\) before division by two.
The diagonal sign matrix gives a coordinate line.
This proves (9).

We also have exact tensor additivity of normalized values on disjoint factors in this construction.
For rational subspaces \(W_1,W_2\) the tensor products of bases of their integer lattices form a basis of the integer lattice in their tensor product.
Indeed extend each basis to an ambient integer basis and take the tensor basis.
The Gram determinant on the tensor product gives
\[
        b(W_1\otimes W_2)=
                  \dim(W_2)b(W_1)+\dim(W_1)b(W_2).
\]
Thus for positive-dimensional spaces on disjoint groups of indices, \(b_{h_E}\) of their tensor product is the sum of their individual \(b_{h_E}\)'s.
All normalizations cancel as in (2).

### Orienting a tree

Take \(F\) free on two letters, write \(D\) for the four basis letters and their inverses, and put \(J=F\times D\).
Let \(F\) act on \(G\) by \(\alpha_g(c_{x,s})=c_{gx,s}\).
Use the tree with edges between \(x\) and \(xs\), rooted for orientation at one end \(\omega\).
For example choose a ray and at every vertex direct its first step along the unique path toward sufficiently far vertices of the ray.
This first step stabilizes, by the unique path property of the tree.
Every vertex has one outgoing edge and three incoming edges.
Let \(E_\omega\) consist of the pairs \((x,s)\) for which the outgoing edge at \(x\) goes to \(xs\).
Put \(h_\omega=h_{E_\omega}\).

At the identity there is one chosen direction and the three incoming edges are counted by the pairs \((s^{-1},s)\).
Consequently
\[
       \sum_{s\in D}
        \big(h_\omega(\alpha_{s^{-1}}P_{1,s})-
                     h_\omega(P_{1,s})\big)=2\eta.                    \tag{10}
\]
Translating the height gives another end and preserves (10).
Every height in the closed convex hull of this orbit still satisfies (10), so that hull has no invariant height.
There are invariant heights elsewhere, for example \(E=J\).
Thus the example concerns the choice of the family over which one takes an infimum.

For the comparison (5) take four terms \(W_s=P_{1,s}\), \(\beta_s=\alpha_{s^{-1}}\), of equal width one.
On the stated hull \(b_h(V)-b_h(U)=\eta\) by (3) and (10).
On \(G^n\) take the closed convex hull \(\mathcal C_n\) of the heights constructed by choosing one end separately on each factor.
The rule for their split and unsplit coordinates is the union of the corresponding sets of pairs on these disjoint factors.
The set \(\mathcal C_n\) is preserved by permutations of the group factors and by separate translations in each factor.
By the exact tensor calculation and linearity in the height,
\[
           b_h(V^{\boxtimes n})-b_h(U^{\boxtimes n})=n\eta
                                  \qquad(h\in\mathcal C_n).           \tag{11}
\]

Suppose \(4\) divides \(n\), and take \(n/4\) copies of each letter in \(T_U,T_V\).
Let \(\theta\) act on the factors in that order as above.
The continuous affine map
\[
              h\longmapsto
                 \frac1{n!}\sum_{\pi\in\mathfrak S_n}h\circ\theta\circ\pi
                                                                         \tag{12}
\]
preserves \(\mathcal C_n\).
It has a stationary height there by taking a cluster point of the averages of successive iterates.
Every stationary height for (12) is symmetric in the group factors by reindexing the sum.
But on this family a symmetric height satisfies the exact equality
\[
                      b_h(\theta T_U)-b_h(T_U)=n\eta .
\]
Indeed average over permutations of the positions of the four letters in the test product and use the exact tensor calculation at each of the generating choices of ends.
Each coordinate then receives each of the four letters with probability one quarter, giving \(\eta\) at that coordinate by (10).
The equality passes to the convex hull and its closure.
On the other hand stationarity makes the average of \(b_h(\theta\pi T_U)-b_h(T_U)\) zero.
Thus the error of replacing the prescribed matching by the average in (12) can have order \(n\) even for heights satisfying the full inequalities and the indicated tensor identities.

## A common choice for twists by finite representations

Here the only hypothesis is \(D(G)\).
For a representation \(\pi:G\to O_m(\mathbb Z)\) by signed permutations let
\[
           \Delta_\pi(g)=g\otimes\pi(g),\qquad
           (T_\pi h)(W)=m^{-1}h(\Delta_\pi W),                       \tag{13}
\]
where \(\Delta_\pi W\) denotes the range of the image of its projection.
Then all \(T_\pi\) act on \(\mathcal H(G)\) and have a common fixed point.
Moreover the set of their common fixed points is preserved by every group automorphism.
This gives a selection before trying to impose outer automorphisms.

Indeed on \(\ell^2(G)\otimes\mathbb C^m\) the unitary sending
\(\delta_x\otimes v\) to \(\delta_x\otimes\pi(x)v\) conjugates the amplification of left translation by \(g\) to \(\Delta_\pi(g)\).
Thus the map preserves all supports and relative inverses and sends the rational regular closure into matrices over the same closure.
It sends integral matrices to integral matrices.
The group trace with the unnormalized extra matrix trace is multiplied by \(m\), since the unitary is the identity on the identity fiber, so all ranks and logarithms are multiplied by \(m\).
This gives every required condition in (13), including (1) with its restricted kernel and image.

The maps on heights are continuous and affine.
They commute since successive twists are the tensor product of the representations and exchanging the two tensor factors is a coordinate permutation.
Any finite subfamily has a common fixed point by taking successive limits of averages of powers of each map.
At every step the already imposed fixed point sets are preserved by commutation, and the same telescoping argument as at (12) proves stationarity.
Compactness gives one height fixed by the whole family.
Precomposing by a group automorphism permutes the representations in (13), proving the last assertion.

For any finite subgroup \(K\le G\) injecting into some finite quotient of \(G\), all these common fixed heights have the same restriction to \(K\).
Specifically they give the normalized ordinary lattice height from the regular representation of \(K\).
To see this, first note that every height on \(G\) has value \(b(W)\) on a scalar rational subspace \(W\) amplified by the group identity.
Use the integral embedding given by a basis of \(W\cap\mathbb Z^m\) and its integral left inverse obtained by extending that basis.
The two instances of (1) give equality with its logarithmic volume.
Now take in (13) the regular permutation representation of the finite quotient.
Its restriction to \(K\) is a direct sum of regular representations.
On one such block, conjugating \(\Delta_\pi(g)\) by the diagonal matrix with entries \(x\) indexed by \(x\in K\) gives just the scalar regular permutation of \(g\in K\), since \((gx)^{-1}g x=1\).
This conjugation preserves height by [C676, invariance](../claims/Yin_C_A0676_v1.md#invariance-and-restrictions).
The fixed point equation (13) and the scalar calculation prove the assertion for \(K\).

In the elementary abelian example this condition forces the regular choice on every finite set of coordinates, since the finite coordinate subgroups admit retractions.
In particular it excludes the obstruction (10).
For a group having finite subgroups that do not inject into finite quotients, the last argument alone gives no such prescription on those subgroups.
The existence of a common fixed point of the twists and the prescribed outer automorphisms on the kernel of C467 is not proved here.

## Tensor twists on an exhaustion of finite tables

For local models the finite observables of [the entropy and height comparisons](Yin_D_A0101.md#statement) offer a direct version of (13).
The following argument is on observations of fixed integral matrices.
It does not identify heights of arbitrary regular-closure projections by choosing finite presentations of them.

### The two kinds of tables

Let \(\Gamma\) be countable and locally embeddable into finite groups.
Use either its regular trace, or the negative summand at a central involution \(j\), with automorphisms preserving \(j\) in the latter case.
Write \(L\) for the group of automorphisms being tested.
Take a fixed increasing exhaustion by finite tables, always including the identity and, in the second case, \(j\).
Assignments are defined on the whole group with values outside the table unrestricted.
A model sequence is required to meet each fixed table eventually, with exact multiplications and normalized traces on that table.

For the full trace use sequences of regular permutation actions from local embeddings into finite groups.
One may take the image group generated by the tested labels, and assign arbitrary group elements to the other labels.
For the negative trace take a local embedding on an enlarged table testing the square and centrality of \(j\) with all needed elements, then the negative regular action for its image, as in [the signed models](Yin_D_A0101.md#statement).
On a basis indexed by the two-element cosets it acts by signed permutations.
These choices give the sequences by exhaustion.
A precomposition by a fixed automorphism preserves the eventual tests, though the index from which they hold can change.

Use as twists a commutative semigroup \(\mathscr T\) of sequences.
In the full case take sequences from local embeddings of \(\Gamma\) with regular actions.
In the negative case do so for \(\Gamma/\langle j\rangle\), pulling the assignments back to \(\Gamma\).
Such quotient embeddings exist by projecting the finite local groups by the image of \(j\).
Indeed test the products and coset differences of representatives against \(1,j\) and enlarge to check centrality before projecting.
Sequences need only satisfy the local embedding and trace requirements on each fixed table eventually.
Take componentwise tensor products of the assigned matrices as multiplication, identifying simultaneous permutation changes of basis at each index.
The direct product of two finite groups with the paired labels gives the tensor product of their regular actions, so the semigroup is closed.
Its multiplication is commutative by interchanging coordinates.
All precompositions by \(L\) are semigroup automorphisms.

Fix one base sequence \(\theta\) of models of the chosen trace.
For every \(\sigma\in\mathscr T\), the sequence \(\theta\otimes\sigma\) still satisfies each required table eventually.
At \(j\) the twist is the identity in the negative version, and elsewhere the traces are products.
For comparing two choices of base, now enlarge \(\mathscr T\) to all signed permutation sequences with the eventual table conditions for the full group or its indicated quotient.
In the quotient case require only that \(j\) acts by \(I\) eventually and that each fixed label has the prescribed trace and products eventually on the pulled back tables.
Identify simultaneous signed permutation conjugacies.
The tensor product of any two negative base sequences then lies in \(\mathscr T\), as both have \(j\) acting by \(-I\) and all fixed labels outside \(\{1,j\}\) eventually have zero trace.
In the full case all full base sequences already belong to this larger semigroup.
This is the convention used below.

### A mean and a finite implementation

For a fixed matrix \(D\) and a fixed admissible \(M\), let \(F_D(\rho)\) denote either (1) or (20) of [the finite tests](Yin_D_A0101.md#the-functions-of-a-model) at a single signed permutation model \(\rho\).
Both are bounded functions invariant under simultaneous signed permutation conjugacy, and both are additive under direct sum with dimension weights.
For the entropy this uses reflection of the integer input alphabet followed by a translation under sign changes.
For the height formula it follows from the volume and direct sum calculation in [the definition of the monotone function](Yin_D_A0101.md#the-monotone-function).
Use the same notation \(F_D\) for the value on a sequence obtained by a single fixed ultralimit in the sequence index, along a nonprincipal ultrafilter.

There is a positive normalized linear functional \(m\) on bounded real functions on \(\mathscr T\) invariant under every translation
\(\sigma\mapsto\sigma\otimes\gamma\).
Indeed for a finite nonempty list \(\gamma_1,\ldots,\gamma_l\) average the point masses at
\[
                \sigma_0\otimes\gamma_1^{e_1}\otimes\cdots
                            \otimes\gamma_l^{e_l},\qquad
                   1\le e_i\le N,                                   \tag{14}
\]
with any \(\sigma_0\in\mathscr T\).
For a bounded function the difference from a shift by one listed \(\gamma_i\) is at most twice its supremum norm divided by \(N\), by cancellation in that index.
Take a cluster point over increasing finite lists and increasing \(N\) in the product of the intervals for all bounded functions, as in [C650](../claims/Yin_C_A0650_v1.md#choice-and-compactness).
All stated properties are closed under this convergence.

Define
\[
                      H_m(D)=m_\sigma F_D(\theta\otimes\sigma).       \tag{15}
\]
It is independent of the chosen base \(\theta\).
In the full case this follows directly by translation invariance.
In the negative case use the allowable twists \(\theta'\otimes\theta'\) and \(\theta\otimes\theta'\).
The means for \(\theta\) and \(\theta'\) both agree with the mean on
\(\theta\otimes\theta'\otimes\theta'\otimes\sigma\).
Moreover replacing the mean by its translate under an automorphism gives the corresponding precomposition on the models, since the base may change along with the twist.

On any finite list of tests the values (15) can be realized to arbitrary accuracy on a single sufficiently late table, using ordinary finite models and dimension-weighted direct sums.
For the mean constructed by (14) first take a single finite average near all the required values.
One can include finitely many specified twists and also their translated tests, with the shift error from (14) as small as desired.
For a different invariant mean, its finite vector of evaluations lies in the closed convex hull of point evaluations, by separation and positivity.
Averaging these point evaluations over (14) also works after including the finitely many translated functions in the approximation, since the mean itself is translation invariant.
Only after fixing these finite lists and exponents choose a common index in the ultrafilter at which all the corresponding ordinary model values are close to their ultralimits and the given finite table holds for every factor.
At this index every tested product is exact in every tensor product, and there is no accumulation of multiplication error with the exponents.
The trace conditions still hold.
Finally take direct sums with multiplicities approximating the mixture weights after accounting for the individual dimensions.
This order of choices uses no uniformity of convergence over twists or powers.

In particular, if for each needed \(M\) one can choose such a mean with
\[
                             H_m(\alpha D)=H_m(D)                     \tag{16}
\]
for the prescribed automorphisms on all integral coefficient matrices \(D\), their stationary model criterion follows.
Here \(\alpha D\) means applying \(\alpha\) to the group coefficients.
For the entropy version one fixed binary alphabet suffices by [the digit argument](Yin_D_A0101.md#the-kernel-correction).
For (20) an unbounded collection of \(M\)'s suffices by [the height test](Yin_D_A0101.md#applying-the-test).
In both statements the acting group for the determinant conclusion is free on the prescribed finite list of automorphisms, with the action they define.
Finite tests in that criterion can depend on the target matrix and \(M\), so the finite implementation just proved has the required quantifiers.

### A remaining interchange

For \(\alpha\in L\), consider the bounded function
\[
              K(\rho,\sigma)=
                 F_D\big(\theta\otimes(\rho\circ\alpha)\otimes\sigma\big)
                          \qquad(\rho,\sigma\in\mathscr T).
\]
By invariance under the tensor translations and the observation about changing the base,
\[
           m_\rho m_\sigma K(\rho,\sigma)=H_m(D),\qquad
           m_\sigma m_\rho K(\rho,\sigma)=H_m(\alpha D).              \tag{17}
\]
For the second identity, with \(\sigma\) fixed, write
\((\rho\circ\alpha)\otimes\sigma=(\rho\otimes(\sigma\circ\alpha^{-1}))\circ\alpha\).
Translate in \(\rho\) before evaluating the precomposed function.
Replace the base by \(\theta\circ\alpha\), which is allowed also for the image of \(m\) under \(\alpha\).
Formula (17) thus requires an actual equality of two iterated means to deduce (16).
The equalities do not follow from commutativity of the tensor product alone, because the two operations are finitely additive means and the translations are by fixed partners.

There is one immediate determination of (15).
For an integral matrix supported on a finite subgroup, include \(j\) in the subgroup if needed.
Choose a twist from the local regular embeddings specified above.
Its restriction to that subgroup is eventually a direct sum of its regular actions, or those of the quotient by \(\langle j\rangle\).
Tensoring a fixed finite-group signed permutation representation with the regular representation untwists it by a simultaneous signed permutation change of basis.
Indeed on the slot at \(x\) conjugate by the representation matrix of \(x\), using the identity \(\rho(g)\rho(x)=\rho(gx)\).
In the negative case choose one representative \(x\) of each coset.
The identity has an extra sign when \(gx\) differs from its representative by \(j\), exactly the sign of the negative regular action.
Thus the restrictions of the resulting tensor products are copies of one fixed regular or negative regular action.
The mean is invariant under adjoining this twist.
Consequently (15) at such a matrix is its value on that finite regular or negative regular action, and (16) holds there for every choice of \(m\).
This conclusion includes finite subgroups of a locally embeddable group invisible in its genuine finite quotients.

## A necessary oscillation on central covers

For the specific \(\Gamma\) of C467 the comparison of the two orders of averaging has a finite version on a prescribed family of covers.
Use \(E_{A_n},Y,\Delta,W(B),I_n\) as in [the central quotient construction](Yin_D_A0101.md#a-family-of-central-quotients).
For any fixed finite model test, all the quotients by \(W(B)\) and by \(\Delta^{\pm1}W(B)\) meet the requirements for all sufficiently large \(n\), uniformly on \(I_n\).
This uses the same shift of the interval of exponents for \(\Delta^{-1}\) as for \(\Delta\).
We have
\[
             W(B+1)\subseteq\Delta^{\pm1}W(B)\subseteq W(B-1).       \tag{18}
\]
For a bounded function \(f\) of a signed regular model invariant under simultaneous signed permutation conjugacy, write \(f_n(L)\) for its value from \(E_{A_n}/z_{A_n}(L)\), with either the full regular action or its negative summand.
Use fixed lifts of the relevant coefficient labels.

Suppose that an integral matrix \(A\) over \(P=\Gamma\rtimes F_2\) has strictly negative omitted-zero logarithm in the chosen summand.
The [bounded edge comparison](Yin_D_A0101.md#the-bound-on-the-translated-differences) in the height version gives a fixed \(M>1\), a fixed finite rational combination \(f\) of the functions (20) there and \(c>0\) such that, for all sufficiently large \(n\) and every \(B\in I_n\),
\[
                  f_n(\Delta^{-1} W(B))-f_n(W(B))\ge c.             \tag{19}
\]
Indeed use \(f=f_d\) in (28) of that comparison.
Conjugacy removes the \(y\)-term.
For the remaining term \(T_{d^{-1}}\) precomposes by the dilation, which is an isomorphism from the quotient with \(\Delta^{-1}W(B)\) to the one with \(W(B)\).
Errors between the fixed lifts and the transformed lifts vanish on the finite list uniformly, as in the proof of [the model realization](Yin_D_A0101.md#one-choice-for-all-levels).
By taking powers before the entropy comparison and using the digit decomposition, the same assertion holds with some finite rational combination of the binary entropy functions in (1) there.

For each parity \(i=0,1\) order the following subgroups by increasing \(B\in I_n\),
\[
       L_{B,i}=\begin{cases}
           \Delta^{-1}W(B),& B\equiv i\pmod2,\\
           W(B),& B\not\equiv i\pmod2 .
       \end{cases}
\]
By (18) each list is decreasing, so its quotients form a tower of central covers with kernels of two-power order, all over the same finite ring.
If \(I_n=\{l,\ldots,u\}\), then (19) implies
\[
 \begin{split}
   \sum_{i=0}^1\sum_{B=l}^{u-1}
         |f_n(L_{B+1,i})-f_n(L_{B,i})|
       &\ge \sum_{B=l}^{u-1}
              \big(f_n(\Delta^{-1}W(B+1))-f_n(W(B))\big)\\
       &\ge (u-l)c-2\|f\|_\infty .                                  \tag{20}
 \end{split}
\]
The first bound keeps just one transition at each \(B\).
The second uses (19) at \(B+1\) and telescopes the ordinary \(W\)-values.
Thus at least one of the individual functions of a matrix in the list for \(f\) must have positive upper limit of mean absolute change on these towers.
This holds separately for each of the two versions since a fixed finite linear combination has variation at most the sum of the variations weighted by absolute coefficients.

For comparison, every fixed modular image function at a power of two in [the same construction](Yin_D_A0101.md#a-double-cover) has mean absolute change tending to zero even on these alternating towers.
Indeed each corrected function \(R_a\) divided by the model size is uniformly bounded and nondecreasing there, and at a fixed precision the uncorrected function is a fixed finite linear combination of corrected ones.
This proves the assertion by telescoping.
In particular the necessary oscillation for a negative logarithm cannot be accounted for by any fixed list of those modular image functions.
The estimate leaves open control of the two families of functions in (19).

### Arbitrary lengths and a two-index test

There is also a finite separation in terms of pairs of quotients.
Since \(f\) is bounded, (19) gives a positive proportion of the indices \(B\in I_n\) on which \(f_n(W(B))\) lies in one and the same interval of length at most \(c/4\).
Indeed cover its bounded range by a fixed finite partition into such intervals and retain a largest class.
By passing to a subsequence one may use the same interval for all \(n\).
Write it inside \([v,v+c/4]\).
For those indices \(f_n(\Delta^{-1}W(B))\ge v+c\).
For any prescribed \(m\), choose \(m\) of the indices \(B_1<\cdots<B_m\) there with gaps at least two, possible for all sufficiently large \(n\) in that subsequence.
Then
\[
     f_n\big(W(B_i)\cap\Delta^{-1}W(B_j)\big)
             \begin{cases}
                  \ge v+c, & i<j,\\
                  \le v+c/4, & i>j .
             \end{cases}                                             \tag{21}
\]
Indeed in either case the intersection is the subgroup at the larger index, by (18).
All rings, groups and matrix labels at a given stage of (21) are common to the whole finite array.
This produces arbitrarily long strict triangular comparisons on the same input lists even as the exact table on the kernel is enlarged.
It is a consequence of a negative logarithm, not a sufficient test for one.
