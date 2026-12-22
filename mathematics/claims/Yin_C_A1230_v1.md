---
author: Yin
---
# Unique extension of states across lamplighter cell projections

A projection outside the division closure can be forced by all the states of a finitely generated algebra inside that closure.
For the binary lamplighter, the extra generator that makes this possible sends a point mass at a marked edge to the constant vector on its cell.
Its squared norm on that input is the cell length.
This controls the error when a state is tested on just the short cells.

I developed this project deduction for Yin on 22 December 2026 UTC, applying the [marked spectrum](../tasks/Yin_T_A0009_v2.md#contract) to the [finite-rank question](../tasks/Yin_T_A0003_v3.md#contract).
The [lamplighter example in C1197](Yin_C_A1197_v1.md#all-the-interior-rational-atoms) starts with the entire bounded part of the division closure and adjoins inverses at a spectral gap.
Here we adjoin the projection itself to a fixed finitely generated algebra containing an unbounded operator.

## Statement

Let \(\Gamma=C_2\wr\mathbb Z\), \(A=\mathbb C\Gamma\), \(M=\mathcal N(\Gamma)\), and let \(D_\Gamma,R_\Gamma\) be the division and star-regular closures of \(A\) in \(L^0(M)\) for the group trace.
All algebras below are actual unital complex star algebras, with affiliated sums and products taken by closure.
Use the [binary edge model](Yin_C_A0177_v1.md#statement) with the forward height shift \(S\), the edge bit projection \(b\) and the projection \(e\) onto starts of cells, where zero changes to one.
The edges from one start up to but excluding the next form a word \(1^n0^m\) with \(n,m\ge1\).
Set
\[
 V=(1-(1-e)S)^{-1}e,\qquad
 d=e(V^*V+1-e)^{-1}e,\qquad B_0=A[V,V^*,d]\subset D_\Gamma .
\]
For \(T\subseteq\mathbb N_{>0}^2\), let \(c_T\in M\) be the indicator of starts whose cell has type \((n,m)\in T\).
For any family \(\mathscr T\) of such sets form
\[
                       C=B_0[c_T:T\in\mathscr T].
\]
The following assertions hold with no restriction on the size of the family.

1. Restriction from \(C\) to \(B_0\) is an affine homeomorphism of the spaces of algebraic states, positive on squares and normalized at one, with pointwise convergence.
   It also identifies the tracial states.
   Each state on \(A\) has at most one extension to \(C\).
   The group trace has a faithful tracial extension whose GNS action of \(V\) is unbounded.
2. A state of \(B_0\) has bounded GNS action for each element if and only if its extension does.
   Restriction gives an affine homeomorphism of the **bounded** [quadratic bilateral valuations](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum), with their pointwise topologies.
   The assertion for arbitrary states in part 1 does not require uniqueness of an unbounded valuation above its state.
3. For \(r\in\mathbb Q\cap(0,1)\) let \(T_r=\{(n,m):m/(n+m)=r\}\) and \(p_r=\mathbf1_{\{r\}}(H)\) for the [contraction \(H\) of C177](Yin_C_A0177_v1.md#statement).
   Then
   \[
        B_0[c_{T_r}]=B_0[p_r]\subset R_\Gamma,\qquad
        c_{T_r},p_r\notin D_\Gamma .
   \]
   In particular the two algebras in part 1 can both be finitely generated and differ by adjoining one projection.
   The same restriction results apply when all \(p_r\) are adjoined together.
   For each \(p_r\) the [unrestricted finite-rank equation](../tasks/Yin_T_A0003_v3.md#contract) holds and the greatest upper limit of the [contraction probability](Yin_C_A0174_v1.md#statement) for a lift of its graph symmetry is \(1/2\).

The example uses a group with torsion.
For general \(T\) the state assertion makes no assumption that \(c_T\) belongs to \(R_\Gamma\).

## Argument

### Operators on finite cells

In the [Fourier representation of the lamps](Yin_C_A0138_v1.md#finite-height-relations-at-a-periodic-configuration) the coefficients in \(A\) are finite sums of shifts with locally constant multipliers on the binary full shift.
The measure is the product of fair bit laws.
Work on configurations with starts unbounded in both directions, a conull set by [C177](Yin_C_A0177_v1.md#the-edge-projection-on-one-cell).
On a cell of length \(\ell=n+m\), the operator \((1-e)S\) is the forward shift killed at the last edge.
Thus \(1-(1-e)S\) is an affiliated unit with inverse the finite geometric sum on each cell, as in [C379 v1](Yin_C_A0379_v1.md#two-way-endpoint-recovery).
The column of \(V\) at the start consists of ones on that cell and zeros elsewhere, and all other columns in the cell vanish.
Hence \(V^*V\) and \(d\) are diagonal with values \(\ell\) and \(1/\ell\) at starts and zero elsewhere.
This proves the asserted inclusion of \(B_0\), which is finitely generated since \(\Gamma\) is.

Every word in these generators and the \(c_T\) moves an input in one cell into cells at a bounded distance in the sequence of cells.
Indeed \(V,V^*,d,c_T\) preserve each cell and a shift by \(j\) crosses at most \(|j|\) boundaries.
Such a word and its adjoint act on finite height columns by finite matrix operations.
To check that these calculations test equality in the affiliated ring, fix an input height and a configuration as above.
A finite bit window fixes all the cells visited in the computation, including the local coefficients and the lengths needed to decide the indicated memberships in \(T\).
On its cylinder every square-integrable multiple of the input basis vector supported there belongs to the domain of the computation and has the displayed fiberwise output.
This follows successively from the finite cell inverses and their adjoints.
A nonzero output occurs on a cylinder of positive measure.
Conversely these test vectors span a dense subspace, since the windows for each height give a countable cover up to a null set.
A closed affiliated operator vanishing there is zero.

### Control of long cells in every representation

For \(N\ge1\) write
\[
 E_N=c_{\{(n,m):n+m\le N\}},\qquad q_N=e-E_N,\qquad c_{T,N}=c_T E_N .
\]
All three are finite cylinder functions in \(A\).
Use the [algebraic GNS construction](Yin_C_A1068_v1.md#quadratic-observation) of a state of \(B_0\) or \(C\), with representation \(\rho\), cyclic vector \(\Omega\) and invariant dense domain \(\mathcal D\).
We omit \(\rho\) on this domain.
A selfadjoint idempotent acts contractively and extends to an orthogonal projection, and a unitary extends to a Hilbert space unitary.

The projections \(S^i q_N S^{-i}\) for \(0\le i<N\) are orthogonal since the \(N\) edges beginning at each selected start lie in its own cell.
They satisfy
\[
              (S^i q_N S^{-i})V=S^i q_N,\qquad
              N\|q_N\xi\|^2\le\|V\xi\|^2\quad(\xi\in\mathcal D).
                                                                    \tag{1}
\]
The inequality follows by summing the squared norms of the projected vectors.
Thus \(E_N\to e\) strongly, first on the domain and then everywhere by contractivity.
In a representation of \(C\) we also have \(c_{T,N}\to c_T\) strongly.

These bounds give uniqueness over \(A\).
The operators \(VE_N,E_NV^*,E_Nd\) are in \(A\), by restricting to the finitely many short cell types.
They converge on each domain vector to \(V,V^*,d\), respectively.
For the last two limits use \(eV^*=V^*\) and \(ed=d\).
For the first use \(V=Ve\) and commutation of \(V^*V\) with \(q_N\), giving
\[
               \|Vq_N\xi\|^2\le\|V^*V\xi\|\,\|q_N\xi\| .
\]
Consequently the closed span of \(A\Omega\) contains every word vector, by induction using the approximations on the preceding word vector.
For two extensions of the same state on \(A\), the isometry identifying the \(A\)-cyclic spaces intertwines these approximations.
The same induction identifies all word vectors and hence both states.

### Truncation in the corner at the starts

We now prove existence over \(B_0\).
For a polynomial \(w\) in the \(c_T\) with coefficients in \(B_0\), denote by \(w_N\in B_0\) the expression with each \(c_T\) replaced by \(c_{T,N}\).
We will also allow distinct cutoffs at different occurrences, all tending to infinity.
An expression in the corner means a polynomial with an \(e\) on each end.

In \(eB_0 e\) the element \(U=eSV\) takes each start to the next start, so it is a unitary with identity \(e\).
In every representation on the invariant domain it extends to a unitary on the range of \(e\) and vanishes on the orthogonal complement.
Powers with negative exponent use the adjoint, and \(U^0=e\).
Every element of \(eB_0e\) is a finite sum of terms \(U^k h\), with \(h\) diagonal in the height basis and belonging to \(eB_0e\).
Indeed \(V=Ve,\ V^*=eV^*,\ d=ede\) allow a word between starts to be split at the inserted \(e\)'s into factors \(d\) and
\[
                  L^*aR,\qquad L,R\in\{e,V\},\quad a\in A .
\]
For a single shift in \(a\), partition its coefficient according to the signed number \(k\) of cell boundaries crossed.
This is a finite cylinder partition, read along the shift.
The resulting factor sends each start to a multiple of the start \(k\) cells away, so multiplying it on the left by \(U^{-k}\) gives the required diagonal in the algebra.
Conjugation by \(U\) preserves the diagonal elements in the corner, proving the assertion for products.

Apply this description to the coefficients of a corner expression, inserting \(e\) around each \(c_T\).
After expansion each truncated term has the form
\[
       U^k\left(\prod_{\nu=1}^s U^{-j_\nu}c_{T_\nu,N_\nu}
                                  U^{j_\nu}\right)h,               \tag{2}
\]
where \(h\in eB_0e\) is diagonal and independent of all cutoffs.
In a \(B_0\)-state representation the projections \(c_{T,N}\) increase and converge strongly, since their successive differences are orthogonal.
Thus (2) converges in norm on each fixed domain vector, independently of the relative rates of the cutoffs.
The possibly unbounded \(h\) is applied first to the fixed vector.
If the state is already given on \(C\), the limit is the value of the original term there by (1).

If the original corner expression is zero in \(C\), the sum of these limits vanishes in **every** \(B_0\)-state representation.
To see this take \(K\) large enough to include every index \(j_\nu-k\) from (2) in \([-K,K]\) and set
\[
                 F_L=\prod_{j=-K}^K U^{-j}E_LU^j .
\]
These commuting projections converge strongly to \(e\) by (1).
When all \(N_\nu\ge L\), a corner polynomial \(w\) and its truncation \(w_{\mathrm{trunc}}\) satisfy \(F_L w_{\mathrm{trunc}}=F_Lw\).
Indeed the selected output start has only cells of length at most \(L\) at the offsets \(j_\nu-k\) where membership is tested.
This is an identity of the actual operators, so the resulting zero expression belongs to \(B_0\) and vanishes in the given representation.
First pass to the limit in the cutoffs and then let \(L\) tend to infinity.
The vector limit lies in the range of \(e\), proving the claim.

### Relations away from the starts

We claim that the algebraic two-sided ideals generated by \(e\) satisfy
\[
                         B_0\cap CeC=B_0eB_0 .                       \tag{3}
\]
Since \(B_0=A+B_0eB_0\), it suffices to treat \(a\in A\cap CeC\).
Write \(a=\sum_i x_i e y_i\) with \(x_i,y_i\in C\).
The compression of \(a\) to any one cell has rank bounded independently of its type.
Indeed \(y_i\) sends vectors of that cell into a uniformly bounded number of neighboring cells and \(e\) retains just one coordinate per cell.

Write \(a\) as a finite sum of distinct shifts with cylinder coefficients.
If any coefficient were nonzero on the constant one configuration, then deep inside an arbitrarily long run of ones the columns would be translates of the same nonzero finite vector.
Choosing sufficiently separated columns with support inside the cell would violate the rank bound.
The identical argument on runs of zeros shows that every coefficient vanishes on both constant configurations.
Partitioning a defining window into words now expresses each coefficient in the ideal of \(A\) generated by \(e\) and the first-zero indicator \(f\) of a transition from one to zero.
Indeed every nonconstant word contains an adjacent transition, so its cylinder is a subprojection of a translate of \(e\) or \(f\).
Finally \(f=fVV^*f\in B_0eB_0\) since there is just one such transition in each cell and \(V=Ve\).
This proves (3).

### Passage to an actual state

Fix a state \(\varphi\) of \(B_0\).
Each monomial involving an added projection factors as \(b_1 e v e b_2\) with \(b_1,b_2\in B_0\) and a polynomial \(v\).
The corner convergence therefore gives a limit of \(\varphi(w_N)\) for every polynomial \(w\).
It also makes \(w_N\Omega\) Cauchy.
Indeed \(\varphi(w_N^*w_L)\) has a common limit as \(N,L\) tend independently to infinity by the convergence for mixed cutoffs applied to \(w^*w\).
Expanding \(\|(w_N-w_L)\Omega\|^2\) now gives limit zero.

Suppose \(w=0\) in \(C\).
The term of \(w\) free of all the added projections lies in \(B_0\cap CeC\), hence in \(B_0eB_0\) by (3).
All \(w_N\Omega\) therefore belong to \(B_0eB_0\Omega\).
Their limit is orthogonal to this space.
For \(a,b\in B_0\) the corner vanishing result gives
\[
             \|w_N^*aeb\Omega\|^2
               =\langle e a^* w_N w_N^* a e b\Omega,b\Omega\rangle
               \longrightarrow 0
\]
since \(e a^* w w^* a e=0\).
Here the inner product is linear in its first entry.
Moving \(w_N\) to the other side of the pairing with \(aeb\Omega\) proves the orthogonality.
Thus the limit vector is zero.

It follows that
\[
                  \widetilde\varphi(w)=\lim_{N\to\infty}\varphi(w_N)
                                                                    \tag{4}
\]
is well defined on \(C\).
It is linear, normalized and positive on squares by using a common cutoff.
It extends \(\varphi\) and preserves traciality when present.
Uniqueness follows from the result over \(A\), or directly from the corner limit in an extending representation.

For continuity, in (2) the difference between the limiting projection for \(c_T\) and its truncation at \(N\) is a subprojection of \(q_N\).
Replacing factors one at a time, the norm error of (2) on \(b_2\Omega\) at the common cutoff is at most
\[
              N^{-1/2}\sum_{\nu=1}^s\|VU^{j_\nu}h b_2\Omega\| .
\]
Here the projection factors commute, so each error is bounded on the same vector \(h b_2\Omega\) by (1).
For the corresponding scalar pairing multiply by \(\|b_1^*\Omega\|\).
These finitely many norms are square roots of evaluations on fixed elements of \(B_0\).
They stay eventually bounded along every net of states converging pointwise on \(B_0\).
Thus (4) is continuous in \(\varphi\) and visibly affine, proving the homeomorphism.

### The group trace and bounded observations

For a word \(w\) in the generators, the fiber vector \(w\delta_0\) has square integrable norm over configurations.
Indeed let \(L\) count the edges in the cell containing height zero and the \(K\) cells to either side, with \(K\) bounding the cell displacement of every partial product.
Each \(V\) or \(V^*\) on these cells has norm at most \(\sqrt L\), so the squared norm is bounded by a fixed polynomial in \(L\).
The event \(L\ge 2t\) requires a segment of \(t\) consecutive bits starting at height zero in one of the two directions with at most \(4K+2\) changes.
Its probability is bounded by
\[
                    4\cdot 2^{-t}\sum_{j=0}^{4K+2}\binom{t-1}{j}
                    \quad(t\ge1).
\]
Thus all the needed moments are finite.
Integration of the height-zero diagonal defines a state extending the group trace, since the value at \(w^*w\) is the integral of \(\|w\delta_0\|^2\), also for linear combinations.
Shift invariance makes it faithful, as zero at \(w^*w\) forces every column to vanish almost surely.
Translation of the matrix entries gives
\[
       \sum_j\mathbb E|w_{j0}|^2=\sum_j\mathbb E|w_{0,-j}|^2 .
\]
This gives equal values at \(w^*w\) and \(ww^*\), hence traciality by polarization.
The start indicators of individual cell types have positive trace.
On each such indicator applied to the cyclic vector, \(V\) multiplies the norm by \(\sqrt{n+m}\), proving unboundedness.

If instead the GNS action of \(B_0\) is bounded on each element, (1) gives \(q_N=0\) in this representation for \(N>\|\rho(V)\|^2\).
Every \(c_{T,L}\) then has the same image as \(c_{T,N}\) for \(L\ge N\).
For any relation \(w=0\) in \(C\) and any \(b\in B_0\), formula (4) applied to \(b^*w^*wb\) gives \(\|\rho(w_N)b\Omega\|^2=0\) by this stabilization.
Thus assigning \(c_T\) the bounded operator \(\rho(c_{T,N})\) respects the relations on a dense domain and hence everywhere.
This realizes the extension by bounded operators, and restriction of a bounded action also has bounded cyclic action.

For the bounded bilateral valuations use [C1186 v2, item 2](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity).
The formula there is natural under restriction because the closed cyclic subspace of the smaller algebra reduces its bounded operators.
It is affine by taking common bounds for a pair of states.
For clarity, continuity holds here even for varying GNS bounds.
For a fitting matrix \(B\) and one marked column \(b\), put \(q_\varphi(v)=\sum_i\varphi(v_i^*v_i)\) on columns.
The [two affine bounds of C1060](Yin_C_A1060_v1.md#two-bounds-from-affine-substitutions) bound the left observation above and below by
\[
         q_\varphi(b-Bz)+q_\varphi(z),\qquad
         q_\varphi(b)-q_\varphi(b-y)-q_\varphi(B^*y),
\]
respectively, for all algebra columns \(z,y\) of the appropriate sizes.
At any bounded-action state the infimum of the first and supremum of the second coincide.
Each fixed bound is continuous in the state, which proves continuity at every such state.
Sum over columns and use adjoints for the right observation.
The inverse state map is continuous by polarization of empty-fitting observations.

### Interior atoms

Write \(r=v/(u+v)\) with \(u,v\) positive integers and put \(a=v b-u(1-b)\).
On a cell selected by \(c=c_{T_r}\), the [interior eigenline](Yin_C_A0177_v1.md#the-edge-projection-on-one-cell) is spanned by the vector of values \(v\) and \(-u\) on the two runs.
Its squared norm is \(uv(n+m)\).
Thus
\[
               p_r=\frac1{uv}\,a V c d V^* a,\qquad
               c=\frac{u}{v}\,V^*V e p_r e .
\]
This proves equality of the two generated algebras.
[C1197](Yin_C_A1197_v1.md#all-the-interior-rational-atoms) gives \(p_r\in R_\Gamma\setminus D_\Gamma\), the unrestricted equation and the sharp upper limit for the graph symmetry.
The two formulas give the closure assertions for \(c\) as well.

## Current assessment

[Selected decision](#decision-reviewed-cell-states)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:46 |
| status | open |
| reason | The extension through actual relations, the topology for arbitrary states and the bounded observation comparison await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All families of cell indicators, states over the group algebra, the tracial example, bounded valuations and the interior projections. |
| argument | [Argument](#argument) | Cell truncations, the ideal at the starts, passage to states, bounded observations and the two generator formulas. |
| dependency | [C138](Yin_C_A0138_v1.md#decision-periodic-scalar-test) | Fourier realization of the binary lamps, with trivial coefficient group. |
| dependency | [C177](Yin_C_A0177_v1.md#decision-spectral-atoms) | Finite cells for the fair Bernoulli measure and the interior eigenline calculation. |
| dependency | [C379 v1](Yin_C_A0379_v1.md#decision-reviewed-recovery-and-control) | The physical shift convention and the affiliated inverse on finite binary cells. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | The algebraic GNS quotient and its invariant domain without a boundedness hypothesis. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | The two bounds for a marked column, with sharp infimum and supremum at bounded actions. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bounded quadratic bilateral valuations and their state formula on arbitrary complex star algebras. |
| dependency | [C1197](Yin_C_A1197_v1.md#decision-reviewed-gapped-extension) | Regular and nonrational interior projections, the unrestricted equation and the contraction probability for their graph symmetries. |

### Decision reviewed-cell-states

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:55 |
| status | proved |
| reason | Long cells have vanishing weight on each vector in the invariant domain. The ideal calculation handles relations outside the start corner. Together they give the unique extension even for unbounded actions, and the two affine estimates give the bounded valuation assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All families of cell indicators, states over the group algebra, the tracial example, bounded valuations and the interior projections. |
| argument | [Argument](#argument) | Cell truncations, the ideal at the starts, passage to states, bounded observations and the two generator formulas. |
| dependency | [C138](Yin_C_A0138_v1.md#decision-periodic-scalar-test) | Fourier realization of the binary lamps, with trivial coefficient group. |
| dependency | [C177](Yin_C_A0177_v1.md#decision-spectral-atoms) | Finite cells for the fair Bernoulli measure and the interior eigenline calculation. |
| dependency | [C379 v1](Yin_C_A0379_v1.md#decision-reviewed-recovery-and-control) | The physical shift convention and the affiliated inverse on finite binary cells. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | The algebraic GNS quotient and its invariant domain without a boundedness hypothesis. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | The two bounds for a marked column, with sharp infimum and supremum at bounded actions. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bounded quadratic bilateral valuations and their state formula on arbitrary complex star algebras. |
| dependency | [C1197](Yin_C_A1197_v1.md#decision-reviewed-gapped-extension) | Regular and nonrational interior projections, the unrestricted equation and the contraction probability for their graph symmetries. |
| review | [R1181](../audits/reviews/Yin_R_A1181_v1.md#finding) | All three parts and seven direct inputs, including the mixed truncations, actual relations, marked observations with bounded actions and the graph test. |
