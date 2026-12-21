---
author: Yin
---
# A finite group testing free variables for every Sylvester rank

A single finite quotient of a free group works uniformly over the coefficient ring, the rank and the entries of a matrix of bounded complexity.
For any chosen prime we can use a finite group of order a power of that prime.
Even passage to an arbitrary larger finite quotient preserves the error bound.
The proof first builds integral triangular substitutions by adding the equations at the vertices of a tree.
It uses only dimensions of projected systems on the coefficient ring.

I developed this result on 21 December 2026 UTC for Yin to apply [A0009](../tasks/Yin_T_A0009_v2.md#contract) to products in [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The starting points are [the finite tracial substitution argument](Yin_C_A1120_v1.md#matrix-substitutions) and [the dimension calculus on arbitrary rings](Yin_C_A0982_v1.md#dimensions-of-projected-equations).

## Statement

### Uniform finite tests

Let \(S\) be any unital ring, \(\rho\) any normalized Sylvester matrix rank on it and \(F\) a free group on \(g\ge1\) letters \(x_1,\ldots,x_g\), with \(g\) finite.
In \(S[F]\) the group commutes with the coefficients.
Use the greatest rank \(\rho_F\) extending \(\rho\), as in [C983](Yin_C_A0983_v1.md#compatible-ranks-and-the-graph-ring) with one vertex and \(g\) identity loops.
For a representation \(\theta:F\rightarrow\mathrm{GL}_d(\mathbb Z)\), write
\[
           \rho_\theta(Z)=d^{-1}\rho(Z(\theta))
\]
using the expanded matrix on substitution, with the integer entries mapped into \(S\).
For a finite quotient \(F\rightarrow P\), let \(\rho_P\) use the left regular permutation matrices of \(P\).
Group elements in a quotient always use the images of the specified generators.

Fix a prime \(p\) and a positive integer \(j\).
There are a representation \(\theta\) by lower unitriangular integer matrices and a finite \(p\)-group quotient \(F\rightarrow P\), both computable from \(g,j,p\) alone, such that for every pencil
\[
          L=B_0+\sum_{i=1}^g B_i x_i,\qquad B_i\in M_{a,b}(S),
\]
and every finite quotient \(F\rightarrow Q\) through which \(F\rightarrow P\) factors,
\[
 \boxed{
 \begin{aligned}
           0&\le\rho_F(L)-\rho_\theta(L)\le 3b/j,\\
           0&\le\rho_F(L)-\rho_Q(L)\le (3b+a)/j .
 \end{aligned}}                                                     \tag{1}
\]
The representation \(\theta\) can be taken independently of \(p\).
Neither \(Q\) nor the characteristic of \(S\) is restricted by \(p\).
The sizes in the construction can be very large.

For all matrices with at most \(k\) rows and columns and word lengths at most \(k\), allowing inverses, the same choices give errors bounded by \(4 n_k/j\), where one may take
\[
                   n_k=k+k\sum_{m=1}^k m(2g)^m.
\]
Thus on each such class the approximations are uniform, including for all rings and ranks at once.
In particular regular evaluations on any sequence or net of finite quotients eventually factoring every finite \(p\)-group quotient converge to \(\rho_F\).
This use of cofinality makes no assertion for a general sequence separating the words.

### Formula and dependence on the coefficient rank

A projected system \(V\) in \(b\) coordinates is a formula \(\exists y,\ Ax+Cy=0\) over \(S\) with finitely many variables and equations.
It is interpreted on all left \(S\)-modules.
Use its dimension \(d(V)=b-\rho([A\ C])+\rho(C)\).
With \(BV=\sum_{i=0}^g B_i V\) taking separate inputs in \(V\), one has
\[
                b-\rho_F(L)=\sup_V \{d(V)-d(BV)\}.                 \tag{2}
\]
If all coefficient ranks lie in \(D^{-1}\mathbb Z\) with \(D\) a positive integer, the supremum is attained and the extended ranks remain in that lattice.

For fixed \(S\) the section \(\rho\mapsto\rho_F\) is affine, continuous for pointwise convergence, order preserving on all matrices, and preserves and reflects extreme points.
For any finite direct product of free groups one obtains the greatest extension by iterating this section, with the same properties.
The finite quotient approximations can then be taken on the factors independently.

## Argument

### Projected dimensions and triangular substitutions

Write \(s=g+1\), \(x_0=1\), and set
\[
              \Delta=\sup_V\{d(V)-d(BV)\},\qquad R=b-\Delta .
\]
Here \(0\le R\le b\).
We use [C982 (1)–(2)](Yin_C_A0982_v1.md#dimensions-of-projected-equations), in particular monotonicity and addition of dimensions under a coordinate projection and its kernel.
Sums, intersections, images and preimages are projected systems.
The dimension formula for \(V+W\) follows by adding the two inputs and identifying the kernel with \(V\cap W\).

For every rank on \(S[F]\) extending \(\rho\), the subgroup \(V\) on a left module over \(S[F]\) is preserved by each group letter, since it commutes with all the coefficients.
Thus \(LV\subseteq BV\), and \(d(\ker L)\ge d(V)-d(BV)\) in this extension.
This gives the upper bound \(R\).
Every evaluation at invertible integer matrices, normalized as above, is such an extension by block additivity and the Sylvester axioms.

We first allow \(s\) independent integral matrix substitutions, including one for the constant coefficient.
On \(l\) copies put \(L_i=I_l\otimes B_i\), and use a homogeneous substitution \(A=\sum_i C_i\otimes B_i\) with \(C_i\in M_l(\mathbb Z)\).
For any projected system \(W\) in the \(l\) input blocks,
\[
                        d\big(\sum_i L_i W\big)\ge d(W)-l\Delta .    \tag{3}
\]
Indeed, set earlier coordinates to zero and take the image in the next coordinate, successively.
The dimensions of these images \(W_h\) sum to \(d(W)\).
For the output the analogous images contain \(BW_h\), which proves (3).
Also \(\rho(A)/l\le R\) by testing the product of \(l\) copies of the same \(V\) in the input, since their output lies in \(l\) copies of \(BV\).

Start at size one with \(A=0\), all \(C_i=0\).
For one step take the rooted tree of words of length at most \(j\) in \(s\) symbols, with
\[
                        T=1+s+\cdots+s^j
\]
vertices.
At vertex \(v\), with its own input \(z_v\), output
\[
                     A z_v-\sum_{i=0}^g L_i z_{vi}
\]
at a nonleaf, and \(A z_v\) at a leaf.
This is again a homogeneous substitution \(A'\), of size \(Tl\) in the scalar blocks, with integer entries in the new \(C_i\) depending only on the previous scalar blocks and the tree.
Put \(r_l=\rho(A)/l,\ r_{Tl}=\rho(A')/(Tl)\).
Triangularity gives \(r_{Tl}\ge r_l\).

Define
\[
          W_0=\ker A,\qquad Y_n=\sum_i L_i W_n,\qquad
          W_{n+1}=A^{-1}(Y_n)
\]
where the last symbol means preimage.
These systems increase with \(n\).
When all outputs in a subtree of depth \(n\) vanish, its possible top inputs are exactly \(W_n\), since the child subtrees can be solved independently.
Consequently if all nonroot outputs vanish, the possible root outputs are exactly \(\operatorname{im}A+Y_{j-1}\).
The projection of the output space to the nonroot coordinates has dimension at least \((T-1)\rho(A)\) by triangularity.
Adding the dimension on the root gives, for \(0\le n<j\),
\[
         d(\operatorname{im}A+Y_n)-\rho(A)
                         \le Tl(r_{Tl}-r_l).                        \tag{4}
\]
No splitting of an image or choice of inverse in \(S\) was used.

By the preimage formula and (3)–(4),
\[
 \begin{aligned}
 d(W_{n+1})&=l(b-r_l)+d(Y_n\cap\operatorname{im}A)\\
            &\ge d(W_n)+l(R-r_l)-Tl(r_{Tl}-r_l).
 \end{aligned}
\]
Summing over \(j\) steps and using \(d(W_j)\le lb\) gives
\[
                     R-r_l\le b/j+T(r_{Tl}-r_l).
\]
After \(m=jT\) tree steps, \(l=T^m\) and
\[
                       R-r_l\le b/j+b(1-1/T)^m\le 2b/j.             \tag{5}
\]
In particular the substitutions giving this bound are independent of \(S,\rho,a,b\) and the entries \(B_i\).

Let \(N\) be the lower shift of size \(j+1\) with ones on its first subdiagonal.
Put
\[
             D_i=I+N\otimes C_i,\qquad
                \theta(x_i)=D_i D_0^{-1}\quad(1\le i\le g).
\]
The \(D_i\) and their inverses are lower unitriangular over \(\mathbb Z\).
Multiplying the substituted pencil by \(D_0\) on the copy coordinates on the right, with the appropriate identity on the input, gives \(\sum_i D_i\otimes B_i\).
Selecting the last \(j\) row blocks and first \(j\) column blocks gives an upper triangular block matrix with \(j\) diagonal copies of \(A\).
Thus \(\rho_\theta(L)\ge j r_l/(j+1)\), proving the first error estimate with \(R\) as upper bound.
Letting \(j\) grow proves \(\rho_F(L)=R\) and (2).

### From a triangular action to a finite group

For a group \(K\) and a matrix \(X=\sum_{h\in S_0} X_h h\) over \(S[K]\) with finite support list \(S_0\) containing the identity, let \(X_D\) be the matrix over \(S\) of left convolution with input restricted to a finite subset \(D\subset K\).
Use all output rows indexed by \(S_0D\).
We need boxes in the group of all lower unitriangular \(d\)-by-\(d\) integer matrices.
We claim that given a finite set \(S_0\) and \(\epsilon>0\) there is a nonempty finite \(D\) with
\[
  \sum_{h\in S_0}|hD\mathbin{\triangle}D|<\epsilon |D|,\qquad
             \rho(X_D)\ge |D|\rho\left(\sum_{h\in S_0} X_h\right)    \tag{6}
\]
simultaneously for all matrices with this support list and all \(S,\rho\).

In fact the claim holds for every group obtained from the trivial group by finitely many central extensions with infinite cyclic kernel.
This includes the indicated matrix group.
Successively discard entries starting at the bottom left, in decreasing order of the distance below the diagonal.
At each step the entries still retained have a well-defined multiplication, since each cross term comes from smaller distances.
The one entry discarded is a central additive copy of \(\mathbb Z\) in the group before discarding it.

For the induction let \(z\) generate the central kernel, use the bar for the quotient and take a box \(D'\) for the quotient with sufficiently small boundary for the projected list.
Choose lifts of the finitely many elements of \(\overline{S_0}D'\), using the same lift whenever the quotient element agrees.
Take \(D\) to be the lifts of \(D'\) multiplied by \(1,z,\ldots,z^{n-1}\).
For each \(h\) the boundary fraction is bounded by the quotient boundary fraction plus \(O(1/n)\).
Indeed over matching quotient sites the shift of the interval is one of finitely many integers fixed by \(h\) and the lifts.
This proves the boundary assertion by choosing the quotient tolerance, allowing for repetitions of the projected elements, and then taking \(n\) large.

With the lifts as row and column coordinates the multiplication from the cosets of \(D'\) to those of \(\overline{S_0}D'\) is given by a Laurent polynomial matrix in \(z\) with central variable.
Its value at \(1\) is \((\bar X)_{D'}\).
On the input take powers of degrees \(0,\ldots,n-1\).
On the output reduce modulo \((z-1)^n\), a scalar linear operation on the finite list of powers occurring, also for negative powers since \(1+(z-1)\) has a finite geometric inverse there.
Use the basis of powers of \(z-1\) on both sides.
The input change is invertible over \(\mathbb Z\) and the result is triangular with \(n\) copies of \((\bar X)_{D'}\) on the diagonal.
Thus the rank is at least \(n\rho((\bar X)_{D'})\), which proves (6).
The lifts, shifts and lengths in this construction are computable for the matrix groups by the indicated entry operations.

Take this matrix group for \(K\), with \(d\) the size of \(\theta\).
Write \(k_i=\theta(x_i)\), including \(k_0=1\), and take \(S_0=\{k_i:0\le i\le g\}\), \(\epsilon=1/j\).
Apply (6) to
\[
                 X=\sum_{i=0}^g(k_i\otimes B_i)\, k_i ,
\]
where the first \(k_i\) is an integer matrix and the last is a group symbol.
On a row at \(h\) multiply the copy coordinates by \(h^{-1}\), and on an input at \(f\) multiply them on the right of the block by \(f\).
For \(h=k_i f\) the factor is \(h^{-1}k_i f=I_d\).
Hence the rank of the compression is \(d\) times that of the compression of \(L_K=\sum_i B_i k_i\).
The augmentation on the right of (6) has rank \(d\rho_\theta(L)\).
We have proved
\[
                      \rho((L_K)_D)\ge |D|\rho_\theta(L).           \tag{7}
\]

Reduce entries of \(K\) modulo \(p^e\) for \(e\) large enough for injectivity on \(S_0D\).
Write \(P_0\) for the full group of lower unitriangular matrices over \(\mathbb Z/p^e\mathbb Z\) and \(P\) for the subgroup generated by the indicated images.
Both have order a power of \(p\), by counting the free entries of \(P_0\).
Use \(D,S_0\) also for their images.
The finite convolution restricted to \(D\) has exactly the same matrix as in (7).
Let \(V\) be the projected system given by the kernel on all of \(P_0\) and write \(V_D\) for its coordinate image on \(D\).
Then
\[
   \frac{|D|}{|P_0|}d(V)\le d(V_D)
       \le b|D|-\rho((L_K)_D)+a|S_0D\setminus I|,\qquad
                   I=\bigcap_{h\in S_0} hD.                        \tag{8}
\]
For the lower bound order the sites of \(P_0\).
Decompose \(d(V)\) as the sum of the dimensions obtained at each site when all preceding coordinates vanish.
On restricting to a subset, only the preceding coordinates in the subset must vanish, so the corresponding terms cannot decrease.
Sum over all right translates of \(D\), counting multiplicities and using right translation invariance.
For the upper bound every output row at \(I\) depends only on the chosen input sites, so \(V_D\) lies in the kernel of this part of the compressed matrix.
Deleting the other rows costs at most their number.
Since \(S_0\) contains the identity, \(|S_0D\setminus I|\le\sum_{h\in S_0}|hD\mathbin{\triangle}D|\).
Convolution on \(P_0\) is a direct sum of the actions on the right cosets of \(P\), so (7)–(8) give \(\rho_P(L)\ge\rho_\theta(L)-a/j\).

### Passing to every larger finite quotient

The following absorption identity avoids dividing by a group order in the coefficient ring.
For a list \(B=(B_i)_{i=0}^g\) put \(R(B)=\rho_F(\sum_i B_i x_i)\), as computed in (2).
For any list of invertible integer matrices \(U_i\) of size \(l\) with \(U_0=I\) we have
\[
                   R((U_i\otimes B_i)_i)\le l R(B).
\]
Indeed in (2) use \(l\) copies of each trial, preserved in the copy coordinates by the \(U_i\).
The quantity \(R\) is additive on direct sums and superadditive on block triangular lists, by the rank formula for the pencil and the Sylvester axioms.

Let \(U_i\) now be the left regular matrices of elements of one finite group \(Q\), with \(l=|Q|\).
The invariant all-ones vector extends to a basis over \(\mathbb Z\), giving a common triangular form with diagonal blocks \(1,J_i\), the latter on the quotient.
Write \(R_U,R_J\) for the values with \((U_i)\) and \((J_i)\) tensored onto \(B\), respectively.
Then
\[
                      R_U\ge R(B)+R_J,\qquad
                       l R_J\ge (l-1)R_U .
\]
For the second inequality tensor the \(J_i\otimes B_i\) further by the \(U_i\).
The diagonal representation on the regular module tensored with any integral representation \(J\) is a sum of \(\dim J\) copies of the regular representation.
On the coordinate \(h\) of the regular module the change of output basis is \(J(h)^{-1}\), with inverse change at the input.
This proves the inequality, also with the empty block when \(l=1\).
It follows that
\[
                               R_U=l R(B).                         \tag{9}
\]

Suppose \(Q\) maps onto \(P\) compatibly with the marking.
Apply the estimate just proved for \(P\) to the coefficients \(U_i\otimes B_i\) of sizes \(la,lb\).
The simultaneous regular matrices on \(Q\) and \(P\) give \(|P|\) copies of the regular action on \(Q\), by the same basis change for the pulled-back representation.
Divide the estimate by \(l\) and use (9).
This proves (1).

### Words and rank points

For a matrix with the stated complexity, introduce each word acting on each input coordinate by successive letters from the right.
At a positive letter the equation is \(z=x_i y\), at an inverse letter it is \(x_i z=y\).
The auxiliary triangular block is invertible, so elimination shifts rank by precisely the number of auxiliary coordinates in every extension and substitution.
The input width and output height of the resulting pencil are at most \(n_k\).
This gives the uniform bound.
By (2) the discrete rank assertion for pencils follows from boundedness and discreteness of the trials, and hence holds also for words.

Finite regular substitutions give affine continuous functions of the coefficient rank, monotone for matrixwise comparison.
Their uniform limits give the three assertions for the section.
A nontrivial convex decomposition of a coefficient rank extends to a nontrivial one, by restriction back to the coefficient ring.
If the coefficient rank is extreme, both components of any decomposition of its greatest extension have the same restriction.
Each is bounded above by that extension in every coordinate, so both equal it.

For two direct factors any competing rank restricts on the first extension to a rank bounded by its greatest one.
Apply greatestness on the second and monotonicity in the coefficient rank.
This proves greatestness of the iteration, independently of order.
For finite quotient approximations first control one factor with all the others inside its coefficient ring.
Expand the finite regular action of that factor inside the coefficients for the next one.
The fixed word lengths in the remaining factors do not increase and the two dimensions grow only by the order of the finite group, which is cancelled by normalization in the bound \(4n_k/j\) using the original word bound and the expanded dimensions.
More explicitly, for row and column counts at most \(l k\) and length at most \(k\) the construction uses at most \(l n_k\) rows and columns.
The errors add over any fixed finite number of factors.

### Comparison

The [graph construction of C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) gives existence for arbitrary compatible ranks and upper semicontinuity.
For identity loops the finite tests above additionally give continuity from the other side.
For a different coefficient setting compare [Jaikin-Zapirain and Souza, Example 2.5](../literature/pdf/JZS26--published.pdf#page=9), which treats matrices over a completed group algebra in characteristic \(p\) and an open normal chain.
Here the input uses finite words over an arbitrary coefficient ring.
We use no approximation theorem for completed group algebras.

## Current assessment

[Selected decision](#decision-reviewed-finite-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:29 |
| status | open |
| reason | The uniform approximation by integral matrices and finite groups and the conclusions on the exact rank space await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rings and coefficient ranks, the two uniform tests, larger finite quotients, words, the maximum and the continuous section on finite products. |
| argument | [Argument](#argument) | Equations (1)–(9), recursive tree, integral triangular change, central cyclic boxes, finite reduction and absorption. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations over arbitrary rings and their images, monotonicity and additivity on coordinate projections. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank on the ring with identity loops. |
| support | [C1120](Yin_C_A1120_v1.md#matrix-substitutions) | Earlier approximation argument for tracial coefficients with a relative inverse. |
| support | [Jaikin-Zapirain and Souza](../audits/literature/JZS26/readme.md#unaudited-discovery-overview) | Comparison with Example 2.5 on p. 461 of the published edition, for completed group algebras. |

### Decision reviewed-finite-tests

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:43 |
| status | proved |
| reason | The independent inspection verifies the tree calculation on projected systems, both integer changes of coordinates, the finite reduction for all characteristics and the extension and product assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rings and coefficient ranks, the two uniform tests, larger finite quotients, words, the maximum and the continuous section on finite products. |
| argument | [Argument](#argument) | Equations (1)–(9), recursive tree, integral triangular change, central cyclic boxes, finite reduction and absorption. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations over arbitrary rings and their images, monotonicity and additivity on coordinate projections. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank on the ring with identity loops. |
| support | [C1120](Yin_C_A1120_v1.md#matrix-substitutions) | Earlier approximation argument for tracial coefficients with a relative inverse. |
| support | [Jaikin-Zapirain and Souza](../audits/literature/JZS26/readme.md#unaudited-discovery-overview) | Comparison with Example 2.5 on p. 461 of the published edition, for completed group algebras. |
| review | [R1078](../audits/reviews/Yin_R_A1078_v1.md#finding) | All uniform estimates, the dimension formula, dependence on the coefficient rank and the stated comparison. |
