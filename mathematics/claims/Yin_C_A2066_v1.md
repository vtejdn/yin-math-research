---
author: Yin
---

# Simultaneous estimates on virtually abelian cosets in a nonabelian ambient group

A sum of unbounded coefficients can be known only up to errors small in measure, with a different approximation at each height.
We give conditions for one correction on the actual intersection cosets to have controlled error at every height.
The subgroups carrying the coefficients need not commute with one another or have any common infinite subgroup.
One of the applications is to the common terms in the [two-list argument of C1930](Yin_C_A1930_v1.md#the-two-lists).

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), and the elimination problem in [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
For [A0001](../tasks/Yin_T_A0001_v1.md#contract) this also concerns the possible coefficients of a projection covered by subgroup cosets.
Two ingredients will be used at different stages.
The [estimate on a compact group](Yin_C_A2064_v1.md#statement) controls the transfer of a term to the remaining positions.
The [selection from a sequence of differences](Yin_C_A2065_v1.md#statement) permits taking the rank limit when the approximants vary.

## Statement

Let \(G\) be any discrete group with left regular representation, group trace \(\tau\) and affiliated algebra \(U_G=L^0(\mathcal N(G))\).
For \(C=gH\) write \(V(C)=gU_H\), and set \(V(\varnothing)=0\).
Use
\[
            D_t(X)=\tau\min(1,|X|^2/t^2)\quad(t>0),\qquad
                  D_0(X)=\operatorname{rk}X
\]
where rank is the trace of the right support.
For finite nonempty lists \(C_{ai}\), \(1\le a\le r\), of left cosets put
\[
  \mathcal S_a=\sum_i V(C_{ai}),\qquad
  F_I=\bigcap_{a=1}^r C_{a i_a},\qquad
  F=\bigcup_I F_I,\qquad
  \mathcal S_F=\sum_I V(F_I).
\]
Here \(I\) ranges over all choices of one position per list.

Assume any one of the following.

1. One list consists of cosets of virtually abelian groups.
   The remaining lists are arbitrary.
2. In each list at most one position has no virtual abelianness assumption.
3. \(F\) is contained in the union of \(h\) left cosets of **one** virtually abelian subgroup.
   The original lists are arbitrary.

For every \(X\in U_G\) there is **one** \(B\in\mathcal S_F\) such that
\[
       \boxed{\quad D_t(X-B)\le K\sum_{a=1}^r
               \inf_{Y\in\mathcal S_a}D_t(X-Y)
                            \qquad(0\le t<\infty).\quad}              \tag{1}
\]
The constant depends only on the list lengths and the indices of abelian subgroups in the stipulated virtually abelian groups, including the covering length \(h\) in case 3.
In particular
\[
          \bigcap_a \overline{\mathcal S_a}^{\,\mathrm{measure}}
                             =\mathcal S_F .                         \tag{2}
\]
There are no restrictions on the ambient group in this statement.
Writing a right coset as a left coset by conjugation is allowed throughout, and the cover in case 3 may instead use right cosets of one subgroup by taking adjoints.

Every member of \(\mathcal S_F\) admits one expression \(B=\sum_I B_I\), \(B_I\in V(F_I)\), with
\[
                        \sum_I D_t(B_I)\le K D_t(B)
                                    \qquad(0\le t<\infty).            \tag{3}
\]
In particular this holds on a single list with at most one unrestricted position.
For such a single list \(\mathcal S\), if
\[
          X-A_n=L_n+R_n,\qquad A_n\in\mathcal S,\qquad
          L_n\to0\ \text{in measure},\qquad \operatorname{rk}R_n\le\rho ,
\]
then some \(A\in\mathcal S\) has \(\operatorname{rk}(X-A)\le K\rho\).

In (1) with arbitrary fixed competitors \(Y_a\in\mathcal S_a\), one may replace each infimum by \(D_t(X-Y_a)\).
Both this inequality and (3) then hold for the same choices with the functionals
\[
              \tau |\,\cdot\,|^p\quad(0<p\le2),\qquad
                \tau\log(1+|\,\cdot\,|^2/u^2)\quad(u>0).
\]
The assertions extend to fixed rectangular matrix sizes with summed traces, allowing dependence of \(K\) on the sizes.
They give upper-tail control for an inverse when the estimates are applied to that inverse.
They do not control small positive singular values merely from a cover of the input.

## Argument

### Reductions and scale estimates

We use [C1928 (3)](Yin_C_A1928_v1.md#elementary-scale-comparisons) throughout.
In particular \(D_t\) of a sum of \(s\) terms is bounded by \(s^2\) times the sum of their costs, multiplication by contractions is allowed, and adding a term of rank \(q\) increases \(D_t\) by at most \(q\).
All these comparisons also hold at zero.
Subgroup inclusions preserve the spectral laws.
For \(t>0\), \(D_t\) is continuous in measure by singular-value comparison.
Indeed the upper tail at height \(u+\epsilon\) is at most that of the comparison operator at \(u\) plus the tail of the difference at \(\epsilon\), by intersection of the low subspaces.
Use both directions at continuity points of the limiting tail, then integrate the tails at \(t\sqrt v\) over \(0<v<1\).

It suffices to work in a countable group.
For a given \(X\) take for each list countably many near minimizers at every positive rational height and at zero, with their expressions.
Include all their coset representatives, finite transversals for the chosen abelian subgroups, and representatives of any auxiliary cover.
By [the cutoff argument in C2062](Yin_C_A2062_v1.md#replacing-a-lamp-by-a-character) each individual coefficient and \(X\) are carried by countable subgroups.
Take the subgroup generated by these countably many labels and representatives and intersect each original subgroup with it.
Each new index is at most the original one.
All required costs are unchanged at the indicated heights by construction, and the positive heights follow from the comparisons
\[
                  D_b\le D_a\le (b/a)^2D_b\qquad(0<a\le b)
\]
which persist for infima.
For statements involving given expressions or sequences include their countably many inputs as well.
A coset in the countable subgroup obtained by intersection carries coefficients in the original coset space.

By [C2062 (6)](Yin_C_A2062_v1.md#passing-to-a-finite-index-subgroup-and-eliminating-the-positions) refine each stipulated virtually abelian coset into left cosets of an abelian subgroup of finite index.
The sum space does not change, and the intersection cosets after refinement are contained in the original ones.
Estimates on pieces pass to grouped pieces by the sum bound.
In case 3 use the same subgroup throughout the refined cover.
Constants denoted by \(K\) below can increase as functions only of the permitted parameters.

### One independent lamp and arbitrary coefficients

Adjoin independent families of lamps of order two, a direct sum over each specified \(G\)-set, with \(G\) acting by translation.
Allow each family to use a finite tuple of sites on separate \(G\)-sets.
Use
\[
                        T Z=u Z v^{-1}
\]
where \(u,v\) are the products of the lamps in that family at the target and initial sites.
These are commuting involutions for different families.
For group elements \(x\) not involving the given family, \(T x=x\) precisely if \(x\) sends the tuple of initial sites to the tuple of target sites by its acting label.
The set \(C\) of such \(x\) in the group without this family is a coset or is empty.
With other lamps present this is the inverse image of the corresponding set of acting labels.
The same assertions hold if the acting group is first restricted to a subgroup.

For \(Z\) affiliated to the group without this family,
\[
           \text{some }Z_C\in V(C)\text{ satisfies }\quad
            D_t(Z-Z_C)\le K D_t((1-T)Z)\qquad(t\ge0).                \tag{4}
\]
In fact in the two by two matrix algebra take the algebra over the group without this family and its conjugate by \(\operatorname{diag}(u,v)\).
Their trace square projections are coordinate restrictions to two supports in each entry, so commute and multiply to the projection on the intersection.
In the upper right corner the common support is exactly \(C\), since a label without these lamps survives the translation without them only if the translated label is identical.
This is the [matrix argument in C1928 (7)](Yin_C_A1928_v1.md#removing-all-the-empty-intersections).
Apply [C1931 (3)](Yin_C_A1931_v1.md#a-choice-for-conditional-cancellation) to two matrices with only upper right entries \(Z,-TZ\), over the respective algebras.
Take the upper right corner of the first correcting element.
It lies in \(V(C)\) by bounded cutoffs in the intersection followed by passage to the limit in measure, using that a single coset space is closed by completeness of the subgroup affiliated algebra.
Corner compression gives (4), including rank by the limit at zero.
Conversely \(T\) fixes \(V(C)\) by Fourier restriction on bounded elements and passage to the limit.

### A term on one abelian coset

Suppose \(C=gH\) with \(H\) abelian, and let \(B_j=b_j L_j\) be any other cosets.
Take \(Y=gf\in V(C)\), \(Y_j\in V(B_j)\), and let \(M=Y+\sum_j Y_j\).
On \(g^{-1}M\) apply the product of \(1-T_j\) for independent families at the sites \(g^{-1}b_j L_j,L_j\) on \(G/L_j\).
The result is the same as on \(f\), and has \(D_t\) at most \(K D_t(M)\).
It belongs to the subgroup with acting group \(H\) and all the lamps.

We replace these factors successively as in [C2062 (4)](Yin_C_A2062_v1.md#replacing-a-lamp-by-a-character).
At each step let \(Z\) be the result with just the current factor omitted, keeping the previous replacements.
It involves no lamps of that family.
If \(H\cap g^{-1}B_j=\varnothing\), (4) permits removing the factor at cost bounded by the same type of constant.
Otherwise write \(H\cap g^{-1}B_j=h_j E_j\), \(E_j=H\cap L_j\).
For \(w\in E_j^\perp\) let \(R_{-w}\) multiply each label projecting to \(h\) by \(\overline{w(h)}\).
This is a trace-preserving automorphism of the smaller algebra and fixes the lamps.
The operator \(w(h_j)R_{-w}-1\) thus commutes with the other factors and annihilates \(Z_C\) of (4) for the corresponding inverse image.
Applying it to \(Z-Z_C\) bounds the cost of the new product by a constant times the cost of the previous product.
All bounds are independent of \(w\).

After all substitutions and integration in the characters this gives
\[
                       D_t(\Delta f)\le K D_t(M)\qquad(t\ge0),        \tag{5}
\]
where \(\Delta\) is the [product in C2064](Yin_C_A2064_v1.md#statement) for the nonempty intersections in \(H\).
Here \(U_H\) is identified by Fourier transformation with \(L^0(\widehat H)\).
Apply C2064 (1) and translate back.
There are \(A_j\in V(C\cap B_j)\) such that
\[
            D_t\left(Y-\sum_j A_j\right)\le K D_t(M)
                                       \qquad(t\ge0).                 \tag{6}
\]
The element subtracted is the same at every height.
No assumed estimate on the \(Y_j\) was used.

### Elimination at all heights and for a sequence

First consider any single list with at most one unrestricted position.
Apply (6) to one abelian term of any expression, keep the residual on its original coset and add the transferred terms to the remaining positions.
The new total at the latter positions is the old total minus this residual, with cost at most \(K\) times that of the old total simultaneously at all heights.
Repeat until at most one position is left.
This proves (3) for the single list.
In particular its space \(\mathcal S\) is closed in measure.
For a convergent sequence in the space choose successive differences of a subsequence so small in \(D_1\) that the costs of each component in (3) are at most \(2^{-4n}\) at step \(n\).
The trace of the part of its modulus above \(2^{-n}\) is then at most \(2^{-2n}\).
The series of each type of component converges in measure, by intersecting the low right cuts on each tail and using completeness.
Its limit belongs to the corresponding closed single coset space.
Adding the initial tuple gives the required representation.

For the approximate rank assertion take the list already refined, and induct on its length.
For an empty list the tail comparison at each fixed \(t\), followed by \(t\downarrow0\), gives \(\operatorname{rk}X\le\rho\).
For a single coset translate to a subgroup and use [the rank test of C1931](Yin_C_A1931_v1.md#an-approximate-rank-test-in-any-inclusion).
Otherwise write \(A_n=g f_n+Z_n\) with \(gf_n\) on the first abelian coset and \(Z_n\) on the remaining list.
Apply (5) to differences of these expressions.
For each fixed \(t>0\),
\[
    \lim_{k\to\infty}\sup_{n,l\ge k} D_t(\Delta f_n-\Delta f_l)
                       \le K\rho .
\]
Indeed \(A_n-A_l\) is a difference of errors with total rank contribution at most \(2\rho\) and a term tending to zero in measure uniformly on the tails.
The product in (5) uses the same restricted cosets throughout.
By [C2065 (1)–(3)](Yin_C_A2065_v1.md#statement) there is one \(f\in U_H\) and
\[
           f_n=f+s_n+a_n+b_n,\qquad
           a_n\to0\ \text{in measure},\qquad
           \limsup_n\operatorname{rk} b_n\le K\rho ,
\]
where \(g s_n\) belongs to the sum on the intersections with the other positions.
It therefore transfers into \(Z_n\).
For \(X-gf\) we obtain approximants on the shorter list with a vanishing error and a rank error of upper limit at most \(K\rho\).
For \(\rho>0\) discard an initial segment and double the bound.
For \(\rho=0\) the rank errors go to zero in measure and are included in the vanishing errors.
Induction proves the assertion.

### One comparison of two lists

Suppose first that the first list consists of abelian cosets or that each list has at most one unrestricted position.
Write \(Y,Z\) for the two sums and form the expression for \(M=Y-Z\) on the combined list.
Eliminate abelian terms by (6) in succession.
Whenever a transfer passes between the two lists record its contribution with the sign giving the decrease in the current first-list sum.
The total of these contributions belongs to the sum on the intersections.
Transfers within one list leave its sum unchanged before removing the residual.
All removed residuals cost at most \(K D_t(M)\) by the same iteration as above.

Stop if the first list is exhausted or if at most one position remains in each list.
If there is just one remaining term its cost is bounded by the current total cost.
When there are two, one in each list, apply [C1931 (1)](Yin_C_A1931_v1.md#commensurate-directions) to the current first term and the two singleton lists.
There is just one possible nonempty intersection, so the common subgroup in that result is its stabilizer, with index one.
The distance from the first term to the second space is bounded using the negative of the second term.
If the intersection is empty use [C1928 (1)](Yin_C_A1928_v1.md#statement) with the empty common part.
This gives a last transfer with both residual costs bounded by \(K D_t(M)\).

Writing \(B\) for the sum of the signed transfers across lists gives
\[
                    D_t(Y-B)+D_t(Z-B)\le K D_t(Y-Z)
                                                   \quad(t\ge0).     \tag{7}
\]
Indeed the discrepancy on the first list is the sum of the residuals removed from it, and subtracting the original difference gives the discrepancy on the second.
If the first list is exhausted when many second positions remain, this last observation still applies.
Intersecting two lists under the first condition gives an abelian list, and under the second gives at most one unrestricted position in the intersection list.
Thus with arbitrary fixed competitors \(Y_a\) we can apply (7) iteratively in cases 1 and 2, starting with the abelian list in case 1.
The sum bound gives one \(B\in\mathcal S_F\) with
\[
                     D_t(X-B)\le K\sum_a D_t(X-Y_a)
                                                \qquad(t\ge0).       \tag{8}
\]
In particular the bound by the sum of the separate infima holds at each one height, as an infimum on the left as well.

### An auxiliary cover

In case 3 first refine the cover into distinct cosets \(A_j=a_j D\) of one abelian subgroup \(D\).
For \(F_I\ne\varnothing\), the nonempty sets \(A_j\cap F_I\) partition it into left cosets of the intersection of its right stabilizer with \(D\).
The index in that stabilizer is at most the refined covering length.
Thus (6) of C2062 gives
\[
                        \mathcal S_F=\sum_{I,j} V(F_I\cap A_j).      \tag{9}
\]
In particular this space has the single-list properties already proved, including (3) after regrouping.

For \(t>0\) put \(d(t)=\sum_a\inf_{Y\in\mathcal S_a}D_t(X-Y)\).
Apply [C1928 (4)–(8)](Yin_C_A1928_v1.md#one-independent-coordinate-per-tuple-and-list), which through (8) requires no finiteness of any nonempty intersection.
This gives a product \(\Lambda=\prod_{I:F_I\ne\varnothing}(1-T_I)\) of the tuple differences above with \(D_t(\Lambda X)\le Kd(t)\).
Take a further product \(R=\prod_j(1-T'_j)\) for independent families on the auxiliary cosets \(A_j\).
The two products commute.
We claim
\[
                              D_t(RX)\le Kd(t).                      \tag{10}
\]
Start with the estimate on \(R\Lambda X\), which follows by the sum bound.
Remove each tuple factor \(1-T_I\) successively.
For \(Z\) the expression with this factor omitted all the auxiliary factors remain, so \(RZ=2^{\#\{j\}}Z\) by the involutions.
By (4), \(Z\) is approximated with the stated cost by an affiliated element supported on the inverse image of \(F_I\) in the group with the other lamps.
Here support on a coset means membership in its translated affiliated space.
The product \(R\) kills that space.
For bounded cutoffs this follows on Fourier labels since at least one auxiliary involution fixes every such label, including labels with other lamps since the lamps commute.
Pass to the limit in measure.
Applying \(R\) to the error therefore controls the cost of \(Z\).
This gives every removal and proves (10).

Apply [C1931 (13)](Yin_C_A1931_v1.md#a-bound-at-a-single-scale-for-the-union-of-cosets) to the single list of distinct \(A_j\).
Its product of differences is \(R\), since a tuple for one list is just a position.
Thus the infimum of \(D_t(X-Y)\) over the auxiliary list is at most \(Kd(t)\).
For an empty cover (10) already gives the same conclusion with \(Y=0\).
For a nonempty cover add that list to the original ones and use case 1 at the single height \(t\), with (9).
We have now shown in all cases that \(\mathcal S_F\) is a closed sum of the kind used in the approximate rank assertion and
\[
                  \inf_{B\in\mathcal S_F}D_t(X-B)\le K d(t)
                                                   \qquad(t>0).     \tag{11}
\]

### From the infima to one choice

Let \(d_*=\lim_{t\downarrow0}d(t)\), which is at most the sum of the infima at rank.
Choose approximate minimizers in (11) at \(t_n\downarrow0\) with cost at most \(K d_*+1/n\).
Cut the error at \(t_n\).
The low part tends to zero in norm and the high part has rank at most \(K d_*+1/n\).
By the approximate rank assertion, doubling the bound on a tail if \(d_*>0\) or absorbing the high part into the vanishing errors if \(d_*=0\), there is an actual \(B_*\in\mathcal S_F\) with
\[
                        \operatorname{rk}(X-B_*)\le K d_* .         \tag{12}
\]

To use the [scale selection after C1931 (5)](Yin_C_A1931_v1.md#combining-the-scales) observe that \(d(t)\) itself has a clipped square representation.
Indeed \(\phi(v)=d(1/\sqrt v)\) for \(v>0\) is nonnegative, increasing in the weak sense, concave and bounded.
Each integrand is concave in \(v\), and taking infima preserves concavity by intersecting hypographs.
Also \(\phi(0+)=0\) by using zero competitors and dominated convergence.
If \(\phi=0\) then closedness in (11) suffices.
Otherwise the decreasing right derivative has limit zero at infinity and defines a positive measure \(\nu\) on \((0,\infty)\) by \(\nu((v,\infty))=\phi'_+(v)\).
The integral formula for a concave function on a compact interval away from zero follows by bounding secant slopes by the endpoint one-sided derivatives.
Let the left endpoint decrease to zero and use Tonelli to get
\[
         \phi(v)=\int\min(v,s)\,d\nu(s),\qquad \int s\,d\nu(s)=d_* .
\]
Thus \(W(s)=s^{-1/2}\) with finite trace measure \(s\,d\nu(s)\) gives \(D_t(W)=d(t)\) for positive heights and \(D_0(W)=d_*\).

The last splitting condition of C1931 (5) holds in \(\mathcal S_F\) by (3).
At height \(u\) cut each summand of that representation at modulus \(u\).
Both parts remain on its own coset by the right spectral cut in the subgroup.
The sum of the low parts has squared Hilbert space norm for the trace at most \(Ku^2D_u(B)\), and the sum of the high parts has rank at most \(K D_u(B)\).
In case 3 this is done before the regrouping in (9).
Now (11), (12) and that splitting give one \(B\) for all positive heights by C1931.
Letting \(t\downarrow0\) gives the bound by \(K d_*\) also at rank.
This proves (1), and (2) follows by taking zero errors in the infima at a positive height and by inclusion in every list sum.

The integral comparisons follow from the positive mixtures and the quadratic limit in [C2064](Yin_C_A2064_v1.md#one-choice-for-every-height), applied to the spectral measures.
For rectangular matrices compress to each entry for the scalar estimates, and reassemble by the sum bound applied to the matrix units times the entries.
Each input entry costs at most the whole matrix cost by contraction, and the same compression handles the approximate rank assertion.
Thus all comparisons hold with constants also depending on the sizes.
This proves the assertion for the stated lists, without a claim about arbitrary many unrestricted positions when none of the three hypotheses holds.

## Current assessment

[Selected decision](#decision-reviewed-ambient-correction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:28 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous correction (1), equality (2), decomposition (3), approximate rank, three list hypotheses, power and logarithmic estimates and fixed-size matrices. |
| argument | [Argument](#argument) | Individual lamp estimates, conversion to characters, elimination, recovery of actual rank approximants, auxiliary covers and the passage to one correction using the profile of the infima. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Scale estimates, tuple lamp products through (8), the matrix support calculation and the empty common part estimate. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Conditional cancellation, rank approximation for one subalgebra, the single direction estimates (1) and (13) and the scale selection argument at (5). |
| dependency | [C2062](Yin_C_A2062_v1.md#decision-reviewed-measurable-cosets) | Countable reduction, character substitutions and the finite-index identity (6). |
| dependency | [C2064](Yin_C_A2064_v1.md#decision-reviewed-uniform-correction) | Uniform correction by characters, all heights, rank and the positive mixture formulas. |
| dependency | [C2065](Yin_C_A2065_v1.md#decision-reviewed-fixed-primitive) | A fixed primitive from pairwise control of the mixed differences, especially (3) for the term transferred into the shorter list. |
| support | [C1930](Yin_C_A1930_v1.md#the-two-lists) | An instance in which two lists of cosets enter the same equation. |

### Decision reviewed-ambient-correction

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:33 |
| status | proved |
| reason | I accept (1)–(3) and the additional conclusions in all three cases. For an inverse the error estimate in (1) controls the part left after subtracting the common term. Controlling the inverse itself also requires control of that term. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous correction (1), equality (2), decomposition (3), approximate rank, three list hypotheses, power and logarithmic estimates and fixed-size matrices. |
| argument | [Argument](#argument) | Individual lamp estimates, conversion to characters, elimination, recovery of actual rank approximants, auxiliary covers and the passage to one correction using the profile of the infima. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Scale estimates, tuple lamp products through (8), the matrix support calculation and the empty common part estimate. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Conditional cancellation, rank approximation for one subalgebra, the single direction estimates (1) and (13) and the scale selection argument at (5). |
| dependency | [C2062](Yin_C_A2062_v1.md#decision-reviewed-measurable-cosets) | Countable reduction, character substitutions and the finite-index identity (6). |
| dependency | [C2064](Yin_C_A2064_v1.md#decision-reviewed-uniform-correction) | Uniform correction by characters, all heights, rank and the positive mixture formulas. |
| dependency | [C2065](Yin_C_A2065_v1.md#decision-reviewed-fixed-primitive) | A fixed primitive from pairwise control of the mixed differences, especially (3) for the term transferred into the shorter list. |
| support | [C1930](Yin_C_A1930_v1.md#the-two-lists) | An instance in which two lists of cosets enter the same equation. |
| review | [R2033](../audits/reviews/Yin_R_A2033_v1.md#finding) | Independent review of every case, the quantitative transfer and rank limit, the scale selection and its integral, matrix and inverse scope. |
