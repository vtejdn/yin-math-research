---
author: Yin
---

# Principal deletions for exact transpose forms and the skew comparison at rank two

<a id="statement"></a>
## Symmetric and alternating ordinary matrices

Use the [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement) for Hermitian Wigner triangular arrays under (L-off), (D-trunc) and any coupling of sizes.
Use a strictly expanding tuple on a fixed regular evaluation or a regular algebraic sheet and the ordinary operator \(L\) with any prescribed correction in the [frozen class](Yin_C_F0563_v1.md#statement).
Do not impose separation from transpose forms.
Choose an active letter of rank \(r\) whose coefficient is zero outside the first \(r\) rows and columns and invertible on that block, over the given field or at the fixed point.
Use the active block and its inverse bounded on the fixed compact regions in question.
Require that reflection of this letter is by an exact sign in the chosen coordinates, so its ordered edge increments are related by that sign.
Use the fixed deterministic array coordinates for the ordinary construction.
For \(\tau=\pm1\) consider the event
\[
                        L^{\mathsf T}=\tau L,\qquad \det L\ne0 .        \tag{1}
\]
For \(\tau=-1\) require \(r\) even.
The equality includes the correction.
A scalar principal change preserves the symmetric form of a symmetric full pencil.
No such claim for a scalar change of a skew full pencil is needed here.

For \(N=q|O|,\ b=\log n\), singular values \(s_1\le\cdots\le s_N\) and
\[
         H_r(L)=|\det L|\prod_{a=1}^r\max(1,s_a^{-1}),\qquad
                     D_i=\det L_{\widehat i,\widehat i}
\]
with the first \(r\) coordinates at site \(i\) removed, almost surely eventually on (1), for each fixed \(\eta>0\),
\[
                 \#\{i\in O: |D_i|\le e^{-(r+2)b^4}H_r(L)\}<\eta n .   \tag{2}
\]
The assertion at evaluations on regular compact regions is almost sure outside sets of base area tending to zero, on all retained sheets.
Use the same finite exclusions for the force and ordinary tests as in the [separated deletion theorem](Yin_C_F0563_v2.md#statement).
The two response estimates there follow on the passing sites, without a singular gap.
The skew restriction on \(r\) in (2) is essential for an invertible skew matrix, since a principal deletion of odd order produces an odd skew matrix.

<a id="skew"></a>
## Removing one projected logarithm

Separately, in the [projected skew comparison](Yin_C_F0511_v1.md#statement) use its hypotheses on the true ordinary inverse, with \(r\) the **least** active noise rank.
Require additionally that the inverse of its ordinary multiplier also has bounded entry degrees in a fixed list of field generators.
For every even \(r\ge2\) one may take \(p=r-1\) in its conclusions (2) and the ensuing shortened determinant comparison at \(p-1=r-2\), imposing both of the initial inclusions in the [cutoff at \(r-1\)](Yin_C_F0542_v1.md#statement).
In particular for \(r=2\) this gives, along the field-invertible sizes on each qualifying path almost surely,
\[
               n^{-1}\log|\det M|-c_n\longrightarrow q\,l(M(s))
\]
in all finite local \(L^v,\ v\ge1\), in planar area taking maximum absolute error over the sheets.
The real constants are common to disks and sheets, \(s\) is the standard semicircular tuple and \(l\) uses the normalized channel trace.
This applies in particular when the **full** pencil becomes skew by the signed input identities and channel form in (4) of the projected skew comparison.
It does not require the ordinary change used to prove the cutoff to be skew.
The conclusion concerns the [original planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) on the indicated sizes.
It gives no persistence of a skew identity after arbitrary input perturbation.

<a id="argument"></a>
## A common cube and a single frame

We first prove (2).
Use the [common corner argument](Yin_C_F0563_v1.md#argument) with \(h=0\) and with the [exterior designation and maximizing base](Yin_C_F0563_v2.md#argument), imposing (1) at every successful member.
Replace the joint observation tests by the [single-frame polynomial estimates](Yin_C_F0539_v1.md#statement) at the widths and degrees below.
The [marks and cuts](Yin_C_F0441_v1.md#statement) for the selected letter, exposure of the ordinary data and the [successful cube](Yin_C_F0442_v1.md#statement) use no separation condition.
Both the column and the row at a changed leaf use an invertible fixed block times a scalar with the original polynomial bounds, so disjoint forces retain their lower bounds up to fixed factors.

Explicitly, put \(l=\sum_{s=1}^r\binom rs^2\), \(m=(2r+1)(l+1)\).
A failure probability above \(n^{-6}\) at a specified point together with the member tests would leave probability at least \(n^{-8}\) in the remaining product after freezing.
Use the [force test](Yin_C_F0523_v1.md#statement) for all sources from the primary cube, and the leading frame determinant tests for each width from one to \(r\).
With \(e\) inserting the first \(r\) coordinates at the chosen center \(j\), require at designated centers
\[
            \|\wedge^r (L^{-1}e)\|\ge
                        e^{-(r+1)b^4}\prod_{a\le r}\max(1,s_a^{-1}).
\]
This passes outside the required small fraction by the exterior designation, since \(L^{-\mathsf T}=\tau L^{-1}\) on (1).
Start with sufficiently many axes, grouping and then keeping \(m\) of the resulting binary coordinates as in the [common bad site selection](Yin_C_F0563_v1.md#argument).
The [box inequality](Yin_C_F0442_v1.md#box) gives a fixed positive fraction of sites, away from \(j\) and changed leaves, that fail (2)'s individual bound at every corner.
The number of original axes and the packet length are fixed before imposing the force tests, in the order of that selection.
Choose the base maximizing \(H_r(L)\) and write \(E=L(0)\), reversing the required axes.
On this cube with central matrices \(A_*,b(x),c(x),D_*\) as in the [border calculation](Yin_C_F0563_v1.md#border), take \(B(x)=[\,A_*\ \ b(x)\,]\), \(C(x)=\binom{A_*}{c(x)}\).
Writing \(\Lambda=\prod_{a\le r}\max(1,s_a(E)^{-1})\), the common bad sites satisfy
\[
                    |\det L(x)_{\widehat i,\widehat i}/\det E|
                                         \le e^{-(r+2)b^4}\Lambda      \tag{3}
\]
at every corner.

Use the single list of columns
\[
                 U=-E^{-1}e,\qquad V(x)=-E^{-1}C(x)+e,\qquad
                       [\,U,V(e_1),\ldots,V(e_m)\,],
\]
where \(e_p\) in an argument means the singleton positive corner and \(V(0)=0\).
The list has width \(r(m+1)\) and minimum stretch at least \(c n^{-5}\) for a fixed \(c>0\).
Indeed the full residuals under \(E\) are \(-e\) and \(C(0)-C(e_p)\), on disjoint nonempty supports with joint minimum stretch at least \(c/n\), so use the force estimate.
After orthonormalization they still have zero residual off those sources.
For an exterior site \(i\) let
\[
      Q=\pi_i U,\qquad F_p=\pi_i V(e_p),\qquad
      F(x)=\sum_{p=1}^m x_p F_p,\qquad R=-\pi_i E^{-1}\pi_i^{\mathsf T},
\]
where \(\pi_i\) extracts the indicated \(r\) channels.
For a polynomial \(P\) in the formal raw observations \(Q,F_p\) let \(P^\circ\) denote substitution from the \(r\) observed rows of this isometry, as in the [list substitution](Yin_C_F0563_v1.md#frames).
The inverse change on the observed variables costs at most \(c^{-1}n^5\).
Hence a derivative in a unit direction of the raw variables becomes a directional derivative of cost at most \(C n^5\) in coefficient norm in fixed degrees.
An upper bound on the forward map is unnecessary.

<a id="table"></a>
## A formal derivative taken only on new axes

Since \(C(x)^{\mathsf T}=\tau B(x)\) and \(E^{\mathsf T}=\tau E\), formula (5) of the border calculation becomes, up to sign,
\[
      \det\begin{pmatrix}
              A(x)&B_1(x)&F(x)^{\mathsf T}\\
              C_1(x)&-d&\tau Q^{\mathsf T}\\
              F(x)&Q&R
          \end{pmatrix},\qquad
  \begin{array}{ll}
     A=A_*-B E^{-1}C,&d=e^{\mathsf T}E^{-1}e,\\
     B_1=-B E^{-1}e,&C_1=-e^{\mathsf T} E^{-1}C .
  \end{array}                                                         \tag{4}
\]
In fact the two observations \(-\pi_i E^{-1} C(x)\) and \(-B(x)E^{-1}\pi_i^{\mathsf T}\) are transposes, and \(d^{\mathsf T}=\tau d\).
At zero \(A(0)=0,\ B_1(0)=C_1(0)=-I_r\).

Use the [linear table of minors](Yin_C_F0563_v1.md#elimination) on all corners of Hamming weight at most \(2r+1\).
There are \(l\) unknown nonempty minors of \(R\).
Their columns have polynomial coefficients homogeneous in \(Q,F_p\), of degree \(2(r-s)\) for order \(s\), and the column \(P\) for the empty minor has degree \(2r\).
This expansion also works when different minors are related by the symmetry.
At a common bad site choose a maximum modulus minor \(\Delta\) of the actual rank of the nonempty column table, with the empty convention.
Its rows involve at most \((2r+1)l\) positive axes in their observations.
Take a group of \(2r+1\) fresh axes disjoint from these.
Append a row at any nonempty corner \(x\) on this group and the empty minor column as last column.
Write \(\mathcal H_x\) for the resulting determinant polynomial.
All its terms have the same degree, and by (3) and maximality,
\[
              |\mathcal H_x(\text{site})|
                    \le C_r e^{-(r+2)b^4}\Lambda|\Delta^\circ|_c .      \tag{5}
\]
Here \(|\cdot|_c\) is Euclidean coefficient norm.
Indeed the last column may be replaced at the site by the full determinant values, and every cofactor in that column is bounded by the chosen maximum, itself bounded by a fixed constant times \(|\Delta^\circ|_c\).

Temporarily use an independent matrix variable \(F\) in the appended row of (4), keeping the observation \(Q\).
Apply a constant-coefficient homogeneous differential operator of order \(r\) in \(F\) to the appended determinant, then set \(F=F(x)\).
Call the result \(\mathcal P(x)\).
For each nonempty \(x\) this agrees with applying the same operator to \(\mathcal H_x\) in one of the fresh variables \(F_p\) with \(x_p=1\), since none of the other rows uses \(F_p\).
For an operator with bounded coefficients we have
\[
                  |\mathcal P(x)^\circ|_c\le C n^{5r}|\mathcal H_x^\circ|_c .
\]
The polynomial \(\mathcal P(x)\) has degree at most \(2r\) in the axes.
Assign one degree to each top row or column in (4), allowing two at their intersection, and use that differentiation cannot raise this count.
The other rows in the table are fixed throughout this interpolation.
The alternating difference on the fresh axes vanishes, so
\[
               |\mathcal P(0)^\circ|_c
                   \le C n^{5r}\max_{x\ne0}|\mathcal H_x^\circ|_c .      \tag{6}
\]
At zero the differentiation has been performed **before** setting \(F=0\).
The upper \(2r\)-square corner of (4) at zero has inverse
\(\begin{pmatrix}d&-I_r\\-I_r&0\end{pmatrix}\).
Its determinant is a unit up to sign.
Thus the formal polynomial in \(F\) before substitution is, up to sign,
\[
                         \det(R-FdF^{\mathsf T}+QF^{\mathsf T}
                                                 +\tau FQ^{\mathsf T}). \tag{7}
\]

<a id="symmetric"></a>
## Symmetric matrices

If \(\tau=1\), use the operator \(\det(\partial/\partial F)\), with the entries of \(F\) independent formal variables.
It kills at zero every term of (7) of \(F\)-degree different from \(r\).
Among terms of degree \(r\) it kills those involving \(FdF^{\mathsf T}\), also coefficientwise as polynomials in the entries of the unrestricted formal \(R\).
Indeed on a product of \(r\) entries of \(F\) its value at zero is alternating separately in the row indices and the column indices, vanishing on repeated indices.
For a factor \((FdF^{\mathsf T})_{ab}\) the two column indices are summed against symmetric \(d\), so their transposition cancels.
Any term of degree \(r\) with an entry of \(R\) must include at least one such factor by counting the \(r\) determinant positions.

The surviving derivative is
\[
          \det(\partial/\partial F)\det(QF^{\mathsf T}+FQ^{\mathsf T})
                                               =(r+1)!\det Q .         \tag{8}
\]
Indeed use \(G=FQ^{\mathsf T}\), so the chain rule factors out \(\det Q\).
In \(\det(G+G^{\mathsf T})\) a term of a permutation survives the operator in \(G\) when the selected orientations use each row and column once.
On a cycle this requires the entire forward or the entire reverse orientation, with both choices counted also on a loop or a two-cycle.
They have the same sign as the original cycle.
The differentiating sign therefore cancels the determinant sign, giving the sum of \(2^{\#\text{cycles}}\) over permutations.
Inserting the last letter in an existing cycle or as a singleton multiplies this sum by \(r+1\) at size \(r\), proving (8).

Consequently \(\mathcal P(0)=\pm(r+1)!\Delta\det Q\), by expansion in the appended row.
The polynomial \((\det Q)^\circ\) has norm at least \(c_r e^{-(r+1)b^4}\Lambda\).
Indeed if \(Q_0\) is the isometry of the full list and \(W\) has orthonormal columns spanning \(\operatorname{ran} U\), assign the formal \(r\)-row block of \(Q_0\) the matrix \(W^* Q_0\), of norm at most one.
The value of \(Q\) is then \(W^* U\), giving the exterior norm at the designated center.
The number of variables and the degree are fixed.

<a id="alternating"></a>
## Even deletions for alternating matrices

For \(\tau=-1,\ r=2k\), take a unitary taking the skew \(d\) to its [two by two skew blocks by congruence](../audits/literature/You61/Yin_U001.md#skew-congruence), pairing zero coordinates arbitrarily.
Selecting one column from each pair and the complementary columns gives two isometries \(W_1,W_2\) of width \(k\) with
\(W_i^{\mathsf T}d W_i=0\).
The product of the \(k\)-volumes of \(U W_1\) and \(U W_2\) is at least the \(r\)-volume of \(U\).
Indeed taking the exterior product of the two simple vectors gives the full volume, and orthogonally projecting the second list off the first span can only decrease its volume.
Choose \(W\) among them with larger volume, so that
\[
                 \|\wedge^k U W\|^2\ge \|\wedge^r U\| .
\]
Use any fixed coordinate insertion \(P:\mathbb C^k\to\mathbb C^r\) into the last \(k\) coordinates.
Take the differential operator extracting the coefficient of \(t^r\) upon translation \(F\mapsto F+tP W^{\mathsf T}\).
It has bounded coefficients.

At zero the quadratic term in (7) vanishes along this direction by the isotropic identity.
The coefficient of \(t^r\) is independent of \(R\) and equals
\[
            \det(Q W P^{\mathsf T}-P W^{\mathsf T} Q^{\mathsf T})
                                          =\det[Q W,P]^2 .             \tag{9}
\]
This is the factorization by the invertible skew block with upper right \(I_k\), lower left \(-I_k\) and determinant one.
The identity is polynomial and holds also for singular \([Q W,P]\).
The coefficient norm of the substituted polynomial on the right is at least \(c_r e^{-(r+1)b^4}\Lambda\).
In fact in the first \(k\) formal rows of the isometry use the adjoint of an orthonormal basis of \(\operatorname{ran}(U W)\) applied to the full isometry \(Q_0\), and set the other rows to zero.
Then the absolute value in (9) is \(\|\wedge^k U W\|^2\).
This choice of the operator and test point is common across the sites.

<a id="finish"></a>
## Contradiction on the common sites

In either calculation the derivative kills the coefficients of every nonempty minor of \(R\) at zero.
Indeed the formal \(R\) can be taken completely unrestricted in (7).
Its minors of positive orders and one are linearly independent as polynomials, since all monomials of a minor have its exact row and column sets.
Thus the appended derivative gives up to sign \(\Delta\) times (8) or (9).
The coefficient norm of a polynomial product in a fixed number of variables and bounded degree is at least a constant times the product of the coefficient norms by compactness and absence of zero divisors.
By (6) at least one nonempty corner of the fresh group gives
\[
                   |\mathcal H_x^\circ|_c\ge
                          n^{-C}e^{-(r+1)b^4}\Lambda|\Delta^\circ|_c.
\]
At a site using that minor the last norm is nonzero.
Apply the single-frame polynomial test to all possible \(\mathcal H_x^\circ\) of positive coefficient norm, after normalizing.
The number of index, group and corner choices is bounded in terms of \(r\), all degrees are fixed and positive, and the polynomials are common across sites for each choice.
Take the sum of their exceptional fractions below half the common bad fraction.
At any remaining common site the lower bound \(e^{-b^3}|\mathcal H_x^\circ|_c\) contradicts (5).
This proves the claimed probability bound.
Summation and the [area argument](Yin_C_F0563_v1.md#area) give (2) with the stated quantifiers.
The [response calculation](Yin_C_F0563_v2.md#response) uses just (2), Cramer's rule and Schur complements.

<a id="pairing"></a>
## Both inclusions and the skew projection

For the second assertion use the [pairing argument](Yin_C_F0511_v1.md#pairing) with the spaces required for the cutoff at \(r-1\).
Write \(S\) for the ordinary multiplier specified in (1) of that comparison and \(\mathcal B\) for the true ordinary inverse corner.
Let \(V,W_0\) on the ordinary sites be the initial level-independent spaces in the first and second positions of the shortened comparison.
Enlarge \(V\) so that \(S^*\bar V\supseteq W_0\) throughout.
Indeed include the conjugates of all coefficient columns of \((S^*)^{-1}W_0\) expanded in the bounded list of conjugate monomials, as in the [two-inclusion construction](Yin_C_F0544_v1.md#transfer).
This costs \(O(\dim W_0)\) dimensions.
Use the omitted axes in both spaces and the ordinary pair \(V,S^*\bar V\).
The adjoint row basis for the second ordinary space has bounded entry degrees, so its exterior degree is \(o(n)\).
All required hypotheses for both inclusions now hold.

With \(P\) projecting off \(V\), the skew pairing proof compares the singular values of this compressed inverse \(C\) to those of \(P\mathcal B S^{-1}P^{\mathsf T}\), up to the two multiplier norms.
Since \(p=r-1\) is odd, the same paired singular value calculation yields
\[
  s_p^\downarrow(C)\le\|S\|\big(\|S^{-1}\|s_{p+1}^\downarrow(C)
                   +\|\mathcal B S^{-1}+(\mathcal B S^{-1})^{\mathsf T}\|\big).
\]
The two-sided cutoff proof gives the [vanishing normalized logarithm at \(r\)](Yin_C_F0542_v1.md#area) in area for every such enlargement on the event in use.
Thus (1) of the projected skew comparison gives the same conclusion at \(p\).
The [simultaneous exterior comparison](Yin_C_F0508_v1.md#statement) and [fixed exponent criterion](Yin_C_F0506_v1.md#limit) upgrade this one term to all the stated norms as in the pairing proof.
Subtract it in the cutoff at \(r-1\) to get the claimed comparison at \(r-2\).

In the exact signed case the [block diagonal multiplier](Yin_C_F0511_v1.md#forms) has both itself and its inverse of bounded entry degree after adjoining the fixed field entries of the inverse channel matrix.
The site phases are level-independent scalars.
Its product with the full pencil is skew, and the true ordinary inverse multiplied on the right by the inverse ordinary multiplier is exactly skew by that argument.
This proves the stated special case independently of (2).

## Current assessment

[Selected decision](#decision-forms-reviewed)

## Assessment history

### Decision forms-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:43 |
| status | open |
| reason | The two exact-form deletion calculations and the even-rank skew cutoff require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal deletion](#statement) | Symmetric and even-rank skew deletions at invertible evaluations, under the stated frozen correction and ordinary form conditions. This includes the separate true inverse assertion for even least rank below. |
| support | [Skew inverse](#skew) | Even least rank, two degree conditions, true inverse comparison, exact specialization and event scope. |
| argument | [Common cube](#argument) | Whole proof including both exterior alternatives and the independent skew projection calculation. |
| support | [Table](#table) | Common low-weight corners, fresh derivatives and evaluation at zero. |
| support | [Symmetric](#symmetric) | Alternation and the cycle count. |
| support | [Skew](#alternating) | Isotropic subspaces and lower bound from half the exterior degree. |
| support | [Deletion conclusion](#finish) | Formal minor independence, polynomial test, probability and area. |
| support | [Paired projection](#pairing) | Two inclusions, exterior degrees and removal of the final odd index. |
| dependency | [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement) | Array model and two ordinary orientations. |
| dependency | [frozen class](Yin_C_F0563_v1.md#statement) | Corrections and fixed evaluation hypotheses. |
| dependency | [separated deletion theorem](Yin_C_F0563_v2.md#statement) | Response bounds and exceptional area convention. |
| dependency | [projected skew comparison](Yin_C_F0511_v1.md#statement) | True ordinary multiplier, projected near-skew bound and exact case. |
| dependency | [cutoff at \(r-1\)](Yin_C_F0542_v1.md#statement) | Required inclusions and minor normalization. |
| support | [original planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [common bad site selection](Yin_C_F0563_v1.md#argument) | Exposure and common bad sites at h equal to zero. |
| dependency | [exterior designation and maximizing base](Yin_C_F0563_v2.md#argument) | Leading cofactors and choice of center and base. |
| dependency | [single-frame polynomial estimates](Yin_C_F0539_v1.md#statement) | Single-frame observation with sparse sources. |
| dependency | [marks and cuts](Yin_C_F0441_v1.md#statement) | Candidate data and cuts. |
| dependency | [successful cube](Yin_C_F0442_v1.md#statement) | Disjoint positive changes. |
| dependency | [force test](Yin_C_F0523_v1.md#statement) | Available sites and lower stretch. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Simultaneous bad sites after grouping. |
| dependency | [border calculation](Yin_C_F0563_v1.md#border) | Formula (5) with no preliminary deletion. |
| dependency | [list substitution](Yin_C_F0563_v1.md#frames) | Inverse substitution on actual measurements. |
| dependency | [linear table of minors](Yin_C_F0563_v1.md#elimination) | Minor expansion in the final block. |
| dependency | [two by two skew blocks by congruence](../audits/literature/You61/Yin_U001.md#skew-congruence) | Skew matrix of even order, including a zero kernel summand. |
| dependency | [area argument](Yin_C_F0563_v1.md#area) | Almost-sure and vanishing-area implications. |
| dependency | [response calculation](Yin_C_F0563_v2.md#response) | Passing sites and bordered determinant estimates. |
| dependency | [pairing argument](Yin_C_F0511_v1.md#pairing) | Pairing of singular values and compressed comparison. |
| dependency | [two-inclusion construction](Yin_C_F0544_v1.md#transfer) | Using the inverse degree bound to choose the first space. |
| dependency | [vanishing normalized logarithm at \(r\)](Yin_C_F0542_v1.md#area) | Two-sided estimate under further enlargement. |
| dependency | [simultaneous exterior comparison](Yin_C_F0508_v1.md#statement) | Exterior and centered logarithm bounds. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Passage to all finite local powers. |
| dependency | [block diagonal multiplier](Yin_C_F0511_v1.md#forms) | Exact sitewise multiplier on the full pencil. |

### Decision forms-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:48 |
| status | proved |
| reason | The independent review verifies the derivative before evaluation at zero, including the symmetric cycle count and the isotropic directions in even skew rank. The separate inverse comparison uses both inclusion spaces and both degree bounds, with paired singular values at the odd cutoff. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal deletion](#statement) | Symmetric and even-rank skew deletions at invertible evaluations, under the stated frozen correction and ordinary form conditions. This includes the separate true inverse assertion for even least rank below. |
| support | [Skew inverse](#skew) | Even least rank, two degree conditions, true inverse comparison, exact specialization and event scope. |
| argument | [Common cube](#argument) | Whole proof including both exterior alternatives and the independent skew projection calculation. |
| support | [Table](#table) | Common low-weight corners, fresh derivatives and evaluation at zero. |
| support | [Symmetric](#symmetric) | Alternation and the cycle count. |
| support | [Skew](#alternating) | Isotropic subspaces and lower bound from half the exterior degree. |
| support | [Deletion conclusion](#finish) | Formal minor independence, polynomial test, probability and area. |
| support | [Paired projection](#pairing) | Two inclusions, exterior degrees and removal of the final odd index. |
| dependency | [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement) | Array model and two ordinary orientations. |
| dependency | [frozen class](Yin_C_F0563_v1.md#statement) | Corrections and fixed evaluation hypotheses. |
| dependency | [separated deletion theorem](Yin_C_F0563_v2.md#statement) | Response bounds and exceptional area convention. |
| dependency | [projected skew comparison](Yin_C_F0511_v1.md#statement) | True ordinary multiplier, projected near-skew bound and exact case. |
| dependency | [cutoff at \(r-1\)](Yin_C_F0542_v1.md#statement) | Required inclusions and minor normalization. |
| support | [original planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [common bad site selection](Yin_C_F0563_v1.md#argument) | Exposure and common bad sites at h equal to zero. |
| dependency | [exterior designation and maximizing base](Yin_C_F0563_v2.md#argument) | Leading cofactors and choice of center and base. |
| dependency | [single-frame polynomial estimates](Yin_C_F0539_v1.md#statement) | Single-frame observation with sparse sources. |
| dependency | [marks and cuts](Yin_C_F0441_v1.md#statement) | Candidate data and cuts. |
| dependency | [successful cube](Yin_C_F0442_v1.md#statement) | Disjoint positive changes. |
| dependency | [force test](Yin_C_F0523_v1.md#statement) | Available sites and lower stretch. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Simultaneous bad sites after grouping. |
| dependency | [border calculation](Yin_C_F0563_v1.md#border) | Formula (5) with no preliminary deletion. |
| dependency | [list substitution](Yin_C_F0563_v1.md#frames) | Inverse substitution on actual measurements. |
| dependency | [linear table of minors](Yin_C_F0563_v1.md#elimination) | Minor expansion in the final block. |
| dependency | [two by two skew blocks by congruence](../audits/literature/You61/Yin_U001.md#skew-congruence) | Skew matrix of even order, including a zero kernel summand. |
| dependency | [area argument](Yin_C_F0563_v1.md#area) | Almost-sure and vanishing-area implications. |
| dependency | [response calculation](Yin_C_F0563_v2.md#response) | Passing sites and bordered determinant estimates. |
| dependency | [pairing argument](Yin_C_F0511_v1.md#pairing) | Pairing of singular values and compressed comparison. |
| dependency | [two-inclusion construction](Yin_C_F0544_v1.md#transfer) | Using the inverse degree bound to choose the first space. |
| dependency | [vanishing normalized logarithm at \(r\)](Yin_C_F0542_v1.md#area) | Two-sided estimate under further enlargement. |
| dependency | [simultaneous exterior comparison](Yin_C_F0508_v1.md#statement) | Exterior and centered logarithm bounds. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Passage to all finite local powers. |
| dependency | [block diagonal multiplier](Yin_C_F0511_v1.md#forms) | Exact sitewise multiplier on the full pencil. |
| review | [Independent review](../audits/reviews/Yin_R_F0570_v1.md#finding) | Independent review of exact transpose principal deletions and the skew projection at even least rank. |
