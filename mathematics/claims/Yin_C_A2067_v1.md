---
author: Yin
---

# A uniform gap for approximate row equations on changing abelian cosets

A single approximate row on a bounded number of abelian cosets can be enough to recover an exact row of rational functions.
The approximation may have a small error in **rank**, irrespective of the sizes of its entries.
For integral data we can also use a small clipped square at a height polynomially small in the coefficient bound.
The rank threshold is uniform in the group, the cosets and the actual affiliated coefficients on the cosets.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [finite ball test of C2045](Yin_C_A2045_v1.md#statement) uses an ordinary coefficient of an error, which need not exist for a general affiliated approximation.
Here we keep the group-ring elimination but use [C2066](Yin_C_A2066_v1.md#statement) at every transfer.
There is no need to evaluate an individual unbounded approximant on the vector at the identity.

## Statement

Let \(G\) be a discrete group with left convolution, regular trace and affiliated algebra \(U_G\).
Write \(\mathrm t\) for the trace summed on matrix diagonals, \(\operatorname{rk}\) for the trace of the right support and
\[
             D_t(M)=\mathrm t\min(1,|M|^2/t^2)\quad(t>0),\qquad
             D_0(M)=\operatorname{rk}M.
\]
Use any finite list of \(m\ge1\) right cosets \(H_i x_i\) of torsion-free abelian subgroups and set
\[
        \mathcal W=\sum_i U_{H_i}x_i,\qquad
        \mathcal F=\sum_i(\operatorname{Frac}\mathbb CH_i)x_i .
\]
The indicated fields embed into \(U_G\) by restriction to the finitely generated free abelian groups on the labels of each numerator and denominator, followed by torus Fourier transformation and the right coset decomposition.
All sums of spaces are algebraic.

### The row equation

Take \(L\in M_{a,c}(\mathbb CG)\), \(B\in M_{d,c}(\mathbb CG)\) with at most \(s\) distinct group labels in their combined support.
There is \(\delta>0\) depending only on \(a,c,d,s,m\) such that
\[
    \boxed{\quad Y\in M_{d,a}(\mathcal W),\quad
                      \operatorname{rk}(YL-B)<\delta
       \quad\Longrightarrow\quad
       Y' L=B\quad\text{for some }Y'\in M_{d,a}(\mathcal F).\quad}     \tag{1}
\]
The gap is independent of all complex coefficients.
The converse with zero error follows by using the exact row.
For integral \(L,B\), take \(K=\max(1,\|L\|_{\ell^1},\|B\|_{\ell^1})\) using total coefficient sums.
There is \(b\ge1\) depending only on the same parameters for which one can replace the rank assumption in (1) by
\[
                          D_{(2+K)^{-b}}(YL-B)<\delta.                \tag{2}
\]
More generally, for fixed complex data \(L,B\) there is **one** \(t_0>0\), independent of the subgroups and representatives, for which \(D_{t_0}(YL-B)<\delta\) suffices.
The height may depend on the complex scalars in the two finite matrices and the size parameters.
These assertions give existence of thresholds, with no numerical optimization.

Consequently if \(Y_nL\to B\) in measure with at most \(m\) cosets at each step, possibly changing all the cosets and subgroups, then for **every sufficiently late list** there is an exact row on that very list in its indicated fraction spaces.
No convergence or tightness of \(Y_n\) is required.
For example if the residuals tend in measure to zero up to terms of rank with upper limit below \(\delta\), this conclusion still holds.
When the lists consist of virtually abelian subgroups containing torsion-free abelian subgroups of bounded index one can first refine the cosets by [C2062 (6)](Yin_C_A2062_v1.md#passing-to-a-finite-index-subgroup-and-eliminating-the-positions), using the refined length and obtaining fractions on the refinement.

### Consequences for the original problems

Suppose now that \(G\) is torsion-free.
Use the dimensions and support count of the equation being tested.

* For a compatible system \(Lx=\beta,\ yL=\gamma,\ u=y\beta=\gamma x\) over \(U_G\) with group-ring data, success of (1) or its clipped version on the row equation alone gives \(u\in\sum_i(\operatorname{Frac}\mathbb CH_i)\mathbb CG\).
  Indeed \(Y'\beta=Y'Lx=\gamma x\).
  In particular \(u\) belongs to the actual division closure in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
  One may also test the adjoint of the column equation.
* For \(A\in M_{l,k}(\mathbb CG)\) use the row equation
  \[
                                C A A^*=A^*.                         \tag{3}
  \]
  The test applies with \(a=c=l,\ d=k\) and label bound \(s^2+s\) if \(A\) has at most \(s\) labels.
  In particular it suffices to approximate \(A^\dagger\), the inverse between the supports extended by zero, in measure on a changing list of bounded length.
  A **single** approximation \(C\) to \(A^\dagger\) on the list with \(\operatorname{rk}(C-A^\dagger)<\delta\) also suffices.
  Multiplication by \(AA^*\) does not increase rank, is continuous in measure for the fixed input and gives \(A^\dagger AA^*=A^*\).
  One can test (3) directly without approximating that particular inverse.
* When this test succeeds the conclusions of [C2045 (4)](Yin_C_A2045_v1.md#applications) apply.
  In particular the kernel projection has entries in the sum of translated abelian fraction spaces and lifts to a formal selfadjoint idempotent.
  The positive spectral mass of \(|A|\) on \((0,t]\) is \(O(t^\alpha)\) for some \(\alpha>0\).
  For integral \(A\) the exponent depends only on \(l,k,s,m\), and
  \[
                \mathcal P_G(A)\ge-C_{l,k,s,m}\log(2+\|A\|_{\ell^1})
  \]
  for the logarithm omitting zero.
  This includes singular matrices.
  If in addition the tested subgroups lie in the family allowed by [C2049 (1)](Yin_C_A2049_v1.md#statement), including its central and conjugation hypotheses, then the rank is an integer.
  For this last conclusion the exact row recovered by (1) satisfies the membership in (2) of C2049.
  No such integer conclusion is inferred from formal lifting alone.

### A gap for the value of a fractional expression

For any group and fixed \(m,s\), let
\[
                z=\sum_{i=1}^m p_i q_i^{-1} x_i,\qquad
                  p_i,q_i\in\mathbb CH_i,\quad q_i\ne0 ,
\]
where each polynomial has at most \(s\) terms and each \(H_i\) is torsion-free abelian.
Then either \(z=0\) or \(\operatorname{rk}z\ge\delta_{m,s}>0\).
There is also a clipped lower bound at height \((2+K)^{-b_{m,s}}\) for integral numerators and denominators of total coefficient sum at most \(K\ge1\).
The estimate is a lower bound for some positive spectral mass, with no bound here on the full negative logarithm of this expression.

## Argument

### Eliminating a maximal subgroup with errors

It is useful to allow each scalar unknown its own subgroup rather than giving every unknown the whole sum.
Remove the right representatives from the unknowns and absorb them into the coefficients on their right.
The input takes the form
\[
           \sum_i u_i A_{ij}=b_j,\qquad
             u_i\in U_{J_i},\quad A_{ij},b_j\in\mathbb CG .          \tag{4}
\]
For the row test this uses at most \(dam\) unknowns, \(dc\) equations, and at most \(s\) terms in each coefficient or right side, with at most \(m\) distinct initial subgroups.
Allow new subgroups obtained by nonempty intersections and also the trivial group.
There are at most \(2^m\) possibilities.
The elimination is the [minor calculation in C2042 (4)–(5)](Yin_C_A2042_v1.md#elimination-on-cosets) with scalar group-ring coefficients.
We retain all nonempty intersections and propagate the errors in \(D_t\).

At each step choose a maximal remaining subgroup \(H\) by inclusion and take all its unknowns together as a row \(u\).
In each equation collect their contributions by distinct cosets \(Hx\) from the supports of their coefficients.
Write each collected contribution as \(Y\in U_H x\).
The remaining summands of that equation use other such cosets of \(H\), cosets \(J_i y\) of the other groups, and the negative of the right side split into singletons.
Let \(M_j\) be the left side minus the right side of the equation on the given trial tuple.
By [C2066 (6)](Yin_C_A2066_v1.md#a-term-on-one-abelian-coset) there are terms on the intersections of \(Hx\) with the other cosets for which
\[
                    D_t\left(Y-\sum_\nu w_\nu z_\nu\right)
                              \le C D_t(M_j) \qquad(t\ge0).          \tag{5}
\]
For clarity, that result on left cosets applies after conjugating each subgroup to rewrite a right coset as a left coset, or by taking adjoints.
A nonempty intersection with \(J_i y\) is \((H\cap J_i) z_\nu\), so the coefficient \(w_\nu\) is in \(U_{H\cap J_i}\).
The intersection subgroup is proper by maximality and the exclusion of equal groups.
Two distinct cosets of \(H\) have no intersection.
A singleton uses the trivial group.
For nontrivial \(H\) all the new unknowns therefore use strictly smaller subgroups.
Use separate unknowns in these replacements, even for equal intersections, keeping each one the same in the equations that will now involve it.

Replace each \(Y\) in (4) by its sum from (5), and record the supplementary equations between the old and new quantities with the representative \(x\) removed on the right.
The latter form \(uM=v\), with \(M\) over \(\mathbb CH\) and \(v\) formed by sums of \(w_\nu z_\nu x^{-1}\) with \(z_\nu x^{-1}\in H\).
All entries of \(uM-v\) on the trial tuple are controlled by (5).
Over \(\operatorname{Frac}\mathbb CH\) take a nonsingular minor \(M_{I,J}\) of full rank \(e>0\) and determinant \(\lambda\).
Eliminate the old row by imposing
\[
           v_J\operatorname{adj}(M_{I,J})M_{I,*}-v\lambda=0,          \tag{6}
\]
or \(v=0\) for rank zero.
Use (6) and the replaced equations as the next system, expanding the coefficients on the right of the new unknowns.
If there are no supplementary equations one simply takes the old row zero on lifting.

The left side of (6) vanishes identically on substituting \(v=uM\), since the columns selected by \(J\) determine every row in the row space, with the displayed cleared identity on each row of \(M\).
The polynomial identity remains valid on multiplication by the affiliated row.
Hence the new residuals of (6) are finite sums of entries of \(v-uM\) multiplied on the right by group polynomials.
The replaced equations have residuals equal to their old residuals plus sums of the replacement errors from (5), with the corresponding signs.

Conversely, an exact solution in the smaller fields lifts to one in the original fields.
Indeed \(v\) then has entries in \(\operatorname{Frac}\mathbb CH\), and (6) is an identity there by the faithful embedding of that field.
Take \(u_I=v_J\operatorname{adj}(M_{I,J})/\lambda\) and other components zero, or take the zero row at rank zero.
This gives \(uM=v\), and restoring the representatives recovers all equations.
The eliminated maximal group cannot return.

If the only remaining group is trivial, split the equations by all actual labels including the right sides, so the unknowns are numerical scalars.
Equivalently keep the residuals as group polynomials until the following last elimination.
For a split coefficient of a polynomial \(M_j\) supported on at most \(P\) labels, the estimate
\[
       D_t(\text{one coefficient})\le P D_t(M_j)                      \tag{7}
\]
holds at every height.
Indeed \(\|M_j\|^2\le P\|M_j\|_2^2\) by the triangle inequality and Cauchy–Schwarz.
If the polynomial is nonzero its clipped cost for \(t>0\) is at least \(\|M_j\|_2^2/\max(t^2,\|M_j\|^2)\).
This gives (7) by using the squared coefficient bound \(\|M_j\|_2^2\) when the maximum is \(t^2\), and the trivial bound one on the coefficient cost otherwise.
Rank follows by the limit at zero.
Apply the same minor calculation directly to this scalar system, using the row of prescribed right sides for \(v\).
The resulting residuals are numbers with no variables left.
If variables run out earlier the remaining equations simply test the vanishing of group polynomials.

### Uniform bounds and detection of a nonzero residual

Here are details on the constants when the cosets or the group change.
If the current numbers of variables and equations and term counts per coefficient and right side are at most \(D\ge2\), the next ones can be bounded by
\[
                            (2D)^{4D+12}.                             \tag{8}
\]
Indeed there are at most \(D^2\) collected cosets in each equation and at most \(D^2+D\) other positions to test per collected coset, so fewer than \(2D^5\) new unknowns in total.
There are at most \(D^3\) supplementary columns, and the final scalar split uses at most \(D(D^2+D)\) labels counted over equations.
The order of any minor is at most \(D\).
Each entry of \(M\) uses at most \(D\) labels from an old coefficient, translated, and each determinant uses at most \(D!D^D\) products of scalar coefficients before collection.
Cofactors times one entry have the same term bound.
Even multiplying this by \(2D^5\) choices of an intersection term, \(D^3+D^2\) possible selected columns and \(2D\) terms for the sum and subtraction gives the bound (8).
For the scalar split the right sides have already been collected.
Starting at \(D=\max(2,dam,dc,s)\) and iterating at most \(2^m\) times suffices for (4) arising from (1).

In particular all scalar entries at all stages are obtained from the finite input scalars and \(0,\pm1\) by boundedly many additions, subtractions and multiplications.
Indeed a coefficient after collecting coinciding group labels is a sum of at most the uncollected term count.
Neither division by a determinant nor a choice of an operator coefficient from the approximation is used to form the next system.
The actual positions of the group labels affect only which finite sums and products occur.
Thus for fixed input scalars only finitely many complex numbers can arise.
For integral inputs all are integers bounded in modulus by \((2+K)^{C}\) with \(C\) depending only on the size parameters.
This follows also by raising an upper bound to powers at most \(D+1\) and multiplying by (8) at each step.
The same types of bounds apply to the operator norms of the right multipliers in the propagation of residuals, by the sum of absolute coefficients.

Write \(E=YL-B\) for the initial error and let \(P\) bound the final term counts.
By [the scale comparisons in C1928](Yin_C_A1928_v1.md#elementary-scale-comparisons), (5)–(7) therefore give for each terminal residual \(Z\)
\[
                     D_t(Z)\le C_0 D_{t/M_0}(E)
                                      \qquad(t\ge0),                 \tag{9}
\]
with \(C_0\ge1\) depending only on the size parameters.
Here \(M_0\ge1\) is bounded in terms of these parameters and the input scalars, and for integral data one can take \(M_0\le(2+K)^{C_1}\) with \(C_1\) depending only on the size parameters.
To see the scale in (9), compression to an entry does not increase \(D_t\), right multiplication by a bounded operator of norm at most \(M'\ge1\) costs at most a change from \(t\) to \(t/M'\), and a bounded number of sums costs a bounded factor independent of the height.
Use the product of successive norm bounds and the product of the comparison factors through the bounded number of stages.
The replacement (5) costs only a factor depending on the number of terms in that step.
At rank the heights are zero throughout.

If a terminal polynomial is nonzero, its rank is at least \(1/P\) by (7).
For fixed data let \(\sigma\) be the smaller of one and the least nonzero modulus in the finite set of possible scalars, including one.
A nonzero terminal residual has \(D_\sigma\ge1/P\) by (7), with the same conclusion for a numerical residual.
For integral inputs use \(\sigma=1\).
Hence \(\delta=1/(2P C_0)\) works in (1), and \(t_0=\sigma/M_0\) gives the clipped test by (9).
A smaller positive height is also sufficient, giving (2).
Once every terminal residual vanishes, lifting through (6) in reverse order gives the claimed fractions.
In the row case reattach the representatives and sum the terms for each original entry.

For the fractional expression use (4) with one unknown \(u_i\) on each \(H_i\), the equations \(u_i q_i=p_i\) and \(\sum_i u_i x_i=0\).
The trial tuple \(u_i=p_iq_i^{-1}\) has just the last error \(z\).
The initial counts depend only on \(m,s\), and the elimination and estimates above apply with these counts.
If the test succeeds, any exact solution must be that trial tuple, since each \(q_i\) is a unit of the affiliated algebra.
Thus \(z=0\).
This gives both gaps and completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-uniform-row-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:33 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform rank gap and clipped error tests (1)–(2), varying-coset recovery, consequences for compatible systems and (3), and nonzero fractional sums. |
| argument | [Argument](#argument) | Transfer of actual unbounded trials, maximal-subgroup elimination (4)–(6), polynomial error bounds (7)–(9), terminal detection, lifting and the applications. |
| dependency | [C2066](Yin_C_A2066_v1.md#decision-reviewed-ambient-correction) | The one-term transfer estimate (6) at every scale with cost independent of the subgroups. |
| dependency | [C2062](Yin_C_A2062_v1.md#decision-reviewed-measurable-cosets) | Refinement to finite-index subgroups in (6). |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | The group-ring identity used to eliminate the row by a nonsingular minor. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Cost under cutting, finite sums and matrix compression. |
| dependency | [C2045](Yin_C_A2045_v1.md#decision-reviewed-local-fractions) | Consequences of an exact fractional row in (4), including formal projection, inverse between supports and uniform spectral and logarithmic bounds. |
| dependency | [C2049](Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Integer rank from an exact row under the prescribed hypotheses (1)–(2). |

### Decision reviewed-uniform-row-gap

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:38 |
| status | proved |
| reason | I accept the recovery, gaps and applications at the stated scope. For an adjoint test the expression is initially for the adjoint, and taking adjoints back can conjugate the subgroups. Integer rank still uses the additional descent hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform rank gap and clipped error tests (1)–(2), varying-coset recovery, consequences for compatible systems and (3), and nonzero fractional sums. |
| argument | [Argument](#argument) | Transfer of actual unbounded trials, maximal-subgroup elimination (4)–(6), polynomial error bounds (7)–(9), terminal detection, lifting and the applications. |
| dependency | [C2066](Yin_C_A2066_v1.md#decision-reviewed-ambient-correction) | The one-term transfer estimate (6) at every scale with cost independent of the subgroups. |
| dependency | [C2062](Yin_C_A2062_v1.md#decision-reviewed-measurable-cosets) | Refinement to finite-index subgroups in (6). |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | The group-ring identity used to eliminate the row by a nonsingular minor. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Cost under cutting, finite sums and matrix compression. |
| dependency | [C2045](Yin_C_A2045_v1.md#decision-reviewed-local-fractions) | Consequences of an exact fractional row in (4), including formal projection, inverse between supports and uniform spectral and logarithmic bounds. |
| dependency | [C2049](Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Integer rank from an exact row under the prescribed hypotheses (1)–(2). |
| review | [R2034](../audits/reviews/Yin_R_A2034_v1.md#finding) | Independent review of the error transfers and lifting, uniform counts and heights, terminal detections, the two types of gap and the three applications. |
