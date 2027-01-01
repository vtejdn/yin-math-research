---
author: Yin
---

# Three independent marked groups per position in the real predecessor problem

For Yin on 1 January 2027 UTC on [S117](../strategies/Yin_S_A0117.md#route) I examined what changes when a third group occurs at a position of [C2882](Yin_C_A2882_v1.md#placements-excluded-by-the-test).
Pairwise zero intersections of the three submodules no longer give a common basis.
We need the module of relations among them and the contribution of the corresponding alternating tensors to the last coordinate.

## Statement

Use the [setup and notation of C2882](Yin_C_A2882_v1.md#setup) for the matrix of [C2532 v2](Yin_C_A2532_v2.md#statement).
In each of the three positions allow any repetition pattern among the three placements of \(P_0\).
A repeated choice within a position means the same marked embedding.
Assume that all the individual copies, using each choice at a given position once and keeping different positions separate, form an internal direct product in \(G\).
In particular all nine factors may be distinct.

Then the common finite kernel \(V\) in the eight coordinates and its last-coordinate ideal \(I_0\) have finite total homology dimension, and
\[
                               \chi(I_0)=1 .                            \tag{1}
\]
Consequently \(T_0^2=I-C\) has **no real group-ring solution**, with no further restriction on the overgroup or the support of \(T_0\).
The result concerns the actual three placements, including the conjugation by \(z\) in the third.
It does not cover arbitrary relations among the copies.

## Argument

### Notation and single-position facts

Index the three placements by \(s=1,2,3\) and call these indices colors.
At each position \(i\) let \(A_i\) be the real group algebra of the product of the individual copies there and \(E_i=A_i^2\).
Use \(d_{is}=(\alpha_{is},\beta_{is})^{\mathsf T}\), the column of C2882 for the mark used by color \(s\) at \(i\).
Thus the two entries are \(x+y-2,\ x+2y-3\) in that marked copy.
Set \(F_{is}=d_{is}A_i\).
The submodules for distinct marks are disjoint by [the order argument of C2882](Yin_C_A2882_v1.md#two-marked-copies-at-a-tensor-position), using cosets to extend from a pair to more factors.
All tensor products of distinct positions or group factors are over \(\mathbb R\).

On any subset of positions and colors use \(V\) locally for the intersection of the finite kernels over those colors, and use \(I_0\) locally for the image at the coordinate with all indices two.
By the [kernel description in C2882](Yin_C_A2882_v1.md#a-finite-resolution-from-the-marked-positions), for one color its kernel is the sum of tensor subspaces requiring membership in \(F_{is}\) at one of the positions.
With no colors all columns are allowed.
With no positions the ambient space is \(\mathbb R\) and a nonempty color list gives zero kernel.
We use finiteness of total homology, Euler additivity and the product formula as in [C2882](Yin_C_A2882_v1.md#passing-to-a-right-module-and-its-homology).

The group algebras of the products of these factors, also over \(\mathbb C\), have no zero divisors.
Indeed use the right order in C2882 and its lexicographic products.
In the product of two finite sums the largest group label uses the largest label of the first factor, and then only one second label can give it.
For any single copy, every nonzero complex linear combination of \(\alpha,\beta\) is a nonzero group-ring element by the coefficients at \(x,y\).
In particular every such pencil acts injectively.

### The three-column relation in one position

Suppose all three marks at a position are different and suppress \(i\) temporarily.
Form
\[
        w_1=\alpha_2\beta_3-\beta_2\alpha_3,\quad
        w_2=\alpha_3\beta_1-\beta_3\alpha_1,\quad
        w_3=\alpha_1\beta_2-\beta_1\alpha_2,\qquad r_s=d_s w_s .
\]
Then \(\sum_s r_s=0\) by commutation of different factors.
Each \(w_s\ne0\) by linear independence of \(\alpha,\beta\) and tensor independence of the factors.
We claim that every relation \(\sum_s d_s c_s=0\) is uniquely
\[
                               c_s=w_s c\quad(s=1,2,3)                 \tag{2}
\]
with \(c\in A_i\).

We give the finite-dimensional reduction explicitly.
It uses the injective case of the Kronecker decomposition, with the transpose rectangular blocks of [Futorny, Rybalkina and Sergeichuk, (2)–(3), p. 3](../literature/pdf/FRS14--arxiv-v2.pdf#page=3).
Take the two left multiplications \(\alpha,\beta\) from a finite real subspace \(U\) of one factor into a finite space \(W\) containing both images.
Put \(U_0=U\) and \(U_{j+1}=\{a\in U:\beta a\in\alpha U_j\}\).
The partial map \(L=\alpha^{-1}\beta\) takes \(U_{j+1}\) into \(U_j\).
This filtration decreases to zero, since a nonzero stable space would give a complex eigenvector of \(L\) after complexification, contradicting pencil injectivity.
The maps \(U_{j+1}/U_{j+2}\to U_j/U_{j+1}\) induced by \(L\) are injective by the definition.
In descending order of \(j\) choose representatives of bases of these quotients, retaining as representatives all images of the preceding representatives under \(L\).
The resulting basis of \(U\) consists of chains \(a_1,\ldots,a_m\) with \(\beta a_j=\alpha a_{j+1}\) for \(j<m\).
The final vectors of the chains represent a basis of \(U/U_1\).
Thus the \(\alpha a_j\) together with the \(\beta a_m\) at their ends are independent and span \(\alpha U+\beta U\).

Each chain identifies the pair with multiplication by \(u,v\) from homogeneous degree \(m-1\) to degree \(m\) in two commuting polynomial variables.
Use \(a_j\) for the monomial \(u^{m-j}v^{j-1}\).
Extra basis vectors of \(W\) are blocks with \(m=0\) and zero input space.
Apply this construction to the three separate factors.
For a given finite relation choose the spaces so \(c_s\) belongs to the tensor product using \(U\) in factor \(s\) and \(W\) in each other factor, possible by including all the needed coefficients.
The equation now splits over triples of blocks, with independent variables \(u_s,v_s\) for each.

In such a triple the relation is that of the three columns \((u_s,v_s)^{\mathsf T}\), with coefficients of multidegree \((m_1,m_2,m_3)-e_s\), where a negative degree means zero.
Over the rational function field the signed minors span the one-dimensional kernel.
Their polynomial greatest common divisor is one, since a factor of each would have degree zero in the variables of each position by the minor omitting that position.
Unique factorization therefore makes the common multiplier polynomial, of multidegree \((m_1-1,m_2-1,m_3-1)\) when nonzero.
It corresponds to an element with all three factors in their input spaces.
Multiplying back by the minors uses only the two maps from input to output on the two indicated factors.
Summing the blocks proves (2), and uniqueness follows from injectivity of \(w_s\).

In the real vector space \(E_i\), the three subspaces \(F_{is}\) thus split simultaneously into the following pieces.

* There are one-dimensional pieces in just one marked subspace, and pieces in none.
* On each remaining plane the three subspaces are the three lines generated by \(e_1,e_2,e_3=-e_1-e_2\), with \(e_1,e_2\) a basis of that plane.

Indeed take a real basis of \(A_i\) and use the pairs \(r_1 a,r_2 a\) for those planes, with \(a\) running through that basis.
The pairs are jointly independent by disjointness of \(F_{i1},F_{i2}\).
Complete each \(r_s A_i\) separately inside \(F_{is}\).
The new directions are independent of each other and of those planes by (2).
Finally take a complement in \(E_i\).
In particular \(E_i/\sum_s F_{is}\) has a free resolution of ranks \(2,3,1\) starting at degree zero, by (2), so its Euler characteristic is zero.

### Two or three positions with three distinct marks at each

First suppose every position under consideration has three distinct marks.
In position \(i\) use \(w_{is},r_{is}\) from (2), and for \(i<j\) put
\[
           b_{ij}=r_{i1}\otimes r_{j2}-r_{i2}\otimes r_{j1}.
\]
The same tensor results from the color pair \((2,3)\) or \((3,1)\) since each triple sums to zero.
Thus \(b_{ij}\) belongs to all three kernels on these two positions.
It generates a free rank-one right module over \(A_i\otimes A_j\), by the plane description and injectivity of the maps from \(A_i,A_j\) onto the lines in their respective families of planes.

For **two** positions the common kernel is just that module.
Indeed on a pair of planes each kernel requires vanishing after projecting both planes along the corresponding line.
For the first two colors this leaves the span of \(e_1\otimes e_2,e_2\otimes e_1\), and the third requires their coefficients to sum to zero.
If one position contributes only a one-dimensional piece, it can supply at most one color, leaving two different line requirements on the other position, which intersect trivially.
Taking all pairs of planes gives the asserted module by the real bases chosen after (2).
Its last-coordinate image is free of rank one as well.
To check this, write
\[
        \rho_{is}=\beta_{is}w_{is},\qquad
        c_{ij}=\rho_{i1}\otimes\rho_{j2}-\rho_{i2}\otimes\rho_{j1} .
\]
The vectors \(\rho_{i1},\rho_{i2}\) in \(A_i\) are independent.
For instance in the tensor basis made from the independent \(\alpha,\beta\) in each separate factor, the term with \(\alpha\) only in factor two occurs in the first of them alone, and that with \(\alpha\) only in factor one in the second alone.
Thus \(c_{ij}\ne0\), and it acts injectively by the domain property.

For **three** positions let \(M\subset V\) be the sum of the six free rank-one modules generated by
\[
                         d_{1s}\otimes d_{2t}\otimes d_{3u},
                         \qquad (s,t,u)\text{ a permutation of }(1,2,3).
\]
We claim that \(M\) has a free resolution of length one and that
\[
          V/M\cong\bigoplus_{i<j}
               b_{ij}(A_i\otimes A_j)\otimes
                   \left(E_l\Big/\sum_s F_{ls}\right),
                  \qquad \{l\}=\{1,2,3\}\setminus\{i,j\}.              \tag{3}
\]
The map from each summand to the quotient is induced by placing the factors in their indicated positions.
It is well defined since a remaining marked submodule can be paired with the other two colors in the expression for \(b_{ij}\).

Check this on the real decompositions above.
With no planes, a component belongs to \(V\) just if all three colors occur, and then exactly one permutation supplies it.
With one plane, the other positions must supply two different colors and the remaining line is prescribed, again with a unique permutation.
With two planes and one marked piece, choose bases in the planes along the two colors still required.
Their kernels intersect in the span of the two opposite mixed basis tensors, supplied independently by two permutations.
With two planes and an unmarked piece, the answer is the alternating line computed for two positions, with no permutation available.
These last components give the right side of (3).

On three planes the three conditions are independent, since the three quotient functionals up to scalars are the tensor cubes of the coordinate functionals and of their difference.
So the common kernel has dimension five.
The six permutations of \(e_1,e_2,-e_1-e_2\) span it with exactly the alternating relation.
Indeed in the basis of binary strings of length three each of these six tensors has entries \(-1\) at two strings, obtained by either choice in the third color.
These are the edges of the six-cycle on the strings other than \(111,222\), joining strings differing in one place.
At every vertex the two coefficients of a relation must be opposite, giving precisely the permutation signs.

Consequently the kernel from the six free summands to \(M\) is the copy of \(A_1\otimes A_2\otimes A_3\) given in summand \((s,t,u)\) by left multiplication by
\[
                 \operatorname{sgn}(s,t,u)\,
                       w_{1s}\otimes w_{2t}\otimes w_{3u}.
\]
Indeed applying the summand generator gives the alternating relation on every triple of planes, indexed by the tensor basis of the three group algebras.
The remaining components had no relations, and this map is injective by the domain property.
This proves the resolution and (3), including right linearity.
All terms on the right of (3) have finite total homology dimension, giving the same for \(V\).

### The last coordinate for three positions with distinct marks

Let \(J_0\) be the last-coordinate image of \(M\).
It is the sum of the six ideals of products
\(\beta_{1s}\otimes\beta_{2t}\otimes\beta_{3u}\) indexed by permutations.
By the [intersection resolution of C2882](Yin_C_A2882_v1.md#a-finite-resolution-from-the-marked-positions) every nonempty intersection of these principal ideals is free of rank one and \(\chi(J_0)=1\).
Here each marked copy is a separate group factor, so the real splitting into the image of its \(\beta\) and a complement applies simultaneously to all products.

Write \(B_l=\sum_s\beta_{ls} A_l\).
We have
\[
      I_0/J_0\cong\bigoplus_{i<j} c_{ij}(A_i\otimes A_j)
                                           \otimes(A_l/B_l).           \tag{4}
\]
By (3) the displayed tensors generate by passage to the last coordinate.
Using the other two colors for \(b_{ij}\) shows \(c_{ij}(A_i\otimes A_j)\otimes B_l\subset J_0\).
For injectivity, split each \(A_i\) into \(B_i\) and a real complement.
Every term of \(J_0\) is in \(B_1\otimes B_2\otimes B_3\).
The element \(c_{ij}\) with arbitrary right multiplier in its two factors lies in \(B_i\otimes B_j\).
Hence taking the complementary part in the remaining position gives disjoint summands, independent of \(J_0\).
This proves (4).

The quotient \(A_l/B_l\) is the tensor product over the three marks of the quotients by the corresponding single \(\beta\)-ideals in the separate factors.
Each has a free resolution of ranks one and one by injectivity of \(\beta\).
Thus the quotient has finite total homology dimension and Euler characteristic zero.
By (4) and additivity, the ideal \(I_0\) has finite total homology dimension and \(\chi(I_0)=\chi(J_0)=1\).

### Positions with a repeated mark

It remains to include mixed patterns.
For any subproblem with at most two colors each position has at most two distinct marks among the colors used.
In this paragraph any unused individual factors remain in the coefficient ring.
As in C2882 the spaces for the marks split simultaneously, so prescribing one position per color gives a resolution by intersections, omitting impossible prescriptions.
The same is true of the last-coordinate image, which is the sum of the corresponding principal ideals generated by products of \(\beta\)'s.
With no colors take the one empty prescription.
Thus both modules have finite total homology dimension, and if the image is nonzero its Euler characteristic is one.
In addition the intersection of two such nonzero images again has this property.
Indeed on a real basis from the separate \(\beta\)-splittings it is the sum of the pairwise intersections of their generating ideals.
These intersections are principal products over the union of the required factors.
There is at least one pair, and all nonempty intersections in the resulting family are again free of rank one.

For three colors, argue by induction on the number of positions from zero to three to obtain finiteness for both modules.
At zero or one position with three colors the result is immediate, since a single position gives either one marked submodule or zero and the corresponding last-coordinate image.
We have also done two and three positions with three distinct marks at each.
Otherwise choose a position \(i\) with one or two distinct marks.
Denote by \(F_a\) the module for a mark \(a\) at this position and put \(B_a=\beta_a A_i\).
In the remaining positions write \(V_*,I_*\) for the kernel and image requiring all colors, and \(V_a,I_a\) for the same objects requiring only the colors **not** using \(a\) at \(i\).
Thus \(V_*\subseteq V_a,\ I_*\subseteq I_a\), and each subproblem with index \(a\) has at most two colors.

The splitting at position \(i\) gives
\[
 V=E_i\otimes V_*+\sum_a F_a\otimes V_a,\qquad
 I_0=A_i\otimes I_*+\sum_a B_a\otimes I_a .                           \tag{5}
\]
Indeed in \(F_a\) the colors using \(a\) are already accounted for, while in a complement to the marked subspaces all colors are still required.
The second equality follows by projection.
Modulo the first summand in \(V\) the remaining terms form the direct sum of \(F_a\otimes(V_a/V_*)\).
This gives finiteness for \(V\) by induction and exactness.

Put \(Z=\sum_a B_a\otimes I_a\).
With one mark this has finite total homology dimension, and with two the intersection of the two terms is
\[
                (B_a\cap B_b)\otimes(I_a\cap I_b)
\]
by splitting two real subspaces in each factor.
The first factor is free of rank one by the separate \(\beta\)-splittings.
The second has finite total homology dimension by the result for at most two colors, also when the intersection is zero.
Thus \(Z\) has finite total homology dimension.
By (5) and the inclusions \(I_*\subseteq I_a\),
\[
                      I_0/Z\cong(A_i/\sum_a B_a)\otimes I_* .
\]
Indeed the intersection of \(A_i\otimes I_*\) with \(Z\) contains \((\sum_a B_a)\otimes I_*\) and is contained in it by \(Z\subseteq(\sum_a B_a)\otimes A_{\rm rest}\), where \(A_{\rm rest}\) denotes the group algebra of the remaining factors.
As for (4), the first quotient has finite total homology dimension and Euler characteristic zero.
This proves finiteness for \(I_0\) and \(\chi(I_0)=\chi(Z)\).

When the original number of positions is three, every \(I_a\) is nonzero since at most two colors remain on two positions and they can be given distinct positions.
With one mark \(\chi(Z)=1\).
With two marks both terms and their intersection have Euler characteristic one, so \(\chi(Z)=1+1-1=1\).
Together with (4) this proves (1) in all cases.
The [parity condition of C2882](Yin_C_A2882_v1.md#setup) gives the claimed impossibility.

## Current assessment

[Selected decision](#decision-reviewed-three-marked-copies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T06:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a real predecessor for all repetition patterns with independent marked factors, including three distinct copies at each tensor position. |
| argument | [Argument](#argument) | Finite chains for a pair of injective pencils, the three-column relation, the alternating tensors on two and three planes, their images at the last coordinate and the reduction at a repeated mark. |
| dependency | [C2882](Yin_C_A2882_v1.md#decision-reviewed-euler-characteristic) | Finite kernels, parity criterion, order, resolutions by intersections and homology calculations. |
| support | [C2532 v2](Yin_C_A2532_v2.md#decision-reviewed-separate-witnesses) | The fixed input and the original predecessor problem. |
| support | [FRS14](../literature/pdf/FRS14--arxiv-v2.pdf#page=3) | Equations (2)–(3) for attribution of the rectangular blocks in the Kronecker decomposition. The required case is proved directly. |

### Decision reviewed-three-marked-copies

| Field | Value |
| --- | --- |
| date | 2027-01-01T06:08 |
| status | proved |
| reason | The alternating terms from triples of submodules have zero Euler contribution after projecting modulo the six matching ideals. The splittings at repeated marks give the same obstruction for every repetition pattern in the stated internal product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of a real predecessor for all repetition patterns with independent marked factors, including three distinct copies at each tensor position. |
| argument | [Argument](#argument) | Finite chains for a pair of injective pencils, the three-column relation, the alternating tensors on two and three planes, their images at the last coordinate and the reduction at a repeated mark. |
| dependency | [C2882](Yin_C_A2882_v1.md#decision-reviewed-euler-characteristic) | Finite kernels, parity criterion, order, resolutions by intersections and homology calculations. |
| support | [C2532 v2](Yin_C_A2532_v2.md#decision-reviewed-separate-witnesses) | The fixed input and the original predecessor problem. |
| support | [FRS14](../literature/pdf/FRS14--arxiv-v2.pdf#page=3) | Equations (2)–(3) for attribution of the rectangular blocks in the Kronecker decomposition. The required case is proved directly. |
| review | [R2872](../audits/reviews/Yin_R_A2872_v1.md#finding) | The whole proof, three-column relation, two- and three-plane components, quotient ideals, repetitions and application of the parity condition, with C2882 as input. |
