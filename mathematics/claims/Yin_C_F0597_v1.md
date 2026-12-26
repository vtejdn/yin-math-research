---
author: Yin
---

# An infinite noncollinear support excludes an identically singular strict pencil

<a id="statement"></a>
## Independent sets of possible entries

Let \(D,B_1,\ldots,B_g\) be a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) of complex \(q\)-square matrices with \(g\ge1\) and every \(B_j\ne0\).
Use \(n\) sites and constant blocks
\[
           M^0_{ii}\in D+\mathcal B,\qquad
           M^0_{il}\in\mathcal B\quad(i\ne l),\qquad
           \mathcal B=\operatorname{span}_{\mathbb C}\{B_1,\ldots,B_g\}.
\]
Among the unordered pairs \(\{i,l\}\) together with a color \(j\), omit at most \(n/40\) such positions.
At each present position \(e=(\{i,l\},j)\), \(i<l\), take an arbitrary **infinite** set \(A_e\subset\mathbb C\).
The \(qn\)-square matrix \(M\) is obtained from \(M^0\) by adding \(w_e B_j\) to block \((i,l)\) and \(\bar w_e B_j\) to block \((l,i)\) for every present position.
Allow any choices on the Cartesian product of the \(A_e\)'s.

For all sufficiently large \(n\) depending only on \(q,g\), the determinant vanishes on this whole product if and only if

1. \(qn\) is odd,
2. each \(A_e\) is contained in an affine real line, and
3. for the full lines in item 2 there is a nonzero complex block diagonal matrix \(S=\operatorname{diag}(S_i)\) such that
\[
                             SM+(SM)^{\mathsf T}=0                    \tag{1}
\]
   identically, including the constant terms.

In this case the solution is unique up to scalar and invertible, and the maximum rank on the product is \(qn-1\).
Thus one infinite set not contained in a line suffices to give a nonsingular evaluation, even when only finitely many of its points lie off a line.
The other sets must still be infinite at all present positions.
This is a deterministic criterion for the [denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

Here is one sufficient size bound, far from optimized.
Put
\[
 \begin{split}
   b&=q^2+q,\qquad C=2q+2gb,\qquad d=q(1+8C),\\
   d'&=d+2(q^2+qd)+gb,\qquad L=2qd+gbd'.
 \end{split}
\]
It suffices that \(n\ge100(q+1)^6+40L+100\).

The [affine criterion](Yin_C_F0596_v1.md#statement) already gives the result when all sets lie on lines.
Indeed parameterize each line by \(w_e=w_e^0+\alpha_e t_e,\ \alpha_e\ne0\) with \(t_e\) real, using the conjugate parameters in the reflected position.
Add the offsets to \(M^0\).
A polynomial vanishing on a product of infinite subsets of the real line is identically zero by repeated univariate restriction, also for the minors.
The new step is to force the line condition itself.

<a id="argument"></a>
## One parameter for each reflected pair

First allow for each present position a pair of convergent complex power series \(w_e(t_e),v_e(t_e)\) on a neighborhood of zero in one complex variable.
For the proof in this and the next sections the second entry uses \(v_e\) instead of \(\bar w_e\).
Assume both series are nonconstant.
Call \(e\) curved if \(v'_e/w'_e\) is nonconstant as a meromorphic germ.
At every other position \(v_e=a_e w_e+c_e\) with \(a_e\ne0\), by differentiation, and the pair lies on a complex affine line.
After exchanging orientations a curved pair is still curved.

We claim that if the resulting holomorphic determinant vanishes identically, there are **no curved positions**.
Use the field of fractions of convergent power series in the independent variables, adjoining independent coordinates for kernel vectors.
All the equalities below are identities of germs in this field.
Ordinary partial derivatives obey the quotient rule, and rational functions in the extra coordinates can equally be treated as meromorphic functions of those coordinates.
Strict expansion persists in this field.
In fact, a proposed violating basis would specialize to a complex one by avoiding the zeros of finitely many nonzero denominators and a nonzero basis minor.
Such choices exist since the product of finitely many nonzero convergent series is nonzero and hence has a nonzero value arbitrarily near the origin.
Vanishing image minors still vanish after this specialization.

Let \(r\ge1\) be the generic nullity and take a generic right kernel vector \(x\) by elimination with \(r\) extra free entries.
For a variation \(u\) of the edge variables define
\[
                   A_x u=(dM[u])x .
\]
Then the [kernel differential argument](Yin_C_F0595_v1.md#first) gives
\[
             \operatorname{rank}dx\ge\operatorname{rank}A_x+r,\qquad
                      \ker M^{\mathsf T}\subseteq\ker A_x^{\mathsf T}. \tag{2}
\]
Indeed \(M dx+A_x dt=0\), and the free entries ensure that \((dt,dx)\) is injective on variations in \(t\) and these entries.
This proof also works with any subset of the \(t\)'s held constant, using just the remaining columns of \(A_x\) and still varying all free entries.
If extra variables for other vectors are introduced, these bounds continue to hold by restricting the variations to the original variables.

The [reference-site estimate with missing variables](Yin_C_F0596_v1.md#incidence) gives
\[
                          \operatorname{rank}dx\ge qn-q^2 .           \tag{3}
\]
Here is why its inputs hold.
Each present column of \(A_x\) has multipliers \(w'_e,v'_e\) both nonzero in the field.
If \(U\) spans the site columns of \(x\) and \(V=\sum_j B_j U\), then \(DU\subseteq V\) by \(Mx=0\).
For \(s=\dim U,\ b_0=\dim V\), annihilating the complete differential on \(V^n\) takes at most \(s b_0\) free parameters by the values at \(s\) basis sites.
Deleting the omitted columns loses at most \(n/40\) in rank.
Thus \(nb_0-sb_0-n/40+r\le sq+(n-s)s\), excluding \(s<q\) since then \(b_0>s\).
The deficit of \(dx\) is now at most \(q^2+n/40\), so the at least \(19n/20\) sites incident to no omission span all channels.
Use \(q\) of them as references to obtain (3) without the omission loss.

Apply the same reasoning to a generic left kernel vector \(z\), with its own independent free entries.
The transposed coefficient tuple is strictly expanding by [duality](Yin_C_F0424_v1.md#pairs) and the edge multipliers are exchanged.
Hence
\[
                          \operatorname{rank}dz\ge qn-q^2 .           \tag{4}
\]
In particular for either \(x\) or \(z\), every set of more than \(b\) sites spans all channels over the field.
Indeed in a deficient set of \(h\) sites the differential rank is at most \(qs_0+(h-s_0)s_0\) for the actual span dimension \(s_0<q\), by taking differentials of linear combinations of \(s_0\) basis columns.
The deficit is \((q-s_0)(h-s_0)>q^2\) if \(h>b\), impossible.

<a id="count"></a>
## Bounding the number of varying slopes seen by both vectors

By (2), for every present position \(e=(\{i,l\},j)\) with \(i<l\) we have
\[
           w'_e z_i^{\mathsf T} B_j x_l+
                      v'_e z_l^{\mathsf T} B_j x_i=0.                 \tag{5}
\]
Separate the curved positions into two sets.
In \(\mathcal C_1\) both pairings in (5) are nonzero.
In \(\mathcal C_0\) both are zero.
For \(e\in\mathcal C_1\) the slope \(v'_e/w'_e\) is a rational function of the site components of \(x,z\).
Its differential is a nonzero multiple of \(dt_e\), since a nonconstant meromorphic function in one variable has nonzero derivative as a germ.
Therefore the span of the rows of \(d(x,z)\) contains all these coordinate differentials.
This gives \(|\mathcal C_1|\le2qn\).

For each \(j\) there are at most \(b\) sites with \(z_i^{\mathsf T}B_j=0\) by (4) and the spanning property.
At every other \(i\) at most \(b\) sites \(l\) can have \(z_i^{\mathsf T}B_j x_l=0\), by the same property for \(x\).
Thus \(|\mathcal C_0|\le2gbn\), and the combined count is at most \(Cn\).

Choose \(q\) reference sites \(S_0\) with independent \(x_i\)'s, incident to no omission and each incident to at most \(8C\) curved positions.
There are at least \(n-n/20-n/4>b\) sites to choose from, since the total incidence count for curved positions is at most \(2Cn\).
Let \(E_0\) comprise the chosen sites and all their neighbors on any curved position.
Thus \(|E_0|\le d\).
Every site outside \(E_0\) connects to every reference site in every color by an affine position.

For such a site \(i\), (5) on the reference sites expresses
\[
               z_i=T_i x_i,\qquad
                   T_i\in M_q(\mathbb C(x_{E_0},z_{E_0})).             \tag{6}
\]
Indeed the ratios of the two multipliers on those positions are constants and the vectors \(B_j x_l,\ l\in S_0\), span the channels.
Take a basis among them and solve for the row \(z_i^{\mathsf T}\).
The same reasoning applies to every vector in the annihilator of the matrix formed by the **affine position columns alone** in \(A_x\).
That annihilator thus has dimension at most \(q|E_0|\), since the entries on \(E_0\) suffice to determine the vector.

Now keep all curved parameters fixed in (2).
The restricted differential of \(x\) has rank at least \(qn-q|E_0|\).
Including the coordinate differentials of \(\mathcal C_1\) and using (6) on the full parameter space gives
\[
   qn-q|E_0|+|\mathcal C_1|
       \le\operatorname{rank}d(x,t_{\mathcal C_1})
       \le\operatorname{rank}d(x,z)
       \le qn+q|E_0|.
\]
For the first inequality the independent \(dt_e\) used here vanish on the restricted variations.
The second follows from the slopes and the last from rational dependence on \(x,z_{E_0}\).
This improves the previous bound to \(|\mathcal C_1|\le 2qd\).

<a id="vanishing"></a>
## Removing variables that act by zero in one orientation

In the quotient of the differential row space by the span of \(d x_{E_0},d z_{E_0}\), the \(x\)-coordinates outside \(E_0\) have rank deficit at most \(q^2+q|E_0|\), by (3).
Choose an enlargement \(E\) of \(E_0\), with at most \(2(q^2+qd)\) added sites, such that each pair of outside \(x\)-columns is algebraically independent over \(\mathbb C(x_{E_0},z_{E_0})\).
Use the [differential enlargement argument](Yin_C_F0595_v1.md#parameters).
Whenever a set of one or two outside sites has dependent \(x\)-differentials in the current quotient, include those sites and quotient further by just their \(x\)-differentials.
This reduces the remaining deficit by at least one.
Differentiation of a relation of least degree gives the asserted independence once no such set remains.

For a position of \(\mathcal C_0\) with both endpoints outside \(E\), (6) gives
\[
                         x_i^{\mathsf T}T_i^{\mathsf T} B_j x_l=0 .
\]
The two independent columns force \(T_i^{\mathsf T}B_j=0\), so \(z_i^{\mathsf T}B_j=0\).
Adding to \(E\) all sites where any \(z_i^{\mathsf T}B_j\) is zero costs at most \(gb\) sites.
We obtain a set of at most \(d'\) sites meeting every position of \(\mathcal C_0\).

Mark every site and color \((i,j)\) with \(B_j x_i=0\).
For a fixed unmarked \((i,j)\), at most \(b\) positions in \(\mathcal C_0\) at that site and color are possible, since their other endpoints have \(z_l^{\mathsf T} B_j x_i=0\).
Thus among the curved positions at most
\[
                         2qd+gbd'=L
\]
remain after setting aside those with at least one marked endpoint in the indicated color.
This counts all of \(\mathcal C_1\) and uses the meeting set for the remaining positions of \(\mathcal C_0\).

To show that no mark is possible, let \(V_*\subseteq\mathbb C^{qn}\) be the constant subspace of all columns \(b_*\) with \(B_j(b_*)_i=0\) at every mark.
It is nonzero since it contains \(x\) after scalar extension, and it is proper if there is a mark.
All maximal column minors of \(M|_{V_*}\), in a fixed basis of this subspace, vanish identically.
For each curved position set aside, take one marked endpoint \(i\).
The variable in block \((l,i)\) acts by zero on \(V_*\).
Only the scalar in block \((i,l)\) matters, and this scalar varies nontrivially in its own parameter.
If both orientations act by zero the argument still applies.
At each affine position one may likewise use one nonconstant scalar as the free parameter and express the other as an affine function with nonzero slope.
The minors are polynomials in all these independent scalar values, with the remaining at most \(L\) curved variables held fixed.

For any values of the latter in sufficiently small disks the polynomial coefficients must vanish, by the product of infinite images of the separate nonconstant functions.
Indeed the minors are analytic with no denominators in the chosen entries, and identically zero germs vanish on a common product neighborhood for this finite list.
Consequently one can replace every set-aside curved position by a line with both multipliers nonzero, assigning the reverse coordinate arbitrarily along this line.
The restricted matrix is still rank deficient for all current line variables, including after any such freezing of the remaining curved parameters.

Apply the [shifted line result](Yin_C_F0596_v1.md#statement) with the original omissions and the frozen positions, at most \(n/40+L\le n/20\) omissions altogether.
The generic kernel of the full matrix is one-dimensional and has no constant linear relation.
But it has a nonzero vector in \(V_*\) over the rational function field in the line parameters, by vanishing of the restricted minors.
If \(V_*\) is proper this puts the whole kernel in a fixed proper subspace, a contradiction.
Hence there are no marks, and at most \(L\) curved positions in total.

<a id="frozen"></a>
## Freezing the last curved positions

Freeze all the curved positions in small disks.
The remaining affine family has identically zero determinant and at most \(n/20\) omissions including the frozen positions.
The [full alternating identity](Yin_C_F0596_v1.md#restoration) gives a nonzero family \(S_i\) satisfying (1) at these frozen values.
The family is actually the same up to scalar for all the frozen choices.
To see this take the at least \(9n/10\) sites incident to no omission in the affine family.
On this set the diagonal and variable equations alone are precisely the [linear system on a complete subset](Yin_C_F0595_v1.md#argument).
Its solutions have dimension at most one, independently of any off-diagonal constant entries.
A single such site determines every other \(S_l B_j\) by the variable equations, hence every \(S_l\) by the joint image span.
Normalize once at a nonzero entry.

If there were any curved position, its varying contribution to one block of (1) would require
\[
                     w_e(t_e) S_i B_j+
                         v_e(t_e)(S_l B_j)^{\mathsf T}
                                         =\text{constant}.
\]
Both coefficient matrices are nonzero by invertibility of the \(S_i\)'s.
Taking one entry where the second is nonzero and differentiating forces \(v'_e/w'_e\) constant, a contradiction.
This proves the claim on independent analytic parameters.

<a id="sets"></a>
## Returning to arbitrary infinite sets

Suppose now that the original determinant vanishes on the product of the infinite \(A_e\)'s.
We explain how to choose an analytic pair at each position preserving all polynomial identities on that set.
For an infinite subset on a real affine line take the affine pair on that whole line with a complex parameter.
Indeed every polynomial identity on \(\{(w,\bar w):w\in A_e\}\) then holds along the parameter by univariate restriction.

Suppose that no line contains an infinite subset.
If there is no nonzero polynomial identity on the indicated pairs, take the curved pair \(w=t,\ v=t^2\).
Otherwise take a nonzero identity and view it as a polynomial in \(v\) over the field \(\mathbb C(w)\).
Factor it into irreducibles there, clearing denominators and avoiding finitely many first coordinates.
Some irreducible factor \(P(w,v)\) of positive \(v\)-degree vanishes at infinitely many pairs with distinct first coordinates.
Every polynomial identity on the given set is divisible by this factor over \(\mathbb C(w)\).
Indeed otherwise the univariate Euclidean algorithm in \(v\) would express one as a combination of the two, contradicting their infinitely many common pairs after avoiding the finitely many poles.
This argument also gives a nonsingular local branch of \(P=0\).
The derivative in \(v\) is nonzero and coprime to \(P\) in characteristic zero.
Thus at any first coordinate \(w_0\) avoiding the finitely many excluded points from this identity, the coefficient poles and the leading coefficient zeros, the polynomial in \(v\) has a simple root \(v_0\).

For completeness, near that point the map \(v\mapsto v-P(w,v)/P_v(w_0,v_0)\) has derivative in \(v\) of modulus less than \(1/2\) on a sufficiently small closed disk about \(v_0\), uniformly for \(w\) near \(w_0\).
Shrink the \(w\)-disk so the image of \(v_0\) lies within half the radius.
Iteration from \(v_0\) stays in the disk and converges uniformly by the geometric estimate, with holomorphic limit by the Cauchy integral formula on smaller disks.
It gives \(v=v(w)\) with \(P(w,v(w))=0\).
All polynomial identities vanish on this branch by divisibility and continuity at possible poles of the quotient.
Take \(w=w_0+t\).
If \(v(w)\) were affine, its linear equation would divide \(P\) over \(\mathbb C(w)\) by substitution.
The infinitely many pairs above would then satisfy \(\bar w=a w+c\) outside finitely many exceptions.
This is a nontrivial real affine system of equations in the plane with an infinite solution set, so that set is a line.
This contradiction proves that the pair is curved, with both entries nonconstant.

Substitute the chosen pairs successively into the determinant.
At each step fix the other arguments at arbitrary previously substituted parameter values and original pairs in the remaining positions.
The argument in the current pair is a polynomial vanishing at all its original values, so the identity persists.
By the analytic conclusion none of the chosen pairs can be curved.
Hence every \(A_e\) has an infinite subset on a real affine line, and the determinant vanishes on the product of all those full lines.
In particular \(qn\) is odd and the resulting alternating family is unique up to scalar.

Finally fix one present position at any point of its original set, leaving the other lines variable.
The determinant still vanishes identically by the same restriction argument.
The number of omissions has increased by one from at most \(n/40\), so the affine criterion and the uniqueness argument of [the freezing step](#frozen) give the same alternating family as for the full lines.
Thus \(w S_i B_j+\bar w(S_l B_j)^{\mathsf T}\) has the same constant value as on the chosen line.
One scalar component is a nontrivial real affine equation since its coefficient of \(\bar w\) is nonzero.
Its solution set contains that line and cannot contain any other point.
Applying this at every present position proves the necessity of the full line condition.

## Current assessment

[Selected decision](#decision-curves-reviewed)

## Assessment history

### Decision curves-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:12 |
| status | open |
| reason | The derivative ratios of reflected coordinates constrain both kernel vectors. The reduction from independent infinite sets to affine lines, including a single exceptional point, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent sets](#statement) | Full criterion on arbitrary products of infinite supports with the specified omissions, size threshold, lines and ranks. |
| argument | [Analytic parameters](#argument) | Whole proof starting with independent pairs of convergent series, rank and spanning for both vectors. |
| support | [Variable slopes](#count) | Two counts on the positions with nonzero pairings and the choice of references. |
| support | [Zero pairings](#vanishing) | Dependence on a fixed set of sites, linear replacement on the constrained subspace and exclusion of marks. |
| support | [Freezing](#frozen) | Removal of the last curved positions by one alternating family for the constant terms. |
| support | [Arbitrary sets](#sets) | Restriction of identities to analytic pairs and the test for an additional off-line point. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion of the tuple and image dimensions. |
| support | [denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite invertibility as the motivating question. |
| dependency | [shifted line result](Yin_C_F0596_v1.md#statement) | Omission threshold, fixed rows on the kernel and generic nullity. |
| dependency | [kernel differential argument](Yin_C_F0595_v1.md#first) | Free coordinates and rank count when some parameters are held fixed. |
| dependency | [reference-site estimate with missing variables](Yin_C_F0596_v1.md#incidence) | Spanning and recovery of the bound without losses from omitted edges. |
| dependency | [duality](Yin_C_F0424_v1.md#pairs) | Expansion for the transpose tuple. |
| dependency | [differential enlargement argument](Yin_C_F0595_v1.md#parameters) | Differential independence after bounded site enlargement. |
| dependency | [full alternating identity](Yin_C_F0596_v1.md#restoration) | Full constant terms of the alternating identity and restoration across omitted positions. |
| dependency | [linear system on a complete subset](Yin_C_F0595_v1.md#argument) | Uniqueness for the variable and diagonal equations on a complete subset. |

### Decision curves-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:21 |
| status | proved |
| reason | The independent check verifies the constrained-minor argument, uniform spanning and both slope counts, including the passage from polynomial identities to branches and the test for an isolated off-line point. The conclusion concerns identities on products and attainable ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent sets](#statement) | Full criterion on arbitrary products of infinite supports with the specified omissions, size threshold, lines and ranks. |
| argument | [Analytic parameters](#argument) | Whole proof starting with independent pairs of convergent series, rank and spanning for both vectors. |
| support | [Variable slopes](#count) | Two counts on the positions with nonzero pairings and the choice of references. |
| support | [Zero pairings](#vanishing) | Dependence on a fixed set of sites, linear replacement on the constrained subspace and exclusion of marks. |
| support | [Freezing](#frozen) | Removal of the last curved positions by one alternating family for the constant terms. |
| support | [Arbitrary sets](#sets) | Restriction of identities to analytic pairs and the test for an additional off-line point. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion of the tuple and image dimensions. |
| support | [denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite invertibility as the motivating question. |
| dependency | [shifted line result](Yin_C_F0596_v1.md#statement) | Omission threshold, fixed rows on the kernel and generic nullity. |
| dependency | [kernel differential argument](Yin_C_F0595_v1.md#first) | Free coordinates and rank count when some parameters are held fixed. |
| dependency | [reference-site estimate with missing variables](Yin_C_F0596_v1.md#incidence) | Spanning and recovery of the bound without losses from omitted edges. |
| dependency | [duality](Yin_C_F0424_v1.md#pairs) | Expansion for the transpose tuple. |
| dependency | [differential enlargement argument](Yin_C_F0595_v1.md#parameters) | Differential independence after bounded site enlargement. |
| dependency | [full alternating identity](Yin_C_F0596_v1.md#restoration) | Full constant terms of the alternating identity and restoration across omitted positions. |
| dependency | [linear system on a complete subset](Yin_C_F0595_v1.md#argument) | Uniqueness for the variable and diagonal equations on a complete subset. |
| review | [Independent review](../audits/reviews/Yin_R_F0601_v1.md#finding) | Singularity on products of infinite supports with missing entries and the rank on the original product. |
