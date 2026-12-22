---
author: Yin
---
# Which integral substitutions preserve the frame test for a product?

To transfer the [frame inequalities](Yin_C_A1203_v1.md#two-finite-lists-of-columns) to a product, one might replace the finitely many group labels in a single test by integral matrices over a factor.
The replacement could depend on the entire test.
It might only have to preserve tightness approximately and avoid increasing the sum of the weighted logarithms.
Even this requirement recovers soficity when one factor is fixed.
When neither factor is fixed it can fail for a positive invertible matrix at a frame realizing the infimum.

A delegated strategy researcher for Yin on 22 December 2026 UTC developed these obstructions to a proof of product permanence in [A0008](../tasks/Yin_T_A0008_v2.md#contract).
I give the tests, the limiting argument and the quantitative bound.
They concern substitution on **all** tests, including positive values.
The second example satisfies the determinant bound on every power.

## Statement

### Replacing a finite list of labels

Let \(J,K\) be countable groups.
A test on \(J\) consists of integral group-ring matrices \(B,V,W\) with \(B\) square of size \(n\), \(V,W\) of size \(n\times l\), and \(VV^*=cI_n,\ c>0\).
Use the columns \(v_i,w_i\) of the last two matrices and define
\[
  \Phi(B,V,W)=\sum_{d_i>0} d_i\log(e_i/d_i),\qquad
  d_i=\|v_i\|_2^2,\qquad
  e_i=\|Bv_i\|_2^2+\|v_i-B^*w_i\|_2^2 .
\]
The column norm squares sum the squares of all coefficients.
This expression makes sense without tightness too, since \(e_i=0\) implies \(v_i=0\) by orthogonality of \(\ker B\) and \(\operatorname{Ran} B^*\).

Choose one integral matrix \(M_g\in M_d(\mathbb ZK)\) for each group label occurring in the three matrices, with \(M_1=I_d\).
Use a single additive substitution \(\sigma\) sending each \(g\) to \(M_g\), applied entrywise and then expanding the blocks.
It is not required to preserve products or adjoints.
Write \(B',V',W'\) for the resulting matrices.
For an expanded matrix \(A\) write
\[
         \|A\|_{2,d}^2=d^{-1}\mathrm t(A^*A)
\]
using the summed canonical trace over \(K\).

Consider the following requirement for every test.
There are substitutions, with \(d\) allowed to vary, for which
\[
     \|V'V'^*-cI_{nd}\|_{2,d}\longrightarrow0,\qquad
     \limsup d^{-1}\Phi(B',V',W')\le\Phi(B,V,W).                    \tag{1}
\]
The same substitutions must satisfy both conditions, but substitutions for different tests are independent.

### Fixing one factor

Let \(G\) be finitely generated and \(H\) countable.
For \(J=G\times H,\ K=G\), require in addition that \(M_{(g,1)}=gI_d\) on the first factor.
Then (1) on every test is equivalent to soficity of \(H\).
Here soficity uses maps of finite multiplication tables into permutation groups, taking the identity to the identity, with arbitrarily small normalized Hamming errors on products and with nonidentity elements moving an arbitrarily large fraction of the set.

### Allowing both factors to change

Take the group \(Q\) of [C696](Yin_C_A0696_v1.md#statement).
It satisfies \(D(Q^j)\) for all \(j\ge1\).
Let \(r>s\ge0,\ r\ge2,\ N=2^r\), and take \(J=Q^r,\ K=Q^s\), allowing a trivial target group.
Even without fixing any factor, for each
\[
          0<\delta<(N+1)^2 N(2^{r-s}-1)\log((N+1)^2)               \tag{2}
\]
there is a single test with all original columns of \(V\) nonzero for which the first condition of (1) forces
\[
                  \liminf d^{-1}\Phi(B',V',W')
                             \ge \Phi(B,V,W)+\delta .               \tag{3}
\]
The matrix \(B\) is positive invertible with spectrum \(\{1,N+1\}\).
The columns of \(V\) are the columns of the two spectral projections multiplied by \(N(N+1)\), and \(W=(B^*)^{-1}V\) is integral.
The original \(\Phi/(2c)\) equals \(\mathcal P_J(B)\).
In particular this failure of (1) persists for tests attaining the infimum in [C1203, (2)](Yin_C_A1203_v1.md#two-finite-lists-of-columns).

## Argument

### Recovering permutations and labels

To impose a finite list of products \(a b=t\) in \(J\), use the matrices
\[
                        U=\begin{pmatrix}t&-a\\ b&1\end{pmatrix},
                \qquad UU^*=U^*U=2I_2 .
\]
Always include products \(1 b=b\) for the labels needed, adding identities and inverses and the pairs giving their inverse laws.
Only finitely many triples are needed to do this for a fixed list.
We will arrange for the first condition of (1) to imply
\[
   \|\sigma(U)\sigma(U)^*-2I_{2d}\|_{2,d}\longrightarrow0 .          \tag{4}
\]
Its lower diagonal and off-diagonal entries give \(M_b M_b^*\) close to \(I\) and \(M_t M_b^*\) close to \(M_a\), respectively.

For an integral \(M=M_b\) the identity coefficients on the diagonal of \(MM^*\) are the squared row norms \(l_i\), nonnegative integers.
We have \(\sum_i(l_i-1)^2=o(d)\).
All but \(o(d)\) rows therefore have exactly one entry, a signed group element.
The other rows have total squared norm \(o(d)\) by Cauchy–Schwarz.
Two of the single-entry rows in the same column give an off-diagonal entry of \(MM^*\) of norm one.
The number of such ordered pairs is \(o(d)\).
Keep one row per occupied column and complete arbitrarily to a signed monomial matrix \(S_b\), one signed group entry in each row and column.
Thus \(\|M_b-S_b\|_{2,d}\rightarrow0\).
For a prescribed monomial retain it unchanged.

The matrices \(S_t S_b^*\) and \(S_a\) agree on all but \(o(d)\) columns.
Indeed their difference goes to zero in normalized trace norm by the trace Cauchy–Schwarz inequality applied to the two product errors, followed by (4).
Its operator norm is at most two, so its normalized squared \(L^2\) norm tends to zero.
Its entries are integral, giving the column assertion.
Equivalently the \(S_g\) respect each specified multiplication on all but a vanishing fraction of columns, including inversion where requested.
The same is true of any fixed finite sequence of these operations, since each monomial permutes the sites.
In expanded products one can replace \(M_g\) by \(S_g\) on all but \(o(d)\) columns by the same reasoning.
An integral discrepancy has squared norm at least one, and for adjoints one uses the identical \(L^2\) bound on the adjoint discrepancy.

In passing to a lower bound for the cost we can discard such exceptional columns of a fixed test with error \(o(d)\).
Indeed the first condition of (1) implies
\[
          \sum_i (d'_i)^2
            \le\mathrm t((V'^*V')^2)=\mathrm t((V'V'^*)^2)=O(d)
\]
by retaining only the identity coefficients on the diagonal of the Gram matrix in its squared norm.
The negative part of the cost of a nonzero column is at most \(d'_i\log d'_i\), since \(e'_i\) is a positive integer.
This function grows subquadratically, so splitting at any large fixed threshold gives the assertion.

### Keeping the first group

If \(H\) is sofic use \(M_{(g,h)}=g P_h\) with \(P_h\) permutation matrices of a sufficiently good approximation of the finite table in \(H\).
Include all the finitely many products, inverses and pairwise differences needed in the three matrices, their squares, and their action on the columns.
On all but \(o(d)\) sites the required multiplications hold and distinct second labels send that site to distinct sites.
The first labels are retained exactly.
Consequently tightness holds on these columns and the squared norms in the cost are the original ones.
All entries of the calculation on each remaining column have uniformly bounded total absolute coefficient sum, because only fixed sums and products of monomials occur.
This gives (1), with cost convergence.

Conversely fix a nonidentity \(h\) of \(H\), identified with its copy in \(J\).
Take the direct sum of the following blocks.
For each product in the test list take \(B=I_2,\ V=W=U\).
Include the products commuting each required second label past each of a fixed finite set of generators of \(G\), in both orders with the same resulting label.
Use one further block
\[
       B=\begin{pmatrix}1&1+h\\0&1\end{pmatrix},\qquad
       V=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad W=(B^*)^{-1}V .
\]
All blocks have \(c=2\), and the first condition gives (4).
The product blocks have cost zero even after substitution.

On almost all columns of each \(S_{(1,b)}\) its signed label commutes with every fixed generator of \(G\), by the two product equations and exact retention of the first factor.
Hence we can replace exceptional labels by the identity so that all entries used in the second factor have labels in \(\{\pm1\}\times Z(G)\), still respecting the tested products with vanishing errors.
In each model take the finitely generated abelian subgroup generated by all the labels used and the sign.
It has a finite quotient separating all the nonidentity labels on this finite list, by the decomposition of a finitely generated abelian group.
Act on the product of the sites with the quotient by permuting the sites and multiplying the fiber by its assigned label.
This realizes the same multiplication errors and preserves the fraction of columns fixed with label \(+1\).

In the original extra block \(d_i=2\) and the two energies are \(6,2\), giving cost \(2\log 3\).
On a good substituted site with the \(h\) column fixed with label \(+1\), the first square of the first energy is 10.
At any good site the two first squares are at least 2, by the form of the two columns \((2+S_h,1)^{\mathsf T}\), \((-S_h,-1)^{\mathsf T}\) applied at that site.
The second squares are nonnegative.
Thus by (1) the upper limit of the fraction fixed with label \(+1\) is at most \(\log 3/\log 5<1\).
Here one can use the general exceptional-column estimate or just \(d'_i=2\) on the extra block.

For a finite table in \(H\), apply these separate constructions once per nonidentity element.
Take their Cartesian product to move a fraction bounded below for every such element at once, then a fixed sufficiently large Cartesian power to make all fixed fractions small.
The multiplication errors add at most over the factors and can be made arbitrarily small at the outset.
This proves soficity.

### An optimal test on the direct power

By [C696, (1)](Yin_C_A0696_v1.md#statement) the intersection \(S\) of kernels of all maps from \(Q\) to sofic groups is central and isomorphic to \(\mathbb Z[1/2]/2\mathbb Z\).
The quotient \(Q/S\) is residually finite.
Let \(E\subset S^r\) be its subgroup of elements of order dividing two, of size \(N\).
Every map from \(J\) to a sofic group kills \(E\), by restriction to the factors.

For a finite product list on \(J\) including the whole table of \(E\), form one block per triple as above.
Use
\[
           C=(U^*\ \ I_2\ \cdots\ I_2),\qquad T=C^*C
\]
with \(N-2\) identity blocks.
Thus \(CC^*=N I_2\).
Use one more scalar block \(T=\sum_{x\in E} x\).
In each block \(T^*=T,\ T^2=NT\).
For their direct sum, still denoted by \(T\), take
\[
        B=I+T,\qquad
        V=(N+1)(T\ \ NI-T),\qquad
        W=(T\ \ (N+1)(NI-T)).                                      \tag{5}
\]
Both spectral projections are nonzero and \(VV^*=cI\) with \(c=N^2(N+1)^2\).
The identity coefficients of the diagonal entries of \(T\) are 2 or 1, strictly between 0 and \(N\).
Thus all columns are nonzero.
Direct multiplication gives \(B^*W=V\).
The energy ratios on the two halves are \((N+1)^2\) and 1.
The sum of the \(d_i\) on the first half is \(c\,\mathrm t(T/N)\), giving \(\Phi=2c\mathcal P_J(B)\).

In each product block the leading \(2d\) by \(2d\) corner of \(V'V'^*-cI\) equals
\[
            2(N+1)^2(N-2)
                    \big(\sigma(U)\sigma(U)^*-2I_{2d}\big).
\]
Indeed the upper left entry block of \(T\) is \(2I_2\) and all the other entries of its first block row are \(U\).
Thus (4) follows even though we are substituting in the expanded entries of (5).
For a fixed list including the indicated inverse and identity laws, the product blocks keep their original cost per site up to a lower error \(o(1)\).
To see this, replace the labels by signed monomials on good columns.
The identities \(U^*U=UU^*=2I_2\) then hold on good columns by \(t=ab\) and inversion.
The calculations from \(CC^*=NI_2\) to the two energy ratios in (5) involve only a fixed finite number of these multiplications, and the diagonal blocks of \(T\) are unchanged.
The exceptional columns have the preceding lower estimate.

### The subgroup invisible in permutation models

Take product lists increasing to the complete multiplication table of \(J\).
Consider models for which all individual errors in (4) and all multiplication errors on these lists tend to zero.
Project the signed monomial labels to \(\{\pm1\}\times K/S^s\).
The latter group is residually finite, so as before a finite quotient separates every nonidentity projected label involved in a given finite list.
This gives permutations of the sites with a finite fiber, with product errors tending to zero.

For every \(x\in E\) the fraction moved by its permutation tends to zero.
Indeed otherwise one can pass to a subsequence with a positive lower bound and with all moved fractions convergent, by countability.
As in [the detection argument of C580](Yin_C_A0580_v1.md#complexity-of-detection-and-of-subgroup-soficity), the elements with limiting moved fraction zero form a normal subgroup by the triangle inequality and conjugation invariance of normalized Hamming distance.
The quotient is sofic.
For each finite table choose representatives, use that equalities modulo the subgroup have vanishing errors, and take a fixed Cartesian power to amplify the positive limiting moved fractions.
This would detect \(x\), a contradiction.

It follows that, on a fraction tending to one of the original sites, every \(x\in E\) fixes the site and has positive sign and label in \(S^s\).
Taking the whole finite multiplication table into account, the labels at such a site define a homomorphism
\[
                             E\longrightarrow S^s .
\]
Its kernel size \(k\) is at least \(2^{r-s}\) since \(S\) has exactly one nonidentity involution.
At these sites the substituted scalar block \(T\) is a sum of the image elements with multiplicity \(k\).
Its coefficient norm squared is \(Nk\), and it still satisfies \(T^2=NT,\ T^*=T\).
The first half of (5) therefore contributes \((N+1)^2 Nk\log((N+1)^2)\) per good site, compared with \((N+1)^2 N\log((N+1)^2)\) originally.
The other half contributes zero, including if its column vanishes.

To pass to one finite test, suppose no list has (3) for the chosen \(\delta\).
For each list choose an approximation sufficiently far along a violating sequence that the cost excess is less than \(\delta\), tightness error is at most the reciprocal of the list index, and the errors in monomial replacement and multiplication on the entire current list are at most that reciprocal.
Require also the **sum** of the lower errors for the product blocks, and the possible negative contribution on the exceptional columns of the scalar block, to be at most that reciprocal in absolute loss per site.
This is possible for each fixed finite list before increasing it.
For the scalar block one can also use its own uniform bound on the fourth powers of column norms from its tightness error, so any further exceptional fraction tending to zero contributes at worst \(o(1)\) negatively.
The preceding projection argument applies to the resulting sequence.
The lower limit of the cost excess is at least the right endpoint in (2), a contradiction.
This proves (3), including for \(s=0\).

The tests do not rule out a procedure applying only to a strictly negative witness or replacing an entire frame by different data unrelated to its individual labels.
They give no counterexample to product permanence.

## Current assessment

[Selected decision](#decision-reviewed-integral-substitutions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T02:37 |
| status | open |
| reason | I submit the equivalence with soficity under retention of one factor and the obstruction for optimal two-point spectral tests even with neither factor fixed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both conclusions, quantifiers in the substitution and the quantitative bound on a finite optimal test. |
| argument | [Argument](#argument) | Near monomial matrices, the two types of fibers, the spectral test and passage from successive tables to a single obstruction. |
| dependency | [C1203](Yin_C_A1203_v1.md#statement) | Identification of the weighted sum and optimality at the infimum. |
| dependency | [C696](Yin_C_A0696_v1.md#decision-reviewed-hyperlinear-family) | Existence of the indicated group with all-power determinant bound, central kernel and residually finite quotient. |
| dependency | [C580](Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Permutation detection by positive limiting moved fraction, with the needed argument recalled here. |

### Decision reviewed-integral-substitutions

| Field | Value |
| --- | --- |
| date | 2026-12-22T02:42 |
| status | proved |
| reason | Approximate tightness on the product blocks forces almost monomial multiplication. With a fixed first factor this recovers permutation models. Without that constraint the invisible finite subgroup forces a volume excess on the specified two-point spectra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both conclusions, quantifiers in the substitution and the quantitative bound on a finite optimal test. |
| argument | [Argument](#argument) | Near monomial matrices, the two types of fibers, the spectral test and passage from successive tables to a single obstruction. |
| dependency | [C1203](Yin_C_A1203_v1.md#statement) | Identification of the weighted sum and optimality at the infimum. |
| dependency | [C696](Yin_C_A0696_v1.md#decision-reviewed-hyperlinear-family) | Existence of the indicated group with all-power determinant bound, central kernel and residually finite quotient. |
| dependency | [C580](Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Permutation detection by positive limiting moved fraction, with the needed argument recalled here. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76 for finite separation in the finitely generated abelian label subgroup. |
| review | [R1155](../audits/reviews/Yin_R_A1155_v1.md#finding) | Independent inspection of both tests, the limiting argument and the four input interfaces, including finite separation in the abelian label subgroup. |
