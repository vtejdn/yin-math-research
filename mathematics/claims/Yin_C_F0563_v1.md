---
author: Yin
---

# Principal deletions at a higher noise rank from a smaller isolated group

<a id="statement"></a>
## A uniform lower estimate on almost all sites

Use the [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement) for independent Hermitian arrays under (L-off), (D-trunc) and any coupling across sizes.
Use a strictly expanding tuple of channel order \(q\), with one active coefficient normalized to \(\operatorname{diag}(I_r,0)\), and assume [separation from both types of signed transpose](Yin_C_F0561_v1.md#statement).
Work at a fixed regular evaluation or on the algebraic sheets as there.
On \(O=T^c\) take the ordinary operator \(L\) with the changed principal block as in the [ordinary comparison](Yin_C_F0540_v1.md#ordinary), with a deterministic principal change.
The proof also permits other corrections under the two range conditions there when the correction is fixed by the data exposed before the remaining ordinary marks, as specified below.
For \(N=q|O|\) and \(0\le h<r\) set
\[
  M_h=\max_{|U|=|V|=N-h}|\det L_{U,V}|,\qquad
       D_i=\det L_{\widehat i,\widehat i},
\]
where the hats remove the first **\(r\)** channels at site \(i\) on both sides.
Use increasing singular values \(s_1\le\cdots\le s_N\), and \(b=\log n\).
For \(h>0\) impose
\[
               s_h\le e^{-2b^4}\min(1,s_{h+1}),\qquad s_{h+1}>0 .      \tag{1}
\]
For \(h=0\) impose only invertibility of \(L\).

For every fixed \(0<\eta<1\), almost surely eventually, on the sizes meeting these hypotheses,
\[
                     \#\{i\in O: |D_i|\le e^{-4b^3}M_h\}<\eta n .       \tag{2}
\]
For the algebraic-level formulation the implication holds almost surely off area tending to zero on compact regular regions, simultaneously on all remaining sheets, at evaluations where the pencil and correction are defined.
Use the ordinary regular evaluations outside the finite base exclusions for the fixed force and site tests.
The results allow a deterministic subsequence with the stated separation.
No upper bound on the inverse of the deletion of \(h\) channels is needed.
In particular at \(h=1,r=2\) no subexponential upper bound on \(1/s_2\) is assumed.
The conclusion compares with \(M_h\), not necessarily the larger scale \(M_r\).
It supplies a deletion estimate for the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), without deciding that question.

<a id="argument"></a>
## Retaining sites at every corner

Use the [two orientations of the ordinary force test](Yin_C_F0523_v1.md#statement) and its available sites \(V_0\), of size \(n-o(n)\).
Use the [marked graph for the selected color](Yin_C_F0441_v1.md#statement) alone, freezing other colors and using the [ordinary exposure order](Yin_C_F0542_v1.md#central).
In particular freeze diagonals, expose entries meeting the initial interval and the omitted set in that order, then candidate data and the marks outside the remaining product within \(V_0\).
The correction in \(L\) through the omitted block stays fixed.
For the extension to another correction, require it to be measurable in the frozen data and the evaluation, with the original and transposed ranges in the two [ordinary output spaces](Yin_C_F0502_v1.md#statement).
All tests on the remaining product, including joint visibility, will only be imposed on the event under comparison.

Fix a point and suppose the failure in (2) together with its hypotheses and the following array tests has probability greater than \(n^{-6}\).
Use (1) when applicable, \(n-|V_0|<n/100\), the force tests with the fixed source counts below, and the [separate polynomial tests](Yin_C_F0539_v1.md#statement) for the two leading \(h\)-planes when \(h>0\), with exceptional fractions below \(1/100\).
Use the joint polynomial test with widths, degrees and smaller fixed fractions specified below.
These are tests of a member, with no deduction of a merely vanishing probability from the assumed lower bound.
Intersect with the fixed eligible and marked cuts at fraction \(1/100\) and choose exposed data leaving probability at least \(n^{-8}\) on the remaining product as in the cited exposure proof.
The cut failures have exponentially small probability on the original experiment.

For every member designate marked edges starting at sites \(j\in V_0\) where
\[
                     |\det E_j|\ge e^{-2b^3}M_h/2 ,
             \qquad E_j=L\text{ with the first }h
                                \text{ channels at }j\text{ deleted}.  \tag{3}
\]
At \(h=0\) take all available sites.
For \(h>0\), the leading term of the complementary minor matrix is the product \(s_{h+1}\cdots s_N\) times the exterior coordinates of the two leading \(h\)-planes up to signs and unit factors.
The remaining operator norm is at most that product times \(s_h/s_{h+1}\) by the singular expansion of the \((N-h)\)-th exterior power.
This also holds for a singular \(L\), and \(M_h\le s_{h+1}\cdots s_N\).
Each required determinant coordinate has modulus at least \(e^{-b^3}\) except on the indicated fractions by the separate tests, since (1) gives their residual hypotheses.
This proves (3) at all but the stated losses.
The cuts give at least a fixed positive multiple of \(n b_n\) designated marks with \(b_n/n\) the mark probability.

Put
\[
     p=r-h,\qquad l=\sum_{a=1}^r\binom ra^2,\qquad
                    m=(p+1)(l+1).
\]
Choose a larger fixed integer \(m'=m L_0\), where \(m 2^{-L_0}<(\eta/2)^{2^m}/2\).
Use the [successful cube lemma](Yin_C_F0442_v1.md#statement) with \(m'\) axes and \(B=8\), taking the packet length \(k>4\cdot 2^{m'}(B+4)\).
It gives one central site \(j\) and \(2^{m'}\) corners all in the event, with (3) there.
All changes are supported on the selected first \(r\) channels at \(j\) and the leaves, with disjoint nonempty sets of differing edges for the axes and polynomial bounds on the weights and their reciprocals.
Use the force and visibility tests with at most \(1+2km'\) source sites.

Each corner has at least \(\eta n\) bad sites from (2).
Remove \(j\) and all the leaves participating in changes, leaving at least \(\eta n/2\) for large sizes.
Group the \(m'\) axes into \(m\) successive groups of \(L_0\) axes each.
Choose two independent uniform binary strings for each group.
The expected fraction of sites bad at **all** \(2^m\) resulting corners is at least \((\eta/2)^{2^m}\) by the [box inequality](Yin_C_F0442_v1.md#box) at each site and Jensen over sites.
The probability of some coincident pair of strings is at most \(m 2^{-L_0}\).
Thus for fixed distinct strings in each group at least \(\alpha n\) sites are common and bad, for \(\alpha=(\eta/2)^{2^m}/2\).
Every new axis has disjoint nonempty support as before.
Choose as base a corner of this smaller cube maximizing \(M_h\) and reverse the necessary axes so this corner is zero.
Write \(E=E_j\) at the base.
All these common sites \(i\) satisfy
\[
                |\det L(x)_{\widehat i,\widehat i}/\det E|
                        \le 2 e^{-2b^3}
              \quad\text{at every corner }x .                         \tag{4}
\]
This choice of the base avoids any ratio of inverse norms between corners.

<a id="border"></a>
## Keeping the undeleted central coordinates in a border

Separate the first \(r\) coordinates at \(j\) in
\[
             L(x)=\begin{pmatrix}A_*&b(x)\\c(x)&D_*\end{pmatrix}.
\]
Here \(b,c\) are affine in the binary variables, and \(A_*,D_*\) are fixed.
Use \(J:\mathbb C^p\to\mathbb C^r\) inserting the last \(p\) coordinates and \(e\) inserting \(\mathbb C^p\) in the first coordinates of the space of
\[
     E=\begin{pmatrix}J^{\mathsf T}A_*J&J^{\mathsf T} b(0)\\
                               c(0)J&D_*\end{pmatrix},\qquad
     B(x)=[\,A_* J\ \ b(x)\,],\quad
     C(x)=\binom{J^{\mathsf T} A_*}{c(x)} .
\]
For \(i\ne j\) let \(\pi_i\) extract the first \(r\) coordinates at \(i\) in the space of \(E\), \(\iota_i=\pi_i^{\mathsf T}\).
The matrix
\[
        \begin{pmatrix}
          A_* & B(x)&0&0\\
          C(x)&E&e&\iota_i\\
          0&e^{\mathsf T}&0&0\\
          0&\pi_i&0&0
        \end{pmatrix}
\]
has determinant equal up to sign to \(\det L(x)_{\widehat i,\widehat i}\), by expansion in the last two groups of rows and columns.
Eliminating \(E\), its quotient by \(\det E\) is
\[
     \det\begin{pmatrix}
             A(x)&B_1(x)&Y_i(x)\\
             C_1(x)&-d&T_i\\
             F_i(x)&Q_i&R_i
          \end{pmatrix},                                              \tag{5}
\]
where
\[
 \begin{array}{lll}
 A=A_*-B E^{-1} C,& B_1=-B E^{-1}e,& C_1=-e^{\mathsf T}E^{-1} C,\\
 d=e^{\mathsf T}E^{-1}e,&T_i=-e^{\mathsf T}E^{-1}\iota_i,&
      Q_i=-\pi_i E^{-1}e,\\
 Y_i=-B E^{-1}\iota_i,&F_i=-\pi_i E^{-1} C,&R_i=-\pi_i E^{-1}\iota_i .
 \end{array}
\]
In particular \(J^{\mathsf T}B_1(0)=-I_p\), since \(J^{\mathsf T}B(0)=e^{\mathsf T}E\).

Divide the \(m\) axes into \(l+1\) groups of \(p+1\).
Select one nonempty corner \(x^a\) supported in each group with
\[
                      |\det(J^{\mathsf T} B_1(x^a))|
                                       \ge 1/(2^{p+1}-1).              \tag{6}
\]
Indeed this determinant is a polynomial of degree at most \(p\), so its full alternating difference on the group vanishes and its value at zero has modulus one.
The selected changes have disjoint nonempty supports.
None of these choices depends on \(i\).

<a id="frames"></a>
## Two lists with a lower stretch bound alone

For each \(i\) take as observations the entries of
\[
             Q_i,\ F_i(x^a)\ (1\le a\le l+1),\qquad
             T_i^{\mathsf T},\ Y_i(x^a)^{\mathsf T}\ (1\le a\le l+1).
\]
They are first \(r\)-row measurements of two full column lists at the base, of width \(w=p+r(l+1)\) each.
For \(Q_i\) take \(-E^{-1}e\) padded by zero at the first \(h\) coordinates.
For the \(r\) columns at \(x^a\) take
\[
                 \binom{[\,I_h\ \ 0\,]}
                       {-E^{-1}C(x^a)+e J^{\mathsf T}}
\]
in the decomposition of the \(h\) deleted coordinates and the rest.
The added term at \(j\) does not affect the observations at \(i\ne j\).
On multiplying by \(L(0)\) and restricting to the rows of \(E\), the first list has forces \(-e\), and each group at \(x^a\) has residual
\[
                  C(0)-C(x^a)=\binom{0}{c(0)-c(x^a)} .
\]
Indeed \(C(0)J=Ee\), and the first \(h\) columns of \(C(0)\) are the corresponding undeleted parts of the original columns.
The analogous padded columns for \(E^{-\mathsf T}, B(x^a)^{\mathsf T}\) have forces \(-e\) and the transposed row differences in the transposed equation.
All forces in each orientation on the indicated rows have joint minimum stretch at least \(1/(3n)\), since the leaf sets are disjoint and each has a scalar multiple of \(I_r\) of at least that modulus.
The full residuals have support in the fixed set of available sites.
The force bound gives minimum stretch at least \(1/(3n^5)\) for each whole list.

Orthonormalize the lists separately, without removing any columns.
They still have zero residual off the sources under the two equations.
Use formal variables for the first \(r\) rows of the two resulting isometries at one site.
The transformation from these variables to the observations above is invertible, acting by right multiplication on each list of columns.
Its inverse has norm at most \(3n^5\), including the fixed transpositions in reading \(Y_i,T_i\).
There is **no** upper bound needed on the forward transformation.
For a polynomial \(P\) in the raw observations write \(P^\circ\) for its substitution in the formal isometry variables, and \(|P^\circ|_c\) for the Euclidean coefficient norm.
The site value of \(P^\circ\) is bounded by \(C |P^\circ|_c\) in any fixed bounded degree, since the isometries have entries of modulus at most one.

<a id="elimination"></a>
## Eliminating every minor of the unknown block

Regard the \(r\)-square matrix \(R_i\) in (5) as unknown.
Expand (5) on each of the \(l+1\) selected corners as
\[
                            P_a+\sum_{\lambda=1}^l C_{a\lambda} m_\lambda(R_i),    \tag{7}
\]
where the \(m_\lambda\) run over the nonempty square minors of all orders, in one fixed order.
The signs belong to \(C_{a\lambda}\).
Indeed for a chosen set of rows and columns occupied by entries in \(R_i\) the permutations there sum to that minor, and the remaining determinant uses zeros at the remaining entries of that block.
Each \(P_a\) is homogeneous of degree \(2r\) in the raw observations and each coefficient for order \(s\) homogeneous of degree \(2(r-s)\).
The bottom rows and last columns outside \(R_i\) contribute exactly those numbers of observations.
The other blocks of (5) outside the last row and column groups are common across sites.

At one site let \(v\) be the actual rank of the \((l+1)\)-by-\(l\) coefficient table in (7).
Choose \(v\) rows \(I\) and \(v\) columns \(J'\) giving a maximum absolute \(v\)-minor, with value denoted by \(\Delta\) as a polynomial of the observations.
Use the empty minor one for \(v=0\).
Choose any remaining row \(a\) and form the polynomial
\[
            H=\det\left[\, (C_{b\lambda})_{\lambda\in J'}\quad P_b
                                              \,\right]_{b\in I,\ a},
\]
with \(a\) appended last.
At the site the selected coefficient columns span all of them, so adding the other terms of (7) to the last column preserves this determinant.
By the maximal choice of minor and (4),
\[
                  |H(\text{site})|
                    \le 2(v+1)e^{-2b^3}|\Delta(\text{site})| .          \tag{8}
\]
Here and below the letter \(b\) in the exponent denotes \(\log n\).
Both polynomials are homogeneous, since each column has its fixed degree.
The choice of indices may depend on the site, but the list of all possible polynomials is bounded in size and degree in terms of \(r\) alone.

To compare their norms, differentiate \(H\) once in each of the \(r\) diagonal entries of the **raw** \(F_i(x^a)\), treating the listed observations as independent formal variables.
The other rows do not involve these variables.
Each \(C_{a\lambda}\) has degree at most \(r-1\) in this matrix, so only the term \(\Delta P_a\) survives.
All the bottom rows of (5) are used by the derivatives and the result is, up to sign,
\[
                 \Delta\, Z,\qquad
                 Z=\det\begin{pmatrix}
                          B_1(x^a)&Y_i(x^a)\\
                               -d&T_i
                        \end{pmatrix}.                                 \tag{9}
\]
The coefficient norm of \(Z\) in raw variables is bounded below by \(1/(2^{p+1}-1)\).
To see this use a monomial of the last \(r\) columns taking distinct entries in their first \(h\) rows and final \(p\) rows, one per row and column.
The remaining coefficient up to sign is the determinant in (6).
Thus \(|Z^\circ|_c\ge n^{-C}\) for a fixed \(C\), by composing back with the inverse transformation.
In fixed dimension and bounded degrees the norm of a polynomial product is at least a positive constant times the product of the norms, by compactness of the two unit spheres and absence of zero divisors.
Also each of the raw derivatives becomes a directional derivative in isometry variables in a direction of norm at most \(3n^5\), by the inverse transformation.
Its action on coefficient norms in these bounded degrees costs at most \(C' n^5\).
Applying these facts to (9) yields
\[
                              |H^\circ|_c\ge n^{-C''}|\Delta^\circ|_c . \tag{10}
\]
This direction of comparison does not pay for any large solution columns or for the conditioning of the selected coefficient minor.
In particular \(H^\circ\ne0\) whenever the chosen minor is nonzero at the site.

Apply [joint polynomial observation](Yin_C_F0561_v1.md#statement) to all the nonzero \(H^\circ\) normalized by their coefficient norms.
They are homogeneous of positive degree.
The frame width, degree list and source count are fixed, and the exception fraction in each test can be taken below \(\alpha\) divided by twice the number of index choices.
The coefficients and lists may be chosen on the sample because the test is simultaneous.
There remains a common bad site outside all these exceptions.
For its chosen polynomials the lower bound is \(e^{-b^3}|H^\circ|_c\).
By (10) this exceeds \(2(v+1)C e^{-2b^3}|\Delta^\circ|_c\) eventually, whereas (8) and the upper bound on the isometry entries give that quantity as an upper bound.
This contradiction proves the probability estimate.

<a id="area"></a>
## Exceptional sets

At each fixed regular evaluation the simultaneous site, force and size tests hold eventually almost surely.
The failure probabilities together with these tests are summable, without any dependence assumption across sizes.
This proves (2).
For the area statement all required tests are measurable by the [rank-stratum and range argument](Yin_C_F0539_v1.md#area), also for the joint test as in its statement.
Use the fixed generic separation on the regular sheets, Fubini at the countably covered evaluations and bounded convergence on bounded patches.
There is no uniform bound on the exceptional area at an individual prescribed size asserted here.

## Current assessment

[Selected decision](#decision-minors-reviewed)

## Assessment history

### Decision minors-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:21 |
| status | open |
| reason | The larger principal deletion estimate using elimination of the last corner and derivatives in the lower-stretch frames awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Higher deletions](#statement) | Every indicated smaller index including zero, arbitrary inverse heights and actual area scope. |
| argument | [Common corners](#argument) | Whole proof, starting with the conditional experiment and common bad sites. |
| support | [Border](#border) | Scalar ratios and choice of independent groups of changes. |
| support | [Frames](#frames) | Both forced lists and the one-way conditioning bound. |
| support | [Elimination](#elimination) | Linear minor table, raw derivatives and lower coefficient bound. |
| support | [Area](#area) | Almost-sure pointwise and area assertions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array question. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Fixed sites, hypotheses and corrections. |
| dependency | [Joint test](Yin_C_F0561_v1.md#statement) | Separation, simultaneous polynomial estimates and area. |
| dependency | [Principal change](Yin_C_F0540_v1.md#ordinary) | Ordinary convention. |
| dependency | [Force](Yin_C_F0523_v1.md#statement) | Available sites and the lower bound on both lists. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Two versions, weights, cuts and exposure. |
| dependency | [Central product](Yin_C_F0542_v1.md#central) | Conditional event, omitted correction and regular pivots. |
| dependency | [Separate observations](Yin_C_F0539_v1.md#statement) | Leading exterior coordinates. |
| dependency | [Cube](Yin_C_F0442_v1.md#statement) | Product of successful alternatives with nonempty disjoint changes. |
| dependency | [Box inequality](Yin_C_F0442_v1.md#box) | A subcube with many common bad sites. |
| dependency | [Measurability](Yin_C_F0539_v1.md#area) | Test choices at the evaluations. |

### Decision minors-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:25 |
| status | proved |
| reason | The independent review verifies the common set of bad sites, both list stretches and the derivative lower bound after eliminating all minors of the last block. Separation tests only the active colors. Corrections must follow the frozen data rule, and the comparison uses the smaller exterior index here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Higher deletions](#statement) | Every indicated smaller index including zero, arbitrary inverse heights and actual area scope. |
| argument | [Common corners](#argument) | Whole proof, starting with the conditional experiment and common bad sites. |
| support | [Border](#border) | Scalar ratios and choice of independent groups of changes. |
| support | [Frames](#frames) | Both forced lists and the one-way conditioning bound. |
| support | [Elimination](#elimination) | Linear minor table, raw derivatives and lower coefficient bound. |
| support | [Area](#area) | Almost-sure pointwise and area assertions. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array question. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Fixed sites, hypotheses and corrections. |
| dependency | [Joint test](Yin_C_F0561_v1.md#statement) | Separation, simultaneous polynomial estimates and area. |
| dependency | [Principal change](Yin_C_F0540_v1.md#ordinary) | Ordinary convention. |
| dependency | [Force](Yin_C_F0523_v1.md#statement) | Available sites and the lower bound on both lists. |
| dependency | [Marks](Yin_C_F0441_v1.md#statement) | Two versions, weights, cuts and exposure. |
| dependency | [Central product](Yin_C_F0542_v1.md#central) | Conditional event, omitted correction and regular pivots. |
| dependency | [Separate observations](Yin_C_F0539_v1.md#statement) | Leading exterior coordinates. |
| dependency | [Cube](Yin_C_F0442_v1.md#statement) | Product of successful alternatives with nonempty disjoint changes. |
| dependency | [Box inequality](Yin_C_F0442_v1.md#box) | A subcube with many common bad sites. |
| dependency | [Measurability](Yin_C_F0539_v1.md#area) | Test choices at the evaluations. |
| review | [Independent review](../audits/reviews/Yin_R_F0566_v1.md#finding) | Independent review of higher principal deletions measured against a smaller isolated group, including singular matrices at the stated gap. |
