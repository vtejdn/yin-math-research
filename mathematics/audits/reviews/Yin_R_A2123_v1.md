---
author: Yin
---

# Path products with a fixed number of excess outputs

## Finding

At 2026-12-27T22:42 UTC I independently reviewed for Yin the entire statement and argument of [C2154 v1, initial decision](../../claims/Yin_C_A2154_v1.md#decision-initial) dated 2026-12-27T22:40 UTC.
I had no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant contracts and the cited inputs in isolation from development discussions and earlier verdicts.
I then checked the selected decisions and review coverage of the direct dependencies.
I find the claim proved, including the two separate contributions to the sharp correction \(\nu(B)\log 2\).

### Completion and dimension

On each listed path the signs and group labels can be prescribed along the tree by choosing the next row or column multiplier from its predecessor.
The multiplier on an original input changes the kernel by an invertible rational map and is unitary in the signed case.
After adjoining \(y\), successive partial sums recover the inputs and the total sum recovers \(y\).
Moving the two-output columns to the first factor assigns each old output to at most one new coordinate, so even coincident terms leave at most two occurrences per row of \(D\).
An isolated output disappears and an isolated input receives its own pivot.
The endpoint row on each remaining path with an extra input gives a square triangular block without raising a column degree above two.
Thus the order is \(w=n+h\), and for signed labels the row and column degree bounds give \(\|L\|,\|V\|\le2\) by squaring each row estimate and summing.
The columns chosen for \(V\) are distinct original output positions of the listed paths.

By propagation in C2153, a surviving root carries a finite subgroup, hence the trivial subgroup here.
Each of the \(\sum_j s_j=q+2h\le3q\) positions therefore contributes at most one monomial to \(FW\).
Keeping used columns before collection accommodates cancellations.
With \(A=L^{-1}W\), the map \(S^{-1}W^*L\) is a left inverse, and \(A\) carries \(M\) onto \(\ker T\oplus0\) by (5).
This gives
\[
  \nu(T)=l-a+\nu(Z),\qquad
  \operatorname{rk}T=w-l+\operatorname{rk}Z-h .
\]
Each map is bounded below on the indicated domain, so the filled Gram in the projection formula is invertible there and on its complementary identity block.
The rational matrix inverse follows by scalar Gram elimination in C1985.
Applying the formula in both directions and removing the identity on the unused coordinates proves the projection equivalence in the ambient \(D_G\).
Nonzero complex multiples still give positive scalar column Grams and invertible rational changes for these assertions.
Right cosets preserve the regular trace calculations.
Adjunction exchanges the two widths and kernels, preserves the positive singular law and permits transfer between rational kernel projections by the relative inverse.

### Logarithms

Applying C2149 (4) to \(R^*X^*\) gives complementary multiplier \((R^*)^{-*}=R^{-1}\) on \(\ker X\), with the plus sign in (7).
For (8) the domain off the common kernel is exactly
\[
     (\ker D)^\perp\oplus J((\ker(B'J))^\perp).
\]
Projecting the two outputs separately decreases the Gram and keeps both diagonal maps injective with dense range on their supports.
Their polar identifications make the projected operator triangular with positive injective diagonal blocks.
Adding \(\epsilon I\) to each diagonal permits bounded shear elimination.
The diagonal logarithms decrease to the two terms in (8).
At the triangular limit injectivity follows from the first row and then the second.
Its ordinary log determinant dominates the upper limit of the regularized triangular log determinants, since it is the infimum of the continuous functions \(\mathrm t\log(|X|+\delta I)\) for \(\delta>0\).
This proves (8) even without closed range.

The term \(-\tfrac12\mathrm t\log S\) from right multiplication of \(Z_0\) cancels against the bound of C2153 (3), since each retained subgroup order is one.
For a map \(C=U|C|\) bounded below on its domain, the Gram of \(EC\) there is \(|C|U^*E^*EU|C|\).
Filling by the identity off the domain and transferring the middle logarithm by \(U\) proves addition of volumes when \(E\) is bounded below on the image.
Since \(W=JS^{1/2}\) with \(J\) isometric, this gives \(v_M(S^{1/2})+v_{WM}(L^{-1})=v_M(A)\).
In (10) the upper left block on \(\overline{\operatorname{ran}T}\) is the identity.
Eliminating it subtracts \(V^*(I-P)V\) from \(r^2I+V^*V\).
As \(\overline{\operatorname{ran}D}=\overline{\operatorname{ran}T}\oplus\overline{\operatorname{ran}PV}\), the rank of \(PV\) is \(h-\operatorname{rk}Z\).
The other \(\operatorname{rk}Z\) dimensions thus contribute exactly \((\operatorname{rk}Z)\log r\), cancellable for each positive \(r\).
When \(\mathcal P(Z)=-\infty\), (11) is automatic.
Otherwise (9) and (10) force finiteness before passage to the limit.

First-row pivots give nonnegative volume on unused coordinates.
For used \(x\) and unused \(z\), disjointness and \(S\ge I\) give \(\|A(x-z)\|\ge\|W(x-z)\|/2\ge\|x\|/2\).
Taking the infimum over \(z\) bounds the remaining Gram Schur complement below by \(I/4\) on \(\ker Z\).
This yields (1) with \(b=2\), including empty blocks.

### Positive spectral counts

The low positive subspace for \(FJ\) maps by \(J\) orthogonally to \(\ker H=J\ker(FJ)\), giving \(b_{FJ}(t)\le b_H(t)\).
On either side a rank-preserving multiplier of norm at most \(c\) cannot increase the high count when the threshold is multiplied by \(c\).
Use \(S^{-1/2}\), \(L\) and the inverse shear with bounds \(1,2,3\) in succession.
The identity block adds no count at \(6t<1\).

On the inverse image of the high subspace for \(Z_0\), removing coordinates \(m_i>1/u\) loses at most \(wu\) and gives the strict threshold \(u^{3/2}\) for \(FJ\).
On the high subspace for \(D\) the extra cut on \(F\) costs at most \(u\,\mathrm t(F^*F)\le wu\).
The two summands in \(x=x_1+Jx_2\) are orthogonal, and
\[
 \|x\|\le (u^{-1}+u^{-3/2}+u^{-3})\|Hx\|
      \le 3u^{-3}\|Hx\| .
\]
This leaves a strict lower threshold \(u^3/4\).
C1881 (1) costs at most \(4wu\) each for \(D\) and for the final intersection with the high subspace of \(L\).
The total loss beyond \(b_Z(u)\) is at most \(10wu\), and the forward shear gives \(u^4/12\) for \(T\).
Restricting \(DL\) to the old inputs loses at most \(h\) high dimensions, so (6) leaves \(b_T(t)\le b_{DL}(t)+\operatorname{rk}Z\).
C2153 gives the remaining square-root bound.
Integrating the first two comparisons near zero uses \(dt/t=4\,du/u\) for \(t=u^4/12\), with an integrable error and finite contribution away from zero.

### The first positive count

At \(q=0\) the path conclusion of C2153 applies.
At \(q=1\), multiplying the adjoint of (5) by \(L^{-*}\) gives (12) on \(\ker T^*\).
The three designated columns of \(D\) retain their original incidences.
Pairwise overlap would require three distinct shared rows by the degree bound and hence a cycle.
Two disjoint supports therefore give \(2\|V^*z\|^2\le2\|z\|^2\) by the two column bounds restricted to those supports.
This proves \(b=1\).
When \(a=0\) or \(a=1\), the projection on \(M\) is diagonal in the root coordinates.
The elimination of the last pivot in C2153 (4) applies to any such subprojections, since removing the whole last row decreases the Gram at least as much as projecting away from the last pivot image.
This covers the empty case and, with C2153 on the scalar, up to two terms in one column.

For \(a\ge2\) a singleton \(d\) forces \(ZZ^*\ge I\), giving full row rank and a rational kernel projection.
Putting \(y\) at that occurrence leaves the row sum unchanged.
Elimination from the endpoints gives unitary pivots and places this occurrence last within the first block.
The possible third term in its row is harmless through (11), where \(\nu(Z^*)=0\).
For \(K=\binom{-d^{-1}R}{I}\), the identity \(K^*K=I+R^*R\) gives volume \(\mathcal P(Z)\) by the common positive law of \(R^*R\) and \(RR^*\).
Each variable in the eliminated combination already has an individual occurrence earlier in the first block.
Other variables never enter the combination.
Selecting the first individual rows after applying \(L^{-1}\) thus gives a triangular matrix with unitary diagonal, proving \(\mathcal P(Z)+v_M(A)\ge0\).

For three occurrences in one column the consistent propagation makes all discarded equations consequences of the tree equations.
The reduced product has the same kernel and smaller Gram, so its lower bound suffices.
After the unitary tree changes, summation on the single-site side of each cut in the joining subtree leaves just the boundary edge value of \(z\) up to sign.
The right side has norm \(\|V^*z\|\) because precisely one prescribed site remains.
Two distinct edges suffice for \(\|PV\|\le1/\sqrt2\).
For \(x\in\ker B\) the first two inverse differences are \(a_1x,-a_3x\) and the third coordinate vanishes.
The unused images vanish on that whole block, so the Schur complement on \(\ker B\) is at least \(2I\).
Its contribution and the term from \(b=1/\sqrt2\) in (11) each give \(\tfrac12\nu(B)\log 2\), using equality of the two nullities for a square operator.

### Attainment and uniformity

In the displayed example the column swap gives pivot \(-a_2^{-1}\) and Schur complement \(a_1^{-1}+a_3^{-1}a_2a_1^{-1}+a_3^{-1}=a_3^{-1}Ba_1^{-1}\) in this order.
The inverse right shear adds \((I+a_2a_1^{-1})x=-a_3a_1^{-1}x\) on the right kernel.
The inverse adjoint left shear adds \((I+a_2^{-1}a_3)x=-a_1^{-1}a_3x\) on the adjoint kernel.
Each restricted Gram is \(2I\) and right multiplication preserves the range, giving equality in (3) and reversible rational changes.
The zero product realizes zero, and an odd signed sum has odd augmentation and hence positive rank.
For this scalar, integral rank is therefore equivalent to injectivity.
These checks give (4) and both equivalences within each nonempty family.

Padding \(Z\) adds no positive singular values, with size and absolute coefficient sum at most \(3q\) and total nullity before padding at most \(a+h\le4q\).
Conversely a \(k\)-square matrix of absolute coefficient sum \(r\) uses at most \(2r+k\) signed gates.
The active \(VU\) of C2150 has \(q\) bounded by the number of rows of \(U\), bounded in terms of \(k+r\) alone.
Its logarithm differs by a bounded amount at that budget when finite and diverges exactly with the original.
Taking the worst bound over the finitely many possible counts therefore works on the same group family.
This transfers lower bounds in either direction and separately transfers individual finiteness.
It supplies no unconditional bound for general \(q\) and settles none of the full [A0006](../../tasks/Yin_T_A0006_v2.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0003](../../tasks/Yin_T_A0003_v3.md#contract) contracts.

### Source coverage

I checked the six selected decisions below against their arguments and the applicable independent findings [R2122](Yin_R_A2122_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding), [R2118](Yin_R_A2118_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding), [R1844](Yin_R_A1844_v1.md#finding) and [R2119](Yin_R_A2119_v1.md#finding), respectively.
For ordinary determinant products I checked the [HS07 record](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the [FK52 finite tracial adaptation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
The bounded factors lie in the logarithmic ring, and normalization on a nonzero finite corner is undone by multiplying the logarithm by its trace.
I used those source inspections without a new audit of the original papers.
I found no missing source input in this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2154_v1.md#statement) | All assertions (1)–(4), the adjoint orientation, complex rank and projection transfer, individual finiteness and the uniform budgets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2154_v1.md#argument) | Whole proof through (5)–(12), including the triangular limit, all spectral cuts, every case at \(q=1\), both shear corrections and the two directions of the budget comparison. |
| [Finding](#finding) | [C2153 v1](../../claims/Yin_C_A2153_v1.md#decision-reviewed-triangular-sign) | Root columns, completion, (3) for the normalization cost, (4) for arbitrary diagonal restrictions, the positive tail and count zero. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion for the split maps in both directions and the relative inverse for adjunction. |
| [Finding](#finding) | [C2149 v1](../../claims/Yin_C_A2149_v1.md#decision-reviewed-three-edge-paths) | Formula (4) on the closed image and complementary kernel, including adjunction and the shears. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant products in finite corners, filled Grams and zero logarithms of bounded shears. |
| [Finding](#finding) | [C1881 v1](../../claims/Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) | Estimate (1) with trivial stabilizers and width \(w\) for signed \(D,L\) in the spectral argument. |
| [Finding](#finding) | [C2150 v1](../../claims/Yin_C_A2150_v1.md#decision-reviewed-nilpotent-squares) | Active path product, signed circuit size, fixed-budget logarithmic comparison and preservation of divergence over the original group. |
| [Finding](#finding) | [C1771 v1](../../claims/Yin_C_A1771_v1.md#statement) | Comparison only with the trinomials under a norm restriction in (1)–(4). No step uses that restriction or those bounds. |
