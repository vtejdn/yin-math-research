---
author: Yin
---

# Comparing returns at the original scales while retaining the whole scalar law

I obtained this comparison for Yin on 29 December 2026 UTC on [S4](../strategies/Yin_S_E0004.md#route) for [E0002](../tasks/Yin_T_E0002_v1.md#completion-criteria).
We keep every scale and every occurrence of a field in a graph.
One sequence of integral rows over the integers gives the comparison for all finite tests at a given model.
The row coefficients and supports in this approximating sequence may grow.

## Statement

### Definition of the tests at fixed filters

Use an integral group row \(L=[T\ E]\) with \(T\) square injective and \(0<\lambda I\le P=LL^*\le K I\).
Let \(\sigma\) be the regular probability law of \(D=1-E^*P^{-1}E\).
Use \(z=P^{-1}E\).
For a continuous nonincreasing \(f:[0,1]\rightarrow[0,1]\), a slot specifies a field \(X\) and a scalar function \(F\) as follows.

| Field \(X\) | Function \(F(t)\) |
| --- | --- |
| \(f(D)\) | \(f(t)\) |
| \(z f(D)\) | \((1-t)f(t)\) |

With \(a=\int F\,d\sigma,\ b=\int F^2\,d\sigma,\ m=a^2/b\), require
\[
           0<a<1/128,\qquad b>7a/16,\qquad
           a>\tfrac12\int f\,d\sigma.                             \tag{1}
\]
Every such field is nonzero since \(E^*z=1-D\).
Here \(m\) for the second type is calculated from \(E^*X\), so it depends only on the scalar law.
Use the actual field for the [probability \(p_X\) of E2](Yin_C_E0002_v1.md#definition-of-the-normalized-coefficient-products).

Fix an integer \(Q\ge2\) and a real \(B>1\).
In the [graph sums of E1 v2](Yin_C_E0001_v2.md#definition-of-the-graph-sums-and-their-integer-comparison) use nonnegative finitely supported vertex weights and on each edge take
\[
 K(x,y)=\prod_{i=1}^{k}p_{X_i}\big(u_i (x^{-1}y)^{\pm1}v_i\big)^{1/2},
                         \qquad k\ge2 .                            \tag{2}
\]
Here \(u_i,v_i\) and each sign are arbitrary.
Require that the two largest slot values of \(m\) on this edge have ratio less than \(B\).
Use graphs without bridges, with at most \(Q\) slots in total per connected component.
There is no ratio constraint **between** edges.
One may also use a connected graph with just one vertex pinned at the identity and the rest summed freely.
In that case allow bridges carrying a single probability, meaning two identical slots with identical site operations, and impose the slot bound on each component after deleting the bridges.

In particular, take \(f_s(t)=(1+e^s t)^{-1}\), \(\psi(s)=\int f_s\,d\sigma\).
Both types of slot are allowed at every scale with
\[
   \psi(s)<1/128,\qquad e^s\psi(s)>32,\qquad
                         -\psi'(s)\le\psi(s)/2.                    \tag{3}
\]
This covers mixed walk returns and boxes such as
\(\sum_g p_{z f_s(D)}(g)p_{z f_t(D)}(g)\)
at arbitrarily separated such scales, using two parallel edges for the box when \(Q\ge4\).
The integral of \(\psi\) over the omitted scales in \([0,\infty)\) is finite for each row.

### Simultaneous comparison

For each \(Q,B\) and any desired tolerance in [E3](Yin_C_E0003_v1.md#decision-reviewed-wreath-limit), one can make the choices there so that **every** resulting row has the following property.

There is a sequence of scalar integral rows
\[
             L_j=[A_j\ \ h_j]\quad\text{over }\mathbb Z,\qquad
             A_j\in\mathbb Z[\mathbb Z],\quad h_j\in\mathbb N_{>0},
\]
with \(A_j\) boundedly invertible, such that the laws \(\sigma_j\) converge weakly to \(\sigma\).
For every test above, with the **same** filters and slot types, rearrange the vertex weights as in E1 on the integers, remove the translations and use positive signs in (2).
For the corresponding sums one has
\[
                             Z\le\lim_{j\rightarrow\infty} Z_j.     \tag{4}
\]
The right limit exists.
Each fixed finite list of tests satisfies the strict admissibility conditions (1) and the ratio conditions for all sufficiently large \(j\).
There is no uniform cutoff in \(j\) asserted for all filters.
The comparison retains the chosen scales in (3) by keeping \(f_s\) fixed, with admissibility tested by (1).

Consequently every closed condition on the joint data of the weak law and finitely many such sums, downward closed in the sums, that holds for all torsion-free integral rows at these filters and slot types holds at every one of the resulting rows.
Here the graphs and the lists of vertex weights up to rearrangement are fixed, and the condition is uniform over translations and reversals.
Relative closedness within the strict admissibility region suffices.

## Argument

### Admissible scales

For any row in the statement, \(D\) is the last diagonal entry of the kernel projection and is injective.
Indeed, a vector in its kernel placed in the last coordinate belongs to the range of \(L^*\), since the row is onto.
Then \(T^*\) kills its preimage, which vanishes because the square \(T\) has zero nullity and its two support projections have equal trace.
Thus \(\psi(s)\) decreases to zero.
The integral on \(\psi\ge1/128\) is finite, the one on \(e^s\psi\le32\) is at most 32, and on \(-\psi'>\psi/2\) it is at most \(2\psi(0)\).

In (3), put \(c=e^s\).
Differentiation gives \(\int f_s^2\,d\sigma=\psi+\psi'\ge\psi/2\).
Also
\[
  \int(1-t)f_s\,d\sigma\ge\psi-1/c>\psi/2,\qquad
  \int(1-t)^2 f_s^2\,d\sigma\ge\psi/2-2\psi/c>7\psi/16 ,
\]
using \(t f_s\le1/c\) and \(c>32\).
This gives (1).

### A lower bound on the integer side

On the circle \(-1/2\le x\le1/2\) with probability length measure put \(\mathcal D(x)\) equal to the quantile of \(\sigma\) at \(2|x|\).
Use the least \(t\in[0,1]\) with \(\sigma([0,t])\ge2|x|\).
Then \(\mathcal D\) has law \(\sigma\) by this sublevel description.
Each \(F(\mathcal D)\) is even and decreasing in \(|x|\).
Let \(p^\circ\) be the squared absolute values of its Fourier coefficients divided by \(b\).
They sum to one, and
\[
  p^\circ(0)=m,\qquad
  p^\circ(n)\ge (8\pi)^{-2}m\quad
                      \text{for }|n|\le 1/(32m).                   \tag{5}
\]
In fact \(a\le m<1/32\) by \(F\le1\) and (1).
Expand \(F(\mathcal D)\) as the integral of indicators of its upper level sets.
Each is a centered interval up to endpoints, with Fourier coefficient at \(n\) equal to its length \(w\) times \(\sin(\pi n w)/(\pi n w)\), with value one for the ratio at zero.
This ratio is always at least \(-1/\pi\).
For levels above \(1/16\) the length is at most \(16a\), so the ratio is at least \(2/\pi\) in the stated frequency range.
Those levels contribute at least \(3a/8\) of the total integrated length because \(F^2\le F/16+(F-1/16)_+\).
Hence the coefficient is at least
\((2\cdot3/8-5/8)a/\pi=a/(8\pi)\), proving (5).

### Upper bounds for the original fields

Fix a small \(0<\delta<1\) to be chosen using only \(Q,B\).
In E3 use the construction of E2 with tolerance at most \(\delta\) and at most the desired tolerance.
For the scalar field the probability has mass \(m\) at the identity and other atoms at most \(\delta m\), by positivity and E2 (3).
For the column we may require **every** atom to be at most \(\delta m\).
To see this, work first with the constant-column input \([T_0\ E_0]\) just before E2, denoting its row Gram by \(P_0\), its last kernel projection entry by \(D_0\), and its common bounds by \(\lambda_0,K_0\).
These choices precede the choice of the free letters in E2.
For \(Z=P_0^{-1}E_0 f(D_0)\),
\[
 \tau|Z|\le\lambda_0^{-1/2}\int f\,d\sigma,\qquad
 \|Z\|_2^2\ge K_0^{-1}\|E_0^*Z\|_2^2=b/K_0 .
\]
Indeed \(P_0^{-1/2}E_0\) is a contraction, and left multiplication increases the trace norm by at most the operator norm of the multiplier.
Thus \(\alpha_Z\le 4K_0 m/\lambda_0\).
In [E2, the two columns](Yin_C_E0002_v1.md#the-two-columns), each of the \(l\) initial letters and each old group element \(g\) accounts for total probability \(p_Z(g)/l\) on disjoint sites.
Taking \(l\ge4K_0/(\lambda_0\delta)\) in addition to the earlier requirements proves the assertion.
Increasing \(l\) within the permitted powers of four does not affect the choices before that step or the scalar law.

### Counting with the actual widths

Use (5) with the unshifted factors on the integers.
We adapt the [two counts of E1 v2](Yin_C_E0001_v2.md#counting-terms-with-a-remainder-outside-the-tree), since the comparison probabilities need not decrease with the frequency.
On each edge divide both kernels by \(M=\prod_i\sqrt{m_i}\) and put \(l_e=1/\max_i m_i\).
The resulting entries are at most one.
On the original side the kernel is the sum of a permutation of weight at most one and a nonnegative remainder with
\[
        \text{entries at most }\sqrt\delta,\qquad
        \text{row and column sums at most }\sqrt B\,l_e .           \tag{6}
\]
Indeed at most one difference \(x^{-1}y\) can be a common distinguished site of all factors, namely when all slots are scalar and their translated identity sites agree.
Use zero permutation weight if this fails.
Off that possible site at least one normalized factor is at most \(\sqrt\delta\).
For the sums use Cauchy–Schwarz on the two slots with largest \(m_i\), bounding the other normalized factors by one.
On the integer side the entry at difference zero is one and for \(|n|\le l_e/32\) it is at least \(\kappa=(8\pi)^{-Q}\), including both neighbors of zero.

Work on a connected component without bridges and reduce the vertex weights to indicators of nonempty sets by nested level sets.
Use \(n_v,n_*,h,W\) as in the count in E1, now with lengths \(l_e\).
Thus \(h\) is the number of vertices, \(n_*\) the smallest window size and \(W\) the minimum tree product after adjoining one vertex joined to each \(v\) with length its window size \(n_v\).
For \(h=1\) or all windows singletons the entry bounds give the comparison directly.
Otherwise the all-permutation term is at most \(n_*\).
Contracting the chosen permutations in every other term leaves a cycle.
In the image of a minimizing tree discard cycles to get a tree of product at most \(W\).
One omitted remainder costs \(\sqrt\delta\), and summing from the leaves costs at most \(B^{(Q+1)/2}W\) by (6).
Thus the original sum after division is at most
\[
                   n_*+2^Q\sqrt\delta\,B^{(Q+1)/2} W.              \tag{7}
\]

On the integer side choose increments on each edge of length \(l'\) of a minimizing tree of absolute value at most \(l'/(32h)\).
As in E1, a single exchange bounds the lengths on any tree path by the length of the edge joining its endpoints when such an edge is present.
The windows hold and every original edge has difference at most \(l_e/32\).
Each tree edge has at least \(l'/(32h)\) choices, so the normalized integer sum is at least
\[
                     \gamma W,\qquad
       \gamma=\kappa^Q[32(Q+1)]^{-(Q+1)} .
\]
The constant assignments already contribute \(n_*\).
When \(\gamma W\ge2n_*\) this leaves at least \(\gamma W/2\) in nonconstant assignments.
Otherwise shifting just one label by one within the windows gives at least \(\kappa^Q n_*/2\) from nonconstant assignments, using a vertex with at least two labels when \(n_*=1\).
In either case this pays for the second term of (7) if
\[
               2^Q\sqrt\delta\,B^{(Q+1)/2}\le\kappa^Q\gamma/4 .
\]
Choose \(\delta\) accordingly and restore the edge factors.

For the version pinned at one vertex, first work within a component without bridges and exhaust the other windows.
The sums are finite by a spanning tree bound since each original unscaled edge has row and column sums at most one, and likewise on the integers.
The value is independent of the pinned label by simultaneous left translation.
Thus attaching such a component by a bridge multiplies the earlier sum by the component's pinned value, because the bridge has mass one in either direction.
This proves comparison through all the bridges.

### Realization as a limit of integral rows

Choose strictly positive even trigonometric polynomials \(r_j\) with rational Fourier coefficients such that
\[
                        \frac{r_j^2}{1+r_j^2}
                              \longrightarrow\mathcal D
                              \quad\text{in measure}.
\]
For details, clip \(\mathcal D\) to \([1/j,1-1/j]\) for \(j\ge3\), take the square root of the odds \(t/(1-t)\), and regard the result as a bounded monotone function of \(\cos(2\pi x)\).
For each fixed clipping it can be approximated in measure by continuous functions between the same bounds, using linear interpolation on finer meshes.
There are at most countably many discontinuities and each cosine level has measure zero.
For a continuous function on the affinely rescaled interval \([0,1]\), average its values at \(k/n\) with weights \(\binom nk y^k(1-y)^{n-k}\).
These polynomials approximate uniformly by uniform continuity and the variance \(y(1-y)/n\).
Approximating their positive sample values by positive rational numbers preserves strict positivity.
Substitution of the cosine gives rational Fourier coefficients.
Taking the errors sufficiently small at each clipping gives the desired sequence by continuity of the displayed transform.

Clear denominators by \(h_j\) and use \(A_j=h_j r_j\) in circle coordinates.
Every \(A_j\) is boundedly invertible and the last projection entry is the displayed transform of \(r_j\).
This gives weak convergence of laws.
For the scalar and column slots the fields are respectively \(f(D_j)\) and \(h_j^{-1}(1-D_j)f(D_j)\).
The scalar \(h_j^{-1}\) cancels from the normalization.
For each fixed slot the remaining functions converge in \(L^2\) by boundedness, continuity and convergence in measure, with nonzero limiting norm.
The strict conditions persist eventually.
The normalized Fourier lists therefore converge in \(\ell^2\) by the unitary Fourier representation on \(\mathbb Z\).
Taking absolute values and multiplying gives convergence in \(\ell^1\) for each unshifted edge by telescoping and Cauchy–Schwarz.
This proves convergence of finite-window sums.
For a connected pinned sum, telescope in the edges.
Include the error edge in a spanning tree if it is not a loop and bound a loop error by its supremum.
Leaf summation then bounds the error by its \(\ell^1\) norm.
Consequently these rows give exactly the right limit in (4), simultaneously for every fixed test.
Take the closed condition along this sequence and then decrease the sum coordinates using (4).

## Current assessment

[Selected decision](#decision-reviewed-fixed-filters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:13 |
| status | open |
| reason | The comparison with integer rows at the original filters awaits an independent check. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint comparison (4) at fixed filters, admissible scales and transfer of closed upper conditions. |
| argument | [Argument](#argument) | Low Fourier coefficients of the quantile, bounds before the row change, counting with varying widths and integral approximation. |
| dependency | [E1 v2](Yin_C_E0001_v2.md#decision-reviewed-graph-comparison) | Graph sums and the two counts without bridges, with the modified constants and widths justified here. |
| dependency | [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Normalized coefficients, off-identity atoms and independent initial letters for the solution column. |
| dependency | [E3](Yin_C_E0003_v1.md#decision-reviewed-wreath-limit) | Common input row bounds before choosing the free letters and the resulting family of integral rows. |

### Decision reviewed-fixed-filters

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:17 |
| status | proved |
| reason | The independent review verifies that the same choice of the auxiliary letters works for all filters. Each integer sequence preserves the requested filters in the limit and the scalar laws converge weakly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Joint comparison (4) at fixed filters, admissible scales and transfer of closed upper conditions. |
| argument | [Argument](#argument) | Low Fourier coefficients of the quantile, bounds before the row change, counting with varying widths and integral approximation. |
| dependency | [E1 v2](Yin_C_E0001_v2.md#decision-reviewed-graph-comparison) | Graph sums and the two counts without bridges, with the modified constants and widths justified here. |
| dependency | [E2](Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Normalized coefficients, off-identity atoms and independent initial letters for the solution column. |
| dependency | [E3](Yin_C_E0003_v1.md#decision-reviewed-wreath-limit) | Common input row bounds before choosing the free letters and the resulting family of integral rows. |
| review | [R4](../audits/reviews/Yin_R_E0004_v1.md#finding) | Independent inspection of the full fixed-filter comparison, the convergence and all dependencies at use. |
