---
author: Yin
---

# Common closed paths and the cost of deleting one output in a scalar transfer

A delegated researcher for Yin obtained these tests on 27 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The question is whether the same translations can realize the divisibility in [C2006 (2)](../claims/Yin_C_A2006_v1.md#statement) without the estimate on the full inverse.
The results below force an obstruction from the very same color words read at many different starting points, provided the number of extra output cosets is sufficiently small.
A separate test of ranks applies to arbitrary arrangements, including columns from different intermediate stages in [C2008 (4)](../claims/Yin_C_A2008_v1.md#restoring-the-input-at-an-interior-stage).
The general simultaneous divisibility question remains open.

## Statement

Assume the scalar transfer by exact divisibility in C2006 for the specified arithmetic construction.
At the fixed fraction of logarithmic depth below, the mass estimate (1) holds using only the early inputs in the trace comparison.
For arbitrary right translates of the scalar and of the indicated intermediate columns, (3)–(5) test the effect of deleting outputs over a subgroup.
They exclude the stated cancellations even with unrestricted group-ring coefficients over that subgroup.

In the simultaneous action on ordered tuples of distinct cosets the growth estimates (6) and (7) hold if the indicated closed path groups satisfy the integral determinant bound.
The local version (8) estimates the exceptional fraction in a prescribed finite window.
The same estimates apply to the colors of each injective intermediate column.
All hypotheses on the intervals, window boundary and growth of the tuple length are specified in the argument.

## Argument

### Concentration at the first stages

Use the prescribed columns, notation, hypotheses on the groups and numerical parameters of C2006, including fixed \(K,\theta\) with \(0<\theta<3/4\).
Write \(Y=\sum_{s\in S}Y_s s\in\mathbb ZG\) for the injective scalar with \(\sum_s|Y_s|\le K\) and \(S=\operatorname{supp}Y\).
Assume just the divisibility \(YX\in(\mathbb QG h^m)^D\) for the prescribed row \(X\).
Use left convolution, regular group traces and their unnormalized sums on matrix diagonals.
Use \(\mathcal P\) for the logarithmic integral on positive singular values with zero omitted.
All estimates are for sufficiently large \(L\).

Put \(\kappa=\theta/32\) and \(\beta=5\cdot10^{-10}\).
For the two spectral projections
\[
  p_{\rm in}=\mathbf1_{[0,e^{-4\kappa L}]}(|Y|),\qquad
  q=\mathbf1_{[0,e^{-4\kappa L}]}(|Y^*|)
\]
we have
\[
      p:=\tau_G(p_{\rm in})=\tau_G(q)\ \ge\ cP^{-1+\beta},
      \qquad
      \mathcal P_G(Y)\le \log K-4\kappa Lp.                         \tag{1}
\]
Here \(P\asymp\sqrt L\).
Thus the loss forced by the transfer is at least of order \(P^{1+\beta}\).
The equality of traces follows from polar decomposition and the last bound uses injectivity.

To prove the mass estimate use the full \(N\)-by-\(D\) array \(V=\sum_{i<r}v_i h^i\) of [C2006](../claims/Yin_C_A2006_v1.md#the-finite-input-columns).
By [C2008 (3)](../claims/Yin_C_A2008_v1.md#restoring-the-input-at-an-interior-stage),
\[
    \|v_i h^i\|_{\ell^1}\le e^{C P}(4\|C'\|/Q)^i,\qquad
    C'=D_0 C,\quad \log\|C'\|=o(P),\quad \ell=\log Q\asymp P .
\]
The bound holds before removing rows with vanishing residue class as well, since the argument there counts all unsigned paths in a stage.
Consequently for a fixed sufficiently large integer \(J_0\) the sum of these bounds for \(i\ge J_0\) is at most \(e^{-P}\).
Let \(I\) be the input rows with any term from the first \(J_0\) stages.
The number of such rows satisfies
\[
       |I|=O(DP^{1-\alpha}\log P\,(1+l_g))
                    =O(DP^{1-\beta}),\qquad \alpha=10^{-9}.         \tag{2}
\]
Indeed [C1222 (6)–(9)](../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) takes the same circuit at each stage.
Each stage in the \(j\) long blocks uses \(O(jnP^{1-\alpha})\) original inputs, gates and wire occurrences including the connecting equations.
The copy trees cost at most a constant times the number of uses of these variables.
Each original input or gate is used only in its own stage and the adjacent connecting equations.
The augmentation step preserves bounded row and column sums and doubles the size, as in [C1222 (10)](../claims/Yin_C_A1222_v1.md#identity-augmentation-and-bounded-multiplicity-of-labels).
Hence only a bounded number of terms per affected coordinate start [word paths of length \(O(\log P)\)](../claims/Yin_C_A1222_v1.md#one-fixed-pair-of-generators).
Their final bounded sums, the [bounded degree splittings, signed paths and degree completions](../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) add only a bounded factor to this count.
The [last links](../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) use one source per link with \(l_g=O(L^{10^{-10}/4})\) added inputs.
This gives (2) since \(jn=D\).

Use the partial isometry \(U=V\pi(\pi V^*V\pi)^{-1/2}\) in the [proof of C2006 (5)](../claims/Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent), with inverse taken on the corner.
Its right factor is a contraction and its initial trace is \(2D/3\).
The inclusion \(W\) puts the input rows in distinct left cosets of \(\Gamma\).
By C2006 (5),
\[
    \|(1-p_{\rm in})WU\|_{2,\Gamma}
      \le e^{4\kappa L}\|YWU\|_{2,\Gamma}
      \le e^{4\kappa L-\theta L/2+o(L)} .
\]
For \(E_I\) the coordinate projection on \(I\), we have
\(\|W(1-E_I)U\|_{2,\Gamma}\le e^{-P}\) by the tail estimate.
The square of this norm sums the squared group norms on the initial \(D\) coordinates.
By the triangle inequality and \(UU^*\le1\),
\[
       2D/3-o(1)\le \|p_{\rm in}W E_I U\|_{2,\Gamma}^2
                  \le\mathrm t_\Gamma(E_I W^*p_{\rm in} W E_I)
                  =|I|p .
\]
The last equality uses the same diagonal trace at every coset by right translation in \(G\).
Only the input in this trace estimate was restricted.
Truncating the input before applying \(Y\) would not give the exponential precision in \(L\).

### A rank test with columns from different stages

For \(1\le a\le\lfloor m/8\rfloor\) take the integral \(T_a\) of [C2008 (2)–(4)](../claims/Yin_C_A2008_v1.md#restoring-the-input-at-an-interior-stage).
Keep the rows of \(V\) used there.
For each column \(k\) sum its output rows back into \(G\), multiplying on the left by their output representatives and recombining the parts at each coset.
Write the result as \(u_{a,k}\in\mathbb ZG\).
One can also first restrict the inputs to any union of connected components of a simultaneous splitting [C2006 (14)](../claims/Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs), using only the corresponding output parts.
Use zero extension on omitted inputs.
The choice may vary between columns in the test below.

For every such \(u=u_{a,k}\),
\[
                 \log(1+\|u\|_{\ell^1})=O(P\log L),\qquad
                 \|q u\|_{2,G}\le e^{-3\kappa L/2}.                 \tag{3}
\]
The first bound follows from C2008 (4).
For the second, writing \(v_i\) for the selected rows, the recombination gives
\[
       u=d_L Q^a(C'_{kk})^{-e_a}
                 Y\left(W\sum_{i<a}(v_i)_{\bullet k} h^i\right) h^{-a}.
\]
Here \(W\) on a column denotes collection into \(G\).
The identity follows from C2008 (2) since every input in the chosen components contributes all its colors.
The factor \((C'_{kk})^{-e_a}\) has modulus at most one.
The sum in parentheses has coefficient norm at most \(e^{O(P)}\), \(\log d_L=o(P)\), and \(\|h^{-a}\|\le(2-\sqrt3)^{-a}=e^{O(P)}\).
Since \(a\ell\le\theta L/16+o(L)=2\kappa L+o(L)\) and \(\|qY\|\le e^{-4\kappa L}\), (3) follows.
If the distinguished input for \(k\) was kept, \(u\ne0\) by that coordinate of the prefix, injectivity of \(Y\) and invertibility of \(h\).

Choose any \(d\) individual right translates by group elements, of which \(d_0\) are translates of \(Y\) and \(d_1\) are translates of the columns in (3).
For **any** subgroup \(H\le G\), write each of these elements \(f_j\) on left cosets as
\[
        f_j=\sum_x x F_{xj},\qquad F_{xj}\in\mathbb ZH ,
\]
using one representative for each of the finitely many occupied cosets.
Write \(F\) for this rectangular integral matrix.
For a set \(E\) of its output rows let \(F_{\bar E}\) omit those rows.
Then
\[
 \boxed{\quad
   \mathcal P_H(F)
    \le C(d_0+P\log L\,d_1)
       -\kappa L\left(\operatorname{rk} F-\operatorname{rk} F_{\bar E}
                                   -(1-p)|E|\right). \quad}          \tag{4}
\]
All ranks are regular ranks over \(H\).
In particular, when \(\mathcal P_H(F)\ge0\), the total number of rows whose single deletion lowers rank by one is at most
\[
                     \frac{C(d_0+P\log L\,d_1)}{\kappa Lp} .         \tag{5}
\]
Under the same determinant hypothesis, when the right side is below one and the ranks over \(H\) are integral, no nonzero vector of the closed range of \(F\) can be supported at a single output.
This includes all right linear combinations with coefficients in the group ring of \(H\) without a length or height restriction on those coefficients.

To prove (4), let \(U_F\) include the rows in their cosets in \(\ell^2(G)\).
The compression \(B=U_F^*q U_F\) is a positive contraction over the group von Neumann algebra of \(H\) with every diagonal entry of trace \(p\).
The norms in (3) are unchanged under right translation, so
\[
                 \mathrm t_H(F^* B F)=\sum_j\|q f_j\|_{2,G}^2
                                       \le d e^{-3\kappa L}.
\]
Let \(R\) project onto the closed range of \(F\), and put \(R_0=\mathbf1_{(0,e^{-\kappa L}]}(|F^*|)\).
Since \(R-R_0\le e^{2\kappa L} F F^*\), we get
\[
            \mathrm t_H(BR)\le\mathrm t_H(R_0)+ d e^{-\kappa L}.
\]
On the other hand \(R\wedge E\), where \(E\) now denotes the row projection, has trace \(\operatorname{rk}F-\operatorname{rk} F_{\bar E}\).
Indeed it is the kernel on the closed range of forgetting the indicated rows, whose image has closure equal to the closed range of \(F_{\bar E}\).
Since \(E-(R\wedge E)\) is a projection and \(B\) is a positive contraction,
\[
  \mathrm t_H(BR)\ge\mathrm t_H(B(R\wedge E))
        \ge p|E|-|E|+\operatorname{rk} F-\operatorname{rk} F_{\bar E}.
\]
The negative logarithmic integral has absolute value at least \(\kappa L\,\mathrm t_H(R_0)\).
The positive integral is at most
\[
             \tfrac12\mathrm t_H\log(1+F^*F)
                      \le\tfrac12\sum_j\log(1+\|f_j\|_{2,G}^2)
\]
by scalar Jensen on each column at the identity.
Absorbing \(\kappa L d e^{-\kappa L}\) gives (4).
Each row whose deletion lowers rank by one belongs in its entirety to the closed range, by faithfulness of the trace.
The sum of all these row projections thus lies under \(R\), giving (5) with their union as \(E\).
For a general single row, a nonzero intersection has positive trace, hence trace one under the rank integrality condition.

It suffices for \(\mathcal P_H(F)\ge0\) that each closed path group of its bipartite graph satisfy \(\mathcal P\ge0\) for integral matrices.
Use one edge per nonzero group coefficient with its group label, transport the representatives along a spanning tree and decompose by components as in [C2006 (15)](../claims/Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs).
The remaining labels generate the closed path group in that component, and the changes of coordinates are unitary.
The group trace is preserved under subgroup inclusion by right coset decomposition.
Rectangles use the result on their Gram matrix, with twice the logarithm.
In particular sofic groups suffice by [C451](../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).

#### A consequence for exact cancellations

Take \(d_0+P\log L\,d_1=o(P^{1+\beta})\).
For any subgroup \(H\) with integral ranks and the integral determinant bound, no nonzero sum
\[
                           \sum_j f_j b_j,\qquad b_j\in\mathbb C H ,
\]
can have support in a single left coset of \(H\).
Otherwise the vectors \(b_j\) applied to the identity would give a nonzero vector in one row of the range of \(F\), contrary to (5).
In particular no nonzero complex linear combination can have all its support in a translate of an abelian subgroup.
For this last conclusion use the finitely generated subgroup of support differences \(x^{-1}y\), which is free abelian by torsion-freeness.
It is sofic by finite tori, and each integral matrix has its generic rank almost everywhere on the dual torus.
Indeed a nonzero minor vanishes on a Haar null set, by induction in the number of variables and the finite root bound in one variable.
Fourier transformation then gives integral regular rank.
This tests cancellation to two sites regardless of their distance and the ratio of the two remaining coefficients.

### Synchronized paths in the actual group

Choose any ordered tuple \(z=(x_1\Gamma,\ldots,x_t\Gamma)\) of distinct cosets in \(G/\Gamma\).
One move is simultaneous left translation of all coordinates by a member of \(S^{-1}S\).
Join each input tuple to its output tuples using all colors \(s\in S\), retaining parallel edges.
A reverse traversal uses \(s^{-1}\), and the later colors multiply on the left.
One move therefore has length two in the bipartite graph.

For any finite set \(A\) of inputs in this orbit, take every edge at those inputs.
At any input \(v\) in a component, put \(J_v\le G\) equal to the group of actual products of colors on closed walks in that component at \(v\).
Changing the base input conjugates this group by a color word.
For \(v=z\) it lies in
\[
                        H=\bigcap_{i=1}^t x_i\Gamma x_i^{-1}.
\]
Thus the same words realize the subgroups \(x_i^{-1}J_z x_i\le\Gamma\) at the \(t\) coordinates.
In particular their label maps on closed walks have a common kernel and the label at coordinate \(j\) is obtained from the one at \(i\) by conjugation by \(x_j^{-1}x_i\).
This concerns the original translations as in [C1947](../claims/Yin_C_A1947_v1.md#a-separate-restriction-on-the-colored-paths).

If all components have closed path groups satisfying the integral determinant bound \(\mathcal P\ge0\), then
\[
                          |S A|\ \ge\ (1+p/2)|A| .                 \tag{6}
\]
Indeed the orbit under \(G\) identifies with \(G/H\) by \(gH\mapsto gz\).
For \(a=g_a z\in A\), take one column \(Yg_a\) over \(H\) in (4).
The resulting \(F\) is injective, since extending by zero on the other cosets and applying \(Y\) gives precisely its action in the occupied output cosets.
The edge label from \(a\) to \(b=s a\) is \(g_b^{-1}s g_a\).
Around any closed path at \(a\) the resulting product is conjugated by \(g_a^{-1}\) from its actual product in \(G\).
Hence \(\mathcal P_H(F)\ge0\) by the preceding argument.
Using all rows as \(E\) in (4) gives
\[
                  (1-p)|SA|\ \ge\ (1-C/(\kappa L))|A|.
\]
Now \(Lp\to\infty\) by (1), proving (6).
For a finite set with several orbits under the moves, sum (6) over them, since sharing an output makes two inputs adjacent.

#### Local consequences

In the full graph, let \(B_R(z)\) contain the inputs reachable from \(z\) in at most \(R\) moves, using all outputs incident to these inputs.
If its closed path group satisfies the integral determinant bound, then
\[
                           |B_R(z)|\ge (1+p/2)^R .                  \tag{7}
\]
All smaller balls satisfy the hypothesis by subgroup inclusion.
For any \(s_0\in S\), the next ball contains \(s_0^{-1} S B_j(z)\), giving (7) by (6).
Thus at \(R=\lceil P^{1-\beta/2}\rceil=o(P)\) a ball of polynomial size in \(L\) must already have a closed path group violating the bound, since the right side is at least \(\exp(c'P^{\beta/2})\).

There is also a version inside the given list of input cosets.
For \(n_*\) distinct input cosets in a set \(I_*\) put \(|S I_*|=n_*+b\).
For \(1\le t\le n_*\) take all ordered tuples of \(t\) distinct members of \(I_*\), of number \(M=(n_*)_t\), using the falling factorial.
Use the induced graph on these inputs with every incident output, measuring distances between inputs in moves within this graph.
Use radius
\[
                   R=\left\lceil 32 p^{-1}\log(2M)\right\rceil .
\]
The fraction of roots whose ball still has a closed path group satisfying the bound is at most
\[
             \frac4p\left(\frac{(n_*+b)_t}{(n_*)_t}-1\right).         \tag{8}
\]

Here is a proof retaining the same individual color sequences throughout.
While a root counted in (8) remains, take such a root in the subgraph of remaining inputs.
Put \(\epsilon=p/8\).
There is a radius \(j<R\) for which the next input ball in this subgraph has at most \((1+\epsilon)\) times the current size.
Otherwise the ball of radius \(R\) would have more than \(M\) inputs, since \(\log(1+\epsilon)\ge\epsilon/2\).
Write \(A\) for the ball of radius \(j\) and remove the entire next ball \(A'\).
The closed path group on \(A\) is a subgroup of that for the original ball of radius \(R\) at the same root.
Every input still meeting \(S A\) before the removal belongs to \(A'\), by the definition of a move.
Thus the decrease in the output count is at least
\[
                |S A|\ge(1+p/2)|A|\ge(1+p/4)|A'|,
\]
by (6) and \(|A'|\le(1+p/8)|A|\).
At termination the number of remaining outputs is at least the number of remaining inputs by any one color.
The original outputs are among the distinct-coordinate tuples on \(S I_*\), so summing the decreases gives (8).

For polynomially bounded \(n_*\), any fixed \(t\) and \(b=o(n_* P^{-1+\beta})\), the bound in (8) tends to zero and \(R=O(P^{1-\beta}\log L)=o(P)\).
The same conclusion holds when \(t\le n_*/2\), \(t b/n_*=o(P^{-1+\beta})\) and \(t\log(2n_*)=o(P^\beta)\), since the ratio of falling factorials is at most \(\exp(2tb/n_*)\).
For \(b=0\) there are no exceptions.
A spanning tree at a root within such a ball may be taken to have bipartite depth at most \(2R+1\).
The loops obtained by using one further edge and returning along the tree have lengths at most \(4R+3\) and generate its closed path group, by inserting the tree path at every intermediate vertex.
It is the group generated by these common loops that violates the determinant bound and hence is nonsofic.
No claim is made for a single loop.

All assertions (6)–(8) also hold with the support of **any one injective column** \(u_{a,k}\) in (3) used for the colors in place of \(S\).
Take \(u_{a,k}g_a\) as the column at an input with representative \(g_a\).
Now the relative cost \(C/(\kappa L)\) in the proof of (6) becomes \(C P\log L/(\kappa L)=o(p)\) by (1).
The ball argument has no dependence on the number of colors.

### Remaining scope

The restrictions use a projection of the scalar \(Y\) on the original group.
In particular (4) allows columns chosen independently at different stages, followed by arbitrary right translates, even if the coefficients used to test a rank drop are unbounded.
For \(d_0+P\log L\,d_1=o(P^{1+\beta})\) one essential row already forces a violation of the integral determinant bound in a closed path group.
For a single nonzero \(u_{a,k}\) this applies with one row by taking \(H=G\), provided \(u_{a,k}\) is injective.
The closed path group for that column is conjugate to the one generated by the differences of its support.
Without scalar injectivity of that column, a nonzero kernel would itself contradict integral ranks on torsion-free groups.

The full divisibility allows many extra output rows.
In this regime (8) may give no information, and even in (7) exponential growth or a common nonsofic stabilizer remains possible.
A test of the unrestricted transfer still needs to force such a rank drop on groups satisfying the bound or realize the simultaneous equations.
The tests above do not settle either torsion-free lower bound.

## Current assessment

[Selected decision](#decision-reviewed-synchronized-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:46 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral mass (1), the mixed translates and rank tests, exclusions on cosets, growth (6)–(7) and local fraction (8), all cases and limits including intermediate columns. |
| argument | [Argument](#argument) | Concentration and input count, quantitative costs of prefix columns, trace on the deleted rows, passage to closed path groups, simultaneous translation graphs and peeling of balls. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Specified inputs and groups, divisibility and norm estimates, initial partial isometry, simultaneous splitting and closed path reduction. |
| dependency | [C2008](Yin_C_A2008_v1.md#decision-reviewed-short-intervals) | Integral intermediate matrices with the support and arithmetic bounds of (2)–(4) there, and stage count for the initial array. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Repeated circuit and usage counts, augmentation and bounded multiplicity, and the length of the words. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Bounded degree reductions, signed paths and completion at the inputs. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Last link construction and cost per source. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant lower bound for sofic groups. |
| support | [C1947](Yin_C_A1947_v1.md#a-separate-restriction-on-the-colored-paths) | Earlier comparison at different starting cosets. |

### Decision reviewed-synchronized-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:55 |
| status | proved |
| reason | I accept (1)–(8). The concentration estimate restricts the input only after measuring the full residual. The rank test keeps the actual coset labels, so the short loops in the simultaneous action have conjugate labels at every chosen coordinate. The boundary restriction in (8) and the possibility of a common nonsofic group remain. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral mass (1), the mixed translates and rank tests, exclusions on cosets, growth (6)–(7) and local fraction (8), all cases and limits including intermediate columns. |
| argument | [Argument](#argument) | Concentration and input count, quantitative costs of prefix columns, trace on the deleted rows, passage to closed path groups, simultaneous translation graphs and peeling of balls. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Specified inputs and groups, divisibility and norm estimates, initial partial isometry, simultaneous splitting and closed path reduction. |
| dependency | [C2008](Yin_C_A2008_v1.md#decision-reviewed-short-intervals) | Integral intermediate matrices with the support and arithmetic bounds of (2)–(4) there, and stage count for the initial array. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Repeated circuit and usage counts, augmentation and bounded multiplicity, and the length of the words. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Bounded degree reductions, signed paths and completion at the inputs. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Last link construction and cost per source. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant lower bound for sofic groups. |
| support | [C1947](Yin_C_A1947_v1.md#a-separate-restriction-on-the-colored-paths) | Earlier comparison at different starting cosets. |
| review | [R1990](../audits/reviews/Yin_R_A1990_v1.md#finding) | Isolated verification of the full statement and argument, all scale and stage bounds, the synchronized growth argument, the six dependencies and the comparison. |
