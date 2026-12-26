---
author: Yin
---

# Common derivative estimates for transposed pairs

<a id="statement"></a>
## Detecting a joint determinant from the allowed insertions

We give a criterion for the [Moore–Penrose comparison](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with [constraints relating transposed perturbations](Yin_C_F0651_v1.md#statement).
It includes a symmetric or alternating simple type with arbitrary multiplicity.
The tested matrix itself need not obey a transpose identity.
One can also pair two types present with different multiplicities.

Take the [finite-dimensional setting for the common derivatives](Yin_C_F0650_v1.md#derivatives) with the same operator \(X\) on
\[
                        \bigoplus_a\mathbb C^{m_a}\otimes\mathscr F_a .
\]
Use the transpose in the given coordinates and the unnormalized partial trace \(T_a(X)=\sum_\delta X_{a\delta,a\delta}\).
Use subspaces \(U_a\subseteq\mathscr F_a\) invariant under conjugation.
The physical spaces and retained subspaces agree in a transposed pair.
For \(V=\bigoplus_a I_{m_a}\otimes F_a\) allow the following elementary insertions \(V(u,w)\), zero elsewhere, with \(u,w\) in the corresponding whole unit ball.
\[
 \begin{array}{c|l}
   \text{type or pair} & \text{nonzero slots allowed}\\ \hline
   a\ \text{unconstrained} & F_a=u w^{\mathsf T}\\
   a\ \text{of sign }\tau=\pm1 & F_a=u w^{\mathsf T}+\tau w u^{\mathsf T}\\
   a,c\ \text{paired} & F_a=u w^{\mathsf T},\quad F_c=w u^{\mathsf T}
 \end{array}                                                        \tag{1}
\]
As before, an allowed list has both endpoints in the retained spaces except for at most one unrestricted endpoint in the whole list.

Use variables \(\xi\) consisting of fixed lists of unit-ball columns in the physical spaces.
Allow any complex polynomial in the entries
\[
                       x_i^{\mathsf T} X_{a\delta,c\gamma}x_l          \tag{2}
\]
using compatible dimensions.
The same variable may be used on both sides, including the two positions of one evaluation, and can be used in both members of a pair.
Let \(p_X(\xi)\) denote the resulting function and \(\|p\|_X\) the supremum of its absolute value on the indicated balls.
The maximum always respects the specified identifications, even when they lower the norm.
Use the insertion derivatives from equation (3) of the common derivative result, so \(\partial_V X=XVX\).

For each fixed rank \(b\ge1\) there is a fixed finite list of such forms \(p\) for which the relative estimates
\[
             \max_\xi|\partial_{V(u,w)} p_X(\xi)|
                               \le H\|p\|_X,\qquad H\ge1              \tag{3}
\]
for every allowed single insertion imply
\[
          \max_F|\det(I+\mathcal D(F) X)|\le C H^C.                   \tag{4}
\]
Use here the following nonvanishing hypothesis.
Each of the [testing determinants below](#determinants) has positive norm at \(X\).
The maximum in (4) uses all contractions \(F_a=\pi_{U_a} F_a\pi_{U_a}\) of ranks at most \(b\) under the indicated constraints \(F_a^{\mathsf T}=\tau F_a\) on a signed singleton and \(F_c=F_a^{\mathsf T}\) on a pair.
The list, the constants and all polynomial degrees in (3) can be chosen using only \(b\), the types, their multiplicities and the pattern of constraints.

<a id="argument"></a>
## Higher derivatives with repeated physical variables

The [induction by minors in a single insertion](Yin_C_F0650_v1.md#rank) gives for each fixed form \(p\) of (2) and fixed order \(j\)
\[
     \max_\xi |\partial_{V_1}\cdots\partial_{V_j}p_X(\xi)|
                               \le C H^C\|p\|_X                       \tag{5}
\]
on all allowed lists, from a finite list in (3) determined by these data.
We verify the changes to that argument.
With \(\xi\) held fixed, the derivative in one pair \(u,w\) is bilinear in their column entries.
Each differentiated scalar evaluation is a sum, with signs, of at most \(2\sum_a m_a\) products of one linear form in \(u\) and one in \(w\).
Indeed the two terms in a signed singleton or a transposed pair interchange the roles of the two arguments.
All products are themselves polynomials of (2) with the same shared variables and two further variables \(u,w\).
Thus the rank is bounded by that constant times the number of scalar evaluations.
All minors on independent \(u_i,w_l\), with the original \(\xi\) shared throughout each matrix, are still of the required form with fixed coefficients.
Every maximum involved in the [simultaneous choice](Yin_C_F0650_v1.md#argument) uses precisely these free variables.

The [elimination at a possibly deficient rank](Yin_C_F0650_v1.md#pivots) uses these same maxima and the zero norm cases of (3).
The normalized pivot and the substituted last row and column estimates therefore hold unchanged.
The [cofactor expansion at a restricted endpoint](Yin_C_F0650_v1.md#restriction) uses either \(V(u,w_l)\) or \(V(u_l,w)\), allowed here as well with the other insertions in that term fully restricted.
There is again at most one unrestricted endpoint among the remaining derivatives.
Thus one of the two disjoint derivative subsets absorbs the pivot by that expansion, giving (5) with no assumption that the evaluated rows and columns are independent.

<a id="determinants"></a>
## A test with one argument on both sides

For each line of (1) write
\[
              V(u,w)=V_R(u,w)+V_L(u,w),
\]
where \(V_R\) uses only \(u w^{\mathsf T}\) on \(a\) with the corresponding multiplicity identity, and \(V_L\) uses the remaining term, possibly zero.
For an indicated column \(x\) on a type, write \(I_a(x)\) for the matrix of columns \(e_\delta\otimes x\) on all its copies, extended by zero to the full space.
The testing forms are determinants
\[
                         p_X=\det(L X R') .
\]
Use the following columns for \(L^{\mathsf T}, R'\), the brackets indicating horizontal concatenation.
\[
 \begin{array}{c|cc}
     &L^{\mathsf T}& R'\\ \hline
     a\ \text{unconstrained} & I_a(y)& I_a(u)\\
     a\ \text{of sign }\tau & [I_a(u),I_a(y)] & [I_a(u),I_a(y)]\\
     a,c\ \text{paired}& [I_a(y),I_c(u)] & [I_a(u),I_c(y)]
 \end{array}                                                        \tag{6}
\]
In each case \(u,y\) are independent physical variables in the sense that their values may be chosen separately.
The first variable \(u\) enters the direction and also the determinant.

For \(V=V(u,w)\) the range of \(V_R\) lies in the displayed columns of \(R'\) and \(V_L\) factors on the right through \(L\).
More explicitly write \(V_R=R' A,\ V_L=B' L\), taking \(A\) equal to \(I_a(w)^{\mathsf T}\) on the first group of rows and zero elsewhere.
For \(B'\) take \(\tau I_a(w)\) on the first group of columns in the signed case, \(I_c(w)\) on the second group in the paired case and zero elsewhere.
These identities hold even at dependent columns.
Then
\[
         L X V X R'=(L X R')(A X R')+(L X B')(L X R').
\]
Differentiating a determinant on each side by multiplication, including at a singular matrix, gives
\[
        \partial_{V(u,w)}p_X=p_X\,\operatorname{Tr}(V(u,w)X)
                       =p_X\,w^{\mathsf T}T(X)u,                     \tag{7}
\]
where \(T(X)\) in the three cases is, respectively,
\[
                 T_a(X),\qquad T_a(X)+\tau T_a(X)^{\mathsf T},
                           \qquad T_a(X)+T_c(X)^{\mathsf T}.
\]
In particular the argument of the reversed term is forced to be \(u\) on the row side of the test as well.
Using only separate variables there would lose this identity.

<a id="powers"></a>
## Power traces

Take \(D=\mathcal D(F)\) as in (4), and put \(N=b\sum_a m_a\).
Every such \(D\) is a sum of boundedly many fully restricted insertions (1) with coefficients of modulus at most one.
For an unconstrained singleton or a pair take the singular decomposition on the first member, transposing also on the second member of a pair.
For a signed singleton take the same decomposition and average with its signed transpose.
Conjugation invariance of \(U_a\) ensures the required restrictions in column notation.

Use (5) for each determinant in (6) through order \(N\).
As in [the partial trace calculation](Yin_C_F0650_v1.md#trace), replace \(X\) by \(X(I-t D X)^{-1}\) in (7) and take derivatives in \(t\) of orders \(0\le k<N\) at zero.
Choose \(w\) restricted and \(u\) arbitrary.
The insertion in (7) then has only one potentially unrestricted endpoint.
Expansion in the elementary insertions for \(D\) gives the bound \(C H^C\|p\|_X\) on the differentiated left hand side by (5).
Induction in \(k\) now gives
\[
             \max_{u,w}|w^{\mathsf T}\partial_D^k T(X) u|
                                          \le C H^C .                 \tag{8}
\]
Indeed the terms with fewer derivatives on \(T\) obey the previous bound by (5) and the earlier instances of (8).
For the remaining product use the simultaneous polynomial choice in \(u,y\) at each fixed \(w\) and divide by the positive determinant norm.

Expand just the first \(D\) in
\[
        \operatorname{Tr}((DX)^l)=
              \frac{1}{(l-1)!}\operatorname{Tr}(D\,\partial_D^{l-1} X),
                        \qquad 1\le l\le N .
\]
Each elementary insertion contributes (8) with both endpoints restricted by the last equality of (7) for the corresponding trace.
This bounds all these traces by \(C H^C\).
The coefficient recurrence of the partial trace calculation and the rank bound \(N\) yield (4).

<a id="nonzero"></a>
## Nonvanishing in the array problem

In [the setting of the constrained comparison](Yin_C_F0651_v1.md#statement) suppose the remaining single-copy spaces have dimensions comparable to \(n\), with exclusions of dimension \(o(n)\).
Suppose \(X\) is an initial matrix on those types and their copies, on physical spaces of dimension \(p_a(n-o(n))\).
Assume its restriction by common isometries on both sides to smaller physical spaces of codimension \(o(n)\) is the compressed completed inverse \(Z\) of that comparison.
Use real isometries repeated on both sides and on both members of each pair.
In particular \(X\) may itself be \(Z\).

At the retained regular levels the determinants (6) have positive norm for all sufficiently large sizes.
It suffices to prove this on the smaller spaces by using the real isometries to lift the arguments.
There exists there an upper triangular block matrix \(Z_0\) in the original flag order of the nonconstant copies such that
\[
             \operatorname{rank}(Z-Z_0)=o(n),\qquad
             (Z_0)_{a\delta,a\delta}=B_a                             \tag{9}
\]
for invertible \(B_a\) repeated on each type, respecting all the same transpose constraints.

To verify (9), in the full changed matrix \(A_0=U_M N_z V_M\) split off the excluded axes in every copy, also on the constant factors.
With all these axes removed the matrix is block upper triangular with the indicated diagonal squares of the uncompleted pencil, by [the completion on the remaining axes](Yin_C_F0628_v1.md#polynomial).
Each such square has nullity \(o(n)\).
For the nonconstant types use [the ordinary products](Yin_C_F0627_v1.md#ordinary), and for the constant types use [the rank argument at the initial inverse](Yin_C_F0647_v1.md#probes), since further removals cost only \(o(n)\) ranks.
Isolate the excluded axes with an identity block and replace the diagonal squares by invertible matrices of the same sizes at a total cost of \(o(n)\) in rank difference.
Make the replacements identically in all copies, preserving the prescribed relations by filling the zero singular entries in [compatible coordinates](Yin_C_F0651_v1.md#coordinates).
In particular the alternating orders are even.
The resulting matrix is invertible, and the difference of its inverse from the original inverse has the same rank as the change of matrix by the inverse difference formula.
Compressing both inverses to the retained nonconstant coordinates gives (9), with \(B_a\) the inverses of the replacement squares.

In the one or two relevant types choose a common physical subspace of codimension \(o(n)\) on which all the copy columns of \(Z-Z_0\) vanish.
Indeed intersect the kernels of the restrictions to one input copy at a time, identifying the physical spaces of a pair.
This costs at most the fixed number of copies times \(\operatorname{rank}(Z-Z_0)\).
On this subspace \(B_a\) still gives a bilinear form of rank at least its full order minus twice that codimension.
In (6) we can therefore take \(u,y\) in the subspace and use \(Z_0\) throughout.
Reorder the rows and columns by the same permutation into flag order.

For an unconstrained type take \(y^{\mathsf T}B_a u\ne0\).
For a pair the same choice works since \(u^{\mathsf T}B_c y=y^{\mathsf T}B_a u\).
For a signed singleton take a two-dimensional restriction of the form with nonzero determinant.
In the alternating case take any nonzero pairing.
In the symmetric case choose a vector of nonzero self-pairing by polarization, then one of nonzero self-pairing in its orthogonal complement for that form, using rank at least two.
Rescale the two vectors into the unit balls.
In each case the determinant is the product of nonzero diagonal determinants, which proves the assertion.

Hence if (3) holds with \(\log H=o(n)\) outside sets of area tending to zero almost surely on bounded disks simultaneously on regular sheets, with the retained spaces of the constrained comparison, (4) gives the weak Brown limit.
The required matrix \(X\) and the variables in (3) are on the initial spaces.
The determinant in (4) equals the one on the final compression, since all the perturbations vanish on its orthogonal complement on both sides.
For this application take \(b\) from that comparison and the level-independent subspaces there.
A real common isometry onto a further allowed retained space preserves both the endpoint restriction and the transpose relations.
This is a sufficient criterion conditional on (3).

## Current assessment

[Selected decision](#decision-pairing-reviewed)

## Assessment history

### Decision pairing-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:32 |
| status | open |
| reason | Shared physical columns in the testing determinants propose a way to control the linked trace powers and to deduce convergence conditional on the corresponding relative derivatives. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion with paired insertions](#statement) | Fixed common determinant bound from the first derivatives of a finite list with repeated variables and nonvanishing of (6). |
| argument | [Allowed derivatives](#argument) | Whole proof for all listed orientations with arbitrary fixed multiplicities. |
| support | [Two-sided determinant](#determinants) | The two factorizations with a common variable and their partial trace identity. |
| support | [Power traces](#powers) | Boundedly many insertions suffice at fixed rank. |
| support | [Nonvanishing](#nonzero) | Rank replacement and the conditional application to array convergence. |
| support | [Moore–Penrose comparison](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation with the stated Moore–Penrose convention. |
| dependency | [the setting of the constrained comparison](Yin_C_F0651_v1.md#statement) | Constraints on the diagonal squares, common rank and weak convergence criterion. |
| dependency | [finite-dimensional setting for the common derivatives](Yin_C_F0650_v1.md#derivatives) | Initial space, insertion derivatives and exceptional endpoints. |
| dependency | [induction by minors in a single insertion](Yin_C_F0650_v1.md#rank) | The induction for fixed-rank families of bilinear forms in one insertion. |
| dependency | [simultaneous choice](Yin_C_F0650_v1.md#argument) | Common choice of all pivotal minor values and the target value. |
| dependency | [elimination at a possibly deficient rank](Yin_C_F0650_v1.md#pivots) | Vanishing of the next larger minor in the quotient ring. |
| dependency | [cofactor expansion at a restricted endpoint](Yin_C_F0650_v1.md#restriction) | Absorbing the pivot using either endpoint. |
| dependency | [the partial trace calculation](Yin_C_F0650_v1.md#trace) | Trace powers and determinant coefficient recurrence. |
| dependency | [the completion on the remaining axes](Yin_C_F0628_v1.md#polynomial) | Triangularity away from the kernel exclusions. |
| dependency | [the ordinary products](Yin_C_F0627_v1.md#ordinary) | Nonzero high singular values on the retained sets. |
| dependency | [the rank argument at the initial inverse](Yin_C_F0647_v1.md#probes) | Small nullity of the remaining constant squares. |
| dependency | [compatible coordinates](Yin_C_F0651_v1.md#coordinates) | Singular forms and filling the zero singular coordinates with the constraints. |

### Decision pairing-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:38 |
| status | proved |
| reason | The shared variable permits the two multiplicative determinant variations. The independent review verifies the induction with these identifications and nonvanishing after a rank correction of the full triangular matrix. The application still assumes the relative derivatives on the actual arrays. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion with paired insertions](#statement) | Fixed common determinant bound from the first derivatives of a finite list with repeated variables and nonvanishing of (6). |
| argument | [Allowed derivatives](#argument) | Whole proof for all listed orientations with arbitrary fixed multiplicities. |
| support | [Two-sided determinant](#determinants) | The two factorizations with a common variable and their partial trace identity. |
| support | [Power traces](#powers) | Boundedly many insertions suffice at fixed rank. |
| support | [Nonvanishing](#nonzero) | Rank replacement and the conditional application to array convergence. |
| support | [Moore–Penrose comparison](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation with the stated Moore–Penrose convention. |
| dependency | [the setting of the constrained comparison](Yin_C_F0651_v1.md#statement) | Constraints on the diagonal squares, common rank and weak convergence criterion. |
| dependency | [finite-dimensional setting for the common derivatives](Yin_C_F0650_v1.md#derivatives) | Initial space, insertion derivatives and exceptional endpoints. |
| dependency | [induction by minors in a single insertion](Yin_C_F0650_v1.md#rank) | The induction for fixed-rank families of bilinear forms in one insertion. |
| dependency | [simultaneous choice](Yin_C_F0650_v1.md#argument) | Common choice of all pivotal minor values and the target value. |
| dependency | [elimination at a possibly deficient rank](Yin_C_F0650_v1.md#pivots) | Vanishing of the next larger minor in the quotient ring. |
| dependency | [cofactor expansion at a restricted endpoint](Yin_C_F0650_v1.md#restriction) | Absorbing the pivot using either endpoint. |
| dependency | [the partial trace calculation](Yin_C_F0650_v1.md#trace) | Trace powers and determinant coefficient recurrence. |
| dependency | [the completion on the remaining axes](Yin_C_F0628_v1.md#polynomial) | Triangularity away from the kernel exclusions. |
| dependency | [the ordinary products](Yin_C_F0627_v1.md#ordinary) | Nonzero high singular values on the retained sets. |
| dependency | [the rank argument at the initial inverse](Yin_C_F0647_v1.md#probes) | Small nullity of the remaining constant squares. |
| dependency | [compatible coordinates](Yin_C_F0651_v1.md#coordinates) | Singular forms and filling the zero singular coordinates with the constraints. |
| review | [Independent review](../audits/reviews/Yin_R_F0658_v1.md#finding) | Independent review of the linked determinant tests with repeated variables and the conditional convergence criterion. |
