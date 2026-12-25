---
author: Yin
---

# Signed incidence matrices with finite stabilizers

A signed incidence matrix has nonnegative omitted logarithm in the trace weighting a vertex by the reciprocal of its stabilizer order.
Its positive small singular values satisfy a linear bound with no degree factor.
This includes compressions of matrices with at most two signed group elements per row to finite subgroup character spaces, after rescaling each column.
The proof cuts infinite components by sparse random roots and uses a separate estimate on a single path for the spectral bound.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They address the ungrounded components left by the [row selection of C1873](Yin_C_A1873_v1.md#a-square-selection-of-incidence-rows) in the presence of torsion.

## Statement

Let a countable group \(\Gamma\) act on a countable vertex set \(V\) with finitely many orbits and finite stabilizers.
Use representatives \(v_i\), stabilizer orders \(d_i\), \(M=\sum_i 1/d_i\), and the diagonal sum
\[
           \mathcal T(Z)=\sum_i d_i^{-1}
                     \langle Z\delta_{v_i},\delta_{v_i}\rangle .
\]
Let \(L\) have rows of the form \(\pm x_v\) or \(\pm x_v\pm x_w\), allowing loops, parallel edges and zero rows, with bounded incidence degree.
Assume the group permutes the rows and vertices preserving the incidence data up to signs on rows and variables.
In particular the diagonal of every spectral function of \(|L|\) is invariant.
Then
\[
  \mathcal T(\log^\circ |L|)\ge0,\qquad
  \mathcal T(1_{(0,h]}(|L|))\le4Mh\qquad (h\ge0),                     \tag{1}
\]
where \(\log^\circ\) is the logarithm on \((0,\infty)\) and zero at zero, evaluated by integration.

Here is the form for group rings.
Let \(Y\) be a rectangular matrix over \(\mathbb Z\Gamma\) with at most two signed terms per row, counting multiplicity.
For each column \(i\) take a finite subgroup \(H_i\) of order \(d_i\) and a character \(\chi_i:H_i\to\{\pm1\}\).
Set
\[
  p_i=d_i^{-1}\sum_{h\in H_i}\chi_i(h)h,\quad
  p=\operatorname{diag}(p_i),\quad D=\operatorname{diag}(d_i),\quad
  R=Yp,\quad \widehat R=R D^{1/2}
\]
and take \(p\) as domain.
In the restricted summed group trace \(\mathrm t_p\), (1) holds for \(\widehat R\) with \(M=\mathrm t(p)\).
If \(R\) is injective there, then
\[
          \mathrm t_p\log(R^*R)\ge-\sum_i(\log d_i)/d_i.              \tag{2}
\]
These assertions for group rings hold for arbitrary discrete groups.

## Argument

### Diagonal averages

Join vertices using two-term rows, retaining all occurrences even for cancellations.
For every nonnegative invariant function \(F(v,w)\) on ordered vertex pairs one has
\[
   \sum_i d_i^{-1}\sum_w F(v_i,w)
               =\sum_j d_j^{-1}\sum_v F(v,v_j).                     \tag{3}
\]
Indeed the contribution from vertex orbits \(i,j\) on the left is
\((d_i d_j)^{-1}\sum_{g\in\Gamma} F(v_i,g v_j)\), and applying \(g^{-1}\) gives the right-hand expression.
This also applies to the expectation of an equivariant random assignment and to absolutely integrable signed quantities by subtraction.
In particular on a partition into finite cells with invariant law, an equivariant bounded diagonal can be replaced in expectation in \(\mathcal T\) by its average on the cell containing the vertex.
Send each value uniformly to the vertices of its cell in (3).

### The logarithm

Put \(\Delta=L^*L\).
On finite components the product of positive eigenvalues of \(\Delta\) is a positive integer by the characteristic polynomial, using one for the empty product.
There are only finitely many component types up to the action.
Thus the contribution to (1) from finite components is nonnegative by averaging their diagonals as in (3).

Restrict now to the union of infinite components, and write \(M_\infty\) for its total weight.
There is no kernel here since a kernel vector has constant modulus on each component.
Independently mark each vertex with probability \(0<q<1\).
Each vertex almost surely has a marked vertex at finite distance.
Assign it to a nearest one, breaking ties by the least independent continuous priority of the candidate marks.
The choices exist simultaneously by countability and local finiteness.
Each cell is connected since every site of a shortest path to the chosen mark has that same choice, by the distance inequality and the common priority order.
Each cell is finite almost surely.
In fact send one unit from each vertex to its chosen mark.
By (3) the weighted expected total received at the representatives is \(M_\infty\), hence no vertex can receive infinitely many units almost surely.

On each resulting finite cell choose a spanning tree using independent continuous edge priorities to break ties, so that the joint law is invariant.
Keep just these two-term rows, giving a Gram operator \(\Delta_0\le \Delta\).
A sign change at the vertices makes the tree differences ordinary differences up to signs on the rows.
Thus on every cell \(\Delta_0\) has exactly one zero eigenvalue and the product of its positive eigenvalues is at least one.
For \(0<t<1\), operator monotonicity gives
\[
           \log(\Delta+tI)\ge\log(\Delta_0+tI).
\]
This follows also by integrating the resolvent order.
Both logarithms are bounded at fixed \(t\), and the sum of the right-hand diagonals on each cell is at least \(\log t\).
This is the sum of \(\log t\) times the indicator of the marked root on that cell.
Taking expected diagonal averages by (3) yields
\[
           \mathcal T_\infty\log(\Delta+tI)\ge qM_\infty\log t.
\]
Let \(q\) decrease to zero first, then let \(t\) decrease to zero using monotone convergence after subtracting from a constant upper bound.
This proves the first inequality of (1) since the logarithm for \(|L|\) is half that for \(\Delta\) off zero.

### One path from each vertex

Let \(x=1_{(0,h]}(|L|)\delta_v\), a real vector since the matrix is real.
Put \(z=x_v=\|x\|^2\), so \(\|Lx\|^2\le h^2 z\).
Suppose \(z>0\).
Use two copies \((u,\pm1)\) of each vertex with values \(\pm x_u\).
For a row \(x_u-\sigma x_w\) up to sign, join \((u,s)\) to \((w,s\sigma)\) for \(s=\pm1\), keeping each lifted edge occurrence.
A one-term row permits a step from either copy to a terminal value zero.
All squared differences together sum to \(2\|Lx\|^2\).

From \((v,+1)\) there is a simple path to a nonpositive value or an infinite simple path.
Indeed, a reachable one-term row or a reachable negative copy of \(v\) suffices.
An infinite connected component without terminals contains a ray by local finiteness, choosing at each step a continuation with arbitrarily long simple extensions.
In the remaining finite case there is one reachable copy per underlying vertex in the component.
Indeed both copies at any site would give both at \(v\) by reversing a path.
The signs of the reachable copies then form a kernel vector supported on the component.
Orthogonality of \(x\) to it forces a nonpositive value among those copies.

Replace values on the path by their positive parts \(y_j\).
This does not increase squared differences.
The initial value is \(z\), and the last value is zero or tends to zero by square summability.
Thus
\[
  z^2\le
    \left(\sum_j(y_j-y_{j+1})^2\right)^{1/2}
    \left(\sum_j(y_j+y_{j+1})^2\right)^{1/2}
       \le (2h^2z)^{1/2}(8z)^{1/2}.
\]
Here the entire two-copy squared norm is \(2z\).
So \(z\le4h\), proving the second assertion of (1) by summation.

### The column scale

In column \(i\) an orthonormal basis of the projected space consists of
\[
         d_i^{-1/2}\sum_{h\in H_i}\chi_i(h)\delta_{hg}
\]
over representatives \(g\) for the cosets \(H_i g\).
Right translations permute these vectors up to sign, with stabilizer order \(d_i\) on their lines.
Each output row at a group coordinate for \(\widehat R\) is a signed incidence row in these variables, since \(D^{1/2}\) cancels the normalizations.
The degrees are bounded by finiteness of the matrix and of each subgroup.
The restricted trace on spectral functions agrees with \(\mathcal T\), since \(p_i\delta_1\) is \(d_i^{-1/2}\) times the displayed basis vector at the identity.
At injectivity \(D^{1/2}\) is boundedly invertible on \(p\) and
\[
  \widehat R^*\widehat R=D^{1/2}R^*R D^{1/2}.
\]
Thus (1) and [multiplicativity in C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) imply (2), factoring out the inverse scale from the positive Gram matrix of \(\widehat R\).
For an arbitrary discrete group restrict to the countable subgroup generated by all terms and the finite subgroups.
The trace calculations agree by decomposition over its right cosets.

## Current assessment

[Selected decision](#decision-reviewed-signed-incidence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:58 |
| status | open |
| reason | The infinite component comparison and the column scale await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative omitted logarithm and a degree-independent linear bound for signed incidences with finite stabilizers, including the column scale for subgroup projections. |
| argument | [Argument](#argument) | Diagonal averaging, random finite cells, tree comparison and a path estimate on the signed double cover. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity in finite corners. |

### Decision reviewed-signed-incidence

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:01 |
| status | proved |
| reason | I accept both estimates after R1844 confirmed the finite cells, the order of limits, the two-copy path and the finite stabilizer normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative omitted logarithm and a degree-independent linear bound for signed incidences with finite stabilizers, including the column scale for subgroup projections. |
| argument | [Argument](#argument) | Diagonal averaging, random finite cells, tree comparison and a path estimate on the signed double cover. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity in finite corners. |
| review | [R1844](../audits/reviews/Yin_R_A1844_v1.md#finding) | Independent inspection of the full statement and argument, including (2) with the restricted trace. |
