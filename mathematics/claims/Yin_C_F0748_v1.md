---
author: Yin
---

# Exterior tests for weighted products of triangles with a possible change of order

<a id="statement"></a>
## A common omission for a finite collection of intervals

Use [the singular-evaluation setting](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with the independent real symmetric scalar arrays \(X_j,\ 1\le j\le g\), of [the ordered equations](Yin_C_F0744_v1.md#statement).
Thus their strict upper entries are independent, centered with variance \(1/n\) and satisfy qualitative (L-off).
The scalar diagonals are zero.
Allow independent auxiliary information, conditioning on it.
All prescribed dimensions below are bounded independently of size unless a dependence is specified.
This result uses the scalar arrays alone.

Take finitely many ordered row sets \(A\), each of size at least \(c n\) for some fixed \(c>0\), prescribed independently of the arrays.
For each set take prescribed exterior sites \(E_A\subset[n]\setminus A\), either all or part of its complement.
Fix one direction \(o\) on \(A\) and write \(X_{j,A,A}^\sigma\) for the corresponding strict triangle in direction \(\sigma\), upper for plus and lower for minus.
Put \(U_j=X_{j,A,A}^o,\ U_w=U_{w_1}\cdots U_{w_d}\).
Use words \(w\) with distinct letters, including the empty word with product identity.
Direction and the other specifications may depend on the row set.

Use a prescribed scalar space of functions on \(A\) on which the sup norm is at most \(C\) times the Euclidean norm divided by \(\sqrt n\).
Use coordinates in an orthonormal basis for the latter norm, including the same convention for fixed-length vector values.
Assume bounded dimension and the same bound for any enlarged space used together.
Write \(\operatorname{diag}(b)\) for multiplication at each row by a vector \(b(i)\), mapping a scalar column to a stack of columns.

Take a coefficient vector \(v\) with entries \(r,h_{jw},d_{j\sigma w}\) from these vector spaces and extra entries as specified below.
Use the leading map
\[
  \operatorname{diag}(r)
      +\sum_{j,w}\operatorname{diag}(h_{jw}) U_w
      +\sum_{j,\sigma,w}\operatorname{diag}(d_{j\sigma w})
                                      X_{j,A,A}^\sigma U_w .           \tag{1}
\]
We allow additional terms with their own coefficient profiles multiplying a bounded product of the triangles and prescribed bounded diagonal matrices, with at least one of the diagonal factors tending uniformly to zero in each additional term.
The number of terms and the degrees are bounded and all their scalar operators are fixed before the choice of profiles.
In particular one can replace some factors of \(U_w\) by vanishing diagonals, with fixed bounded scalar combinations absorbed in the coefficients.
Call the full linear function of \(v\) so obtained \(\mathcal P_A(v)\).
Also allow a direct test with just \(r\) and its multiplier.
Use the seminorm
\[
       |v|_*^2=\|r\|^2+\sum_{j,\sigma,w}\|d_{j\sigma w}\|^2 .
\]
An admissible vector satisfies, for a fixed \(C_0\),
\[
       \|h_{jw}\|\le C_0 \max_\sigma\|d_{j\sigma w}\|,
       \qquad \|\text{extra coefficients}\|\le C_0 |v|_* .            \tag{2}
\]
In particular the first estimate is required for each \(j,w\) separately.
Use arbitrary complex coefficients satisfying these bounds.

For a fixed small \(\theta>0\) put \(m=\lfloor\theta n\rfloor,\ H=(\log n)^{3/2}\).
Fix any integer \(K\ge2\).
For each \(A\) and \(|F_0|\le(K+2)m\) take nested spaces \(\mathcal D_{A,F_0}\) on the output stack of dimension at most \(C_1 m+o(n)\).
Nested means that inclusion of supports implies inclusion of the corresponding spaces.
For fixed sets they are given by independent data and by records outside the pairs between \(A\) and \(F_0\cap E_A\).
In applications we specify which records are used to form them.
Let \(T_0\) be a prescribed initial omission of size \(o(n)\).
Take the row multiplier spaces and the extra scalar operators' diagonal factors in the independent auxiliary information.

For sufficiently small fixed \(\theta\), with probability tending to one there is \(T\supset T_0\), \(|T\setminus T_0|<m\), with the following simultaneous property.
For any \(A\), any \(B\subset T^c\) with \(l\le |B|\le K l,\ 1\le l\le m\), put \(F_0=T\cup B\).
Then
\[
  \left\|\sum_{\substack{1\le k\le g\\p\in F_0\cap E_A}}
                   \mathcal P_A(v_{kp}) X_{k,A,p}+d'\right\|
      \ \ge\ e^{-70H}\,
       \operatorname{ord}_{l,p\in B\cap E_A}\max_k |v_{kp}|_* ,
                  \qquad d'\in\mathcal D_{A,F_0}.                    \tag{3}
\]
Here \(X_{k,A,p}\) is the restricted column, the order statistic is the \(l\)-th largest with zero padding, and all vectors in this test are admissible.
Only the entries of the arrays incident to the given row sets, the specified spaces and the auxiliary data are needed for the choice of \(T\).
The same assertion allows a fixed finite collection of different tests, including their different profile spaces, on the same row sets.
The constants can depend on that collection.

<a id="argument"></a>
<a id="rank"></a>
## Many singular values on one row set

A development agent for Yin obtained the rank argument with the change of order on 2026-12-27.
With probability tending to one every \(\mathcal P_A(v)\) with \(|v|_*=1\) and the indicated bounds has at least \(c_A n\) singular values above \(c_A>0\).
The constants work also if the coefficient bounds have first been increased by any fixed factor.
This is immediate in the direct test by the profile norm equivalence and the fixed number of coordinates.

For (1) collect the coefficients of identical ordered paths in (1), including orientation and color on each edge.
The resulting list has norm bounded below.
Indeed the paths of length \(g+1\) read each \(d_{j\sigma w}\) with \(|w|=g\) separately.
The ordered list records the first edge, then the whole word.
At length \(t+1\) the only possible overlaps of these terms with \(|w|=t\) are the contributions from \(h_{jw'}\) with \(|w'|=t+1\).
Their norms are bounded by (2) in terms of the already treated longer lists.
Descend to length one and use the empty path to bound \(r\).
This gives a bounded estimate for \(|v|_*\) by the collected norm.
All collected coefficients also have a uniform upper bound.
This step would not follow from a bound on the \(h\)'s by the **total** norm alone.

Use the [truncation and path proof](Yin_C_F0726_v1.md#polynomial), with the following details for the possible reversal on the first step.
Truncate and recenter the strict upper scalar letters there and reflect.
The centered entries have variance at most \(1/n\), total variance loss \(o(n)\), and a uniform bound tending to zero.
Removal of the discarded entries has rank \(o(n)\) in probability, and the centering difference has squared Hilbert–Schmidt norm \(o(n)\).
All statements can be made for both triangles on a fixed row set, which may omit the already specified sublinear set.

Consider the expected squared Hilbert–Schmidt norm divided by \(n\), for the leading operator with the truncated centered letters.
There is a uniform positive lower bound.
Otherwise along a violating subsequence take limits of the finitely many norms of the collected coefficient vectors.
Keep a longest length \(d'\) with at least one such norm bounded below.
The longer terms are negligible in normalized mean square since their multipliers tend to zero uniformly by the profile norm equivalence and the corresponding word moments are bounded.
For \(d'=0\) the assertion is the diagonal calculation.
For \(d'>0\) consider the paths of that length with distinct vertices for a word having such a coefficient.
A fixed output component has coefficient bounded below on a positive fraction of the rows by the profile norm equivalence.
One can keep a positive fraction away from both ends of the row set, by removing two sufficiently short end parts.
There are at least \(c n^{d'}\) simple paths from each such row in the required orders.
For an increasing path use successive intervals of positive length above the row, and for a decreasing path use the other side.
If the first edge has order opposite to the subsequent run, one may take all remaining vertices on the side of the first edge, starting far enough from the initial row that the remaining run fits between them.
All intervals here refer to fractions of the ordered list in the row set.
The choices use only the fixed length and the lower fraction away from the boundary.

Each of these products is orthogonal in expectation to all other terms of length at most \(d'\) with those same endpoints in that output entry.
Indeed all its distinct colored edges must occur a second time for a nonzero expectation.
This forces the same set of colored edges at the same length.
With the two endpoints fixed, the order along a simple path is unique.
This also rules out any coincidence with a path having a repeated vertex.
The identical terms have already been collected.
Their squared norms therefore give a lower bound before including the negligible longer terms.
Replacing the product of variances by \(n^{-d'}\) costs \(o(n)\) in the unnormalized sum, by the total loss at one edge, at most \(O(n^{d'-1})\) completions and the \(d'-1\) other variance bounds.
The row count gives the asserted positive lower bound, a contradiction.

The normalized Gram entries for a fixed choice of basis multipliers in the finite profiles have variance \(O(1/n)\).
Their fourth product traces, divided by \(n\), are bounded with probability tending to one.
These are precisely the walk counts in the same path proof, since all basis multipliers are uniformly bounded and a change of orientation only restricts the summation.
For a connected walk with \(b\) distinct colored edges, any nonzero summand has each edge at least twice and costs \(O(n^{-b})\) in expectation, with at most \(b+1\) vertices.
The variance uses two walks sharing a colored edge, with the same bound on their connected union.
These arguments cover also a path of length zero.
For an extra term with at least one small diagonal multiplier the normalized squared Hilbert–Schmidt norm tends to zero by the same count.
The finite coordinate bounds therefore give the uniform lower bound on squared singular values summed and divided by \(n\), and the uniform upper bound for fourth powers, in probability.
Cauchy–Schwarz yields the required singular count at the truncation.
Return to the original letters by the [small-norm and small-rank expansion](Yin_C_F0726_v1.md#polynomial), first splitting off arbitrarily small fixed rank fractions of the truncated matrices to bound their remaining norms.
The degree and number of words are fixed and every diagonal multiplier in the expansion is bounded.
The resulting arbitrarily small fixed rank fraction and vanishing norm perturbation preserve the count with decreased constants.

<a id="interpolation"></a>
### Testing many columns at once

For a fixed stage put \(m=\lfloor\theta n\rfloor\) with \(\theta>0\) sufficiently small.
Use subsets \(F_0\) of size at most \((K+2)m\).
For a row set \(A\), let \(\mathcal D_{A,F_0}\) be the space of dimension \(O(m)+o(n)\) from the statement.
In particular it is independent of every fresh entry from rows in \(A\) to \(F_0\) in its exterior.
Consider
\[
             \sum_{k=1}^g\sum_{p\in F_0\cap E_A}
                            \mathcal P_A(v_{kp}) X_{k,A,p}+d',
                      \qquad d'\in\mathcal D_{A,F_0}.                 \tag{4}
\]
Suppose at least \(c' m\) different exterior sites have a color with \(|v_{kp}|_*\ge c'>0\) and that color vector satisfies (2) with fixed enlarged constants.
The other vectors may be arbitrary.
Then with probability tending to one the norm of (4) exceeds \(e^{-60H}\) simultaneously, for any fixed \(c'>0\) and fixed enlarged bounds used in this test, on taking \(\theta\) sufficiently small.

For the proof use the [selection and correction for (2)](Yin_C_F0726_v1.md#interpolation) on the vectors of exterior profiles in the prescribed bases.
Designate the indicated large vectors only and use the whole list for each support site in the dimension drops.
The number of coordinates per color is fixed, and the decision about whether a particular vector can be designated does not enter the two counts once it is chosen.
This supplies a small positive fraction \(U\) of fresh columns with a common direction \(v\) in the span, obtained by normalizing **one** of the designated vectors by \(|\cdot|_*\).
Thus the rank test applies to \(\mathcal P_A(v)\).
The threshold for the second count is reduced by a fixed factor if \(c'<1\), by first dividing all coefficient vectors by \(c'\) for this selection and using the selected normalized direction with the original vectors.
For fixed sets expose the old data, including all entries outside the rectangle of unordered pairs between \(A\) and \(U\).
A scalar correction to each fresh row along \(v\) changes the stack by \(\mathcal P_A(v)\) on that scalar vector, by linearity in the profiles.
This uses the original row variables \(\sum_{k=1}^g\sum_{p\in U}X_{k,ip}v_{kp}\) in the common finite coordinate space.
As in that argument the maximum-volume minor of the left singular frame gives the correction on at least \(c_A n\) independent equations with scalar errors below \(e^{-40 H}\).
The other exterior inputs and the old space have \(O(m)+o(n)\) parameters before this elimination.
Take \(\theta\) small enough to leave the required rank gap.
All matrices besides the common lift in that count are old, and the pivot degrees are unchanged since the map of the fresh variables is linear with prescribed matrices.
The interpolation bound with arbitrarily large fixed exponential rate absorbs the support choices.
The size of \(U\) as a fraction of \(n\) can be taken sufficiently small after the interpolation degree.
No conditional estimate uses the successful selection event.
This establishes (4) by the same independent row comparison, using the rank event on the original samples.

<a id="omission"></a>
## Combining violations with different coefficient bounds

Apply the [common omission argument](Yin_C_F0726_v1.md#omission), with the following extra check for (2).
Starting at \(T_0\), adjoin successive disjoint violating \(B\)'s for (3), stopping if none exists.
If the number of added sites reaches \(m\), their union with \(T_0\) has size at most \((K+2)m\).
The sum of their orders \(l\) is at least \(m/K\).
Fix a single test accounting for order at least \(m/(K t)\), where \(t\) is the number of tests.
Rescale each of its violations to order statistic one.
Pad them to the final supports, using the nested spaces for \(d'\).
For each violation pick \(l\) new sites and one color at each with seminorm at least one.
All picked sites are distinct.

Combine the violations of that test with independent standard circular Gaussian scalar weights.
This randomization concerns a fixed collection of violations on a fixed sample.
The expected squared norm of the resulting output (4) is at most \((K+2)m e^{-140H}\).
Each picked site and color has a combined vector whose expected squared seminorm is at least one.
At each such site we claim that with probability at least \(3/4\) this vector has seminorm at least a fixed \(c_2>0\) and satisfies (2) with a fixed enlarged constant.

Indeed write \(\|Z\|_2^2=\mathbb E\|Z\|^2\) temporarily for the mean squared norm of any of its coordinate blocks.
For each \((j,w)\) group the two \(d\) blocks together.
By independence the root mean square norm of the corresponding \(h\) block is at most \(C_0\) times that of the group by (2) on every summand.
The same is true of the extra coefficients relative to the whole block of \(r,d\).
Zero root mean square norm forces a zero block.
For each nonzero controlling block, a coordinate has standard deviation at least its root mean square norm divided by the square root of the fixed dimension.
Hence its realized norm is at least a small fixed multiple of its root mean square norm except with arbitrarily small probability, by the circular Gaussian law of that coordinate.
The norms of the controlled blocks are at most a large fixed multiple of their root mean square norms with the same probability bound by Markov's inequality.
Take a union bound over the fixed number of blocks and use the equivalence of the joint and maximum norms for two blocks.
This proves the claim without requiring independence between the blocks.

By expectation, with probability at least \(1/2\) at least half the picked sites satisfy these conclusions.
With probability tending to one the output norm is at most \(e^{-60H}\).
Taking \(c'<\min(c_2,1/(2Kt))\) in (4) and using the enlarged constants gives a contradiction on the event proved there.
Thus the procedure stops before the stated crossing, proving (3).
The first admissible set in deterministic order is measurable, using the finite real polynomial tests with quantifiers for the norm conditions and membership in the given spaces, by [Cos00, Theorem 2.6, printed p. 28](../audits/literature/Cos00/readme.md#ordered-real-field).
On failure one can return \(T_0\).
The construction and the bound use just the records specified in the statement.

## Current assessment

[Selected decision](#decision-weighted-triangles-reviewed)

## Assessment history

### Decision weighted-triangles-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:26 |
| status | open |
| reason | The proposed estimate combines the singular count for weighted paths with a common omission for the separate coefficient bounds. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform exterior tests](#statement) | A common omission for a finite collection of row sets with the separate bounds (2). |
| argument | [Rank](#rank) | Weighted simple paths including one possible reversal, truncation and the singular count. |
| argument | [Interpolation](#interpolation) | Prescribed spaces and one normalized exterior direction. |
| argument | [Common omission](#omission) | Combining witnesses and retaining the separate coefficient bounds at enough sites. |
| support | [the singular-evaluation setting](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| dependency | [the ordered equations](Yin_C_F0744_v1.md#statement) | Independent strict upper scalar letters and the qualitative Lindeberg condition. |
| dependency | [small-norm and small-rank expansion](Yin_C_F0726_v1.md#polynomial) | Truncation and the return to the original products. |
| dependency | [selection and correction for (2)](Yin_C_F0726_v1.md#interpolation) | Simultaneous row interpolation, selection of the direction and the rank correction. |
| dependency | [common omission argument](Yin_C_F0726_v1.md#omission) | Accumulation of disjoint violating supports in nested spaces. |

### Decision weighted-triangles-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T12:34 |
| status | proved |
| reason | The independent review verifies the path estimate, rank correction, order statistics and the separate Gaussian comparisons at sufficiently small fixed support fraction. The reviewed source locator for measurability is now explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform exterior tests](#statement) | A common omission for a finite collection of row sets with the separate bounds (2). |
| argument | [Rank](#rank) | Weighted simple paths including one possible reversal, truncation and the singular count. |
| argument | [Interpolation](#interpolation) | Prescribed spaces and one normalized exterior direction. |
| argument | [Common omission](#omission) | Combining witnesses and retaining the separate coefficient bounds at enough sites. |
| support | [the singular-evaluation setting](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| dependency | [the ordered equations](Yin_C_F0744_v1.md#statement) | Independent strict upper scalar letters and the qualitative Lindeberg condition. |
| dependency | [small-norm and small-rank expansion](Yin_C_F0726_v1.md#polynomial) | Truncation and the return to the original products. |
| dependency | [selection and correction for (2)](Yin_C_F0726_v1.md#interpolation) | Simultaneous row interpolation, selection of the direction and the rank correction. |
| support | [Cos00, Theorem 2.6, printed p. 28](../audits/literature/Cos00/readme.md#ordered-real-field) | Direct locator for real quantifier elimination in the measurable selection. |
| dependency | [common omission argument](Yin_C_F0726_v1.md#omission) | Accumulation of disjoint violating supports in nested spaces. |
| review | [Independent review](../audits/reviews/Yin_R_F0752_v1.md#finding) | Independent review of the weighted exterior tests and common omission. |
