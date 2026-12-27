---
author: Yin
---

# Computing logarithmic loss on separate blocks when the incidence graph is a forest

A matrix supported on an infinite tree can resist every attempt to make its components finite by deleting vertices of small density.
It can nevertheless have a lower bound for its logarithmic determinant obtained from finite minors.
One may even allow cycles within each of a collection of blocks, provided the graph recording which vertices belong to which blocks is a forest.

I obtained the formula below on 27 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
It applies also to **infinite** blocks.
The logarithmic integral is recovered from the logarithms of submatrices of the separate blocks and a bounded nonnegative entropy correction.
At each finite parameter the selected submatrices have finite logarithms, even if the original logarithm diverges.
The limit uses the whole positive spectrum.
The [earlier cutting test](Yin_C_A1645_v1.md#graph-and-determinant) concerns deletion to finite components after determinantal sampling at the exact rank.

## Statement

### Sites and blocks

Use a countable group \(G\) and finitely many column and row types, \(n,m\) respectively.
Take a stationary matrix \(T\) on the sites consisting of one copy of \(G\) per type.
Stationarity means invariance in law under simultaneous right translations, including all specified background data.
The matrix acts from columns to rows, and its entries have a common absolute bound, with at most \(D\) nonzero entries in each row and each column.
All group-ring matrices below use left convolution.
Write \(\mathrm t\) for the expected sum of the diagonals at the identity, using the indicated types, with no division by their number.
The dimension of a subspace is the trace of its stationary orthogonal projection.
Use
\[
  \Phi_T(t)=\mathrm t\log(I+tT^*T),\quad
  r_t=\mathrm t\big(t T^*T(I+tT^*T)^{-1}\big),\quad
  r=\operatorname{rk}T=\lim_{t\to\infty}r_t ,
\]
where rank measures the closed image.
Write \(\mathcal P(T)\) for the summed integral of the logarithm on the strictly positive singular spectrum.

Partition the nonzero entries into nonempty blocks \(b\) as part of the stationary data.
The incidence graph has the sites and the blocks as its two vertex sets.
A site \(v\) is joined to \(b\) once if some entry of \(b\) is incident to \(v\).
Assume first that this incidence graph is a forest.
Write \(T_b\) for the matrix of the entries in \(b\) alone, using its own copies of its incident sites.
There is no bound on the number of sites in a block.
The sum of these matrices on the original sites is \(T\).

Use \(\langle f_v\rangle\) for expectation of the sum over root sites on both sides.
We may sum over all incidences of a site inside these brackets.
The resulting trace for a direct sum over blocks uses a separate coordinate at every incidence.
There are at most \(D\) coordinates per site.
For instance one can number them by the least incident edge in each block using any fixed enumeration of the opposite types and the displacements relative to the site.
Pad missing positions by zero, ignoring them in all selections.

### A sample in each block

Take \(t>0\).
For a matrix \(T\) write
\[
   \epsilon_v=
      \begin{cases}
       ((I+t T^*T)^{-1})_{vv} &\text{at a column},\\
       ((I+t T T^*)^{-1})_{vv} &\text{at a row}.
      \end{cases}
\]
Write \(d_{vb}\) for the same value after removing block \(b\) alone.
In each block use the diagonal matrices \(D_{b,c},D_{b,r}\) of its \(d_{vb}\) on columns and rows.
Set
\[
       B=\bigoplus_b T_b,\qquad
       L=\bigoplus_b \sqrt t\,D_{b,r}^{1/2} T_b D_{b,c}^{1/2}.
\]
Sample a subset of incidences by the determinantal process of the orthogonal projection onto the graph of \(L\), conditionally on the matrix and partition.
Thus the inclusion probability for any finite list of distinct incidences is the corresponding principal minor of the projection.
Keep the **unsampled column incidences** and the **sampled row incidences**.
Write \(E,F\) for those two diagonal projections respectively, \(p_{vb}\) for the conditional probability of keeping incidence \(vb\), and \(h_t\) for the entropy of the graph sample in the sense of [C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix).
Use independent uniform priorities and condition on the background and order there.
Put
\[
        B_t=F B E:E\longrightarrow F,\qquad
        H(x)=-x\log x-(1-x)\log(1-x),
\]
with \(0\log0=0\).
The selected matrix uses the original coefficients, without the weights of \(L\).

The following identities hold with the indicated conditional probabilities.
\[
 \begin{split}
       p_{vb}&=1-\epsilon_v/d_{vb},\qquad
                   \sum_{b\ni v} p_{vb}=1-\epsilon_v,\\
       \mathrm t(E)&=\mathrm t(F)=r_t .
 \end{split}                                                         \tag{1}
\]
The operator \(B_t\) is injective with dense range on its selected spaces and has finite logarithmic integral.
Set
\[
      \mathcal H_t=h_t+
        \left\langle -\epsilon_v\log\epsilon_v+
             \sum_{b\ni v}(1-p_{vb})\log(1-p_{vb})\right\rangle .
\]
Then
\[
 \boxed{
 \begin{aligned}
   \Phi_T(t)-r_t\log t &= 2\mathcal P(B_t)+\mathcal H_t ,\\
    \tfrac12\langle H(\epsilon_v)\rangle
       &\le \mathcal H_t\le (n+m)(D\log2+1/e).
 \end{aligned}}                                                     \tag{2}
\]
As \(t\) increases from one to infinity the first line decreases to \(2\mathcal P(T)\).
In particular
\[
 \inf_{t\ge1}\mathcal P(B_t)
        \le \mathcal P(T)
        \le\inf_{t\ge1}\mathcal P(B_t)+\tfrac12(n+m)(D\log2+1/e).   \tag{3}
\]
This compares both divergence and uniform bounds at fixed sizes and degree.
The calculation needs no assumption on finite group quotients, finite components, integral ranks or coefficients.

The marginals within each block can also be coupled stationarily so that **at most one incidence is kept at each site**.
The logarithm in (2) is unchanged under this coupling, with \(h_t\) still computed by the original determinantal process.
In fact
\[
                   r=\sup_{E',F'} \operatorname{rk}(F' B E'),       \tag{4}
\]
over stationary selections obeying this site restriction, allowing stationary extensions of the probability space.
If all blocks are finite, a selection attains the supremum using nonsingular square minors in every block, with the empty minor allowed.

### Integral entries and the cost of cycles

If \(T\) has integer entries and the blocks are finite, then
\[
                \mathcal P(T)\ge\tfrac14\langle H(\epsilon_v^\infty)\rangle ,
                                                                      \tag{5}
\]
where \(\epsilon_v^\infty\) is the corresponding diagonal of the kernel projection of \(T\) or \(T^*\).
No uniform bound on the sizes of these finite blocks is needed.

Now drop the forest hypothesis, keeping integral entries and a stationary partition into finite blocks.
On the incidences let \(C\) be the orthogonal projection onto the closed span of the signed vectors of all **finite** cycles of the incidence graph, orienting each incidence from site to block.
Let \(\gamma=\mathrm t(C)\) with the incidence trace.
For all \(t>0\),
\[
                \Phi_T(t)\ge(r-\gamma)_+\log(1+t).                  \tag{6}
\]
In fact one can replace \(\gamma\) here by the total density of any stationary deletion of sites after which one has a partition into finite blocks with incidence graph a forest.
Throughout, density counts the expected number of deleted roots, summed over all site types.

There is an application even if this condition holds only **after sampling at the exact rank**.
Take any stationary coupling of the two determinantal selections from the initial and final support projections of an integral matrix \(T\) as in [C1632 (2)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension).
Denote the corresponding entropies by \(h_1,h_2\).
Use the selected matrix in the computation of \(\gamma\) or the deletion density.
Then (6) still holds on the original matrix with its original rank.
If these costs can be made arbitrarily small for that selected matrix, one has
\[
          \mathcal P(T)\ge (h_1+h_2)/2
                     \ge\tfrac14\langle H(\epsilon_v^\infty)\rangle. \tag{7}
\]
This allows nonamenable components of unbounded size even after the deletions.
The general torsion-free questions remain open.

## Argument

### Diagonal inverses

We use the [covariant finite von Neumann algebra and trace of C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths), including on incidence sites.
All matrices, projections and laws below can be taken on the space of the indicated data and the additional selections.
The constructions are measurable by countable matrix entries, approximation of continuous functions by polynomials and monotone limits of spectral projections.
Connectedness and finite cycles are tested by countably many finite paths.
For compressions to individual blocks one can first name a block by any incident edge.
All rules for a named block are independent of its naming.
A common norm bound \(K\) for \(T\), its restrictions to sets of entries and \(B\) is \(D\) times the entry bound, by Cauchy–Schwarz.
In particular \(1/(1+tK^2)\le d_{vb},\epsilon_v\le1\).

On the sum of column and row spaces put
\[
           S=\begin{pmatrix}0&-\sqrt t\,T^*\\\sqrt t\,T&0\end{pmatrix},
                      \qquad M=I+S .
\]
Then \((M^{-1})_{vv}=\epsilon_v\) by block inversion.
Let \(S_b\) use \(T_b\) instead of \(T\), and \(U_b\) include the sites of \(b\) into the original spaces.
Put \(M_{-b}=M-U_b S_b U_b^*\).
The matrices inverted here are identity plus a bounded skew-adjoint operator.

Distinct sites of a block are in distinct components after that block is removed.
Otherwise a path between them off the block gives a second path in the incidence graph in addition to the one through the block.
It follows that
\[
          U_b^* M_{-b}^{-1} U_b=D_b=\operatorname{diag}(d_{vb}).
\]
Using \(M^{-1}=M_{-b}^{-1}-M_{-b}^{-1}U_bS_b U_b^*M^{-1}\) gives
\[
       U_b^* M^{-1}U_b
           =D_b^{1/2}(I+D_b^{1/2}S_bD_b^{1/2})^{-1}D_b^{1/2}.        \tag{8}
\]
The inner inverse is the same construction as \(M^{-1}\) using the corresponding block of \(L\) in place of \(\sqrt t\,T\).
The graph projection is
\[
             \begin{bmatrix}I\\L\end{bmatrix}
                (I+L^*L)^{-1}
                  \begin{bmatrix}I&L^*\end{bmatrix}.
\]
Thus one minus the probability of keeping a column incidence is the diagonal of \((I+L^*L)^{-1}\), and one minus the probability of keeping a row incidence is the diagonal of \((I+LL^*)^{-1}\).
This proves the first equality of (1) by (8).
Moreover the \(v\)-diagonal of \(U_b S_b U_b^* M^{-1}\) is \(p_{vb}\) there.
Indeed \(S_b U_b^* M^{-1}U_b\) is diagonally similar to \(I-(I+D_b^{1/2}S_bD_b^{1/2})^{-1}\).
Summing over \(b\) gives the diagonal of \(I-M^{-1}\), proving the second equality.
Summing separately on each side proves the last assertion of (1) by the equal positive singular laws of \(T\) and \(T^*\).

### Integrating the diagonal identities

Let \(\Phi_L(1)=\mathrm t\log(I+L^* L)\) use the incidence copies.
We claim
\[
     \Phi_T(t)=\Phi_L(1)+
           \left\langle -\log\epsilon_v+
                              \sum_{b\ni v}\log(1-p_{vb})\right\rangle .
                                                                      \tag{9}
\]
Differentiate in \(\log t\), writing a dot for this derivative.
All these operations have common bounds on compact subintervals of \(t>0\).
Indeed the inverse bounds above and the uniform bound on the matrices give uniform differentiated resolvent estimates, including for all removed blocks.
The derivative of the logarithm under a finite trace gives the inverse times the derivative inside the trace by cyclicity and the norm convergent logarithm series after scaling.

The derivative of \(\Phi_T(t)\) is \(r_t\).
For \(L\), the common factor \(\sqrt t\) contributes \(\mathrm t(L^*L(I+L^*L)^{-1})=r_t\) by (1).
The other terms of \(\dot L\) are left and right diagonal multiplications by \(\tfrac12(\log d_{vb})^{\cdot}\) on their respective sides.
For example a real row multiplier \(R/2\) contributes
\(\mathrm t(R L L^*(I+L L^*)^{-1})\) by cyclicity, and the column term uses \(L^*L\).
Thus the derivative of \(\Phi_L(1)\) is
\[
                 r_t+\left\langle\sum_{b\ni v}
                            p_{vb}(\log d_{vb})^{\cdot}\right\rangle .
\]
Since \(\log d_{vb}=\log\epsilon_v-\log(1-p_{vb})\), the excess term cancels the derivative of the brackets in (9).
Indeed at each site their sum reduces to \(-\dot\epsilon_v-\sum_{b\ni v}\dot p_{vb}=0\).
Both sides of (9) tend to zero as \(t\downarrow0\).

### The logarithm of the selected matrix

By [C1632 (1)](Yin_C_A1632_v1.md#projection-sampling) applied to the graph projection, reading a graph vector at the sampled incidences gives an injective map with dense image of logarithmic integral \(-h_t/2\).
Use the adjoint of the restriction in that result.
The graph is isometrically parametrized by
\(\left[\begin{smallmatrix}I\\L\end{smallmatrix}\right](I+L^*L)^{-1/2}\).
Before the last normalizing multiplier, reading those coordinates gives the map
\[
             x\longmapsto ((I-E)x,F L x).
\]
Its logarithmic integral equals \(\frac12(\Phi_L(1)-h_t)\) by [logarithmic multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), identifying the equivalent corners by partial isometries as in [C1632](Yin_C_A1632_v1.md#cost-of-an-injective-contraction).
Subtract \(FL(I-E)x\) from the second coordinate.
This shear has zero logarithm since it is invertible and conjugate to its inverse by a unitary sign change.
The resulting map has identity on the unkept columns and \(F L E:E\to F\) on the kept columns.
Thus the latter map is injective with dense range and has the same finite logarithmic integral.

The two diagonal multipliers of \(B\) commute with the corresponding selections and are boundedly invertible there.
The logarithm contributed by the common factor \(\sqrt t\) is \((r_t/2)\log t\).
Taking the expected logarithms of the two diagonal factors at kept incidences gives
\[
    2\mathcal P(B_t)
       =\Phi_L(1)-h_t-r_t\log t
             -\left\langle\sum_{b\ni v} p_{vb}\log d_{vb}\right\rangle .
                                                                      \tag{10}
\]
Insert (9) and (1) into (10) to obtain the identity in (2).

The upper bound in (2) uses at most \(D(n+m)\) bits at the roots and \(-x\log x\le1/e\).
For the lower bound,
\[
               h_t\ge\tfrac12
                     \left\langle\sum_{b\ni v}H(p_{vb})\right\rangle .
\]
Indeed the compression of the graph projection to the sample has negative trace logarithm \(h_t\) by C1632 (1).
Scalar Jensen on the diagonal of each sampled site and averaging give a lower bound by the sum of \(-p\log p\) over sampling probabilities.
Complement both projection and sample, which preserves the entropy by the conditional bit definition and uses the complementary determinantal law by [C1631](Yin_C_A1631_v1.md#finite-probabilities).
Averaging the two estimates gives the displayed inequality, since \(H\) is invariant under complementation.

Put \(g(p)=(1-p)\log(1-p)-p\log p\).
For any finite probability list \((a_i)\), \(\sum_i g(a_i)\ge0\).
Indeed \(g\) is concave and nonnegative on \([0,1/2]\), with \(g(0)=g(1/2)=0\), and \(g(1-p)=-g(p)\).
If one entry exceeds \(1/2\), the values on the rest sum to at least \(g\) of their sum by concavity from zero.
Use the probability list consisting of \(\epsilon_v\) and the \(p_{vb}\) at one site.
The contribution to the lower bound on \(\mathcal H_t\) there is
\[
         -\epsilon_v\log\epsilon_v+\tfrac12\sum_{b\ni v}g(p_{vb})
                      \ge\tfrac12 H(\epsilon_v).
\]
Finally \(\log(1+t x)-t x(1+t x)^{-1}\log t\) decreases on \(t\ge1\) to \(\log x\) for \(x>0\), and is zero for \(x=0\).
Bound it above at \(t=1\) and use monotone convergence with \(x\) the squared singular value.
This proves the limiting statement and (3), including a limit of minus infinity.

### Simultaneous selections on the original sites

At each block vertex of the incidence forest prescribe the conditional law of its kept incidences just used.
At a site vertex prescribe the categorical law with the same individual probabilities \(p_{vb}\), leaving the site unused with probability \(\epsilon_v\).
These laws on incident bits agree at each common bit by (1).

They can be joined on the forest.
In a tree start at a vertex and use its law, then at each new vertex condition its law on the single bit already determined toward the starting point.
Use conditional independence across the remaining branches.
This prescription has the given one-vertex marginals by induction.
The conditions involve just binary events and can be arbitrary on values of probability zero.
On every finite subtree the law of the incident bits, marginalized as needed, is independent of the starting vertex.
To change the start across an edge, first sample its bit with the common marginal and then use the two conditional laws independently, giving both prescriptions.
For finite lists in a countable tree use the finite subtree spanned by their endpoints.
This gives consistent, measurable probabilities, also for infinite degrees at block vertices.
Take independence between components.
The construction is equivariant since it needs no distinguished root.
Each block restriction has its original marginal law.
Thus the trace law of the selected direct sum, computed on individual blocks, is unchanged, as are its injectivity and density on the selected spaces.
This gives selections in (4) of ranks \(r_t\).

For the reverse inequality take any allowed \(E',F'\).
Let \(T_0\) on the original sites retain an entry of \(b\) only if both its incidences there are kept.
Its positive singular law with the summed trace is that of \(F'BE'\), since the kept incidences identify with distinct sites on each side.
We claim that
\[
                        \Phi_{T_0}(s)\le\Phi_T(s)\quad(s>0).         \tag{11}
\]
Give each incidence an exponent \(a_{vb}\) equal to zero if kept and one otherwise.
Multiply each entry in block \(b\) at row \(v\), column \(w\) by \(z^{a_{vb}+a_{wb}}\).
The resulting stationary matrix \(T(z)\) is polynomial, with \(T(0)=T_0\).
On the unit circle the new phases act by diagonal unitaries on the two sides.
Indeed choose real numbers \(u_v\) on sites and \(c_b\) on blocks with
\[
  u_v+c_b=a_{vb}\quad\text{at rows},\qquad
  u_w-c_b=a_{wb}\quad\text{at columns}.
\]
Choose zero at any first vertex in each tree and solve along its unique paths.
The numbers may be taken integral.
The sum \(u_v+u_w\) is the desired exponent.
These choices only verify equality of the diagonals of the spectral functions on each realization and need no stationary law.

For fixed \(s>0\), \(\Phi_{T(z)}(s)\) is subharmonic.
For \(U=\sqrt s\,T(z)\) and \(D_0=I+U^*U\) the mixed derivative is
\[
       \mathrm t\big(D_0^{-1}(U')^*(I-U D_0^{-1}U^*)U'\big)\ge0
\]
by the same trace differentiation, since \(I-U D_0^{-1}U^*=(I+UU^*)^{-1}\).
The circle mean gives (11).
Division by \(\log s\) and passage to \(s\to\infty\) give the rank bound by bounded convergence.
This proves (4).

If the blocks are finite, the coupled selections at every \(t\) give nonsingular square minors in all the blocks almost surely by injectivity and density.
Take a limit of their conditional laws along \(t\to\infty\), keeping the original background law.
Here are details to handle unbounded finite sizes.
Encode the bits using the padded incidence coordinates and take the background generated by the matrix and partition.
It is countably generated.
For each finite bit pattern take a subsequential weak star limit of its conditional probabilities in the unit ball of \(L^\infty\) of this background, using the same subsequence for the countable list.
This follows by diagonal selection against a countable dense subset of \(L^1\) and extension by the uniform bound.
Positivity, total mass, consistency and covariance persist by testing against background functions, so the limits give a stationary law on the countable bits.
For a specified incidence the event of occupying a forbidden configuration at its site or block is a countable union of finite patterns with background conditions, by finiteness of the blocks.
All these events still have probability zero.
The expected occupied column count at the roots tends to \(r\), so the nonsingular minors give an attaining selection.

### Finite minors and removing cycles

On each finite integral block the nonsingular selected minor has determinant a nonzero integer.
Hence its logarithmic integral in ordinary summed trace is nonnegative.
This holds for the stationary direct sum as well.
Transport each diagonal of the positive and negative logarithms separately in equal shares to all selected columns of its block, as in [C1645](Yin_C_A1645_v1.md#cutting-at-small-cost).
The expected total sent equals the expected total received over root sites by translation invariance.
The negative total received is bounded by the positive one, whose expectation is finite by the norm bound.
Thus \(\mathcal P(B_t)\ge0\), and (5) follows from (2) by bounded convergence of the binary entropy at the resolvent diagonals.

To obtain (6), the projection \(C\) is measurable by taking closed spans of countably many finite vectors and is equivariant by definition.
Use its conditional determinantal process on incidences.
The selected incidence density is \(\gamma\).
For a finite cycle the probability of missing it is the determinant of the compression of \(I-C\) to its incidences, which vanishes because of its cycle vector.
Hence almost surely every finite cycle is hit.
Delete the site of each selected incidence, with total density at most \(\gamma\).
This only removes edges from the incidence graph and can leave isolated sites, which cause no difficulty.

More generally, on deleting sites of total density \(a\), the rank of the resulting matrix \(T'\) is at least \((r-a)_+\).
Indeed restriction on either side costs at most the dimension deleted by the trace dimension formula.
Also \(\Phi_{T'}(t)\le\Phi_T(t)\) by positive order for deletion of rows and passing to the adjoint for deletion of columns.
The positive singular spectra on the two sides agree including their trace multiplicities.
When \(T'\) admits the indicated finite blocks, (5) gives \(\mathcal P(T')\ge0\).
On its positive singular spectrum Jensen's inequality for the convex function \(x\mapsto\log(1+t e^{2x})\) of the logarithmic singular value gives
\[
           \Phi_{T'}(t)\ge\operatorname{rk}(T')\log(1+t).
\]
The bound at rank zero is immediate.
This proves (6).

In the last application the sampled matrix of [C1632 (2)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension) has rank \(r\), and its regularized logarithm is at most \(\Phi_T(t)\) by the same restriction argument.
Apply (6) to that matrix.
When the costs tend to zero the sampled matrix itself satisfies the lower bound \(r\log(1+t)\) for every \(t\).
Subtract \(r\log t\) and decrease \(1/t\) to zero on its positive squared singular spectrum.
This gives nonnegative omitted logarithm.
Now use the exact entropy cost of C1632 (2) and the two binary entropy estimates in C1645 to obtain (7).

For an example take the scalar \(1+a+b\) over the free group on \(a,b\).
Its graph has three neighbors per vertex and no cycles.
Indeed a nonbacktracking circuit would give a trivial alternating product of the labels and their inverses with no adjacent equal labels in the cyclic list.
Removing identity labels cannot produce adjacent inverse letters since one intervening identity leaves two equal exponents and two consecutive identities were prohibited.
Use each entry as its own block for (5).
In contrast, making all components finite by stationary vertex deletion requires positive density.
If the deleted density is \(d\), the remaining edge density is at least \(3-3d\).
In finite trees it is at most the remaining vertex density \(2-d\), by distributing edge counts over their components.
Hence \(d\ge1/2\).
This example separates the two cutting conditions, without any assertion of a new determinant bound for free groups.

For unrestricted inputs, (3) still leaves the need to bound the selected logarithms on infinite blocks when one cannot remove the incidence cycles at small cost with finite blocks.
Allowing the entire matrix as one block by itself gives no such estimate.

## Current assessment

[Selected decision](#decision-reviewed-incidence-forest)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:35 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact identity with bounded entropy (1)–(3) for arbitrary blocks, stationary coupling and rank (4) with finite block attainment, integral lower bounds (5)–(7) and the distinction from finite component cuts. |
| argument | [Argument](#argument) | Schur inversion, trace integration, graph sampling and multiplicativity, entropy estimates, the stationary coupling, polynomial comparison, cycle removal and the example. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Covariant fields with the finite expected trace, trace dimensions and transport on site sets. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinantal measures and their finite inclusion and complementary pattern probabilities, and the entropy convention. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction with finite logarithmic integral equal to minus half the entropy, multiplicative corners, and exact-rank sampling on both sides. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity on the identified finite corners, here for bounded injective maps with dense range. |
| dependency | [C1645](Yin_C_A1645_v1.md#decision-reviewed-graph-cuts) | Finite integral blocks via transport, the entropy comparison with root diagonals, and the earlier cut hypothesis for comparison. |

### Decision reviewed-incidence-forest

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:41 |
| status | proved |
| reason | I accept (1)–(7) including infinite blocks at the stated scopes. R2071 checked the arguments and selected inputs in isolation. I checked the earlier coverage of C1414, C1631, C1632 and C1645 in R1372, R1591, R1592 and R1605. The formula requires a separate estimate for infinite blocks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact identity with bounded entropy (1)–(3) for arbitrary blocks, stationary coupling and rank (4) with finite block attainment, integral lower bounds (5)–(7) and the distinction from finite component cuts. |
| argument | [Argument](#argument) | Schur inversion, trace integration, graph sampling and multiplicativity, entropy estimates, the stationary coupling, polynomial comparison, cycle removal and the example. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Covariant fields with the finite expected trace, trace dimensions and transport on site sets. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinantal measures and their finite inclusion and complementary pattern probabilities, and the entropy convention. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction with finite logarithmic integral equal to minus half the entropy, multiplicative corners, and exact-rank sampling on both sides. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity on the identified finite corners, here for bounded injective maps with dense range. |
| dependency | [C1645](Yin_C_A1645_v1.md#decision-reviewed-graph-cuts) | Finite integral blocks via transport, the entropy comparison with root diagonals, and the earlier cut hypothesis for comparison. |
| review | [R2071](../audits/reviews/Yin_R_A2071_v1.md#finding) | Independent verification of the graph sample, entropy identity, coupling, cycle deletions and the finite-component comparison, with the direct applications checked against the selected inputs. |
