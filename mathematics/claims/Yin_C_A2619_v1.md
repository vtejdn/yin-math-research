---
author: Yin
---

# Two geometric sums for a clock and commuting comparisons for the full circuit

On 30 December 2026 UTC a strategy delegate for Yin tested the torsion-free construction for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I checked the clock, the two lists, the common abelian normal subgroup and the final dimension comparison.
The construction removes both first-return calculations of [C2570 (2)](Yin_C_A2570_v1.md#why-the-combined-shifts-work), their four tests and the binary word indexing the times.
Between two time marks the propagation uses geometric sums of genuine group elements.
A comparison of two commuting circle coordinates supplies both the time marks and the address bits.
All translates of these comparisons commute, and no inverse in the realization has a spectral comparison in its argument.
The ordered product of the actual instructions still uses a finite system with a cut at the last time.
The comparison itself remains outside the rational group ring.

## Statement

Use left convolution of discrete groups, regular trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and \(b_X(u)=\mathrm t\mathbf1_{(0,u]}(|X|)\).
All inverses in the construction are actual affiliated inverses.
For distinct basis elements \(x,y\) of a free abelian lamp group write
\[
        r(x,y)=\mathbf1_{(0,\infty)}(x+x^{-1}-y-y^{-1}).
\]
It is a projection of trace \(1/2\) by exchangeability and the absence of ties.
It cannot have finite group support since its Fourier support is in the two-generator abelian subgroup and a continuous projection on its connected dual torus is constant.
For every sufficiently large \(P=2^l\) with \(l\) a multiple of \(2000\) there is a finitely generated torsion-free group with a free abelian normal subgroup and a bounded injective selfadjoint matrix \(Y\) on the group, with
\[
 b_Y(e^{-cP})\ \ge\ c' P^{-1+9\cdot10^{-10}}(1+\log P)^{-12}
\]
for fixed \(c,c'>0\).
The counts use the regular trace before any conditional expectation.
A **fixed** matrix of integral linear combinations of ordinary group labels and comparisons \(r(x,y)\) suffices, taking different labels at different scales.
All the pairs use basis elements of the abelian normal subgroup, whose basis the group permutes.
The construction can make each comparison used a conjugate of a single comparison.
All their group conjugates commute.
The norm of \(Y\) is uniformly bounded.
The omitted-zero logarithmic determinant is unbounded below, since the positive part is bounded and the count multiplied by \(cP\) diverges.

The clock identities (1)–(3) below hold for every \(m\ge2\).
They use only the displayed comparisons and geometric sums of actual group elements.
In particular no comparison occurs inside an inverse.
The final restrictions on a group word or on a common rational expression concern realizing two specified readings, without a conclusion from a small final residual alone.
The comparison is still essential to the proof, and \(Y\) does not give an integral counterexample.

## Argument

### Reading the position by two finite sums

Take \(m\ge2\) and a free abelian group on \(v,x_i,y_i\), with \(i\) modulo \(m\).
In a semidirect product by \(\mathbb Z^2\) take generators \(V,S\) fixing \(v\).
Conjugation by \(V\) sends \(x_i,y_i\) to \(x_{i+1},y_{i-1}\), respectively.
Conjugation by \(S\) fixes \(x_i\) and sends \(y_i\) to \(y_{i+1}\).
Put \(q_i=r(x_i,v)\), \(p_i=r(y_i,v)\), \(q=q_0\) and \(p=p_0\).
Write \(\Pi_j\) for the event that the only marked \(x\) position is zero and the only marked \(y\) position is \(j\), and \(\Pi=\sum_j\Pi_j\).
These events are used in the verification.
Conjugation by \(S\) takes \(\Pi_j\) to \(\Pi_{j+1}\).
Conditionally on \(v\), all the marks are independent with the same probability \(\theta\).
The upper tail probability at a sample from the continuous cosine law is uniform on \([0,1]\), so
\[
        \tau(\Pi_j)=\int_0^1\theta^2(1-\theta)^{2m-2}\,d\theta
              =\frac{2}{(2m-1)(2m)(2m+1)} .                       \tag{1}
\]
This common threshold permits a clock of length polynomial in the address length.
Independent fair marks at all \(2m\) positions would cost \(2^{-2m}\) for the same pattern.

For any group element \(a\) in a separate data factor put
\[
   L(g)=(1-g^m)(1-g)^{-1},\qquad
   W(a)=q L(V)^* p L(Va),\qquad D=W(1)-1 .                           \tag{2}
\]
Here \(g=V,Va\) have infinite order, so the inverse exists by the circle law.
The whole \(L(g)\) equals \(\sum_{l=0}^{m-1}g^l\).
It takes a fixed number of equations since \(V^m,(Va)^m\) are genuine group labels.
For each \(0\le j<m\),
\[
                        W(a)\Pi_j=a^j\Pi_j,\qquad
                        \pi_{\ker D}=\Pi .                         \tag{3}
\]
Indeed \(V^l\Pi_j V^{-l}\) has its two marks at \(l\) and \(j-l\) respectively, with positions taken modulo \(m\).
Thus on \(\Pi_j\) only the term \(l=j\) reaches \(p\).
In the backward sum only \(V^{-j}\) then reaches \(q\), and the shifts cancel.
To apply \(a^{-j}\) on this same input use \(W(a^{-1})\).
There is no assertion that \(W(a)^*\) preserves the input.

For the kernel in (3) work first in the subgroup of the lamps and \(V\).
Use the \(m\) coset representatives \(V^l\) over the direct product of the lamps and \(\langle V^m\rangle\), as in [C134](Yin_C_A0134_v1.md#finite-coset-matrices).
Fourier transformation gives diagonal \(q,p\) with the rotated bits as entries, and a cyclic matrix \(V\) with independent Haar wrap \(w\).
For fixed lamp values, \(D\) is a Laurent polynomial matrix in \(w\).
At \(w=1\), \(L(V)\) is the all-ones matrix.
Consequently \(q L(V)^*p L(V)\) has rank at most one with trace \(n_q n_p\), where \(n_q,n_p\) count the marked sites in the two arrays.
If \(n_q n_p\ne1\), then \(D\) is invertible there, hence invertible almost everywhere in \(w\).
If both counts are one, \(D\xi=0\) forces \(q\xi=\xi\), which places \(\xi\) in \(\Pi\).
The first identity already gives the converse.
Right coset decomposition preserves this kernel calculation on the whole group.

### Group labels at the different times

Let \(J\) contain the data letters required by the instructions.
For a list \(g_j\in J\) first take \(J\times F(a,b)\).
The elements \(c_j=a^j b a^{-j}\) freely generate by collecting consecutive equal indices, and the same holds for \(g_jc_j\) by projection to the free factor.
Adjoin a stable letter \(h\) with \(h c_j h^{-1}=g_jc_j\), as in [C482 (6)](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses).
Use the same \(a,b\) and separate stable letters for finitely many lists, obtaining \(H\).
In the direct product with the clock use
\[
           h W(a)bW(a^{-1})h^{-1}W(a)b^{-1}W(a^{-1}) .
\]
It acts by \(g_j\) on \(\Pi_j\) by (3).
Use an inverse list for inverse labels.
An indicator is obtained by reading \(z\) on the chosen times and the identity elsewhere, subtracting the identity and multiplying on the right by \((z-1)^{-1}\), for an infinite-order letter \(z\in J\).
Thus only the one guard \(D\) on each input coordinate is needed.
The [two moving coordinates in C735 (7)–(8)](Yin_C_A0735_v1.md#ordered-products-and-varying-lists) use a cut inside an inverse to read a conjugate.
Here both sums in (2) are independent of the marks.

### Putting all comparisons in one abelian normal subgroup

Start with the injective circuits \(X\) on torsion-free groups \(G\) in [C1114 (2)](Yin_C_A1114_v1.md#effective-small-spaces) at \(P=2^l\) for sufficiently large multiples \(l\) of \(2000\).
Use the bounds \(b_X(2^{-P/4})\ge n\), \(N=2k+3s_X\le nP^{1-9\cdot10^{-10}}\), \(\log n=O((1+\log P)^2)\) of the effective choice there.
Take \(d=\max(1,\lceil\log_2 N\rceil)\), \(M=2^d\), and the injective padded \(M\)-square \(A'\) of [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column), so \(b_{A'}(u)\ge b_X(u)\).

Use \(d\) independent pairs of free abelian lamp coordinates indexed by \(I_0=\{0,\ldots,d-1\}\times\{0,1\}\).
Let \(r_i\) compare the two coordinates of pair \(i\).
For the action use \(K=\mathbb Z^d\rtimes\mathbb Z\), with the last generator rotating the pairs and the generators \(f_i\) of the first factor exchanging the two coordinates in their respective pairs.
Ties have trace zero.
Thus each bit is fair and \(f_i r_i f_i^{-1}=1-r_i\).
As in [C2309 v2 (3)](Yin_C_A2309_v2.md#independent-bits-and-a-common-corner), the operators
\[
                    F_i=f_i r_i+r_i f_i^{-1}
\]
are commuting selfadjoint involutions flipping the respective bits.
Indeed the first summand has initial projection \(r_i\) and final projection \(1-r_i\), and the second is its adjoint.
Writing \(r_*\) for the all-zero pattern and \(F^u=\prod_iF_i^{u_i}\) for a bit string \(u\), the \(F^u r_* F^w\) are matrix units with diagonal trace \(1/M\).
Indeed a nonempty flip takes \(r_*\) to an orthogonal pattern and all patterns occur exactly once.
In direct product with \(G\) this gives a copy \(\Phi\) of \(M_M(\mathcal N(G))\) with trace multiplied by \(1/M\).
No similarity cutoff is needed.

Make the first list extensions of [C491 (3)](Yin_C_A0491_v1.md#a-sequence-of-instructions) over \(G\times\langle z\rangle\) with \(z\) a new infinite cyclic generator fixed under conjugation by the stable letters.
In detail, for address \(u\) use the positive binary word \(w_u\) of length \(d\) in two free letters and the conjugate \(w_u x w_u^{-1}\) of a third free letter.
Use these conjugates in place of \(c_j\) in the list construction, with each stable letter also fixing \(z\), justified by C482 (6) with common subgroup \(\langle z\rangle\).
The words in this first list will be read by the address bits.
Take their group in direct product with \(K\) to form \(J\).
The first list letters act trivially on \(I_0\).
The second list group \(H\) need not act on \(I_0\) in a compatible way.
Instead take \(I=H\times_J I_0\), the quotient of \(H\times I_0\) by \((h t,i)\sim(h,t i)\) for \(t\in J\).
Left multiplication on the first coordinate acts on \(I\) and the copy \([1,I_0]\) embeds with its original \(J\)-action.
Use \(\mathbb Z^{(I)}\rtimes H\) as data factor.
Its subgroup generated by \(J\) and the original lamps has exactly the required semidirect product law.
Thus the first list letters commute with the original address lamps, while the evaluated second lists can move them.
In every list argument the clock stays a separate direct factor.
All these groups are torsion-free by projection to the acting groups and by [HNN normal form](Yin_C_A0377_v3.md#normal-form-source).
The construction uses finitely many orbits of lamps at each scale, with a finitely generated acting group.

All lamp coordinates together form a free abelian normal subgroup, and all translates of all comparisons commute.
To arrange the conjugacy in the statement, use the free product of the acting group with a free group on finitely many extra letters, each acting by a permutation sending a reference ordered pair to one of the pairs used in the fixed formulas.
This embeds the previous semidirect product and makes every comparison used a conjugate of one \(r(x,y)\).

### The ordered product and its actual positive trace

Use the three registers per color, five colors and \(2d-1\) routing layers of C491 with these exact flips and address projections.
The address list words and their inverses are applied one letter per step.
The signed diagonal and each subsequent layer use the factor \(h_z=(z-1)/2\) of C491.
This gives \(m=O((d+1)^2)\) instructions after padding, with \(m\ge2\).
For the inclusion \(e\) of the first register their matrices satisfy
\[
          \sum_{\nu=1}^5 e^*R_{m-1,\nu}\cdots R_{0,\nu}e
                         =h_z^{2d}\Phi(A') .                       \tag{4}
\]
Indeed select the next binary letter or its inverse by one bit, that is, use \(a_0 r_i+a_1(1-r_i)\) or the formula with the inverse letters, with a consistent bit order.
These letters commute with the bits.
The first list then supplies arbitrary group elements on individual addresses, and reading \(z\) or the identity, subtracting one and dividing by two supplies each indicator times \(h_z\).
This gives the signed diagonal by taking the difference of the two scaled sign choices after the unsigned list, using zeros for absent edges in the sign choices.
A routing layer sends \(u\) to \(h_z u+(F_i-1)v\) with \(v\) the scaled indicator of the selected pairs applied to \(u\).
The selection is constant on the pairs.
This is the actual matrix permutation times \(h_z\).
Use the other two registers for the copies and zero them after each diagonal or layer as in C491.
There are \(2d\) scaled operations including the diagonal and each takes \(O(d+1)\) steps.
Since each step uses a fixed finite set of formulas with group parameters, use the second lists to supply every varying parameter and every choice of formula, forming \(R_\nu\) acting by \(R_{j,\nu}\) on \(\Pi_j\).
In particular a variable address position uses a list for a rotation power and a list for its inverse around the fixed first bit or flip.
Use a list indicator \(P_*\) for time zero and set \(Q_*=S^{-1}P_* S\).
On \(\Pi\) they select the first and last times, respectively.

With \(e=(1,0,0)^{\mathsf T}\), use the matrix of [C491 (6)](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) with shift \(S\), length \(m\), instructions \(R_\nu\), selectors \(P_*,Q_*\) and top left entry \(1-P_*\) as in [C1114 (3)](Yin_C_A1114_v1.md#an-injective-template).
Explicitly take
\[
 \begin{pmatrix}
 1-P_* & (e^* S^{-m} S Q_* R_\nu)_{\nu=1}^5\\
 (P_*e)_{\nu=1}^5 & \displaystyle\bigoplus_{\nu=1}^5(I-S R_\nu(I-Q_*))
 \end{pmatrix}.
\]
The two off-diagonal arrays are a block row and a block column.
Append the row \(D\) on each of its sixteen input coordinates.
The kernel is zero since (3) forces every coordinate into \(\Pi\), and all evaluated operators preserve \(\Pi\).
There the lower system has a nilpotent shift cut at the last time.
Solving it leaves the identity at noninitial times and the negative of (4) at time zero since \(S^{-m}\) cancels the last displacement.
The latter is injective by the embedding of \(A'\) and the infinite order of \(z\).
The selected inputs are preserved by the evaluated instructions.
This uses \(W(a^{-1})\) and separately supplied inverse labels, so it does not require the adjoints of the second lists to preserve \(\Pi\).

Write this rectangular stack as bounded linear equations \(B\) with separate auxiliary variables for the intermediate results, as in [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
Use a separate equation for each comparison.
The only inverse arguments are \(1-g\) in (2), their adjoints and \(z-1\).
All have zero kernel and full logarithm zero by the circle law.
The auxiliary solve is unique in the affiliated algebra, so \(B\) is injective.
Clear denominators by a fixed scalar.
The system has a fixed form because one can sum all the finitely many instruction types multiplied by their time selectors, giving unused parameters identity values.
All powers occurring as labels in (2) and the final power \(S^{-m}\) are single group elements.
The row and column counts, total absolute integer coefficient sum counting comparisons as single letters, and norm of \(B\) are bounded independently of \(P\).
Split any products of labels and comparisons into separate intermediate equations so the entries are integral linear combinations as in the statement.

Start with the small space of \(\Phi(A')\) through \(2^{-P/4}\) on \(\Pi_0\).
Solve the lower system and lift to the auxiliary variables.
The original coordinate remains, and the only residual is bounded by \(C2^{-P/4}\) times its norm by (4).
For an unbounded auxiliary solve intersect the starting space with a spectral cutoff on the column of lifts.
The lost trace tends to zero as the cutoff increases, and the bounded graph retains the dimension by its coordinate inverse.
Put \(Y=\left(\begin{smallmatrix}1&B\\ B^*&0\end{smallmatrix}\right)\), using the identity on the output space.
It is injective since its kernel reduces to that of \(B^*B\).
On a lifted column \(w\), the input \((-Bw,w)\) leaves just the residual \(-B^*Bw\) in the second coordinate, losing at most another fixed norm factor.
Thus by the [spectral dimension comparison](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), for some fixed \(c,c'>0\),
\[
 b_Y(e^{-cP})\ \ge\
       \frac{2n}{M(2m-1)(2m)(2m+1)}
       \ \ge\ c' P^{-1+9\cdot10^{-10}}(1+\log P)^{-12}.             \tag{5}
\]
Here \(M\le2N\) and \(d=O((1+\log P)^2)\).
The product of depth and trace diverges.

### Where a group word still fails

For actual group elements \(V,C\) the expression \(V^{-m}(VC)^m\) is the ordered product of the conjugates \(V^{-i}CV^i\), \(i=m-1,\ldots,0\), with later factors on the left.
It is one group element.
It cannot implement (3) for nontrivial \(a\) at both \(j=0,1\).
Indeed a difference of two distinct group labels has zero kernel on every torsion-free group by the Haar law of their quotient.
At tolerance \(\epsilon<1\) it has singular trace at most \(\epsilon\) through \(\epsilon\) by the sine chord bound.
Thus even an arbitrary group word has insufficient accuracy on two such inputs of trace much larger than \(\epsilon\).
This argument allows changes of the ambient group and presumes the two input and output identifications in (3).
It gives no obstruction when the encoding changes those identifications.

An exact scalar rational reader on both inputs would already give nonintegral nullity by [C573](Yin_C_A0573_v1.md#applications-to-labels).
At the approximate level, let \(a\ne1\) be in a torsion-free group, let \(s>0\) and suppose a fixed scalar expression \(R\) over the rational group ring using regular operations satisfies \(\|(R-a^j)\pi_j\|\le e^{-s}\) on two projections of trace at least \(\alpha>e^{-s}\) for \(j=0,1\).
Neither difference can vanish identically, since the other would be a difference of distinct group elements contradicting the preceding estimate.
For these regular operations use the rational graph equations in C516 (3) and clear the denominators.
Assume all integral group-ring matrices on the chosen group have integer rank.
Then the same graph dimension subtraction gives zero kernel for both differences, and [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) gives positive singular trace at least \(\alpha\) through \(e^{-s}\) on a fixed integral template after padding.
The positive logarithmic part is bounded by the fixed order and coefficient sum, while the negative part is at least \(s\alpha\).
Hence \(s\alpha\rightarrow\infty\) already violates the uniform bound in that case.
This explains why the remaining comparisons cannot simply be treated as available rational selectors.

The first unresolved step is to realize the coupled expressions \(qL(V)^*pL(Va)\) and the address comparisons by bounded integral equations with sufficient accuracy on the lifted small space, or to transfer the final residual without separately approximating these outputs.
Formula (2) permits testing the clock and the list formulas together without an inverse depending on a marker.

## Current assessment

[Selected decision](#decision-reviewed-geometric-clock)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:10 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform measured circuit with commuting translates of one comparison, count at the prescribed depths, finite clock and two-input restrictions. |
| argument | [Argument](#argument) | The two sums and the kernel, both list constructions, the induced action, the cut instruction system, the lifted subspaces and the rank argument. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Regular coset matrices for the clock. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective circuits in (2) and the upper left entry of (3). |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Gate and copy reduction, color matchings, binary routing and the first stable letters. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Ordered instructions (3), count of steps and the five parallel blocks in (6). |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Normal form used for the embeddings and torsion-freeness. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension comparison on singular spectral subspaces. |
| dependency | [C573](Yin_C_A0573_v1.md#decision-reviewed-fourier-loss) | Rank obstruction for an exact scalar graph with two distinct labels. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed rational graph equations and bound (1) with integral coefficients. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Pattern for the auxiliary equations, verified here for the actual inverses. |
| support | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | The flip in (3), checked here with an entire bit pair. |
| support | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | Earlier method of obtaining a time coordinate. |
| support | [C2570](Yin_C_A2570_v1.md#decision-reviewed-central-average) | Earlier measured system with two first returns. |

### Decision reviewed-geometric-clock

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:15 |
| status | proved |
| reason | The two sums give the specified action and the exact clock kernel. The induced permutation action, both lists, the lifted dimension and the two-input restrictions have the stated scope. The comparisons still have infinite support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The uniform measured circuit with commuting translates of one comparison, count at the prescribed depths, finite clock and two-input restrictions. |
| argument | [Argument](#argument) | The two sums and the kernel, both list constructions, the induced action, the cut instruction system, the lifted subspaces and the rank argument. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Regular coset matrices for the clock. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective circuits in (2) and the upper left entry of (3). |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Gate and copy reduction, color matchings, binary routing and the first stable letters. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Ordered instructions (3), count of steps and the five parallel blocks in (6). |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Normal form used for the embeddings and torsion-freeness. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension comparison on singular spectral subspaces. |
| dependency | [C573](Yin_C_A0573_v1.md#decision-reviewed-fourier-loss) | Rank obstruction for an exact scalar graph with two distinct labels. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed rational graph equations and bound (1) with integral coefficients. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Pattern for the auxiliary equations, verified here for the actual inverses. |
| support | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | The flip in (3), checked here with an entire bit pair. |
| support | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | Earlier method of obtaining a time coordinate. |
| support | [C2570](Yin_C_A2570_v1.md#decision-reviewed-central-average) | Earlier measured system with two first returns. |
| review | [R2600](../audits/reviews/Yin_R_A2600_v1.md#finding) | Isolated independent review of the complete construction and both restrictions, including the direct use of the circuit and list results. |
