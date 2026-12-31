---
author: Yin
---

# Transfer of a projective resolution along a commensurated cyclic subgroup

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), requiring a normal cyclic power would exclude conjugation taking one power to another of different absolute exponent.
We keep both exponents in the calculation on projective resolutions.
This lets us separate the dimension needed from the effect of such conjugations.

## Statement

Let \(K\) be a discrete group commensurating \(Z=\langle z\rangle\le K\) of infinite order.
Set \(R=\mathbb QK,\ Z_m=\langle z^m\rangle\) for \(m\ge1\).
Call a right \(R\)-module smooth here if each vector is fixed by some \(Z_m\).
Use equivariant linear maps and ordinary exact sequences within this category.
For \(c\in K\) define the nonzero rational number
\[
           \lambda(c)=n/m\qquad\text{if}\quad c^{-1} z^m c=z^n .
\]
This choice of direction uses \(c^{-1}\) on the left.
For a smooth \(W\) put \(W^\lambda=W\) with action \(v*c=\lambda(c)vc\).

If a smooth \(W\) has projective dimension at most one over \(R\), there is an exact sequence of smooth modules
\[
               0\longrightarrow W^\lambda\longrightarrow P_1
                 \longrightarrow P_0\longrightarrow W
                 \longrightarrow0                                      \tag{1}
\]
with \(P_i\) projective in the smooth category.
Consequently any such \(W\) of finite smooth projective dimension is smooth projective.
It suffices that the trivial module have finite smooth projective dimension.
This last hypothesis holds, for example, if \(K\) acts without inversions on a tree with all vertex and edge stabilizers commensurable with \(Z\).
No finite generation of the modules is required.

## Argument

### Projectives among smooth modules

This is an algebraic use of the permutation modules and normalized transfer in [Castellano and Weigel, Proposition 3.2](../literature/pdf/CW16--arxiv-v2.pdf#page=10) and [equations (4.15)–(4.19)](../literature/pdf/CW16--arxiv-v2.pdf#page=16).
I inspected the proposition and its induction argument and these formulas in arXiv v2.
Their group is totally disconnected locally compact, with compact open subgroups.
Here we work directly with the cyclic subgroups of a discrete group, in right modules.
We do not apply the topological hypotheses to \(K\).
In particular the resolution we start from need not consist of smooth modules.

Smooth modules are closed under submodules, quotients and direct sums.
The modules \(P_m'=\mathbb Q[Z_m\backslash K]\) are smooth by commensurability.
They are projective among smooth modules.
Indeed a map from \(P_m'\) is given by a \(Z_m\)-fixed vector.
An arbitrary lift through a smooth surjection has finite orbit under \(Z_m\), so its orbit average is a fixed lift.
Each smooth module is a quotient of a sum of these modules by choosing one such map for each vector.
Thus the category has enough projectives and each projective is a summand of such a sum.

In the same way, the permutation module for a subgroup commensurable with \(Z\) is smooth projective.
Indeed every vector of any smooth module has finite orbit under that subgroup.
The augmented chain sequence for the tree in the statement therefore gives a projective resolution of length at most one.
Here orientations can be transported along the edge orbits, and exactness follows from connectivity and absence of finite cycles.

For any smooth \(W\), tensoring a smooth projective over \(\mathbb Q\) with \(W\), using the diagonal action, gives a smooth projective.
Check it on \(P_m'\).
The tensor product is induced from the restriction of \(W\) to \(Z_m\) via
\[
           w\otimes g\longmapsto [Z_m g]\otimes wg,
\]
with inverse \([Z_m g]\otimes v\mapsto v g^{-1}\otimes g\).
The restricted module is a direct sum of finite-dimensional modules on which \(z^m\) has finite order.
To see this take a maximal independent sum of such submodules.
For a vector outside the sum its finite orbit spans a finite-dimensional invariant space and the intersection with the sum has an invariant complement there, by averaging a projection over the finite cyclic action.
This contradicts maximality.
For each summand, a map into a smooth module can be lifted through a smooth surjection on restriction to \(Z_m\).
Lift a basis linearly and average the lift over one common period of the source and all the lifted vectors.
The lifts on the direct sum induce the required lift on the tensor product.
Thus a finite smooth projective resolution of the trivial module gives one of \(W\).

### Transfer on arbitrary modules

For any right \(R\)-module \(B\) put \(d_m=1-z^m\) and take the direct limit \(F(B)\) of the vector spaces \(B/B d_m\) along divisibility, with maps
\[
             [b]_m\longmapsto
               \frac1r\left[\sum_{j=0}^{r-1}b z^{jm}\right]_{mr}.         \tag{2}
\]
The product with \(d_m\) telescopes, so these maps are well defined.
They compose by enumerating the exponents and split by the projections going back to smaller periods.

Given \(c\in K\), refine the level if necessary to have \(c^{-1}z^m c=z^n\) for an integer \(n\ne0\).
Define
\[
                         [b]_m c=[bc]_{|n|}.                              \tag{3}
\]
This respects the quotient since \(1-z^n\) and \(d_{|n|}\) generate the same ideal of the Laurent ring.
Refining \(m\) by \(r\) replaces \(n\) by \(rn\).
The terms on the right in (2) then use \(jn\) instead of \(j|n|\), giving the same average modulo \(r|n|\).
Thus (3) is independent of every refinement by taking common multiples.
Successive actions multiply as required by choosing one level fine enough for both conjugations, retaining the sign of the first power in the composite exponent.
This argument also proves that \(\lambda\) is a well-defined homomorphism.
Each \([b]_m\) is fixed by \(Z_m\), so \(F(B)\) is smooth.
The construction is functorial for module maps.

For \(B=R\) the submodule generated by \([1]_m\) is isomorphic to \(P_m'\) by sending \([Z_m c]\) to \([1]_m c\).
Indeed for a finite set of representatives compare these elements at a common level \(N\) large in divisibility.
For each \(c\) take \(m'=mr\) with \(c^{-1}z^{m'}c=z^{\pm N}\).
Then \([1]_m c\) is represented by the average of \(z^{jm}c Z_N\) for \(0\le j<r\) in the basis of **left** cosets at level \(N\).
These sets lie in the right coset \(Z_m c\), and their union is exactly that coset since \(c Z_N c^{-1}=Z_{m'}\).
Distinct right cosets give independent vectors.

The inclusion of the submodule at \(m\) in that at \(mr\) is now the normalized fiber sum on right cosets by (2), and splits equivariantly by the coset projection.
These submodules exhaust \(F(R)\).
Indeed any \([g]_m\) for a group element \(g\) belongs to one of them by acting by \(g^{-1}\) and using (2) and (3) at a level allowing the conjugation.
Along the cofinal factorial levels their union is therefore a direct sum of projectives, starting with the first and adjoining split complements.
Thus \(F(R)\) is smooth projective.
Since \(F\) commutes with sums by its construction, and respects splittings, the same holds for \(F(B)\) if \(B\) is projective over \(R\).

### Computing the two ends

Take a projective resolution \(0\to A\to B\to W\to0\) over \(R\).
On \(A\) and \(B\) right multiplication by \(d_m\) is injective, since this holds on a free module by the infinite order of \(z\).
At level \(m\) the sequence of vector spaces
\[
  0\longrightarrow W^{Z_m}\xrightarrow{\partial_m}
     A/A d_m\longrightarrow B/B d_m\longrightarrow W/W d_m
     \longrightarrow0,\qquad
             \partial_m(w)=[b d_m/m]_m                                \tag{4}
\]
is exact, with \(b\in B\) lifting \(w\).
Indeed \(b d_m\) belongs to \(A\).
Changing the lift adds a vector of \(A d_m\), and injectivity follows from cancellation of \(d_m\) on \(B\).
The kernel in \(A/A d_m\) comes from elements \(b'd_m\) with \(b'\) projecting to a fixed vector, so is exactly the image.
The cokernel assertion follows by taking the quotient by \(A+B d_m\).

Under (2) the left arrows commute with the inclusions of fixed vector spaces since \(b d_m/m\) transfers to \(b d_{mr}/(mr)\).
On the right the limit identifies with \(W\) by averaging each representative over its finite orbit under \(Z_m\).
This identifies the quotient by \(W d_m\) with the fixed vector space since the difference from the average belongs to \(W d_m\), and (2) corresponds to inclusion.
In particular (3) on this limit is the original action, as one can always start with a fixed representative.
For the left end, applying (3) to \(\partial_m(w)\) yields the class of \(bc(1-z^n)/m\).
When \(n<0\), the numerator is \(-bc(1-z^{|n|})z^{-|n|}\), and the last power acts trivially on the quotient of \(A\) at level \(|n|\).
Thus in both cases this class is \(\partial_{|n|}((n/m)wc)\).
The limit on the left has the claimed twisted action.

Taking the union in (4) proves (1), since every relation between finitely many classes is tested at a common level.
The twist is an exact equivalence with inverse using \(1/\lambda\), since \(\lambda(z)=1\) preserves the fixed-vector condition.
It preserves projective dimension.
The successive kernels in the projective dimension argument of [C2816](Yin_C_A2816_v1.md#projective-dimension-at-one-cyclic-subgroup) use just pullbacks and splittings and thus work in the smooth category.
If the smooth projective dimension of \(W\) were finite positive, (1) would give strictly smaller dimension for \(W^\lambda\), impossible.
This proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-signed-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-step sequence, rational scaling twist, projectivity and the finite-dimensional and tree criteria. |
| argument | [Argument](#argument) | Smooth projectives, transfers on ambient projectives, both actions in the limit and the dimension argument. |
| dependency | [C2816](Yin_C_A2816_v1.md#decision-reviewed-filtration-splitting) | Comparison of projective presentations, using only splitting and pullback for this category. |
| support | [CW16](../literature/pdf/CW16--arxiv-v2.pdf#page=10) | Analogy with Proposition 3.2 and the normalized maps (4.15)–(4.19) on p. 16 of arXiv v2. Both the projectivity calculation and the action are supplied here for the discrete pair. |

### Decision reviewed-signed-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:11 |
| status | proved |
| reason | I accept the sequence. At each finite comparison the averaged left cosets partition the relevant right coset. The normalization by the period in the connecting map gives the signed exponent ratio, also when the period is reversed. R2806 supplies the explicit calculation exhausting the free module by the split submodules. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-step sequence, rational scaling twist, projectivity and the finite-dimensional and tree criteria. |
| argument | [Argument](#argument) | Smooth projectives, transfers on ambient projectives, both actions in the limit and the dimension argument. |
| dependency | [C2816](Yin_C_A2816_v1.md#decision-reviewed-filtration-splitting) | Comparison of projective presentations, using only splitting and pullback for this category. |
| support | [CW16](../literature/pdf/CW16--arxiv-v2.pdf#page=10) | Analogy with Proposition 3.2 and the normalized maps (4.15)–(4.19) on p. 16 of arXiv v2. Both the projectivity calculation and the action are supplied here for the discrete pair. |
| review | [R2806](../audits/reviews/Yin_R_A2806_v1.md#finding) | Independent review of the smooth category, transfer and both end actions, projective dimension, tree application and topological comparison. |
