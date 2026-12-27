---
author: Yin
---

# Short cycles forced by a product discrepancy or a saving of width

A delegated researcher for Yin developed these tests on 26–27 December 2026 UTC for the torsion-free questions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They concern two finite ways to seek a fixed example.
Both tests leave the unrestricted existence question open.
The first tests individual paths in a matrix product by the valuations of their coefficients.
The second sums over all middle coordinates first and uses the ordinary complex rank of the resulting matrix.
The latter test applies directly to the complex width test [C1922 (4)](../claims/Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group).

## Statement

For the integral product discrepancy (1) below, at each prime dividing the multiplier, the paths of minimum valuation retained by optimal matchings have a four-cycle in a row or column incidence graph.
The assertion uses no orders for the two automorphisms.
For arbitrary complex coefficients (9) tests the two products after first summing the coefficients over a partition of the middle indices.

For the complex factorization (2) below there is a width restriction for every such partition and after any allowed change of basis.
Specifically, (10) holds for the indicated zero-sum classes, while (11) keeps the nonzero target coefficients with arbitrary nonnegative weights.
With classes of sum zero, each a matching, the absence of four-cycles in all row and column incidence graphs forces width strictly above the number of rows.
Excluding six-cycles as well forces at least twice that number.
These tests use the path counts (3)–(4) and the ordinary matrix rank bounds (6)–(7) below in their respective settings.

## Argument

### Why look at the two products

Use left convolution of finite group-ring matrices, the group trace summed on matrix diagonals and the logarithmic integral over positive singular values in the Task.
Suppose \(G\) is torsion-free and there are two injective \(n\)-square matrices \(A,B\) over \(\mathbb ZG\), two group automorphisms \(\alpha,\beta\) and an integer \(q>1\) such that
\[
                        AB=q\,\alpha(A)\beta(B).                     \tag{1}
\]
The automorphisms act entrywise.
The two unscaled factors on the right have the respective singular laws of \(A,B\), since the automorphisms permute the group basis and fix the identity.
Use [C1327 (4)–(5)](../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) with these two matrices first, \(A,B\) second, \(d=\log q\) and a common rescaling of the individual factors to contractions.
The trace there is the sum divided by \(n\).
Both negative logarithmic integrals diverge.
Common rescaling changes each logarithm by a finite constant, and injectivity removes any issue about the atom at zero.
Thus a single such system would disprove both torsion-free assertions with fixed size and finite total coefficient norm.
No periodicity or commutation of the two automorphisms is needed.
The case with orders dividing two and three is related to [C1922 (2)](../claims/Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost).

The second proposal is the [three-row test of C1922](../claims/Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group).
For \(\alpha^2=\beta^3=\mathrm{id}\), \(0\ne u\in\mathbb ZG\), \(s\ge1\), put \(n=3s\) and seek
\[
 T=C(u)^{\oplus s}=UV,\qquad
 C(u)=\begin{pmatrix}
 u&-2\alpha(u)&0\\
 0&\beta(u)&-2\beta\alpha(u)\\
 -2\beta^2\alpha(u)&0&\beta^2(u)
 \end{pmatrix},\qquad
 U\in M_{n,r}(\mathbb CG),\quad V\in M_{r,n}(\mathbb CG),\quad r<n.       \tag{2}
\]
By that calculation \(r=2s\) with injective \(u\) forces divergence for \(u\).
At every \(r<n\) the implication to a torsion-free counterexample uses cases.
Under A0001 the nonzero scalar \(u\) is injective, and the kernel dimension of \(C(u)\) is a positive integer at most one by the two successive substitutions in C1922.
This forces dimension one, so the same argument applies.
On failure of A0001 use [C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail), possibly on a different group.
The necessary conditions below for (2) use no rank conjecture.
Augmentation already forces \(\sum_g u_g=0\) by [C1922](../claims/Yin_C_A1922_v1.md#testing-the-characteristic-zero-requirement).

The tests address the group-ring identities themselves.
They require no realization of the growing matrices in [C1222](../claims/Yin_C_A1222_v1.md#statement), their laws as in [C1999](../claims/Yin_C_A1999_v1.md#statement), or the prescribed columns, divisibility and interval conditions of [C2006](../claims/Yin_C_A2006_v1.md#statement) and [C2008](../claims/Yin_C_A2008_v1.md#statement).

### The paths of minimum valuation

For this test take any discrete group and rational factors \(U,V\) of sizes \(n\times r,r\times n\).
Fix a prime \(p\) and use the ordinary valuation \(v_p\), with \(v_p(0)=+\infty\).
At an outside cell \((i,k)\), a path uses an intermediate index \(j\), a nonzero coefficient at \(g\) of \(U_{ij}\), and a nonzero coefficient at \(h\) of \(V_{jk}\).
Its label is \(gh\) and its cost is the sum of the two valuations.
Let \(m_{ik}\) be the minimum cost there, infinite when the cell has no path.
Assume there is a perfect matching of finite cost.
This holds for rational factorizations in (2) by the diagonal, and for (1) with \(U=A,V=B\) by full regular rank of \(AB\) and the [matching bound of C512](../claims/Yin_C_A0512_v1.md#two-finite-matching-facts).

Keep all cells used in some minimum cost perfect matching and in each keep every path of cost \(m_{ik}\).
Use \(K_{ik}\) for the retained count and \(f_{ik}\) for the fraction of these paths whose label occurs exactly once among them.
Use zero for both numbers in discarded cells.
At each row \(i\) join a left term \((j,g)\) to the products \((k,gh)\) it reaches by retained paths.
At each column \(k\) join a right term \((j,h)\) to its products \((i,gh)\).
The two kinds of graphs are simple by group cancellation.

If none of these graphs has a four-cycle, then some minimum cost matching \(M\) satisfies
\[
                    \sum_{(i,k)\in M} f_{ik}> n-r .
                                                                    \tag{3}
\]
If also none has a six-cycle, then some minimum cost matching satisfies
\[
                    \sum_{(i,k)\in M} f_{ik}\ge n-r/2 .
                                                                    \tag{4}
\]
One matching attaining the maximum of the sum works in both.
In particular **(1) forces a four-cycle among the retained paths at every prime dividing \(q\)**.
Indeed each coefficient of \(q\alpha(A)\beta(B)\) at \((i,k)\) has valuation at least \(m_{ik}+v_p(q)\), since the automorphisms preserve the two coefficient lists at each \(j\).
A singleton retained label has coefficient of valuation exactly \(m_{ik}\) in \(AB\), even after all higher cost paths are included.
Hence (1) would give \(f=0\) everywhere in (3) at \(r=n\), contradicting that inequality.

For (2) over the rationals, divide \(u\) and \(U\) by the same scalar content and use \(p=2\).
A retained singleton is possible only at a diagonal cell of cost zero or at a cyclic off-diagonal cell of cost one.
Indeed the minimum coefficient valuations in these two kinds of entries are zero and one respectively, and the path minimum never exceeds the output minimum.
Thus if the four-cycle exclusion holds there must be more than \(n-r\) such cells on **one optimal matching**, and (4) requires at least \(n-r/2\) under both cycle exclusions.
At \(r=2s\) the latter requires at least \(2s\) cells.
At either kind of cell the number of singleton paths is bounded by the number of odd coefficients of the primitive \(u\).

#### Why the retained paths still form rectangles

Apply [the potential argument of C1493](../claims/Yin_C_A1493_v1.md#retaining-the-union-of-the-optimal-matchings) with scores \(-m_{ik}\) on occupied cells.
There are real \(a_i,b_k\) with \(m_{ik}\ge a_i+b_k\), with equality exactly on the union of the optimal matchings.
Indeed the adjusted score is at most the matched score in its column, strictly less away from this union, and negating the resulting upper bounds gives the assertion.
Any perfect matching using these equalities is optimal by summation.

For each \(j\) take the minimum of \(v_p(U_{ij,g})-a_i\) over all its left terms and of \(v_p(V_{jk,h})-b_k\) over all its right terms, where the subscript after the comma denotes a group coefficient.
If both lists are nonempty the two minima add to a nonnegative number, since any pair is a path.
A retained path uses two minimizing terms and the minima add to zero.
Conversely all pairs of those minimizing terms are retained at such a \(j\).
Discard empty or unused indices.
Consequently \(K_{ik}=\sum_j H_{ij}D_{jk}\) where \(H,D\) count the retained left and right terms.
This rectangular property is essential to the next estimate.

#### Counting the repeated labels

Use [C564's coupling of the two counts](../claims/Yin_C_A0564_v1.md#coupling-the-two-counts) on these rectangles.
Here the count uses the actual multiplicities and the singleton fractions need not be uniformly small.
At each product of multiplicity \(l\ge2\) give each ordered pair of distinct paths weight \(1/(l-1)\).
This gives total weight \((1-f_{ik})K_{ik}\) at \((i,k)\).
In a row the induced quadratic form on nonnegative weights on the left terms is at most \(\kappa\) times the square of their sum, and likewise on the right in a column.
With no four-cycles its diagonal vanishes and its off-diagonal entries are at most one.
Hence one may take \(\kappa=1-1/N\), where \(N\ge1\) bounds the number of terms in every one of the row and column graphs.
With both exclusions one can take \(\kappa=1/2\) by [C564 (9)](../claims/Yin_C_A0564_v1.md#coupling-the-two-counts), since every clique then uses a single product.

For positive \(x_i,y_k\) put \(Z_{ik}=x_i K_{ik} y_k\) and let \(R,C\) be its largest row and column sums.
Put \(P_j=\sum_i x_i H_{ij}\), \(Q_j=\sum_k D_{jk}y_k\), \(\xi_j=(Q_j/P_j)^{1/2}\).
Splitting \(x_i y_k\) on a pair of paths through \(j,j'\) as
\(x_i\sqrt{\xi_j\xi_{j'}}\) times \(y_k/\sqrt{\xi_j\xi_{j'}}\) and using Cauchy–Schwarz with the pair weights gives
\[
 \sum_{ik}(1-f_{ik})Z_{ik}
 \le\kappa
 \left(\sum_i x_i^2\Big(\sum_j H_{ij}\xi_j\Big)^2\right)^{1/2}
 \left(\sum_k y_k^2\Big(\sum_j D_{jk}/\xi_j\Big)^2\right)^{1/2}
 \le \kappa r\sqrt{RC}.
\]
For the last inequality bound the first squared factor by
\(\sum_i x_i^2(\sum_j H_{ij}Q_j)(\sum_j H_{ij}/P_j)\le Rr\).
Exchanging the lists gives \(Cr\) for the other factor.

By [C442's approximate diagonal scaling](../claims/Yin_C_A0442_v1.md#approximate-diagonal-scaling), along a sequence of positive scalings the row and column sums of \(Z\) tend to one.
Pass to a convergent subsequence of these bounded arrays.
The limit is doubly stochastic and supported on optimal cells.
By [C512](../claims/Yin_C_A0512_v1.md#two-finite-matching-facts) it is a convex combination of perfect matchings there.
The displayed inequality thus gives \(\sum_{(i,k)\in M} f_{ik}\ge n-\kappa r\) on at least one such matching, proving (3) and (4).

### Summing over the middle coordinates first

Here \(U,V\) may have arbitrary complex coefficients and the group is arbitrary.
Make a finite ordinary complex matrix with scalar indices \(x=(i,g)\), \(y=(k,h)\), omitting unused rows and columns, by
\[
             X_{xy}=\sum_{j=1}^r U_{ij,g} V_{jk,h}.                 \tag{5}
\]
All ranks of this matrix are ordinary complex ranks.
In particular \(\operatorname{rank}X\le r\), since the displayed product factors through \(\mathbb C^r\).
The block \((i,k)\) consists of all the pairs \((x,y)\) at that outside cell.
Suppose the nonzero blocks admit a perfect matching of the \(n\) block rows and columns.
This is automatic in the two applications above.
A coefficient of \(UV\) is the sum of the entries in one block having a common \(gh\).
The matrix (5) stays fixed under any constant change of basis at the \(r\) intermediate coordinates.

More generally partition the intermediate indices into sets \(J_l\).
Use \(x=(i,g,l),y=(k,h,l')\), with entries zero for \(l\ne l'\) and the sum in (5) restricted to \(J_l\) for \(l=l'\).
The matrix is a direct sum after reordering and hence has rank at most \(\sum_l |J_l|=r\).
Adding its entries at a common product in the same outside cell still recovers the corresponding coefficient.
Every test below applies to **each** such partition independently, including after any constant change of basis.
For (2) one may even replace \(U,V\) by \(UW,W^{-1}V\) for any invertible \(W\) over the complex group ring.
For (1) we test (9) on the original factors, or on new factors that still satisfy (1).

#### A bound for the ordinary rank

Partition the nonzero entries of each block into classes \(D\) in any way.
Call an entry \(e=(x,y)\) and write \(\omega_e=X_{xy}/|X_{xy}|\).
For sign \(\sigma\in\{+1,-1\}\) give two distinct entries of the same class weight
\[
       w^\sigma_{ef}=\max(0,\sigma\,\operatorname{Re}
                                  (\omega_e\overline{\omega_f})).
\]
All pair sums below are ordered.
For each block row \(i\) let \(a_i^\sigma\) be the maximum on probability vectors \(p\) on its scalar rows of
\[
        \sum_{D\text{ in row }i}
              \sum_{\substack{e,f\in D\\e\ne f}}
                            w^\sigma_{ef}\,p_{x(e)}p_{x(f)} .
\]
Define \(b_k^\sigma\) on the scalar columns of block column \(k\) by using \(y\) in place of \(x\).
Put
\[
      c^\sigma=\frac1n
       \sqrt{\Big(\sum_i a_i^\sigma\Big)\Big(\sum_k b_k^\sigma\Big)}.
\]
Repeated pairs are counted with multiplicity.
Even a pair with \(x(e)=x(f)\) is included in the row formula, and likewise on the other side.

One can choose \(X_0\) in the closure of the positive block row and column scalings of \(X\) such that, writing
\(F=\sum_{xy}|(X_0)_{xy}|^2\), for **every** such partition
\[
   \frac{n^2}{\operatorname{rank}X}\le F,\qquad
   F-n c^-\ \le\ \sum_D\left|\sum_{e\in D}(X_0)_e\right|^2
                           \ \le\ F+n c^+ .                         \tag{6}
\]
In particular, if every class sum vanishes in \(X\), then
\[
                      n\le (\operatorname{rank}X)c^-\le r c^- .     \tag{7}
\]

To prove the scaling assertion let the block row and column multipliers be positive with product one on each side.
Minimize the nuclear norm, the sum of the ordinary singular values, allowing limits of such scalings.
The infimum is strictly positive.
Choose one nonzero entry in each block on a perfect matching.
The product of their moduli is unchanged, and the nuclear norm bounds each modulus.
A bounded minimizing sequence has a convergent subsequence in the finite matrix space.
Scale its limit by a further common positive constant to have nuclear norm \(n\), obtaining \(X_0\).
Its rank is at most \(\operatorname{rank}X\) by continuity of minors.
Each block is either zero or a positive multiple of its original block, so every vanishing class sum persists.
The first inequality of (6) follows by Cauchy–Schwarz on the singular values.

Write \(X_0=LR^*\) using the square roots of the singular values on both sides of a singular value decomposition, so that
\(\|L\|_F^2=\|R\|_F^2=n\), where the subscript denotes the Frobenius norm.
Put \(p_x=\|L_{x,\cdot}\|_2^2\), \(q_y=\|R_{y,\cdot}\|_2^2\).
Then
\[
             \sum_{x\text{ in }i}p_x=\sum_{y\text{ in }k}q_y=1
                  \quad\text{for all }i,k .                        \tag{8}
\]
Indeed the limit is still minimizing under further scalings of product one on each side, by applying each fixed scaling to the minimizing sequence.
For a row scaling \(D\) this gives
\[
                    n\le \|D X_0\|_*\le\|DL\|_F\|R\|_F .
\]
The second inequality follows by pairing with the polar partial isometry of \(DX_0\) and applying Cauchy–Schwarz to the two factors.
Thus \(\|DL\|_F^2\ge n\).
Taking two block multipliers \(e^t,e^{-t}\) and differentiating the squared norm at \(t=0\) makes the two block masses equal.
Their sum over all blocks is \(n\), giving the first equality in (8), also for one block.
Column scaling gives the other one.

Now \(|(X_0)_{xy}|\le\sqrt{p_x q_y}\).
Expand the squares in (6) and separate the positive and negative cross terms.
Each of the two absolute contributions is at most
\[
  \sum_D\sum_{e\ne f\in D} w^\sigma_{ef}
       \sqrt{p_{x(e)}p_{x(f)}q_{y(e)}q_{y(f)}}
   \ \le\ \sqrt{\Big(\sum_i a_i^\sigma\Big)\Big(\sum_k b_k^\sigma\Big)}
\]
by Cauchy–Schwarz and (8).
Vanishing blocks contribute zero even though the weights use the original phases.
This proves (6).

#### Computing bounds from the incidence graphs

In a block row join each scalar row \(x\) to the classes \(D\) where it occurs, and in a block column join each scalar column \(y\) to the classes where it occurs.
Suppose each class is a matching of scalar rows with scalar columns.
This always holds when the classes are defined within blocks by the product \(gh\), or by \(\alpha(g)\beta(h)\), since a nonzero entry requires equal indices \(l=l'\).
At a fixed side and block, absence of four-cycles gives \(a_i^\sigma<1\) or \(b_k^\sigma<1\), respectively.
Indeed each off-diagonal ordered pair has weight at most one and the diagonal is absent, so the form is bounded by one minus the sum of squares of the probabilities.

With neither four-cycles nor six-cycles the bound for the negative sign improves to \(1/2\).
Use the [nonadjacent-coordinate argument of C442](../claims/Yin_C_A0442_v1.md#a-quadratic-inequality-on-the-blocks-of-a-row).
Join two scalar rows if they meet a common class.
Redistributing the mass of two nonadjacent positive coordinates with sum fixed makes the form affine, so one endpoint does not decrease it.
Iterate until the support is a clique.
Every pair in a clique with at least two vertices uses the same class, since a third vertex using a different class would give a four-cycle or a six-cycle.
In that class each vertex carries a single phase.
By \(\max(0,-t)\le (1-t)/2\) for \(-1\le t\le1\), the form is then at most
\((1-|\sum_x p_x\omega_{e(x)}|^2)/2\), where \(e(x)\) denotes the incident entry in that class.
The singleton form is zero.
The column calculation is identical with the incident scalar column in place of the scalar row.
The maxima in (6) also permit checks when these cycle bounds fail.

#### Comparing the two ways of multiplying the labels

In (1) use \(U=A,V=B\) in (5) and use first the classes of \(gh\), then those of \(\alpha(g)\beta(h)\), always inside the same block.
Denote the corresponding constants by \(c_1^\sigma,c_2^\sigma\).
Both arrays of class sums indexed by outside cells and group elements scale by the same block multipliers, so their ratio \(q\) persists in \(X_0\).
Thus (6) gives
\[
        q^2(F-nc_2^-)\le F+nc_1^+,\qquad
        q^2-1\le c_1^+ +q^2 c_2^-                                  \tag{9}
\]
since \(\operatorname{rank}X\le n\).
In particular, for \(q\ge2\) there must be a four-cycle in the first graphs or a four-cycle or six-cycle in the second.
Otherwise \(c_1^+<1\), \(c_2^-\le1/2\), and \(1+q^2/2\le q^2-1\).
This exclusion works even with complex coefficients.
The conclusion about integral logarithms above used integral inputs.
In contrast to (3), the bound (9) sees only the coefficients that survive summation over \(j\).

#### Two bounds on the width in the three-row test

For (2), within each block of \(X\) keep the classes of \(gh\) for every product outside the support of \(T_{ik}\).
Merge the other classes of that block into a single class.
Every class now sums to zero by the target identity and the vanishing augmentation.
One may also split the target support into any parts with coefficient sum zero and merge just within each part.
Consequently **every** such choice must satisfy
\[
                              c^-\ge 3s/r>1.                        \tag{10}
\]
In particular no choice can have every class a matching and all its incidence graphs free of four-cycles.
This holds for all widths and complex coefficients, without a division closure assumption.
The condition allows for all repetitions and cancellations in (5).

A different bound keeps the original product classes even on the target.
Let \(c^-\) now refer to this original partition.
Assign each \(z\in\operatorname{supp}u\) a weight \(d_z\ge0\), not all zero.
In every nonzero target cell carry these weights to the corresponding support elements by the same automorphism as in (2), ignoring the multiplier \(-2\).
Use zero weight outside the target support, including on zero cells.
Give every nonzero entry of \(X\) the resulting weight \(d_{xy}\) of its product \(gh\) in that cell and set \(d_{xy}=0\) at zero entries.
Let \(D_L,D_R\) be the maximum weighted degrees of a scalar row and a scalar column in this array, respectively, summing over **all** outside cells incident to the given scalar coordinate.
Then
\[
             \boxed{\quad \frac{3s}{r}\ \le\
                 c^- +D_L D_R
                       \frac{\sum_z |u_z|^2}{(\sum_z d_z|u_z|)^2} .\quad}     \tag{11}
\]

Indeed the class sums in (6) give the target scaled blockwise.
For a nonzero target cell its scaled coefficient list is a complex multiple of the corresponding permutation of the coefficients of \(u\), allowing the multiple zero.
Its weighted sum of absolute coefficients is bounded above by
\[
 L_{ik}=\sum_{x\text{ in }i,\ y\text{ in }k}d_{xy}\sqrt{p_x q_y}.
\]
Thus its squared Euclidean norm is at most \(L_{ik}^2\) times the fraction in (11).
By (8) and Cauchy–Schwarz, \(L_{ik}\le\sqrt{D_LD_R}\).
Summing over all entries before applying Cauchy–Schwarz gives \(\sum_{ik}L_{ik}\le n\sqrt{D_LD_R}\).
Consequently \(\sum_{ik} L_{ik}^2\le n D_LD_R\), which with (6) proves (11).

With neither four-cycles nor six-cycles in the original graphs, take all weights one.
The coefficient fraction is at most \(1/2\), since the zero augmentation bounds each \(|u_z|\) by half their sum.
Thus \(D_L=D_R=1\) excludes every \(r<3s\), even if merging in (10) introduces cycles.
For \(m\) coefficients of equal absolute value the fraction is \(1/m\).
In that case a necessary condition is
\[
                     D_LD_R\ge m(3s/r-1/2).
\]
In particular it is strictly above \(m/2\) at any saving of width, and at least \(m\) at \(r=2s\).

### What this excludes and what remains

For a direct application take any of the matrices (5), allowing the partition into \(J_l\).
Think of \(x\) as an edge from \(O_l\) to \(V_i\) and \(y\) as an edge from \(O_l\) to \(W_k\).
Use one edge \(V_i W_k\) for each class with zero coefficient sum in the chosen partition of that block, requiring that these classes exhaust the nonzero entries.
Assign one triangular face to every such entry.
The links at \(V_i,W_k\) are the two incidence graphs, retaining any parallel edges.
If these links are simple then each class is a matching.
The [link assumptions of C787](../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) at these two types of vertices give \(c^-\le 1/2\).
Thus (7) requires \(r\ge 2n\), and even simplicity and absence of four-cycles alone force \(r>n\).
In particular (2) cannot be realized by this pattern in characteristic zero.
One may use a quotient killing the target and group entries by the products in that quotient, provided its resulting classes have the stated links.
The argument imposes no condition on the kernel of that quotient.
It also allows arbitrary zero-sum classes without any quotient.
This tests the links of the **actual coefficient array**.
The conclusion need not apply to a presentation in which one scalar row or column has been split into several unrelated edges, or whose classes fail to cancel after summing the required entries.

The estimate [C564 (4)](../claims/Yin_C_A0564_v1.md#restrictions-from-four-cycles) counts repeated paths after a modular elimination.
Here (3) uses exactly the paths selected by the minimum cost assignment, and (6) uses the rank of the ordinary complex matrix even after cancellations at fixed \((i,g),(k,h)\).
The latter also tests nonzero target coefficients by (11), allowing arbitrarily many intermediate coordinates.
The [modular lifting bound of C1273](../claims/Yin_C_A1273_v1.md#statement) depends on the number of those coordinates.
For different analytic conditions see the result on [maximal independent column selections in C1959](../claims/Yin_C_A1959_v1.md#every-maximal-independent-set-of-columns-has-logarithmic-loss).

There is a concrete limitation to using (10) as an absolute rank estimate.
Take \(G=\langle t\rangle\cong\mathbb Z\), \(\alpha=\beta=\mathrm{id}\), \(s=1\), \(u=1-t^L\), \(L\ge4\), and write \(S\) for the cyclic matrix with ones at \((1,2),(2,3),(3,1)\).
At width three the factorization
\[
           U=(1-t)I_3,\qquad V=(I_3-2S)\sum_{j=0}^{L-1}t^j
\]
has the target in (2).
Use the sum over all intermediate coordinates in (5).
Each occupied cell has two scalar rows at \(1,t\) and \(L\) scalar columns at \(1,\ldots,t^{L-1}\), with opposite row entries of equal modulus.
Each of the \(L-1\) internal products pairs a positive entry with a negative one.
Merging the two outside products adds one more such pair.
Every block row has two occupied cells, so the two scalar rows with probabilities \(1/2,1/2\) give \(a_i^-=L\), which is the maximum by \(p(1-p)\le1/4\).
At each block column two adjacent powers with probabilities \(1/2,1/2\) give \(b_k^-\ge1\) using both incident cells.
Hence \(c^-\ge\sqrt L\) in (10), and even without the merger \(c^-\ge\sqrt{L-1}\) in (11).
The target is injective by the infinite order of \(t\) and invertibility of \(I_3-2S\), so no saving of width is possible here.
This example shows how the estimates for a particular array deteriorate with repeated label pairs, even on an abelian group.

For the periodic proposal the outstanding issue is an exact realization with repeated pairs that survives the tests for every available partition and basis.
The conditions do not supply one and give no finiteness bound on general torsion-free matrices.
Further searches confined to the indicated simple links cannot settle the proposal.
An informative next input would be a concrete group presentation and coefficient array with unavoidable repeated pairs, together with a torsion-freeness argument that survives these repetitions.

## Current assessment

[Selected decision](#decision-reviewed-incidence-obstructions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T03:58 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two discrepancy tests, width restrictions and graph conditions, including all quantifiers on paths, classes, weights, partitions and changes of basis. |
| argument | [Argument](#argument) | Implications of (1) and (2), optimal matching estimates (3)–(4), nuclear norm minimization (5)–(8), bounds (9)–(11), triangle application and cyclic limitation. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Discrepancy (4) there with the two singular laws fixed forces divergence of both losses. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Width test over the complex group ring, its rank cases, augmentation and consequences for logarithms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah implies a torsion-free example for the logarithmic question. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Matching bound for regular rank and decomposition of doubly stochastic matrices. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Potentials with equality just on the union of the optimal matchings. |
| dependency | [C564](Yin_C_A0564_v1.md#decision-reviewed-modular-products) | Pair weights on rectangles and the quadratic incidence bound under two cycle exclusions. |
| dependency | [C442](Yin_C_A0442_v1.md#decision-reviewed-rectangles) | Approximate scaling and reduction of the quadratic form to cliques. |
| support | [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Link hypotheses used only for the incidence comparison. |
| support | [C1273](Yin_C_A1273_v1.md#statement) | Modular bound for comparison. |
| support | [C1959](Yin_C_A1959_v1.md#every-maximal-independent-set-of-columns-has-logarithmic-loss) | Different conditions on independent columns. |
| support | [C1222](Yin_C_A1222_v1.md#statement) | Growing size construction for context. |
| support | [C1999](Yin_C_A1999_v1.md#statement) | Comparison with the associated laws. |
| support | [C2006](Yin_C_A2006_v1.md#statement) | Earlier requirements on columns and divisibility. |
| support | [C2008](Yin_C_A2008_v1.md#statement) | Earlier conditions on intervals. |

### Decision reviewed-incidence-obstructions

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:02 |
| status | proved |
| reason | I accept (1)–(11) with the stated graph hypotheses. The comparison links for C1959 now point to the section verified in R1982. The tests exclude the specified incidence patterns but allow repeated pairs and do not decide existence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two discrepancy tests, width restrictions and graph conditions, including all quantifiers on paths, classes, weights, partitions and changes of basis. |
| argument | [Argument](#argument) | Implications of (1) and (2), optimal matching estimates (3)–(4), nuclear norm minimization (5)–(8), bounds (9)–(11), triangle application and cyclic limitation. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Discrepancy (4) there with the two singular laws fixed forces divergence of both losses. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Width test over the complex group ring, its rank cases, augmentation and consequences for logarithms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah implies a torsion-free example for the logarithmic question. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Matching bound for regular rank and decomposition of doubly stochastic matrices. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Potentials with equality just on the union of the optimal matchings. |
| dependency | [C564](Yin_C_A0564_v1.md#decision-reviewed-modular-products) | Pair weights on rectangles and the quadratic incidence bound under two cycle exclusions. |
| dependency | [C442](Yin_C_A0442_v1.md#decision-reviewed-rectangles) | Approximate scaling and reduction of the quadratic form to cliques. |
| support | [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Link hypotheses used only for the incidence comparison. |
| support | [C1273](Yin_C_A1273_v1.md#statement) | Modular bound for comparison. |
| support | [C1959](Yin_C_A1959_v1.md#every-maximal-independent-set-of-columns-has-logarithmic-loss) | Different conditions on independent columns. |
| support | [C1222](Yin_C_A1222_v1.md#statement) | Growing size construction for context. |
| support | [C1999](Yin_C_A1999_v1.md#statement) | Comparison with the associated laws. |
| support | [C2006](Yin_C_A2006_v1.md#statement) | Earlier requirements on columns and divisibility. |
| support | [C2008](Yin_C_A2008_v1.md#statement) | Earlier conditions on intervals. |
| review | [R1982](../audits/reviews/Yin_R_A1982_v1.md#finding) | Independent review of both product tests, the matching and nuclear norm calculations, the graph and weight bounds, the cyclic example and all seven direct interfaces. |
