---
author: Yin
---

# Separation from a repeated scalar in measure, even with arbitrary complex parameters

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I studied on 2 January 2027 UTC the two nonintegral coefficients in [C3035](Yin_C_A3035_v1.md#two-forms-of-divergence).
The logarithmic bound for a rational expression depends on its scalar parameters.
For separation in measure that dependence can be removed.
A limit of graphs may have vertical directions, so the argument counts output coordinates and then the coordinates above output zero.

## Statement

### A lower bound proportional to the matrix size

Use left convolution, regular scalar trace \(\tau\), and \(\mathrm t\) its sum on matrix diagonals.
For an affiliated matrix \(Z\) write
\[
          \Delta_s(Z)=\mathrm t\mathbf1_{(s,\infty)}(|Z|),\qquad
                   r(Z)=\Delta_0(Z).
\]
Use any sequence of the groups and lengths in [C3033 (1)](Yin_C_A3033_v1.md#a-condition-on-finite-sets) with bounded chain height and \(R_j\to\infty\).
Mark each by a fixed number of elements of length \(o(R_j)\).
For a fixed \(k\)-square rational expression \(X\) as in C3033 use its evaluations \(X_j\) on these marks.
Allow arbitrary varying complex coefficients in its scalar slots, without any norm bound or restriction on proximity to exceptional parameter sets.

Let \(d_j\) be any uniformly bounded scalar operators in the respective group von Neumann algebras with
\[
        r(d_j)=\alpha,\qquad
        \lim_{\delta\downarrow0}\sup_j
                  \tau\mathbf1_{(0,\delta]}(|d_j|)=0 .              \tag{1}
\]
They need not be among the marks or commute with \(X_j\).
For any positive \(\delta_j\to0\),
\[
         \liminf_j\Delta_{\delta_j}(X_j-d_j I_k)
                                 \ \ge\ k\min(\alpha,1-\alpha).      \tag{2}
\]
For projections of trace \(1/2\) the bound \(k/2\) is sharp, by \(X_j=0\).

For each fixed expression, height bound and \(\epsilon>0\), the right side minus \(\epsilon\) is a uniform lower bound at some fixed threshold \(\delta>0\) for all sufficiently large \(R\) and marks of length at most \(c R\) for some \(c>0\).
Here one fixes \(\alpha\), an upper norm bound and a common upper bound tending to zero for the positive sublevels in (1).

### A rate involving the coefficients

For a single group at the same bounded height and marks of length at most \(c_X R\), there is also a quantitative bound.
Write \(a=(z,\bar z)\) for the complex parameter tuple and its conjugate, with empty norm zero.
For computable \(c_X>0,C_X>0\) and a finite computable list of nonzero integral polynomials let
\[
             H_X(a)=1+\log\max(1,\|a\|_\infty)
                          +\sum_{p,\ p(a)\ne0}|\log|p(a)|| .
\]
They can be chosen depending only on the form and height bound so that for any bounded scalar \(d\) of rank \(\alpha\), writing \(r=r(X)\), and \(t\ge1\),
\[
 \begin{split}
 \Delta_{e^{-t}}(X-d I_k)
       \ \ge\ &r(1-\alpha)+(k-r)\alpha\\
              &-\frac{C_X}{t}\left(H_X(a)+
                     \log(1+\|d\|)+L_-(d)\right),                   \tag{3}
 \end{split}
\]
where \(L_-(d)\) is the integral of the negative log part on strictly positive singular values.
The rank \(r\) is integral here.
For integer parameters \(H_X(a)=O_X(\log(2+\|z\|_\infty))\).

### Consequences for two full systems

Use [C3035](Yin_C_A3035_v1.md#statement) with initial index tending to infinity and \(R=2^{j_0}\).
For the comparison \(p\) and the smooth diagonal coefficient \(D\) there, (2) gives the following estimates for the same arbitrary parameter choices and length \(o(R)\).
\[
 \begin{split}
    \liminf_j\Delta_{\delta_j}(X_j-p I_k)&\ge k/2,\\
    \liminf_j\Delta_{\delta_j}(X_j-D I_k)&\ge k/4.                  \tag{4}
 \end{split}
\]
Each bound also has the uniform version with any fixed positive tolerance above, and the version at \(e^{-t}\) with error \(C_X H_X(a)/t\) for marks of length at most \(c_X R\), after choosing the constants and polynomial list accordingly.
The same assertions hold with \(D I_k\) replaced by the entire \(Y=A+D I_k\) of the matching size for all large \(R\).
For the entire comparison system \(Z\) of its own size they give a lower bound \(1/2\) in place of \(k/2\).
Thus the full systems remain separated even from replacements changing other entries as well.
These bounds concern the fixed forms and lengths specified here.

## Argument

### Coordinate ranks on a limiting graph

First take a projection \(P\) of trace \(k\) on \(k\) input and \(k\) output coordinates over a finite tracial von Neumann algebra.
Assume all matrices of complex polynomials in the entries of \(P\) and their adjoints have integral ranks.
Let \(L\) be its range.
Projection to the output coordinates on \(L\) has rank \(r'\in\mathbb Z\).
Choose \(r'\) of the output coordinates that still have rank \(r'\) on \(L\).
Indeed the ranks of the successive rows of \(P\) are integers, each new row increasing rank by zero or one.
A row with no increase has zero restriction to the previous joint kernel, by equality of the kernel dimensions and faithfulness.
It can be discarded without changing that kernel.
The chosen coordinates thus detect the whole output on \(L\).

The part of \(L\) over output zero has dimension \(k-r'\).
Choose \(k-r'\) input coordinates detecting it injectively, by adjoining rows to the output rows until all coordinates are tested.
This uses the same integer increments.
For any bounded scalar \(d\) of rank \(\alpha\) in the algebra, it follows that
\[
        \mathrm t(P\wedge P_{\operatorname{graph}(d I_k)})
                  \le r'\alpha+(k-r')(1-\alpha)
                  \le k\max(\alpha,1-\alpha).                       \tag{5}
\]
Indeed in that intersection the chosen output coordinates lie in copies of the closed range of \(d\).
The kernel of their combined restriction is over output zero, and there the selected input coordinates lie in copies of \(\ker d\).
They detect that kernel injectively.
Taking trace dimensions of kernels and closures of images by polar decomposition gives (5).
This uses no graph hypothesis on \(L\).

### Passing to a graph with integral coordinate ranks

Pass to a subsequence realizing the lower limit in (2), and then to a marked limit of the subgroups generated by the marks.
This is possible by diagonal choice on the countable set of words.
Denote the marked tuples by \(g_j\) and their limit by \(g\).
By C3033 the limit group is locally indicable.
Its regular algebra generated by the complex group ring using matrix relative inverses has integral projection traces in every size.
Indeed apply C3033 separately to each fixed expression on this group with height zero and the identically zero length.
The closure of this algebra in rank is itself, since a nonzero difference has rank at least one.

The tuples have joint star moment convergence by eventual agreement of all fixed words.
Every fixed complex affine pencil on the tuples also has rank convergence.
In fact C3033 (2) bounds \(L_-\) uniformly along the tail for this fixed pencil with its coefficients fixed.
Hence the mass in \((0,e^{-T}]\) is \(O(1/T)\) uniformly there.
The laws converge weakly on a common compact interval by moment convergence.
Using a continuous function equal to zero at zero and one from \(e^{-T}\) onwards, and then sending \(T\) to infinity, gives rank convergence.
For these statements and the graph projections, restriction to the generated subgroups preserves the regular laws by right cosets.

Let \(P_j\) be the graph projection of \(X_j\), and \(\widehat P_j\) the graph projection of the same expression with the same parameter values evaluated on \(g\).
By [C2148 part 2](Yin_C_A2148_v1.md#discrete-limiting-ranks) the traces of every fixed product of their entries agree up to \(o(1)\).
Here the comparison uses the preceding affine ranks and discreteness at the limit, and the graph entries include their adjoints by transposing indices.
By [C973 parts 1–2](Yin_C_A0973_v1.md#compactness-and-approximation-by-smaller-submodules) a subsequence of \(\widehat P_j\) converges in trace square norm to a projection over the regular algebra just described.
Graphs of relative inverse forms are among the projected solution spaces there.
That limit has trace \(k\) since projecting a graph onto the first coordinate is injective with dense image, and all its polynomial matrices have integral ranks.
The trace square convergence gives joint moments by uniform boundedness.

On a further subsequence take a joint moment limit of the entries of \(P_j\) and of \(d_j\).
This gives a projection \(P\) and a bounded scalar \(d\) in a common finite tracial von Neumann algebra, by the [bounded moment construction of C726](Yin_C_A0726_v1.md#uniform-control-for-fixed-systems-and-their-rank-limits).
Indeed the common norm bounds pass to left and right multiplication in the tracial representation of the limiting moments, giving a faithful trace on the generated von Neumann algebra.
The law of \(P\) alone is the one found using \(\widehat P_j\).
Polynomial matrix ranks are determined by these moments, through the spectral laws of their bounded Grams.
In particular \(P\) meets the assumptions of (5).
Also \(r(d)=\alpha\), by the same continuous cutoff argument using (1).

Write \(Q_j,Q\) for the graph projections of \(d_j I_k,d I_k\).
Their entries use only the operators, adjoints and \((1+d_j^*d_j)^{-1}\) or its limiting version.
Hence \((P_j,Q_j)\) has joint moment limit \((P,Q)\) by uniform polynomial approximation on a common bounded interval.
On the input spectral subspace of \(|X_j-d_j I_k|\) through \(\delta_j\), the map \(\xi\mapsto(\xi,X_j\xi)\) has bounded norm and a contractive coordinate inverse.
Indeed subtraction of a bounded operator preserves the domain of the closed operator.
On the lifted space \((I-Q_j)P_j\) has norm at most \(\delta_j\) by comparison to \((\xi,d_j\xi)\).
This space has dimension \(k-\Delta_{\delta_j}(X_j-d_j I_k)\), and \(I-P_j\) gives another orthogonal dimension \(k\) killed by the operator.
By [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) and weak convergence, the kernel of \((I-Q)P\) has trace at least \(2k-\liminf_j\Delta_{\delta_j}(X_j-d_j I_k)\).
Here we first use the closed spectral interval through a fixed positive threshold and then decrease it to zero.
Subtracting the trace \(k\) of \(I-P\) proves (2) by (5).
Failure of the uniform version would supply a countersequence with \(R_j\ge j\), length at most \(R_j/j\) and threshold \(1/j\), proving that version as well.

### Two separate subspaces for a quantitative estimate

Apply C3033 to \(X\), to the projection \(Q=I-XX^\dagger\) onto the orthogonal complement of the range, and to every choice of columns of \(X\) and \(Q\).
Here \(X^\dagger\) is the relative inverse.
Take the smallest allowed length fraction and combine the finite polynomial lists, increasing the constant to absorb repetitions.
All ranks are integral and both logarithmic parts are bounded by \(C H_X(a)\).
Choose \(r\) independent columns of \(X\) and \(k-r\) independent columns of \(Q\), with corresponding coordinate inclusions \(E,F\).
Indeed the rank increases by at most one at each new column, and a column giving no increase has range in the closure of the previous ranges.
The ranks of \(XE,QF\) are the respective full column counts.
This also follows by applying the row argument used for (5) to adjoints.

Put \(s=t/6\).
We may assume \(s\ge2(1+\log(1+\|d\|))\), since a sufficiently large computable constant makes (3) trivial otherwise.
Assume also \(L_-(d)<\infty\).
Write \(d\) diagonally on any needed number of coordinates.

* In the \(r\) coordinates take vectors \(u\) in \(\ker d\) and in the singular interval \([e^{-s},e^s]\) for \(XE\).
  This leaves a closed subspace of dimension at least \(r(1-\alpha)-C H_X(a)/s\).
* In the \(k-r\) coordinates take vectors \(v\) in the singular interval \([e^{-s},\infty)\) for \(d\), with \(Fv\) in the singular interval \([0,e^s]\) for \(X\) and \(dv\) in the singular interval \([e^{-s},\infty)\) for \(QF\).
  This leaves dimension at least
  \[
                 (k-r)\alpha-((k-r)L_-(d)+C' H_X(a))/s .
  \]

Here singular intervals refer to spectral subspaces of the absolute value.
The loss at either positive or negative log cut is at most the corresponding integral divided by \(s\).
In the second selection a condition that a bounded image avoid a projection costs at most the trace of that projection, by taking the kernel of the projected map.
This justifies both image conditions, since \(QF\) has zero kernel.
Empty coordinate lists contribute zero.

The spaces of \(Eu\) and \(Fv\) are orthogonal because their possible common coordinates lie in orthogonal spectral spaces of \(|d|\).
Both are in the domain of \(X\), using closedness of the product with the bounded coordinate inclusion on the right.
Put \(\xi=Eu+Fv\), \(w=(X-d I_k)\xi\).
Then
\[
          \|w\|\ge\|Qw\|=\|QFdv\|\ge e^{-2s}\|v\|,\qquad
          e^{-s}\|u\|\le\|w\|+(e^s+\|d\|)\|v\|.
\]
It follows that \(\|\xi\|\le 4e^{4s}\|w\|\), with \(4e^{4s}<e^t\).
The orthogonal sum thus misses the spectral subspace through \(e^{-t}\) except at zero.
Projection to its complement is injective there, so adding the two dimension bounds proves (3).
All constants can be taken computable by the finite choices of columns and C3033.
The integer-parameter assertion is the polynomial bound there.

### Recovering a scalar of rank one half

The first line of (4) follows directly from \(r(p)=1/2\) and \(L_-(p)=0\).
For the other line use [C2622 (6)](Yin_C_A2622_v1.md#operations-on-the-lamps) in the groups of C3035.
For the conjugation \(\iota\) inverting the first lamp,
\[
                     U=D-D^\iota=V p
\]
where \(V\) and \(p\) belong to the same abelian algebra and \(V\) is injective with finite logarithm.
Thus \(r(U)=1/2\) and \(L_-(U)\le L_-(V)<\infty\).
The joint law in this formula is fixed on the six independent lamp coordinates, so (1) holds and the error involving \(U\) in (3) is bounded by a fixed multiple of \(1/t\).

The expression \(X-X^\iota\) is a fixed form using one further mark of length zero.
For affiliated operators \(T_1,T_2\) the inequality
\[
               \Delta_{a+b}(T_1+T_2)\le\Delta_a(T_1)+\Delta_b(T_2)
\]
follows by intersecting the two lower singular subspaces and adding norm bounds there.
In particular
\[
       2\Delta_s(X-D I_k)\ge
                     \Delta_{2s}\big(X-X^\iota-U I_k\big).
\]
Apply (2) or (3) to the right hand side.
The shift by \(\log 2\) in the quantitative estimate costs only a constant factor for large \(t\), and the rest of the range is covered by enlarging the constant.
The fixed positive tolerance form follows by using twice that tolerance on the right.

Subtract the fixed expression \(A\) in the test on \(Y\).
Its bounded number of ordinary group letters have bounded lengths, as proved in [C3035](Yin_C_A3035_v1.md#smooth-input-and-remaining-group-operations).
Thus at sufficiently large \(R\) they are admissible even for the quantitative estimate, and the same argument applies to the combined form.
For \(Z\), retain the entry equal to \(p\) up to sign and test that scalar.
Compression to an entry cannot increase \(\Delta_s\), since requiring a coordinate input to lie in the lower singular subspace costs at most the complementary trace and the output compression is contractive.
This proves all the system assertions.

## Current assessment

[Selected decision](#decision-reviewed-measure-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:24 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Separation in measure from a repeated scalar under the length tests, with no bound on moving complex parameters, a separate estimate in terms of coefficient polynomials and applications to both full systems. |
| argument | [Argument](#argument) | Graph projections in a marked limit, counting independent output and input coordinates on an arbitrary limiting relation, singular subspaces for a rate and recovery of rank one half from conjugate differences. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Integral ranks, uniform logarithmic estimates for fixed coefficients and local indicability at the marked limit. |
| dependency | [C2148](Yin_C_A2148_v1.md#decision-reviewed-moving-cuts) | Joint comparison of graphs at varying coefficients under convergence of all fixed affine ranks. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Compactness of projections onto projected solutions and their limits over the regular algebra. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Realization of joint bounded moment limits with a faithful tracial state. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison for the difference between graph projections. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | The two systems, the charged lengths and the placement of the comparison and diagonal input. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The conjugate difference is the product of the comparison with a commuting injective scalar of finite logarithm. |

### Decision reviewed-measure-separation

| Field | Value |
| --- | --- |
| date | 2027-01-02T06:31 |
| status | proved |
| reason | R3030 checks the compactness argument with no tightness assumption on the moving expressions, the two coordinate selections and the quantitative domain estimates. The full comparison matrix uses the version with a separate comparison entry. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Separation in measure from a repeated scalar under the length tests, with no bound on moving complex parameters, a separate estimate in terms of coefficient polynomials and applications to both full systems. |
| argument | [Argument](#argument) | Graph projections in a marked limit, counting independent output and input coordinates on an arbitrary limiting relation, singular subspaces for a rate and recovery of rank one half from conjugate differences. |
| dependency | [C3033](Yin_C_A3033_v1.md#decision-reviewed-total-length) | Integral ranks, uniform logarithmic estimates for fixed coefficients and local indicability at the marked limit. |
| dependency | [C2148](Yin_C_A2148_v1.md#decision-reviewed-moving-cuts) | Joint comparison of graphs at varying coefficients under convergence of all fixed affine ranks. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Compactness of projections onto projected solutions and their limits over the regular algebra. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Realization of joint bounded moment limits with a faithful tracial state. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison for the difference between graph projections. |
| dependency | [C3035](Yin_C_A3035_v1.md#decision-reviewed-all-scales) | The two systems, the charged lengths and the placement of the comparison and diagonal input. |
| dependency | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | The conjugate difference is the product of the comparison with a commuting injective scalar of finite logarithm. |
| review | [R3030](../audits/reviews/Yin_R_A3030_v1.md#finding) | Independent review of the entire result, including arbitrary complex parameter choices, the rate with polynomial costs and both applications. |
