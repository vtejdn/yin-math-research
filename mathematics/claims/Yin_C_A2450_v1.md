---
author: Yin
---

# Finite matched submatrices over the kernel of a quotient with a proper regular cocycle

I obtained this comparison for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 29 December 2026 UTC.
The [cycle closure in C2447](Yin_C_A2447_v1.md#decision-reviewed-finite-cycles) allows a further reduction on certain quotients.
All the finite matrices used below are actual restrictions, with every term between the selected vertices present.
A failure of full rank after the reduction is detected by vectors on finitely many cosets.

## Statement

Let \(\rho:G\to Q\) be a surjection of countable discrete groups, \(N=\ker\rho\).
Suppose \(Q\) admits an affine isometric action on a real Hilbert space
\(\mathcal K=\ell^2(Q;H)\), with \(H\) separable, of the form
\[
           \alpha_q(z)=b_q+R_q z,\qquad
           (R_q z)(y)=z(yq),\qquad
           |\{q:\|b_q\|\le L\}|<\infty\quad(L<\infty).                 \tag{1}
\]
Thus \(b_{pq}=b_p+R_p b_q\).
The action need only be proper in this sense.
For example a free group of finite rank acts this way using the signed paths in its tree, as detailed below.

Use the graph \(X\) of [C2447](Yin_C_A2447_v1.md#statement) over \(Q\) with \(k\) types on each side and a perfect matching on the types.
Choose a section \(\sigma:Q\to G\), with \(\sigma(1)=1\).
Give each term \(e=(i,j,q)\) coefficient \(a_e\in M_l(\mathbb CN)\), using a common size \(l\).
Take the left convolution matrix \(A\) with terms \(a_e\sigma(q)\).
Use the sum of regular traces on the matrix diagonals.
The tests below use the full logarithm \(\ell=\mathrm t\log|\cdot|\) counting a kernel as \(-\infty\), and \(\Phi(t)=\mathrm t\log(I+t|\cdot|^2)\).

Take any nonempty finite set \(S\) of row and column sites in \(X\) admitting a perfect matching on the induced graph.
Write \(m_S\) for the number of columns in \(S\).
Use the whole restriction \(A_S\) over \(N\) with square size \(l m_S\).
For the edge from column \((x,j)\) to row \((y,i)\), \(y=qx\), its term is
\[
                     \sigma(y)^{-1}a_e\sigma(q)\sigma(x).               \tag{2}
\]
Then
\[
 \boxed{\quad \frac1k\Phi_A(t)\ \ge\ \inf_S\frac1{m_S}\Phi_{A_S}(t)
      \quad(t>0),\qquad
      \frac1k\ell(A)\ \ge\ \inf_S\frac1{m_S}\ell(A_S) .\quad}           \tag{3}
\]
Both comparisons hold also with a finite nonnegative combination of tests on each side, using **one** \(S\) for the combination, allowing different coefficients and block sizes.
For the logarithm omit tests of zero weight.

In particular, suppose \(N\) has nonnegative omitted-zero logarithm for every integral square matrix, and the \(a_e\) are integral.
If all the \(A_S\) are injective then \(A\) is injective with nonnegative logarithm.
This works for the identity quotient, where the test is just nonsingularity of ordinary integer matrices.
For one scalar per term there, a negative full logarithm requires a finite induced balanced graph on which the signed products of all its perfect matchings sum to zero.
Here the determinant signs include the permutation signs.

### A stronger form and the lost rank

There is a stationary graph \(D\) on the quotient sites with a jointly stationary perfect matching, common to all these tests for the fixed extension.
Keeping only its edges in \(A\) retains all the corresponding terms over \(N\).
Call the resulting operator \(A_D\), using the expected root trace.
It satisfies all of the following.

1. \(\Phi_A(t)\ge\Phi_{A_D}(t)\) for every \(t>0\).
   Each component of \(D\) is induced in \(X\).
   After contracting these components, the edges of \(X\) outside \(D\), directed from columns to rows, admit no finite directed cycle.
2. There are stationary partitions into finite matched sets inside the components, on extensions of the probability space, such that the expected count of crossing edges **of \(D\)** tends to zero.
   Edges are counted at their row types at the identity.
   The operators obtained by keeping only edges internal to these sets are sums on disjoint sites of the matrices (2).
3. Almost surely \(\ker A_D\) is the closed span of its vectors supported on finitely many quotient sites, each vector inside one component.
   Such vectors can have infinite support within a coset of \(N\).
   If a rank drop from the full column dimension occurs, there is a positive probability of a nonzero such vector.
   Its image under the **original** \(A\) is supported only in strict successors of that component in the directed graph in part 1.

When \(N\) has the sign property above, \(\mathcal P(A_D)\ge0\) for integral data with zero omitted.
Thus \(\mathcal P(A)\ge0\) whenever the ranks of \(A\) and \(A_D\) agree, even in the singular case.
A rank drop need not imply a negative logarithm for \(A\).

## Argument

### Retaining induced components

Use the proof of [C2447](Yin_C_A2447_v1.md#argument) on \(Q\) with two additional closed requirements on the laws.

* Require the comparison for all the tests with coefficients over \(N\).
  The probability action on the space of graphs is pulled back along \(\rho\).
  The matrices upstairs are stationary over \(G\), keeping or deleting every term of a quotient edge together.
  For each test the operator norm is uniformly bounded by summing the norms of the finitely many scalar terms upstairs.
  Diagonal moments are still local on the quotient.
  Every closed walk upstairs projects to a closed walk downstairs.
  Thus in the half-plane comparison of C2447 the scalar phases on these quotient edges still cancel, regardless of the labels in \(N\).
* Require absence of a finite closed walk moving arbitrarily along edges in \(D\) and forward along edges outside \(D\), using at least one of the latter.
  This condition is closed by its finite witnesses and gives precisely the assertion about components in part 1, including absence of loops after contraction.
  It is preserved by keeping the zero edges of any nonnegative field on \(D\) with zero signed sums around walks in \(D\).
  Indeed a new forbidden walk could not use an old deleted edge.
  A walk entirely in the old graph would have strictly positive signed sum.

The full graph is feasible with the lifted matching.
Minimize the retained edge count under these requirements as in C2447, with the original constraints as well.
The additional tests include the same comparison before and after each allowed deletion.
By the preservation and closedness just verified, the limiting laws with fractional perfect matchings in [C2447 (4) and (5)](Yin_C_A2447_v1.md#approximation-in-probability) remain feasible.
The rest of the proof there, including the Gaussian argument and the existence of a jointly stationary perfect matching, therefore gives part 1 and
\[
          \ker d^*=\overline{\operatorname{span}}\{\text{finite cycles in }D\}
                                                                    \tag{4}
\]
almost surely, with \(d\) taking differences on \(D\).

### From (4) to finite parts

For a vertex \(a\) at \(x\in Q\) set \(c_a=b_{x^{-1}}\) and use the same formula \(c_x\) at an untyped group site.
Under right translation by \(s\) all these points change by the same affine transformation \(\alpha_{s^{-1}}\).
On the edge from \(a\) at \(x\) to \(a'\) at \(qx\) the difference is
\[
                        h_e=c_{a'}-c_a=R_{x^{-1}}b_{q^{-1}} .
\]
In this calculation an edge index includes its actual site.
Write \(\langle\cdot\rangle_V,\langle\cdot\rangle_E\) for the expected sums at the identity over vertices and retained edges.

There are stationary \(\mathcal K\)-valued vertex fields \(z_a\) with arbitrarily small
\[
                    \delta^2=\left\langle
                       \|z_{a'}-z_a-h_e\|^2\right\rangle_E .          \tag{5}
\]
Stationarity of a vector here uses \(R_{s^{-1}}\) on right translation by \(s\).
To see this, fix the coordinate \(1\in Q\) in \(\mathcal K\).
The \(H\)-valued edge list \(h_e(1)\) has squared sum over **all** retained edges at most \(\sum_{(i,j,q)}\|b_{q^{-1}}\|^2\), with one summand per listed term.
It integrates to zero on every finite cycle.
By (4) it lies in the closed range span of \(d\) on square summable vertex lists, coordinate by coordinate in \(H\).
Use the approximating potentials
\[
                 (d^*d+\epsilon I)^{-1}d^* h(1)\qquad(\epsilon>0).
\]
Their differences converge in squared sum by spectral calculus.
Do the same at each coordinate \(y\in Q\) to define \(z_a(y)\).
The operations are measurable by polynomial approximation for the bounded difference operator and permute with all translations.
Each list at one fixed \(y\) has bounded total squared norm for fixed \(\epsilon\).
By stationarity the expected sum over all vertices at coordinate \(1\) equals the expected sum at root vertices over all coordinates.
Thus \(z_a\in\mathcal K\) almost surely.
The same exchange on the errors, with bounded convergence at coordinate \(1\), proves (5).

We next construct stationary probability vectors \(\mu_a\) on \(Q\) with
\[
                       \langle\|\mu_{a'}-\mu_a\|_1\rangle_E
                                    \ \longrightarrow\ 0 .           \tag{6}
\]
For \(R\ge1\) use the mixture with weight \(s_a=\min(1,\|z_a\|/R)\) on the first of these two distributions at \(y\):
\[
           \frac{\|z_a(y)\|^2}{\|z_a\|^2},\qquad
       \frac{(R+1-\|c_a-z_a-c_y\|)_+}
            {\sum_{u\in Q}(R+1-\|c_a-z_a-c_u\|)_+}.                  \tag{7}
\]
Ignore components of weight zero.
When the second is used, the denominator is at least one from the coordinate at \(a\).
Its support has size at most \(N_R=|\{q:\|b_q\|\le2R+1\}|\) by (1), since \(\|c_x-c_y\|=\|b_{xy^{-1}}\|\).
Both distributions transform by translation, using the common affine motion for the translated centers \(c_a-z_a\).

On an edge the change of weight is bounded by \(\|z_{a'}-z_a\|/R\).
The change of the first distribution in \(\ell^1\), multiplied by the smaller of its two weights, is at most \(4\|z_{a'}-z_a\|/R\).
Indeed squared coordinate norms of two unit vectors differ in total by at most twice their distance, and normalization costs at most twice the original distance divided by the smaller norm.
If both second distributions occur, their distance is at most \(4N_R\|h_e-z_{a'}+z_a\|\) by the Lipschitz numerator, the union of the supports and normalization.
These bounds, counting the change of weight twice, prove (6) by first taking \(R\) large and then \(\delta\) small in (5).
Here \(\langle\|z_{a'}-z_a\|\rangle_E\) stays bounded since the lists and edge displacements are fixed.

To sample the vectors jointly take independent exponential clocks \(L_y\) of mean one and choose at \(a\) the label minimizing \(L_y/\mu_a(y)\) over positive entries.
For a probability vector \(p\) the chance of winning at \(y\) is \(p_y\) by integrating over that clock and multiplying the survival probabilities of the others.
These probabilities sum to one, so the minimum exists almost surely and is unique.
For two vectors \(p,q\) with \(d_0=\|p-q\|_1/2\), the common winning probability at \(y\) with both entries positive is
\[
    \left(\sum_u\max(p_u/p_y,q_u/q_y)\right)^{-1}
                  \ \ge\ \frac{\min(p_y,q_y)}{1+d_0} .
\]
This follows by the same integration.
Thus the disagreement probability is at most \(2d_0\).
Every label has almost surely finite preimage, since by translation the expected number of vertices choosing \(1\) is \(2k\).

Give each matched pair the label of its row.
Only a set of vertices of vanishing count changes its label by (6).
The degree bound gives a vanishing count of crossing edges also after this change.
Take components within equal labels, obtaining the partitions in part 2.
In particular each part keeps its whole matching and its whole induced subgraph of \(X\).

### Trace comparison and exact kernels

Let \(B_j\) keep only the internal edges of the successive partitions.
Using \(\sigma(x)\) to identify \(\ell^2(N)\) with the space on \(\sigma(x)N\) gives (2) on each part.
The rank of \(A_D-B_j\) tends to zero, since its output is supported at the row sites of crossing edges, of vanishing count, with \(l\) coordinates each.
All operators are uniformly bounded for a fixed test, so convergence in trace \(L^2\) and moment convergence follow.
Ranks converge by subadditivity as well.

For \(t>0\), \(\Phi_{B_j}(t)/k\) is the average of \(\Phi_{A_S}(t)/m_S\) when choosing a column type uniformly at the identity and using its part \(S\).
Indeed the trace at an individual column site on a part is its diagonal trace over \(N\).
This quantity is covariant since right translation of the part lifts to right translation by any representative upstairs and the diagonal is constant on a coset.
Distribute each site's diagonal trace equally to the column sites of its finite part and use stationarity to count the same total at the identity.
This reasoning applies also to spectral projections by bounded Borel functional calculus.
The averaging law is independent of the test.
It gives (3) for \(\Phi\) by passage to the limit and part 1.
For the logarithm subtract \(l\log t\) on both sides at the displayed normalizations, with the appropriate size in each test.
Each normalized difference decreases to twice the corresponding normalized full logarithm, so is bounded below by that limit.
Taking \(t\to\infty\) proves the other comparison.

For part 3 consider \(\ker B_j\) and impose zero input at every column site of a crossing edge of \(D\).
This costs at most \(l\) times the expected count of these columns in trace dimension, which tends to zero.
The resulting subspace lies in \(\ker A_D\) and splits over the finite parts.
The closed span in part 3 is measurable and stationary, by taking kernels on countably many finite sets of quotient sites and closing the sum.
For each finite set the equations on that support have bounded measurable operators and the same operators can impose zero outside one component of \(D\) meeting the set.
Hence the closed span contains subspaces of trace dimension tending to the full kernel dimension.
Faithfulness gives equality almost surely.
Part 1 shows that every other term leaving the specified component goes to a strict successor.

Under the sign hypothesis on \(N\) and integral coefficients, every finite part satisfies
\[
             \Phi_{A_S}(t)\ge\operatorname{rk}(A_S)\log t
\]
by integrating over the strictly positive spectrum.
The averaging argument and convergence of ranks imply the same for \(A_D\).
Subtract its rank times \(\log t\) and pass to infinity to get the omitted-zero sign.
When the ranks agree the same subtraction in part 1 proves the sign for \(A\).
Under the stronger hypothesis of full rank for every part, (3) gives the full sign directly.
The ordinary determinant assertion follows by expansion over the perfect matchings.

### Example of the action

On a free group with a finite free basis use the tree with edges \(x\to gx\) for the positive basis letters \(g\).
Right translations preserve the edge orientations and act freely with one orbit per basis letter.
Use square summable real lists on those edges.
The representation \(R_s\) sends the point mass at an edge to that at its right translate by \(s^{-1}\).
Let \(b_s\) be the signed path from \(1\) to \(s^{-1}\).
Concatenate it with the path from \(s^{-1}\) to \(t^{-1}s^{-1}\) to get \(b_{st}=b_s+R_s b_t\) after cancellations.
The squared norm is word length, verifying (1).
The sign conclusion for an extension with this quotient still requires control of finite restrictions over the kernel.

## Current assessment

[Selected decision](#decision-reviewed-finite-matched-parts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:43 |
| status | open |
| reason | Independent verification is pending for the additional law constraints, the finite partitions and the comparison over the kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common-law finite restrictions, sign, rank loss and exact kernel vectors under (1). |
| argument | [Argument](#argument) | Lifting and induced components, approximating potentials, the two probability distributions, sampling and passage through ranks and logarithms. |
| dependency | [C2447](Yin_C_A2447_v1.md#decision-reviewed-finite-cycles) | Stationary minimization, phase deletion, finite cycle approximation and perfect matching, with additional closed requirements checked here. |

### Decision reviewed-finite-matched-parts

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:48 |
| status | proved |
| reason | I accept the matched partitions and their comparisons, with almost sure kernel generation for each fixed test. The common exponential coupling after (7) is [Angel and Spinka, Section 2.2, Proposition 6, (5) and (6)](../literature/pdf/AS19--arxiv-v2.pdf#page=6), pp. 6–7. I checked this attribution separately. The proof here derives the estimate directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common-law finite restrictions, sign, rank loss and exact kernel vectors under (1). |
| argument | [Argument](#argument) | Lifting and induced components, approximating potentials, the two probability distributions, sampling and passage through ranks and logarithms. |
| dependency | [C2447](Yin_C_A2447_v1.md#decision-reviewed-finite-cycles) | Stationary minimization, phase deletion, finite cycle approximation and perfect matching, with additional closed requirements checked here. |
| review | [R2420](../audits/reviews/Yin_R_A2420_v1.md#finding) | Full comparison, additional constraints on the laws, partitions, rank and kernel conclusions, including the local proof of the coupling estimate. |
