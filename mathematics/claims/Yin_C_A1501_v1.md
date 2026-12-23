---
author: Yin
---
# Three terms detected on covers of degree at most five

A real character on a subgroup of index at most four suffices for a unique product against every nonempty finite set and for a logarithmic determinant bound with arbitrary invertible homogeneous coefficients.
Index five also works unless the permutation image is the full symmetric group and the character belongs to one of four explicit lines after normalization.
The test includes subgroups that are not normal.

I obtained the result on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) in [S49](../strategies/Yin_S_A0049.md#route).
It combines the level arguments of [C1496](Yin_C_A1496_v1.md#statement), [C1498](Yin_C_A1498_v1.md#statement) and [C1499](Yin_C_A1499_v1.md#statement) with the exact finite calculation [J15](../computations/programs/Yin_J_A0015/readme.md).

## Statement

Let \(Q=\langle x,y\rangle\) be torsion-free with \(1,x,y\) distinct.
Suppose \(H\le Q\) has index \(n\le5\) and a nonzero homomorphism \(\chi:H\to\mathbb R\).
On \(Q/H\) choose representatives \(z_i\) and put
\[
           w_g(i)=\chi(z_{g i}^{-1}g z_i),\qquad g\in Q .
\]
Write \(X,Y\) for the permutations of \(x,y\).
In degree five consider the following list, writing a permutation by its values on \(0,\ldots,4\).

| \(X\) | \(Y\) | \(a\) | \(b\) |
| --- | --- | --- | --- |
| 02341 | 10423 | \((1,0,-1,0,0)\) | \((1,0,0,0,-1)\) |
| 02341 | 13042 | \((1,0,0,-1,0)\) | \((0,0,0,0,0)\) |
| 02341 | 13402 | \((1,0,0,0,-1)\) | \((1,0,0,0,-1)\) |
| 10342 | 23401 | \((0,1,0,0,-1)\) | \((0,0,0,0,0)\) |

Exclude only the following possibility for these data.
After right multiplying the three labels by the inverse of one of them, relabeling as \(1,x,y\) and numbering the points, a row of the table applies with
\[
          w_x(i)=c a_i+u_{X i}-u_i,\qquad
          w_y(i)=c b_i+u_{Y i}-u_i                                    \tag{1}
\]
for a real \(c\ne0\) and real \(u_i\), using the new labels throughout.
There is no exclusion for \(n<5\).
For \(n=5\) the exclusion can always be avoided by choice of \(\chi\) if \(\dim_{\mathbb R}\operatorname{Hom}(H,\mathbb R)\ge2\), and cannot occur at all if the permutation image is proper in \(S_5\).

Then the first selection of [C1498](Yin_C_A1498_v1.md#statement) exists, allowing a subgroup of finite index that need not be normal.
Consequently the following conclusions hold.

* Each of \(\{1,x,y\}F\) and \(F\{1,x,y\}\) has a uniquely represented product for every nonempty finite \(F\subset Q\).
  In any crossed product over a division ring, a sum of three nonzero homogeneous terms of the indicated degrees has neither a nonzero right nor a nonzero left annihilator.
* Let \(K\) be normal in \(\Gamma\) with quotient \(Q\).
  For square homogeneous blocks \(A,B,C\) of degrees \(1,x,y\) with invertible affiliated coefficients over \(K\) as in [C1499](Yin_C_A1499_v1.md#statement),
  \[
                 \nu_\Gamma(A+B+C)=0,\qquad
                 \ell_\Gamma(A+B+C)\ge
                             \min_{D=A,B,C}\ell_\Gamma(D).             \tag{2}
  \]
  Here \(\nu\) is kernel dimension and \(\ell=\operatorname{Tr}\log|\cdot|\) counts the whole spectrum, using summed regular traces for left convolution.
  The logarithmic conclusion assumes that each coefficient and its inverse have integrable positive logarithm.
  In particular for nonzero complex scalars \(\alpha,\beta,\gamma\),
  \[
                \ell_Q(\alpha+\beta x+\gamma y)
                        \ge\log\min(|\alpha|,|\beta|,|\gamma|).
  \]
  The bound is nonnegative for nonzero Gaussian integers.

No failure of either conclusion on the four lines is asserted.

## Argument

### Characters and permutation orbits

Right normalization preserves the generated group because the identity was among the labels.
It preserves the product questions by translating one of the finite sets or all products.
The block problem is unchanged by multiplying the sum on the right by a lift of the translating element, which acts unitarily.

The lists satisfy
\[
                   w_{g h}(i)=w_g(h i)+w_h(i).
\]
Changing representatives adds a gradient, meaning a pair of the form \((u_{X i}-u_i,u_{Y i}-u_i)\).
The pair modulo gradients determines \(\chi\), since a gradient vanishes on a loop, and \(w_h(H)=\chi(h)\) for \(h\in H\).
Thus the pair cannot vanish modulo gradients.
For each fixed normalization, numbering and table row, the characters satisfying (1) lie in a space of dimension at most one.
A finite union of lines cannot contain a real plane, proving the character choice assertion.
The permutation images in the four rows have order 120, checked below.

The sum over the sites of \(w_g\) is a real character of \(Q\).
If nonzero, choose its sign to give a unique maximum on \(1,x,y\), possible since they generate.
Use the character as row level and add the maximum for the column level.
This selects a single edge at index one.
We may now assume both lists have sum zero.

Let \(L\) be the permutation image.
Its kernel in \(Q\) still has a nonzero character by restriction, since a power of each element of \(H\) belongs to that kernel.
For \(n\le3\), or for \(n=4,5\) and \(|L|<12\), the image is abelian of order not divisible by six or dihedral.
Indeed in degree at most three use the subgroups of \(S_3\).
In degree four the orders to consider are four and eight, with order eight giving a Sylow subgroup of \(S_4\), conjugate to the symmetries of a square.
In degree five the orders are five and ten, with a normal cyclic subgroup of order five, on which a complement of order two, if present, acts trivially or by inversion.
For these images the [selection argument of C1498](Yin_C_A1498_v1.md#selection-in-finite-covers) gives its first outcome.
In the abelian case the cyclic character order divides the order of the image, so cannot be six.
The dihedral argument either passes to an abelian quotient of order two or four or gives cycles with nonidentity returns directly.

For the remaining images let \(v\in\mathbb Z^n\) and use the sites in its orbit under \(L\), with \((g s)_{g i}=s_i\) for each site \(s\).
Define a new score
\[
                       W_g(s)=\sum_i s_i w_g(i).
\]
It satisfies \(W_{g h}(s)=W_g(hs)+W_h(s)\), so \(\psi(h)=W_h(v)\) is a real character on the stabilizer \(J\) of \(v\) in \(Q\).
Take representatives \(r_s v=s\).
Then
\[
           \psi(r_{g s}^{-1}g r_s)
               = W_g(s)+ W_{r_s}(v)-W_{r_{g s}}(v).
\]
All perfect matchings have the same total correction, zero.
Similarly a gradient added to the original lists adds a gradient of \(s\mapsto\sum_i s_i u_i\) to \(W\).
Thus the union of maximum score matchings on the orbit, using edges from \(s\) to \(g s\) for \(g=1,x,y\), depends only on the two lists modulo gradients.
By [C1496](Yin_C_A1496_v1.md#inducing-the-matrix-and-selecting-edges) there are row and column levels on \(Q\) with all edges weakly decreasing and exactly this union retained at equality.

### The finite calculation

Here is the calculation establishing that one of these orbits works outside (1).
The files and reproduction commands are in [J15](../computations/programs/Yin_J_A0015/readme.md).
All tests use integers, including for weights on boundaries of the cones described below.

In [covers.py](../computations/programs/Yin_J_A0015/covers.py), enumerate all ordered pairs of permutations and require transitivity.
Discard already covered pairs using simultaneous conjugation and right normalization in all orders of the three labels.
Each discarded transitive pair is therefore covered by a tested representative, including when two label permutations coincide.
Composition multiplies permutations as functions with the rightmost acting first.
The multiplicities by group order are as follows.

| \(n\) | Order and number of representatives |
| --- | --- |
| 4 | \(4\) gives 3, \(8\) gives 1, \(12\) gives 2, \(24\) gives 2 |
| 5 | \(5\) gives 2, \(10\) gives 1, \(20\) gives 3, \(60\) gives 6, \(120\) gives 12 |

For each representative of order at least 12 start with all pairs of zero-sum real lists.
They have dimension \(2(n-1)\) and gradients have dimension \(n-1\) by transitivity.
The routine `basis` first inserts the gradients of the first \(n-1\) coordinate functions by integer elimination, then extends by independent differences against the last coordinate in either list.
The extension vectors give the parameters \(\xi\in\mathbb R^{n-1}\) modulo gradients, and \(\xi\ne0\).
The graph construction stores each edge score as a linear form in \(\xi\).

For each pair we cover all nonzero directions, initially by the signed coordinate orthants with every nonempty choice of active coordinates.
Each cell consists of **strictly positive** combinations of independent integer rays.
At the sum of its rays choose an optimal matching \(P\).
If \(P\) is optimal on each ray, a matching ties it in the cell exactly if it ties on every ray, so the union found at the sum works throughout that cell.
Otherwise some matching beats \(P\) on one ray.
The difference \(f\) of the two score forms has both signs on the rays, since \(P\) is optimal at the sum.

For rays \(p,q\) with \(f(p)>0>f(q)\) replace the pair by the primitive ray of \(f(p)q-f(q)p\), together with either \(p\), \(q\) or neither, leaving all other rays in place.
These three cells partition the original one by cancelling as much as possible between the two positive multiples.
Independence is preserved, and the number of rays with nonzero \(f\) decreases.
Repeating for this comparison fixes its sign, including zero, in each resulting cell.
Each such comparison stays fixed on descendants and only finitely many comparisons of matching scores occur.
This proves termination and covers lower dimensional ties.

First take \(v=\pm e_0,\ \pm(e_0+e_1)\) in that order, positive sign first within each pair.
Here all matchings are enumerated by choosing one label per column with no row repeated.
The test for the union contracts a chosen matching by identifying each row with its matched column.
The remaining arrows follow a different label forward and then the matched label backwards.
Require at most one arrow out of each vertex and that the set of starts equals the set of ends.
The arrows then form disjoint directed cycles, including possible loops.
For each cycle require its return word to act nontrivially on the original \(n\) letters.
This suffices for nonidentity in \(Q\).
In degree four the numbers of certified cells over the four larger representatives in program order are \(138,160,188,130\).
None remain.
In degree five this first pass leaves 148 cells.

For the next pass [lifts.py](../computations/programs/Yin_J_A0015/lifts.py) uses the following further seeds.
\[
 \begin{gathered}
   (1,-1,0,0,0),\quad (1,1,-1,-1,0),\quad
     \pm(1,1,-1,0,0),\\
   \pm(3,1,0,0,0),\qquad \pm(0,1,3,7,12).
 \end{gathered}
\]
On these orbits the assignment routine verifies a perfect matching with integer row and column potentials whose sums dominate each edge score and agree on every matched edge.
This proves optimality and makes every optimal matching tight on all its edges.
Contract the chosen matching as before and keep tight alternative arrows exactly when the endpoint can reach the start through tight arrows.
The test for reachability allows paths of length zero and successively permits each vertex as an intermediate vertex.
It gives precisely the optimal union, since a cycle gives a tight exchange and the difference of two perfect matchings splits into alternating cycles.
Thus the same cell and cycle tests apply.
This leaves 24 cells, all single rays.

Finally use all twelve seeds on these rays and also accept a return word if its list of letters in travel order, omitting identity letters, consists of repetitions of a word acting nontrivially on the original five letters.
In \(Q\) such a power is nonidentity by torsion-freeness.
The eight remaining rays give exactly the two signs of the four pairs of lists in the table after expanding the basis.
The program verifies this equality of lists with multiplicities and the image order for each of the eight rays.
This proves the asserted selection.

### Consequences of the selection

On actual group elements each retained component is a single edge or a doubly infinite path, since any circuit would give a trivial power of a nonidentity return.
As in [C1498](Yin_C_A1498_v1.md#finite-supports-and-coefficients), among the highest columns of a nonempty finite set, an end on a path or a single edge gives a row reached just once.
No lower column or strictly decreasing edge can reach this row.
For the other side reverse the graph and negate the levels.
This selects the inverse labels on the left, so applying the same argument to \(F^{-1}\) and inverting gives the assertion.
A uniquely reached degree cannot cancel in a crossed product over a division ring.

For (2) use the preimage of \(J\) in \(\Gamma\), or of the selected subgroup in the small image case.
The [induction and comparison (4)–(5) of C1499](Yin_C_A1499_v1.md#induction-and-homogeneous-binomials) use only coset coordinates, right invariance of level comparisons under that preimage and normality of \(K\).
In particular, conjugation of coefficients in (4) preserves the algebra over \(K\) even if \(J\) is not normal.
The comparison bounds the kernel dimension from above and the logarithm from below by the respective quantities of the retained matrix divided by the cover degree.
In each cycle factor out one matched block permutation.
The [elimination of C1499](Yin_C_A1499_v1.md#return-products) leaves a binomial in a homogeneous unit of infinite order degree, so (6) there gives zero kernel and at least zero further logarithm.
The matched edges contribute one coefficient logarithm per column, giving (2).
For the scalar conclusion take \(K\) trivial and block size one.

## Current assessment

[Selected decision](#decision-reviewed-small-covers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:21 |
| status | open |
| reason | The finite calculation, its coverage and both consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite index criterion for unique products, injectivity and the homogeneous logarithm bound with four possible lines at index five. |
| argument | [Argument](#argument) | Induce the score to vector orbits, certify optimal unions on complete cone partitions and apply the level comparison. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Realizing the optimal union by levels on a possibly nonnormal cover. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-reviewed-planar-images) | The selections for small abelian and dihedral images and the highest column argument. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induction, comparison (5) and homogeneous return binomials (6). |
| dependency | [J15](../computations/programs/Yin_J_A0015/readme.md) | Both programs for all listed orbits and directions, including the eight unclassified rays. |

### Decision reviewed-small-covers

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:26 |
| status | proved |
| reason | I accept the proof. The orbit scores come from actual stabilizer characters. Integer comparisons exhaust the cones including all ties, with just the stated four lines left open. The selected graphs give both product and block conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite index criterion for unique products, injectivity and the homogeneous logarithm bound with four possible lines at index five. |
| argument | [Argument](#argument) | Induce the score to vector orbits, certify optimal unions on complete cone partitions and apply the level comparison. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Realizing the optimal union by levels on a possibly nonnormal cover. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-reviewed-planar-images) | The selections for small abelian and dihedral images and the highest column argument. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induction, comparison (5) and homogeneous return binomials (6). |
| dependency | [J15](../computations/programs/Yin_J_A0015/readme.md) | Both programs for all listed orbits and directions, including the eight unclassified rays. |
| review | [R1460](../audits/reviews/Yin_R_A1460_v1.md#finding) | Independent review of the statement, proof, cited comparisons and both J15 programs with reruns and separate checks of the markings and optimal unions. |
