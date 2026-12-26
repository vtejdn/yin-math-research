---
author: Yin
---

# Derivatives at a bordered trace with independent Gaussian columns

<a id="statement"></a>
## Estimates for a single repeated nonconstant type

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the common flag and separated inputs](Yin_C_F0647_v1.md#statement) with one nonconstant type, of multiplicity \(m\) and single-copy site space \(\mathscr F\) on \(O_1\).
Here \(m\) denotes multiplicity, independently of the size of the original output.
Use (L-off), (D-trunc), arbitrary cross-size coupling, \(Q(s)\) injective at the free tuple, and an active marked letter absent from \(Q\) satisfying the rank condition (1) or [the weaker action test (6)](Yin_C_F0647_v1.md#support).
All these hypotheses are understood on the original numerator and flag.
Write \(\mathcal B\) for the [initial oblique inverse](Yin_C_F0647_v1.md#probes).
Use [the trace criterion](Yin_C_F0646_v1.md#statement) at \(B=\mathcal B\), so
\[
  T=\sum_{\delta=1}^m\mathcal B_{\delta\delta},\qquad
  \mathcal Y_k=\begin{pmatrix}T_k&-U_k\\ V_k&W_k\end{pmatrix}
  =\begin{pmatrix}
       T-TF_k W_k G_k T&-TF_k W_k\\ W_k G_k T&W_k
    \end{pmatrix},\qquad
             W_k=(I+G_k T F_k)^{-1}.
\]
The two independent Gaussian lists of variance \(1/n\) are fresh after the initial data of \(\mathcal B\), using a single prescribed deterministic width \(k=k_n'\) between zero and \(C\log n\), including the possibility of width zero.
Draw all their entries on the full sites before restriction.
They are independent of all candidate data.

There are level-independent orthogonal projections \(\Pi\) on \(\mathscr F\) discarding \(o(n)\) dimensions such that, with \(\gamma=n/(\log n)^6\), almost surely outside area tending to zero on bounded disks simultaneously on the regular sheets,
\[
       \sup_{\|u\|,\|w\|\le1,\ \Pi w=w}
       \left\|\left.\frac{d}{dz'}\mathcal Y_k
         \big(\mathcal B+z'\mathcal B(I_m\otimes u w^*)\mathcal B\big)
                                                \right|_{z'=0}\right\|
             \le e^{200\gamma}\max(1,\|\mathcal Y_k\|) .                \tag{1}
\]
This holds for each such prescribed sequence of widths.
The argument displayed in (1) means taking its partial trace and applying the displayed rational expression with the same \(F_k,G_k\).
We can take these projections in a common physical space repeated on each channel.
The assertion only requires (1) for the whole matrix with **one** norm on the right, which will suffice at the width where all four blocks are bounded.

When \(m=2\), these tests together with the two outside trace bounds give [the full Brown limit](Yin_C_F0646_v1.md#arrays).
The denominator may be singular, the factor extension may be nonsplit and the basis on the two copies need not satisfy a condition beyond the common-unit choice.
The proof of those two trace bounds is given [below](#application).
This supplies a direct test at multiplicity two of bounded algebraic degree even when the final rank cutoff is large.
The [higher derivative proof](Yin_C_F0650_v1.md#statement) already gives the weak convergence conclusion for every fixed multiplicity.

<a id="argument"></a>
<a id="border"></a>
## Realizing the four blocks without increasing the number of copies with the width

Retain \(L\) of the physical comparison, in the chosen bases, with \(G=L^{-1}\).
Let \(J\) insert the nonconstant channels into the middle group, \(I\) extend by zero from \(O_1\), and \(P_X,P_Y\) denote the two initial oblique projections.
Use \(m\) copies of the entire system \(L\) and define fixed maps on these copies
\[
     \mathcal K x=(JI P_Y(e_\delta\otimes x))_{\delta=1}^m,\qquad
     \mathcal H\big((y_\delta)_\delta\big)=
         \sum_{\delta=1}^m(e_\delta^{\mathsf T}\otimes I_{\mathscr F})
                              P_X^* I^* J^* y_\delta .
\]
Then \(\mathcal H(I_m\otimes G)\mathcal K=T\).
Use the square system
\[
        L_k=\begin{pmatrix}
                 I_m\otimes L&\mathcal K F_k\\
                    -G_k\mathcal H&I_k
            \end{pmatrix},\qquad
        \mathcal Y_k=\operatorname{diag}(\mathcal H,I_k)L_k^{-1}
                               \operatorname{diag}(\mathcal K,I_k).    \tag{2}
\]
The notation for \(\mathcal H\) means a map from the list of \(m\) columns to one physical column.
Both identities follow by elimination.
The polynomial \(\det(I+G_k T F_k)\) in Gaussian entries has value one at zero lists for every nonsingular level.
Consequently (2) is defined almost surely at almost every regular level.
This holds simultaneously on the finitely many configurations needed at a size, by conditioning on the arrays and candidate data and then using the independent Gaussian lists.
The matrix \(L_k\) also has a cofactor formula, with \(\Delta_k=\det L_k\) and entries of \(\Delta_k L_k^{-1}\) and \(\Delta_k\) of expression degree \(O(n)\) over the fixed field.
The extra \(k\) positions carry no letter variation.

For an arbitrary fixed \(M\) on the copy space \(\mathbb C^m\otimes\mathscr F\), varying \(\mathcal B\) in direction \(\mathcal B M\mathcal B\) is equivalent for this derivative to varying \(L\) in direction
\[
                         -J I P_Y M P_X^* I^* J^* .
\]
Indeed differentiation of \(G\) inserts the negative of that variation between two \(G\)'s.
All copies are varied together with precisely this same matrix, giving the derivative of (2) by the chain rule.
The outer maps stay fixed.
In particular no differentiation of a sample-dependent kernel or of the chosen channel bases is involved.

<a id="words"></a>
## Directions for the enlarged square

We apply [the simultaneous prescription on both orientations](Yin_C_F0647_v1.md#prescription) to the physical part of the \(m\) copies.
That part has fixed order \(d'=m d\) in channels, independently of \(k\), for the original order \(d\).
Write \(A\) for the original marked coefficient on those \(d\) channels and \(A'=I_m\otimes A\) here.
Use \(C_*,D_*\) for the coordinate maps of [the original measurement (9)](Yin_C_F0647_v1.md#pivots) at the active coefficient of the selected type, and put \(C'=I_m\otimes C_*, D'=I_m\otimes D_*\).
These have inner size \(m^2\), with the first index naming the copy of the entire system and the second naming the nonconstant diagonal factor inside it.
They refer to just one noise letter.
On these copies the desired actions are the direct repetitions, including in particular
\[
                               C'D'=I_m\otimes(C_*D_*).
\]
The two-sided action condition for \(A'\) is the corresponding direct repetition of the one for \(A\).
All scalar and row calculations in the prescription proof apply with the \(m\)-fold repeated tuple.
Indeed the simultaneous algebra acts identically on every direct summand, its selectors and ideals are their direct repetitions, the simple type list is unchanged, and the same separation rules out a transposed simple quotient.
The input and output drive width and all deletion counts are computed with the full \(d'\).
The dimension \(k\) is not part of this width.

To verify the equations for these uses, restrict a solution on a physical right side to the repeated physical blocks.
It solves the repeated equations with that same physical source plus an arbitrary combination of the \(\mathcal K F_k\) columns, from the last \(k\) unknowns.
Similarly a transpose solution uses the transpose of \(G_k\mathcal H\).
On \(O\) all these extra forces lie in the old projection column spans plus the physical Gaussian columns of \(F_k\) or of \(G_k^{\mathsf T}\), masked on the reserved interval and omitted set.
Thus [the admissible Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) applies on both sides.
The rank condition on the **physical** equations is unchanged by taking fixed copies.
The new source counts are bounded by a fixed multiple of \(1+\log n\), within the original deterministic stage widths.
All Gaussian lists for the two orientations are independent before the indicated repetitions.
Use their full prefixes in the available site construction so one choice works for all \(k\).
As in that argument the availability test involves only data exposed before the interior marks.
The inverse responses themselves can use arbitrary coefficients of the supplementary forces.
This verifies precisely the enlarged physical prescription with a bound \(\exp(C(\log n)^3)\) on regular compact sets, with arbitrary fixed site tolerance.

For the other estimates draw fresh Gaussian probe pairs \(f,g\) in \(\mathscr F\oplus\mathbb C^k\).
Write \(x_{\nu,i},y_{\nu,i}\) for the physical column and row at site \(i\) of copy \(\nu\) from
\[
              L_k^{-1}\operatorname{diag}(\mathcal K,I_k)f,\qquad
                  g^*\operatorname{diag}(\mathcal H,I_k)L_k^{-1}.
\]
The physical equations have inhomogeneous sources in the same spans enlarged by the individual Gaussian probe columns on \(O_1\).
The \(k\) new probe coordinates are scalars at the supplementary positions and introduce no further physical columns.
All equations hold for each individual \(\nu\), with the additional sources permitted even when their coefficients are arbitrarily large.
In particular effects of those sources in different copies may be dependent.

Use the same [relative observation and primary site selection](Yin_C_F0647_v1.md#sampling) with the two rows at each site
\[
         (D_* A x_{\nu,i})_{\nu}^{\mathsf T},
                           \qquad (y_{\nu,i} A C_*)_{\nu}
\]
where the blocks on the right are concatenated and on the left the stacked column is transposed.
Include the extra rows from the physical algebras and on the left the rows
\[
         \theta^\mu(g)=
             \left( y_\nu J I P_Y(e_\delta\otimes e_\mu)
                                                  \right)_{\nu,\delta},
                    \qquad e_\mu\text{ a coordinate in }\mathscr F .   \tag{3}
\]
Here \(y_\nu\) is the entire physical row of that copy.
The cost in representing these rows is the same as in that proof for the rows concatenated across left columns.
The common units act on all \(m^2\) copy positions identically.
Testing a scalar row on a combination of the solutions and using the minimal trace therefore recovers every such extra row contracted with that combination.
The last expression also uses \(P_Y\) on the recovered coordinates, of polynomial norm.
The two-range visibility test with these columns is uniform in the coefficients, so it applies to the \(m\) solutions driven by one \(g\) without any independence between their entries.
There is no need to observe all column norms of the unbordered inverse by these probes.
For the first and second matching lists choose \(H_*=m^2\) primary sites, bounding the widths of both concatenations.

For fixed \(f,g\) the heights on a disk \(\mathcal D\) are
\[
       v_0=\log\sup_{8\mathcal D}|\Delta_k|,\qquad
       v_1=\log\sup_{8\mathcal D}
              |\Delta_k|\max(1,\|\mathcal Y_k\|_{\max}),\qquad t=v_1-v_0.
\]
Use the entire list of entries of this external response and the determinant, including the last \(k\) slots.
A primary change affects only the physical coefficient \(A'\).
All other data of the bordered system in (2) are fixed since the letter is absent from \(Q\).
Thus the degree in primary changes after multiplication by the determinant is bounded by \(2d'H_*\) even if \(k\) grows.
This is the rank bound on the physical change and column expansion with one additional rank-one term.
It is independent of the number of entries in the list.
The [choice of primary cubes and heights](Yin_C_F0647_v1.md#cubes) therefore uses fixed counts, and the two normalized mixed bounds are \(e^{2\gamma}, e^{t+2\gamma}\) on the retained sets.
The common equations and extra deletions of [the mixed derivative](Yin_C_F0636_v1.md#statement) have bounded sizes determined by \(d'H_*\) and the two axis counts.
A fixed pair uses one column and one row even on the last \(k\) positions.
The proof of [the matching equations (13)](Yin_C_F0647_v1.md#mixed) uses the two concatenations on all repeated physical positions.
Their spans give the same common solutions, and the second prescription uses the repeated \(C'D'\).
All chosen rows (3) can be required to have coefficient cost at most \(e^{\gamma/100}\) on the selected rows.
This uses their augmented minors in the disk test.

<a id="recovery"></a>
## Passing to an operator when the boundary may depend on the probe

For any array \(\theta=(\theta_{\nu\delta})\) of \(m^2\) scalars put
\[
   L_\theta f=\left(
        \sum_{\nu,\delta}\theta_{\nu\delta}
                           e_\delta^{\mathsf T}D_* A x_{\nu,l}
                    \right)_{l\in O_1},\qquad
   Y_\theta f=\sum_{\nu,\delta}\theta_{\nu\delta}
      (e_\delta^{\mathsf T}\otimes I_{\mathscr F}) P_X^* I^* J^* x_\nu ,
\]
where \(x_\nu\) includes all the physical indices of the indicated solution.
These two maps are linear in \(f\) for each fixed \(\theta\).
Use \(k_n=\lceil(\log n)^{22}\rceil\) independent pairs \((f_j,g_j)\) per width, with \(h_n=\lceil(\log n)^9\rceil\).
Use a further space per observed pair of sites and subspace as in [the secondary transfer](Yin_C_F0647_v1.md#secondary).
For each passing probe and each primary site \(h_i\) take as weights the entries of the concatenation \((y_{\nu,h_i} A C_*)_\nu\).
With \(s=\max(1,\|\mathcal Y_k\|)\) the conclusion is
\[
        \|\pi_{(V')^\perp}\pi_{J'} L_\theta f_j\|\le e^{22\gamma}s     \tag{4}
\]
for a corresponding observed set \(J'\) and subspace \(V'\) on it.
Indeed those weights give exactly the inner scalar in the mixed comparison after the second prescription.
Here \(e^t\le e^{2\gamma}s\) by the two heights at the retained level.
Each probe can use \(O(n^{3/100})\) fixed pairs per disk and each individual pair comes from a list of size at most \(\exp(C n\log n)\) before the probes.

All area estimates here are for one fixed width sequence.
Use the same bounded-overlap grids and simultaneous tests.
The analytic deficit estimates for heights, generic ranks and augmented minors lose a fixed negative power of \(n\), including the submean losses \(O(n^{-1/1000}(\log n)^6)\) on selected disks.
These can all be summed over the probes, as can the joint probability bound \(n^{-6}\) on a disk with goodness at a specified point.
The site tests and visibility statements are simultaneous implications for the prescribed source spans, using the full lists of all the Gaussian columns of these probes to test visibility.
Within each passing disk discard levels failing for more than half of the probe pairs, at cost at most twice the fixed area tolerance.
All \(H_*\) observations for a passing pair are required simultaneously.
Thus (4) holds for at least half the pairs and the row choices in (3) have bounded representations as above.
The retained site lists and their spaces can depend on both probes.

At a fixed level freeze all data except these \(k_n\) pairs.
The weights \(\theta\) have a fixed number of entries.
The [uniform Gaussian test](Yin_C_F0639_v1.md#transfer) gives, outside failure \(O(n^{-20})\),
\[
             s_{h_n}^\downarrow(\pi_{(V')^\perp}\pi_{J'}L_\theta)
                                                     \le e^{40\gamma}s \tag{5}
\]
whenever (4) holds, uniformly in those weights and all individual menu pairs.
Indeed rescale \(\theta\) by \(1/s\) and use the filter with \(2m^2\) real parameters.
The input space includes the \(k\) extra slots and still has dimension \(O(n)\).
The exponent \(h_n\gamma\ge n(\log n)^3\) absorbs all indicated choices.
The member, width and oblique projection data used to define these operator families were fixed before testing.

Now apply [the forcing proof of (19)](Yin_C_F0647_v1.md#forcing), with the following details for the enlarged square.
For arbitrary \(\theta\) and arbitrary \(f=(f_{\rm phys},f_{\rm ext})\), the \(\delta\)-th of \(m\) copies of the original physical system is fed the column \(\sum_\nu\theta_{\nu\delta}x_\nu\).
Use the same fixed scalar observation row \(e_\delta^{\mathsf T}D_* A\) on this copy and sum.
The algebra and last quotient of this observation are unchanged.
The resulting scalar is \(L_\theta f\), and the last quotient also reads the physical channels in \(Y_\theta f\) before \(P_X^*\).
The equations on \(O\) have the form of (20) in that proof, with a sitewise channel map of \(f_{\rm phys}\) and omitted ranges comprising the original ranges, the relevant projection columns and the \(F_k\) columns.
In fact the border in each \(L\) vanishes on all these sources by the [projected middle calculation](Yin_C_F0628_v1.md#middle).
The last \(k\) variables, including all effects of \(f_{\rm ext}\), only supply coefficients of \(\mathcal K F_k\) in the physical equations.
The omitted scalar columns are independent of every probe pair.

By (5) with the normalization \(1/s\), on a subspace of codimension at most \(h_n+\dim V'\) the observation divided by \(s\) on \(J'\) has norm at most \(e^{40\gamma}\|f\|\).
Restrict to \(f_{\rm ext}=0\) in this assertion.
The codimension in the remaining input has the same upper bound.
Use [the sparse forcing argument](Yin_C_F0639_v1.md#forcing) with these physical inputs.
The added \(F_k\) columns vanish in the first range and fit in the omitted independent columns of the second, just as for the projection columns.
The \(h_n+\dim V'+1\) selected input sites fit the same exterior bounds.
Consequently the sitewise forcing map on the quotient divided by \(s\) has norm at most \(e^{42\gamma}\).
For general \(f\), including arbitrary \(f_{\rm ext}\), the omitted-column estimate on the final quotient gives
\[
  \operatorname{dist}(Y_\theta f,E(J',V')^{p_*})
          \le e^{60\gamma}
                       \big(s\|f\|+\|\pi_{(V')^\perp}\pi_{J'}L_\theta f\|\big)
                                                                        \tag{6}
\]
where \(p_*\) is the order of the single type.
The spaces use only the fixed data before all probe pairs.
They consist of a common space of arbitrarily small dimension fraction and \(O(n^{1/10}\dim V')\) further dimensions each.
Use the same omitted-site column realization and [recovery theorem](Yin_C_F0622_v1.md#statement) as in the forcing proof.
No estimate on the size of the weights or last \(k\) unknowns has been used.

<a id="transfer"></a>
## Recovering the derivative in all independent probe coordinates

For a successful pair \(j\) use the sum \(E_j\) of the spaces for its \(H_*\) observations.
Write \(P_{E'}\) for projection off a physical subspace \(E'\), repeated on all the needed channels.
By representing (3) on the rows in (4), for every \(\mu\) we get
\[
  \begin{split}
   s_{1+H_* h_n}^\downarrow(P_{E_j}Y_{\theta^\mu(g_j)})
                           &\le e^{110\gamma}s,\\
          \|P_{E_j}Y_{\theta^\mu(g_j)} f_j\|
                           &\le e^{110\gamma}s .                       \tag{7}
  \end{split}
\]
Indeed intersect the small singular subspaces for the \(H_*\) operators in (5), and then use (6) on that intersection.
On the actual probe use (4), (6) and its polynomial norm.
The row combination costs at most \(e^{\gamma/100}\).
A single such sum of spaces still comes from a list of cardinality at most \(\exp(C'n\log n)\).

Use the [two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) for \(\omega=(f,\bar g)\).
Here the first polynomial is simply \(\theta^\mu(g)/s\), linear in \(\bar g\), of coefficient span at most \(m^2\).
The second is a fixed projection of \(Y_{\theta^\mu(g)/s} f\), bilinear in the two independent groups.
To be explicit, choose a maximum-volume basis of the first polynomial's values among successful probes and sum the corresponding \(E_j\)'s to form \(E_\circ\).
Every coefficient of that polynomial is a combination of these values with coefficients of modulus at most \(m^2 e^{2\gamma}\) off the exceptional probability in the first recovery.
By (7), beyond \(m^2 H_* h_n\) ranks each corresponding projected operator has norm at most \(e^{115\gamma}\).
For every possible \(E_\circ\), fixed prior to the probes, take the leading output spaces to that rank for a maximum-volume basis of the coefficient vectors, and let \(L'\) be their sum.
The remaining error has norm at most \(e^{116\gamma}\) for each coefficient by replacement, on the actual \(E_\circ\).
The spaces \(L'\) have dimension \(O(h_n)\) and the number of choices including all \(\mu\) is \(\exp(O(n\log n))\).

The second recovery applies to \(\pi_{L'}P_{E_\circ}Y_{\theta^\mu(g)/s} f\) simultaneously for that list and every subset of at least half the probes.
Each coefficient is a combination of the values there with sum of absolute coefficients at most \(e^{2\gamma}\).
Project further off \(E_*\), the sum of all the selected spaces over the disks and tests.
The contributions on \(I-\pi_{L'}\) are bounded by the preceding error, times a polynomial for evaluations, and the full evaluations after projection are bounded by (7).
We obtain a bound \(e^{125\gamma}s\) for every coefficient of \(P_{E_*}Y_{\theta^\mu(g)} f\).
The argument uses the two groups of independent Gaussian variables of total length \(O(n)\), with a fixed degree and fixed number of initial weights.
Both exceptional probabilities are \(O(n^{-20})\) at each level, also after allowing the polynomial number of \(\mu\)'s, by the net bounds in that proof.
The extra \(k\) entries in each group obey the same small-ball and norm assumptions.

Expanding (2) at the variation (4) in the trace criterion with \(u=e_\mu\) gives the scalar
\[
      \sum_{\nu,\delta}
       (y_\nu J I P_Y(e_\delta\otimes e_\mu))\,
             w^*(e_\delta^{\mathsf T}\otimes I_{\mathscr F})
                                P_X^* I^* J^* x_\nu
                   =w^*Y_{\theta^\mu(g)} f
\]
when tested against \(g^*,f\).
Thus the coefficient bound gives (1) by expansion on the two external coordinates and then on \(\mu\), at polynomial cost.
Integrate before imposing the chosen spaces, use summability after Markov at area \(n^{-2}\) and take the ordinary exhaustion by stages.
As in [the basic assembly](Yin_C_F0647_v1.md#assembly) the lost dimensions beyond the common space of arbitrarily small fixed fraction are at most \(O(k_n n^{0.18})\), from the disks, pairs, site lists and dimension bounds.
The resulting level-independent projection can be further restricted at no cost in (1).

<a id="width"></a>
## Using one prescribed width

We give a width estimate for (2) which avoids combining any growing number of area allowances.
For any fixed matrix \(T\) on a space of dimension \(d_{\rm phys}=O(n)\) and \(1\le k\le\min(d_{\rm phys},C\log n)\), take independent \(F_k,G_k\) as above.
Then except with probability \(O(n^{-12})\)
\[
                     \|\mathcal Y_k\|\le n^{30}
                                      \max(1,s_{k+1}^\downarrow(T)).   \tag{8}
\]
There is no gap requirement on the singular values.

In fact condition on \(F_k\) and let \(T F_k=X\Sigma Y^*\) be a singular decomposition with \(k\) orthonormal columns on the left, filling zero singular values as necessary.
Then
\[
            U_k=X\Sigma (I+Y^*G_k X\Sigma)^{-1}Y^* .
\]
If \(\Sigma\) is invertible the middle matrix is \((\Sigma^{-1}+Y^*G_k X)^{-1}\).
In general restrict the formula to the positive singular coordinates.
The middle matrix vanishes on the remaining columns and rows by block triangularity, and the same formula holds on the positive coordinates with the corresponding principal block.
The matrix added to the inverse diagonal there is a square circular Gaussian matrix of variance \(1/n\).
The [column distance bound](Yin_C_F0624_v1.md#pencil) applies unchanged to any deterministic translates of independent Gaussian columns.
Indeed when testing distance to the span of the other columns one projects onto a single unit normal.
The translated scalar has density at most \(n/\pi\) regardless of its center.
Thus \(\|U_k\|\le n^{10}\) except with probability at most \(k^2 n^{-19}\).
Transposing and conditioning on \(G_k\) instead gives the same bound on \(V_k\).
On additionally bounding the two original norms by \(n\), we have \(\|W_k\|\le 1+n^{11}\) by \(W_k=I-G_k U_k\).

Project \(F_k\) onto the first \(k\) right singular vectors of \(T\).
The resulting square matrix has inverse norm at most \(n^{10}\) with the same failure bound.
For every unit input \(x\) there is therefore \(c\) with \(\|c\|\le n^{10}\) such that \(x-F_k c\) lies in the tail.
Use
\[
                   T_k=(I-U_k G_k)T,\qquad T_k F_k=U_k .
\]
The two parts of \(T_k x\) have norms bounded by \(n^{20}\) and \((1+n^{11})^2 s_{k+1}^\downarrow(T)\), respectively.
The Gaussian norm tails are smaller than any fixed negative power, proving (8).

<a id="application"></a>
## Passing to two copies

For the initial \(\mathcal B\) the rank and similarity bounds (1) of the trace criterion hold by [its application to the oblique inverse](Yin_C_F0646_v1.md#arrays).
Take \(k=m\lceil C'\log n\rceil\) there.
For all sufficiently large sizes \(k\le d_{\rm phys}\).
By partial trace invariance and [the singular value estimate for \(T\)](Yin_C_F0646_v1.md#argument) the logarithm of \(\max(1,s_{k+1}^\downarrow(T))\) is \(O((\log n)^2)\) on the retained sets.
Use (8) at this one width before imposing the probe estimates.
After integration on bounded disks, the same summability gives \(\|\mathcal Y_k\|\le e^\gamma\) on the retained sets almost surely.
Thus at this width (1) here gives (5) of the trace criterion with \(H=e^{210\gamma}\), by the norm bound on the whole block matrix and the fact the right side there contains a maximum with one.
The width is fixed independently of \(T\) and the probes.
All widths appearing in the proof refer to this same choice.

For (3) there use [the determinant test (11)](Yin_C_F0646_v1.md#first).
It is a polynomial of degree \(m\) in the matrix evaluations with \(m\) left vectors in the full copy space and just one right vector on \(\mathscr F\).
Use separate left slot variables for each component on a copy.
Allowing independent unit-ball components increases the original supremum by at most \(m^{m/2}\) by homogeneity in each left slot vector.
The [polynomial derivative estimate](Yin_C_F0648_v1.md#polynomials) therefore gives that test with at most this additional loss.
The [reversed endpoint](Yin_C_F0648_v1.md#dual) gives the transpose version with the conjugated projection, since the determinant polynomial at the transpose uses transposed entries with the roles of the left and right vectors exchanged.
We obtain (3) with \(H=e^{230\gamma}\) on taking one further common compression.

When \(m=2\), (7) of the trace criterion and [the fixed common rank comparison](Yin_C_F0639_v1.md#statement) give the weak limit on the original samples.
The proof of that criterion uses (5) only at a width with the four size bounds and with both Gaussian norms bounded, and (8) above supplies this at our single width.
In particular the assumed estimates on the actual arrays have been used at precisely that width.

## Current assessment

[Selected decision](#decision-bordered-reviewed)

## Assessment history

### Decision bordered-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:55 |
| status | open |
| reason | The repeated physical system realizes one bordered trace and a Gaussian column estimate selects a single width without needing a gap between consecutive singular values. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Derivative at a prescribed width](#statement) | Four blocks of the bordered trace with one common normalization, fixed-width estimate and application to multiplicity two. |
| argument | [Realization](#argument) | Whole proof, from the repeated physical system to the common determinant. |
| support | [Common directions](#words) | Prescriptions and primary selection with supplementary columns. |
| support | [Weighted operators](#recovery) | Gaussian implication and forcing estimate for the enlarged system. |
| support | [Coefficient recovery](#transfer) | Both coordinate recoveries and the level-independent projection. |
| support | [One width](#width) | Bound (8) with no condition on the leading singular values. |
| support | [Application](#application) | Three hypotheses of the two-copy criterion on the same initial spaces. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full-sequence prescription. |
| dependency | [the common flag and separated inputs](Yin_C_F0647_v1.md#statement) | Separated flag with a marked letter outside the denominator. |
| dependency | [the weaker action test (6)](Yin_C_F0647_v1.md#support) | Action condition in place of the rank equality. |
| dependency | [initial oblique inverse](Yin_C_F0647_v1.md#probes) | Initial kernel and oblique projections. |
| dependency | [the trace criterion](Yin_C_F0646_v1.md#statement) | Four-block formula and trace criterion for the common determinant. |
| dependency | [its application to the oblique inverse](Yin_C_F0646_v1.md#arrays) | Nullity, cutoff and application to singular levels. |
| support | [higher derivative proof](Yin_C_F0650_v1.md#statement) | Context for the alternative proof at a fixed multiplicity. |
| dependency | [the simultaneous prescription on both orientations](Yin_C_F0647_v1.md#prescription) | The mixed changes on two directions of one marked letter. |
| dependency | [the original measurement (9)](Yin_C_F0647_v1.md#pivots) | Minimal rows and the concatenated measurement on all repeated solutions. |
| dependency | [the admissible Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) | Permitted Gaussian and masked supplementary channels. |
| dependency | [relative observation and primary site selection](Yin_C_F0647_v1.md#sampling) | Common rows from the physical systems and the augmented minors. |
| dependency | [choice of primary cubes and heights](Yin_C_F0647_v1.md#cubes) | Heights and comparison at primary changes of fixed rank. |
| dependency | [the mixed derivative](Yin_C_F0636_v1.md#statement) | Determinant and cofactor estimates before subtraction. |
| dependency | [the matching equations (13)](Yin_C_F0647_v1.md#mixed) | Simultaneous matching on the full repeated list. |
| dependency | [the secondary transfer](Yin_C_F0647_v1.md#secondary) | Recovering the prescribed leaf variable across marked packets. |
| dependency | [uniform Gaussian test](Yin_C_F0639_v1.md#transfer) | Weighted operator family tested on a single Gaussian vector. |
| dependency | [the forcing proof of (19)](Yin_C_F0647_v1.md#forcing) | Reading the quotient from the scalar observations. |
| dependency | [projected middle calculation](Yin_C_F0628_v1.md#middle) | Effect of the border on projected input columns. |
| dependency | [the sparse forcing argument](Yin_C_F0639_v1.md#forcing) | Constraining the forcing terms on a small set of input coordinates. |
| dependency | [recovery theorem](Yin_C_F0622_v1.md#statement) | Sublinear dimension and error bounds after the common removals. |
| dependency | [two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Coefficient interpolation despite adaptive selection of the output projections. |
| dependency | [the basic assembly](Yin_C_F0647_v1.md#assembly) | Passing to all disks and sublinear losses. |
| dependency | [column distance bound](Yin_C_F0624_v1.md#pencil) | Small ball estimate for Gaussian columns, also used with translates. |
| dependency | [the singular value estimate for \(T\)](Yin_C_F0646_v1.md#argument) | Cutoff of the tail after the partial trace. |
| dependency | [the determinant test (11)](Yin_C_F0646_v1.md#first) | First derivative detects the partial trace on either side. |
| dependency | [polynomial derivative estimate](Yin_C_F0648_v1.md#polynomials) | First variation for one common input variable and a determinant of rows. |
| dependency | [reversed endpoint](Yin_C_F0648_v1.md#dual) | The derivative with reversed endpoint restriction. |
| dependency | [the fixed common rank comparison](Yin_C_F0639_v1.md#statement) | Fixed rank suffices at this multiplicity. |

### Decision bordered-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:06 |
| status | proved |
| reason | The independent review verifies the physical equations, both coefficient recoveries and the single-width trace identity. The bounded degrees concern the primary changes and fixed probe tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Derivative at a prescribed width](#statement) | Four blocks of the bordered trace with one common normalization, fixed-width estimate and application to multiplicity two. |
| argument | [Realization](#argument) | Whole proof, from the repeated physical system to the common determinant. |
| support | [Common directions](#words) | Prescriptions and primary selection with supplementary columns. |
| support | [Weighted operators](#recovery) | Gaussian implication and forcing estimate for the enlarged system. |
| support | [Coefficient recovery](#transfer) | Both coordinate recoveries and the level-independent projection. |
| support | [One width](#width) | Bound (8) with no condition on the leading singular values. |
| support | [Application](#application) | Three hypotheses of the two-copy criterion on the same initial spaces. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full-sequence prescription. |
| dependency | [the common flag and separated inputs](Yin_C_F0647_v1.md#statement) | Separated flag with a marked letter outside the denominator. |
| dependency | [the weaker action test (6)](Yin_C_F0647_v1.md#support) | Action condition in place of the rank equality. |
| dependency | [initial oblique inverse](Yin_C_F0647_v1.md#probes) | Initial kernel and oblique projections. |
| dependency | [the trace criterion](Yin_C_F0646_v1.md#statement) | Four-block formula and trace criterion for the common determinant. |
| dependency | [its application to the oblique inverse](Yin_C_F0646_v1.md#arrays) | Nullity, cutoff and application to singular levels. |
| support | [higher derivative proof](Yin_C_F0650_v1.md#statement) | Context for the alternative proof at a fixed multiplicity. |
| dependency | [the simultaneous prescription on both orientations](Yin_C_F0647_v1.md#prescription) | The mixed changes on two directions of one marked letter. |
| dependency | [the original measurement (9)](Yin_C_F0647_v1.md#pivots) | Minimal rows and the concatenated measurement on all repeated solutions. |
| dependency | [the admissible Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) | Permitted Gaussian and masked supplementary channels. |
| dependency | [relative observation and primary site selection](Yin_C_F0647_v1.md#sampling) | Common rows from the physical systems and the augmented minors. |
| dependency | [choice of primary cubes and heights](Yin_C_F0647_v1.md#cubes) | Heights and comparison at primary changes of fixed rank. |
| dependency | [the mixed derivative](Yin_C_F0636_v1.md#statement) | Determinant and cofactor estimates before subtraction. |
| dependency | [the matching equations (13)](Yin_C_F0647_v1.md#mixed) | Simultaneous matching on the full repeated list. |
| dependency | [the secondary transfer](Yin_C_F0647_v1.md#secondary) | Recovering the prescribed leaf variable across marked packets. |
| dependency | [uniform Gaussian test](Yin_C_F0639_v1.md#transfer) | Weighted operator family tested on a single Gaussian vector. |
| dependency | [the forcing proof of (19)](Yin_C_F0647_v1.md#forcing) | Reading the quotient from the scalar observations. |
| dependency | [projected middle calculation](Yin_C_F0628_v1.md#middle) | Effect of the border on projected input columns. |
| dependency | [the sparse forcing argument](Yin_C_F0639_v1.md#forcing) | Constraining the forcing terms on a small set of input coordinates. |
| dependency | [recovery theorem](Yin_C_F0622_v1.md#statement) | Sublinear dimension and error bounds after the common removals. |
| dependency | [two coefficient recoveries](Yin_C_F0648_v1.md#interpolation) | Coefficient interpolation despite adaptive selection of the output projections. |
| dependency | [the basic assembly](Yin_C_F0647_v1.md#assembly) | Passing to all disks and sublinear losses. |
| dependency | [column distance bound](Yin_C_F0624_v1.md#pencil) | Small ball estimate for Gaussian columns, also used with translates. |
| dependency | [the singular value estimate for \(T\)](Yin_C_F0646_v1.md#argument) | Cutoff of the tail after the partial trace. |
| dependency | [the determinant test (11)](Yin_C_F0646_v1.md#first) | First derivative detects the partial trace on either side. |
| dependency | [polynomial derivative estimate](Yin_C_F0648_v1.md#polynomials) | First variation for one common input variable and a determinant of rows. |
| dependency | [reversed endpoint](Yin_C_F0648_v1.md#dual) | The derivative with reversed endpoint restriction. |
| dependency | [the fixed common rank comparison](Yin_C_F0639_v1.md#statement) | Fixed rank suffices at this multiplicity. |
| review | [Independent review](../audits/reviews/Yin_R_F0662_v1.md#finding) | Independent review of the derivative of a bordered partial trace and the two-copy application. |
