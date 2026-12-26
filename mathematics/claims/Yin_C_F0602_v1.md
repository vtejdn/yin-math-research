---
author: Yin
---

# Atomless edges and a set of vertices with few neighbors

The [summability question for a denominator](../tasks/Yin_T_F0012_v4.md#axis-b-operators) leads to graphs where a vertex may have a single neighbor of one color.
We use two observations.
An infinite support is detectable even after imposing the constraints from a small border.
Also, conditional on the edges away from the exceptional vertices, all obstructing choices of their neighborhoods must meet a common small set unless an alternating form of odd order can occur.

<a id="statement"></a>
## Infinite products at a border

Use the matrices and hypotheses of the [bordered affine result](Yin_C_F0601_v1.md#statement), including its notation for the regular graph, the parts, the border \(F,G,H\), \(P_0\), \(X=\{x:Gx\in\operatorname{im}H\}\), \(h,L,\tau,\beta,\delta,k\) and the matrix \(N\).
At each present position \(e=(\{i,l\},j)\), \(i<l\), replace the two affine increments by \(w_e B_j,\bar w_e B_j\) with \(w_e\) ranging over an arbitrary infinite \(A_e\subset\mathbb C\), independently over positions.
Assume the following further conditions.

* The spaces \(X\) and \(\{z:F^{\mathsf T}z\in\operatorname{im}H^{\mathsf T}\}\) project onto each one or two regular sites.
* For a fixed integer \(a_*\) every vertex has at most \(a_*\) neighbors in \(P_0\) in each color.
  For a fixed integer
\[
           b>\max\{32q/\beta,\ 32(q+1),\ 2q+24h+2a_*\}
\]
  the graph hypotheses, including expansion outside \(P_0\), continue to hold after any deletion of at most \(b\) edges per vertex and color.

If the determinant is zero on this product at sufficiently large \(n\), then every \(A_e\) lies on a real affine line.
On the full lines a nonzero complex block diagonal family \(S=\operatorname{diag}(S_i)\) satisfies the edge equations of the bordered result and
\[
         x_1^{\mathsf T}S(M x_2+F y_2)+x_2^{\mathsf T}S(M x_1+F y_1)=0
                   \quad\text{for } Gx_i+Hy_i=0,\quad i=1,2.          \tag{1}
\]
Here \(M\) is the regular matrix including the variable entries.
The family is unique up to scalar, all \(S_iB_j\ne0\), and \(SM+M^{\mathsf T}S^{\mathsf T}\) has rank at most \(2s\) with \(s\) the border order.
The second conclusion of this Claim is the [common set for possible attachments](#attachments) below.

<a id="argument"></a>
## The affine columns in the presence of the border

Use independent pairs of holomorphic germs \(w_e(t_e),v_e(t_e)\), both nonconstant, as in the [analytic reduction](Yin_C_F0600_v1.md#argument).
Suppose the determinant vanishes identically.
A curved position means one with \(v'_e/w'_e\) nonconstant.
Induct on their number, with the case of no such positions given by univariate restriction and the bordered result.
Use the [constant pivot elimination](Yin_C_F0601_v1.md#argument) and generic first projections \(x,z\) of right and left kernel vectors with their separate free coordinates.
Over the fraction field of convergent germs and those coordinates all nonzero minors needed for a finite collection of rank tests can be preserved by one specialization.

At either endpoint \(i\) of a curved position in color \(j\) we still have \(B_j x_i\ne0\) and \(B_j^{\mathsf T}z_i\ne0\).
Indeed the [restriction of the full domain](Yin_C_F0600_v1.md#marks) to \(B_j x_i=0\) removes one orientation even with the constant border present.
The maximal column minors on this domain would vanish identically, permitting arbitrary affine replacement at that position.
With a curved pair remaining this contradicts induction.
With none, [nullity one and the constant relation test](Yin_C_F0601_v1.md#relations) put \(X\) in that proper constraint, contradicting its projection onto site \(i\).
The transpose has the same graph and pivot set, the other projection hypothesis and a [strictly expanding tuple](Yin_C_F0424_v1.md#pairs), giving the other assertion.

Let \(r\) be the generic nullity, \(f=\dim\ker H\), \(A_x\,dt=(dM)x\), and \(A_{\rm lin}\) its columns for the noncurved positions.
Let \(c,c_{\rm lin}\) be the respective dimensions of the transpose kernels.
Use primes to denote the dimensions after intersecting each kernel with \(\ker F_0^{\mathsf T}\), in the notation of the pivot elimination.
The [first count with the border](Yin_C_F0601_v1.md#first) gives
\[
       a_0=qn-f-\operatorname{rank}dx=c'-r,\qquad
                    0\le a_0\le c<\beta n/4 .
\]
Here only the disjoint bases part of that count is used, valid with the nonzero derivative multipliers.
Choose a set \(J_1\) of sites outside \(P_0\) with all their differential rows independent, missing at most \(a_0\) of those sites.
Its coordinates in \(x\) are algebraically independent by differentiation of a relation of least degree.

For each curved edge \(i,l\) of color \(j\), the two pairings \(z_i^{\mathsf T}B_j x_l,\ z_l^{\mathsf T}B_j x_i\) vanish together by the left kernel equations on \(A_x\).
Call the position active if both are nonzero and inactive otherwise.
For the set \(T\) of active positions the [slope argument](Yin_C_F0600_v1.md#count) still gives
\[
 |T|+qn-f-c_{\rm lin}'+r
    \le\operatorname{rank}d(x,t_T)
    \le\operatorname{rank}d(x,z)\le qn-f+c_{\rm lin}.
\]
Indeed the variations of just the affine parameters and the free right coordinates give rank \(qn-f-c_{\rm lin}'+r\) for \(dx\) by the quotient image calculation.
For the upper bound \(x\in X\) and the affine equations determine \(z\) rationally from \(x\) and \(c_{\rm lin}\) free entries.
Thus \(|T|\le 2c_{\rm lin}\).
No dimension of the border remains in this inequality.

At each vertex and in each color at most \(q-1\) inactive neighbors lie in \(J_1\), by the nonzero row at the endpoint and independence there.
Let \(A\) consist of all vertices with more than \(b/2\) incident active positions over the colors.
Then \(|A|\le8c_{\rm lin}/b\le8qn/b\).
Delete inactive edges internal to \(J_1\) and active edges between vertices outside \(A\), costing at most \(q-1+b/2\) per vertex per color.
The remaining edges within \(J_0=J_1\setminus A\) are affine.
At most \(p=a_0+|A|<\beta n\) sites outside \(P_0\) are missing from \(J_0\).

Use [the specialization count outside \(P_0\)](Yin_C_F0601_v1.md#first) on \(J_0\).
The dimension on \(J_0\) for the affine transpose kernel is at most \(h(1+2p/(L-1))\).
Outside \(J_0\cup A\), a vertex with fewer than \(q\) affine neighbors in \(J_0\) in a color has at most \(2q-2\) remaining neighbors there in that color.
The set of \(l\) such vertices has size at most \(|P_0|+p<\beta n\).
Expansion outside \(P_0\) gives \(Ll\le p+(2q-2)l\).
As in the slope argument this yields
\[
     c_{\rm lin}\le h+
       \left(\frac{2h}{L-1}+\frac{qg}{L-2q+2}\right)p+q|A|
          \le h+\frac{c_{\rm lin}}2+\frac{8(q+1)c_{\rm lin}}b .
\]
Hence \(c_{\rm lin}\le4h\), \(a_0\le4h\) and \(|T|\le8h\).
Return to the original graph and delete all curved positions.
The cost per vertex and color is at most \(q-1+a_0+a_*+|T|\le b\), since even the inactive neighbors in \(P_0\) are limited.

For all frozen values of the curved parameters, the affine conclusion gives (1).
The variable equations on the remaining lines are common to all these choices.
The symmetric part for any fixed choice of the constant matrix has rank at most \(2s\) for its own solution.
For any two choices it suffices to vary just one curved position at a time.
The solutions then have rank bounds at most \(2s+4q\) for the same constant matrix, since changing two blocks changes the rank of the symmetric part by at most \(4q\).
By [small-rank uniqueness](Yin_C_F0601_v1.md#gradient) they are proportional.
Keeping a common nonzero solution, subtract (1) at two choices and project \(X\) onto the two endpoints.
This forces the difference of the regular increments multiplied by \(S\) to be alternating.
Since \(S_l B_j\ne0\), varying the curved pair now forces a constant derivative ratio, a contradiction.

Finally use the [substitution of branches](Yin_C_F0597_v1.md#sets) preserving identities on arbitrary infinite sets.
This gives a line with an infinite subset at every position.
Fix one original point, leaving the other lines variable.
The same comparison after one deletion forces its difference from a point on the line to satisfy the alternating equation in the two blocks.
A nonzero scalar entry of \((S_lB_j)^{\mathsf T}\) makes the real affine equation nontrivial, so its solution set containing the line is that line itself.
This proves the first conclusion.

<a id="attachments"></a>
## A common exceptional set for attachments to a fixed graph

Here is a deterministic application.
Keep \(q,g\) and a strictly expanding tuple as above.
Use a core \(C\) of \(m\) sites with prescribed data of the preceding type, without a border, and enough additional edge and vertex tolerance as specified below.
In particular the data include the constants at all fixed positions, diagonal blocks and all the infinite sets at the variable positions.
Adjoin a set \(Z\) of \(t\) more sites, \(1\le t\le m^{1/6}\).
Off the diagonal every block is a linear combination of the \(B_j\), and at diagonal sites it has the drift in addition.
An attachment specifies arbitrary data outside the core, including a selection of edges between \(Z\) and \(C\) with independent infinite sets of possible scalar entries.
At these edges the actual scalar coefficient in one orientation is allowed to vary over that set and in the other orientation it is its conjugate.
Other coefficients are fixed.
The data within \(Z\) can be fixed arbitrarily.

Assume that deleting any at most \(3t\) sites of \(C\) such that every vertex has at most three neighbors among them in each color leaves each color connected and nonbipartite.
Require the following lists of neighbors in \(C\) for the attachment.

* Designate one color \(j_i\) for each \(i\in Z\) and choose a variable neighbor \(v_i\) in that color, with all \(v_i\) distinct.
  Put \(V=\{v_i:i\in Z\}\).
  Require every core site to have at most one neighbor in \(V\) in each color.
* For each \(i\in Z\) take a variable neighbor in every other color, and for each \(v_i\) take a variable neighbor in every color of the core graph.
  These additional choices must all lie in \(C\setminus V\) and be distinct.
  Require three such lists with pairwise disjoint additional sites.

For the regular graph on \(C\setminus V\) require the graph hypotheses of the first part, with each additional list serving as \(P_0\).
For the regular graph on \(C\) require the graph hypotheses of the bordered affine result, with \(P_0\) the \(v_i\)'s together with the first list's choices for \(i\in Z\).
The graph constants are fixed over all attachments and large \(m\), with the relevant site count used as \(n\) in each test.
These are graph requirements only.
One can also take different fixed constants for the two counts.

Call the following condition on the core and the total size the odd alternating condition.
The number \(q(m+t)\) is odd, all the core variable sets lie on real affine lines, and for the core pencil \(M_C\) there is an invertible complex block diagonal \(S\) satisfying
\[
                        S M_C+(S M_C)^{\mathsf T}=0                    \tag{2}
\]
on the full lines, including all constant terms.
Suppose this condition fails.
Then there is a subset \(D_0\subseteq C\), of size at most \((6q+2)t\), meeting the variable neighborhood of \(Z\) in **every** attachment as above whose determinant vanishes on the whole product.
This set is common to all these attachments for the given core and \(t\).
In fact it meets the choices at \(Z\) in the first list or the \(v_i\)'s for every such choice of lists.
The assertion is for all sufficiently large \(m\).

<a id="pairing"></a>
### Separating the designated neighbors

Consider any such identically singular attachment.
Place \(Z\cup V\) in the border, of order \(2qt\), leaving the regular graph on \(C\setminus V\).
We check that the variables incident to the border can be fixed to make the two rank tests on \(P_0\) hold simultaneously for all three lists.

First fix all coefficients within the border except those on the designated edges \(i,v_i\) in the designated colors.
Consider vectors in the border supported on \(Z\) whose value at \(i\) belongs to
\(U_i=\bigcap_{j\ne j_i}\ker B_j\).
An empty intersection here is the full space.
The map \(B_{j_i}\) is injective on \(U_i\) by the trivial joint noise kernel.
Thus the block \(H\) within this border maps the indicated subspace injectively already in the rows at \(V\), for suitable values of the designated variables.
Indeed the independent coefficients in the blocks \((v_i,i)\) there have a nonzero maximal minor polynomial, since scaling all of them by the same large factor from value one has an injective leading block on that subspace.
The same reasoning for \(H^{\mathsf T}\) uses \(\bigcap_{j\ne j_i}\ker B_j^{\mathsf T}\) and conjugate coefficients.
Conjugate the latter minor polynomial and multiply by the first.
Their product is a nonzero polynomial in one scalar per designated edge, so one can meet both requirements on the given infinite sets.
Use these fixed values in \(H\).

Next use each list of additional sites for the rows of the block \(F\) from \(Z\cup V\) to \(C\setminus V\).
The selected coefficients in these rows occur in one orientation only.
To see that \(\binom {F_{P_0}}H\) has a nonzero full column minor polynomial, let those coefficients be one common large number and divide the selected site rows by that number.
In the limit the selected rows test \(B_j\) on their respective border sites with no other contribution.
Their common kernel is exactly the subspace just tested by \(H\).
Thus the limiting stack has full column rank.
The transpose argument gives the other full rank using the conjugate variables.
All these minors can be required simultaneously by the same nonzero product argument, over all three lists, fixing other crossing data beforehand.
This use of polynomials does not assume that any large value lies in an actual set.

After any two regular sites are removed, an entire list remains for both tests.
Thus the two projection hypotheses hold, since one can solve the border equations using coordinates in that untouched list for any prescribed values at the removed sites.
The original identity persists with the chosen data fixed.
Apply the first conclusion to obtain lines on \(C\setminus V\) and a solution there of the variable equations with the symmetric part of rank at most \(4qt\).

<a id="overlap"></a>
### Comparing several choices

Take the collection of all the sets \(V\) obtained this way from identically singular attachments and their allowed lists.
If it has no three pairwise disjoint members, the union of a maximal disjoint collection has size at most \(2t\) and meets every member.
This proves the assertion in this case, including an empty collection.

Otherwise fix three disjoint members \(V_1,V_2,V_3\) and their solutions.
Each edge of the core has both endpoints outside at least one of them.
Thus all variable sets of the core lie on lines, which are unique since the sets are infinite.
Use the same origins and directions on these lines throughout.
In particular the constant matrix \(N_C\) now includes the chosen origins.
On the intersection of any two regular sets the two solutions satisfy the same variable equations and have symmetric parts of rank at most \(4qt\) with this common constant matrix restricted there.
By [the comparison on induced graphs](Yin_C_F0601_v1.md#gradient) they are proportional, since the rank bound is sublinear and each color is connected and nonbipartite there.
Indeed the union of any two of the deleted sets has at most two neighbors at any site in each color.
No solution has a zero site, so matching them at one site outside the three sets makes all three equal on all common sites.
They give a nonzero family \(S\) on the core satisfying all its variable equations.
Put
\[
                       K=S N_C+N_C^{\mathsf T}S^{\mathsf T}.
\]
Restoring the \(qt\) rows and columns at \(V_1\) increases rank by at most \(2qt\), whence \(\operatorname{rank}K\le6qt\).
Choose a basis of its columns among the coordinate columns of \(K\) and take for \(D_0\) their sites.
In particular \(\ker K\) projects onto all coordinates outside \(D_0\) jointly, by correcting any desired vector there using the chosen columns.

<a id="full"></a>
### Testing the remaining symmetric part

Suppose an identically singular attachment has a choice of designated neighbors and first list at \(Z\) all avoiding \(D_0\).
This time take the whole core as regular and just \(Z\) as the border, of order \(s=qt\).
Choose values so that \(F_{P_0}\) has full column rank, \(G_{P_0}\) has full row rank, and
\[
                               G(\ker K)=\mathbb C^s .                 \tag{3}
\]
Indeed the designated and first list choices at \(Z\) give distinct sites for one coefficient of every color at every exceptional site.
By the same scaling argument the selected leading map in \(F_{P_0}\) is injective and that in \(G_{P_0}\) is onto, using the full span of the noise images.
For (3) take a fixed lifting of the coordinates on \(P_0\) to \(\ker K\) supported on \(P_0\cup D_0\), by the basis of columns.
Those added coordinates use none of the selected sites, so the same leading map in \(G\) on this lifting is onto.
The three rank requirements therefore hold simultaneously somewhere on the infinite sets by the polynomial product argument.

The determinant identity now holds on the full core lines by univariate restriction.
The family \(S\) already satisfies the second alternative of the [bordered affine result](Yin_C_F0601_v1.md#statement), since \(6qt<m^{2/3}\) for large \(m\).
Thus the generic nullity is one and (1) holds for this very family by uniqueness.
With \(y_1=y_2=0\) this makes \(K\) zero as a bilinear form on \(\ker G\times\ker G\).
By (3), \(\ker G+\ker K\) is the whole regular space, so symmetry gives \(K=0\).
Now \(S\) is invertible at every site by [the zero defect argument](Yin_C_F0598_v1.md#uniqueness).

Finally take \(x_1\in\ker G,\ y_1=0\) and any \(y_2\), solving \(Gx_2=-Hy_2\) by surjectivity.
Since \(K=0\), (1) proves \(\operatorname{im}SF\subseteq\operatorname{im} G^{\mathsf T}\).
The two spaces have dimension \(s\), so there is an invertible complex matrix \(T\) of order \(s\) with \(SF=-G^{\mathsf T}T^{\mathsf T}\).
Substituting this equality in (1), with arbitrary \(y_1,y_2\) and corresponding \(x_1,x_2\), gives
\(y_2^{\mathsf T}THy_1+y_1^{\mathsf T}THy_2=0\).
Hence left multiplication by \(\operatorname{diag}(S,T)\) makes the entire matrix alternating on the core lines.
Its rank is even by splitting off alternating planes, and generic nullity one forces odd total order.
Together with \(K=0\) this proves the excluded condition (2) with the required parity.
This contradiction proves the assertion about the common set.

## Current assessment

[Selected decision](#decision-attachments-reviewed)

## Assessment history

### Decision attachments-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:51 |
| status | open |
| reason | The constrained comparison and three disjoint choices of neighbors give a proposed common set before the incident coefficients are specified. Its proof and the support reduction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Infinite products and common set](#statement) | Infinite supports at a small border and the subsequent common set assertion with its distinct graph hypotheses. |
| argument | [Variable pairs](#argument) | Whole proof, starting with generic vectors for the projected equations and affine columns. |
| support | [Attachment hypotheses](#attachments) | Exact requirements, list choices, parity and size of the common set. |
| support | [Rank tests](#pairing) | Three lists and simultaneous full rank for both orientations of the crossing data. |
| support | [Overlaps](#overlap) | Consistent solutions on regular sets, full variable equations and the small column basis. |
| support | [Full core](#full) | Surjectivity on the kernel of the symmetric part, constrained identity, border extension and odd order. |
| support | [summability question for a denominator](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Exact denominator question. |
| dependency | [bordered affine result](Yin_C_F0601_v1.md#statement) | All matrix and graph hypotheses, projection tests and the two uses of the edge criterion. |
| dependency | [analytic reduction](Yin_C_F0600_v1.md#argument) | Analytic pairs, field and successive substitutions. |
| dependency | [constant pivot elimination](Yin_C_F0601_v1.md#argument) | Differential image on the quotient and elimination at the fixed pivots. |
| dependency | [restriction of the full domain](Yin_C_F0600_v1.md#marks) | Restricted maximal minors and simultaneous transpose induction. |
| dependency | [nullity one and the constant relation test](Yin_C_F0601_v1.md#relations) | Exclusion of a constant constraint at an endpoint. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#pairs) | Transpose expansion, noise coverage and joint kernels. |
| dependency | [the specialization count outside \(P_0\)](Yin_C_F0601_v1.md#first) | First count and class specialization excluding the designated pivot subset. |
| dependency | [slope argument](Yin_C_F0600_v1.md#count) | Two rank estimates for variable slopes and deletion of inactive pairs. |
| dependency | [the comparison on induced graphs](Yin_C_F0601_v1.md#gradient) | Sublinear defect comparison on induced connected nonbipartite graphs. |
| dependency | [substitution of branches](Yin_C_F0597_v1.md#sets) | Reduction of arbitrary sets to germs and testing an extra original value. |
| dependency | [the zero defect argument](Yin_C_F0598_v1.md#uniqueness) | Invertibility everywhere at zero defect. |

### Decision attachments-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:00 |
| status | proved |
| reason | The independent check verifies the slope count on the quotient, the three lists of witnesses for the two projections and the overlap comparison. The common set is simultaneous over all the admissible ways to attach the exceptional sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Infinite products and common set](#statement) | Infinite supports at a small border and the subsequent common set assertion with its distinct graph hypotheses. |
| argument | [Variable pairs](#argument) | Whole proof, starting with generic vectors for the projected equations and affine columns. |
| support | [Attachment hypotheses](#attachments) | Exact requirements, list choices, parity and size of the common set. |
| support | [Rank tests](#pairing) | Three lists and simultaneous full rank for both orientations of the crossing data. |
| support | [Overlaps](#overlap) | Consistent solutions on regular sets, full variable equations and the small column basis. |
| support | [Full core](#full) | Surjectivity on the kernel of the symmetric part, constrained identity, border extension and odd order. |
| support | [summability question for a denominator](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Exact denominator question. |
| dependency | [bordered affine result](Yin_C_F0601_v1.md#statement) | All matrix and graph hypotheses, projection tests and the two uses of the edge criterion. |
| dependency | [analytic reduction](Yin_C_F0600_v1.md#argument) | Analytic pairs, field and successive substitutions. |
| dependency | [constant pivot elimination](Yin_C_F0601_v1.md#argument) | Differential image on the quotient and elimination at the fixed pivots. |
| dependency | [restriction of the full domain](Yin_C_F0600_v1.md#marks) | Restricted maximal minors and simultaneous transpose induction. |
| dependency | [nullity one and the constant relation test](Yin_C_F0601_v1.md#relations) | Exclusion of a constant constraint at an endpoint. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#pairs) | Transpose expansion, noise coverage and joint kernels. |
| dependency | [the specialization count outside \(P_0\)](Yin_C_F0601_v1.md#first) | First count and class specialization excluding the designated pivot subset. |
| dependency | [slope argument](Yin_C_F0600_v1.md#count) | Two rank estimates for variable slopes and deletion of inactive pairs. |
| dependency | [the comparison on induced graphs](Yin_C_F0601_v1.md#gradient) | Sublinear defect comparison on induced connected nonbipartite graphs. |
| dependency | [substitution of branches](Yin_C_F0597_v1.md#sets) | Reduction of arbitrary sets to germs and testing an extra original value. |
| dependency | [the zero defect argument](Yin_C_F0598_v1.md#uniqueness) | Invertibility everywhere at zero defect. |
| review | [Independent review](../audits/reviews/Yin_R_F0606_v1.md#finding) | Infinite supports with a border and a common set meeting every identically singular attachment outside the odd alternating case. |
