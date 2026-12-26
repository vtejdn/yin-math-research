---
author: Yin
---

# An isolated first direction for a noise coefficient of rank two

This is continuing work for Yin on the [unmodified array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), prepared by a research delegate on 2026-12-26.
The [two-star estimate](../claims/Yin_C_F0542_v1.md#statement) leaves one projected inverse logarithm in a strict block of least noise rank two.
The [earlier elimination test](../ledger/Yin_L_F0080_v16.md#elimination) keeps several uncertain inverse entries as variables.
Here the two principal deletion sizes lead to different tests.

* When deleting both channels leaves a very small determinant, a third coordinate keeps all the inverses in the calculation on the scale of the deletion of just one channel.
  The fourth differences on disjoint supports give two tests in a commutative algebra with square-zero variables.
  A candidate consequence of simultaneous small deletions at many sites is an equivalence or transpose equivalence of response forms on a subspace of bounded codimension.
* When the two-channel deletion can be used directly, mixed differences give low-rank representations of specific pairings of its Schur matrix.
  With three nondegenerate directions and a joint surjectivity test they give an observation at half the original logarithmic height.
  The unforced column is the coefficient of a pure cube in the product of a linear response and a quadratic matrix.

The [joint observation theorem](../claims/Yin_C_F0561_v1.md#statement) and [full exterior product estimate](../claims/Yin_C_F0563_v2.md#statement) now supply new inputs in the absence of all compatible signed transposes.
In that case (17) below can use bounded responses at almost all available centers at a specified point, with the subexponential costs there.
The earlier small deletion investigation remains relevant when the two orientations fail the separation test.
The calculations in this draft are unreviewed conditional arguments.
The tests for the two branches, their quantitative precision and the unresolved passage to the [planar comparison](../claims/Yin_C_F0542_v1.md#area) are detailed below.
In particular, bounds on inverse norms in a selected configuration are hypotheses of the relevant calculations.
No change to the entry laws or cross-size coupling is proposed.

<a id="setup"></a>
## The central cube and two precisions

Use the [ordinary Schur complement](../claims/Yin_C_F0540_v1.md#ordinary) on one regular sheet, with the selected rank-two coefficient normalized to \(\operatorname{diag}(I_2,0)\).
Keep the same omitted-site correction across the changes.
At a fixed site \(j\) use the first two channels as the central coordinates.
Write a [successful cube](../claims/Yin_C_F0442_v1.md#statement) of changes as
\[
 L(x)=
 \begin{pmatrix}
 A_* & b(x)\\
 c(x)&D
 \end{pmatrix},\qquad
 b(x)=x_0 b^0+\sum_{p=1}^m x_p b^p,\qquad
 c(x)=x_0 c^0+\sum_{p=1}^m x_p c^p .
 \tag{1}
\]
The corners have \(x_0=1\) and \(x_p\in\{0,1\}\) for \(p>0\).
The base is \(e_0\).
Quadratic formulas away from the corners use \(x_0^2 A_*\) for the constant central term.
The positive increments have disjoint support over the axes, with each support nonempty and of bounded size.
Each increment block on the first two channels at a used leaf is a scalar times \(I_2\), with polynomial size and polynomial reciprocal bounds.
The row and column weights at a leaf are conjugates.
All the involved sites are available for the [ordinary force test](../claims/Yin_C_F0523_v1.md#statement).
Use \(\iota_i,\pi_i\) to insert and extract the first two coordinates at another site.

All dimensions other than the original matrix size and the numbers of available sites are fixed before taking \(n\) large.
In particular \(m\) may be very large but stays fixed.
An upper cost of \(e^{o(n)}\) permits polynomial factors and the \(e^{O((\log n)^3)}\) losses of the [polynomial site test](../claims/Yin_C_F0539_v1.md#statement).
A lower bound of \(e^{-o(n)}\) means that the reciprocal has the upper cost.
Use these bounds on the actual arrays and the site tests in both orientations, including the version with boundedly many source sites.
The tests in this draft apply at a prescribed evaluation unless a disk estimate is explicitly mentioned.

For qualitative exclusions it is useful to work over a field.
Fix a nonprincipal ultrafilter on the size sequence being tested.
Take the ring of complex sequences with \(\log^+|a_n|/n\) tending to zero along it and quotient by those with \(|a_n|\le e^{-cn}\) on a set in the ultrafilter for some \(c>0\).
This is an ideal because the loss in multiplying by any ring element is subexponential.
A sequence outside the ideal has a reciprocal of subexponential size along the ultrafilter, using arbitrary values where the sequence vanishes.
The quotient \(K\) is therefore a field of characteristic zero.
All operations over \(K\) below involve only a fixed number of coordinates, including when a sequence of sites is chosen from the available sites.
In particular a nonzero minor over \(K\) gives the needed subexponential conditioning on such a sequence.
The field forgets the exponent of an exponentially small error.
The [quantitative argument](#quantitative) keeps the actual exponent and does not infer a rate from equality over \(K\).

Here is the site-test convention for arguments over this field.
For finitely many fixed polynomial tests on an entire forced frame, if the polynomial is nonzero over \(K\), lift its coefficients, normalize and use the simultaneous site estimate.
Use the [sparse force substitution](../claims/Yin_C_F0541_v2.md#use) when the columns before orthonormalization have minimum stretch \(e^{-o(n)}\).
At most the stipulated exceptional fraction is lost per test.
For any sequence of sites among those retained, all these values are nonzero over \(K\).
The tests can depend on the full array, but one polynomial must apply to the entire set of sites on which it is used.
When a conclusion is needed on a positive fraction of sites, take the total of the finitely many exceptional fractions smaller than half the starting fraction.
We keep the site tests as hypotheses of the calculations.
They must be imposed at the appropriate widths, degrees and source counts before the selection of successful configurations in a probabilistic application.

<a id="border"></a>
## A third coordinate when the two-channel deletion is small

Use the central deletion of just channel one at the base, writing \(b_2^0,c_2^0\) for the second row and column and \(a_{22}=(A_*)_{22}\).
Suppose
\[
 E=\begin{pmatrix}a_{22}&b_2^0\\c_2^0&D\end{pmatrix}
 \quad\text{is invertible},\qquad
 E^{-1}=\begin{pmatrix}d&l\\ r&H\end{pmatrix},
 \qquad \|E^{-1}\|\le e^{o(n)}.                                      \tag{2}
\]
Here \(H\) denotes the lower block of this inverse, with no reference to the omitted-site block.
In particular \(d=\det D/\det E\).
For instance, the single-coordinate pivot argument of [the isolated first loss](../claims/Yin_C_F0525_v1.md#scale) gives (2) when the first directions in both orientations are visible in channel one at \(j\), the first singular direction is exponentially isolated, and \(s_2(L(e_0))^{-1}\le e^{o(n)}\).
Indeed the pivot cofactor then has size at least \(e^{-o(n)}\) times the leading adjugate norm, and each cofactor of \(E\) is bounded by the second exterior inverse norm times \(|\det L(e_0)|\).
Their ratio costs at most \(e^{o(n)}/s_2\).

The small-deletion hypothesis in this part is that \(d=0\) over \(K\) and for a fixed positive fraction of sites \(i\ne j\)
\[
      \det L(x)_{\widehat i,\widehat i}/\det E=0
                       \quad\text{over }K\text{ at every corner}.       \tag{3}
\]
The hat here removes both selected channels at \(i\).
For example, if the exceptional fraction at each corner is less than \(2^{-m-2}\), the intersection loses less than a quarter of all sites.
The pivot determinants \(\det E_x\) at other corners obey \(|\det E_x/\det E|\le e^{o(n)}\), since \(E_x-E\) has rank at most two and polynomial norm.
Thus a small ratio relative to \(\det E_x\) implies the same upper estimate in (3).
Passing from the exterior heights of those corners to their own pivots also needs the corresponding visibility and isolation at \(j\).

Adjoin two scalar coordinates to form
\[
 \begin{pmatrix}
  A_* & b(x)&0&0\\
  c(x)&D&c_2^0&0\\
  0&b_2^0&a_{22}&1\\
  0&0&1&0
 \end{pmatrix}.
\]
Its determinant is \(-\det L(x)\) by the last row and column.
Eliminating \(E\) first gives blocks \(x_0^2A_*-bHc,-br,-lc,-d\) with the indicated homogeneous convention.
To avoid large central entries, add \(x_0 A_*e_2\) times the third row to the first two rows and add the third column times \(x_0 e_2^{\mathsf T}A_*\) to the first two columns.
Define
\[
      B_*=[\,x_0 A_* e_2\ \ b(x)\,],\qquad
      C_*=\binom{x_0 e_2^{\mathsf T} A_*}{c(x)},\qquad
      e=\binom10
\]
with \(e\) the first coordinate in the space of \(E\).
The transformed matrix is
\[
 S(x)=\begin{pmatrix}A(x)&b_*(x)\\c_*(x)&-d\end{pmatrix},\quad
 A=x_0^2 A_*-B_* E^{-1} C_*,\quad b_*=-B_* E^{-1}e,\quad
 c_*=-e^{\mathsf T}E^{-1}C_* .                                       \tag{4}
\]
Adjoin also the two coordinate columns and rows at \(i\), with a zero corner of order two.
Expansion in these columns and rows gives the deleted determinant up to sign.
Eliminate \(E\) and use the same row and column additions, extending \(\iota_i,\pi_i\) by zero at \(e\) when acting on this larger space.
The ratio in (3) is then, up to that sign,
\[
 \det\begin{pmatrix}
 A(x)& b_*(x)&Y_i(x)\\
 c_*(x)&-d&t_i\\
 F_i(x)&q_i&R_i
 \end{pmatrix},
 \qquad
 \begin{array}{ll}
 F_i=-\pi_i E^{-1} C_*,&Y_i=-B_*E^{-1}\iota_i,\\
 q_i=-\pi_i r,&t_i=-l\iota_i,\qquad R_i=-\pi_i H\iota_i .
 \end{array}                                                          \tag{5}
\]
Each central row and column contributes at most one degree in the positive axes.
At a visible isolated pivot as above, all coefficients in (4) and (5) are subexponentially bounded even when \(b^0,c^0\) are large.
Indeed the second row of \(B_*(e_0)\) and second column of \(C_*(e_0)\) are the first row and first column of \(E\).
The first row of \(B_*(e_0)E^{-1}\) and first column of \(E^{-1}C_*(e_0)\) use ratios of first-order cofactors to \(\det E\) by Cramer's rule.
Moreover \(A(e_0)=\operatorname{diag}(\det L(e_0)/\det E,0)\), and \(b_{*,2}(e_0)=c_{*,2}(e_0)=-1\).
Expanding the other terms needs only these bounded products, the positive increments and (2).
For the lower-degree uses of (4) and (5) assume these ratios are subexponentially bounded, as they are at the visible isolated pivot above.
The fourth differences alone need only (2) and the bounds on the positive increments.

For directions \(u_p\) of norm one supported on disjoint sets of positive axes, let \(c(u_p)=\sum_a (u_p)_a c^a\) and use the analogous row notation.
On deleting the first central coordinate the columns
\[
                  E^{-1}\binom10,\qquad E^{-1}\binom0{c(u_p)}
                                                                          \tag{6}
\]
have forces \(e_{j2}\) and the columns of \(c(u_p)\).
Pad the deleted coordinate by zero.
Under \(L(e_0)\) the residuals off that coordinate are precisely the specified forces.
They have disjoint supports and the joint minimum stretch is bounded below by an inverse polynomial, using the identity blocks of the increments.
The force bound gives the same type of lower bound for the full list of solution columns.
For the transpose use \(E^{-\mathsf T}\), the same central insertion and the columns of \(b(u_p)^{\mathsf T}\).
The site test therefore applies to \((q_i,F_i(u_p))_p\) and, separately, to \((t_i^{\mathsf T},Y_i(u_p)^{\mathsf T})_p\).
It gives \(q_i,t_i\ne0\) over \(K\) outside the allowed losses.
It also tests full frames of positive axes before choosing the directions.
No joint polynomial visibility for a right and a transpose frame has been used.

<a id="square"></a>
## Four distinct axes and a square-zero algebra

For each of \(N\) disjoint groups of at most five positive axes take a unit direction \(u_p\) in the common kernel of the four scalar forms \(b_*,c_*\), whenever this is possible.
Five axes always suffice.
We may also use directions with this property over \(K\), lifting them with bounded norms and subexponential inverse stretch.
Consider
\[
             \mathcal B_N=K[z_1,\ldots,z_N]/(z_1^2,\ldots,z_N^2).
\]
In this algebra evaluate the homogeneous positive-axis terms at \(x=\sum_p z_p u_p\), with \(x_0=0\).
The resulting \(A\) is a quadratic matrix and \(F_i,Y_i\) are linear matrices.
A fourth mixed difference on distinct original positive axes extracts the corresponding square-free coefficient of (5), since the degree is at most four.
For distinct groups, the corresponding coefficient in the new variables is a linear combination of just such coefficients because their supports are disjoint.
This justifies using the degree-four part in \(\mathcal B_N\).
It does not justify substituting arbitrary complex points into a cubical identity.

At a site with \(q_i,t_i\ne0\) change the last two rows and last two columns separately so that \(q_i=e_1\) and \(t_i=e_1^{\mathsf T}\).
The second new row can be \((-(q_i)_2,(q_i)_1)\) and the second new column \((-(t_i)_2,(t_i)_1)^{\mathsf T}\) in the original coordinates.
These changes have subexponential cost in both directions.
For this and subsequent calculations use \(F_i,Y_i,R_i\) also for the transformed blocks.
Write \(f_i\) for the second row of \(F_i\), \(g_i\) for the second column of \(Y_i\) and \(\rho_i=(R_i)_{22}\).
As \(b_*=c_*=d=0\) in this calculation, expanding the auxiliary row and column leaves a bordered two by two matrix.
Thus (3) implies
\[
                    f_i B g_i=\rho_i\det B,\qquad
                    B=\operatorname{adj}A
                    \quad\text{in }\mathcal B_N .                     \tag{7}
\]
Here \(\det B=\det A\).
Every nonzero homogeneous polynomial in the coefficients of \(f_i\) remains a nonzero homogeneous polynomial of twice the degree after substitution into the original right frame.
Indeed one may set \(q_i=e_1\) formally and prescribe the second rows arbitrarily.
The corresponding assertion holds for \(g_i\) using only the transpose frame.
The fixed basis directions from the groups have a bounded right inverse for this substitution because the groups are disjoint.
As a result, each of these two separate families passes any required finite list of nonvanishing tests with the stated exceptions.

<a id="multiplication"></a>
### A multiplication fact

For a homogeneous element of \(\mathcal B_N\) a matching means monomials with nonzero coefficients and pairwise disjoint sets of variables.
Given \(p\ge1,q\ge0\), there is a number \(M(p,q)\), independent of \(N\), such that multiplication by a homogeneous \(P\) of degree \(p\) having a matching of size \(M(p,q)\) is injective on homogeneous elements of degree \(q\).
The following proof works in any characteristic-zero field.

First consider the assertion that a matching of size \(N(p,k)\) suffices for \(P^k\ne0\).
This assertion at degree \(p\) for every \(k\ge1\) implies the multiplication fact at degree \(p\).
Indeed suppose \(P Q=0\) and choose a monomial of \(Q\) with nonzero coefficient on the set \(S\) of \(q\) variables.
Write \(P_T,Q_T\) for the coefficients of \(z_T=\prod_{a\in T}z_a\) as polynomials in the variables outside \(S\), for \(T\subseteq S\).
The coefficient equation gives
\[
      P_\varnothing Q_T
       =-\sum_{\varnothing\ne U\subseteq T}P_U Q_{T\setminus U}.
\]
Induction on \(|T|\) gives \(P_\varnothing^{|T|+1} Q_T=0\).
Since \(Q_S\) is a nonzero scalar, \(P_\varnothing^{q+1}=0\).
Removing \(S\) loses at most \(q\) members of a matching, so \(M(p,q)=q+N(p,q+1)\) suffices.

Prove the assertion on powers by induction on \(p\) and then on \(k\).
For degree zero the power of a nonzero scalar never vanishes, and one nonzero monomial suffices for \(k=1\).
Assume \(P^k=0\) with \(p\ge1\) and \(k\ge2\).
Use \(S\) equal to the support of a nonzero monomial of \(P\).
Process nonempty \(T\subseteq S\) by increasing size, each time setting some further variables outside \(S\) equal to zero.
Suppose the coefficients \(P_U\) with \(\varnothing\ne U\subsetneq T\) have already been made zero.
The coefficient of \(z_T\) in the power is then
\[
                   k P_T P_\varnothing^{k-1}=0 .
\]
Reserve enough matching terms that \(P_\varnothing^{k-1}\ne0\) at every stage by the induction on \(k\).
When \(|T|<p\), the multiplication fact at degree \(p-|T|\) implies that \(P_T\) has no matching of size \(M(p-|T|,(k-1)p)\).
Set to zero all the variables of a maximal matching of \(P_T\), which kills \(P_T\).
For \(T=S\), the coefficient \(P_S\) is a nonzero scalar, a contradiction.
It suffices to take
\[
 N(p,k)=p+N(p,k-1)
   +\sum_{s=1}^{p-1}\binom ps(p-s) M(p-s,(k-1)p).
\]
These bounds are only used as finite numbers.

<a id="matrix-test"></a>
### Eliminating a scalar and the opposite row

For (7), write \(B_{ab}\) for the coefficient matrix of \(z_a z_b\), \(a\ne b\).
The distinction between two matrix entries and two variable indices will be made explicit below.
Suppose first that \(\det B\) has a matching of size \(M(4,1)\) and two coefficient matrices of \(B\) are linearly independent.
Set aside six further variables, avoiding the chosen monomials and the two pairs.
Consider the linear map
\[
             (g,\rho)\longmapsto f B g-\rho\det B                    \tag{8}
\]
from a column of two linear forms and a scalar to homogeneous quartics.
There is a choice of \(f\) for which (8) is injective.
Take \(f\) supported on the six variables with coefficient rows
\[
                 e_1^{\mathsf T},e_1^{\mathsf T},e_1^{\mathsf T},
                 e_2^{\mathsf T},e_2^{\mathsf T},e_2^{\mathsf T}.
\]
Using only the outside variables first gives \(\rho=0\).
Coefficients with exactly one of the six variables give \(B_{\rm out}g_{\rm out}=0\) on the outside algebra.
Multiplication by the adjugate and the matching assertion for \(\det B_{\rm out}\) give \(g_{\rm out}=0\).
For a pair \(a,b\) of outside indices and distinct test indices \(p,q\) the remaining equation is
\[
                  f_p B_{ab} g_q+f_q B_{ab}g_p=0.                    \tag{9}
\]
The three repeated rows of each kind first give zero for the corresponding component of \(B_{ab}g_p\) by the three pairwise sums.
The cross pairs then give
\[
          B_{ab} g_p=\lambda_{ab}J f_p^{\mathsf T},\qquad
                 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
If one \(\lambda_{ab}\) is nonzero, the two types of \(g_p\) give a basis and every outside \(B_{ab}\) is a multiple of the same matrix.
If all \(\lambda_{ab}\) vanish, all \(g_p\) lie in the common kernel, which is zero because \(\det B_{\rm out}\ne0\).
The assumed independence rules out the first case, proving injectivity.

A full column minor of (8) is therefore a nonzero homogeneous polynomial in \(f\), since the last column uses only \(\det B\).
By the right site test it is nonzero for most of the sites under consideration.
The transpose site test separately gives \(g_i\ne0\) there, contradicting (7).
This argument only needs the existence of one such site after the tests.

Next suppose that \(\det B\) has no matching of the required size.
Remove the at most \(4M(4,1)\) variables used by a maximal matching for \(\det B\).
On the remaining algebra \(\det B=0\).
If one matrix entry \(B_{kj}(z)\) has at least \(M(3,3)\) disjoint nonzero monomials there, reserve one further distinct variable per pair, outside the chosen pairs.
The scalar identity
\[
       (f_i B)_j(B g_i)_k-B_{kj}(z)(f_i B g_i)
                      =\pm\det B\, (f_i)_{3-k}(g_i)_{3-j}
\]
follows by expanding the two terms.
By (7) the resulting product on the left before the subtraction is zero.
Yet on every chosen pair with its third variable, the coefficient in \((f_i B)_j\) is a nonzero linear form in \(f_i\), as seen from the coefficient of the third variable in its \(k\)-th component.
The same is true of \((B g_i)_k\) using \(g_i\) and its \(j\)-th component.
Use the finite list of these tests and the two separate site estimates.
At a common retained site the first cubic has a matching of size \(M(3,3)\) and the other cubic is nonzero.
This contradicts the multiplication fact.

Consequently, if \(B\) has a sufficiently large matching of nonzero coefficient matrices with enough spare variables, they must all be proportional to a common invertible matrix.
For this conclusion take more than \(4M(4,1)+4M(3,3)\) pairs and reserve at least \(M(3,3)+6\) extra variables.
One of the four entries then has enough pairs after the deletion in the preceding paragraph.
In the first case above the six test variables can always be taken outside the indicated finite supports, increasing the reserve if needed.
The common matrix is invertible because the surviving determinant has a nonzero coefficient.

Write \(B=QT\) in this last case, with \(T\) an invertible constant two by two matrix and \(Q\) a quadratic.
Increase the number of disjoint pairs also beyond \(M(2,2)+6\).
Cancelling \(Q\) in (7) gives
\[
                    f_i\,T g_i=\rho_i(\det T) Q.
\]
The map \((h,r')\mapsto f h-r' Q\) always kills \((Jf^{\mathsf T},0)\).
For the same six-row choice of \(f\), the outside part gives \(r'=0\), the single test variables force \(h_{\rm out}=0\), and the pair equations give just \(h=\lambda Jf^{\mathsf T}\).
Thus a minor detecting rank one below the full column count is a nonzero homogeneous polynomial in \(f\).
It follows from the site tests that, on the retained sites,
\[
                     \rho_i=0,\qquad T g_i=\lambda_i Jf_i^{\mathsf T}.
                                                                        \tag{10}
\]
Here the matrices and variables refer to the restricted disjoint groups.
The scalar \(\rho_i\) is defined by the site transformation in (5) and is independent of the groups.

<a id="boolean"></a>
## Passing from corners to a polynomial on a subspace

Call an expression a polynomial in \(L_*\) linear forms if its argument is \((x_0,\Lambda x_+)\) with \(x_+=(x_1,\ldots,x_m)\), where the rank of \(\Lambda\) is at most \(L_*\).
For fixed degree and fixed \(L_*\) the following observation is independent of the number of positive coordinates except in its constants.
If a homogeneous polynomial \(P\) of degree \(d_*\) in these forms is bounded in modulus by \(\epsilon\) at all corners, then after deleting at most
\[
                       L_* d_*(d_*+1)/2
\]
positive coordinates all its remaining coefficients have modulus at most \(C(m,d_*,L_*)\epsilon\).
The zero-error version holds over \(K\).

Indeed choose \(d_*\) disjoint groups of columns of \(\Lambda\) successively.
At each step take a basis of the remaining column space of maximum volume and remove it.
Every remaining column is a combination of that basis with coefficients of modulus at most one by Cramer's rule, also when the rank has dropped at a later step.
For the field version choose any basis.
The \(d_*\)-fold distinct differences bound the top-degree polar form on one column from each group.
Representing any list of remaining columns on these separate bases gives the same bound up to the fixed cost, including repeated columns.
If a basis is empty, the remaining top part already vanishes.
After restricting to the remaining coordinates remove the top part and divide by \(x_0\).
The corner bound has increased only by the cost of summing a fixed number of coefficients.
Induction on degree proves the assertion.
It permits arbitrary conditioning of the forms and keeps \(x_0\) throughout.

We also use a simple way to replace a mixed quadratic by one in a bounded number of linear forms.
If a symmetric table of mixed coefficients on \(c\ne d\) is the restriction of a matrix of rank at most \(L_*\), use half the corresponding quadratic form and absorb its diagonal into \(x_0 x_c\) coefficients.
This does not change any corner since \(x_c^2=x_0 x_c\) there.
For a bounded number of such tables the resulting polynomials depend only on a bounded number of common linear forms.
If each completion is a fixed sum of products of bounded single-index quantities, coefficients and defining linear forms can all be kept bounded at the corresponding fixed cost.

<a id="alignment"></a>
## Consequences of simultaneous small deletions

Return to (4) and (5) over \(K\), assuming all the coefficient bounds stated there.
Let \(\Lambda\) be the four positive-axis forms in \(b_*,c_*\), and let \(A(u,v)\) mean the mixed difference of \(A\) in the two positive directions \(u,v\).
Test pairs of directions of support at most five in \(\ker\Lambda\), with disjoint supports both within a pair and across pairs.
Take \(m\) sufficiently large for all the fixed reserves below.

If there is no sufficiently large matching of pairs with \(A(u,v)\ne0\), delete the supports of a maximal such matching.
On the remaining axes every admissible pair has zero mixed difference.
Otherwise fix a matching longer than the bounds in the [matrix test](#matrix-test), with the required spare directions chosen from other groups of five coordinates.
The matrix test applied to these groups shows that the nonzero mixed differences on the matching are all in a single line spanned by an invertible matrix \(T_0\), since the adjugate on two by two matrices is a linear involution.
Any further admissible pair disjoint from the fixed matching lies in that line as well, by appending it and choosing fresh spare groups.
The common line is determined by the original matching.
Remove its supports.
This step is an implication for any specified family of directions.
If the asserted line failed, one additional witness pair would suffice for the contradiction.
In particular it does not require simultaneous nonvanishing at a fixed site for an infinite family of polynomials.
In the line case (10) holds on the retained sites for the original matching.

Choose two disjoint bases \(I,J'\) for the columns of \(\Lambda\) in succession, the second in the coordinates left by the first.
For remaining distinct \(c,d\), subtract their representations on \(I\) and \(J'\), respectively, from \(e_c,e_d\).
The two resulting directions have disjoint support and lie in \(\ker\Lambda\).
Thus the mixed table modulo the common line, or the whole table in the zero case, satisfies
\[
 A_{cd}\equiv
 \sum_{a\in I}\alpha_{ca}A_{ad}
 +\sum_{b\in J'}\beta_{db}A_{cb}
 -\sum_{a\in I,b\in J'}\alpha_{ca}\beta_{db} A_{ab}.                  \tag{11}
\]
Every entry on the right has bounded matrix rank as a table in \(c,d\).
Symmetrize and use the corner replacement just described.
On the surviving cube we have
\[
                         A=A_0(x)+T_0 Q_0(x),                         \tag{12}
\]
where \(A_0\) depends on a bounded number of linear forms.
The second term is absent in the zero case.
Here \(A_0\) denotes a quadratic in this calculation alone.
The quadratic \(Q_0\) can be taken multilinear on the positive coordinates, by assigning its diagonal to the linear part with \(x_0\).

In the normalized coordinates of (5), eliminate the middle auxiliary coordinate and the first channel at \(i\) using
\(\begin{pmatrix}0&1\\1&(R_i)_{11}\end{pmatrix}\).
With subscripts on \(F,Y\) denoting rows and columns, and suppressing \(i\), put
\[
 \begin{split}
 C&=A-b_* F_1-Y_1 c_*+b_* R_{11}c_*,\\
 f'&=F_2-R_{21}c_*,\qquad g'=Y_2-b_* R_{12}.
 \end{split}
\]
The remaining equation is
\[
                       R_{22}\det C-f'\operatorname{adj}C\,g'=0       \tag{13}
\]
on the cube.
In the line case \(R_{22}=0\) by (10).
Consequently (13) has the form \(Q_0 L_i+P_i=0\) there, where \(L_i\) is quadratic and \(P_i\) quartic in boundedly many forms, including the entries of \(F,Y\).
In the zero case use (13) directly with \(A=A_0\).

If some \(L_i\) is nonzero on the cube, fix that single site.
Then \(Q_0\) itself has a representation on a further cube by boundedly many linear forms.
To see this take a nonzero mixed coefficient of \(L_i\) on axes \(a,b\), using its multilinear representative.
For \(c\ne d\) outside these axes the fourth difference expresses this coefficient times \((Q_0)_{cd}\) as a sum of the other five pairings and a fourth difference of \(P_i\).
The pairing with \((Q_0)_{ab}\) has low rank in \(c,d\), the four cross pairings are separable in \(c,d\), and the last difference has low rank because \(P_i\) uses only boundedly many linear forms.
If \(L_i\) has no mixed coefficient use its nonzero linear coefficient on \(a\) and the third difference on \(a,c,d\).
If \(L_i\) is constant use second differences.
In these last two cases differences of \(P_i\) on distinct axes may include repeated powers from an ordinary expansion.
They still have bounded rank as each monomial in its fixed linear forms expands into a bounded number of separable terms at the prescribed axes.
Only a nonzero field coefficient is divided out.
This gives a common completion for all sites.
If every retained \(L_i\) instead vanishes on the cube, \(P_i\) already vanishes there and the \(Q_0\) term can be dropped from (13) at every such site.

Apply [corner extrapolation](#boolean) to the resulting low-rank quartic at each retained site.
There are only finitely many possible deletion lists.
For a common list on a positive fraction of sites, take the surviving positive coordinate space and impose that all the common linear forms defining the completed \(A\), \(b_*,c_*\) vanish on the directions.
In the case where \(Q_0 L_i\) vanishes separately use just \(A_0,b_*,c_*\).
The resulting space \(K_0\) has bounded codimension in the original positive axes, with a bound independent of \(m\).
The forms defining it may depend on the configuration.
The number of possible lists for the pigeonhole step can depend on \(m\).
At this point use the site tests for each applicable list with accordingly small exceptional fractions.
They are simultaneous over the choices of the common linear forms.

Consider \(x=e_0+u\) for \(u\in K_0\).
Here \(b_*,c_*\) are nonzero constants by their second entries at the base after the two additions in (4).

The cubic part of (13) in \(u\) is, with \(F,Y\) now their restrictions to \(K_0\),
\[
           \det F(u)\,\det[b_*,Y_2(u)]
              +\det\binom{c_*}{F_2(u)}\,\det Y(u)=0 .                \tag{14}
\]
Indeed \(C\) is constant plus a linear form along this space, so \(R_{22}\det C\) contributes no cubic.
Expansion of \(F_2\operatorname{adj}(b_* F_1+Y_1 c_*)Y_2\) gives the displayed expression.
The separate site tests on four independent directions of \(K_0\) ensure that \(F,Y\) are surjective on this space at a common positive fraction of sites.
Use a determinant of four vectorized matrices for each test, with the original untransformed blocks, since the two changes at \(i\) are invertible.
In particular both linear factors of (14) are nonzero.
The determinant of a surjective linear form into \(M_2(K)\) is irreducible in the polynomial ring.
After a linear change this is \(x_1x_4-x_2x_3\), primitive and linear in \(x_4\).
Thus (14) implies \(\det Y=\lambda\det F\) with \(\lambda\ne0\).

The radicals of these two quadratic forms coincide and are the kernels of the respective linear maps, since the determinant pairing on \(M_2\) is nondegenerate.
Consequently \(Y\) is an invertible linear transform of \(F\) preserving the rank-one cone.
Any plane of singular matrices consists of matrices with a common image or a common kernel, by adding two rank-one generators.
Two distinct planes of the same kind intersect trivially and two of opposite kinds intersect in a line.
The transform therefore either preserves the two kinds or interchanges them.
After a possible transpose, images of the four matrix units are \(c_{ab}u_a v_b^{\mathsf T}\), where both pairs are bases and all \(c_{ab}\ne0\).
The image of the all-ones matrix forces \(\det(c_{ab})=0\), so the four scalars can be absorbed in those bases.
Undoing the site transformations gives one of
\[
                 Y_i=B_i F_i C_i,\qquad
                 Y_i=B_i F_i^{\mathsf T} C_i
                              \quad\text{on }K_0                      \tag{15}
\]
over \(K\), for invertible factors.
The argument supplies a positive fraction with one common choice of kind by pigeonholing.
Equivalently, if the conclusion failed on a proposed set of sites, choose a sequence there and run the field argument on that sequence.
The identity with a transpose survives this calculation.

<a id="factor"></a>
### A common factor in the transpose alternative

The cubic coefficient can also be taken along \(K_0\) starting at any point \(x\) on the surviving coordinate space, before imposing the common linear constraints defining \(K_0\).
Indeed corner extrapolation gave the identity on the whole coordinate space and the common features are constant along \(x+K_0\).
When the term \(Q_0 L_i\) was dropped, use the extrapolated identity for \(P_i\) throughout.
In particular (14) holds with \(b=b_*(x)\) and \(c=c_*(x)\) for every such \(x\).

Write the two changes at \(i\) as \(P_i q_i=e_1\) and \(t_i Q_i=e_1^{\mathsf T}\), so here \(P_i,Q_i\) denote constant invertible matrices.
Let \(Z=P_i F_i(u)\) range over \(M_2(K)\) on \(K_0\).
In the transpose alternative of (15) the transformed \(Y_i(u)Q_i\) is \(B_i Z^{\mathsf T} C'\), with \(C'=P_i^{-\mathsf T} C_i Q_i\).
Cancel \(\det Z\det B_i\) in the polynomial identity (14) to get
\[
        \det[B_i^{-1}b,Z^{\mathsf T} C'e_2]
           +\det C'\,\det[c^{\mathsf T},Z^{\mathsf T}e_2]=0 .
\]
At the base \(b\ne0\), so the coefficient of the first row of \(Z\) forces \(C'e_2=\gamma e_2\), with \(\gamma\ne0\).
The remaining coefficients give \(B_i^{-1} b=-\lambda_i c^{\mathsf T}\) for all \(x\), where \(\lambda_i=\det C'/\gamma=C'_{11}\).
The first row of \(C'\) is \(\lambda_i e_1^{\mathsf T}\), so \(q_i^{\mathsf T} C_i=\lambda_i t_i\).
Replacing \(B_i,C_i\) by \(\lambda_i B_i,\lambda_i^{-1} C_i\) preserves the response identity and gives
\[
           q_i^{\mathsf T}C_i=t_i,\qquad
           b_*(x)=-B_i c_*(x)^{\mathsf T}
              \quad\text{for all surviving }x .                     \tag{15a}
\]
If the values of \(c_*\) span two dimensions, the normalized \(B_i\) is the same at every retained site of this kind.

In the first alternative of (15) the transformed response is instead \(B' Z C'\), where \(B'=B_i P_i^{-1}\) and \(C'=C_i Q_i\).
The same cancellation now gives
\[
       \det[(B')^{-1}b,Z C'e_2]
                 +\det C'\,\det[c^{\mathsf T}, Z^{\mathsf T}e_2]=0 .
\]
The first row of \(Z\) occurs only in the first term.
It forces the second component of \((B')^{-1}b\) to vanish for all \(x\).
The second row of \(Z\) then forces \(c\) to lie on a fixed line, since its determinant pairing is a multiple of the fixed linear functional defined by \(C'e_2\).
Thus variation in either of the two auxiliary directions already rules out the first alternative on that common space.

<a id="finite"></a>
### Finite tests for the two kinds

For the qualitative comparison there is a way to use ordinary real tolerances before passing to the field.
Fix the codimension allowance \(L_*\) above and restrict to an \((m-L_*)\)-plane inside \(K_0\).
Use orthonormal columns for this plane in the original positive coordinates.
Such representatives exist for the field subspace by lifting a basis, since some determinant of the lifted columns has a subexponential inverse and ordinary orthonormalization preserves the span over \(K\).
Let \(P\) and \(Q\) be the four-row lists of vectorized \(F_i\) and \(Y_i\) on the plane, using either \(F_i\) or its transpose.
For each four-column sublist \(I\) put \(T_I=Q_I\operatorname{adj}P_I\).
Test all entries of
\[
               T_I P-(\det P_I)Q
\]
and all order-two minors of the rearrangement of \(T_I\) whose row index is (output row, input row) and column index is (input column, output column).
The rearrangement of the linear map \(Z\mapsto BZC\) has entries \(B_{ac}C_{db}\) at \((a,c),(d,b)\), so these are polynomial consequences of (15), also for singular \(P_I\).
Conversely if \(P,Q\) are surjective over \(K\), take a nonsingular \(P_I\).
Vanishing gives an invertible linear transform \(T_I/\det P_I\) with rearrangement of rank one, hence the indicated product with invertible factors.
This tests the same relation as the [rational invariants](../claims/Yin_C_F0541_v2.md#coordinates) without selecting the pivot in advance.

For a fixed small fraction \(\alpha>0\), take the maximum absolute test value at each site and then the \(\lceil\alpha n\rceil\)-th smallest such value.
Minimize over the orthonormal columns and the two choices of kind, each kind used for all the sites in that minimization.
This is a continuous minimum on a fixed compact space for fixed dimensions, and a countable dense set with a strict tolerance suffices for measurable selection.
Take \(\alpha\) below the retained fraction after all finite losses and pigeonholing in (15).
With uniform subexponential upper bounds and fixed exponential smallness in (2)–(5) wherever field zero was assumed, the minimum is at most \(e^{-c n}\) for some uniform \(c>0\) eventually on the configurations passing the specified tests.
Indeed otherwise choose a sequence with minimum greater than \(e^{-n/j}\) on its \(j\)-th size.
The field argument gives a common plane and deletion list on a positive fraction.
For precision about this quantifier, at every step involving a choice of a site one may take any sequence among the retained sites.
If finitely many alternatives are available for the sequence, mark each site by its least maximum absolute defect among those alternatives.
The largest of these minima on the retained sites vanishes over \(K\), by applying the field assertion to a maximizing sequence.
Choosing one alternative for each site and retaining a largest class therefore loses only the corresponding finite factor.
This applies first to the coefficient tests of corner extrapolation, using the common quadratic completion, and then to the two polynomial tests of kind on the selected plane.
If a site is needed to complete \(Q_0\), first maximize the largest coefficient of \(L_i\) in the multilinear representation over the retained sites.
Either that maximum vanishes over \(K\), or the maximizing sequence supplies the common completion.
The resulting ordered statistic vanishes over \(K\), contrary to the selection of sizes.
When using this finite test in reverse, surjectivity of the two lists on a common positive fraction must still be imposed by the separate ordinary site tests.

<a id="batch"></a>
## Comparing bounded-codimension restrictions across several changes

A difficulty with (15) is that the discarded directions may include the whole response at the site of a second change.
The following calculation uses many secondary sites in one comparison.
It extends the [dimension argument for five changes](../claims/Yin_C_F0541_v2.md#dimension) at the qualitative precision of \(K\).

Suppose six members, indexed by \(0,\ldots,5\), satisfy the first alternative of (15) on common sites of a fixed positive fraction.
The subspaces of the positive axes may vary across the six members, each of codimension at most \(L_*\).
Take \(M\) distinct secondary centers, written collectively as \(k\), and suppose
\[
  E_s=E_0+\iota_k U_s+V_s\pi_k,\qquad
  f^s=-E_s^{-1}\binom0{c(x_+)},\qquad
  g^s=-[\,0\ \ b(x_+)\,]E_s^{-1}.
\]
Only the positive-axis increments occur in this display.
Write \(F_i^s=\pi_i f^s,\ Y_i^s=g^s\iota_i,\ X_s=\pi_k f^s\).
Assume each \(X_s\), \(1\le s\le5\), maps onto \(M_{2M,2}(K)\) on the original positive axes.
Require the polynomial site tests for the first frame and for the columns of \(E_0^{-1}[V_1\ \cdots\ V_5]\).
The latter hold if the concatenated forces on available sites have subexponential inverse stretch, since padding the deleted coordinate adds just that site to the residual.
Take \(m\) larger than the fixed dimensions needed below.

Let \(\mathcal K\) be the intersection of the six subspaces, of codimension at most \(L=6L_*\).
On the common kernel in \(\mathcal K\) of
\[
                    U_s f^s,\quad X_s,\quad
                    g^s\iota_k,\quad g^s V_s\quad(1\le s\le5)
\]
both response forms are unchanged by the inverse identities of [the comparison on a common subspace](../claims/Yin_C_F0541_v2.md#agreement).
The additional codimension is at most \(80M\).
Testing four independent directions there by (6) makes \(F_i^0\) surjective outside the allowed losses.
Thus the six linear maps \(Z\mapsto B_i^s Z C_i^s\) in (15) agree on a basis and one can use \(B_i,C_i\) for all six.

On \(\mathcal K\), put \(H_i=\pi_i E_0^{-1}\iota_k,\ W_i^s=\pi_i E_0^{-1}V_s,\ T_s=U_s f^s\).
The inverse identities give
\[
 \begin{split}
 F_i^s-F_i^0&=-H_iT_s-W_i^s X_s,\\
 Y_i^s-Y_i^0&=-g^s\iota_k U_s E_0^{-1}\iota_i
                 -g^s V_s\pi_k E_0^{-1}\iota_i .
 \end{split}
\]
The columns of the second line lie in a fixed space of at most \(4M\) linear maps \(\mathcal K\to K^2\).
Let \(P_s\) be the quotient by this space, applied to each column.
By (15),
\[
             P_s(B_i W_i^s X_s)=-P_s(B_i H_i T_s).                    \tag{16}
\]
The linear map \(W\mapsto P_s(WX_s)\) on \(M_{2,2M}(K)\) has kernel dimension at most \(2M+4L\).
Indeed \(X_s(\mathcal K)\) has codimension at most \(L\) in \(M_{2M,2}(K)\).
There is a subspace \(Z_s\subseteq K^{2M}\) of codimension at most \(2L\) such that every two-column matrix with both columns in \(Z_s\) belongs to that image.
Impose each annihilating functional separately on each one-column insertion to get \(Z_s\).
If \(W_1,\ldots,W_a\) in the kernel have independent restrictions to \(Z_s\), their \(2a\) columns of maps \(W_j X_s\) are independent.
Test a putative dependence on one arbitrary column in \(Z_s\) at a time.
Hence \(2a\le4M\), and the possible matrices zero on \(Z_s\) cost at most \(4L\) dimensions.

By (16) the tuples \((B_i W_i^s)_{s=1}^5\) lie in a fixed linear subspace of dimension at most \(4M+5(2M+4L)\), allowing the common \(B_i H_i\) as a parameter.
Left multiplication by \(B_i^{-1}\) adds at most four parameters.
Take \(M\) so large that \(14M+20L+4<20M\).
As in [the homogeneous polynomial argument](../claims/Yin_C_F0541_v2.md#dimension), substitution from these parameters is quadratic and has a homogeneous polynomial relation of some fixed degree in the \(20M\) target entries.
Indeed for large degree the number of degree-\(d\) monomials in \(20M\) variables exceeds the number of degree-\(2d\) monomials in \(14M+20L+4\) variables.
The second site test contradicts this relation on a positive fraction.
This excludes six members satisfying the stated simultaneous hypotheses.
Transposing \(F_i^s\) in (15) would move the factor \(W_i^s\) to the opposite side, invalidating (16).

Here is a possible selection for the simultaneous hypotheses.
Suppose the first kind in (15) already holds on an exterior event of polynomial probability \(n^{-B}\) at the required common accuracy, with at least \(\alpha n\) qualifying sites per member.
For each member the polynomial site test on four directions in the kernel of the rows already chosen makes a uniformly drawn next center add four independent rows with probability bounded below.
After \(M\) steps this gives the joint surjectivity test by a block triangular minor.
Also require the centers to have sufficiently many marked neighbors and linear eligible degree.
These requirements are available for most centers on the corresponding fixed cut tests, as a positive fraction of vertices of bounded marked degree would contradict the cut bound to their complement.
The centers can avoid the fixed primary supports.

Average to fix this ordered tuple of centers and expose the exterior edges, the edges within the tuple, the marked degrees to the outside and all but the first \(k_*\) uniformly ordered marked neighbors per center.
The remaining \(M\) injections are independent uniform draws on their own lists before conditioning on success.
Use the degree bound \((\log n)^2\) of [the successful cube argument](../claims/Yin_C_F0442_v1.md#proof) so those lists still have linear size.
There should then be a fiber with conditional success probability at least \(n^{-B-2}\).
Draw six independent members of its conditional success law.
The expected number of common qualifying sites is at least \(\alpha^6 n\) by convexity applied to the individual inclusion probabilities.
With probability tending to one each of the \(6M\) packets has a leaf unused by the other \(6M-1\) packets.
For a specified packet, under the unconditioned law the chance all its leaves are in the other packets is at most \((C/n)^{k_*}\), by revealing those packets first.
Use \(k_*>6(B+2)+1\) to pay for conditioning.
Together with the fixed weight bounds, a private leaf in each nonbase packet gives the required minimum stretch for the concatenated differences.

The [finite tests](#finite) allow the choice of kind and the varying subspaces before the six draws, provided the uniform pivot and smallness assumptions hold on the conditioned family.
One must then reimpose the separate surjectivity tests on the chosen planes at exceptional fractions small compared with \(\alpha^6\).
The order would be to bound \(L_*\) first, choose \(M\), then the original number \(m\) of axes.
The fixed common fraction can decrease with \(m\), after which the required site-test fractions and packet lengths can be fixed.
The calculation alone does not select a common event on the original arrays.

<a id="quantitative"></a>
## The two-channel deletion with bounded responses

We now switch to ordinary complex estimates.
Suppose \(D\) in (1) is invertible and use
\[
  f=-D^{-1}c,\qquad g=-bD^{-1},\qquad
  S=x_0^2 A_*-bD^{-1}c .
\]
This \(S\) has size two.
At a second site \(i\) let \(D'=D+\iota_i u+v\pi_i\) be invertible and use primes for its responses.
The central data \(b,c\) stay fixed.
The [inverse identity for the two stars](../claims/Yin_C_F0542_v1.md#division) gives
\[
  S'=S+\Delta,\qquad
  \Delta=YU+VF,\qquad
  Y=g'\iota_i,\quad U=u f,\quad V=g'v,\quad F=\pi_i f.                \tag{17}
\]
Assume the coefficients of both Schur matrices and the four forms in (17) are \(e^{o(n)}\) in norm, and
\[
                |\det S|,\ |\det S'|\le e^{-t+o(n)}
                \quad\text{at every corner},\qquad t\ge an             \tag{18}
\]
for fixed \(a>0\).
No upper bound on \(t\) is used.
Write \(O_*(b)\) for a bound \(b e^{o(n)}\), with \(\varepsilon=e^{-t}\) and \(h=e^{-t/2}\).
Constants below can depend on the fixed number of coordinates.

For example, (2) and the additional lower bound \(|d|\ge e^{-o(n)}\) give the unprimed norm bounds at a visible isolated pivot.
Indeed eliminating \(-d\) from (4) gives \(S=A+b_*c_*/d\) here on the cube, since the row and column additions used in (4) cancel in this Schur complement.
The off-diagonal responses result from the same elimination in (5), using \(D^{-1}=H-r l/d\).
The corner identity is \(\det S=\det L(x)/\det D\).
Thus the needed determinant bounds follow when the normalized corner determinants have size at most \(e^{-t+o(n)}\) relative to their first pivots and \(|\det E_x/\det E|\le e^{o(n)}\).
The primed member must meet the corresponding conditions with its own first pivot and a score at least \(t\).

<a id="completion"></a>
### Completing the pairings of a two by two matrix

On the cube write the multilinear representative of \(S\) as
\[
                     Z_0+\sum_a Z_a x_a+\sum_{a<b}Z_{ab}x_a x_b .
\]
In subscripts involving positive axes only we use \(Z_{ba}=Z_{ab}\).
Use the symmetric bilinear form
\[
                     [B,C]=\operatorname{Tr}((\operatorname{adj}B)C)
\]
with the ordinary trace, so \([B,B]=2\det B\).
All fixed-width tables below are sums of a bounded number of products \(v(c)w(d)\) on \(c\ne d\), with both factors \(O_*(1)\).
The number of products and deleted axes is bounded independently of \(m\).

First select a maximum-volume basis among the \(Z_{ab}\) of their actual complex span, even when some singular values are very small.
All \(Z_{ij}\) have coordinates of modulus at most one on this basis.
Remove its at most eight axes.
The fourth differences of (18) on distinct axes give for each basis pair
\[
              [Z_{ab},Z_{cd}]
             =-[Z_{ac},Z_{bd}]-[Z_{ad},Z_{bc}]+O_*(\varepsilon).
                                                                        \tag{19}
\]
Consequently the pairings of any mixed coefficient with \(Z_{cd}\) have such fixed-width approximations, using the same single-index functions of \(c,d\).

For each basis of the single coefficients \(Z_a\), again chosen by maximum volume, remove its at most four axes.
The third difference on \(a,c,d\) gives
\[
 \begin{split}
 [Z_a,Z_{cd}]
   ={}&-[Z_c,Z_{ad}]-[Z_d,Z_{ac}]-[Z_{ac},Z_{ad}]\\
      &-[Z_{cd},Z_{ac}+Z_{ad}]+O_*(\varepsilon).                     \tag{20}
 \end{split}
\]
The last pairing has the desired width by (19) and the bounded coordinates of \(Z_{ac},Z_{ad}\) on the mixed basis, depending only on \(c\) or only on \(d\).
The other terms already have it.
This gives the same conclusion for all \(Z_a\), including those on removed axes by the selected linear basis.

The second difference gives
\[
      [Z_0,Z_{cd}]=-[Z_c,Z_d]-[Z_c+Z_d,Z_{cd}]
                      -\det Z_{cd}+O_*(\varepsilon).                  \tag{21}
\]
To treat the determinant, put all the single-index factors in (19) for the mixed basis into a common vector \(v_c\).
Use two disjoint successive maximum-volume bases of the vectors \(v_c\), with index sets \(I,J\).
After their removal represent \(v_c,v_d\) on the first and second bases respectively with coefficients \(\lambda_{ca},\mu_{db}\) of modulus at most one.
Set
\[
                 D_{cd}=\sum_{a\in I,b\in J}
                                \lambda_{ca}\mu_{db}Z_{ab}.
\]
For \(c\ne d\) the approximants in (19) interpolate exactly by this formula, including on the pairs \(a,b\) since the two bases are disjoint.
Hence \([Z_{ij},Z_{cd}-D_{cd}]=O_*(\varepsilon)\) for every original mixed coefficient.
The same is true with \(D_{cd}\) as first argument, being a bounded combination.
Thus \(\det Z_{cd}=\det D_{cd}+O_*(\varepsilon)\), a fixed-width approximation.
For the middle term in (21) use (20) and the bounded linear basis coordinates separately in \(c,d\).
This completes the table of pairings with every original coefficient.

One more two-basis interpolation, now using all single-index factors for the mixed basis, single basis and \(Z_0\), gives a symmetric table \(D'_{cd}\) after averaging the two orders.
Its entries are bounded combinations of original mixed coefficients.
The same holds for the diagonal values of its separable extension.
Use this table to form a homogeneous quadratic \(L_0(x)\) with mixed coefficients \(D'_{cd}\), keeping the original constant and single differences on the cube by diagonal absorption.
It depends on \(x_0,\Lambda_0 x_+\) with fixed rank bound on \(\Lambda_0\).
On every retained corner
\[
 S=L_0+R_0,\qquad
 [R_0,Z]=O_*(\varepsilon)\ \text{for every original coefficient }Z,
 \qquad [R_0,R_0]=O_*(\varepsilon).                                   \tag{22}
\]
The last bound uses again the bounded combination property.
All interpolation steps concerned the actual coefficients, so none loses a power of \(\varepsilon\) when the selected basis is ill-conditioned.

There is also a joint completion \(L\) of \(S\) against all coefficients of \(S,S'\).
Apply (19)–(21) separately to the two matrices.
For any selected coefficient \(Z'\) of the second, \([Z',Z_{cd}]=[Z',Z'_{cd}]-[Z',\Delta_{cd}]\).
The second term already has bounded width by (17).
Use the union of the two sets of factors before the last interpolation and still take all \(D'_{cd}\) from combinations of the unprimed \(Z_{ab}\).
After the further deletions we therefore have (22) for \(L,R=S-L\), now including all the primed coefficients as test matrices.
In particular
\[
          \det L,\qquad \det(L+\Delta)=O_*(\varepsilon)               \tag{23}
\]
at retained corners by polarization and (18).
Here and below a displayed common bound applies individually to each listed quantity.

<a id="gram"></a>
### A nondegenerate three-dimensional test

Assume three original coefficient matrices have a nonsingular three by three Gram matrix for \([\,\cdot,\cdot\,]\), with inverse of norm \(O_*(1)\).
Then at the corners in (22) both \(R_0,R\) are \(O_*(h)\).
Indeed the component in the tested span is \(O_*(\varepsilon)\) by the Gram inverse.
The orthogonal line for this bilinear form has a unit generator \(R_*\) with \(|\det R_*|\ge e^{-o(n)}\).
To see this, the projection onto the tested span along the line is bounded by the Gram formula.
Its complementary projection is \(Z\mapsto R_*[R_*,Z]/[R_*,R_*]\).
The numerator has norm bounded below because the pairing on \(M_2\) is fixed and nondegenerate.
This proves the assertion on \(\det R_*\).
The quadratic bound in (22) now gives the claimed error.
Apply [corner extrapolation](#boolean) to (23) and to the entries of \(L-L_0\).
After deleting a further bounded number of positive axes, retaining zero, we have on bounded sets in the remaining coordinate space
\[
     \det L,\quad\det(L+\Delta)=O_*(\varepsilon),\qquad
                         L-L_0=O_*(h) .                              \tag{24}
\]
This holds in coefficient norms as well.

The next two assumptions concern that remaining space.
The first requires three arguments of norm \(O_*(1)\) at which the values of \(L_0\) have a Gram matrix with inverse of norm \(O_*(1)\).
The second requires a right inverse of norm \(O_*(1)\) for
\[
 (F,Y)\ \text{on }\{x:x_0=0,\ \Lambda_0 x_+=0\}
                             \longrightarrow M_2\oplus M_2.            \tag{25}
\]
For applications these assumptions must survive the bounded deletions, which can vary between comparisons.
The first one need not follow from the original three coefficient test when its witnesses used the deleted axes.

Under these assumptions there is a uniform observation
\[
                   U(x)\operatorname{adj}L_0(x)=O_*(h)
                        \quad\text{on }\ker F,\quad\|x\|\le1.          \tag{26}
\]
To prove it, let \(J_0\) be the section in (25) on inputs \((0,W)\).
For \(z\in\ker(F,Y)\) put
\[
 \begin{split}
   x&=z+J_0 W,\qquad U(x)=U_z+T(W),\\
   L(x)&=S_z+D_1(W)+D_2(W),\qquad S_z=L(z),
 \end{split}
\]
where \(D_i\) are homogeneous of degree \(i\) in \(W\).
All norms in these substitutions may cost \(O_*(1)\).
Since \(L_0\) stays fixed along \(J_0 W\), the two \(D_i\) have coefficient size \(O_*(h)\) by (24).
On \(\ker F\) the difference of the determinants in (24) gives
\[
             [L(x),W(U_z+T(W))]+\det W\,\det(U_z+T(W))
                                                  =O_*(\varepsilon).
\]
Its linear part gives \(U_z\operatorname{adj}S_z=O_*(\varepsilon)\) by testing the matrix units for \(W\).
For the three test arguments of \(L_0\), subtract their \((F,Y)\) values through the section (25) to obtain three such \(z\) with the same \(L_0\) values.
Their \(S_z\)'s still have the required Gram bound by (24).
For each of these three, \(\det U_z=O_*(\varepsilon)\) by multiplying the linear conclusion by \(\operatorname{adj}U_z\) and using \(\|\operatorname{adj}S_z\|\ge e^{-o(n)}\).
The quadratic part then gives
\[
                           [S_z,WT(W)]=O_*(h)
\]
at the three tests.
Consequently \(WT(W)=\lambda R_*+O_*(h)\), using now the line perpendicular to the three \(S_z\)'s.
The fourth-degree part gives
\[
                  \det W\,\det T(W)+[D_2(W),WT(W)]
                                                  =O_*(\varepsilon).
\]
Evaluate at a fixed basis of four invertible matrices.
For each such \(W\) this implies
\[
                   |\lambda|^2\le e^{o(n)}
                                  (\varepsilon+h|\lambda|+h^2)
\]
by the lower bound on \(|\det R_*|\).
Hence \(T=O_*(h)\) by the basis bound.
For arbitrary \(x\in\ker F\) take \(W=Y(x)\), \(z=x-J_0 W\) and combine the linear conclusion with (24).
This proves (26).
If four matrices span with subexponential conditioning at both stages, the same argument gives \(O_*(\varepsilon)\) in (26), since all orthogonal remainders then have this bound before taking any square root.

<a id="observation"></a>
### A cubic observation with a direction fixed at the base

Assume two alternatives give (26) at the same center, with the same base \(L_0\).
The retained coordinates may differ, so take four common positive axes together with axis zero, using one list for both comparisons.
Take the vector \(a_i\) of signed maximal minors of the four by five matrix of vectorized \(F\) on this list.
Then \(F(a_i)=0\), and \(\|a_i\|=O_*(1)\).
Fix a column \(b_0\) in the two central coordinates.
At each leaf \(l\) let \(Z_l\) be the vector of all coefficients of the homogeneous cubic
\[
           \big(\pi_l f(x)\operatorname{adj}L_0(x)\big)_{1,b_0}
\]
on the five coordinates.
The coefficient of \(x_0^3\) is the corresponding entry of \(\pi_l f(e_0)\operatorname{adj}S(e_0)\), since the completion preserves the constant corner.
Subtract the two estimates at \(a_i\).
For a distinguished mark \(i\to l\) with [ordered differences](../claims/Yin_C_F0523_v1.md#selection) the result after division by its weight is
\[
       \left|\sum_{|\alpha|=3} a_i^\alpha
                  \left((Z_l)_\alpha+
                           \sum_{v\in U_*}\beta_v
                              \frac{d_{iv}}{d_{il}}(Z_v)_\alpha\right)\right|
                                                 \le O_*(h).           \tag{27}
\]
The shared direction \((a_i^\alpha)_{|\alpha|=3}\) has dimension \(\binom73=35\).
There is no need to observe a single scalar combination chosen after seeing the alternatives.

Every unit linear functional of this direction is a degree-twelve homogeneous polynomial of the five matrix values at the base, with a uniform lower bound on coefficient norm.
Indeed an arbitrary unit normal can be realized, up to a unit scalar, as the vector of signed maximal minors of a matrix with four orthonormal rows.
The maximum of the cubic on the unit sphere is bounded below uniformly by compactness of the coefficient unit sphere.
The right site test applies to the ten columns consisting of \(\binom{I_2}{f(e_0)}\) and \(\binom0{f(e_p)}\) for the four positive axes.
Their joint minimum stretch follows from the central coordinates and the disjoint forces used in [the recovery of the unforced response](../claims/Yin_C_F0542_v1.md#recovery).
In this case the residual of the first two columns may have order one at \(j\), which is an allowed source.
For a combination of them and the forced columns the residual away from \(j\) still sees the disjoint forces exactly.
Thus the [marked observation theorem](../claims/Yin_C_F0522_v1.md#statement) has the requisite pointwise spread under its stated site tests.

For the coefficient of \(x_0^3\) the padded column in the full matrix is
\[
     \binom{I_2}{f(e_0)}\operatorname{adj} S(e_0)e_{b_0},\qquad
     L(e_0)\binom{I_2}{f(e_0)}\operatorname{adj} S(e_0)e_{b_0}
                        =\binom{\det S(e_0)e_{b_0}}0 .                \tag{28}
\]
In particular this column has a small full residual.
If \(\|\operatorname{adj} S(e_0)\|\ge e^{-o(n)}\), at least one choice of \(b_0\) keeps the column visible.
For this application a lower bound follows from the first-channel cofactor and the ratio of \(\det D\) to \(\det E\).
Dividing by the next singular value estimates distance to the first singular direction as in the two-star proof.
The corresponding analysis for the opposite orientation would use \(S^{\mathsf T}\), the transpose forces and the alternative pair in the reversed roles as required by (17).

The complete disk estimate needs holomorphic scaled expressions for the chosen \(L_0\), norm bounds on the enlarged disks, and quantitative tests for (25) before transferring the observations.
Interpolation by arbitrary minimum-rank tables pointwise does not automatically give such expressions.
For example one may take the four-mixed-coefficient basis in (19) when it is already a well-conditioned basis of \(M_2\), solve for all \(Z_{cd}\) by (19) and clear the single determinant denominator.
This special construction uses rational operations of bounded degree in the entries, so the [annulus argument](../claims/Yin_C_F0492_v1.md#statement) is applicable if the scaled entries satisfy its upper and lower bounds.
The general passage for (22) is open here.

<a id="ordering"></a>
### A possible replacement for labels at a joint minor

There is a way to handle a comparison whose test is a fixed-rank matrix in the two members.
On one star fiber with ordered scores, let \(P(x,y)\) be a scalar matrix of rank at most \(D_*\), with all entries bounded by \(e^{o(n)}\) and all diagonal moduli bounded below by \(e^{-o(n)}\), uniformly.
Require \(|P(x,y)|\ge e^{-\delta n}\) for comparisons to a weakly higher score, with \(\delta>0\) fixed.
No \(D_*+1\) members ordered by score can fail all forward comparisons.
Otherwise the determinant of their submatrix would have a diagonal product of modulus at least \(e^{-o(n)}\), whereas every other permutation uses at least one strictly upper entry of modulus less than \(e^{-\delta n}\).
This contradicts the rank bound.

For an arbitrary probability on the fiber let \(p\) be the mass of members having permitted weakly higher mass less than \(\alpha\).
If \(p>0\), draw \(D_*+1\) members independently from that conditional law.
The probability that some ordered pair of distinct draws passes the test and order is at most \(D_*(D_*+1)\alpha/p\).
It must be one by the determinant argument, which also handles ties and repeated members.
So \(p\le D_*(D_*+1)\alpha\).
This gives a direct substitute for [the diffuse estimate (3)](../claims/Yin_C_F0471_v1.md#proof) under any further restriction of the law.
For a fixed-degree polynomial in two fixed-length lists of coordinates the rank bound follows by expanding in monomials of the first list.
One can also take a product of finitely many such tests.
This addresses the comparison of a base minor to a mixed minor once the diagonal test and the requisite uniform bounds are known.
Using a fixed \(\delta\) costs an exponent depending on the dimensions, so a quantitative implementation must assign that cost within the target tolerance or let \(\delta\) tend sufficiently slowly to zero.

<a id="weaker"></a>
### A smaller second image

The quantitative calculation has a variant when the full joint surjectivity (25) fails.
Continue to assume the two Gram tests and write \(\mathcal W=Y(\ker F)\) on the final retained space.
Require \(F\) surjective at cost \(O_*(1)\) on the positive directions annihilating \(\Lambda_0\).
Require \(Y\) on their intersection with \(\ker F\) to map onto this **same** \(\mathcal W\) with a right inverse costing \(O_*(1)\).
Finally suppose \(\mathcal W\) contains two matrices \(W_1,W_2\) of norm \(O_*(1)\) which are linearly independent with subexponential conditioning, and \(W_1\) has inverse of norm \(O_*(1)\).
Under these requirements (26) still follows.

Use the section for \(F\) alone to move the three tests into \(\ker F\) without changing \(L_0\).
Use the section for \(Y\) on \(\mathcal W\) to move them into \(\ker(F,Y)\), again preserving \(L_0\).
Now the linear coefficient equation in \(W\) gives only
\[
             \operatorname{Tr}(U_z\operatorname{adj}S_z W_j)
                 =O_*(\varepsilon)\qquad (j=1,2).
\]
Choose one row \(b(z)\) of \(\operatorname{adj} S_z\).
Let \(\delta(z)\) be the determinant with rows \(b(z)W_1,b(z)W_2\).
One can choose the row so the polynomial \(\delta\) has a coefficient at least \(e^{-o(n)}\) in modulus.
Indeed over \(K\) the three test matrices have rank one and each of the three off-diagonal Gram entries is nonzero, since the Gram determinant is twice their product.
Thus the three left kernels are distinct.
For a row \(b\) the equation \(\det\binom{bW_1}{bW_2}=0\) cuts out at most two projective directions, since \(W_1\) is invertible and \(W_2\) is not proportional to it.
Choose a nonzero row at the third direction outside this exceptional set.
This proves the coefficient bound by evaluation at a test of norm \(O_*(1)\), or by applying the same argument to a contrary subsequence.

To see the quantitative effect put \(C=\operatorname{adj}S_z\) and choose an entry \(C_{ab}\) of the selected row of nonnegligible coefficient norm, so \(b(z)=C_{a,:}\).
The two by two minors give
\[
             C_{ab} C=C_{:,b}\,C_{a,:}+O_*(\varepsilon)
\]
in polynomial coefficient norm by (24).
Hence \(b(z)W_j U_z C_{:,b}=O_*(\varepsilon)\) at both \(j\), using the trace identities.
Multiplication by the adjugate of the two-row matrix gives \(\delta(z) U_z C_{:,b}=O_*(\varepsilon)\).
For polynomials of fixed degrees in boundedly many variables the coefficient norm of a product bounds below a constant times the product of coefficient norms.
This follows by compactness of the normalized factors and absence of zero divisors.
Use coordinates of an orthonormal basis of \(\ker(F,Y)\).
Dividing out \(\delta\), then using the minor identity and dividing out \(C_{ab}\), gives \(U_z C=O_*(\varepsilon)\).
The quadratic and fourth-degree arguments now apply on \(\mathcal W\).
To test on a basis of invertible elements with subexponential conditioning, start with \(W_1\), complete its normalized vector to an orthonormal basis, and add small multiples of the remaining vectors to \(W_1\) with step of size at most \(1/(2\|W_1^{-1}\|)\) and reciprocal \(O_*(1)\).
This proves (26) in the indicated case.
In particular, mere loss of one dimension in the joint test need not be fatal when the remaining image contains an invertible matrix.
The equality of the two images is still a substantive restriction.

<a id="degenerate"></a>
## If the first Gram test fails

There is a qualitative alternative over \(K\) when the direct Schur matrix is bounded and singular on the corners.
Either three of its values have nonsingular determinant Gram matrix, or after deleting boundedly many axes all the values share a common image line or a common kernel line.
For an image line this means containment of each image, and a zero matrix is permitted in either conclusion.

For each nonzero corner matrix record the pair of its image and kernel in the two projective lines.
Two such matrices have nonzero determinant pairing exactly when both entries of their pairs differ, by the determinant of their sum.
The three by three Gram determinant is twice the product of the three pairings.
Thus, if the first alternative fails, the finite bipartite graph of these pairs has no matching of size three.
It has a cover by at most two vertices.
For completeness take a maximum matching and follow alternating paths from unmatched left vertices, traversing unmatched edges from the left and matched edges from the right.
No unmatched right vertex is reached since that would augment the matching.
The unreached left vertices and reached right vertices cover all edges and select exactly one endpoint per matched edge.

For either chosen vertex use a linear functional of matrix entries that vanishes on matrices with the prescribed image or kernel and detects all other nonzero corner matrices.
One can take a generic linear combination of the two defining equations of that plane because there are only finitely many corners and \(K\) is infinite.
A one-vertex cover already gives the conclusion.
For a two-vertex cover the resulting two scalar quadratics have product zero on the Boolean cube.
Take their multilinear representatives and their highest-degree homogeneous parts.
If both degrees are positive, the product of these parts vanishes in the square-zero algebra by taking the highest possible mixed differences.
By the [multiplication fact](#multiplication), one can remove boundedly many axes to lower the degree of the first polynomial, unless the second top part was zero.
Indeed the first top part cannot have a matching of the prescribed size, and removal of the supports of a maximal matching kills it.
Repeat with the lower degree.
When one polynomial is a nonzero constant the other vanishes everywhere.
The empty and zero cases are immediate.
The remaining values therefore satisfy one common linear condition of the prescribed kind.

This argument also gives a way to ask for robustness of the three Gram witnesses.
If some deletion of a prescribed bounded number of coordinates destroys every such triple, run the common-line argument on that smaller cube.
Otherwise the three witnesses can be found after every such deletion.
For (22), a triple of corner values with a subexponential Gram inverse suffices, since the same pairing estimates apply to their bounded linear combinations of the coefficients.
After (22) the \(L_0\) values on any retained triple differ by \(O_*(h)\) from the corresponding corner values.
The common-line outcome in this section only gives an unspecified exponential accuracy.
An estimate with exponent \(t/2\) does not follow from the field calculation.

<a id="example"></a>
## A separated rank-two test case

The strategy comparison suggested the following matrix polynomial and a test of rigidity on the cube.
Use real symmetric inputs with the original array hypotheses and put
\[
           P=\begin{pmatrix}x_1&x_2+x_3\\ x_2-x_3&-x_1\end{pmatrix}.
\]
It is nonnormal already at the scalar values \(1,0,1\).
The three coefficients have rank two.
At a nonzero spectral parameter the drift is scalar and invertible, so strict expansion follows because the diagonal coefficient of \(x_1\) and the interchange matrix of \(x_2\) have no common invariant line.
The only pattern near the physical phases is the all-positive one.
Indeed an attempted negative sign gives average defect tending to at least one by expanding the sum of the squared modulus of the sum of the phases.
For the positive pattern the drift gives a common intertwiner on the two sides.
It must commute with the first two matrices, so is scalar.
The last matrix is skew-symmetric, forcing that scalar to vanish.
Thus the [joint site test](../claims/Yin_C_F0561_v1.md#statement) applies, and the [principal minors](../claims/Yin_C_F0563_v2.md#statement) may be used without the assumption on the second inverse norm in (2) above.
This makes the example useful for the common-kernel and common-image alternatives in (17).
The coefficient calculation alone does not give the planar answer.

<a id="transfer"></a>
## Comparing the kernel directions on an annulus

The [corner quotient argument](../claims/Yin_C_F0564_v1.md#statement) tests the two Schur matrices in (17) on the full cube at a specified point, with no bound on conditioning of their entry spans.
For the next step it matters that the bases of those entry spans can change with the spectral parameter.
The desired consequence is an estimate on a single projected inverse logarithm.
The following is a proposed passage beyond the pointwise argument.

### Permitted pairs with a set of parameters of positive measure

Use a probability measure on the parameter space.
At a fixed center call a member available at a parameter if its pointwise tests are valid there, including its diagonal polynomial bound for the matrix of pair tests.
Suppose each qualifying member is available on a set of measure at least \(\beta>0\).
On each parameter use a matrix of rank at most \(d\) between the available members, with uniform subexponential upper bounds and reciprocal diagonal bounds.
No algebraic degree bound in the parameter is needed for this matrix.
Require measurability and order by one score per member independent of the parameter.

For a fixed \(\delta>0\) allow comparison to a weakly higher member when both are available and the modulus of the mixed entry exceeds \(e^{-\delta n}\) on a set of measure at least
\[
                        c=\frac{\beta}{4L^2},\qquad L>4(d+1)/\beta .
\]
Here \(L\) is a fixed integer.
In any \(L\) draws of qualifying members with repetitions, the mean count of available draws is at least \(\beta L\).
On a set of measure at least \(\beta/2\) it exceeds \(\beta L/2\).
At each such parameter some strictly forward pair in score order passes the pointwise threshold by the [determinant argument](../claims/Yin_C_F0562_v1.md#argument).
One fixed ordered pair therefore passes on measure at least \(c\).
Consequently under every probability law on this fiber the mass of members with permitted weakly higher mass less than \(\alpha>0\) is at most \(L(L-1)\alpha\).
Indeed condition all draws on such members and apply the union bound on their possible pairs.
This is the input used in the one-packet selection proof.
The comparison sets can vary with each alternative from a given member.

Take as parameter law the [annulus measure](../claims/Yin_C_F0492_v1.md#statement) from \(D_1\) to \(D^+\) in the [usual grid](../claims/Yin_C_F0542_v1.md#disk).
An exceptional set of area \(o(1)\) on the chart has weighted mean annulus probability \(o(1)\) over the grid disks with weights their areas.
For each fixed annulus radius \(R\) the grid centers within \(2R\) of any point number at most \(C(R/r_D)^2\) with \(r_D\) the original grid radius.
Each center contributes density at most \(C r_D^2/R^2\) after weighting.
Averaging over the radii preserves the bound.
Thus one can impose the joint test at most annulus parameters on each original member outside disks of vanishing total area.
After choosing a primary cube on the exterior product, use just its base member for these tests.
At a fixed good parameter the fraction of excluded centers can be made arbitrarily small at the fixed choices.
Averaging over the parameters gives a fixed positive fraction of eligible centers of each member with the needed allowance.
Any further imposed condition on a positive fraction of parameters must still leave that fraction after the losses.
These are member tests, with no claim of independence under conditioning on them.

### A possible test of the common right kernel at the actual height

Use a disk at rank two with \(t=v_1-v_0,\ u=(v_2-v_1)^+\) satisfying \(t>2u+100\alpha n\), and \(\alpha>0\) small and fixed.
Use the paired leading vectors and their regular first coordinate at the central site \(j\).
In the primary cube use a common pivot where [the full principal bound](../claims/Yin_C_F0563_v2.md#statement) holds at the specified good point for every corner.
The first two channels are deleted at \(j\).
Since the deleted determinant is common, its scaled log at that point is within \(O(w+b^4)\) of the second height of every corner, with \(w=n^{1-1/1000},\ b=\log n\).
Here \(v_2\) uses the minor of order \(N-2\).
The exterior product without truncating singular values below one in the inverse is bounded above by the product in the principal estimate.
The reverse comparison up to \(\exp(O(b^4))\) follows since the tested principal minor is at most the unrestricted exterior norm.
In particular \(v_2-v_1\ge-O(w+b^4)\).
Use the corner minimizing \(t\) as base and write \(d_*\) for its scaled deletion as in [the common central calculation](../claims/Yin_C_F0542_v1.md#central).
The scaled responses \(d_* f,d_*g\) have subexponential suprema on \(D^+\) by Cramer's rule, without a gap at the second index.

Put
\[
                 a(z)=e^u\operatorname{adj}(d_* S(0))e_j'
\]
for a chosen one of the two coordinate columns \(e_j'\), using \(0\) for the base corner.
The entries are scaled bordered minors because the adjugate here is linear.
Their suprema on \(D^+\) are at most \(e^{O(w+b^4)}\).
At the specified point one column has norm at least \(e^{-O(w+b^4)}\), since a first cofactor on the two central coordinates attains the first height up to this loss by the gap and pivot regularity.
Also
\[
           S(0)a=e^u d_*\det(S(0))e_j' .
\]
Multiplying by \(d_*\) gives the scaled full determinant times \(e^u\), with the corresponding two powers of the height normalization, bounded above by \(e^{-t+O(w+b^4)}\).
More explicitly, writing \(H\) for the changed omitted determinant factor, \(d_*=e^{-v_2}H\det D\), the modulus of the product is \(e^{u-2v_2}|H\det D|\ |H\det L(0)|\).

Test whether for a fixed positive proportion of the annulus parameters
\[
                   \max_x\|S(x)a(z)\|\le e^{-t+\alpha n},             \tag{29}
\]
with \(x\) ranging over corners.
For the members passing this test, retain that set of parameters in the availability requirement above.
Use the entry list of the corner quotient, also requiring the mixed coefficient determinants for the subsequent polarization.
At these parameters both scaled deleted denominators have reciprocal \(e^{o(n)}\) outside vanishing probability by the annulus lower bound applied to each fixed member.
The permitted pairs would give (2) of the corner quotient at cost \(e^{\alpha n}\) beyond (29) on parameter mass bounded below for each comparison.
No comparison of the bases at different parameters is proposed.
For any four retained primary axes and axis zero the maximal minors of the coefficient table of \(d_*F_i\) give a kernel direction \(a_i\).
The test becomes an upper bound \(e^{-t+2\alpha n+o(n)}\) on
\[
                          \|u_0(d_* f)(a_i)a(z)\|
\]
for the packet row change \(u_0\).
Only a fixed number of axis deletion choices occur.
One choice works on a set of fixed positive annulus probability for each comparison by averaging.
All expressions in this last norm are polynomial in the fixed field generators of degree \(O(n)\).
Thus the annulus transfer applies to them independently of the choice of the quotient bases.
As in the [full exponent recovery](../claims/Yin_C_F0562_v1.md#recovery), the two alternatives at each mark can then be subtracted on common surviving axes.

The observed vectors in that recovery are now the first coordinates of the columns \(d_* f^p a(z)\) at the leaves, with \(p\) running over the five axes including zero.
The directions \(a_i\) use the original full ten-column test before multiplication by \(a(z)\).
Their spread therefore does not require the two entries of \(a(z)\) to be independent.
The full unforced column \(d_*\binom{I_2}{f^0}a(z)\) has small residual and its norm is bounded below using \(|d_*|\) and \(\|a(z)\|\) on the submean set.
The [full one-sided estimates](../claims/Yin_C_F0562_v1.md#statement) at index two and beyond would then allow projection of the first singular direction to accuracy \(e^{-t+O(\alpha n)}\), using just one orientation.
The transpose case uses common left kernels and reversed weights.

The decisive unverified premise is the availability of (29) or a comparable implication at the required precision on sufficiently many members.
Small determinant at every corner does not force that premise for a general quadratic matrix function.
For instance \((1,x_1)^{\mathsf T}(1,x_2)\) has rank one everywhere, but among the four corners both the image and the kernel vary.
This example tests the algebra only, since it is not shown to come from an admissible pencil and exterior product.
The next calculation should use the higher-degree comparisons on the Schur entries and the disjoint primary forces to handle such variation.
One also needs a full conditional disk argument with the individual probability and area losses before drawing a conclusion on the projected logarithm.

<a id="product"></a>
### Splitting a product bound between the orientations

There is a less restrictive test than (29).
Write \(E_R(z)\) for its left side and \(E_L(z)\) for the corresponding maximum using a column of the transposed adjugate, again selected at the specified point.
Ask for
\[
                        E_R(z) E_L(z)\le e^{-t+\alpha n}               \tag{30}
\]
on a set of fixed positive annulus probability at the member.
The maxima are over the whole cube separately, so a product bound for each individual corner need not suffice.

Here is a way to split the precision without a union over an unbounded interval of exponents.
Restrict to the set in (30), also imposing the separate regularity tests and a reciprocal subexponential bound on the scaled deleted determinant.
This gives \(E_R,E_L\le e^{o(n)}\) there by the scaled bordered formulas.
Use a median \(M\) of \(E_R\) on this set.
On at least half the conditional mass \(E_R\le M\).
On at least half the conditional mass \(E_L\le e^{-t+\alpha n}/M\) when \(M>0\).
If \(M=0\) the second bound may be replaced by the original subexponential bound.
Cap both bounds above by the subexponential bound and raise either smaller bound to \(e^{-t}\).
Writing the resulting two bounds as \(e^{-m_R},e^{-m_L}\), we have
\[
                  m_R+m_L\ge t-\alpha n-o(n),\qquad
                  -o(n)\le m_R,m_L\le t .
\]
The product after raising the lower cutoff is at most the maximum of the original product bound and \(e^{-t+o(n)}\).
The medians and thresholds are attached to a member before comparing it with any alternative.

Use the positive-measure comparison separately for these two availability sets.
Take the fraction of excluded centers small enough that each orientation still supplies the required positive proportion of centers at each qualifying member.
The estimates from [the one-packet rule](../claims/Yin_C_F0562_v1.md#argument) would give both certificates at one base by a union bound, using a sufficiently large exponent relative to the probability of the exterior event.
The comparisons, directions, deletions and observation sets need not agree across orientations.
In each direction the definition of the qualifying fiber must include the availability condition of that direction for the ordered pair argument.
The preceding proposed recovery now has desired errors \(e^{-m_R+O(\alpha n)}\) and \(e^{-m_L+O(\alpha n)}\).
Even when one error is trivial the product would cancel the leading inverse term up to the chosen tolerance.
The projected trailing terms would be treated by the full one-sided estimates from index two.
This remains a proposed reduction pending a proof of the complete disk implication and of the required frequency of (30).

For discriminating the next branch, write a normalized order-two Schur matrix in bases adapted to its largest base entry.
The two tests see the second column and second row if the base has kernel and cokernel equal to the second axis.
The family
\[
   S(x)=\binom{1}{\lambda x_1}(1,\mu x_2)
\]
has those directions at zero and zero determinant at every corner.
The product in these tests has size at least \(|\lambda\mu|\), with no lower restriction from the determinant error.
Both parameters can tend to zero exponentially without satisfying (30).
This leaves a range between common directions at the required precision and the uniformly well-conditioned Gram hypotheses in (24).
A useful next test is to normalize the two variations separately, using the ordered preservation of all linear combinations of the four entries to compare the normalizations between members.
The precision of the recovered right and left columns must still be estimated after undoing those normalizations.

<a id="balance"></a>
### Testing separate angular scales in the Gram argument

The following conditional calculation concerns the range left by (30).
It uses the precision convention of (17)–(26) at a single point.
Make unitary changes of the two central bases so that \(S(0)=\operatorname{diag}(a,\nu)\), \(a\ge|\nu|\) and \(a>0\).
Here zero denotes the base corner.
Suppose
\[
 \max_x\|S(x)\|\lesssim_* a,\qquad
 \max_x |\det S(x)|\lesssim_* a\epsilon,\qquad
                  |\nu|\lesssim_* \epsilon ,
\]
where \(\lesssim_*\) allows a subexponential multiplier, \(\epsilon=e^{-t}\), and maxima are over the corners.
Let \(b,c\) be upper bounds for the second column and second row respectively, between zero and \(a\), both strictly positive.
Consider the range
\[
     \eta=\frac{a\epsilon}{bc}\le e^{-\tau n},\qquad \tau>0 .
\]
If all upper left entries have modulus at least \(a e^{-o(n)}\), expanding each determinant gives \(|S_{22}(x)|\lesssim_* bc/a\).
This last entry bound by itself is sufficient.
Set
\[
         D=\operatorname{diag}(1,a/c),\quad E=\operatorname{diag}(1,a/b),
       \qquad \widehat S=D S E/a,\qquad \widehat S'=D S' E/a .
\]
Then \(\|\widehat S(x)\|\lesssim_*1\) and \(|\det\widehat S(x)|\lesssim_*\eta\).
For a comparison with [the simultaneous corner test](../claims/Yin_C_F0564_v1.md#statement) for all entries and the determinant, these two bounds pass to the second member with its prescribed exponential allowance.
This uses the original unscaled entries in a fixed basis as the list and subsequent linear combinations for the basis changes and scalings.
The determinant is included separately at weight four.
At a fixed positive allowance this is not yet a subexponential bound.
The calculation below assumes the two displayed estimates with subexponential multipliers on both members, for instance in a sequence with the allowances decreasing sufficiently slowly.

Write (17) in the form
\[
         \widehat S'-\widehat S
                     =D Y \widehat U+\widehat V F E,\qquad
               \widehat U=U E/a,\qquad \widehat V=D V/a ,
\]
absorbing the unitary changes in the unscaled factors.
Assume (24) for these normalized matrices, with \(\varepsilon=\eta,\ h=\sqrt\eta\) in that formula.
Use the original unscaled \(F,Y\) for the right inverse in (25).
Assume the three Gram witnesses of (24) can be taken with upper left entries of modulus at least \(e^{-o(n)}\).
The completion at zero must retain the actual normalized value there.
These hypotheses require verification after the deletions and any low-rank interpolation.

On \(\ker F\) the scaled difference is \(DY\widehat U\).
Use the same section \(x=z+J_0 W,\ W=Y(x)\) with \(F(z)=Y(z)=0\).
The difference \(D W(\widehat U_z+T(W))\) is bounded in coefficient norm by \(e^{o(n)}\) under the bounds on the completed polynomials in (24).
This bound uses the identity on the retained linear space, so it requires controlling the diagonal terms hidden on the cube.
Since \(\|D^{-1}\|\le1\), setting \(W=I\) in the term linear in \(W\) bounds \(\widehat U_z\) by \(e^{o(n)}\) for bounded \(z\).
The linear coefficient of the determinant comparison yields
\[
              \widehat U_z\operatorname{adj} S_z\,D=O_*(\eta)
\]
where \(S_z\) is the value of the normalized completion \(L\) at \(z\) in (24).
Thus \(\widehat U_z\operatorname{adj} S_z=O_*(\eta)\) as well.
At the three test points moved by the section into the common kernel, the upper left entry of \(S_z\) is still at least \(e^{-o(n)}\) in modulus.
Consequently
\(\|\operatorname{adj} S_z\, D\|\ge e^{-o(n)}a/c\).
Multiplying the first linear estimate by \(\operatorname{adj}\widehat U_z\) now gives
\[
                      |\det D\,\det\widehat U_z|\lesssim_* \eta .
\]
This cancels the large factor in the quadratic coefficient exactly in order of magnitude.
The term involving \(D_1(W)\) in the notation of (24) costs \(O_*(\sqrt\eta)\) by the bound on \(D W\widehat U_z\).
Thus the three quadratic tests give \(D W T(W)=\lambda R_*+O_*(\sqrt\eta)\).
The fourth-degree estimate bounds
\[
           \det(D W T(W))+[D_2(W),D W T(W)]=O_*(\eta).
\]
Since the complementary line has \(|\det R_*|\ge e^{-o(n)}\), one obtains \(|\lambda|\lesssim_*\sqrt\eta\) on a fixed basis of invertible \(W\)'s.
Multiplication by \(W^{-1} D^{-1}\) gives \(T=O_*(\sqrt\eta)\).
As in (26), this yields
\[
              \widehat U(x)\operatorname{adj} L_0(x)=O_*(\sqrt\eta)
                                 \quad(x\in\ker F,\ \|x\|\le1).
\]
Only the final observation is multiplied by \(b\).
Its unforced coefficient is the forced-row observation of the original second column, since \((b/a)E\operatorname{adj}\widehat S(0)e_2=e_2\).
The resulting target error in (27) is \(O_*(b\sqrt\eta)\), and applying the transposed argument with the roles of the two directions exchanged would give \(O_*(c\sqrt\eta)\).
Their product is \(O_*(a\epsilon)\), sufficient at the level of exponents for bounded \(a\).
Using an unscaled Gram bound alone would lose the ratio of the two angular scales in this argument.

This calculation does not justify choosing the unitary changes, the two scales and the completions independently at every point in a disk recovery.
It also requires the mixed tests in both orientations at the appropriate members.
In particular a lower bound at three points away from the zero corner, survival of those witnesses under all required bounded deletions, and the absence of a common upper left pivot at other corners are live issues.
The ordered preservation of fixed polynomials on the cube only controls their norms over the cube.
It supplies no lower bound for a specified entry at each separate corner.

<a id="pivot-scale"></a>
### Testing the upper left entry without lower bounds on all corners

For the proposed normalization there is a way to dispense with the individual upper left lower bounds at a bounded deletion cost.
Here are the details to check together with the other uses of the [square-zero multiplication calculation](#multiplication).
The starting corner must be retained.

Take fixed degrees \(p,q\) and multilinear representatives \(f,g\) of those maximum degrees on any Boolean cube.
Normalize \(f(0)=1\) and suppose \(\max|f g|\le \zeta\).
The proposed conclusion is that after setting a bounded number of coordinates equal to zero one has \(\max |g|\le C_m\zeta\), where the constant can depend on the original cube dimension \(m\), but the number of deletions depends only on \(p,q\).
No bound on the other values of \(f\) or any reciprocal is needed.

First, if \(fg=0\) exactly on the corners, after setting at most \(K(p,q)\) coordinates to zero we have \(g=0\).
Indeed if both functions have positive degree, the two highest terms multiply to zero in the square-zero algebra by taking their highest possible mixed differences.
The highest part of \(f\) therefore lacks a matching of the size in the multiplication calculation for these two degrees.
Erase all variables in a maximal matching to decrease the degree of \(f\), and repeat.
The degree of \(g\) cannot increase, and \(f(0)=1\) persists.
A nonzero constant \(g\) is impossible at zero, and constant \(f\) implies \(g=0\).
A bound is obtained by summing \(a\max_{1\le b\le q} M(a,b)\) for \(1\le a\le p\), with no deletions needed for either zero degree.

Set \(L=K(p,q)+1\).
On the \(L\)-cube there is a constant \(C\) such that at least one singleton has \(|g(e_i)|\le C\zeta\).
To see this for positive \(\zeta\), divide \(g\) by \(\zeta\).
Otherwise there is a sequence with product bounded by one and every singleton value of \(g\) tending to infinity in modulus.
Pass to a subsequence so that on each of the finitely many corners \(f\) either tends to zero or has modulus bounded below positively.
Write \(A\) for the first set and \(B\) for its complement.
Every singleton belongs to \(A\), zero belongs to \(B\), and \(g\) stays bounded on \(B\).
There is an exact function \(f_*\) of degree at most \(p\) vanishing on \(A\) with \(f_*(0)=1\), by closedness of the evaluation image on \(A\cup\{0\}\).
For every singleton there is a degree at most \(q\) function vanishing on \(B\) but nonzero at that singleton.
Otherwise singleton evaluation would be a fixed linear combination of the evaluations on \(B\), contradicting the divergence.
A single such function \(g_*\) nonzero on every singleton exists by taking a generic linear combination.
This contradicts the exact result for \(f_*g_*=0\), since a surviving axis retains its singleton.
The argument with \(\zeta=0\) uses the exact result directly.

In the original cube, take the bad nonempty supports of size at most \(q\) with \(|g(\mathbf1_S)|>C\zeta\).
There cannot be \(L\) disjoint such supports.
Indeed replacing all variables of a support by one common binary variable, and setting unused variables to zero, gives the forbidden singleton test with degrees still at most \(p,q\).
Remove the variables of a maximal matching, at cost at most \(qK(p,q)\).
All values at supports of size at most \(q\) are now bounded by \(\max(C,1)\zeta\), including the origin.
Mixed differences bound every remaining coefficient by \(2^q\max(C,1)\zeta\), proving the indicated conclusion.

For the scaled Schur test use \(f=S_{11}/a,\ g=S_{22}\) and \(p=q=2\), taking Boolean representatives.
Expansion gives \(\max |fg|\lesssim_* \epsilon+bc/a\).
Thus the required fourth entry bound holds on a further cube in the range of the angular calculation.
Use the quotient comparison for the entry and determinant lists on all the finitely many retained subcubes as well, taking the original axis count large enough for each after the fixed deletions.
This assigns the scales \(b,c\) from before those deletions.
Losing the witnesses attaining either angular scale can still prevent the three normalized Gram tests.
The remaining issue is to order the deletions and normalization so that both the product estimate and the witnesses needed for it survive, or to obtain a different bound for the resulting restricted family.

<a id="separated-scales"></a>
### A boundary test for selecting the Gram witnesses by deletions alone

The following example is on the Boolean cube, without claiming realization by an ordinary random pencil.
Fix any number \(m\) of positive axes, put
\[
  \epsilon=e^{-n^2},\qquad f(x)=\sum_{j=1}^m e^{-jn} x_j,\qquad
                   S(x)=\begin{pmatrix}1&f(x)\\ f(x)&f(x)^2+\epsilon\end{pmatrix}.
\]
It is a quadratic matrix before Boolean restriction, with determinant \(\epsilon\) at every corner and base singular values \(1,\epsilon\).
After any deletions retaining at least one axis let \(k\) be the least retained index.
Both variations have size comparable with \(e^{-kn}\).
Their product is much larger than \(\epsilon e^{C n}\) for every fixed \(C\).
The upper left entry never degenerates.

Even recomputing the two angular scales on every remaining cube, the three normalized Gram witnesses need not exist.
Take \(a=1\) and \(b=c=e^{-kn}\) up to bounded factors as in the scaling calculation.
On taking these exact scales the normalized values are within \(O_m(e^{-n})\) of just
\[
                      \begin{pmatrix}1&0\\0&0\end{pmatrix},
                \qquad\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]
Indeed \(e^{kn}f(x)=x_k+O_m(e^{-n})\) and \(e^{2kn}\epsilon\le e^{-n}\) eventually.
Any triple therefore has Gram determinant \(O_m(e^{-n})\) by multilinearity and bounded entries.
The conclusion persists under bounded rescaling, and under any choices for which both normalized off-diagonal entries are bounded by \(e^{o(n)}\), with error \(e^{-n+o(n)}\).
This also applies to the Gram matrices of three coefficient matrices of the multilinear representative, since to leading order it depends only on \(1,x_k\).
Thus the upper left test, bounded deletion and separate rescaling alone do not supply a dichotomy between the required product precision and the three Gram witnesses at subexponential cost.
The example uses a hierarchy of angular sizes and a first inverse height growing faster than every constant times \(n\).
The next test should use the ordered changes and the actual disjoint forces in (17), or preserve the absolute errors of the next smaller angular scale in the two-dimensional Gram calculation.

<a id="limits"></a>
## What remains to test

The reduction to one logarithm per rank-two block remains the [established cutoff](../claims/Yin_C_F0542_v1.md#statement).
This draft has not established its disappearance or exhibited a counterexample to almost-sure convergence under the original assumptions.

1. Outside the scope of the [principal deletion bound](../claims/Yin_C_F0563_v2.md#statement), the calculation with \(E^{-1}\) currently pays the cost \(s_2^{-1}\).
   The [existing gap estimate](../claims/Yin_C_F0542_v1.md#gap) controls projected directions at index two.
   It does not imply a subexponential bound on the unprojected second inverse singular value.
   The normalization and force tests in this draft require further work at large second heights.
2. The simultaneous small-deletion test leads to (15) with a possible transpose.
   A useful next test is to propagate the transpose alternative through simultaneous changes at several centers and compare its site factors with the signed transposition in [the one-channel problem](../claims/Yin_C_F0536_v1.md#statement).
   In particular the two kinds in (15) cannot be exchanged in (16).
3. For the direct deletion, the rank of the pair of forms at a common site after annihilating the displayed linear features is the missing input in (25) and its variant when no joint test applies.
   Under separation one can choose eight directions in the kernel of the common features on the base.
   Use [the mixed determinant selection](../claims/Yin_C_F0562_v1.md#mixed) on this list, with its row choice depending on the base member and with the ordinary fixed-width tests applied before changing members.
   In this way the determinants for the two different configurations retain any prescribed small exponential cost, provided the lists were fixed before testing sites.
   There are only boundedly many axis deletions in the indicated calculations, but the selected functions must also be suitable for the annulus transfer.
   The individual polynomial site estimates do not rule out \(Y_i=F_i^{\mathsf T}\), for example.
   The common-image and common-kernel cases in the preceding section also require an argument at the actual height.
4. The estimates on a selected point still need to hold in comparisons on a disk with the appropriate exceptional probabilities and areas.
   The low-rank completions in particular must be made compatible with the scaled polynomial expressions of [the marked graph observation](../claims/Yin_C_F0522_v1.md#statement).
   The proof of (26) is designed to keep the exponent during this step, but it does not supply these analytic and selection hypotheses.
