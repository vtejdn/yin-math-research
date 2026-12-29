---
author: Yin
---

# Finitely many scalar multipliers for balanced products of Schur complements

I developed this test for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It applies to the [two products of C2015](Yin_C_A2015_v1.md#why-look-at-the-two-products) and to scalar commutation of fractions.
The parameter restriction comes from extending the [order at zero of C1052](Yin_C_A1052_v1.md#local-orders) through an affiliated inverse.
In particular it applies when a logarithmic determinant is unavailable.

## Statement

### Balanced products

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal tracial state.
Sum the trace on matrix diagonals.
Call a square matrix full if its rank equals its size, equivalently if it is invertible in the affiliated ring.
Fix finitely many systems of the form
\[
  W_i=\begin{pmatrix}L_i&D_i\\ C_i&S_i\end{pmatrix},
  \qquad U_i=S_i-C_iL_i^{-1}D_i.                                      \tag{1}
\]
The entries of \(W_i\) are polynomials in a common finite list of commuting complex parameters with coefficients in \(\mathcal M\).
The internal square block \(L_i\) may have size zero.
All \(S_i\) have the same size \(n\ge1\).
Require \(L_i,W_i\) full, so \(U_i\) is an affiliated unit.
Fix a word of length \(m\ge1\) and trace-preserving star automorphisms \(\alpha_j\) of \(\mathcal M\), acting entrywise.
Suppose
\[
    \prod_{j=1}^m\alpha_j(U_{i(j)})^{\epsilon_j}=\lambda I_n,
    \qquad \epsilon_j\in\{1,-1\}, \qquad
    \sum_{j:\,i(j)=i}\epsilon_j=0\quad\text{for every }i.               \tag{2}
\]
The possible \(\lambda\in\mathbb C^\times\) form a **finite set**.

For a discrete group \(G\) use the group algebra acting by left convolution, its finite von Neumann algebra and the group trace.
With (1) polynomial over \(\mathbb QG\) and the automorphisms induced by group automorphisms, the multipliers are algebraic over
\[
      F(G)=R_{\mathbb Q}(G*\mathbb F_2)\cap\mathbb C
\]
from [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
Here \(R_{\mathbb Q}\) denotes the actual star-regular closure and \(\mathbb F_2\) is the free group of rank two.
This allows arbitrary complex coefficients in the group-ring blocks, by using individual parameters for them.

If \(G\) is torsion-free, existence of even one such product with \(|\lambda|\ne1\) implies a fixed square integral group-ring matrix \(B\) on a finitely generated torsion-free group satisfying
\[
       \operatorname{Tr}\mathbf 1_{(0,e^{-T}]}(|B|)\ \ge\ c/T
                  \qquad (T\text{ sufficiently large})                \tag{3}
\]
for some \(c>0\).
Thus its omitted-zero logarithmic integral is \(-\infty\).
If all complex group-ring matrices on \(G\) have integer rank, the group for (3) can be taken inside \(G*\mathbb F_2\).
No example satisfying (2) with the required modulus on a torsion-free group is asserted.

### Ordinary products

Consider instead two ordinary products of full square complex group-ring matrices of the same size, with each named matrix occurring equally often on both sides, in any orders and under any entrywise group automorphisms.
Suppose the first product equals \(\lambda\) times the second.
For bounded matrix size, product length and number of group terms per entry, there is a **single finite set of algebraic numbers** containing the multipliers for all groups and automorphisms.

Expand the difference of the two sides in paths, with the factor \(-\lambda\) on the second side.
Use one variable for each nonzero coefficient slot of each named matrix and one for \(\lambda\).
Within each output entry and group element partition the paths in any way into nonempty classes of sum zero.
Take exponent vectors of their monomials, ignoring the signs.
The unit vector for \(\lambda\) belongs to the rational span of all differences of exponent vectors in a common class.
In particular some nonzero integer power of \(\lambda\) is, up to sign, a product of integer powers of within-class ratios from classes of size at least three.
If \(|\lambda|\ne1\), some such class must contain terms of unequal absolute value.

## Argument

### Orders and elimination

For a square polynomial matrix \(A(t)\) of size \(a\) full at some complex number, let \(A_N\) denote multiplication modulo \(t^N\) in the ascending power basis.
Put
\[
    \delta_N(A)=Na-\operatorname{rk} A_N,\qquad
    v(A)=\lim_{N\to\infty}\delta_N(A).
\]
We give the local calculation to include triangular blocks and the effect of internal variables.
Dimensions of images, projected systems and kernels below can be taken throughout as [dimensions of finite formulas in C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
All inclusions used for these dimensions hold on arbitrary module columns.
The ranks of bounded matrices are their range projection traces.
The defects increase weakly by shifting a kernel into the last levels.
Multiplication without truncation on inputs of degree below \(N\) has rank \(Na\).
Indeed in powers about a point of fullness the first \(N\) outputs already form a triangular map with full diagonal.
Discarding at most \(\deg(A)\) levels in the original basis costs rank at most \(a\deg(A)\), proving finiteness.
Empty blocks have order zero.

The order of a block triangular matrix adds over square diagonal blocks full at a common point.
For a lower triangular pair with diagonals \(A,B\), the kernel dimension at level \(2q\) is at most \(\delta_{2q}(A)+\delta_{2q}(B)\).
For a lower bound take the first input in the kernel of \(A_q\) shifted by \(t^q\).
The second equation then requires an output of \(B_{2q}\) supported in the last \(q\) levels.
The image there has codimension \(\delta_{2q}(B)-\delta_q(B)\), since projection of the whole image to the first \(q\) levels gives exactly the image of \(B_q\).
Lifting to a second input therefore gives dimension at least
\[
      \delta_q(A)-\big(\delta_{2q}(B)-\delta_q(B)\big)+\delta_{2q}(B).
\]
Take limits and permute the two blocks for upper triangular matrices.
All orders are unchanged by trace-preserving star automorphisms and constant row or column permutations.

For a one-variable system as in (1) write
\[
           Lz+Dx=0,\qquad y=Cz+Sx .
\]
When full it gives \(y=Ux\).
Assign it \(v(W)-v(L)\).
For the inverse use internal variables \(z,x\), internal equations \(Lz+Dx=0,\ Cz+Sx-y=0\) and output \(x\).
Its internal matrix is \(W\) and its whole matrix has, after permutations, triangular diagonal blocks \(I,L,-I\).
This negates the assigned number.
For composition keep the intermediate outputs as internal variables and impose the equations in order of application.
The internal matrix is block lower triangular with the individual \(L\)'s and identity blocks on the diagonal, using the order \(z_1,x_2,z_2,x_3,\ldots,z_m\) with \(x_{j+1}\) the output of stage \(j\).
In the whole matrix order columns by pairs \(z_j,x_j\), including the external input.
Each pair of block rows then contains \(W_j\) on the diagonal and only a possible \(-I\) linking to the next input above it.
Hence composition adds the assigned numbers whenever the systems are full at a common point.

We show that the assignment vanishes for a system giving \(I_n\) outside a countable exceptional set of complex \(t\), with full \(W,L\) there.
Write \(r\) for the size of \(L\).
The matrix
\[
                   Z=\begin{pmatrix}L&D\\ C&S-I_n\end{pmatrix}
\]
has rank \(r\) there by affiliated block elimination.
Then \(\operatorname{rk} Z_N\le Nr\).
Indeed approximate multiplication by \(t\) modulo \(t^N\) by triangular scalar matrices with that shift below the diagonal and distinct nonexceptional entries tending to zero on the diagonal.
Each is diagonalizable, so substitution into \(Z\) gives rank \(Nr\).
The bound passes to the limit by lower semicontinuity of rank, also immediate from the closed sublevels of [C128](Yin_C_A0128_v1.md#statement) for these scalar parameters.

Let \(P_N\) be the relation of all input and output pairs \((x,y)\) solving the equations modulo \(t^N\) with some \(z\).
Define
\[
      Y_N=\{y-x:(x,y)\in P_N\},\qquad
      H_N=\{x:(x,x)\in P_N\}.
\]
Write \(b_N=\dim Y_N\) and \(c_N=Nn-\dim H_N\).
Both are bounded above by \(\delta_N(L)\).
In fact \(b_N=\operatorname{rk}Z_N-\operatorname{rk}[L_N\ D_N]\).
For \(H_N\) project the kernel of \(Z_N\), of dimension at least \(Nn\), forgetting witnesses in a subspace of the kernel of \(L_N\).
Both sequences are nondecreasing, by shifting \(Y_N\) one level forward and projecting \(H_{N+1}\) to the first \(N\) levels, respectively.

Projection of \(Y_{2q}\) onto the first \(q\) levels has dimension at most \(b_{2q}-b_q\), since \(t^qY_q\subseteq Y_{2q}\).
In the last \(q\) levels the intersection with \(H_{2q}\) has codimension at most \(c_{2q}-c_q\), since projection of \(H_{2q}\) to the first \(q\) levels lies in \(H_q\).
Consequently intersecting any subspace of \(Y_{2q}\) with \(H_{2q}\) costs dimension at most
\[
                      b_{2q}-b_q+c_{2q}-c_q\longrightarrow0.          \tag{4}
\]
Here and below the subspaces in the calculation are finite projected systems.
Both \(\{x:(x,0)\in P_N\}\) and \(\{y:(0,y)\in P_N\}\) are contained in \(Y_N\).
Their intersections with \(H_N\) coincide by subtraction of diagonal pairs.
Their dimension difference in the displayed order is \(\delta_N(W)-\delta_N(L)\), since the respective parametrizations by the two kernels have the same forgotten kernel \(\ker L_N\cap\ker C_N\) in \(z\).
Equation (4) proves \(v(W)=v(L)\).

In particular, two presentations of the same generically full transfer outside countable exceptional sets have the same assigned number by composition with the inverse.
Scalar rational functions of \(t\) may occur in all blocks.
Indeed multiplying the whole system matrix by a common nonzero polynomial \(f\) multiplies the transfer by \(f\).
Compose with the inverse of \(fI_n\) to obtain a polynomial presentation.
The scalar transfer \(tI_n\) has order \(n\), directly from the truncated shift.

### Why the multiplier cannot vary

Take \(\lambda,\mu\) as extra coordinates with \(\lambda\mu=1\).
Compose the word with \(\mu I_n\) by the same polynomial constructions.
On the prescribed full locus all intermediate inverses are defined and the composite internal block is full.
Thus (2) is exactly the condition that the corresponding \(Z\) have rank at most its internal size.
By C128 this condition and the scalar equation define a closed algebraic set \(V\) before the fullness requirements.
As for the algebraic loci in C128, Noetherianity gives finitely many irreducible components.
On each component \(V_0\) containing an admissible point, all the required fullness conditions hold outside a countable union of proper closed subsets by C128.

Suppose \(\lambda\) is nonconstant on such a component.
Take a countable algebraically closed subfield \(k\subset\mathbb C\) containing coefficients of defining equations of \(V_0\) and of the exceptional subsets just chosen.
This suffices even if \(\mathcal M\) has no countable presentation.
Quotient the polynomial ring over \(k\) by the ideal of polynomials vanishing on \(V_0\) and take its fraction field \(E\).
The ideal is prime by irreducibility.
The coordinate \(\lambda=t\) is transcendental over \(k\), since a finite set of values on the component would give a constant.
Extend it to a finite transcendence basis \(t,u_1,\ldots,u_h\) of \(E/k\).
Then \(E\) is finite of some degree \(d\) over \(k(t,u_1,\ldots,u_h)\).

Represent the coordinates by their \(d\)-square scalar multiplication matrices over this last field.
Send the \(u_j\) to fixed complex numbers algebraically independent over \(k\), leaving \(t\) variable.
For every \(t\) transcendental over the resulting countable field, all denominators stay nonzero and the multiplication matrices simultaneously split by scalar similarity into the \(d\) embeddings of \(E\) extending that substitution.
Indeed in a tower of simple extensions, evaluation on the distinct roots at each stage is an invertible Vandermonde change of basis, as in [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms).
Every embedding gives a point of \(V_0\) outside all the exceptional sets by injectivity.
The scalar change of basis commutes with the action of each automorphism on operator coefficients.

Thus evaluating the systems on these multiplication matrices gives a one-variable rational presentation of size \(nd\) at the external coordinates.
It is full and satisfies the amplified identity for all but countably many \(t\).
Each named system contributes zero in total by balance, also after its automorphisms.
The added scalar transfer \(\mu I_{nd}\) contributes \(-nd\).
This contradicts (4) applied to the identity.
Hence on each admissible component the multiplier is constant.

In the group case, automorphisms of \(\mathbb C\) fixing \(F(G)\) preserve the rank tests for (1) and the composite \(Z\) by C1025.
The resulting finite set of multipliers is invariant.
A transcendental value over \(F(G)\) has infinitely many translates by such automorphisms, by translating one member of a transcendence basis and extending to the algebraic closure as in [C7 v10](Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group).
This proves the field assertion.

### Uniformity for ordinary products

Here \(V\) can instead be defined by the path sums and \(\lambda\mu=1\), without using the rank condition for \(Z\).
Pass from the product equality to (2) by multiplying on the right by the inverse of the second product.
The same nonvariation argument applies on each component of this \(V\) containing a full point.
Within the specified bounds there are finitely many choices of coefficient slots, named occurrences and partitions of paths by common output entry and group element.
Each defines a system over \(\mathbb Q\).
For each system take the constant values on **all** components on which \(\lambda\) is constant.
This finite set is invariant under every complex field automorphism, which permutes the irreducible components.
It consists of algebraic numbers and covers every possible choice of the unknown fullness loci.

For the span assertion, a failure would give an integer weight on each variable annihilating the within-class differences with nonzero weight on \(\lambda\), by rational elimination and clearing denominators.
Multiply each variable of weight \(w\) by \(s^w\) for \(s\in\mathbb C^\times\).
Each class sum remains zero.
The matrices are full at \(s=1\), so they remain full outside a countable set by C128 after clearing powers of \(s\).
The multiplier takes infinitely many values, a contradiction.
Clearing denominators in the span relation and evaluating the monomials gives the claimed integer power.
A pair of cancelling terms contributes only a sign and there are no one-term classes.
Taking absolute values proves the last assertion.

### From complex coefficients to an integral tail

First suppose a matrix over \(\mathbb CG\) has noninteger rank.
Then [C1114](Yin_C_A1114_v1.md#statement) already gives (3) on a finitely generated torsion-free group, since \(G\) is torsion-free.

In the integer rank case fix the multiplier in (2) with \(|\lambda|\ne1\).
All rank sublevels used above are defined over \(F(G)\) by C1025.
For each nonempty square block of size \(a\), fullness now means avoiding the closed locus of rank at most \(a-1\).
Pick one defining polynomial nonzero at the given solution for each such avoidance.
Adjoin reciprocal variables for these polynomials and keep the equations of \(V\) with the multiplier fixed.
The resulting proper ideal over \(F(G)(\lambda)\) has a point in a finite extension by the [residue field theorem](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
Embed this extension into \(\mathbb C\) over \(F(G)(\lambda)\).
We thus have a full solution over a field \(K\) of finite degree over \(F(G)\), since the multiplier was algebraic there.

For this solution write \(a_0=|\log|\lambda||>0\).
For \(T>0\) clip the singular values of each \(U_i\) to \([e^{-T},e^T]\), retaining its polar unitary, to obtain \(V_i\).
Set
\[
   p_i(T)=\operatorname{Tr}\mathbf 1_{(e^T,\infty)}(|U_i|)
           +\operatorname{Tr}\mathbf 1_{(e^T,\infty)}(|U_i^{-1}|).
\]
In the affiliated ring the ranks of \(V_i-U_i\) and \(V_i^{-1}-U_i^{-1}\) both equal \(p_i(T)\) by polar decomposition and invertibility.
By telescoping, the clipped product differs from \(\lambda I_n\) by rank at most \(p=\sum_{j=1}^m p_{i(j)}(T)\).
Its logarithmic determinant is zero by balance and [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Its singular values lie in \([e^{-mT},e^{mT}]\).
Each of the strict spectral subspaces below and above \(|\lambda|\) has dimension at most \(p\), since neither can meet the kernel of the difference nontrivially.
Subtract the constant \(\log|\lambda|\) in the integral.
The bound on the two subspaces gives
\[
                     n a_0\le 2p(mT+a_0).                              \tag{5}
\]

Put \(J=G*\mathbb F_2\), which is torsion-free by cyclic reduction of free product words.
Represent the coefficients in \(K\) by multiplication matrices over \(F(G)\) as above.
The amplified \(W_i,L_i\) have entries in \(R_{\mathbb Q}(J)\).
They are full since every embedding into \(\mathbb C\) over \(F(G)\) preserves the rank of these matrices on \(G\) by the defining equations of the rank loci, and passage to \(J\) preserves the spectral laws by right cosets.
Consequently the amplified transfers and their inverses have entries in the same regular closure by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
They are conjugate by a fixed scalar similarity to direct sums containing the respective original transfers and inverses.

For each such amplified matrix \(X\) and original summand \(U\), let \(b\ge1\) bound the product of the norms of the similarity and its inverse.
Then
\[
  \operatorname{Tr}\mathbf 1_{(e^T,\infty)}(|U|)
    \le \operatorname{Tr}\mathbf 1_{(e^T/b,\infty)}(|X|)
    \le \operatorname{Tr}\mathbf 1_{(0,b e^{-T}]}(|B_X|)
\]
for a fixed integral matrix \(B_X\) over \(J\).
For the first inequality transfer the singular subspace of \(U\) in \((e^T,M]\) by the similarity.
It retains its dimension and every nonzero vector there is expanded by \(X\) by a factor strictly greater than \(e^T/b\).
Intersect with the opposite spectral subspace and let \(M\) tend to infinity.
The second inequality is [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
Take the largest of the finitely many \(b\)'s.
Use block sums over occurrences and both signs, padding with zeros to make a square matrix.
By (5) with \(T\) replaced by \(T+\log b\) this gives (3).
Restriction to the finitely generated support subgroup preserves the law and integration of the tail proves divergence.

## Current assessment

[Selected decision](#decision-reviewed-balanced-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:53 |
| status | open |
| reason | The argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite scalar sets, uniform path restrictions for direct products and an integral tail from a complex solution. |
| argument | [Argument](#argument) | Truncated relations, constancy on components, coefficient descent and singular tails. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations and their images. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of rank sublevels and generic fullness. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Field of definition and rank-preserving automorphisms. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#decision-boundary-field) | Translation of a transcendence basis element under complex field automorphisms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free consequence of failure of integer complex ranks. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the specified polynomial constraints. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertibles in finite tracial algebras. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity of matrices and inverses in the regular closure. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Simultaneous scalar extension and the spectral estimate for large singular values. |
| support | [C1052](Yin_C_A1052_v1.md#decision-reviewed-divisor) | Order at a finite place for a polynomial matrix. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Integral product motivating the path test. |

### Decision reviewed-balanced-products

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:58 |
| status | proved |
| reason | The two projected defects in (4) remove presentation dependence. This forces constancy on each admissible component. The finite specialization retains the multiplier, and clipping followed by the regular graph estimate gives (3). R2187 checks these steps at positive external size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite scalar sets, uniform path restrictions for direct products and an integral tail from a complex solution. |
| argument | [Argument](#argument) | Truncated relations, constancy on components, coefficient descent and singular tails. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions of projected equations and their images. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of rank sublevels and generic fullness. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Field of definition and rank-preserving automorphisms. |
| dependency | [C7 v10](Yin_C_A0007_v10.md#decision-boundary-field) | Translation of a transcendence basis element under complex field automorphisms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free consequence of failure of integer complex ranks. |
| dependency | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the specified polynomial constraints. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on bounded invertibles in finite tracial algebras. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity of matrices and inverses in the regular closure. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Simultaneous scalar extension and the spectral estimate for large singular values. |
| support | [C1052](Yin_C_A1052_v1.md#decision-reviewed-divisor) | Order at a finite place for a polynomial matrix. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Integral product motivating the path test. |
| review | [R2187](../audits/reviews/Yin_R_A2187_v1.md#finding) | Independent verification of the full statement and argument, including scalar descent, ordinary products and the conditional integral tail. |
