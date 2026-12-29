---
author: Yin
---

# A uniform logarithmic bound for graph products from determinants on commuting copies

Suppose arbitrary finite products of the vertex groups, with repetitions, have nonnegative logarithms on integral matrices.
On the graph product a single use of a vertex element in a linear computation costs at most \(\log 2\).
One can even allow arbitrary integral matrices on a chosen clique for free.
There is no bound required on the size of the graph, on the number of neighbors, or on denominators of ranks.

I developed this result on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C2356](Yin_C_A2356_v1.md#statement) to add an orbit of vertices while retaining the price of earlier operations.
We allow permutations of the graph and automorphisms on the vertex groups.
In that generality we specify the group on which the determinant sign is needed.

## Statement

### Circuit estimate

Let \(V\) be the vertices of a simple graph and \(J_v\) discrete groups.
Let \(P\) be their graph product, the free product with commutations imposed between groups at adjacent vertices.
Write \(P_U\) for the corresponding subgroup on \(U\subseteq V\).
Such groups embed by the retractions killing other vertex groups.
Let \(K\) act on the graph by automorphisms and transport the groups by isomorphisms \(J_v\to J_{kv}\) respecting the group action, including possibly nontrivial actions of the stabilizers \(K_v\).
Set \(G=P\rtimes K\), and fix a \(K\)-invariant clique \(W\), possibly empty.

Use left convolution, regular traces summed on matrix diagonals, and write \(\mathcal P\) for the trace logarithm of positive singular values omitting the kernel.
Use \(D\) for nonnegativity on every integral square group matrix.
Consider a rectangular matrix \(T\) computed by a finite linear circuit over \(G\).
Allow arbitrary reuse of coordinates and the following two kinds of gates.

* Use any integral matrix over \(P_W\rtimes K\) at no charge.
* For \(v\notin W\) apply any \(m\)-by-\(n\) integral matrix over \(J_v\rtimes K_v\) and count \(m+n\) in the width \(b\).

Under the hypotheses below,
\[
                 \boxed{\quad\mathcal P_G(T)\ \ge\
                                    -\tfrac12 b\log 2 .\quad}        \tag{1}
\]
Every integral group matrix can be computed in this way.
For integral scalar matrices \(A_j\) of the same size and words \(w_j\) in the acting group and vertex elements this gives
\[
           \mathcal P_G\left(\sum_j A_j w_j\right)
               \ \ge\ -(\log 2)\sum_j\operatorname{rank}_{\mathbb Q}(A_j)L_j,
                                                                    \tag{2}
\]
where \(L_j\) counts the vertex letters outside \(W\) in that expression for \(w_j\).
This gives individual determinant class also for algebraic group matrices, and the [complex rank and coordinate image conclusions of C726](Yin_C_A0726_v1.md#statement) under convergence of joint star moments for tuples with bounded such counts.
The graph, clique, action, groups and words can change along the sequence.

### Ordinary products and actions through a quotient with Følner sets

Suppose \(K_0\) is a normal subgroup of \(K\) fixing every vertex, with \(K/K_0\) admitting left Følner sets.
This means that given any finite set of translations one can find a nonempty finite set with relative boundary as small as desired under each translation.
Assume
\[
        D\left(\left(\prod_{v\in V}J_v^{m_v}\right)\rtimes K_0\right)
           \quad\text{for all finitely supported }m_v\in\mathbb Z_{\ge0},
                                                                    \tag{3}
\]
with \(K_0\) acting on each copy by its given action.
Then (1) holds.
For \(K=1\) this is the assertion about arbitrary graph products.
In particular, if \(D(J^m)\) holds for all positive integers \(m\), one can use any family of subgroups of \(J\) as vertex groups.
Finite direct products of these graph products are included by adding all edges between the different graphs.

### A test with permutation actions

More generally allow \(K_0\trianglelefteq K\) with the same Følner condition on \(K/K_0\), and suppose each \(K_0\)-orbit outside \(W\) is an independent set in the graph.
Use any total order on those orbits, writing \(o(v)\) for the orbit of \(v\notin W\).
The full acting group need not preserve this order.
For \(v\in V\) set
\[
 \begin{split}
 I_v=\{t\in V\setminus W:\ &t\text{ is not adjacent to }v,\ \\
                      &v\in W\ \text{or}\ o(t)\ge o(v)\},\\
             F=\mathbb Z^{(V\setminus W)},\qquad &D_v=\mathbb Z^{(I_v)}.
 \end{split}
\]
Every \(v\notin W\) belongs to its own \(I_v\).
All sums of groups and all powers with parentheses on the exponent below use finite support.
The group \(D_v\) is an index set, a singleton when \(I_v\) is empty.
Define
\[
         X_0=\left(\bigoplus_{v\in V} J_v^{(D_v)}\right)
                      \rtimes (F\rtimes K_0).                        \tag{4}
\]
The indicated copies commute at distinct sites \((v,d)\).
An element of \(F\) translates the indices at \(v\) by its restriction to \(I_v\).
The action of \(K_0\) transports the vertex groups, permutes \(V\setminus W\) and sends each index function on \(I_v\) to the transported function on \(I_{kv}\).
These actions are compatible since \(I_{kv}=k I_v\) for \(k\in K_0\).

For (1) it suffices to have \(D(X_0)\).
This test also allows \(K_0=K\).
In the vertex-fixing case (3) implies \(D(X_0)\).
No determinant conclusion for arbitrary semidirect products from (3) alone is asserted when the acting subgroup permutes the sites.

## Argument

### Adding the last orbit

First suppose \(K=K_0\).
It suffices to treat a finite number of orbits outside \(W\).
Indeed the circuit uses only finitely many of them.
Keep the entire clique and those orbits, taking the induced graph.
The new group in (4) embeds in the previous one by extending the index functions and the translations by zero on the omitted orbits.
This respects the action because the retained set is invariant.
The smaller graph product with its action is a subgroup as well.
Subgroup inclusion preserves the singular distributions by trace moments.

Use induction on the number of remaining orbits.
With none, \(X_0=P_W\rtimes K\), so zero padding gives the result.
Otherwise let \(I\) be the last orbit, fix \(t\in I\), and use
\[
       U=V\setminus I,\qquad L=\{v:v\text{ adjacent to }t\}\subseteq U,
       \qquad H=P_L\rtimes K_t.
\]
There is an amalgamated product description
\[
        G=(P_U\rtimes K)\ *_H\ \big((P_L\times J_t)\rtimes K_t\big).  \tag{5}
\]
In fact the indicated vertex and edge groups are subgroups of \(G\), and they generate \(G\) since \(K\) acts transitively on \(I\).
For the inverse map keep \(P_U\rtimes K\) and send each \(J_{kt}\) to the conjugate by \(k\) of the corresponding element of \(J_t\).
The stabilizer relations in the second vertex give independence of the choice of \(k\) and the correct action.
All required commutations with earlier vertices are translates of those with \(P_L\).
There are no commutations between different vertices of \(I\) to impose.
This proves (5) with the given transport, including stabilizer automorphisms.

### A common group for the two vertices

Put \(F_I=\mathbb Z^{(I)}\), \(E_v=\mathbb Z^{(I_v\cap I)}\).
For \(s\in I\) we have \(E_s=D_s=F_I\).
Form
\[
      B=\left(\bigoplus_{s\in I}J_s^{(F_I)}\right)
                             \rtimes(F_I\rtimes K).
\]
Here translations act on each index set \(F_I\) by addition.
For \(v\in U\) use the enlarged vertex group \(J'_v=J_v^{(E_v)}\) and write \(P'_U\) for the graph product of these groups.
Give it the action of \(B\) through \(F_I\rtimes K\) by the same restriction and transport rule as in (4).
We will use
\[
                                  X=P'_U\rtimes B .
\]

The induction hypothesis applies to \(X\) with clique \(W\), acting group \(B\), and the earlier orbits in the same order.
Indeed its group of type (4) is isomorphic to \(X_0\).
To see this, the new index sets for \(v\in U\) are \(\mathbb Z^{(I_v\setminus I)}\).
Pairing with \(E_v\) gives \(D_v\), and a finitely supported family of finitely supported functions gives exactly the functions of finite support on that product.
The earlier translations act trivially on the last orbit's groups.
The last orbit's groups in \(B\) act trivially on the earlier groups and translations.
The two translation groups commute and together are \(F\), with the original action of \(K\).
These facts give the claimed identification, including the group actions at every index.

Let \(p\) on integral matrices over \(X\) be the infimum of the circuit prices from (1) for this smaller graph, measured in logarithmic units.
The induction hypothesis gives \(\mathcal P_X\ge-p\).
The adjoints, scalar operations and concatenations of circuits give the other conditions of [C2356 (1)](Yin_C_A2356_v1.md#a-cost-on-one-group).
In particular every integral matrix over \(B\) has price zero.

### An infinite translation at one site

Embed both vertices of (5) in \(X\) using index zero for each of the original groups and using the original \(K\).
The embeddings agree on \(H\).
For the first vertex this uses the retractions to index zero in the enlarged vertex groups and equivariance for \(K\).
For the second, the copy of \(J_t\) belongs to the direct sum in \(B\), acts trivially on \(P'_U\), and is stabilized at index zero by \(K_t\).
The semidirect product projections and the separate embeddings show injectivity.

Let \(z\in F_I\le B\) be the unit at \(t\), and put \(A=C_X(z)\).
For every nonzero integer \(r\),
\[
                       C_X(z^r)=A .                                 \tag{6}
\]
Indeed, projecting to \(F_I\rtimes K\) shows that the \(K\)-component of an element centralizing \(z^r\) must stabilize \(t\).
Its \(F_I\) and \(K\) components then commute with \(z\).
The remaining components belong to the direct product
\[
                        P'_U\times\bigoplus_{s\in I}J_s^{(F_I)} .
\]
On each group of the second factor the translation shifts all indices in direction \(t\), so finite support forces the invariant elements there to be trivial.
In \(P'_U\) the translation fixes the enlarged groups at \(v\in L\) pointwise and shifts the indices at every other vertex.
Choose a finite expression for an element invariant under \(z^r\).
Apply a high multiple of this shift so that the moved indices at each moving vertex avoid all the original indices there.
The retraction keeping just the original indices at the moving vertices, and all indices on \(L\), fixes the original expression and kills every moved letter in the shifted expression.
This retraction is defined separately in the vertex groups and respects all imposed commutations.
Thus the element belongs to \(P'_L\), fixed by \(z\).
This proves (6).

In each of the two vertices of (5), the inverse image of \(A\) is exactly \(H\).
For the first vertex the preceding argument leaves just index-zero elements in the subgroup on \(L\) and the stabilizer, as seen also by retracting all the enlarged groups to index zero.
For the second it removes precisely the \(J_t\) component.
Since \(p([z])=0\), equation (6) supplies the infinite orbits required by [C2356 (2)](Yin_C_A2356_v1.md#edges-and-circuits).

Run the original circuit at the first vertex of (5).
Every gate for \(v\in U\) costs at most its previous price under the embedding, since \(K_v\) maps into the stabilizer of \(v\) in \(B\).
The clique and \(K\) remain free.
For a gate at \(s=kt\in I\), use \(k^{-1}\) and \(k\) at the first vertex to conjugate the gate to one over \(J_t\rtimes K_t\).
Send its \(n\) inputs to the second vertex and return its \(m\) outputs.
The one edge is a tree edge, and the gate at the second vertex is over \(B\) in the embedding, hence free.
Thus the total additional cost is exactly \((m+n)(\log 2)/2\).
The circuit bound in C2356 gives (1) without multiplying earlier costs.
This completes the induction.

### Restricting the acting group

Now use arbitrary \(K\) as in the permutation test.
Set \(N=P\rtimes K_0\), \(Q=K/K_0\), and choose lifts \(k_q\in K\) for \(q\in Q\).
Write the regular space as the sum of the \(k_q\ell^2(N)\).
For a nonempty finite set \(S\subset Q\), keep the coordinates in \(S\) and compress each gate separately to them in this decomposition.
The resulting circuit computes a matrix \(T_S\) over \(N\).
The gate entries are integral since a group element \(a k\), \(a\in P,\ k\in K\), from \(q\) to \(q'=kq\) contributes \(k_{q'}^{-1}a k k_q\in N\).

A free gate remains free since \(W\) is \(K\)-invariant.
For a gate at \(v\notin W\), the label \(a\) lies in \(J_v\) and \(k\) fixes \(v\).
Set \(w_q=k_q^{-1}v\).
Then \(k_{q'}^{-1}k k_q\in K_0\) carries \(w_q\) to \(w_{q'}\).
Group the indices in \(S\) according to the \(K_0\)-orbit of \(w_q\).
Within such a part choose a representative vertex \(w\) and elements \(h_q\in K_0\) carrying \(w\) to \(w_q\).
After right multiplication on the input index \(q\) by the matrix block \(h_q I\) and left multiplication on the output index \(q'\) by \(h_{q'}^{-1}I\), the entries in this part are over \(J_w\rtimes (K_0)_w\).
Indeed the vertex coefficient is carried to \(w\) and the residual group component fixes \(w\).
Both coordinate changes and their inverses are free.
There are no entries between the parts.
On a part of size \(d\) the resulting gate has \(dm\) outputs and \(dn\) inputs.
Thus its contributions over the parts total exactly \(|S|(m+n)\).
The already proved case for \(K_0\) gives
\[
                        \mathcal P_N(T_S)/|S|\ge-b(\log 2)/2 .
\]

With traces divided by \(|S|\), the singular measures of \(T_S\) converge in moments to that of \(T\) along Følner sets.
For each fixed Gram moment, expand the circuit and its adjoint into finitely many paths through gate entries.
Every intermediate index for such a path is obtained by a fixed left translation of the starting index.
Except for a vanishing fraction of the starting indices in \(S\), all these translations stay in \(S\).
At such an index the diagonal trace term detects exactly the same identity words as for \(T\), since for a returning path the residual product is conjugated by the same lift at both ends.
The exceptional contributions are uniformly bounded for the chosen moment by the finite expansion.
There is also a common norm bound from the fixed gate norms and the finite circuit.
One can use a sequence of sets imposing the required translations through increasing moment orders with boundary proportions tending to zero, regardless of cardinality.
The [omitted-zero limit inequality of C726](Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace) gives (1).
Equivalently, on the common bounded spectral interval approximate the logarithm with value zero at the origin from above by truncating on the positive part and keeping zero at the origin.
These bounded upper semicontinuous functions give the required upper limit inequality, then decrease to the required integrand.

### When the acting subgroup fixes every site

If \(K_0\) fixes the vertices, choose the orbit order arbitrarily.
The subgroup
\[
                 \left(\bigoplus_v J_v^{(D_v)}\right)\rtimes K_0
\]
of \(X_0\) is normal with quotient \(F\), since \(K_0\) acts trivially on \(F\).
It satisfies \(D\) by (3), as every matrix over it uses just finitely many copies, each preserved by \(K_0\).
The same finite-set compression proves \(D(X_0)\).
Use a single square gate over \(X_0\), compress to finite sets in \(F\) using lifts there, and apply \(D\) on this normal subgroup to the resulting integral matrix.
The trace moment and upper limit arguments just given apply to this group extension as well.
For each finite set of translations in \(F\), large boxes in the finitely many coordinates used have the required small relative boundaries.

Finally, factor each \(A_j\) over the integers through its rational rank by choosing a basis of its column subgroup.
Each vertex letter outside the clique on those coordinates costs at most \(\log 2\) times the rank by (1), giving (2).
For each fixed list of words with bounded counts this is linear in the size of an integral square pencil in the words and their adjoints.
This proves the stated application of C726, and [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) gives individual determinant class for algebraic coefficients.
When \(K=1\), finite products of subgroups of a fixed \(J\) embed in the corresponding finite powers, and groups on graphs joined by all cross edges give the direct product by the commutations and the separate retractions.

## Current assessment

[Selected decision](#decision-reviewed-graph-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:17 |
| status | open |
| reason | Independent verification is pending for the orbit induction, the ambient translation, the prices under compression and the uniform consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Circuit and word bounds, both hypotheses, products, coefficients and trace limits. |
| argument | [Argument](#argument) | Amalgam, nested index sets, centralizer and gate prices, compression and clique conclusions. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Circuit prices and the graph bound over the common ambient group. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Omitted-zero upper limit and the complex consequences of bounds linear in pencil size. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Extension of individual finiteness to algebraic group matrices. |

### Decision reviewed-graph-products

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:21 |
| status | proved |
| reason | I accept both tests and the circuit estimate. The translation detects the link in each of the two vertices, and the change of lifts within the compressed gates costs no extra width. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Circuit and word bounds, both hypotheses, products, coefficients and trace limits. |
| argument | [Argument](#argument) | Amalgam, nested index sets, centralizer and gate prices, compression and clique conclusions. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Circuit prices and the graph bound over the common ambient group. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Omitted-zero upper limit and the complex consequences of bounds linear in pencil size. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Extension of individual finiteness to algebraic group matrices. |
| review | [R2327](../audits/reviews/Yin_R_A2327_v1.md#finding) | Independent verification of the full statement and argument and the applicability of the three named inputs. |
