---
author: Yin
---

# An isolated color at a site with small diagonal

A vertex without a variable edge of one color need not have an exceptional diagonal.
We distinguish these two events in the [bounded free inverse problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The following deterministic result allows the low-degree sites to include sites with no neighbor in one color.
The key point is a parity test on the equations remaining at the border.

<a id="statement"></a>
## Sampling the coefficients from a fixed array of possibilities

Fix \(D,B_1,\ldots,B_g\) of order \(q\) as in the [common set for attachments](Yin_C_F0602_v1.md#attachments).
Use the same core \(C\) of \(m\) sites, same fixed graph constants and same connectivity and overlap requirements.
The entries at variable positions have independent infinite sets of possible scalar values, with the opposite values given by conjugation.
Throughout the proof an identity on these sets means an identity on their whole Cartesian product.
For the diagonal blocks write \(D_l\in D+\operatorname{span}_{\mathbb C}\{B_j\}\).
If \(q\) is odd assume there is no nonzero \(S_0\) with
\[
        S_0D\text{ alternating},\qquad (S_0B_j)^{\mathsf T}
                    =\epsilon_j S_0B_j,\quad \epsilon_j\in\{-1,1\}
                               \quad(1\le j\le g).                     \tag{1}
\]
All transposes and bilinear pairings below are over \(\mathbb C\), without conjugation.

Use \(t\) additional sites \(Z\), where \(1\le t\le m^{1/6}\), and prescribe one color \(j_i\) at each \(i\in Z\).
Fix a subset \(I\subseteq Z\).
Fix all the blocks \(H\) on \(Z\times Z\) and fixed default crossing blocks \(F^\circ,G^\circ\) in the two directions.
All these data use the same coefficient spaces as in the attachment result.
At an incident variable position the actual scalar replaces the corresponding default scalar, reflecting by conjugation, and the difference from the default in the other orientation is the conjugate difference.
In particular the defaults of a variable position must be reflected.
Other positions retain their defaults.

There is a fixed \(\eta>0\) for which the following suffices at all large \(m\).

* On \(I\), \(\|H_{II}-\operatorname{diag}_{i\in I}D\|\le\eta\) in operator norm.
  The condition is vacuous for \(I=\varnothing\).
* At some choice of core values, write \(M_C\) for the corresponding core matrix.
  There is a set \(A\subseteq C\), \(|A|\ge m/3\), with
\[
              \|D_l-D\|\le\eta\quad(l\in A),\qquad
                    \|(M_C)_{AA}\|_{\rm HS}\le m^{3/4}.                \tag{2}
\]
  Use the unnormalized Hilbert–Schmidt norm.
* Each site \(i\in I\) has **no** variable edge of color \(j_i\) into the core.
  Every other site in \(Z\) has such an edge.
  Require that all the variable edges from \(Z\) into the core, counting every color, have distinct core endpoints.
* Use the lists of the attachment result, with a designated neighbor \(v_i\) in color \(j_i\) only for \(i\in Z\setminus I\).
  Put \(V=\{v_i:i\in Z\setminus I\}\), with the same bound of one neighbor in \(V\) per core vertex and color.
  Each of the three additional disjoint lists chooses one neighbor outside \(V\) in every color except \(j_i\) for each \(i\in Z\), and in every color for each vertex of \(V\).
  Use the [graph hypotheses for infinite sets at a border](Yin_C_F0602_v1.md#statement) on \(C\setminus V\) with each additional list as pivot set, and the [affine graph hypotheses](Yin_C_F0601_v1.md#statement) on \(C\) with the designated neighbors and the first list's choices at \(Z\) as pivot set.
  These graph requirements are taken with the respective site counts and fixed constants just as in the attachment result.
  Lists without any required choices may be empty.

Then there is a subset \(D_0\) of the core of size at most \((8q+2)t\) such that **every** permitted attachment with identically zero determinant has a variable edge from \(Z\) into \(D_0\).
The set is common to the attachments for the given fixed data, including the default values, designated colors and \(I\).
It need not meet any neighborhood when there is no such identity.

<a id="argument"></a>
## A uniform rank test at the missing colors

Write
\[
       U_i=\bigcap_{j\ne j_i}\ker B_j,\qquad
       U_i'=\bigcap_{j\ne j_i}\ker B_j^{\mathsf T}
                            \quad(i\in I).
\]
The drift \(D\) is injective on \(U_i\), and \(D^{\mathsf T}\) on \(U_i'\).
For \(q>1\), a nonzero vector in either kernel would violate [strict expansion on a line](Yin_C_F0424_v1.md#statement) or its [transpose version](Yin_C_F0424_v1.md#pairs), since only one noise could then act.
For \(q=1\) these subspaces are zero unless \(g=1\), when \(D=0\) would give (1).
An empty intersection is the whole space.
There are finitely many missing colors, so for small fixed \(\eta\), \(H_{II}\) is injective on \(\bigoplus_{i\in I}U_i\) and \(H_{II}^{\mathsf T}\) on \(\bigoplus_{i\in I}U_i'\), uniformly in \(|I|\).
This follows from the minimum of the positive lower norms on the nonempty unit spheres and the operator norm bound in the hypothesis.

Use the [two orientations of the pivot test](Yin_C_F0602_v1.md#pairing) with border \(Z\cup V\).
First the within-border matrix on these sites must be injective on the subspace supported at \(Z\) in \(\bigoplus_{i\in Z}\bigcap_{j\ne j_i}\ker B_j\), and similarly after transpose.
For each nonisolated \(i\) the designated coefficient in the row at \(v_i\) tests \(B_{j_i}\), injective on the indicated subspace at \(i\).
Scale these coefficients by a common large number and divide the rows at \(V\) by that number.
In the limit they force the coordinates at \(Z\setminus I\) to vanish.
The remaining rows at \(I\) then test exactly \(H_{II}\) on the remaining subspace.
The transpose uses the conjugate variables and the transpose test just proved.
Hence full column minors in these two tests can be required simultaneously on the actual sets by conjugating the second minor and using nonvanishing of the product of two polynomials in the same oriented variables.
Fix the other entries of this enlarged border before making this choice.

The rest of the two rank tests on the three additional lists now follow by the same scaling of the selected rows as in the cited proof.
The leading observations kill all coordinates on \(V\) and test all but the designated color at each site of \(Z\).
Using the nonzero minors in all the lists simultaneously permits projection onto each one or two regular sites in both orientations.
Indeed after omitting these sites at least one full list is left.
The [infinite product conclusion](Yin_C_F0602_v1.md#statement) therefore supplies lines and a family on \(C\setminus V\) with symmetric part of rank at most \(4qt\) whenever the full determinant vanishes identically.
This includes \(V=\varnothing\), since then the entire missing-color test uses \(H_{II}\).

<a id="family"></a>
## A common regular family

In the collection of all such identities, if \(V\ne\varnothing\) and there are no three pairwise disjoint choices of \(V\), the union of a maximal disjoint subcollection meets every such \(V\) and has size at most \(2t\).
Here \(V\) has the same size \(t-|I|\) for all choices.
Otherwise assume there is an identity, using the whole core conclusion already if \(V=\varnothing\).
In the other case apply the [overlap argument](Yin_C_F0602_v1.md#overlap) on three disjoint choices.
Every variable edge then belongs to a regular set and the families agree on overlaps up to a common normalization.
This gives lines on the core and a nonzero complex block diagonal \(S=\operatorname{diag}_{l\in C}S_l\) satisfying all their variable equations, with
\[
                 K=S M_C+M_C^{\mathsf T}S^{\mathsf T},\qquad
                 \operatorname{rank} K\le6qt.                          \tag{3}
\]
The matrix \(K\) is independent of the actual choices on those lines.
In particular (2) may be used for it.
The family is fixed from now on.

Choose one reference site \(l_0\) and write \(S_0=S_{l_0}\), normalized to Hilbert–Schmidt norm one.
By [even and odd walks and small-rank comparison](Yin_C_F0601_v1.md#gradient) all products satisfy
\[
        S_lB_j=\lambda_{lj} S_0 B_j,\qquad
        |\lambda_{lj}|=1,\qquad (S_0B_j)^{\mathsf T}=\epsilon_j S_0 B_j. \tag{4}
\]
The unit moduli follow from Hermitian reflection on each line and the transpose signs are fixed per color.
Some \(S_l\) is invertible by the rank bound and that comparison.
In fact all are invertible, since \(\operatorname{im}S_l=\sum_j\operatorname{im}S_l B_j\) is the same at every site.
The norms \(\|S_l\|\) are bounded above and bounded away from zero uniformly, since the norm of the tuple \((S_lB_j)_j\) in the sum of squared Hilbert–Schmidt norms is constant and right multiplication by the list of noises is injective.

Choose the reference site to be one in \(A\) where the diagonal block of \(K\) has small norm.
Indeed for any initial normalization,
\[
   \sum_{l\in A}\|K_{ll}\|_{\rm HS}
       \le \sqrt{\operatorname{rank}K}\,\|K_{AA}\|_{\rm HS}
       \le C \sqrt t\, m^{3/4}=o(m).
\]
The first inequality follows by pairing \(K_{AA}\) with a block diagonal contraction attaining the sum, using normalized blocks in the Hilbert–Schmidt pairing and then the singular value bound on the trace norm.
Renormalizing at a minimizing site costs a bounded factor.
Thus \(\|S_0 D+(S_0D)^{\mathsf T}\|\le 2\eta+o(1)\).
Any limit as \(\eta\downarrow0,\ m\to\infty\), with fixed signs on a subsequence, is nonzero and satisfies (1).
It is invertible by the kernel argument for [zero defect](Yin_C_F0598_v1.md#uniqueness), since every coefficient sends \(\ker S_0^{\mathsf T}\) into \(\ker S_0\) at the limit.

Consequently for small fixed \(\eta\) and all large \(m\) this case is impossible for odd \(q\).
For even \(q\) it requires even rank of \(D\), by alternation at the limit.
We also have a uniform inverse bound on \(S_0\) in the remaining case by the same compactness argument.
All \(S_l^{-1}\) have a common bound as well.
Indeed (4) makes \(\sum_j(S_l B_j)(S_lB_j)^*\) independent of \(l\) and \(\sum_j B_j B_j^*\) is positive definite.
We may henceforth take \(q\) even with \(f_0=\dim\ker D\) even and these two-sided bounds fixed.

<a id="core"></a>
## Using the same default coefficients for every choice

Choose \(D_0\) to be the sites of a basis of coordinate columns in the stacked matrix
\[
                          \begin{pmatrix}
                              K\\G^\circ\\(S F^\circ)^{\mathsf T}
                          \end{pmatrix}.
\]
It has at most \(8qt\) sites.
Suppose there is a permitted identically singular attachment whose variable edges from \(Z\) all avoid \(D_0\).
Use the full core as the regular sites and \(Z\) as the border.
Fix the incident values so that all variable scalars differ from their defaults and both full rank hypotheses of the [bordered affine result](Yin_C_F0601_v1.md#statement) hold on the indicated pivot sites.
Indeed scaling the choices at \(Z\) simultaneously tests every color at \(Z\setminus I\) and every available color at \(I\).
The remaining subspaces at \(I\) are covered by the injectivity tests with \(H_{II}\) proved above.
The same nonzero polynomial argument works after excluding one value in each infinite set.
Write \(F,G\) for the crossing blocks now obtained.

The determinant identity extends to the full core lines by separate polynomial restriction.
The family in (3) meets the second alternative of the bordered result.
Hence the generic nullity on the core variables equals one, and for this \(S\) by uniqueness,
\[
             x^{\mathsf T}K x'+ x^{\mathsf T}S F y'
                       +(x')^{\mathsf T}S F y=0
       \quad\text{if }Gx+Hy=Gx'+Hy'=0.                               \tag{5}
\]
Put \(f=\dim\ker H\).
We claim \(qm-f\) is odd.
Indeed put \(X=\{x:Gx\in\operatorname{im}H\}\), of dimension \(qm-f\) by the full row rank.
Taking \(x=0\) in (5) gives \(S F(\ker H)\subset X^\perp\).
This is equality by the column rank on \(\ker H\), invertibility of \(S\) and dimensions.
Lift each \(x\in X\) linearly to a pair \(x,y(x)\) with \(Gx+Hy(x)=0\).
Then
\[
                   (x',x)\longmapsto
                       (x')^{\mathsf T} S (M_C x+F y(x))
\]
on \(X\) is alternating by (5), also with the core variables free over their function field.
Its kernel is the first projection of the full kernel, because a vector on the right giving zero against \(X\) has \(S(M_C x+F y(x))\in S F(\ker H)\) and can be corrected by changing \(y(x)\) in \(\ker H\).
The projection is injective by the column rank on \(\ker H\).
Thus the alternating form has nullity one, proving the claim by even rank.
In particular \(f\) must be odd.

<a id="equations"></a>
## Varying a vector at the chosen neighbors

For \(i\in Z\) let \(\mathcal J_i\) be all colors at \(i\notin I\), and all but \(j_i\) at \(i\in I\).
Use the selected sites at \(Z\) in the preceding pivot test, writing \(l(i,j)\) for the selected site for \(j\in\mathcal J_i\).
Denote the corresponding nonzero coefficient difference from the default in \(G\) by \(d_{ij}\), with \(\bar d_{ij}\) in \(F\).
Put \(\Gamma_i=\bigoplus_{j\in\mathcal J_i}\mathbb C^q\), \(\Gamma=\bigoplus_{i\in Z}\Gamma_i\).
For \(u\in\Gamma\) choose a regular vector with
\[
                        x_{l(i,j)}=u_{ij}/d_{ij}.
\]
All other coordinates outside \(D_0\) are set to zero.
Use \(D_0\) to correct this vector linearly to have
\(Kx=G^\circ x=(S F^\circ)^{\mathsf T}x=0\), possible by the column basis choice.
Every selected endpoint is used by only one variable position, and no variable position meets \(D_0\).
Thus the two nonconstant parts give exactly
\[
                    Gx=L u,\qquad x^{\mathsf T} S F y=u^{\mathsf T}J y,
\]
where \(L=\bigoplus_i L_i,\ J=\bigoplus_i J_i\), and
\[
       L_i u_i=\sum_{j\in\mathcal J_i} B_j u_{ij},\qquad
       (J_i y_i)_j=\frac{\bar d_{ij}}{d_{ij}}S_{l(i,j)} B_j y_i .
\]
In particular (5) gives
\[
              u^{\mathsf T} J y'+(u')^{\mathsf T}J y=0
               \quad\text{if } L u+H y=L u'+H y'=0 .                 \tag{6}
\]
This test uses only the changed coefficients, even when the default parts have large rank or norm.

<a id="parity"></a>
## Parity for a growing set of isolated sites

At each \(i\notin I\), \(L_i\) is onto and \(J_i\) injective.
Choose a complex matrix \(P_i:\mathbb C^q\to\Gamma_i\) such that \(L_iP_i\) and \(P_i^{\mathsf T}J_i\) are both invertible.
Each individual condition is a nonzero determinant polynomial in the same complex entries, so their product is nonzero somewhere.

For \(i\in I\), \(\operatorname{im}L_i+\operatorname{im}D=\mathbb C^q\) and \(J_i\) is injective on \(\ker D\).
Indeed the first follows by the transpose test on \(U_i'\) and the second from the test on \(U_i\), since all \(S_l\) are invertible.
Choose \(P_i:\mathbb C^{f_0}\to\Gamma_i\) so that \(L_iP_i\) maps onto a complement of \(\operatorname{im}D\) and \(P_i^{\mathsf T}J_i\) is invertible on \(\ker D\) onto \(\mathbb C^{f_0}\).
Again these are two nonzero determinant tests, applying the quotient by \(\operatorname{im}D\) in the first.
Together the two conditions make
\[
                       \begin{pmatrix}
                            D& L_iP_i\\ P_i^{\mathsf T}J_i &0
                       \end{pmatrix}                                  \tag{7}
\]
invertible, as one sees first modulo \(\operatorname{im}D\) and then on \(\ker D\).
The inverses here may be bounded uniformly in every remaining choice.
There are finitely many missing colors and the matrices \(J_i\) belong to a compact family obtained by allowing every phase of modulus one and site matrices with the stated norm and inverse bounds.
Every member still has the same kernel \(U_i\) for the given missing color.
A choice of \(P_i\) continues to work with bounded inverse of (7) on a neighborhood.
A finite cover gives the uniform bound.
Use the empty columns and rows when \(f_0=0\).

Set \(P=\bigoplus_i P_i\) with domain of dimension
\(d=q|Z\setminus I|+f_0|I|\), which is even.
In the linear map
\[
                 (y,v)\longmapsto
                       (Hy+LP v,\ P^{\mathsf T}J y)                   \tag{8}
\]
the kernel is zero.
Indeed the second equation first forces \(y_i=0\) on \(Z\setminus I\).
On \(I\) the equations now use the direct sum of (7) with the upper left entry changed to \(H_{II}\) in the combined matrix.
Taking \(\eta\) smaller than the reciprocal of the uniform inverse bound proves invertibility there by the geometric series.
This also forces \(v_i=0\) on \(I\), and the remaining first equations give \(v_i=0\) elsewhere.
This proof uses no bound on the other blocks of \(H\).
All reductions of \(\eta\) depend only on the fixed data of the tuple and graph constants.

The map (8) is square and thus invertible.
On \(Hy+LPv=0\) use the second output \(a=P^{\mathsf T}J y\) as arbitrary coordinates of dimension \(d\).
Write \(v=T a\).
By (6) with \(u=Pv\) the matrix \(T\) is alternating.
Its kernel corresponds exactly to the solutions \(v=0,\ Hy=0\), so \(\dim\ker T=f\).
Since \(d\) and the rank of \(T\) are even, \(f\) is even.
This contradicts the odd nullity deduced from (5) and proves the common set assertion.

## Current assessment

[Selected decision](#decision-isolated-reviewed)

## Assessment history

### Decision isolated-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:17 |
| status | open |
| reason | The constrained alternating form gives a parity test on the core and another one on the missing directions of the border. The uniformity of the two tests and the common set conclusion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Missing colors](#statement) | Common set for all attachments with the given defaults, distinct incident endpoints, missing colors, graph assumptions and small entries at the indicated sites. |
| argument | [Uniform rank](#argument) | Whole proof starting from injectivity on the missing directions and the enlarged border. |
| support | [Family](#family) | Overlaps, uniform conditioning, signs and exclusion at the limiting drift. |
| support | [Core form](#core) | Column basis, known regular family and odd nullity of the border from the restricted form. |
| support | [Defaults](#equations) | Simultaneous cancellation of the constant crossing terms and the projected linear equations. |
| support | [Parity](#parity) | Choice of simultaneous maps, uniform bound on the isolated submatrix and the even nullity test. |
| support | [bounded free inverse problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation in the bounded free tier. |
| dependency | [common set for attachments](Yin_C_F0602_v1.md#attachments) | Core and attachment conventions. |
| dependency | [infinite product conclusion](Yin_C_F0602_v1.md#statement) | Graph hypotheses with extra deletion budget and result for infinite sets at a border. |
| dependency | [bordered affine result](Yin_C_F0601_v1.md#statement) | Pivot conditions, constrained alternating identity, generic nullity and the second recovery alternative. |
| dependency | [strict expansion on a line](Yin_C_F0424_v1.md#statement) | Definition and use on a missing-color line. |
| dependency | [transpose version](Yin_C_F0424_v1.md#pairs) | Duality and noise image and kernel tests. |
| dependency | [two orientations of the pivot test](Yin_C_F0602_v1.md#pairing) | Simultaneous choices by polynomials in one orientation. |
| dependency | [overlap argument](Yin_C_F0602_v1.md#overlap) | Gluing and rank cost of restoring deleted rows and columns. |
| dependency | [even and odd walks and small-rank comparison](Yin_C_F0601_v1.md#gradient) | Connected colors, products, transpose signs and small-rank uniqueness. |
| dependency | [zero defect](Yin_C_F0598_v1.md#uniqueness) | Kernel test for an alternating product at the unshifted drift. |

### Decision isolated-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:25 |
| status | proved |
| reason | The independent examination verifies the rank conditions, common default correction and uniform bounds when a color is missing. Both parity tests concern the same nullity, including empty lists and zero-dimensional components. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Missing colors](#statement) | Common set for all attachments with the given defaults, distinct incident endpoints, missing colors, graph assumptions and small entries at the indicated sites. |
| argument | [Uniform rank](#argument) | Whole proof starting from injectivity on the missing directions and the enlarged border. |
| support | [Family](#family) | Overlaps, uniform conditioning, signs and exclusion at the limiting drift. |
| support | [Core form](#core) | Column basis, known regular family and odd nullity of the border from the restricted form. |
| support | [Defaults](#equations) | Simultaneous cancellation of the constant crossing terms and the projected linear equations. |
| support | [Parity](#parity) | Choice of simultaneous maps, uniform bound on the isolated submatrix and the even nullity test. |
| support | [bounded free inverse problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation in the bounded free tier. |
| dependency | [common set for attachments](Yin_C_F0602_v1.md#attachments) | Core and attachment conventions. |
| dependency | [infinite product conclusion](Yin_C_F0602_v1.md#statement) | Graph hypotheses with extra deletion budget and result for infinite sets at a border. |
| dependency | [bordered affine result](Yin_C_F0601_v1.md#statement) | Pivot conditions, constrained alternating identity, generic nullity and the second recovery alternative. |
| dependency | [strict expansion on a line](Yin_C_F0424_v1.md#statement) | Definition and use on a missing-color line. |
| dependency | [transpose version](Yin_C_F0424_v1.md#pairs) | Duality and noise image and kernel tests. |
| dependency | [two orientations of the pivot test](Yin_C_F0602_v1.md#pairing) | Simultaneous choices by polynomials in one orientation. |
| dependency | [overlap argument](Yin_C_F0602_v1.md#overlap) | Gluing and rank cost of restoring deleted rows and columns. |
| dependency | [even and odd walks and small-rank comparison](Yin_C_F0601_v1.md#gradient) | Connected colors, products, transpose signs and small-rank uniqueness. |
| dependency | [zero defect](Yin_C_F0598_v1.md#uniqueness) | Kernel test for an alternating product at the unshifted drift. |
| review | [Independent review](../audits/reviews/Yin_R_F0609_v1.md#finding) | Isolated colors with small diagonals, uniform pivot maps and the two parity tests at a growing border. |
