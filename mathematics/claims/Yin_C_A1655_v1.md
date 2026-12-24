---
author: Yin
---
# Invariant product lower bounds for finite propagation and independence of finitely many columns

When the off-diagonal entries of a determinantal kernel form a bounded degree graph, any ordinary Bernoulli lower bound gives an invariant one at a controlled fraction of the probability.
For a matrix over an integral group ring this gives an invariant sampling criterion for injectivity on finitely supported vectors.
One also obtains upper bounds on all exterior moments of the inverse Gram form of a positive density independent sample.

I developed these estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The distinction between algebraic and Hilbert space injectivity affects both Tasks.

## Statement

### Comparing ordinary and invariant lower probabilities

Use the sites \(I=G\times\{1,\ldots,n\}\) over a countable group \(G\), with simultaneous right translations.
Let \(B\) be a deterministic invariant positive contraction.
On \(I\) join distinct sites when the corresponding entry of \(B\) is nonzero.
Let \(q_c\) be the supremum of probabilities for which independent Bernoulli sites almost surely induce only finite connected components.
Write \(p_*(B)\) and \(p_{\rm inv}(B)\) for the largest homogeneous Bernoulli probabilities attainable below the determinantal process of \(B\) by ordinary and jointly stationary couplings respectively.
Then
\[
            p_{\rm inv}(B)\ \ge\ q_c p_*(B),\qquad
            p_*(B)=\inf_{\varnothing\ne F\subset I,\ F\ \rm finite}
                                \det B[F,F]^{1/|F|}.                 \tag{1}
\]
If the graph has maximum degree \(\Delta<\infty\), then \(q_c\ge1/\max(1,\Delta-1)\).
The same lower bound \(q_c p_*(B)\) works for the invariant lower probability of any deterministic invariant positive contraction larger than \(B\).

### Integral columns

Let \(T\) be an \(m\) by \(n\) matrix over \(\mathbb Z G\), acting by left convolution.
Write \(A=T^*T\), \(P=\operatorname{supp} A\), and \(K_\lambda=A(\lambda I+A)^{-1}\) for \(\lambda>0\).
Let \(q_c\) now use the off-diagonal graph of \(A\), of bounded degree.
The following are equivalent.

* \(T\) has no nonzero finitely supported kernel vector over \(\mathbb C\).
* \(p_{\rm inv}(P)>0\).
* \(p_{\rm inv}(K_\lambda)>0\) for some \(\lambda>0\).

One may replace either invariant probability by the ordinary one.
When these conditions hold, for every \(M\ge\|T\|^2\) and \(\lambda>0\),
\[
             p_{\rm inv}(P)\ge q_c/M,\qquad
             p_{\rm inv}(K_\lambda)\ge q_c/(M+\lambda).            \tag{2}
\]
Here \(M\ge1\) since there is a nonzero integral column.

For independent Bernoulli sites \(Y\) of any probability up to \(q_c/(M+\lambda)\), the operator \(TY\) is then injective on the selected input almost surely.
Write \(Z_Y\) for the inverse form of \(YAY\) on this input extended by zero on the complement, as in [C1643](Yin_C_A1643_v1.md#inverse-forms).
It is almost surely finite on all finitely supported vectors, and on every finite set \(C\) and for \(1\le j\le |C|\),
\[
         \mathbb E\bigwedge\nolimits^j Z_Y[C]
             \ \le\ \bigwedge\nolimits^j\left((\lambda I+A)^{-1}[C,C]\right).
                                                                    \tag{3}
\]
In particular for the expected summed root trace \(\mathrm t\),
\[
          \mathrm t_Y((YAY|_Y)^{-1})\le\mathrm t((\lambda I+A)^{-1})
                                                  \le n/\lambda .
\]
On every independent mask \(Y\) of probability strictly below \(q_c\),
\[
                       \mathrm t_Y\log(YAY|_Y)\ge0,                 \tag{4}
\]
counting zero in the logarithm.
The equivalences and estimates allow a nonzero square summable kernel of \(T\).

## Argument

### Finite components

The formula for \(p_*(B)\) is [C1651](Yin_C_A1651_v1.md#couplings).
Both maxima exist by subsequential convergence of cylinder probabilities on the compact countable product.
Invariance, inclusion and the marginal laws pass to the limit.
For the degree estimate, maximum degree at most one gives only finite components.
For \(\Delta\ge2\) the expected number of occupied simple paths of length \(l\ge1\) from a fixed vertex at probability \(q\) is at most \(\Delta(\Delta-1)^{l-1} q^{l+1}\).
If \(q(\Delta-1)<1\) the bound tends to zero, excluding infinite occupied components by local finiteness and countability.

Let \(Y\) be independent sites of probability \(q<q_c\), so its components are finite almost surely by monotonicity using independent thinning.
Suppose \(p_*(B)>0\).
Every stationary diagonal subprojection \(D\le Y\) has finite blocks for \(DBD|_D\).
For each nonempty component \(F\) of the graph induced on \(D\), the sum of the diagonal entries of \(-\log B[F,F]\) is at most \(-|F|\log p_*(B)\), by the determinant bound.
The diagonal values are nonnegative.
Redistribute each value equally to every vertex in its own component.
This preserves the expected sum at the \(n\) roots, since for nonnegative stationary transports the expected outgoing and incoming sums agree by translating each ordered pair so its other endpoint is at a root and summing.
The redistributed value on \(D\) is bounded by \(-\log p_*(B)\).
Spectral calculus on the direct sum therefore gives
\[
           \mathrm t_D\log(DBD|_D)\ge \mathrm t(D)\log p_*(B).
\]
Use [C1651, (2)](Yin_C_A1651_v1.md#couplings) in background \(Y\) with probabilities \(p_*(B)\mathbf1_Y\).
Tests with positive mass off \(Y\) are automatic from their left side \(-\infty\), and the other tests follow from the preceding estimate by faithfulness.
The smaller law is unconditionally a product of probability \(q p_*(B)\).
Taking the supremum proves (1), including the trivial cases where a factor on the right vanishes.
The comparison with a larger kernel follows by [C1638](Yin_C_A1638_v1.md#statement) and [stationary conditional joining](Yin_C_A1640_v1.md#general-kernels-and-simultaneous-sampling).

### Finite relations and inverse moments

A nonzero relation of finite support \(F\) forces both \(P[F,F]\) and \(K_\lambda[F,F]\) to be singular, ruling out any positive ordinary lower probability.
In the absence of such a relation, every finite nonempty set has positive integral Gram determinant \(\det A[F,F]\ge1\).
By the spectral calculus
\[
                        P\ge A/M,\qquad K_\lambda\ge A/(M+\lambda).
\]
The graph is the same for the two scaled Gram operators and each has the required ordinary lower bound by (1).
This proves (2) and the equivalences.
The finite component proof applied to \(A/M\) and \(D=Y\) gives (4) after adding back \(\mathrm t(Y)\log M\).

Now use the invariant coupling with \(Y\le E\), where \(E\) has determinantal kernel \(K_\lambda\).
By [C1643](Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values) for \(T/\sqrt{\lambda}\), the operator \(TE\) is injective on the selected input.
Thus \(TY\) is injective on its own selected input.
The supremum defining the inverse form uses fewer competitors for \(Y\) than for \(E\), giving
\[
                       0\le Z_Y[C]\le Z_E[C]
\]
with both sides finite almost surely by [C1643](Yin_C_A1643_v1.md#inverse-forms).
The inequality passes to tensor powers by telescoping in the factors, and hence to exterior powers by compression.
In C1643 the inverse for the scaled operator is \(\lambda Z_E\) and \(I-K_\lambda=\lambda(\lambda I+A)^{-1}\).
Canceling \(\lambda^j\) in the exterior estimate gives (3).
Summing the degree one bound over the roots gives the inverse trace estimate.

### A square summable kernel

On \(\mathbb F_2=\langle a,b\rangle\) take the single row \(T=[1-a,1-b]\).
Its columns are the oriented endpoint differences for the edges of the left Cayley tree.
A nonzero finite relation is impossible by considering a leaf of the finite forest of edges with nonzero coefficients.
But the range is dense, since a vector orthogonal to the columns is constant and square summable.
By polar decomposition the input kernel has trace \(2-1=1\).
This gives the claimed distinction even on a torsion-free group.

## Current assessment

[Selected decision](#decision-reviewed-percolation-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:36 |
| status | open |
| reason | The simultaneous estimates, the stationary limit and the inverse comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Percolation bound for invariant product comparison, equivalence for integral columns, exterior inverse moments, logarithmic bound and the free group example. |
| argument | [Argument](#argument) | Redistribute logarithms within finite components, compare scaled integral Gram matrices, restrict the variational inverse and test the tree boundary. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Finite determinant criterion and conditional product couplings. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Monotone invariant coupling for ordered kernels. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Joining stationary couplings over their common marginal. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Almost sure injectivity and all finite exterior bounds for the larger selection. |

### Decision reviewed-percolation-bound

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:39 |
| status | proved |
| reason | I accept the proof after independent inspection of the finite block transport, scaled comparisons, exterior forms and the distinction between the two kinds of kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Percolation bound for invariant product comparison, equivalence for integral columns, exterior inverse moments, logarithmic bound and the free group example. |
| argument | [Argument](#argument) | Redistribute logarithms within finite components, compare scaled integral Gram matrices, restrict the variational inverse and test the tree boundary. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Finite determinant criterion and conditional product couplings. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Monotone invariant coupling for ordered kernels. |
| dependency | [C1640](Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Joining stationary couplings over their common marginal. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Almost sure injectivity and all finite exterior bounds for the larger selection. |
| review | [R1615](../audits/reviews/Yin_R_A1615_v1.md#finding) | Full independent check including unbounded component sizes, endpoint couplings and the free tree row. |
