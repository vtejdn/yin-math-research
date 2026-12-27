---
author: Yin
---
# Width obstructions from the three links of a triangular presentation

A delegated strategy researcher for Yin derived the tests through (12) on 27 December 2026 UTC.
I checked the argument and added (13)–(16) to test arbitrary mixtures of the intermediate coordinates on the original arithmetic tables.

## Statement

This is a local construction test for the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It concerns the two products in [C2015](Yin_C_A2015_v1.md#why-look-at-the-two-products) and the periodic matrix in [C1922](Yin_C_A1922_v1.md#a-finite-sufficient-condition-over-a-torsion-free-group).
We test the link at the intermediate vertex together with the links at the two ends.
Allowing four-cycles at the ends and moving the right angles there does not work for the individual paths under the matching and cancellation conditions below.
Even after summation over intermediate indices, right isosceles triangles with the indicated links require at least \(2s+2\) intermediate coordinates for a strict saving and rule out transitive length data on the diagonal.
When the modular factors and their correction keep separate intermediate coordinates in this geometry, the [first factors alone](#a-lower-bound-on-the-width-of-the-modular-factors-alone) must use more than a quarter of the outer size if the full diagonal survives modulo the modulus.
With cancellation in a common quotient they need more than half.
For mixed parts, (12) instead forces a large ordinary rank on the entries canceled exactly between the two sets of integral factors.
The bounds for a middle link without four-cycles also test the actual target coefficients without any assumption about a quotient.
On the arithmetic tables of [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) a separate count forces many four-cycles with positive coefficient product on every selection of one scalar entry per diagonal block.

Keeping the two group labels separately in (13) gives the bound (14) for the right isosceles test with any grouping.
On the original arithmetic table it forces a width at least \((2-o(1))n_0\) even after a correction divisible at each pair of labels and an arbitrary constant change of intermediate basis.
The hypotheses for this last exclusion are specified in [(15)–(16)](#keeping-the-two-labels-of-the-arithmetic-product).
No conclusion about arbitrary integral group-ring matrices follows from these geometric tests.

## Argument

### The targets and the arithmetic error

Each group-ring entry below has finite support.
For a torsion-free group \(G\), take automorphisms \(\alpha,\beta\) with \(\alpha^2=\beta^3=\mathrm{id}\), a nonzero \(u\in\mathbb ZG\), \(s\ge1\) and \(n=3s\).
Seek a factorization over \(\mathbb CG\) of
\[
  T=\begin{pmatrix}
       u&-2\alpha(u)&0\\
       0&\beta(u)&-2\beta\alpha(u)\\
       -2\beta^2\alpha(u)&0&\beta^2(u)
     \end{pmatrix}^{\oplus s}
   =UV,\qquad
   U\in M_{n,r}(\mathbb CG),\quad V\in M_{r,n}(\mathbb CG),\quad r<n.       \tag{1}
\]
As in [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products), a single example would suffice for both negative answers.
If complex strong Atiyah holds, the nullity of the three rows is an integer between \(3-r/s>0\) and one in the regular representation, using the sum of the group traces on the diagonal.
Thus the two orbit identities hold and the omitted-zero logarithm of \(u\) is \(-\infty\).
In the other case [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) supplies a possibly different torsion-free example.
The argument needs the genuine identity over \(\mathbb CG\).

In particular, suppose a modular construction with lifts \(U_0,V_0\) of width \(r_0\) gives
\[
                 U_0V_0=T+bZ,\qquad Z=U_1 V_1
\]
with \(b>1\) an integer and the correction of width \(r_1\).
Correcting by a second set of intermediate coordinates gives \(U=(U_0,-bU_1)\), \(V=(V_0^{\mathsf T},V_1^{\mathsf T})^{\mathsf T}\), of width \(r_0+r_1\).
The lower factor is just the vertical stack of the two arrays.
The tests apply to the combined factors, including after any invertible change of intermediate coordinates over the group ring.
The [integral quotient in C1108](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) motivates this test.
Its actual Schur complement and the [invertible versions in C1222](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) and [C1620](Yin_C_A1620_v1.md#statement) have a different target and growing size.
Nothing here presupposes a factorization of their arithmetic errors with the desired width.

A second possible construction, independent of the periods, is
\[
                       AB=q\,\alpha(A)\beta(B)                       \tag{2}
\]
with injective integral \(n\)-square matrices and an integer \(q>1\), now allowing any \(n\).
The implication to divergent logarithms uses only the equality of the two marginal singular laws as in [C2015](Yin_C_A2015_v1.md#why-look-at-the-two-products).
The test at the middle vertex for (2) also applies over \(\mathbb CG\) with \(0<|q|\ne1\).

### The link at the intermediate vertex

Take \(U,V\) from (1), or \(U=A,V=B,r=n\) in (2).
For any partition \((J_l)\) of the intermediate coordinates put
\[
 X_{xy}=
 \begin{cases}
 \displaystyle\sum_{j\in J_l} U_{ij,g}V_{jk,h},&l=l',\\
 0,&l\ne l',
 \end{cases}
 \qquad x=(i,g,l),\quad y=(k,h,l').
\]
Here the extra subscripts on the group-ring entries denote their complex coefficients.
The scalar rows with the same \(i\) form a block row and similarly for \(k\).
This is the [ordinary matrix of C2015 (5)](Yin_C_A2015_v1.md#summing-over-the-middle-coordinates-first), of complex rank at most \(r\) by direct sum.
In each block summing by \(gh\) gives the coefficients of the product.
The middle links are the bipartite support graphs of the separate summands, with vertices \(x,y\) and edges the nonzero entries.
Their disjoint union is the support graph of \(X\).

Suppose the support graph of an arbitrary finite complex matrix \(X\) has no four-cycle.
Give its edges nonnegative weights of total \(M>0\), with row and column sums \(p_x,q_y\).
Then
\[
           \operatorname{rank} X >
             \frac{M^2}{\sum_x p_x^2+\sum_y q_y^2}.                  \tag{3}
\]
In fact there exists a nonnegative array with these margins whose sum of squared entries can be subtracted from the denominator in a non-strict bound.

To see this, adapt [the scaling argument of C442](Yin_C_A0442_v1.md#approximate-diagonal-scaling) to the given margins.
Write \(w_{xy}\) for the chosen weights and minimize
\[
   \sum_{X_{xy}\ne0}\bigl(|X_{xy}|^2 e^{a_x+b_y}-w_{xy}(a_x+b_y)\bigr)
                 +\epsilon(\|a\|_2^2+\|b\|_2^2)
\]
over real vectors.
The sum without the penalty is bounded below term by term, including at zero weights.
Comparison with the value at zero gives \(\|(a,b)\|_2=O(\epsilon^{-1/2})\) at a minimizer, which exists by coercivity.
The gradient equations show that the row and column sums of \(|X_{xy}|^2 e^{a_x+b_y}\) converge to \(p_x,q_y\).
Take a convergent subsequence of the matrices \(X_{xy}e^{(a_x+b_y)/2}\) as \(\epsilon\downarrow0\), using bounded total squared norm.
Call the limit \(H\).
Its rank is at most \(\operatorname{rank} X\) by continuity of minors.
Two different rows share at most one nonzero column, so
\[
  \operatorname{Tr}((HH^*)^2)
   =\sum_x p_x^2+\sum_y q_y^2-\sum_{xy}|H_{xy}|^4 .
\]
Indeed the off-diagonal squared inner products sum separately in each column.
Now apply Cauchy–Schwarz to the nonzero eigenvalues of \(HH^*\), of total \(M\).
The last sum is strictly positive.
In particular a matching of \(h>0\) scalar edges forces rank strictly above \(h/2\).

Suppose a perfect matching of the \(n\) block rows and columns uses blocks each containing two nonzero entries in distinct scalar rows and distinct scalar columns.
Their union supplies \(2n\) disjoint edges.
Thus at \(r\le n\) **every such selection of scalar rows and columns induces a four-cycle**, by applying (3) just to that submatrix.
The two edges need not have the same product.

For (2) there is a perfect matching of nonzero product blocks by [C512](Yin_C_A0512_v1.md#two-finite-matching-facts), since \(AB\) has full regular rank.
If a nonempty block of \(X\) contains no two disjoint edges, it is a star, with a common scalar row or column.
All its entries then have the same \(l\), and both \(gh\) and \(\alpha(g)\beta(h)\) are injective on the edges by group cancellation.
The two coefficient lists would have the same nonzero Euclidean norm before the factor \(q\), contradicting (2).
Hence the four-cycle test applies at every partition, without any condition on the two end links.

#### Counting four-cycles with the coefficient signs retained

On the scalar rows and columns of **any** matching of \(h>0\) entries, let \(R_+\) count four-cycles satisfying
\[
           \operatorname{Re}(X_{xy}\overline{X_{x'y}}
                              X_{x'y'}\overline{X_{xy'}})>0 .
\]
Count an unordered pair of rows and an unordered pair of columns once.
For \(r\ge\operatorname{rank}X\) one has
\[
            4R_+\ \ge\ h\left(h/r-2+1/h\right)_+^3 .                \tag{3a}
\]
In particular the forced four-cycle in the preceding test can be required to have this sign.

Use the same scaling on the matched square with unit weights on the matching, this time allowing four-cycles.
The array \(P_{xy}=|H_{xy}|^2\) is doubly stochastic.
Cauchy–Schwarz gives \(\operatorname{Tr}((HH^*)^2)\ge h^2/r\).
The terms with a repeated row or repeated column sum to \(2h-\sum P_{xy}^2\le2h-1\).
Positive real parts among the remaining terms require the same strict sign in \(X\) by positive diagonal scaling and passage to the limit.
For the absolute values \(w=|H_{xy}H_{x'y}H_{x'y'}H_{xy'}|\) of the ordered terms,
\[
                           \sum_{x,x',y,y'} w^{3/2}\le h .
\]
Indeed \(w^{3/2}\) is the geometric mean of the four products of three of the corresponding \(P\) entries.
Each product sums to \(h\) over all four indices by summing first at the leaves of the resulting path.
Use the arithmetic-geometric mean inequality.
Hölder's inequality on at most \(4R_+\) positive terms gives \(h^2/r-2h+1\le(4R_+)^{1/3}h^{2/3}\), proving (3a).

For \(L\ge0\), at most
\[
                           2r\bigl(2+(2L)^{1/3}\bigr)               \tag{3b}
\]
matched pairs have either endpoint in at most \(L\) of these four-cycles.
Indeed take just the \(t>0\) pairs with such a row endpoint.
The restricted square has at most \(tL/2\) counted cycles, since each uses two rows.
Apply (3a) there and then repeat for columns.
The assertion concerns incidence at a vertex and does not say that the matched edge itself lies in a four-cycle.

The cubic power in (3a) is sharp for ordinary matrices.
For \(r\) diagonal blocks each consisting of an all-ones \(j\)-square, the full diagonal gives \(h=rj\), rank \(r\) and \(4R_+=4r\binom j2^2=h j(j-1)^2\).
The ratio to the right side of (3a) tends to one as \(j\) tends to infinity.

#### On one arithmetic table

Use the [parameters and weights of C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights) in this subsection, in particular its \(s,\beta,\delta\).
For a nonempty table \(g\) and a prime \(p\) in it, [C1108 (12)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) yields
\[
              U_gV_g\equiv (Q_g/p)w_p(\zeta-1)D_g\pmod p .
\]
Indeed after multiplication by \(Q_g\) the other terms are divisible by \(p\), using the integrality of (10) and (11) there.
The scalar multiplier is a unit modulo \(p\) by (3) there.
The [binomial coefficients in \(D_g\)](Yin_C_A1108_v1.md#triangles-and-interpolation) are units at \(p\) since \(N=O(P^{1-\delta})<p\) for sufficiently large \(P\).
The two group elements on each diagonal remain distinct since \(\zeta\) has infinite order.

Thus each diagonal block has a nonzero entry in the ordinary complex array for every partition of the \(m_g\) intermediate coordinates.
Select one such entry per diagonal block and keep the induced \(n_0\)-square scalar array.
The same reasoning applies to any integral lifts with the displayed congruence and the same width.
Put \(\gamma=\beta-20\delta>0\).
Since \(m_g\le m_0+O(SP^9)\) and \(n_0=RSs^{21}\), [C1108 (2)](Yin_C_A1108_v1.md#parameters-and-the-split-weights) gives \(m_g/n_0=O(P^{-\gamma})\).
Consequently (3a) gives \(\Omega(n_0P^{3\gamma})\) four-cycles of positive real part on **every** such selection.
For any \(L=o(P^{3\gamma})\), all but \(o(n_0)\) selected pairs have both endpoints in more than \(L\) such four-cycles by (3b).
This remains true on the selected subarray if the correction uses separate intermediate parts.
The count concerns the scalar array of the product, which may have different links from the original presentation.
It explains why keeping this table and removing four-cycles at its middle vertices cannot work even if one is free to change the integral lifts.

### The target coefficients without a quotient

In (1) write \(m=|\operatorname{supp}u|\).
Each of the \(2n\) prescribed nonzero blocks has at least \(m\) entries in \(X\).
If \(m=1\), augmentation already excludes (1) by [C1922](Yin_C_A1922_v1.md#testing-the-characteristic-zero-requirement).
Suppose the middle links have no four-cycle.
On a diagonal block which is a star distribute mass one uniformly on its \(m\) entries.
There are exactly \(m\) because its product labels are distinct.
On any other diagonal block give half to each of two disjoint edges.
The sum of squared margins per block is at most \(1+1/m\).
Thus \(r>nm/(m+1)\), excluding width \(2s\) also at \(m=2\).

For \(m\ge3\) the two matchings together give a stronger obstruction.
Let \(a_0\) count the block rows and block columns where **both** prescribed blocks are stars centered at the same scalar vertex.
Then
\[
       r>\frac{n^2}{n+c_m a_0},\qquad
       c_3=\tfrac14,\qquad c_m=\frac{m+1}{2m^2}\quad(m\ge4).         \tag{4}
\]
In particular a saving requires \(a_0>n(n-r)/(r c_m)\).
Also \(a_0\le n\) since the two ends of a prescribed block cannot both be centers.
For example \(m\ge4\) and \(s=2\) already exclude every \(r<6\), since \(6/(1+5/32)>5\).

For the calculation use the preceding distribution in each prescribed block, then give that block total mass \(1/2\).
Each block row and column now receives mass one.
The distributions before halving, considered at either vertex of a prescribed block, have three possible types.
Write \(A\) for a point mass at a star center, \(L\) for the uniform distribution on the \(m\) leaves and \(D\) for the two equal masses in a nonstar block.
The squared norm of the average of two contributions, less \(1/2\), has the following upper bounds.
\[
\begin{array}{c|ccccc}
 \text{pair}& AL & AD & LL & LD & DD\\ \hline
 \text{bound}&-\tfrac14+\tfrac{3}{4m}&\tfrac18&
  -\tfrac12+\tfrac1{2m}+\tfrac1{2m^2}&-\tfrac38+\tfrac{3}{4m}&0
\end{array}
\]
For \(AA\) the excess is \(1/2\) at equal centers and zero otherwise.
In \(LL\) the centers lie in distinct opposite blocks and can share at most one leaf, by the four-cycle hypothesis.
The remaining bounds follow by bounding the inner product by the smaller maximum entry.

Let \(a,b,c,d,e\) count \(AA,AL,AD,LL,LD\), respectively.
Each star contributes one \(A\) and one \(L\), so \(e=2a+c-2d\).
The total excess over \(n\) is therefore at most
\[
 \frac{a_0}{2}+\left(-\frac34+\frac{3}{2m}\right)a
 +\left(-\frac14+\frac{3}{4m}\right)(b+c)
 +\left(\frac14-\frac1m+\frac1{2m^2}\right)d .
\]
At \(m=3\) the last coefficient is negative.
For \(m\ge4\) use \(d\le a+c/2\), after which the coefficients of \(b,c\) are nonpositive and that of \(a\) is \(c_m-1/2<0\).
Using \(a\ge a_0\) gives (4) by (3).

#### Putting the arithmetic error in a separate factor

Return to \(U_0V_0=T+bZ\), with \(U_0,V_0,Z\) integral and \(Z=U_1V_1\) over \(\mathbb CG\).
Choose any partition keeping the two sets of intermediate coordinates separate.
Suppose both resulting middle graphs have no four-cycle.
Write \(c\) for the positive greatest common divisor of the coefficients of \(u\).

If \(b\nmid c\) and every diagonal entry of \(Z\) is nonzero, then \(r_0+r_1>n\).
Indeed the diagonal entries of \(U_0V_0\) are nonzero modulo \(b\).
In each diagonal block there is at least one scalar edge from this product and at least one from the correction.
These two edges are disjoint because they have different intermediate parts, so (3) applies to their union over the diagonal.
By contraposition, if the two diagonal conditions hold and \(r_0+r_1\le n\), then (3a) forces a four-cycle with positive real part even on the endpoints of **any** one such pair per diagonal position.

Return to the four-cycle exclusion and suppose \(m\ge3\), \(b\nmid 2c\) and \(r=r_0+r_1<n\).
All prescribed nonzero cells are then nonzero modulo \(b\).
At every vertex counted in \(a_0\) both prescribed cells already have a contribution from the first product.
Neither cell can have a scalar edge from the correcting coordinates, as this would give two disjoint edges.
Consequently \(Z\) must vanish on both prescribed cells at more than \(n(n-r)/(r c_m)\) of the block rows and columns combined.
At each such vertex the first product alone gives both exact coefficients in the group ring with the same scalar center.
This restricts how the error may be distributed even when many of its entries are allowed to vanish.

#### Applying the test before a modular lift

In the [polynomial lifting test of C1922 (6)](Yin_C_A1922_v1.md#an-arithmetic-test-with-no-bound-on-the-matrix-sizes), one can form \(X\) with the integer polynomials before any evaluation.
Suppose the graph on its nonzero polynomial entries has no four-cycle.
Even if the equations on \(t\) specified block rows and columns in total were omitted, the height inequality there requires
\[
             r+t> \frac{nm}{m+1},\qquad
             r+t> \frac{n}{1+c_m}\quad(m\ge3)
\]
where the first inequality applies for \(m\ge2\).
Indeed if \(r+t\ge n\) this holds directly.
Otherwise the height test gives a complex specialization on the retained blocks.
Evaluate the same factors on the full array.
Each remaining edge was already present formally.
Restore each omitted row and then each omitted column by a separate intermediate coordinate for its error, using zeros on the rows already restored.
With a separate singleton part for each new coordinate its middle link is a star or empty.
The disjoint union still has no four-cycle, so the two bounds follow from the preceding tests, using \(a_0\le n\).
Testing only the graph of nonzero residues does not verify the hypothesis on the polynomial entries.

### Nonobtuse angles at the individual paths

Take the singleton partition \(J_j=\{j\}\).
In each block partition all nonzero entries into classes.
Make one triangle for each such entry, with sides indexed by its row \(x\), column \(y\) and class \(D\).
The sides \(x,y\) meet at the intermediate vertex \(O_j\), the sides \(x,D\) at \(V_i\) and the sides \(y,D\) at \(W_k\).
Use the incidence graphs of these sides at each vertex as the links.
Assume they are simple, equivalently each class is a matching, and put positive angles at the corners with sum at most \(\pi\) per triangle.
Require each angle to be at most \(\pi/2\) and every simple link cycle to have angular length at least \(2\pi\).
These are finite conditions.
No geometric realization theorem is needed for the obstruction.

For (1), assume in addition that each class sums to zero.
This includes grouping by product in a quotient killing \(u\) and its five other displayed translates whenever the matching condition holds.
One can also merge zero-sum parts of the target as in [C2015 (10)](Yin_C_A2015_v1.md#two-bounds-on-the-width-in-the-three-row-test) subject to the same condition.
**Under these assumptions there is no width \(r<n\)**, even with different angle assignments at individual entries.

Indeed, the link at \(O_j\) is a complete bipartite graph on the two nonzero term lists.
Discard unused coordinates.
If both lists have at least two terms, every edge of this link belongs to a four-cycle.
All four angles must be \(\pi/2\), so the angles at both ends of each such triangle are strictly below \(\pi/2\).
Every remaining coordinate has a single term on at least one side and hence contributes in only one block row or only one block column.
Let \(t\) count these latter coordinates and select one such row or column for each.
Start with the diagonal matching of (1) and remove each matched pair meeting a selected row or column.
There are \(l\ge n-t>0\) pairs left.
Restrict to the square of these block rows and columns.
All entries of the \(t\) coordinates have disappeared, with the other class sums still zero since we removed whole blocks.
The block matching survives, and no row or column link of the remaining entries has a four-cycle by the strict angular inequality.
By [C2015 (6)–(7)](Yin_C_A2015_v1.md#a-bound-for-the-ordinary-rank) and its [four-cycle estimate](Yin_C_A2015_v1.md#computing-bounds-from-the-incidence-graphs), the ordinary rank is strictly greater than \(l\).
It is at most \(r-t<l\), a contradiction.

For integral matrices in (2), take as classes the actual products \(gh\) within each block.
The same nonobtuse angle conditions exclude (2) **without** assuming zero class sums.
Use a perfect matching of nonzero product blocks and make the same deletion.
If \(t=n\), all the middle links lack four-cycles, already excluded by (3).
Otherwise \(l\ge n-t>0\).
Choose a prime dividing \(q\) and take all paths of minimum valuation at the cells of the optimal matchings of this restricted square, as in [C2015 (3)](Yin_C_A2015_v1.md#the-paths-of-minimum-valuation).
Every such path has a second retained path of the same product in the cell.
Indeed a singleton would have valuation exactly the minimum after collection, while the right side of (2) has all valuations strictly larger there.
The deletion removed all terms of the discarded coordinates on both sides in this square.
The remaining end links still have no four-cycles.
Thus (3) of C2015 requires a strictly positive sum of singleton fractions on some matching, since the width \(n-t\) is at most \(l\).
This is impossible.

### Right isosceles triangles after summing coefficients

Allow arbitrary \(J_l\) again.
Keep the simple links, zero class sums and cycle condition in the preceding construction for (1), using \(O_l\) for the corresponding intermediate vertex.
Now take right isosceles triangles with unit legs, requiring one consistent length for each indexed side.
This is the metric of [C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) with the right angle allowed at any of the three vertices.
Every such array satisfies
\[
                               r>2n/3=2s .                           \tag{5}
\]

Order the scalar rows and columns by the lengths of their sides, putting unit lengths first.
There is exactly one long side of length \(\sqrt2\) per triangle.
Thus
\[
                        X=\begin{pmatrix} C&E\\ F&0\end{pmatrix}.
\]
The classes in \(C\) have long side \(D\) and are contained wholly in \(C\).
All remaining classes are contained in the union of \(E,F\), and may meet both.
Both end angles in \(C\) equal \(\pi/4\), so the two end links restricted to \(C\) have neither four- nor six-cycles.

Use any perfect matching of nonempty blocks of \(X\).
On its blocks let \(a\) count those meeting \(C\) and \(b\) those meeting the union of \(E,F\), so \(a+b\ge n\).
For \(a>0\), restrict \(C\) to the corresponding \(a\) block rows and columns.
All its classes still sum to zero.
The matching and the bound \(c^-\le 1/2\) in [C2015 (6)–(7)](Yin_C_A2015_v1.md#computing-bounds-from-the-incidence-graphs) give
\[
                         \operatorname{rank}X\ge\operatorname{rank}C\ge 2a .
\]
This bound holds also at \(a=0\).

On each of the \(b\) blocks choose one nonempty class with short \(D\).
It has at least two entries by cancellation, in distinct scalar rows and columns by simplicity.
They give a matching of size \(2b\) in the matrix obtained by replacing \(C\) by zero.
Its middle links have neither four- nor six-cycles, as the angles at \(O_l\) for both \(E,F\) equal \(\pi/4\).
The rank of this matrix is \(\operatorname{rank}E+\operatorname{rank}F\), at most \(\operatorname{rank}X\).
Indeed the range of \(X\) projects onto the range of \(F\) in the lower coordinates and contains the range of \(E\) in the kernel of that projection.
For \(b>0\), (3) now gives \(\operatorname{rank}X>b\).
If \(a\le n/3\), then \(b\ge 2n/3\) and this gives (5) directly.
If \(a>n/3\), use the first bound.

In particular, at every strict saving,
\[
                 n-r<a\le r/2,\qquad n-r/2\le b<r .               \tag{6}
\]
On every matching at least \(n-r+1\) blocks use exclusively long \(D\) and at least \(n-\lfloor r/2\rfloor\) exclusively short \(D\).
This also tests a proposed symmetry on just **one** coefficient.
Fix \(z\in\operatorname{supp}u\).
At each diagonal block of (1) choose any entry contributing to the corresponding translate of \(z\).
Such an entry exists since the coefficient is nonzero.
The lengths of the class sides of these entries cannot all agree.
For example, a construction carrying the entries and classes isometrically and transitively over these diagonal positions by the period-three action and permutations of the copies cannot work at any strict saving.
This conclusion does not assume that group automorphisms alone induce isometries of a proposed complex.

#### A larger necessary width after summing

Still under these right isosceles assumptions, a strict saving requires
\[
          r\ge 2s+2,\qquad
          r-2s\ge \frac{s}{1+2(3s)^{1/3}}.                         \tag{7}
\]
In particular even \(s=2\) cannot work.
Restrict the matrix with \(C\) replaced by zero to the \(k=2b\) matched scalar rows and columns.
Use weights one on their matching in the proof of (3).
The limiting matrix \(H\) has all squared row and column norms one.
Let \(d\) denote the average degree of its support graph, with \(kd\) edges.
Cauchy–Schwarz gives \(\sum |H_{xy}|^4\ge k/d\), hence
\[
                      r\ge \frac{k}{2-1/d}=b+\frac{b}{2d-1}.        \tag{8}
\]

For \(d\ge2\) one has \(d+d(d-1)^2\le k\).
This is the girth-eight case of the irregular Moore bound of Alon, Hoory and Linial, as stated in [Ajesh Babu and Radhakrishnan, Theorem 1, p. 1](../literature/pdf/BR10b--arxiv-v1.pdf#page=1).
Here is a direct count for this application.
Any degree-one vertex lies on an isolated edge by the equality of all squared norms.
Delete these components, leaving \(k'\le k\) vertices on each side and average degree \(d'\ge d\).
With \(d_v\) denoting the remaining degrees, the number of paths of length three from left to right is
\[
       \sum_{xy\ \mathrm{edge}} (d_x-1)(d_y-1)
                     \ge k'd'(d'-1)^2.
\]
Indeed the average of \(\log(d_x-1)\) over edges is at least \(\log(d'-1)\) by convexity of \(t\log(t-1)\) on \(t\ge2\) and averaging \(d_x\log(d_x-1)\) over the left vertices.
Use the same inequality at the other end and the arithmetic-geometric mean inequality.
These paths have distinct ordered endpoint pairs and none joins neighbors, by the exclusions of cycles of lengths four and six.
Adding the edges gives \(k'd'(1+(d'-1)^2)\le(k')^2\), as claimed.

Thus \(d\le 1+(2b)^{1/3}\), also when \(d<2\).
By (6) and (8),
\[
 \frac32(r-2s)\ge r-b\ge \frac{b}{1+2(2b)^{1/3}}
             \ge \frac{3s/2}{1+2(3s)^{1/3}},
\]
using monotonicity of the fraction and \(b\ge n-r/2>3s/2\).
If \(r=2s+1<3s\), then \(s\ge2\), \(a\le s\) and \(2s\le b<2s+1\).
Consequently \(b=2s\) and (8) requires \(d\ge s+1/2\).
But \((s+1/2)(1+(s-1/2)^2)>4s=k\) for \(s\ge2\), starting with \(65/8>8\) and increasing in difference.
This proves (7).

#### A lower bound on the width of the modular factors alone

The preceding argument also tests the arithmetic construction before paying for the error.
Suppose \(r<n\) and let \(Y\) be any complex matrix supported on the nonzero positions of \(X\), of ordinary rank at most \(w\).
For instance, on a union of parts \(J_l\) of total width \(w\), one may use the corresponding direct summand of \(X\), extended by zero.
If \(Y\) meets \(h\) blocks on a perfect matching of nonempty blocks of \(X\), with \(h>r/2\), then
\[
                          w>\tfrac12(h-r/2).                        \tag{9}
\]
Indeed at most \(r/2\) of the matching blocks have any entry in \(C\).
At each of the other occupied positions take one entry of \(Y\).
These choices give at least \(h-r/2\) disjoint scalar edges in the matrix obtained from \(Y\) by setting its short-row, short-column corner to zero.
As for \(X\), this operation does not increase rank, and the remaining support has no four-cycle.
Apply (3).
If one can choose two disjoint entries of \(Y\) at each such position, the lower bound doubles.

In particular, take \(U_0V_0=T+bZ\) with integral \(U_0,V_0,Z\) and a separate factor for the error as above, with the integer modulus again denoted by \(b\).
Use any grouping keeping those two sets of coordinates separate and assume \(b\nmid c\), where \(c\) is the content of \(u\).
Take the first set for \(Y\).
Its product is nonzero modulo \(b\) on the whole diagonal, so (9) requires
\[
                       r_0>\tfrac12(n-r/2)>n/4 .                   \tag{10}
\]
No condition on which entries of \(Z\) vanish is needed.
In particular even allowing an arbitrary correction of width less than \(n-r_0\) cannot work in this geometry for a first product of width \(o(n)\).
This rules out keeping a separate table of the relative width of [C1108](#on-one-arithmetic-table) if it meets the whole diagonal, including a direct sum of such tables on disjoint portions covering that diagonal.
It does not assert that the original tables already have the periodic target.

There is a stronger obstruction if the classes are the products in a quotient where all entries of \(T\) vanish.
In each diagonal block there is an entry of \(Y\) nonzero modulo \(b\).
Its class sum restricted to \(Y\) vanishes modulo \(b\) since the quotient image of \(U_0V_0\) equals \(b\) times that of \(Z\).
There must be another entry of \(Y\) in that class, disjoint from the first by simplicity.
Consequently
\[
                             r_0>n-r/2>n/2 .                        \tag{11}
\]
The same conclusion holds if every class sum in \(Y\) is divisible by \(b\), for example when the correcting factors are integral and one is multiplied by \(-b\) before concatenation.

If also every diagonal entry of \(Z\) is nonzero, (9) applied to the other set gives \(r_1>(n-r/2)/2\).
Together with (11) this requires \(r>6n/7\).
If every class sum in the correcting set vanishes exactly and every diagonal entry of \(Z\) is nonzero, the doubled bound applies to each set, giving \(r>2n-r\), impossible.
Indeed the sums of both parts vanish separately in that case.

#### Cancellations required when the intermediate coordinates are mixed

Even with a partition mixing the two sets, the arithmetic factors leave a constraint on exact cancellations.
Take integral \(U_0,V_0,U_1,V_1\) and the displayed concatenation with \(-bU_1\).
Retain \(b\nmid c\) and the right isosceles hypotheses on the **combined** array, with classes given by products in a quotient killing \(T\).

Form \(Y_0\) on the same scalar indices by summing just the first set of terms inside each part.
Include all scalar indices before cancellation, extending \(X\) by zero where necessary.
Then \(\operatorname{rank}Y_0\le r_0\), by the separate ordinary factorization on each part.
Moreover \(X-Y_0\) has every entry divisible by \(b\).
Let \(K\) agree with \(Y_0\) where \(X=0\) and be zero elsewhere.
Thus the nonzero entries of \(K\) are nonzero multiples of \(b\) canceled exactly by the second set at the same scalar positions.

The matrix \(Y=Y_0-K\) is supported on \(X\) and agrees with \(Y_0\) modulo \(b\).
It still has a nonzero residue in every diagonal block and each of its class sums vanishes modulo \(b\).
The doubled bound in (9) therefore gives
\[
           r_0+\operatorname{rank}K\ \ge\ \operatorname{rank}Y
                 > n-r/2,\qquad
           \operatorname{rank}K>n-r/2-r_0.                          \tag{12}
\]
A nonzero minor of order \(\operatorname{rank}K\) selects that many canceled positions in distinct scalar rows and columns by determinant expansion.
For a first width \(o(n)\), more than \((1/2-o(1))n\) such positions are necessary.
For instance if the absolute value of each entry of \(Y_0\) is strictly below \(b\), no such cancellation is possible.
The estimate uses the actual grouping of the integer lifts, so changing those lifts may change \(K\).
Its lower bound is on the rank of the entries removed by the support restriction.
Restriction to selected entries can increase ordinary rank, and the bound gives no contradiction just from the small width of \(Y_0\).

### Keeping the two labels of the arithmetic product

For the specific factors of C1108 we can go further than (12).
For any product \(UV\) define the ordinary coefficient array before multiplying the two labels by
\[
      B_{(i,g),(k,h)}=\sum_{j=1}^r U_{ij,g} V_{jk,h}.                \tag{13}
\]
This is the single-part array.
In every partition, each of its nonzero positions comes from at least one nonzero entry of \(X\) in the same position with the part index added.
Therefore any matching of entries of \(B\) within a block lifts to a matching in that block of \(X\).
The conclusion holds even if some terms were canceled exactly.
Also (13) is unchanged by any constant invertible complex change of intermediate coordinates.

Suppose that in each of \(n\) blocks on a perfect matching of blocks there is a matching of at least \(M>0\) entries of \(B\).
Use the right isosceles, consistent lengths, simple links, zero class sums and cycle hypotheses above for **one** partition of the combined factors.
No periodic target or quotient is needed here.
Then
\[
                       r\ge \frac{2M}{M+4}\,n .                     \tag{14}
\]
In fact let \(a\) count the matched blocks meeting \(C\).
As in (5), \(r\ge 2a\).
The remaining \(n-a\) blocks supply at least \(M(n-a)\) disjoint entries on replacing \(C\) by zero.
If \(a<n\), (3) gives \(r>M(n-a)/2\).
Together the bounds give (14), also if \(a=n\).
Already \(M=4\) excludes a strict saving.

We verify a much larger matching directly in (13) for each nonempty table \(g\) of [C1108 (6)–(12)](Yin_C_A1108_v1.md#triangles-and-interpolation).
Use \(g\) only for the table in the rest of this calculation.
Take any prime \(p\) of that table.
Use its actual group as constructed in C1108, or any embedding of it, and again use the parameters \(s,d,N,P,R,S,n_0\) of that construction.
The two point labels \(a_{z,u,k},b_{z,u,k}\) are indexed by \(z=(t,y)\), block \(u\) and sheet \(k\).
For fixed \(u,k\), each of the two lists separately consists of distinct group elements as \(z\) varies.
Indeed these are distinct parallel edges in the triangle complex, even after the extra triangles in [C1108](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms).
After killing the central generator, equality of two parallel edge symbols would give a trivial based loop of one edge followed by the reverse of the other, by the [tree change in C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations).
The universal cover of this complex is \(\mathrm{CAT}(0)\) by the same argument there.
Two such edges lifted from the same vertex cannot end at the same vertex.
They are geodesics since each straight edge is locally minimizing in the Euclidean faces glued along it, and in a \(\mathrm{CAT}(0)\) space local geodesics are geodesics and geodesics are unique.
For the local assertion along an open edge the incident half-disks project by orthogonal projection to the edge, and at its ends distance from the vertex is radial in a small star.
For the passage to the whole edge, join two successive minimizing subsegments of a local geodesic at a point where the concatenation is locally minimizing.
In the comparison triangle, two points sufficiently near the joint on the two sides have distance at least the sum of their distances to the joint by triangle comparison with the local segment.
Thus the comparison angle is \(\pi\), proving minimality of the concatenation.
A finite subdivision gives the assertion, and comparison of a triangle with collinear comparison vertices gives uniqueness by taking one point on a second minimizing path.

Fix an outer index \(\lambda=(u,b_0,b',k)\) with \(b=(b_0,b')\in[s]^{d+1}\) in the notation \([a]=\{0,\ldots,a-1\}\) of C1108.
Take in (13) the scalar row \((\lambda,a_{z,u,k}^{-1})\) and scalar column \((\lambda,b_{z,u,k})\).
For \(0\le t<N,\ y\in[p]^d\), the entry for \(U_g,V_g\) at this pair is
\[
                (Q_g/p)w_p\,c_t\, A_{g,z}(b)^2 \pmod p .            \tag{15}
\]
In fact the two outer point maps in (8) of C1108 select this one point by the distinctness just proved.
The main intermediate matrix modulo \(p\) is
\((Q_g/p)w_p M_p C_p C_p^{\mathsf T}\), which acts on this diagonal position with \(M_p=1\) and the two sheet shifts canceling.
The second outer map has the additional factor \(c_{g,t}\equiv c_t\).
The extra coordinates for removed lines join **different** blocks \(u,v\), so do not contribute here.
Thus (15) holds before summing even two products that happen to be equal in the group.

Use all \(z\) with each coordinate in \([2s,3s)\cap\mathbb Z\).
For sufficiently large \(P\), \(3s\le N<p\) and \(4s<p\), since \(N=O(P^{1-\delta})\) with \(\delta>0\) fixed.
Every difference \(x\) between one of these coordinates and the corresponding grid coordinate of \(b\) lies between \(s+1\) and \(3s-1\).
Both binomials in
\[
          f(x)=(-1)^{s-1}\binom{x-1}{s-1}\binom{x+s-1}{s-1}
\]
are units modulo \(p\), since their upper integers are between \(s-1\) and \(p-1\).
Hence all entries (15) are nonzero modulo \(p\), by the product formula for \(A_{g,z}(b)\) and the same units as in the earlier arithmetic test.
The \(s^{d+1}\) pairs use distinct scalar rows and distinct scalar columns in this one diagonal block.

It follows that for **any** integral factors whose single-part array agrees modulo \(p\) at those pairs with the one in (15), the geometric hypotheses of (14) imply
\[
                    r\ge \frac{2s^{21}}{s^{21}+4}\,n_0 .           \tag{16}
\]
This includes adding any correction with its individual pair coefficients divisible by \(p\), then using arbitrary constant changes of intermediate basis and any partition, including mixed parts.
For such changes the congruence is checked on the integral array (13) before the basis change.
One may also take disjoint tables on a perfect matching of whole blocks, using the bound (14) with the smallest of their matching sizes and checking a prime separately for each.
Permuting outside rows and columns preserves the argument.
Congruence only after multiplying labels, group-ring changes of basis that alter (13), or passing to a quotient that identifies point labels can lose this obstruction.
The table tested here still need not have the periodic target (1).

### Limits of the construction test

These tests exclude an attempt to correct the modular factors by extra paths while merely moving the right angles away from the links with repeated pairs in [C2015](Yin_C_A2015_v1.md#what-this-excludes-and-what-remains).
For the singleton partition the nonobtuse test covers the original and the correcting coordinates together at every strict saving, provided the indicated simple links and zero class sums actually hold.
With grouped coordinates the remaining geometric case needs different lengths across copies or orbit positions, and widths satisfying (6)–(8).
For the low-width arithmetic input, (9)–(11) exclude separate coordinates.
For the pairs in (15) the mixed correction is excluded by (16) as well.
Outside this case it remains to test the large cancellation in (12) against the full target, including its zeros.
The individual path links need not meet the angle hypotheses when only the grouped array has such a metric.

In seeking a presentation without the zero-sum matching classes one can use (4) on the actual coefficients at support size at least three.
For middle links without four-cycles it forces two prescribed cells to share a single scalar center, leaving the cancellation of the other errors to be realized.
A candidate with four-cycles in the middle needs to meet the separate [end-link tests](Yin_C_A2015_v1.md#two-bounds-on-the-width-in-the-three-row-test) for all available partitions.
We have neither a compatible presentation in the remaining cases nor an obstruction to arbitrary corrections.
The finite inequalities give no unconditional fixed-size example or determinant bound.

## Current assessment

[Selected decision](#decision-reviewed-three-links)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both product tests, the signed cycle counts and width estimates (3)–(16) with their separate assumptions on paths, classes, geometry, mixing and lifts. |
| argument | [Argument](#argument) | Entire proof including scaling, the three links, the arithmetic tables, angular and rank arguments, cancellation costs and the simultaneous distinctness calculation of (15). |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic width test and its consequences, augmentation and the polynomial lifting test. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Consequence of failure of complex strong Atiyah for a torsion-free logarithmic example. |
| dependency | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Discrepancy implication, paths of minimum valuation, rank bound for matching classes and the two end links. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Perfect matching of nonzero product blocks by full regular rank. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Actual arithmetic and group data in (2)–(12), including the counts, point labels and hypothesis check for the central extension. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Universal cover geometry and tree change of generators for the central extension in C1108, used for distinct point labels in (15). |
| support | [C442](Yin_C_A0442_v1.md#approximate-diagonal-scaling) | Scaling argument adapted with a full proof. |
| support | [BR10b](../literature/pdf/BR10b--arxiv-v1.pdf#page=1) | Theorem 1 for the irregular Moore bound. The needed special case is proved directly. |
| support | [C1222](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | Different targets with growing sizes. |
| support | [C1620](Yin_C_A1620_v1.md#statement) | Growing size construction cited for context. |

### Decision reviewed-three-links

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:30 |
| status | proved |
| reason | I accept the bounds at their different scopes. Consistent side lengths separate the two rank estimates in (5), and the disjoint pairs in (15) survive mixing by a constant invertible basis change. The last exclusion requires congruence before multiplying the group labels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both product tests, the signed cycle counts and width estimates (3)–(16) with their separate assumptions on paths, classes, geometry, mixing and lifts. |
| argument | [Argument](#argument) | Entire proof including scaling, the three links, the arithmetic tables, angular and rank arguments, cancellation costs and the simultaneous distinctness calculation of (15). |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic width test and its consequences, augmentation and the polynomial lifting test. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Consequence of failure of complex strong Atiyah for a torsion-free logarithmic example. |
| dependency | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Discrepancy implication, paths of minimum valuation, rank bound for matching classes and the two end links. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Perfect matching of nonzero product blocks by full regular rank. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Actual arithmetic and group data in (2)–(12), including the counts, point labels and hypothesis check for the central extension. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Universal cover geometry and tree change of generators for the central extension in C1108, used for distinct point labels in (15). |
| support | [C442](Yin_C_A0442_v1.md#approximate-diagonal-scaling) | Scaling argument adapted with a full proof. |
| support | [BR10b](../literature/pdf/BR10b--arxiv-v1.pdf#page=1) | Theorem 1 for the irregular Moore bound. The needed special case is proved directly. |
| support | [C1222](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | Different targets with growing sizes. |
| support | [C1620](Yin_C_A1620_v1.md#statement) | Growing size construction cited for context. |
| review | [R2076](../audits/reviews/Yin_R_A2076_v1.md#finding) | Independent review through (16), covering the angular restrictions, actual coefficients of C1108, all six dependency decisions and the supporting source uses. |
