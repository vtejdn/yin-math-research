---
author: Yin
---

# Finite matrix tests on amalgams of the adjacent subgroups

In [C1938](Yin_C_A1938_v1.md#statement) local indicability of the adjacent subgroups in an exact product gives a rational factorization over those subgroups.
Here the two subgroups can be arbitrary.
We use only selected submatrices of a finite array over their amalgamated copies.
Either one such submatrix has noninteger rank or the middle term factors through the two subgroup algebras with both factors given by finite matrix inverses over the amalgam.
The copies can be chosen in advance from the two input supports and the subgroups.

I obtained the tests on 26 December 2026 UTC for Yin's [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For the exact periods of [C1922](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) the second outcome gives an injective integral matrix with divergent negative logarithm on the amalgam itself.
The logarithmic bound comes from comparing each individual factor in the two groups.
There is no assertion that the laws of their products agree across the groups.

## Statement

Take a discrete group \(\Gamma\) with left convolution, regular trace \(\tau\), summed matrix trace \(\mathrm t\) and affiliated rings \(U_H=L^0(\mathcal N(H))\) for subgroups \(H\).
Fix subgroups \(J,K\) and \(a,b\in\mathbb C\Gamma\) acting injectively.
Write \(Y=a^{-1}b\).
For \(t\in\Gamma\) consider the equation
\[
             Y v=w t,\qquad 0\ne v\in U_J,\quad 0\ne w\in U_K.       \tag{1}
\]
A solution does not have to consist of units.
The equation occurs in [C1938 (4)](Yin_C_A1938_v1.md#one-coefficient-of-the-other-two-factors) for the middle term of an exact product.
It is enough to test
\[
                    t\in(\operatorname{supp} a)^{-1}
                                   \operatorname{supp} b.           \tag{2}
\]
More precisely, if (1) holds, its double coset \(KtJ\) meets (2) and (1) holds for every member of that double coset.

### The array

For each candidate \(t\) put \(L=t^{-1}Kt\), \(D=J\cap L\), and write
\[
           b=\sum_{i=1}^{m} g_i b_i,\qquad
           a t=\sum_{j=1}^{p} h_j a'_j,
\]
on distinct left cosets of \(J,L\), respectively, with nonzero coefficients over the respective group rings.
Use one variable \(z_{ij}\) for each nonempty \(g_iJ\cap h_j L\), and choose any \(f_{ij}\in g_iJ\cap h_j L\) for that variable.
Write \(n\) for the number of these pairs, so \(1\le n\le mp\) for (2).
Put
\[
       \Omega=\mathop{*}_{D,\,1\le l\le n}(J_l *_D L_l)
\]
where the subscripts denote copies and all identified inclusions of \(D\) are the given ones.
Thus the two types of vertices are separate even if \(J=L\).
If \(\Gamma\) is torsion-free then so is \(\Omega\).

Use \(3n\) columns, the \(n\) shared variables \(z_{ij}\) and two additional variables \(v_l,w'_l\) per copy.
Take the \(n(m+p)\) rows
\[
 \begin{split}
         (b_i)_l v_l-\sum_j (g_i^{-1} f_{ij})_l z_{ij}&=0,\\
         (a'_j)_l w'_l-\sum_i (h_j^{-1} f_{ij})_l z_{ij}&=0,
                                  \qquad 1\le l\le n .                \tag{3}
 \end{split}
\]
The two rows use the copies of \(J,L\) in order, and the sums use only the indicated nonempty pairs.
Append the \(3n\) coordinate rows of the identity to make an array \(\mathcal A_t\).
The array has integral entries if \(a,b\) do and the sum of absolute coefficients of the entire array is at most
\[
                         n(\|a\|_1+\|b\|_1+2n+3).
\]
Here each intersection contributes just two single labels per copy.

### Rank and tail tests

Suppose (1) holds for this \(t\).
If **every submatrix** of \(\mathcal A_t\) has integer rank over \(\Omega\), there are units \(c\in U_J^\times\), \(d\in U_L^\times\) with
\[
                         Y=t\,d\,c^{-1}.                              \tag{4}
\]
Their images in \(J_1,L_1\) are entries of the inverse of one \(3n\)-row square submatrix \(M\).
Each inverse unit is an entry of the inverse of a square submatrix \(M_c\) or \(M_d\) obtained by changing one coordinate row of \(M\).
All three matrices act injectively.
Thus the factors in (4) are rational over the amalgam.
Their membership in the division closures of the separate vertex groups is not required.

For \(T\) an affiliated matrix put \(N_T(s)=\mathrm t\mathbf1_{(e^s,\infty)}(|T|)\).
The very same matrices satisfy, for all \(s\ge0\),
\[
 \begin{split}
            N_Y(2s)&\le N_{M^{-1}}(s)+N_{M_c^{-1}}(s),\\
            N_{Y^{-1}}(2s)&\le N_{M^{-1}}(s)+N_{M_d^{-1}}(s).           \tag{5}
 \end{split}
\]
If a submatrix instead gives a noninteger rank on a torsion-free \(\Omega\), it witnesses failure of A0001 there.

### Application to the periods

Suppose \(\Gamma\) is torsion-free, \(\alpha^2=\beta^3=\mathrm{id}\) are group automorphisms, and \(u\in\mathbb Z\Gamma\) acts injectively.
Assume
\[
       X=\alpha(u)^{-1}u\in U_H,\qquad
                \beta^2(X)\beta(X)X=8 .
\]
Use \(J=H\cap\beta^2 H,\ K=\beta J,\ a=2\alpha(u),\ b=u\).
For at least one of the candidates (2), either the noninteger rank outcome occurs or there is an injective integral matrix \(T=M\oplus M_c\) over \(\Omega\) with
\[
       \boxed{\quad
               \mathrm t\mathbf1_{(0,e^{-s})}(|T|)
                     \ge \frac{\log 2}{12(s+\log 2)}
                                      \qquad (s\ge0).\quad}           \tag{6}
\]
Its size is \(6n\le6|\operatorname{supp}u|^2\), and its coefficient sum is at most \(2n(3\|u\|_1+2n+3)\).
In particular its negative logarithmic integral diverges.
Both types of vertex groups are isomorphic to \(J\).
These conclusions do not require integer ranks on \(\Gamma\).
One can also take as vertex groups copies of \(B\cap\beta^2 A\) for the least coset \(A s_0=s_0 B\) carrying \(X\) as in [C1937](Yin_C_A1937_v1.md#the-least-coset), with the same bounds on sizes.

## Argument

### Necessity of a representative and of shared coefficients

For (1) write \(w'=t^{-1}wt\in U_L\).
Then \(bv=atw'\ne0\).
The calculation [C1938 (5)–(7)](Yin_C_A1938_v1.md#rational-solutions-of-a-linear-equation-on-two-subgroups) up to the imposition of division uses only the actual subgroup inclusions and the finite coset theorem.
It yields a nonzero column \(z\in U_D^n\) and
\[
                  b_i v=\sum_j g_i^{-1}f_{ij}z_{ij},\qquad
                  a'_j w'=\sum_i h_j^{-1}f_{ij}z_{ij}.                \tag{7}
\]
There is at least one nonempty pair.
Taking \(g\in\operatorname{supp}b\) and \(h\in\operatorname{supp}a\) representing such a pair gives \(gJ\cap hKt\ne\varnothing\).
Thus \(h^{-1}g\in KtJ\).
For \(r=k t j\) with \(k\in K,\ j\in J\), the pair \(v j,w k^{-1}\) solves the equation with \(r\).
Conversely (2) always gives at least one intersection by the common element \(g=h t\).

The copies in \(\Omega\) contain \(D\) with its given identifications and any subfamily generates the corresponding smaller amalgam.
Subgroups generated by two disjoint nonempty subfamilies intersect in \(D\), and more generally one intersects the sets of factors to intersect such subgroups, retaining \(D\) for the empty set.
These facts follow from reduced normal forms for an amalgam, or the [tree presentation in C399 v3](Yin_C_A0399_v3.md#classes-and-tree-actions).
For example choose representatives of the left \(D\)-cosets in every factor with identity representing \(D\).
In the unique expression with consecutive nonidentity representatives from distinct factors and a final element of \(D\), membership in the subgroup on a given subfamily is exactly that all representatives come from it.
A finite-order element fixes a vertex in the tree since the hull of its finite orbit is a finite tree and the action has no inversions.
This gives torsion-freeness in the asserted case.
Applying the actual inclusions in [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) sends (7) to all the equations (3) simultaneously with the same \(z\).
No multiplication of the two kinds of vertex coefficients has to be preserved in this step.

### The solution space on the shared coordinates

Continue under the integer rank hypothesis on the array.
Every \(b_i,a'_j\) in its own copy is a unit of the affiliated algebra.
Indeed a nonzero entry is a one-by-one submatrix of positive rank, hence has rank one.
Thus in (3) the shared coordinates determine all the other variables uniquely.

For a subset \(F\) of the \(n\) indices of copies, take just the equations on \(F\) with the \(n+2|F|\) columns used there, including all \(z\) columns.
Use right affiliated modules.
Let \(q_F\) be the projection onto the image of this kernel on the \(z\) coordinates.
By [the affiliated column convention of C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut), the module kernel is given by the kernel projection and the module image by the range projection.
These dimensions are traces and an injective module map preserves dimension by polar decomposition.
The coordinate map is injective, so
\[
            \mathrm t(q_F)=n+2|F|-\operatorname{rk}(\text{rows on }F)
                                  \quad\text{is an integer}.
\]
It is positive since \(z\ne0\) in (7).
Here \(q_\varnothing=I_n\).
For a nonempty \(F\), \(q_F\) belongs to the matrix algebra of the subgroup generated by its copies, since the kernel and then the support of its coordinate projection can be computed there.
Increasing \(F\) decreases \(q_F\), and permutations of the \(n\) pairs carry these projections into one another with their indices permuted.

Along the chain of the first \(l\) copies, \(0\le l\le n\), some consecutive projections coincide.
Indeed there are \(n\) steps from \(n\) to a positive integer and the trace is faithful.
Write \(l,l+1\) for such steps, with \(0\le l<n\).
If \(l=0\) the single-copy projections are all the identity.
Otherwise \(q_{\{1,\ldots,l+1\}}\) equals the projection of each \(l\)-element subfamily of these \(l+1\) pairs by permutation symmetry.
It belongs to the intersection of their group algebras, which is \(M_n(\mathcal N(D))\) by normal forms and Fourier restriction.
Denote the common projection by \(q\), also using \(q=I_n\) if \(l=0\).
Every permutation of the \(n\) pairs fixes \(q\) since it fixes \(D\).
Thus the projections of all subfamilies of size \(l+1\) equal \(q\).
A shared vector belonging to the image for each such subfamily satisfies the requirements in every copy at once, since the remaining variables are separate.
Consequently
\[
                   q_{\{1,\ldots,n\}}=q\in M_n(\mathcal N(D)),
                     \qquad 1\le r=\mathrm t(q)\le n.                \tag{8}
\]

### Selecting rows and one column of the inverse

The full matrix of (3) has kernel of dimension \(r\).
Select \(3n-r\) rows with the same kernel by retaining each successive row precisely when it lowers the dimension.
A drop is at most one by the dimension of the target of that row and is integral by the rank hypothesis on submatrices.
When the dimension does not drop the nested kernels coincide, by faithfulness.
Append \(r\) distinct coordinate rows of \(z\) in the same manner.
This reaches zero kernel since all the \(z\) coordinates together are injective on the original kernel.
The resulting square matrix \(M\) is invertible in the affiliated algebra by finiteness of the trace.
Row permutations to impose the indicated order do not affect the assertion, with the corresponding column permutation on the inverse.

On the shared image \(qU_\Omega^n\) the \(r\) selected coordinates give a bijection to \(U_\Omega^r\) by invertibility of \(M\).
The inverse of this map has entries in \(U_D\).
Indeed the coordinate matrix composed with \(q\) has right support \(q\) and full left support.
By (8) the inverse between supports is computed over \(D\) using polar decomposition and agrees with the ambient one.
Take the column of \(M^{-1}\) corresponding to the first of the appended rows.
It solves (3), with the prescribed \(r\) coordinates equal to the first coordinate vector.
Its shared column \(\zeta\) is a nonzero member of \(U_D^n\).

By the first equation of each type in (3), \(v_1,w'_1\) in this solution belong respectively to \(U_{J_1},U_{L_1}\), since each uses an inverse in that factor and the entries of \(\zeta\).
Transport them separately back to \(c\in U_J,\ d\in U_L\).
Both equations of (7) hold with \(c,d,\zeta\) in place of \(v,w',z\), since each type of equation is internal to one factor.
Summing gives
\[
                      b c=a t d=\sum_{i,j}f_{ij}\zeta_{ij}\ne0
\]
by independence on the distinct \(D\)-cosets as in C1938.
In particular the two inverse entries are nonzero.

Replace the first appended row of \(M\) by the coordinate of \(v_1\) or \(w'_1\), forming \(M_c\) or \(M_d\).
For example \(M_c M^{-1}\) is the identity with one row replaced.
Its diagonal entry in that row is precisely the nonzero \(v_1\) just found.
Clearing the other entries of this row using the remaining identity rows reduces the matrix to this entry and an identity block.
The rank of \(M_c\) is integral by hypothesis, so the entry has rank one.
Thus \(c\) is a unit and the corresponding entry of \(M_c^{-1}\) on the first shared coordinate prescribed by the old appended rows is its inverse in the first copy.
Indeed rescaling the old solution on the right by \(v_1^{-1}\) gives the solution with the new prescribed value one.
The same reasoning applies to \(d\).
This proves (4) and all the assertions about inverse entries.
The elementary pivot argument also shows that entries of an affiliated inverse of any full square submatrix here lie in the division closure of its coefficient ring.
At each step a nonzero scalar entry of a remaining Schur complement has rank one, by taking the submatrix formed from the earlier pivots and this entry's row and column.
Reduction to the Schur complement subtracts the number of earlier pivots from its integral rank.
An invertible remaining square matrix has some nonzero entry, so the process terminates.

### Comparing the tails

In a finite tracial algebra the singular trace of a product above \(e^{2s}\) is at most the sum of those of the two factors above \(e^s\).
Indeed restrict the input to the low subspace through \(e^s\) of the right factor and impose that its image lie in the low subspace through \(e^s\) of the left factor.
This second requirement costs at most the trace of the high projection of the left factor, by applying that projection to the right factor on the first subspace and using polar decomposition.
The product has norm at most \(e^{2s}\) on what remains, so this subspace meets the strict high subspace only in zero.
The same reasoning bounds the high trace of a single entry at any threshold by the high trace of the whole matrix at that threshold, since the coordinate inclusion and projection are contractions.

By the subgroup trace property the factors \(d,c^{-1}\) in (4), separately, have the same laws for their moduli as the corresponding entries of \(M^{-1},M_c^{-1}\) over \(\Omega\).
Combining these two comparisons gives the first line of (5), since \(t\) is unitary.
The inverse product uses \(c,d^{-1}\) and gives the second line.
This proves (5) without a trace comparison on words mixing the two copies.

### Periodic products and the least coset

By the [cyclic choice of C1938](Yin_C_A1938_v1.md#the-two-periods), \(Y=X/2\) satisfies (1) for the stated \(J,K\) and some \(t\).
Pass to (2).
If there is no noninteger rank among the submatrices of this array, use (5).
By [C1922 (3)](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost),
\[
            N_Y(2s)=N_X(2s+\log 2)\ge\frac{\log 2}{12(s+\log 2)} .
\]
For a square affiliated unit the high tail of its inverse equals the low tail strictly below the reciprocal threshold, with zero omitted, by polar decomposition.
This proves (6).
The size and coefficient bounds follow from the array and the sizes of the two supports, unchanged by the nonzero multipliers and group automorphisms.

For the last assertion of the statement take [the three-letter extension in C1937](Yin_C_A1937_v1.md#exact-intersections) with translated numerator \(u a_0\), where \(a_0\) denotes its first new free generator.
Its least supporting subgroup \(H'\) for the new ratio satisfies
\[
             H'\cap\beta^2 H'=a_0^{-1}(B\cap\beta^2 A)a_0.
\]
Use that subgroup as \(H\) in the preceding argument, on the extension.
The translated numerator has unchanged coefficient sum and support size and both vertex groups are isomorphic to the asserted intersection.
This step uses no reduction of the numerator inside \(H'\).
By [C1938](Yin_C_A1938_v1.md#the-two-periods) the group \(B\cap\beta^2 A\) cannot be locally indicable, without any ambient rank assumption.

The argument gives a finite collection of matrices once the representatives and intersection witnesses are chosen.
It does not assert an algorithm for finding those representatives in a presented group.
If both subgroups in (1) are the whole ambient group, there is only one shared coordinate and the amalgam can be the original group.
Consequently this transfer alone does not exclude the exact periods or settle either Task.

## Current assessment

[Selected decision](#decision-reviewed-amalgam-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:28 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite candidates, rank alternative, factorization by inverse entries, singular tail inequalities and the periodic tests on two kinds of amalgam. |
| argument | [Argument](#argument) | Coset equations, simultaneous copies, dimension stabilization, row selection and replacement, and the singular thresholds in both groups. |
| dependency | [C1938](Yin_C_A1938_v1.md#decision-reviewed-middle-fraction) | An affiliated solution of the two-subgroup equation and the finite intersection coordinates before the division hypotheses. Also the exclusion of local indicability. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentation and normal forms for the common subgroup in the amalgam. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, inverses, traces and independence over cosets. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated column images, intersections and their dimensions. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations and high logarithmic tail for the same numerator. |
| dependency | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Three-letter extension, translate preserving the support size, and the exact smaller intersection. |

### Decision reviewed-amalgam-tests

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:33 |
| status | proved |
| reason | I accept the finite matrix alternative, the recovery inside the two respective subgroup algebras and the transfer of both singular tails. The exact periodic hypothesis is essential in the application, and there is no comparison of the two product laws across groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite candidates, rank alternative, factorization by inverse entries, singular tail inequalities and the periodic tests on two kinds of amalgam. |
| argument | [Argument](#argument) | Coset equations, simultaneous copies, dimension stabilization, row selection and replacement, and the singular thresholds in both groups. |
| dependency | [C1938](Yin_C_A1938_v1.md#decision-reviewed-middle-fraction) | An affiliated solution of the two-subgroup equation and the finite intersection coordinates before the division hypotheses. Also the exclusion of local indicability. |
| dependency | [C399 v3](Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentation and normal forms for the common subgroup in the amalgam. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, inverses, traces and independence over cosets. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated column images, intersections and their dimensions. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations and high logarithmic tail for the same numerator. |
| dependency | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Three-letter extension, translate preserving the support size, and the exact smaller intersection. |
| review | [R1906](../audits/reviews/Yin_R_A1906_v1.md#finding) | Independent check of all conclusions, the stabilization on the common coordinates, every inverse entry used, the trace conventions and the direct inputs. |
