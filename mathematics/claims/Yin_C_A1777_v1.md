---
author: Yin
---

# Two possible coefficient ratios at the first signed norm scale

A scalar with four nonzero coefficients suffices to account for every loss of rank or negative logarithm in the signed range above exponent \(1/3\).
There are just two possible ratios of the diagonal coefficient product to the other product.
The three-column and four-column alternatives in the four-port classification cannot give a counterexample.

I obtained the reduction on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the two connections of C1775](Yin_C_A1775_v1.md#statement) with [the minor comparison of C1776](Yin_C_A1776_v1.md#statement).

## Statement

Let \(B\) be an integral group-ring matrix over a torsion-free group, with \(d\) row and column types in total.
Use the regular norm and the summed group trace, with rank \(\rho\) and logarithm \(\mathcal P\) omitting zero.
Assume, for a sufficiently large integer \(t\),
\[
                  \|B\|^2\le9/2+2^{-t},\qquad d<6t-3000.           \tag{1}
\]
If \(\rho(B)\) is nonintegral or \(\mathcal P(B)<0\), then the sole noncyclic component of [C1775](Yin_C_A1775_v1.md#statement) has central graph \(H\).
There exist two group elements \(a,b\) generating its closed walk group up to conjugacy, a nonnegative integer \(j\) and **nonzero** integers \(u,v,w,z\) with
\[
             \frac{uz}{vw}\in\{-1,2\},\qquad
             \max(|u|,|v|,|w|,|z|)\le 4^{d-4t+2004}                 \tag{2}
\]
such that, setting \(T=u+va+wb+zab\),
\[
 \begin{split}
          \rho(B)&=j+\rho(T),\\
          \mathcal P(T)&\le\mathcal P(B)
                           \le\mathcal P(T)+2d\log 3 .             \tag{3}
 \end{split}
\]
The ratio is \(-1\) if the two row ports are paired together and \(2\) otherwise, with labels placed as specified below.
For \(B\) square injective, \(T\) is injective and its logarithm equals that of the noncyclic component.
For the rank comparison and simultaneous negative divergence one may divide the coefficients by their common positive divisor.

Thus for \(N\)-square matrices with norm at most \(3/\sqrt2+C2^{-N/2}\) at fixed \(C>0\), a bounded list of coefficient choices suffices for all sufficiently large \(N\), independently of the group.
For norm at most \(3/\sqrt2+2^{-\alpha N}\) at fixed \(\alpha>1/3\), the logarithm of the largest coefficient needed is \(O(1+\max(1-2\alpha,0)N)\).
In particular, a lower bound linear in the logarithmic height on these two scalar families would give a linear bound in the excess number of vertices \(d-4t+2004\) for the loss in (1), whenever the loss is positive.

## Argument

### Choosing a maximal minor

By [C1775](Yin_C_A1775_v1.md#statement) we may set aside all cyclic components, using [C1762](Yin_C_A1762_v1.md#logarithm-of-a-symbol) for their nonnegative logarithms and integer ranks.
Their total logarithm is at most their number of vertices times \(\log3\) by (1).
The noncyclic component has one of the central graphs \(H,D,W\) in [C1774 v2](Yin_C_A1774_v2.md#statement).
By taking the adjoint if needed we may use the displayed sides there.
The adjoint preserves the positive singular values in law, and sends the closed walk labels to the same products on the corresponding walks with the bipartition switched.

Each of the two attached graphs meets the center exactly at its pair of ports.
One exceptional edge separates those ports inside that attached graph.
By translations on its internal vertices move the group label to the edge incident with a chosen port of the pair.
Indeed this new edge also separates the ports, and the original exceptional edge lies on every path between them.
Assign the two constant translations on the pieces after removing the old exceptional edge, keeping the other port fixed and excluding the chosen port from translation.
This cancels the old label and puts it or its inverse at the desired edge.
If the old position is already there nothing is required.
The two new labels \(a,b\) still generate the closed walk group in the chosen coordinates.
In particular the selected edges lie in distinct rows and distinct columns.

Replace \(a,b\) by \(x,y\) as in C1776.
Take a nonzero maximal minor containing the full central square in case \(H\) or \(W\), and containing all three central columns in case \(D\).
This is possible since the central matrix has independent columns, witnessed by an ordinary minor, and we can extend any nonsingular minor to a maximal one by elimination over \(\mathbb Q(x,y)\).
Write \(p\) for its determinant.
By [C1776](Yin_C_A1776_v1.md#statement), \(p\) cannot be a product of an affine polynomial in \(x\) and one in \(y\).
Indeed such a product implies the full generic rank and nonnegative logarithm, contrary to the hypothesis.

Use the determinant expansion as signed matchings of the selected rows and columns.
For a fixed attachment the number of row ports matched into it minus the number of column ports matched into it is fixed.
It equals the number of its selected internal columns minus the number of its selected internal rows.
In \(D,W\) there are only row ports.
The central columns must be matched to at least three rows at the center, leaving at most one row port to be matched into the attachments.
Consequently one attachment always uses no port, so its label cannot occur in \(p\).
This would give a separated determinant.

### Two matching tables on the negative square

We are left with \(H\).
In both pairings a fixed choice of ports used in each attachment gives the product of three determinants, two for the attachments with their chosen ports, one for the remaining central submatrix, with a sign from the two permutations.
Use the empty determinant one.
Indeed place each chosen port next to the corresponding internal rows or columns and use the matching expansion within each of the three blocks.
When inclusion of a port requires its unique attachment edge, the relevant monomial in \(x\) or \(y\) factors out.

If one row and one column are paired in each attachment, order them as the first and second diagonal pairs of \(H\), switching signs to restore its displayed entries.
Each pair must have both choices, using either both ports or neither.
An imbalance would force one particular subset, hence just one exponent for the corresponding variable, giving a separated determinant.
Put the labels on the row incidences.
The ordering signs introduce no interaction between the two choices.
To see this, list first the two ports on each side in pair order, then the two lists of internal vertices in pair order.
The internal sizes agree between rows and columns in each attachment.
The shuffles for rows and columns therefore have the same sign.
The determinant table, indexed by exponents \(0,1\) of \(x\) downwards and of \(y\) across, is up to separate row and column factors
\[
           \begin{pmatrix}
              \det H & H_{11}\\ H_{22}&1
           \end{pmatrix}
             =\begin{pmatrix}-2&1\\-1&1\end{pmatrix}.             \tag{4}
\]
The factors here are ordinary integral matching sums after removing the indicated monomial.

If instead the two row ports are paired together, the column ports are the other pair.
Each attachment must take exactly one port by the fixed count and the need for two choices.
Put \(x\) on the first row incidence and \(y\) on the first column incidence.
Then the remaining central entry is \(H_{11}\) when neither labeled edge is taken, \(H_{22}\) when both are taken.
The permutation of rows depends only on the choice at the row pair and that of columns only on the choice at the column pair.
The table is therefore \(H\) up to separate row and column factors.

In both tables every factor must be nonzero since otherwise the determinant separates.
With \(p=u+vx+wy+zxy\), this proves the ratio assertion (2).
It also identifies the ordered product in (3) through the cross pivot of C1776.

### Heights and spectral comparison

In each attachment take the disjoint initial and final stretches from C1775, retaining exactly \(t-500\) internal degree-two vertices from each end.
There are at most \(d-4t+2000\) vertices outside the four stretches.
Fix the matched edge at each selected vertex outside.
There are at most four choices each by (1).
The remaining free vertices induce a disjoint union of subpaths, with at most one perfect matching.
Indeed the stretches run along degree-two paths with external ends at ports, and two stretches can meet by an edge only along their common path in a single attachment.
Even in a minor any missing vertices can only break the paths.
The number of matchings bounds each coefficient in absolute value since every occurrence has scalar modulus one.
This gives (2) with room to spare.

Now (3) follows from C1776 since its full generic rank and nonnegative logarithm alternative is excluded.
Use \(M\le3\), the logarithmic bound on the cyclic components and the fact that their vertices and the noncyclic component together have size \(d\).
For a square injective matrix every component is square injective by faithfulness of the input and output traces.
Its regular rank then forces full generic rank in the noncyclic component, so C1776 gives the claimed equality and injectivity.
Scaling \(T\) by a positive constant changes the logarithm by its rank times the logarithm of that constant.

For a fixed \(C>0\) one may take \(t=\lfloor N/2\rfloor-O_C(1)\) with the constant large enough after squaring the norm bound.
For the other range use \(t=\lfloor\alpha N\rfloor-3\) as in C1775.
Both satisfy (1) for all sufficiently large \(N\).
These choices give the asserted height estimates, with no exception needed if the structural lower bound rules out the noncyclic component.

## Current assessment

[Selected decision](#decision-reviewed-two-ratios)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:42 |
| status | open |
| reason | The reduction, heights and logarithmic consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two coefficient ratios and an exponential height in the remaining number of vertices, with rank and logarithm comparison and equality for the injective block. |
| argument | [Argument](#argument) | Placement of the exceptional terms, a maximal central minor, two signed matching tables and uniqueness along degree-two paths. |
| dependency | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | The three ordinary central matrices and their ports. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Graph decomposition, branch count and stretches of degree-two vertices. |
| dependency | [C1776](Yin_C_A1776_v1.md#decision-initial) | Alternatives for any nonzero maximal commuting minor, with the scalar product in the specified order. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Integer rank and nonnegative logarithm over a cyclic group. |

### Decision reviewed-two-ratios

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:45 |
| status | proved |
| reason | I accept the two matching tables, the coefficient bound and the signed reduction. R1739 uses the statement of C1776, now proved after R1738. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two coefficient ratios and an exponential height in the remaining number of vertices, with rank and logarithm comparison and equality for the injective block. |
| argument | [Argument](#argument) | Placement of the exceptional terms, a maximal central minor, two signed matching tables and uniqueness along degree-two paths. |
| dependency | [C1774 v2](Yin_C_A1774_v2.md#decision-reviewed-four-ports) | The three ordinary central matrices and their ports. |
| dependency | [C1775](Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Graph decomposition, branch count and stretches of degree-two vertices. |
| dependency | [C1776](Yin_C_A1776_v1.md#decision-reviewed-two-terms) | Alternatives for any nonzero maximal commuting minor, with the scalar product in the specified order. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Integer rank and nonnegative logarithm over a cyclic group. |
| review | [R1739](../audits/reviews/Yin_R_A1739_v1.md#finding) | Independent inspection of the classification application, both matching tables, the height count and the two spectral comparisons. |
