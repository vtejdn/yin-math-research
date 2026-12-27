---
author: Yin
---

# Testing random columns when the contraction can depend on the tested entries

<a id="statement"></a>
## A uniform conditional estimate

In [the singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider matrix coefficients acting on each whole column of the random array.
A bounded operator norm relative to the normalized Hilbert–Schmidt norm may hold only after a contraction depending on the **whole** array.
We give a conditional probability estimate that allows this dependence when the cost of restoring the exterior inputs can be described by a fixed number of scalar parameters.
This calculation was obtained by a development agent for Yin on 2026-12-27.

Use the [independent rectangle of the full column test](Yin_C_F0764_v1.md#separation), with its support \(F\), scale \(h\) and hypotheses (2)–(3) there.
Thus \(|F|\le6h\), \(m\le h\le\xi n\), the difference cutoff \(\gamma_n\) satisfies \(n\gamma_n^2=o(m)\), and \(o(mn)\) ordered triples may fail the variance lower bound.
The parameter counts per column and per coefficient space below are bounded by fixed constants except where stated otherwise.
Use \(|A|_2=\|A\|_{\rm HS}/\sqrt n\) and the operator norm for a matrix norm without subscript.
Work conditionally on all remaining records.

For \(p\in F\) and letter \(j\), let \(T_{pj}\) be any member of a prescribed bounded-dimensional linear space of \(n\)-square matrices.
Let
\[
        V_i=\sum_{p,j}\{T_{pj}e_i:T_{pj}\text{ in its space}\}
\]
have uniformly bounded dimension \(b_0\).
In this conditional experiment \(T_{pj}\) is the map on the column of the letter \(X_j\), and \(\pi_{F^c}\) denotes the coordinate projection.
Take prescribed column offsets \(a_{pj}\), and an arbitrary prescribed subspace \(\mathcal N\) of dimension \(\le\delta n\).
Write
\[
             Y=\sum_{p\in F,j} T_{pj}(\pi_{F^c}X_j e_p+a_{pj}).
\]
Use also a matrix \(U\) of \(n\) rows and at most \(C_0 n\) columns, including the identity columns.
Suppose its entries are polynomial of bounded degree in a fixed number of real parameters with prescribed coefficients.
The parameters may be chosen after observing the rectangle.
The identity columns ensure \(U U^*\ge I\).

Fix \(b_0,C_0,\beta>0\), the fixed parameter bounds, and a required exponential rate \(A>0\).
Take sufficiently small fixed \(\delta,\xi,u>0\) in terms of these data.
Except with conditional probability at most \(e^{-A n}\), the equation
\[
               Y=U z+y,\qquad \|z\|\le u\sqrt h,\qquad y\in\mathcal N \tag{80}
\]
is impossible under the following condition.
There is a matrix \(K_0\), allowed to depend on the whole rectangle, with
\[
          \|K_0\|\le C_0,\qquad \|K_0 U\|_{\rm HS}^2\le C_0 n,
\]
and at least \(\beta h\) sites \(p\in F\) have a letter \(j\) for which \(K_0 T_{pj}\) has at least \(\beta n\) singular values above \(\beta\).
The constants may equally allow different positive fractions and thresholds by taking their minimum.
This version requires **no upper bound** on the remaining singular values of \(T_{pj}\), nor on its coefficients.
We also prove the [restoration statement](#restore) below for an explicit family of matrices \(U\).
The restoration statement specifies which matrices must be prescribed before the rectangle and the permitted dependence on the remaining entries.
Neither assertion gives a choice of omission independent of adaptive changes to the norm used on the input.

<a id="argument"></a>
<a id="adaptive-rows"></a>
## Rows for the second matrix

Put \(H=(U U^*)^{-1/2}\).
The matrix \(K_0 H^{-1}\) has squared Hilbert–Schmidt norm \(\|K_0 U\|_{\rm HS}^2\le C_0 n\).
Consequently, by cutting the singular values of \(K_0 H^{-1}\) above a sufficiently large fixed bound, the singular count hypothesis implies that \(H T_{pj}\) has at least \(c n\) singular values above \(c>0\) for the same selected \(p,j\).
Indeed a cut at \(L\) loses at most \(C_0 n/L^2\) directions and the remaining product has singular values at most \(L\) times those of \(H T_{pj}\).
This is the only use of \(K_0\).
We will take a uniform count in the fixed number of parameters of \(U\).

Use independent inclusion with small fixed probability \(\rho\) to choose rows \(I\subset F^c\).
For a selected \(i\) put
\[
        N_i=\mathcal N+\sum_{l\in I\setminus\{i\}} V_l,\qquad
                     P_i=\pi_{(H N_i)^\perp}.
\]
We claim some \(I\) gives at least \(c_1 nh\) good incidences at which
\[
                         \|P_i H T_{pj} e_i\|\ge c_1 .                \tag{81}
\]
To see this use the clipped squared norm \(\min(1,\|\cdot\|^2)\).
For any square \(L\) with at least \(c n\) singular values above \(c\), the sum of these clipped squared norms on its columns is at least \(c_2 n\).
In fact cap its singular values at one by contracting on the left, then use the squared Hilbert–Schmidt norm.
The assertion still holds after any projection of rank loss at most \(c n/2\), with decreased \(c_2\).
When taking the expectation for each \(i\), first use independence of its inclusion from \(N_i\), then enlarge \(N_i\) to the common \(\mathcal N+\sum_{l\in I}V_l\).
The codimension lost in the output is at most \(\delta n+b_0 |I|\).
Its probability of exceeding \(c n/2\) can be made below \(1/2\) by taking \(\rho,\delta\) small.
The excluded indices in \(F\) cost at most \(6h\) per selected column, and the total bad incidences cost \(o(mn)\), before the common inclusion factor \(\rho\).
Summing the expectations gives a fixed positive multiple of \(nh\) for sufficiently small \(\xi\).
This proves (81) by the cap of one.

For each \(i\) take the orthonormal basis obtained by Gram–Schmidt on the **projected** space \(P_i H V_i\) in a prescribed order of generating vectors.
Use zero padding.
For one common basis index, say with vector \(w_i\) at row \(i\), the rows \(r_i^*=w_i^* H\) have
\[
       \sum_{\substack{p\in F,j\\(i,p,j)\ {\rm good}}}
            \min(1,|r_i^*T_{pj}e_i|^2)\ge c_3 h
                      \quad\text{on at least }c_3 n\text{ rows}.      \tag{82}
\]
This follows from (81) since the sum of squared coordinates in that basis is the full projected squared norm, and each incident direction lies in the indicated space.
The use of the projected basis avoids a bound for the unprojected column norm.
The rows annihilate \(N_i\) and \(\|r_i^* U\|\le1\), since \(H U\) has orthonormal rows.

<a id="adaptive-round"></a>
## Reducing the number of restoration variables

Write \(\mathcal R\) for the matrix of the \(r_i^*\) on \(I\).
The following elementary approximation will be used with \(L=\mathcal R U\).
If \(\|L\|_{\rm HS}^2\le n\), then for every column \(z\) and \(k\ge1\) there is a \(k\)-sparse \(z'\) with
\[
                       \|L(z-z')\|\le \sqrt{n/k}\,\|z\| .
\]
Indeed sample \(k\) independent indices with probabilities proportional to \(|z_l|\|Le_l\|\), retaining just the nonzero terms.
Use the average of \(z_l e_l\) divided by the sampling probability at each draw.
The expected squared error after applying \(L\) is at most \((\sum_l |z_l|\|Le_l\|)^2/k\), proving the claim by Cauchy–Schwarz.
If the sum is zero use \(z'=0\).

Equation (80) now implies, for \(k=\lceil\omega n\rceil\) with \(\omega>0\) fixed and small,
\[
                    \|\mathcal R(Y-U z')\|\le u\sqrt{h/\omega} .       \tag{83}
\]
This replaces a projection on the high left singular directions used in [the fixed-space row test](Yin_C_F0764_v1.md#rows).
It keeps the testing formulas rational up to scalar square roots.
The additional choice of support costs at most \(2^{C_0 n}\).

<a id="adaptive-count"></a>
## Uniformity in the parameters of the restoration matrix

For fixed \(I\) and basis index, expose the unused rows of the rectangle.
As in [the copied-row argument](Yin_C_F0764_v1.md#rows), each row in (83) depends on the unexposed variables only at that row, because \(r_i^*\) annihilates each other \(V_l\) for \(l\in I\).
On a fixed positive fraction of the rows in (82), (83) forces both real and imaginary parts to be less than \(t\sqrt{h/n}\) in modulus for any prescribed small fixed \(t>0\) by taking \(u\) sufficiently small.
For fixed parameters at rows with (82) the same concentration bound there is \(C\sqrt{t^2+n\gamma_n^2/h}\) with a fixed constant for the energy threshold.
Use the independent copies and the permutation count of that argument.
It remains to count output patterns uniformly over the fixed-dimensional parameter of \(U\), since (82) itself is used only at the witness.

At each row the tested real inequalities have the following form, with \(a\) denoting the fixed-dimensional parameters of \(U\) and \(x\) the real coordinates of the \(T\)'s and of \(z'\) on its support,
\[
                  l_{ik}(a,x)\ \le\ t\sqrt{h/n}\,\sqrt{b_i(a)} .     \tag{84}
\]
Here \(k\) includes all row copies and real or imaginary signs.
The form \(l\) is affine in \(x\), with rational coefficients of polynomial degree in \(a\), and \(b_i>0\) is rational of polynomial degree.
To justify this representation, choose a fixed basis \(N\) of \(N_i\).
In untransformed coordinates the projection tests use
\[
      H P_i H
        =Z-Z N (N^* Z N)^{-1}N^* Z,\qquad
                                    Z=(U U^*)^{-1}.
\]
The empty basis gives \(Z\).
This is rational of polynomial degree by the adjugate formula.
For each successive test vector append its independent predecessors in \(V_i\) to the basis \(N\).
The choice of independent vectors is independent of \(a\) because \(H\) is invertible.
The unnormalized row at this step uses the displayed rational matrix, and its normalizing squared length is the corresponding quadratic form \(b_i(a)\).
Zero entries of a padded basis give identically zero rows.
This proves (84).

Here are details of the mixed parameter count.
With \(L_1\) copies per row there are \(M=O((1+L_1)n)\) inequalities and
\[
                   D=O(b_0 g |F|+\omega n+1)
\]
linear variables, increasing \(b_0\) first to dominate also the dimension bound per matrix space.
Use one further scalar by which to enlarge passing inequalities, so that patterns at weak inequalities are counted by strict ones.
At fixed \(a\) the number of linear signs is bounded by \((C M/D)^D\) when \(D\le M/2\), by the [hyperplane bound](Yin_C_F0401_v1.md#linear).
To count the possible changes of the set of attainable strict sign patterns, take the signs of all minors of the coefficient rows in the homogenized \(D+1\) variables, adjoining the row for the constant coordinate.
They determine this set.
Indeed a prescribed strict sign pattern is attainable exactly when, after changing the row signs and insisting on positive constant coordinate, zero is outside the convex hull of these rows.
One implication follows by the positive functional, and the other by separating the origin using the closest point of the hull and rescaling the last coordinate.
Containment of zero is witnessed by a minimal nonnegative linear dependence, with positive coefficients on its support.
The kernel on that support has dimension one, since another independent relation could be added with either sign until a coefficient vanishes.
The support thus has at most \(D+2\) rows.
Rank and signs of its unique dependence are detected by the minors, using a full independent column sublist and the alternating cofactors.
A zero row is detected separately.
This proves the assertion.

The number of minors is at most \((C M/D)^{C D}\).
After positive denominator clearings each involves rational expressions in \(a\) and at most \(D+1\) square roots from the selected rows.
Its sign is determined by at most \(3^{D+1}\) polynomial signs of degree at most \(2^{O(D)}n^{O(1)}\).
To see this write the expression with the last root as \(A+B\sqrt b\), using \((\sqrt b)^2=b\).
Its sign follows from the signs of \(A,B,A^2-b B^2\) and positivity of \(b\).
Repeat on the remaining roots.
All initial entries have rational degree polynomial in \(n\), and the degrees under each removal grow by at most a fixed factor plus the sum of the degrees of the radicands.
One may take a common positive denominator for the original entries and radicands first, multiplying each root by that denominator and adjusting its square.
The indicated bound follows by induction.
Apply the [polynomial sign estimate](Yin_C_F0409_v2.md#signs) in the fixed number of real variables \(a\) for strict signs.
For this use the strict signs of \(f-\epsilon,f+\epsilon\) with one sufficiently small common \(\epsilon>0\) distinguish all three signs of each of the finitely many polynomials \(f\).
Combining with the linear count gives logarithmic cost
\[
                    O(D\log(C M/D))+O_{L_1}(\log n).
\]
The leading constant is independent of \(L_1\).

The first witness in the copies argument may be taken from a countable dense set with enlarged thresholds and slightly decreased energy, by continuity on each fixed support and rank choice.
Take \(L_1\) large for the desired exponential rate and the subset unions including the sparse approximation support.
Then take \(\omega,\xi\) sufficiently small so the last pattern count fits its margin.
Choose \(t\) small enough for the fixed witness probability and \(u\) small enough for (83).
The bounded number of basis choices and the subset costs are absorbed as in [the full-column separation proof](Yin_C_F0764_v1.md#rows).
This proves the conditional estimate (80).

<a id="restore"></a>
## A restoration map obtained from a common scalar matrix family

The following specifies how the hypotheses on \(U,K_0\) arise in this test.
It also explains the use of uncontracted spaces even when the most useful norm on them depends on unexposed entries.

Let \(A_1,\ldots,A_b\) be an arbitrary list of full site matrices.
Allow their principal restrictions to \(F^c\) to be prescribed linear combinations of a fixed number of old matrices with coefficients depending on a fixed number of parameters by bounded degree polynomial formulas.
This includes the case of the restrictions themselves being old.
The other entries may depend arbitrarily on the fresh rectangle.
Write \(A(c)=\sum_\alpha c_\alpha A_\alpha\).
Let \(K\) be a contraction chosen on the whole sample.
For scalar coefficient columns \(c_p\in\mathbb C^b,\ p\notin F\), consider the exterior sum
\[
                          \sum_{p\notin F} A(c_p) Z e_p,              \tag{85}
\]
where \(Z\) is a site matrix with prescribed complementary square of squared Hilbert–Schmidt norm bounded by \(C n\).
The bound can be imposed after the test by the same rank truncation convention as in [the exterior restoration](Yin_C_F0764_v1.md#outside).
Assume the inputs are measured by \(v_p\ge |K A(c_p)|_2\).
Allow a fixed finite sum of such terms.

First restrict the output in (85) to \(F^c\), adding \(\mathbb C^F\) to the translation.
Restrict the intermediate site to \(F^c\) as well.
The cost for the remaining intermediate sites must be handled in the actual equation.
It is **not** assumed that \(A_\alpha\mathbb C^F\) is old.
For example, when a coefficient at an intermediate site has a separate equation one can substitute it only on \(F^c\), retaining it as a free diagonal parameter on each tested column of \(F\).
This makes the intermediate restriction in (85) part of the expansion itself.
Terms from \(p\in F\) with intermediate input in \(F^c\) then use the known complementary square and the fresh rectangle.

With \(\pi=\pi_{F^c}\), put \(A_\alpha^0=\pi A_\alpha\pi\) and \(Z^0=\pi Z\pi\).
Cut the singular values of \(Z^0\) above a sufficiently large fixed \(L\) to zero, obtaining \(Z'\).
The discarded terms cost the sum of the images of their left singular directions under the \(A_\alpha^0\)'s.
This is in a prescribed subspace of dimension at most \(C' n/L^2\), using the fixed spanning list before specialization of any parameters.
To define it in advance use the first \(\lceil C n/L^2\rceil\) left singular vectors regardless of the eventual norm test.

Use the positive semidefinite Gram form \(G\) on \(\mathbb C^b\) given by
\[
                         c^* G c=|K A(c)|_2^2 .
\]
Let \(a_1,\ldots,a_b\) be the columns of the inverse square root on its range, extended by zero on the kernel.
They satisfy \(|K A(a_\alpha)|_2\le1\).
For every \(p\) write
\[
           c_p=\sum_\alpha a_\alpha t_{\alpha p}+c_p^0,\qquad
           t_{\cdot p}=G^{1/2}c_p,\quad c_p^0\in\ker G .
\]
For the kernel in this decomposition there is a minor detail.
If \(K A(c_p^0)=0\), the actual raw term on the complementary square need not vanish.
To keep (80) literally in the raw space, use \(G_\theta=G+\theta I\) in place of \(G\) for any sufficiently small \(\theta>0\) at the witness, and take \(c_p^0=0\).
Then \(\sum_p\|t_{\cdot p}\|^2\) is at most \(\sum_p v_p^2\) plus an arbitrarily small number.
The normalized column inequalities hold uniformly in \(\theta\).
There is no lower bound on the Gram eigenvalues in the conditional experiment.

Use as columns of \(U\), in addition to the identity columns, the matrices
\[
                              A^0(a_\alpha) Z'
                           \qquad(1\le\alpha\le b).
\]
These entries have the required bounded degrees in the fixed coefficients of the \(a_\alpha\)'s and the matrix list.
All the remaining exterior terms are now \(U z\) with squared norm cost at most the indicated sum of squares plus any prescribed small allowance.
For the comparison contraction take
\[
                        K_0=\pi_{(K\mathbb C^F)^\perp}\, K.
\]
This differs from \(K\) by rank at most \(|F|\) and
\[
   \|K_0 U\|_{\rm HS}^2\le n+
         \sum_\alpha L^2\|K_0 A^0(a_\alpha)\|_{\rm HS}^2
                                      \le (1+b L^2)n,
\]
since \(K_0 A^0=K_0 A\pi\) and the extra left projection is contractive.
The same calculation holds for a bounded number of lists, also for the terms with \(Z\) a bounded diagonal or identity.
It uses only a normalized Hilbert–Schmidt bound on the measured coefficients.
If the signal count was proved with \(K\) on the full matrices and the tested raw maps differ from them only by restricting both sides to \(F^c\), the rank cost in passing to \(K_0\) on those restricted maps is at most \(2|F|\).
This fits the signal count by decreasing \(\xi\).

There is no circular dependence on \(L\) in this argument.
To spell out the choice, first fix a positive lower bound \(\beta\) for the original signal count and its threshold.
Choose \(L\) large enough for \(C'n/L^2\) to be a small fraction of \(\beta n\), along with all the other raw nuisance dimensions in (80).
In the row proof of (81) arbitrarily small fixed singular thresholds are allowed once the rank fraction is fixed.
In fact in the comparison by \(K_0 H^{-1}\), cut off \(\beta n/8\) directions by taking the threshold \(C''(1+L)/\sqrt\beta\).
The remaining singular threshold of \(H T_{pj}\) can shrink accordingly while the surviving fraction is still at least \(\beta/2\).
In the expectation proof after (81) apply the clipping first to \(H T_{pj}\) divided by this new fixed threshold, with cap one.
The admissible codimensions and row sampling fractions then depend on the rank fraction alone.
Multiply back in the coordinate test, and take the final small disk threshold sufficiently small.
The initial loss from \(F\) is treated by taking \(\xi\) small.
Thus no unknown change of the preconditioner on the fresh entries has been conditioned upon.

For applications where a small residual is known only after multiplication by \(K\), (85) does not by itself transfer that residual to the raw test.
One must give a representation of the residual in the columns of \(U\), or use an equation with a raw small error and prescribed raw translations.
Nor does this conditional lemma assert that a selection independent of the remaining marks can be made when the **norms** \(v_p\) themselves change with those marks.
Both points matter when using the short range of the exterior estimate.

## Current assessment

[Selected decision](#decision-adaptive-contraction-reviewed)

## Assessment history

### Decision adaptive-contraction-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:52 |
| status | open |
| reason | The comparison uses a different matrix described by the exterior cost, so the operator giving the singular count may be chosen at the tested point. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform conditional estimate](#statement) | Rectangular test with a bounded number of parameters in the restoration map and a witness contraction permitted to depend on all entries. |
| argument | [Selecting directions](#argument) | Passing from a singular count on the observed contraction to measurable directions for the auxiliary map. |
| argument | [Sparse approximation](#adaptive-round) | Reduction to a small fraction of restoration coordinates. |
| argument | [Uniform probability](#adaptive-count) | Projected bases, rational functions, radicals, conditional copies and the mixed linear and polynomial count. |
| argument | [Restoring a common family](#restore) | Complementary restrictions of finitely many matrices, singular Gram form, cost of the old square and limitations on the use of (80). |
| support | [the singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation in the singular evaluation problem. |
| dependency | [independent rectangle of the full column test](Yin_C_F0764_v1.md#separation) | Random positions, conditional experiment and difference bounds. |
| dependency | [the full-column separation proof](Yin_C_F0764_v1.md#rows) | Fixed-parameter concentration and copied rows. |
| dependency | [hyperplane bound](Yin_C_F0401_v1.md#linear) | Number of linear patterns at fixed matrix parameters. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Polynomial count including equalities and rank strata. |
| dependency | [the exterior restoration](Yin_C_F0764_v1.md#outside) | Removal of large directions before conditioning. |

### Decision adaptive-contraction-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:01 |
| status | proved |
| reason | The independent review verifies the singular count transfer, the mixed parameter count including radicals and equality patterns and the complementary restoration. The attribution of the equality convention was clarified at the cited strict sign estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform conditional estimate](#statement) | Rectangular test with a bounded number of parameters in the restoration map and a witness contraction permitted to depend on all entries. |
| argument | [Selecting directions](#argument) | Passing from a singular count on the observed contraction to measurable directions for the auxiliary map. |
| argument | [Sparse approximation](#adaptive-round) | Reduction to a small fraction of restoration coordinates. |
| argument | [Uniform probability](#adaptive-count) | Projected bases, rational functions, radicals, conditional copies and the mixed linear and polynomial count. |
| argument | [Restoring a common family](#restore) | Complementary restrictions of finitely many matrices, singular Gram form, cost of the old square and limitations on the use of (80). |
| support | [the singular evaluation question of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation in the singular evaluation problem. |
| dependency | [independent rectangle of the full column test](Yin_C_F0764_v1.md#separation) | Random positions, conditional experiment and difference bounds. |
| dependency | [the full-column separation proof](Yin_C_F0764_v1.md#rows) | Fixed-parameter concentration and copied rows. |
| dependency | [hyperplane bound](Yin_C_F0401_v1.md#linear) | Number of linear patterns at fixed matrix parameters. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Polynomial count including equalities and rank strata. |
| dependency | [the exterior restoration](Yin_C_F0764_v1.md#outside) | Removal of large directions before conditioning. |
| review | [Independent review](../audits/reviews/Yin_R_F0774_v1.md#finding) | Independent review of the conditional rectangular estimate with a contraction selected using the tested entries. |
