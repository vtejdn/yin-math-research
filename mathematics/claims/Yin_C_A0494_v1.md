---
author: Yin
---

# From finite permutation tests with one forbidden loop to local coloring rules

The main agent and a research delegate for Yin developed this argument on 13 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v1.md#contract) along [S19](../strategies/Yin_S_A0019.md#route).
A table of binary functions on a finite permutation set separates the two points in each orbit of a central involution.
The columns of the table admit elementary row operations, so equality of entire rows can be recovered using [C493](Yin_C_A0493_v1.md#statement).
This changes the reduction in [C492](Yin_C_A0492_v1.md#when-the-displacements-of-a-subgroup-test-suffice).
We need no bound on a list of displacements.

## Statement

**Definition.**
Take a finite alphabet \(B\), a distinguished letter \(J\in B\) and a nonempty finite list \(\mathcal L\) of finite subsets of the free group \(F(B)\).
Use left actions on nonempty finite sets, with the rightmost letter acting first.
At a point \(x\) the test passes if
\[
            Jx\ne x\quad\text{and}\quad
            \exists L\in\mathcal L\quad wx=x\ \text{ for every }w\in L.
                                                                      \tag{1}
\]
Thus the only word required to move a point is \(J\).
We call the supremum of the passing fractions over all these permutation actions the value of the test.
In taking this supremum no global relations are imposed on the letters.

There is an algorithm which, from \(B,J,\mathcal L\), gives a computable list of instances of the [local coloring rules of C492](Yin_C_A0492_v1.md#local-coloring-rules) with the following implications.

1. If a finite model passes everywhere with the letters acting by permutations of square one and \(J\) commuting with them, then **every** listed instance has an exact finite coloring model.
2. If **each** listed instance has finite coloring models of arbitrarily small error, then the value of (1) is one.

In particular, applying [C492, part 1](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) to each instance produces a computable list of finite presentations with distinguished words.
In case 1 every word is detected by some sofic quotient of its own presentation.
If the value of (1) is below one, at least one of the words is killed in every sofic quotient of its presentation.
The assertions concern a family of finite inputs and do not require a computable threshold for the error or a numerical Kazhdan constant.

## Argument

### One infinite group for all the vector lengths

Work over the unital free associative ring
\[
              R=\mathbb Z\langle u,v,x_b\ (b\in B)\rangle ,
              \qquad H=\operatorname{EL}_3(R).
\]
Use the finite symmetric set \(S\) of elementary matrices with entries \(1,u,v,x_b\) in all off-diagonal positions and their inverses.
The identities
\[
      e_{ij}(\alpha)e_{ij}(\beta)=e_{ij}(\alpha+\beta),\qquad
      [e_{ih}(\alpha),e_{hj}(\beta)]=e_{ij}(\alpha\beta)
\]
for the appropriate distinct indices give a generating set and a computable word for every elementary matrix on a specified ring polynomial.
Use \([g,h]=ghg^{-1}h^{-1}\).
The group \(H\) is infinite, as seen on \(e_{12}(\mathbb Z)\).
It has property (T) by [Ershov and Jaikin-Zapirain, EJZ10, Theorem 1.1, p. 1](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1), which applies to every finitely generated unital associative ring and elementary matrix size at least three.
We use this theorem at statement level.
Write \(\kappa>0\) for a Kazhdan constant for \(S\).
The group and this generating set are fixed as the vector lengths below increase.

The word problem for the displayed generators is decidable by multiplication of matrices of polynomials in the free ring.
Thus all relations have a computable enumeration.
Also \(H\) is residually finite.
For a finite list of nonidentity matrices select one nonzero entry of each difference from the identity.
Reduce modulo an integer greater than one exceeding all the absolute coefficients and kill all monomials of degree above the largest selected degree.
This is a finite ring quotient preserving the selected differences.
The corresponding group image gives a single finite quotient separating all the words in the list.

### Words to be used in the coloring rules

For an even integer \(a\ge2\) take \(r=3a\).
Arrange the \(r\) coordinates as three consecutive blocks of size \(a\).
The following word prescriptions are made before any model is known.
To describe their effects consider a finite action as in part 1 on \(X\).
On \(V=\mathbb F_2^X\) put \(T_b f(x)=f(b^{-1}x)\).
Specialize the free ring to \(a\)-by-\(a\) matrices of endomorphisms of \(V\) by using
\[
 \begin{split}
   u&\longmapsto\text{the cyclic shift of the }a\text{ positions},\\
   v&\longmapsto\text{the projection onto the first position},\\
   x_b&\longmapsto I_a\otimes T_b .
 \end{split}
\]
The representation of \(H\) obtained in this way acts on \(V^r\) by left multiplication on columns.
The elements of \(S\) can each change only the block at their row index.

For every \(M\in\operatorname{GL}_r(\mathbb F_2)\) compute a word \(t_M\) acting as \(M\) on the \(r\) coordinates with entries in \(V\).
Indeed the words \(u^i v u^{a-j}\) for \(0\le i,j<a\) give the internal matrix units, with the shift sending position zero to one and indices taken modulo \(a\).
They yield elementary matrices on any pair in different blocks.
For a pair in the same block use the commutator through an index in a different block.
Elementary additions generate the full linear group over \(\mathbb F_2\) by elimination, since a swap is a product of three additions.
This produces the stated words.

The same procedure with the additional factor \(x_b\) on a matrix unit gives the elementary addition with multiplier \(T_b\), also for a pair in the same block by using the identity multiplier on the second factor of the commutator.
For any invertible multiplier \(U\), on two coordinates one has
\[
 e_{12}(U)e_{21}(-U^{-1})e_{12}(U)
               e_{12}(-1)e_{21}(1)e_{12}(-1)
                      =\operatorname{diag}(U,U^{-1}).
\]
Take \(U=T_b=U^{-1}\) and partition the even number \(r\) of positions into pairs.
This gives a word \(h_b\) acting by \(T_b\) on every position, with no inverse of a free ring variable required.
Use the word \(h_b^{-1}\) for the inverse signed letter.
These are prescriptions for elements of \(H\).
Only the specialized action uses \(T_b^2=1\).

### The finite list at each pair of indices

Index the instances by the above \(a\) and a positive integer \(l\).
Use the alphabet of group generators of \(H\) with formal inverses, and the disjoint alphabet \(B\).
Use the first \(l\) enumerated relations of \(H\) and all commutators between a generator of \(H\) and a letter of \(B\).
There are no other required relators.
Use one generator for each inverse pair of \(S\).

The color at \(v_0\) is a pair \((\eta(v_0),F(v_0))\) with \(\eta(v_0)\in\mathcal L\) and \(F(v_0)\in\mathbb F_2^r\).
Require the following at \(v_0\).

* For every \(s\in S\), \(\eta(sv_0)=\eta(v_0)\) and \(F(sv_0)\) equals \(F(v_0)\) outside the block of \(s\).
* For every \(M\in\operatorname{GL}_r(\mathbb F_2)\), \(F(t_M v_0)=M F(v_0)\).
* For every signed \(b\in B^{\pm1}\), \(F(b v_0)=F(h_b v_0)\), using the inverse word convention above.
* For every \(w\in\eta(v_0)\), \(F(wv_0)=F(v_0)\), and also \(F(Jv_0)\ne F(v_0)\).

The last inequality is required even if \(\eta(v_0)\) is empty.
These are finite rules on words, with no quantification over points other than the root in the rule itself.
Choose the largest length used or one, whichever is greater, and enumerate all patterns on the free word ball satisfying these conditions at the root.
This is an effective instance of C492, including if there are no allowed patterns.

### The table of binary functions

Given the perfect action of part 1 define
\[
    V_0=\{f\in V:f(Jx)+f(x)\text{ is constant in }x\},
       \qquad d(f)=f(Jx)+f(x) \quad(f\in V_0).
\]
This is a vector space with a linear map \(d:V_0\to\mathbb F_2\).
It is onto since \(J\) pairs all points freely and one may take opposite values on each pair.
Each \(T_b\) preserves the space and \(d\) since \(b\) commutes with \(J\).
Take the nonempty finite set
\[
      Y=\{(f_1,\ldots,f_r)\in V_0^r:
                          (d(f_1),\ldots,d(f_r))\ne0\}.
\]
It is invariant under the specialized \(H\)-action.
Indeed the action on the vector of differences is obtained by replacing each \(T_b\) by \(1\), leaving the shifts and projections on the coordinate positions unchanged.
The resulting matrices are invertible since the generators act by elementary block additions.

Use \(X\times Y\) with \(B\) acting on \(X\) and \(H\) acting on \(Y\).
For each \(x\) choose a successful \(L\) in (1), and use it for \(\eta\) throughout \(\{x\}\times Y\).
Use
\[
               F(x,f)=(f_1(x),\ldots,f_r(x)).
\]
The first two rules follow from the block changes and scalar words.
The pullback by \(T_b\) evaluates at \(b^{-1}x=bx\) for a generator and likewise for the inverse signed letter.
This gives the third rule.
The chosen loops fix the first coordinate, and the nonzero vector of differences gives the last inequality everywhere.
The two actions commute and all the relators of \(H\) hold.
This proves part 1.

### From colorings back to permutations

Now assume the approximation hypothesis of part 2.
Choose one even \(a\) large enough for
\[
                      \frac{2(2^a-1)}{2^{3a}-1}<\frac{\kappa^2}{4}.
\]
Such an \(a\) exists because \(H,S\) did not depend on \(a\).
For this \(a\) use the instance of index \(l\) with error below \(1/l\), as \(l\) tends to infinity.
Every fixed relation of \(H\) then holds up to vanishing Hamming error, and the permutations from \(B\) commute asymptotically with each generator of \(H\).
The coloring tests hold away from a set of relative size tending to zero.

To ensure freeness for the application of [C493](Yin_C_A0493_v1.md#statement), take the direct product of each finite set with a finite quotient of \(H\) separating all nonidentity words of length at most \(l\).
Let the \(H\) generators act diagonally, using left translation on the quotient.
Let \(B\) act trivially on that extra factor and pull back all colors from the original set.
The extra action satisfies the relators and has no fixed points for every separated word.
All coloring errors and commutation errors are unchanged.
This gives a sofic approximation of \(H\).
For the formulation with one permutation per group element, choose a fixed representative word for each element, with the empty word for the identity.
Products agree asymptotically since every fixed relation eventually occurs, and switching to a fixed representative of any one of the words used in the rules changes a vanishing fraction of evaluations.

All the hypotheses of C493 are therefore satisfied with the coordinate sets of size \(a\), the letters \(B\), the prescribed loops \(\eta\), and the single prescribed non-loop \(J\).
It gives finite permutation models with passing fraction tending to one.
They require no involution condition in the definition of the value of (1).
This proves part 2.
The presentation conclusions follow by applying the two implications of C492 separately to each member of the list.

## Current assessment

[Selected decision](#decision-reviewed-binary-table)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:04 |
| status | open |
| reason | The encoding by binary functions and the quantifiers for the finite presentation list await independent review together with the extraction in C493. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two implications between finite tests with one forbidden loop and computably listed local coloring rules, followed by the presentation consequences. |
| argument | [Argument](#argument) | Universal elementary group, prescribed words, finite specializations and direct product with separating quotients. |
| dependency | [C493](Yin_C_A0493_v1.md#statement) | Extraction of a finite permutation test from the estimates on binary rows for one fixed group and one sufficiently large number of coordinates. |
| dependency | [C492](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | The two directions for a finite presentation with a distinguished word, without its conditional computability input. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 on property (T) of the elementary group of size three over a finitely generated unital associative ring. |
| support | [BCLV24](../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 motivates the single forbidden loop and the involution hypothesis on the exact model. |

### Decision reviewed-binary-table

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:10 |
| status | proved |
| reason | The free associative ring gives the required words with one fixed Kazhdan generating set. The affine condition distinguishes the central involution everywhere. Separating finite quotients supply freeness for the row comparison and do not change the local errors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two implications between finite tests with one forbidden loop and computably listed local coloring rules, followed by the presentation consequences. |
| argument | [Argument](#argument) | Universal elementary group, prescribed words, finite specializations and direct product with separating quotients. |
| dependency | [C493](Yin_C_A0493_v1.md#statement) | Extraction of a finite permutation test from the estimates on binary rows for one fixed group and one sufficiently large number of coordinates. |
| dependency | [C492](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | The two directions for a finite presentation with a distinguished word, without its conditional computability input. |
| dependency | [EJZ10](../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 on property (T) of the elementary group of size three over a finitely generated unital associative ring. |
| support | [BCLV24](../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 motivates the single forbidden loop and the involution hypothesis on the exact model. |
| review | [Independent finding R436](../audits/reviews/Yin_R_A0436_v1.md#finding) | Full proof including the fixed group for all vector lengths, signed letters, both model implications and the applications of C493 and C492. |
