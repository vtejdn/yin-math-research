---
author: Yin
---

# Small singular values of a product from cuts on its intermediate space

Suppose \(X^*X\) and \(Y Y^*\) are free over a finite-dimensional algebra on the intermediate coordinates.
At each threshold, cut these coordinates by a projection in that algebra.
The smallest sum of the detectable ranks on the two opposite sides of the cut controls the **entire positive lower tail** of \(X Y\).
In particular no separate tail estimate for the discarded part of \(Y\) is necessary.
For sums over double cosets the rank formula for all coefficient choices is equivalent to absence of cycles in one incidence graph.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
Use [C1613](Yin_C_A1613_v1.md#statement) for a vertical stack with a spectral projection changing at each threshold.
Compare the [rank test on one double coset](Yin_C_A2156_v1.md#the-rank-comparison) and the [site and block forest in C2103](Yin_C_A2103_v1.md#statement).

## Statement

### A product over a tracial base

In a finite von Neumann algebra with faithful normal tracial state use finite rectangular matrices, and \(\mathrm t\) for the trace summed on matrix diagonals.
Let \(X,Y\) be contractions with product \(T=X Y\) and \(r\) intermediate coordinates.
Use
\[
 F_A(t)=\mathrm t\mathbf1_{(t,\infty)}(|A|),\qquad
 b_A(t)=\operatorname{rk}A-F_A(t),\qquad \operatorname{rk}A=F_A(0).
\]
Let \(\mathcal B\) be a unital von Neumann subalgebra on the intermediate space.
For \(t\ge0\) use the cost
\[
            f(t)=\inf_{W\in\mathcal B\text{ projection}}
               \left(F_{X W}(t)+F_{(I-W)Y}(t)\right).
\]
Without any freeness assumption \(F_T(2t)\le f(t)\).

Assume now \(X^* X\) and \(Y Y^*\) are free over \(\mathcal B\) for trace-preserving expectation.
Then
\[
 \operatorname{rk}T=\lim_{t\downarrow0} f(t),\qquad
 F_T(u^{2k+3})\ge f(2u)-10ru-\frac{3r}{k+1}
                   \quad(0<u<1,\ k=0,1,\ldots).                    \tag{1}
\]
If \(\mathcal B\) is finite-dimensional, let \(d\) be the sum of its matrix block sizes and put \(D=2d+3\).
Then
\[
 \begin{split}
 R=\operatorname{rk}T
      &=f(0)=\min_W\big(\operatorname{rk}(X W)+
                                   \operatorname{rk}((I-W)Y)\big),\\
 \boxed{\quad b_T(u^D)&\le R-f(2u)+10ru\le b_T(4u)+10ru .\quad}     \tag{2}
 \end{split}
\]
In particular for \(a>0\) put
\[
  I_a=\int_0^\infty a v^{a-1}\big(R-f(e^{-v})\big)\,dv,\qquad
  J_a=\int_{(0,1]}|\log t|^a\,d\mu_{|T|}(t)
\]
using the trace law of \(|T|\).
Then finiteness of \(I_a\) is equivalent to finiteness of \(J_a\).
The same is true of uniform boundedness or uniform vanishing of the integral tails for families at bounded \(d,r\), and of a uniform positive power bound at zero for \(R-f(t)\) and for \(b_T(t)\).
The optimizing subspace may vary with the threshold, and the two terms in its cost can both change rank.

### Double cosets

Take subgroups \(H,K\) of a discrete group \(G\) with left convolution, regular trace and actual division closure \(D_G\) of \(\mathbb CG\) among affiliated operators.
Let \(g_i\) represent finitely many distinct double cosets \(H g_i K\), and set
\[
        L_i=H\cap g_i K g_i^{-1},\qquad
        V=\operatorname{diag}(g_i I_{r_i}),\qquad r=\sum_i r_i.
\]
Use any positive multiplicities \(r_i\) and the matrix
\[
             T=X V Y,\qquad
             X=[X_i]\text{ over }\mathcal N(H),\qquad
             Y=[Y_i]^{\rm col}\text{ over }\mathcal N(K).
\]
Thus every finite sum of bounded products on the selected double cosets is allowed.
Use \(VY\) in place of \(Y\) in the preceding statement and
\[
                  \mathcal B=\bigoplus_i M_{r_i}(\mathcal N(L_i)).
\]
In each cost, the first rank or spectral count is over \(H\).
The second is computed on \((I-V^* W V)Y\) over \(K\).
Both can be computed without any use of longer words in the ambient group.

Use the bipartite graph on right cosets \(H x\) and \(K y\), putting an edge exactly when \(x y^{-1}\in\bigcup_i H g_i K\).
The following are equivalent.

1. This graph is a forest.
2. Formula (1) for the rank holds for all multiplicities and coefficient matrices as above.
3. That rank formula holds for all such matrices over the two complex group rings.

In the last two conditions one can rescale the two matrices separately by nonzero scalars to give contractions.
If the graph is a forest the threshold estimates hold in full as well, using (2) when each \(L_i\) is finite.
For a torsion-free \(G\) with all \(L_i\) finite the cut algebra then consists of ordinary complex block matrices.
For group-ring inputs in this case, integral ranks on \(H,K\) imply integral rank of \(T\).

More generally whenever the minimum formula in (2) holds and a minimizing \(W\) has entries in \(D_G\), suppose \(X,Y\) have entries in \(D_G\) and the two kernel projections for \(X W,(I-V^* W V)Y\) are over \(D_G\).
Then the kernel projection of \(T\) is also over \(D_G\).
In particular on a torsion-free group with a forest and finite \(L_i\), rationality of the kernel projections on the two subgroups for all their group-ring matrices suffices for rationality on every group-ring matrix supported on these double cosets.
This last conclusion uses projections on the original group, without adjoining free generators.

## Argument

### Both inequalities for a product

Use the [spectral cut principle of C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values).
A matrix is a sum of a term of norm at most \(s\) and a term of rank \(F_A(s)\), and a decomposition of those bounds implies the corresponding count inequality.
Using
\[
                       X Y=(X W)Y+X((I-W)Y)
\]
gives \(F_T(2t)\le f(t)\).

For the lower bound fix \(0<u<1\).
Set
\[
          Q=\mathbf1_{(u,\infty)}(|Y^*|),\qquad
               S=\binom X{I-Q},\qquad h=\mathrm t(Q).
\]
One has \(Q=Y C\) with \(\|C\|\le u^{-1}\) by the polar inverse on this high projection.
Hence for \(s>0\)
\[
      F_T(us)\ge F_{X Q}(s)\ge F_S(s)-(r-h).                          \tag{3}
\]
Indeed on \(Q\) the stack restricts to \(X Q\) with a zero second component, and \(S(I-Q)\) has rank at most \(r-h\).
The second Gram of the stack is in the von Neumann algebra generated by \(Y Y^*\), so the free estimates of C1613 apply with the original base.
Here freeness passes to the spectral cut by bounded approximation, or directly by freeness of the generated von Neumann algebras.

Apply [C1613 (1)](Yin_C_A1613_v1.md#statement) with two measurements, trace mass \(r\), norm bound one and \(s=u^{2k+2}\).
It gives
\[
 F_S(s)-(r-h)\ge
 \inf_W\left(F_{XW}(u)+h-\mathrm t(W)+F_{(I-Q)W}(u)\right)
                               -10ru-\frac{3r}{k+1}.                 \tag{4}
\]
For \(s=u^{2d+2}\) with finite-dimensional base, [C1613 (2)](Yin_C_A1613_v1.md#a-base-of-finite-dimension) gives (4) without the final error \(3r/(k+1)\).

The key identity is
\[
                h-\mathrm t(W)+F_{(I-Q)W}(u)=F_{(I-W)Q}(u).          \tag{5}
\]
On \(W\) the input Gram on the left is \(I_W-WQW\).
Its count above \(u^2\) is \(\mathrm t(W)\) minus the count of \(W Q W\) on \([1-u^2,1]\).
The latter count is unchanged for \(Q W Q\) on \(Q\), by polar decomposition of \(Q W\) and positivity of \(1-u^2\).
Complement on \(Q\) to obtain (5), including atoms at either threshold.
Finally
\[
               F_{(I-W)Q}(u)\ge F_{(I-W)Y}(2u)
\]
since \(\|(I-Q)Y\|\le u\) and \(\|Y\|\le1\).
Equations (3)–(5) prove both lower estimates on the high counts.
For each fixed \(k\) let \(u\downarrow0\) and then let \(k\to\infty\), using the initial upper bound to identify the rank in (1).

In finite dimension the projections of \(\mathcal B\) form a norm compact set.
Each strict high count is lower semicontinuous in \(W\) by the norm perturbation comparison and continuity of \(F_A(t)\) from the right in \(t\).
Consequently the minimum at zero exists.
For a sequence of positive cutoffs tending down to zero, take a converging subsequence of minimizing projections.
At each fixed positive cutoff the cost at the limit is at most the limiting minima by monotonicity and lower semicontinuity.
Taking that cutoff down to zero gives \(f(0)\le\lim_{t\downarrow0}f(t)\).
This proves (2), where the last inequality uses \(F_T(4u)\le f(2u)\).

### Logarithmic tails

By layer integration \(J_a\) is the same integral as \(I_a\) with \(b_T(e^{-v})\) as integrand before the weight, since endpoint conventions change a null set of \(v\)'s.
Both functions of \(v\) are bounded by \(r\), since \(R\le r\).
We have
\[
 \begin{split}
    R-f(e^{-v})&\le b_T(2e^{-v}),\\
    b_T(e^{-D(v+\log 2)})&\le R-f(e^{-v})+5r e^{-v}.
 \end{split}
\]
For large \(v\) both affine changes of variable preserve comparability of \(v^{a-1}dv\) up to constants depending on \(a,D\).
The exponential error has uniformly vanishing weighted tails at bounded \(r\).
This gives all moment assertions, with uniformity for bounded \(d,r\).
Equivalence with uniform vanishing of the actual tails of the moments on the spectral side uses also the boundary term \(v^a b_T(e^{-v})\), bounded by the layer integral from \(v/2\) to \(v\) divided by \(1-2^{-a}\).
The same two inequalities give the power assertions.

### Freeness from the coset graph

For an intermediate coordinate of type \(i\) at a site \(x\in G\), associate the edge with endpoints
\[
                             H x,\qquad K g_i^{-1}x .
\]
This covers all edges and gives the same edge at two such sites precisely when their types agree and their group coordinates are in the same right \(L_i\)-coset.
Multiplicity coordinates within a type do not change the edge.
Use the algebras
\[
       \mathcal A_1=M_r(\mathcal N(H)),\qquad
       \mathcal A_2=V M_r(\mathcal N(K)) V^*
\]
on the middle space.
In both the expectation onto \(\mathcal B\) retains just the terms going from one edge to that same edge.
This follows from the preceding description by keeping the diagonal type blocks and restricting their Fourier support to \(L_i\), which is the trace orthogonal projection.

A group term of the first algebra moves between edges with the same \(H\)-endpoint.
For the second it moves between edges with the same \(K\)-endpoint, since a term from type \(j\) to type \(i\) multiplies on the left by \(g_i k g_j^{-1}\).
In a centered entry of either algebra these moves always change the edge.
Consequently any alternating product of centered group sums returning to its original edge gives a closed walk of positive length between edge midpoints in the subdivided graph with no immediate reversal in its interior.
Such a walk cannot occur in a forest, by looking at a vertex farthest from the starting midpoint.
Thus the alternating products have zero expectation.
For bounded entries use trace square approximation one at a time by centered group sums with the other factors fixed, as in [C2156](Yin_C_A2156_v1.md#the-rank-comparison).
This proves freeness and hence all the forward implications.

### Detecting a cycle

For the converse take a simple cycle with distinct \(H x_i\) and distinct \(K y_j\), \(1\le i,j\le m\), edges in positions \(j=i,i+1\) modulo \(m\), where \(m\ge2\).
Test the equations
\[
              x_i y_i^{-1}\xi_i-x_i y_{i+1}^{-1}\xi_{i+1}=0 .
\]
The rank is \(m-1\) by the common variable \(y_i^{-1}\xi_i\).
Each edge label is \(h_{ij}g_{a(i,j)} k_{ij}\), with \(h_{ij}\in H,k_{ij}\in K\).
Use one middle coordinate per occurrence.
Send input \(j\) to that coordinate by \(k_{ij}/\sqrt2\) and from there to output \(i\) by \(\pm h_{ij}/\sqrt2\) with the indicated sign, inserting \(V\) in the middle.
These contractions give half the displayed system, \(X X^*=Y^*Y=I_m\).
For a type not used in the cycle take one extra coordinate with zero coefficient on both sides.
Write \(E\in\mathcal B\) for the projection onto the \(2m\) used coordinates.

The two projections \(X^*X\) and \(V Y Y^* V^*\) both have conditional expectation \(E/2\) onto \(\mathcal B\).
For the first, the only possible off-diagonal entries are for a common \(i\).
If the types agree and \(h_{ij}^{-1}h_{ij'}\in L_{a(i,j)}\), the two labels differ on the right by a member of \(K\).
This would give \(y_j y_{j'}^{-1}\in K\), impossible.
For the other projection, off-diagonal entries require a common \(j\).
For matching types the retention condition would put \(x_i x_{i'}^{-1}\) in \(H\), also impossible.
This proves the assertion.

For every trial \(W\), the squared trace Hilbert norms of \(X W\) and \((I-W)VY\) therefore sum to \(m\).
The two strict high counts sum to at least \(m-2r t^2\) by the norm bounds and the trace mass at most \(r\) per map on its middle side.
At \(W=0\) the cost is at most \(m\).
Thus the limiting cost is \(m\), contradicting the rank formula even on group-ring inputs.

### Recovering the original projection

At a minimum giving the actual rank write \(Y'=VY\), \(A=X W Y'\) and \(B=X(I-W)Y'\).
The bounds
\[
     \operatorname{rk}T\le\operatorname{rk}A+\operatorname{rk}B
                   \le\operatorname{rk}(XW)+\operatorname{rk}((I-W)Y')
                       =\operatorname{rk}T
\]
are equalities.
In particular the kernel of \(B\) equals that of \((I-W)Y'\) by inclusion and dimension, and the closed image of \(A\) equals that of \(XW\).
Also \(\ker T=\ker A\cap\ker B\), by inclusion and the codimension at most the sum of the ranks for that intersection.

Use \(Q_0=\pi_{\ker B}\), \(P_0\) the closed image projection of \(XW\).
These are rational by hypothesis and the [relative inverse calculation of C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
The restriction \(A Q_0\) has rank \(\operatorname{rk}T-\operatorname{rk}B=\operatorname{rk}A\), by subtracting the dimension of \(\ker T\) from that of \(\ker B\).
Thus its closed image projection is \(P_0\).
The actual formula is
\[
            \pi_{\ker T}=
        Q_0-Q_0 A^*(A Q_0 A^*+I-P_0)^{-1}A Q_0 .
\]
The inverse is taken in the affiliated algebra and has rational entries by Gram elimination in C1985.
The formula follows by polar decomposition since the subtracted term is the right support of \(A Q_0\).
This proves the assertion without any closed range assumption.

For trivial intersections, each \(W\) is scalar blockwise in the sense of ordinary complex matrix blocks, and \(V^* W V=W\).
The minimum then gives integrality from subgroup integrality on group-ring inputs.
Their rational projections transfer by the subgroup inclusions and copies on right cosets.
A group-ring matrix with support in the prescribed union is a sum of products of the required form by assigning one intermediate position to each term, with zero padding if necessary.

## Current assessment

[Selected decision](#decision-reviewed-free-products-at-each-cut)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:05 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cut comparison (1)–(2) for products, logarithmic and power equivalences, the characterization of forests by rank and recovery of kernel projections at a minimizing cut. |
| argument | [Argument](#argument) | Threshold-dependent range of the second factor, spectral projection duality, rank by compactness, layer integrals, alternating centered paths, cycle test and rational reconstruction. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Stack inequalities (1) and (2) over a general base and a finite-dimensional base respectively. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm decomposition at singular thresholds with rectangular padding. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Approximation of products of centered bounded entries, also providing the earlier single double coset case. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion and relative inverse formulas on the original group. |
| support | [C2103](Yin_C_A2103_v1.md#statement) | Earlier incidence forest of sites and blocks for comparison. |

### Decision reviewed-free-products-at-each-cut

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:10 |
| status | proved |
| reason | I accept the two threshold bounds and the exact rank and moment conclusions at their respective base dimensions, the characterization by a forest and the reconstruction at a rational minimizing cut. The intersection algebra can be diffuse in (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cut comparison (1)–(2) for products, logarithmic and power equivalences, the characterization of forests by rank and recovery of kernel projections at a minimizing cut. |
| argument | [Argument](#argument) | Threshold-dependent range of the second factor, spectral projection duality, rank by compactness, layer integrals, alternating centered paths, cycle test and rational reconstruction. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Stack inequalities (1) and (2) over a general base and a finite-dimensional base respectively. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm decomposition at singular thresholds with rectangular padding. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Approximation of products of centered bounded entries, also providing the earlier single double coset case. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion and relative inverse formulas on the original group. |
| support | [C2103](Yin_C_A2103_v1.md#statement) | Earlier incidence forest of sites and blocks for comparison. |
| review | [R2127](../audits/reviews/Yin_R_A2127_v1.md#finding) | Independent review of the entire statement and argument, including the moving high projection, cycles, and rational recovery. |
