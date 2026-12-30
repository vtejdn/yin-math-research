---
author: Yin
---

# The measured determinant bound on a graph of groups with amenable edges

On 30 December 2026 UTC I investigated the dependence on path length in [C736](Yin_C_A0736_v1.md#statement) for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S42](../strategies/Yin_S_A0042.md#route) and [S49](../strategies/Yin_S_A0049.md#route).
The vertex assumption below includes integer functions on a probability space.
At a shared input we use a **single finite partition** for the two calculations of the determinant.
A coloring of the parts controls the extra coefficients in the full corners required in [C2534 (4)](Yin_C_A2534_v1.md#the-estimate-on-blocks).
One adds the two ranks before taking a limit, so no regularity of a limiting minimizing projection is needed.

## Statement

Take a countable connected graph of countable discrete groups with injective edge maps and fundamental group \(G\).
Assume all edge groups are amenable, in the sense of the left Følner condition.
Use left convolution of kernels, the diagonal trace summed over matrix coordinates, and the [measured determinant condition of C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) with zero omitted.

* Let \(G\) act essentially freely by probability preserving transformations of a standard probability space.
  The action satisfies MDC if its restriction to each vertex group satisfies MDC.
  The converse also holds.
* Consequently the class of countable groups satisfying MDC is closed under this graph construction.
  So is the class satisfying \(\mathsf B\), the determinant bound just for the Bernoulli shift with nonatomic base.
  In particular for vertices with \(\mathsf B\) and every finite matrix \(T\) over \(\mathbb ZG\),
  \[
                 \mathcal P_G(T)\ge0.                               \tag{1}
  \]
  The vertex groups need not have sofic quotients detecting the edge images.
* One may use the family selected in [C2535 (3)](Yin_C_A2535_v1.md#conclusions), its countable subgroups of finite products, or groups obtained by iterating the stated closure operations.
  If the vertices are torsion-free then so is \(G\).
  In particular, at any nonhalting index of that family, in the finitely presented torsion-free nonsofic group there, one may identify any two nonzero powers of its specified infinite-order word by a new stable letter.
  One may perform this for any finite list of pairs, with a separate stable letter for each.
  These examples are again finitely presented torsion-free nonsofic groups and satisfy (1) and \(\mathsf B\).

These statements give a common lower bound zero for both questions of A0006 on the resulting groups.
No step assumes a bound on the number of edge traversals in the matrix entries.

## Argument

### Parts of an orbit

Use a free probability preserving action on \((X,\mu)\), discarding invariant null sets throughout.
Write \(u_g\) for the action unitaries.
First take one subgroup \(A\le G\) satisfying the Følner condition.
For any finite \(D\subset A\) and \(\epsilon>0\) we can partition the \(A\)-orbits measurably into uniformly finite parts such that
\[
  \mu\{x:\ x,\ ax\text{ are in different parts}\}<\epsilon
                                                   \qquad(a\in D).   \tag{2}
\]
We give the construction since we will color the centers a second time.

For a finite set \(S\) of nonidentity elements in \(G\), take a measurable finite coloring separating \(x\) from \(g x\) for all \(g\in S\).
Indeed make \(S\) symmetric.
Take a countable family of measurable sets separating points on a conull standard Borel set.
For each point take the first finite initial segment of the membership code that distinguishes it from all the prescribed neighbors.
The length and the segment give a countable proper coloring.
Recolor its classes in order using the first available of \(|S|+1\) colors, excluding the colors of the already treated neighbors.
Each new class assignment is measurable, and this gives the finite coloring.

Take a finite nonempty Følner set \(F\) so that, with \(1\) adjoined to \(D\),
\[
                  \sum_{a\in D}|F^{-1}\triangle F^{-1}a|<\epsilon |F|.
\]
For \(x\) choose a center among \(F^{-1}x\) by minimum priority.
Use a coloring that separates distinct points of \(F^{-1}D x\) for every \(x\), by including all nonidentity quotients of these labels in the preceding construction.
Give the colors a uniform random ordering.
For each \(a\), different centers at \(x,ax\) require the first color in the union of the two lists to belong to the symmetric difference.
The probability is at most \(|F^{-1}\triangle F^{-1}a|/|F|\).
By integration and summation some ordering gives (2) for the partition by common center.

For each nonempty \(I\subseteq F\) there is a measurable center set \(E_I\) on which the part assigned to \(z\) is precisely \(\{a z:a\in I\}\).
In fact \(a\in I\) means that \(a z\) chooses \(z\).
The center itself need not belong to that part.
All the sets \(aE_I\) with these indices partition \(X\).
We can split the center sets further as often as needed, with the same part assigned to each individual center.

### A form in the edge algebra

For a subgroup \(J\) write \(M_J=M(X,J)\) as in [C2535](Yin_C_A2535_v1.md#action-rings-and-moments), with \(E_A\) the trace preserving expectation to \(M_A\) when \(A\le J\).
Use the same notation on matrices.
The real structure is complex conjugation of the kernel.
On a shared block of \(a_0\) coordinates take a real matrix over \(M_A\) with
\[
                         0<bI\le R\le B I,\qquad b,B<\infty .
\]
Suppress the tensor identity on these coordinates in all the changes of positions.
For a center set \(E\) of shape \(I\), use the row
\[
                          V_E=(u_a 1_E)_{a\in I}.
\]
It is an integral partial isometry with initial projection the mask \(1_E\) on \(a_0 |I|\) coordinates.
The columns have disjoint final supports, which taken over all the center sets sum to the identity.
Use \(V\) for the resulting unitary between the masked inputs and the given block.

Keep the diagonal function of each entry of \(V_E^* R V_E\), giving a real matrix field \(R_I(z)\) on \(E\).
It is the matrix of \(R\) on the points \(a z,\ a\in I\).
It has the same bounds \(b,B\) by positivity of the diagonal expectation.
Let \(R^\circ\) be the lift by \(V\) of these fields, in separate blocks.
Then \(R^\circ\) keeps precisely the entries of \(R\) within individual parts.
For finite sums of translated diagonal functions this follows from the compression formula.
In general the formula follows by trace square approximation since the compressions together and diagonal expectation contract the trace square norm \(\|\cdot\|_2\).
Consequently along tests in (2) exhausting \(A\) with \(\epsilon\downarrow0\),
\[
                            \|R^\circ-R\|_2\longrightarrow0.         \tag{3}
\]
For each fixed label the removed entries have squared integral tending to zero, and finite label sums are dense in trace square norm.
After further finite measurable splitting of the center sets, replace the fields by constant real symmetric matrices on each set within an arbitrarily small norm error, still with bounds \(b,B\).
This is possible by finite nets in the corresponding finite dimensional bounded closed sets.
Write \(R'\) for the lift of these constant forms.
Choose the errors tending to zero, so (3) holds for \(R'\) also and \(\ell R'\to\ell R\), by polynomial approximation on \([b,B]\).

### The full corners at both ends

Suppose now that \(A\le J\), \(A'\le J'\), with \(A'=\theta A\theta^{-1}\) for some \(\theta\in G\).
Read the inputs at the second end in coordinates changed by \(u_\theta\).
Use the same parts, transported by \(\theta\), hence the shapes \(\theta I\theta^{-1}\) and center sets \(\theta E\) there.
The compressed fields for \(u_\theta R u_\theta^*\) are identical after this transport.
Indeed on a column we have
\[
           u_\theta u_a 1_E
                   = u_{\theta a\theta^{-1}}1_{\theta E} u_\theta .
\]
Thus any choice of ordinary subspaces on the constant pieces gives the very same projection in the original coordinates.

Take bounded matrices \(W\) over \(M_J\), \(\widetilde W\) over \(M_{J'}\) on this block with
\[
              E_A W=R,\qquad E_{A'}\widetilde W=u_\theta R u_\theta^* .
\]
In mask coordinates write \(\mathbb E\) for the expectation keeping each entire matrix corner on a center set and dropping blocks between distinct sets.
An entry in one corner can still involve translations of the centers.
We claim that the finite refinements can be chosen to give
\[
               \|\mathbb E(V^* W V)-V^* R' V\|_2\longrightarrow0     \tag{4}
\]
and the same convergence at the second end in its own coordinates.

Indeed approximate \(W\) in trace square norm by a finite sum of translations with bounded measurable coefficients.
For a term \(f_g u_g\) of this sum, the entry indexed by \(a,b'\in I\) in its compression on \(E\) is
\[
                         1_E u_a^* f_g u_g u_{b'}1_E .
\]
Its translation is \(a^{-1}g b'\).
Refine the center sets by a finite coloring separating all nonidentity translations of this form for all tested terms and shapes.
Then this entry vanishes unless \(g=a(b')^{-1}\in A\).
Exactly the diagonal expectation of the compressed term survives.
Use also the translations from a finite approximation of \(\widetilde W\), brought back by \(\theta^{-1}\) for this same coloring.
The refinement keeps \(R^\circ,R'\) unchanged as operators on the original inputs.
For the exact \(W\), diagonal expectation after these compressions is precisely the field of \(R^\circ\), by restriction to \(A\).
For a trace square error \(\delta\) in the finite approximation, the difference between the full corner expectation and the diagonal one in the mask coordinates has norm at most \(2\delta\) by contractivity.
Taking \(\delta\) to zero proves (4) simultaneously at both ends.
This comparison makes no assertion about an arbitrary projection linking different centers.

### The two sets of rows

We describe the application to \(G\).
Use a spanning tree, vertex groups \(J_v\) and for each oriented crossing \(e:v\to w\) use the letter \(s_e\) with
\[
            s_e\iota_w(a)s_e^{-1}=\iota_v(a),\qquad
                  s_{\bar e}=s_e^{-1},
\]
equal to the identity on the tree.
The crossing unitary \(u_{s_e}\) carries coordinates at \(w\) to coordinates at \(v\).
Only finitely many paths at a time will be needed.

Use the construction of [C2354 v2](Yin_C_A2354_v2.md#two-colors-of-vertex-rows).
Take two copies of each vertex, of colors zero and one.
Lift each incidence so that a crossing changes the color, with the same letter, and use one block of shared inputs per lifted edge in use.
In local coordinates the two readings of this block are related by its crossing unitary.
A lifted vertex also has its private inputs.
Use the local coordinates at color zero as global ones on shared inputs.
At each lifted vertex take a finite matrix over \(\mathcal A(X,J_v)\) on its private and incident inputs in local coordinates.
Let \(X_i\), \(i=0,1\), be the two resulting sets of rows in global coordinates, \(Z\) their stack and
\[
                 A_i=X_i^*X_i,\quad T_*=A_0+A_1,\quad
                       \nu=\mathrm t(\pi_{\ker Z}).
\]
Write \(E\) for the shared coordinate projection, \(E_i\) for the private one of color \(i\) and \(n_i=\mathrm t E_i\).
The trace is summed on matrix diagonals.
If there are no shared inputs the sign on \(Z\) follows from the hypotheses on the separate vertices.

Use the base algebra \(\mathcal B\) with one full block over the edge action algebra on each shared input list in global coordinates and one full block over \(L^\infty(X,\mu)\) on the private inputs at each lifted vertex.
The two color algebras use full vertex blocks over \(M_{J_v}\) on their active inputs in local coordinates and the base blocks on the other private inputs.
Each contains \(\mathcal B\), since a crossing conjugates both the edge group and the whole diagonal algebra to their copies at the other end.

They are free over \(\mathcal B\).
Here is the verification that measurable coefficients cause no change in the reduced path calculation of C2354 v2.
In an alternating product of centered elements of length at least two take a diagonal base block and follow the coordinate indices.
Each change of color goes through a shared input, since a centered element vanishes on the inactive private blocks.
There is a corresponding crossing at each such step.
At any immediate reversal the intervening diagonal incidence block is centered over the edge action algebra, since the current lifted vertex specifies a unique lift at the returning incidence.
If the endpoint colors agree, the path is already closed.
If they differ, the compression must be shared, and the change to common coordinates closes the path with one more crossing.
Pairing with a test element of the base can insert edge coefficients there, which preserve the centering at any adjacent reversal by bimodularity.
For a private compression the test inserts diagonal functions at the original vertex.

For finite sums of translations all centered coefficients at returns use only labels outside the specified edge subgroup.
One may move the diagonal functions to the left without changing any label.
The remaining positive length path has zero trace by the [reduced path rule of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph), including for loop edges with distinct incidences.
The same reasoning applies to a finite test coefficient in the base.
Finite sums are trace square dense in the indicated spaces, also after centering.
Replace the factors one at a time in the trace pairing, using continuity in trace square norm with the other factors fixed and bounded.
This proves the assertion, with a single centered element covered by definition.
The group path argument is valid also on a countable graph, since finite lists of paths and any relations used in a word identity involve only a finite subgraph after adjoining finitely many tree paths.

### Regularizing and applying the common forms

Fix \(0<s<1\) and \(L=-\log s\).
Use the regularization identities [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), proved for a general von Neumann base in the finite trace setting.
Writing \(\mathbb E_{\mathcal B}\) for the trace preserving expectation, \(R_s=(T_*+sI)^{-1}\) and \(C=(\mathbb E_{\mathcal B}R_s)^{-1}\), we have
\[
  \begin{split}
        &sI\le H_i\le C,\quad H_0+H_1=C+sI,\quad H_i\in\mathcal B,\\
        &\mathbb E_{\mathcal B}((A_i+H_i)^{-1})=C^{-1},
          \qquad H_i-sI=\mathbb E_{\mathcal B}(A_{1-i}R_s)C,\\
        &\ell(T_*+sI)=\ell(A_0+H_0)+\ell(A_1+H_1)-\ell C .
  \end{split}                                                        \tag{6}
\]
The real structure preserves the base, its expectation and the data, so \(C,H_i\) are real by the formulas.
Write \(c\) for the restriction of \(C\) to \(E\).
On \(E_i\) the two regularizers \(H_i,H_{1-i}\) are \(sI,C|_{E_i}\) respectively by the zero columns of \(X_{1-i}\) there.
Thus with \(F_i\) the logarithm of \(A_i+H_i\) on the active inputs \(E_i+E\),
\[
                         \ell(T_*+sI)=F_0+F_1-\ell c .               \tag{7}
\]
Each \(F_i\) adds the logarithms over the lifted vertices of that color in local coordinates.
This uses the trace preserving inclusions of the action algebras.

For each shared block take \(R\) to be its block of \(c^{-1}\) in global coordinates.
Use for \(W,\widetilde W\) the two corresponding diagonal blocks of the active inverses of \(A_i+H_i\) in the two local coordinate systems.
They belong to the respective vertex algebras.
The expectation conditions preceding (4) hold by (6), with \(\theta\) the crossing that transports the first coordinates to the second ones.
Take the common bounds
\[
                 b=(\|T_*\|+s)^{-1},\qquad B=s^{-1}
\]
for the forms \(R\), since they are blocks of \(\mathbb E_{\mathcal B}R_s\).
Use (3) and (4) on all these blocks.
Return to global coordinates and write \(c'\) for the direct sum of the inverses of the resulting \(R'\)'s.
Then
\[
                     s E\le c'\le b^{-1} E,\qquad
                                  \ell c'\longrightarrow\ell c .     \tag{8}
\]

In the mask coordinates at each lifted vertex use as metric the corresponding constant blocks of \(c'\), and \(sI\) on the private inputs with the entire set \(X\) as mask.
Apply C2534 (4) at this vertex with the local rows and the active \(H_i\) in those coordinates.
Indeed \(\mathcal A(X,J_v)\) has (1) of C2534 by the vertex MDC hypothesis.
It contains the integer diagonal functions and satisfies the maximal abelianness and real structure assumptions by essential freeness.
The changes \(V\) and their adjoints are integral over the vertex action ring.
The unitary change on the shared inputs to their local coordinates precedes this operation, so no crossing letters are required in the vertex ring.

The error tends to zero at this fixed \(s\).
In fact after keeping the full corners, the discrepancy in the active inverse on each shared part is exactly the difference in (4).
For the conjugated inverse in C2534 that difference is multiplied on both sides by the square root of the local \(c'\), of norm at most \(b^{-1/2}\).
Thus its trace norm tends to zero by (4) and trace Cauchy–Schwarz, since the total trace of the masks equals the original width.
On the private block the inverse before conjugation is at most \(s^{-1}I\), so the trace of the positive part there is zero.

Let \(P(t)\) on the shared coordinates be the projections of C2534 for the blocks of \(c'\), returned to global coordinates.
The calculation with \(u_\theta\) makes these projections identical for the two colors.
They can vary with the partitions.
For \(0<t<L\) each private projection is the identity by the scalar lattice minimum at \(sI\).
Put \(U(t)=E_0+E_1+P(t)\).
After summing over vertices within each color, C2534 (4) gives
\[
          F_i\ge n_i\log s+\ell c'
                              +\int_0^L r(X_i U(t))\,dt-o(1).
\]
Here the extra inactive inputs in \(U(t)\) have zero columns in the respective rows.
By the rank of the stack and the kernel dimension,
\[
      r(X_0 U(t))+r(X_1 U(t))\ge r(ZU(t))
                                  \ge n_0+n_1+\mathrm t P(t)-\nu.
\]
Also C2534 (5) gives \(\int_0^L\mathrm t P(t)\,dt\ge-\ell c'\).
Substitute in (7) to get
\[
               \ell(T_*+sI)-\nu\log s\ge\ell c'-\ell c-o(1).
\]
First take the partition limit in (8).
Then decrease \(s\) to zero on the left, using monotone convergence off the kernel after subtracting from a constant upper bound.
This proves \(2\mathcal P(Z)\ge0\), including for singular stacks.

### Returning to the original action

By the finite translation reduction in C2535 it suffices to treat a square matrix \(T\) over \(\mathcal A(X,G)\), with rectangular matrices handled by padding.
Express the group elements of all its terms as loops at a base vertex.
Use both initial colors to lift each loop, keeping any diagonal coefficient at its indicated endpoint.
Call the resulting matrix \(\widetilde T\).
In each moment of the Gram the terms with nonidentity group label have zero trace.
For an identity label the closed walk has even crossing count by successive reductions of immediate returns, since a reduced word with positive crossing count cannot be the identity.
Both lifts give the same diagonal functions after multiplication.
Thus the spectral measure doubles, including its zero atom.

For completeness use the [chain of C2354 v2](Yin_C_A2354_v2.md#lifting-and-eliminating-a-path-matrix).
Take
\[
       Y=\begin{pmatrix}0&\widetilde T\\\widetilde T^*&0\end{pmatrix},
      \qquad F_l=I_l\otimes Y-J_l\otimes I
\]
where \(J_l\) has ones just above the diagonal and is zero elsewhere.
Its kernel dimension is \(\nu(Y)\), independent of \(l\), and \(\mathcal P(F_l)=4l\mathcal P(T)\).
On the kernel of \(Y\) this is the shift with positive singular values one.
On the orthogonal complement the triangular chain has diagonal logarithms adding with the inherited trace, allowing divergence, by the [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).

For a path product \(D_0 u_{s_1}D_1\cdots u_{s_m}D_m\) create one shared variable \(y_j\) at each traversal, read as \(u_{s_j}y_j\) on the other side.
Here \(s_j\) denotes the crossing letter and the \(D_j\)'s use the successive vertex action rings.
Impose \(y_m=D_m x\) and \(y_j=D_j u_{s_{j+1}}y_{j+1}\) for \(j<m\), and use \(D_0 u_{s_1} y_1\) at the output.
Do this for every nonempty path, including the reversed paths for the adjoint, leaving all zero-crossing terms and chain shifts local.
This gives a stack as above, so its logarithm is nonnegative.

After changing to the \(y_j\) coordinates the auxiliary pivot is triangular with unit diagonal, repeated \(l\) times.
The two eliminating shears and their inverses have bounds independent of \(l\), since the couplings to the auxiliary variables are the same in each copy and the shifts touch only original variables.
The Schur complement is \(F_l\).
The shear logarithms vanish and the common kernel dimension is \(\nu(Y)\).
By [C726 (4)](Yin_C_A0726_v1.md#changes-of-metric) the two changes thus cost at most a fixed multiple of \(\nu(Y)\) in total.
Hence \(4l\mathcal P(T)\ge-O_T(1)\), and division by \(l\) gives the sign.

Restriction to a vertex preserves all moments and the trace on its action ring, giving the converse.
In particular the group MDC assertion follows by taking all the essentially free actions.
For \(\mathsf B\), the restriction of the Bernoulli shift is again a Bernoulli shift with one independent copy of the base per vertex subgroup orbit on \(G\).
C2535 identifies this base with the specified nonatomic one and gives (1) on the group ring.

Finally a finite order element is conjugate into a vertex group.
Indeed a reduced closed path of positive length admits cyclic shortening by conjugation if there is cancellation across its join, and otherwise every positive power stays reduced.
This proves torsion-freeness in the stated case.
For the examples use the word of C2535 (3) and choose cyclic edge groups, mapping the generator to the indicated nonzero powers.
The incidence maps are injective by infinite order.
A finite list requires only finitely many generators and relations in addition to the original finite presentation.
The embedded group at the vertex still has the prescribed word killed by all maps to sofic groups, also after restricting any such map of the enlarged group.
This proves nonsoficity.

### Scope

The original determinant problem uses the constant coefficients inside the action ring.
The proof of (4) and its use also require integer functions on the probability space.
The ordinary determinant sign on a vertex alone is not known here to supply this assumption.
The earlier sign in [C2519 v4](Yin_C_A2519_v4.md#statement) used a monomial approximation with a restriction on fixed entries or one of its earlier vertex criteria.
The present proof has neither an approximation requirement at the vertices nor a conclusion about that particular approximation property.
For the distinction between the action and group questions I used the local source comparison and searches recorded in C2535.
The proof uses the finite measured partitions above instead of a normal subgroup with amenable quotient as in the comparison there.

## Current assessment

[Selected decision](#decision-reviewed-measured-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:08 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Permanence for a common essentially free action, the two group properties, uniform determinant signs and the torsion-free examples. |
| argument | [Argument](#argument) | Measurable parts and full corner approximation at both ends, freeness, the rank comparison before passing to the limit and the path lift with its kernel. |
| dependency | [C2534](Yin_C_A2534_v1.md#decision-reviewed-measured-blocks) | The height and finite block estimates (4)–(5) on the real action ring using all integer diagonal functions. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Action conventions, finite translation reduction, the Bernoulli shift and the simultaneous family with the invisible word. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | The reduced group path rule, including loops and independence of the tree. |
| dependency | [C2354 v2](Yin_C_A2354_v2.md#decision-reviewed-single-crossing) | Two colors, coordinate changes and path elimination with all kernel costs, extended here to the action rings. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive free sum identities (3) over a general von Neumann base as verified there. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | The change of metric estimate (4) for a square matrix in the ambient finite algebra. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | The triangular logarithm on the complement of the kernel of the selfadjoint matrix, allowing divergence. |
| support | [C2519 v4](Yin_C_A2519_v4.md#decision-reviewed-monomial-models) | Comparison with the previous requirements on vertices. |
| support | [C736](Yin_C_A0736_v1.md#decision-reviewed-path-bound) | The path length problem in the earlier bound. |

### Decision reviewed-measured-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:12 |
| status | proved |
| reason | The two endpoint algebras use the same finite measurable parts. Coloring their centers controls the full corners. Adding ranks before taking the limit handles even a singular stack and eliminates any charge for the path lengths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Permanence for a common essentially free action, the two group properties, uniform determinant signs and the torsion-free examples. |
| argument | [Argument](#argument) | Measurable parts and full corner approximation at both ends, freeness, the rank comparison before passing to the limit and the path lift with its kernel. |
| dependency | [C2534](Yin_C_A2534_v1.md#decision-reviewed-measured-blocks) | The height and finite block estimates (4)–(5) on the real action ring using all integer diagonal functions. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Action conventions, finite translation reduction, the Bernoulli shift and the simultaneous family with the invisible word. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | The reduced group path rule, including loops and independence of the tree. |
| dependency | [C2354 v2](Yin_C_A2354_v2.md#decision-reviewed-single-crossing) | Two colors, coordinate changes and path elimination with all kernel costs, extended here to the action rings. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Positive free sum identities (3) over a general von Neumann base as verified there. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | The change of metric estimate (4) for a square matrix in the ambient finite algebra. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | The triangular logarithm on the complement of the kernel of the selfadjoint matrix, allowing divergence. |
| support | [C2519 v4](Yin_C_A2519_v4.md#decision-reviewed-monomial-models) | Comparison with the previous requirements on vertices. |
| support | [C736](Yin_C_A0736_v1.md#decision-reviewed-path-bound) | The path length problem in the earlier bound. |
| review | [R2515](../audits/reviews/Yin_R_A2515_v1.md#finding) | Independent review of the entire graph assertion, including both forms of group permanence, the shared inverse estimates and the nonsofic examples. |
