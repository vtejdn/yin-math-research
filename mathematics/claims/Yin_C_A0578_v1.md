---
author: Yin
---

# Mixed integral ranks and the word problem for the coloring groups

The main agent for Yin developed this argument on 14 December 2026 UTC for [S32](../strategies/Yin_S_A0032.md#mechanism) and [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0004](../tasks/Yin_T_A0004_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The research delegate who developed [C576](Yin_C_A0576_v1.md#statement) and [C577](Yin_C_A0577_v1.md#statement) suggested using odd finite reductions of a direct summand in the second transfer of [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products).
This replaces the finite-index comparison in the earlier graph where the extra incidences were absent.
Here the input machines can all differ, and we control the word problem separately from their halting behavior.

## Statement

For the algorithm of C576 retain the possible flag that the pruned list is empty.
When there is no flag take
\[
                        K_e=P_e',\qquad \omega_e=[x,Z(j)] .
\]
This is the kernel of the explicit finite quotient \(P_e\to E_e\) from [C576, (4)](Yin_C_A0576_v1.md#the-word-problem-and-the-finite-quotient).
Use representatives in the \(L,\Lambda\) coordinates for this quotient.
Take the resulting finite tuple of generators of \(K_e\) from C576 and include \(\omega_e\) as one further generator.

1. For every unflagged input the group is torsion-free, \(\omega_e\) has infinite order, and any word of length \(N\) representing \(\omega_e^a\) has \(|a|\le N\).
   The word problem is solvable in deterministic time at most
   \[
                              c_e(N+1)^d,                            \tag{1}
   \]
   for an absolute integer \(d\) and a positive integer \(c_e\) computable from the input.
   The algorithm and the bound can be produced without a halting test.
   If the machine does not halt then every sofic quotient of \(K_e\) kills \(\omega_e\).

2. If the machine halts there is no flag and \(K_e\) is sofic.
   For **any finite list** \(e_1,\ldots,e_l\) of halting indices, allowing repetitions, and any subgroup \(H\) of \(I+3M_d(\mathbb Z_3)\) for any size \(d\ge1\), put
   \[
                               Q=\prod_{\nu=1}^l K_{e_\nu}\times H .
   \]
   Every complex group-ring matrix over \(Q\) has integral regular rank and every square integral group-ring matrix over \(Q\) has nonnegative omitted-zero logarithmic determinant.
   Use left convolution and the sum of the group traces on matrix diagonals.
   The group \(Q\) is sofic and torsion-free.

In particular the mixed-rank assertion uses a single additional subgroup of any finite three-adic matrix size, with no bound depending on the machines.
Part 1 alone asserts no determinant or rank property of the nonhalting cases.

## Argument

### Word length and detection on the kernel

The infinite order and torsion assertions are in [C576](Yin_C_A0576_v1.md#the-word-problem-and-the-finite-quotient).
Each generator obtained there by inserting the representatives contains at most one loop letter of the original graph, since the representatives can all be taken without loop letters.
The extra generator contains two.
A nonzero power of \(\omega_e\) has exactly \(2|a|\) loop letters in its reduced expression, since \(Z(j)^{\pm1}\notin B(2\mathbb Z j)\) and the displayed commutator is cyclically reduced.
The number of loop letters in a reduced word is invariant for a fixed element by the [normal form used in C576](Yin_C_A0576_v1.md#the-group-and-its-marking).
For instance, on multiplying one reduced word by the inverse of another representing the same element, successive pinches must cross the junction, removing one letter on each side until neither has any left.
Hence \(2|a|\le2N\).

Suppose a sofic quotient of \(K_e\) detects \(\omega_e\), with kernel \(N\).
Intersect all \(P_e\)-conjugates of \(N\) to obtain \(N_0\).
There are at most \(|E_e|\) conjugates, since \(K_e\) is normal and normalizes \(N\).
The quotient \(K_e/N_0\) embeds into a finite product of copies of \(K_e/N\), hence is sofic.
The [finite extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) makes \(P_e/N_0\) sofic, and \(\omega_e\) survives since \(N_0\le N\).
The obstruction of [C576](Yin_C_A0576_v1.md#the-sofic-obstruction) implies that the machine halts.

### A polynomial algorithm

The potentially long list in the straightforward [algorithm of C576](Yin_C_A0576_v1.md#the-word-problem-and-the-finite-quotient) is the polynomial expansion of a product of elementary matrices in \(\Lambda\).
We use the equal-label path calculation of [Arvind, Joglekar and Srinivasan, Theorems 4–5, pp. 28–29](../literature/pdf/AJS09.pdf#page=4).
I checked the construction in the 2009 proceedings, PDF pp. 4–5, in which the sum of squared coefficients tests equality to zero.
Here is the finite calculation including the constant terms.
It needs no circuit complexity result.

Each factor of a length \(n\) word in the elementary generators of \({\rm EL}_7(\mathbb Z\langle u,v,x_b\rangle)\) and their inverses is linear in the free symbols, including a constant matrix.
Draw levels \(0,\ldots,n\) with seven states on each level.
Use an edge for each term of an entry from the corresponding row to the corresponding column of the next level, weighted by its integer coefficient and labeled by its symbol or the empty word.
A fixed entry of the product is the sum of the corresponding paths, in order of multiplication.
To subtract the identity include also a separate path with no symbol and weight \(-1\) when the endpoint indices agree.
Equivalently give the path graph a common start and end with the corresponding empty transitions.
All edges go forward in an acyclic graph of size \(O(n+1)\).

For each pair of vertices \(i,j\), compute the sum over pairs of paths from them to the terminal whose words agree, multiplying the two weights.
First compute the sum \(e_i\) of the weights of paths from \(i\) to the end using only empty labels, and \(a_{i,\ell,k}\) for paths from \(i\) through zero or more empty labels and then one edge labeled by symbol \(\ell\) ending at \(k\).
Both tables use elementary finite addition and multiplication in reverse topological order.
The desired table is
\[
               C_{ij}=e_i e_j+
                 \sum_{\ell,k,h}a_{i,\ell,k}a_{j,\ell,h}C_{kh}.      \tag{2}
\]
Every nonempty common word has one first symbol, giving this recursion even if the two first symbols occur at different levels.
The diagonal value at the start is the sum of the squares of all coefficients after collecting equal words.
It is zero precisely for the zero polynomial.
The graph has bounded outdegree for these generators and edge coefficients of absolute value one, so all path counts, including the products and intermediate partial sums in these tables, have \(O(n+1)\) bits.
The loops over pairs of vertices, symbols and endpoints have fixed nesting depth.
This is a deterministic polynomial algorithm for each of the 49 entries.
For \(\Lambda=F(B)\times{\rm EL}_7(\mathcal D)\) add ordinary free reduction on the first coordinate.
This also compares two labels by their quotient word.

Now substitute the fixed representative words for the generators of \(K_e\).
Write \(n\) for the resulting word length in the marking of \(P_e\), at most a computable multiple of \(N\).
During a reduction store each vertex element as in C576 using finite lists for the dyadic row and center entries.
The integral matrix of \(L\) and the column \(v\) are updated in the affine group \(\mathbb Z^3\rtimes L\).
These coordinates are unchanged on a pinch.
At any stage they come from a subword of length at most \(n\) with the other generators deleted, so the entries and inverse matrix entries have \(O(n+1)\) bits by multiplication of bounded elementary matrices.
The \(\Lambda\)-words in a vertex element have length at most \(n\), since a pinch requires trivial \(\Lambda\)-coordinate and adds no generator of \(\Lambda\).

For specificity, combine adjacent vertex elements and perform pinches one operation at a time, keeping labels as explicit words and collecting equal labels after each step.
There are \(O(n+1)\) such operations, apart from searches for the next operation.
One multiplication translates the second list of positions by a word of length at most \(n\).
The row update multiplies by a three-by-three integral matrix and adds rows.
The center update includes the row times the column, so neither operation introduces positions outside the union of the two translated lists, including \(j\).
A pinch on an allowed vector uses only the fixed bases of (2)–(3) in C576 at the indicated finite set of positions.
Its output uses that same fixed set of positions or just the \(j\)-coordinate.
Consequently the number of positions is bounded by a computable multiple of \(n+1\), using the union over all four additive coordinates, and each label word has length \(O((n+1)^2)\).
Membership in an edge is checked by matching with this finite basis and testing the coordinates as specified in C576.

Take a common dyadic denominator in all four additive coordinates.
The exponent of two needed is at most a computable multiple of \(n+1\), since a vertex multiplication takes a maximum and a pinch is one of finitely many fixed dyadic linear maps.
Each update increases the bit length of the largest numerator by at most a computable multiple of \(n+1\), using the integral matrix and column bound above and addition of at most a linear number of terms.
In particular the bit lengths are \(O_e((n+1)^2)\).
The test for \(2\mathbb Z j\) uses only reduction of that dyadic scalar.

These estimates give (1) with a common exponent.
To make the uniformity explicit one may use full list scans, all pair comparisons to collect a list, a full scan for each next reduction and ordinary quadratic integer multiplication.
The path recursion (2) loops at most over four vertex indices and one symbol index in addition to the tables for empty paths.
Each of those preliminary tables can be computed by a scan of all edges for each start and endpoint.
For instance one can bound the number of elementary table arithmetic operations for testing a pair of labels by \(O_e((n+1)^{12})\) and the number of pair tests and other coordinate operations by \(O_e((n+1)^6)\).
All intermediate integers have \(O_e((n+1)^2)\) bits.
Even implementing each table access by a full sequential scan uses at most \(O_e((n+1)^{16})\) bit steps per arithmetic operation including multiplication, by the table sizes just given and reuse of the path tables for each new test.
The constants can be computed by bounding each loop by the displayed list lengths, the actual alphabet and matrix sizes and the largest entry, denominator exponent and word length in the finite maps and representatives.
Taking, for example, exponent \(100\) allows also a quadratic overhead for a sequential simulation.
No bound on the cost of constructing the finite input data as a function of the machine index is asserted.

### Filtrations at the new incidences

For the remainder of the proof assume the indices in use halt, so [C577](Yin_C_A0577_v1.md#statement) gives soficity of \(P_e,J_n\) and their subgroups and the finite actions used there.
Write \(R=\mathbb Z[1/2]\), \(D_n\) for the finite free \(R\)-module of C577, \(B'(D)=N(D)\rtimes L'\), and \(V_n'=B'(D_n)\rtimes\Lambda'\).
Use [equality of filtrations in the rank closures](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
For **any** countable sofic group \(W\) we claim this equality for every incidence
\[
                       B'(cE_{h,n})\times W\ \le\ V_n'\times W       \tag{3}
\]
in the product graph of \(J_n'\) from C577.
Here \(c\) is a representative in \(\Lambda\) of a coset of \(\Lambda'\).
The action of \(\Lambda'\) on \(D_n\) has finite image.
Thus for \(B'(D_n)\times W\le V_n'\times W\) the [first comparison in C557, (8)](Yin_C_A0557_v1.md#passing-through-the-loops-with-direct-factors) applies.
Specifically pass first to the direct product with the kernel of that finite action in \(\Lambda'\).
Invoke [C459, (2)](Yin_C_A0459_v1.md#statement) with trivial amenable subgroup of that kernel and coefficient group \(B'(D_n)\times W\), which is sofic and satisfies the integral determinant bound on its powers.
Pass then to the finite-index overgroup by [C417, (6)](Yin_C_A0417_v1.md#conclusions).
Equality is transitive by comparing the maximizing projections for the same input outside the union of two null sets.

Next suppose \(E_0\) is any direct summand of \(D_n\) over \(R\), and write \(D_n=E_0\oplus U\).
Set
\[
       B_0=B'(E_0)\times W,\quad
       A=U^3\oplus U,\qquad
       G=B'(D_n)\times W=A\rtimes B_0 .                              \tag{4}
\]
Indeed projection of the row and center entries gives a retraction onto \(B_0\).
Its kernel is the additive group of rows and center entries from \(U\), with zero column coordinate and trivial linear and \(W\) coordinates.
The action of \(B_0\) on this kernel is \(R\)-linear by the displayed law in [C576](Yin_C_A0576_v1.md#the-group-and-its-marking).

For positive odd \(m\to\infty\) use the groups
\[
                             G_m=(A/mA)\rtimes B_0 .
\]
The quotients \(A/mA\) are finite by invertibility of two modulo \(m\), and \(B_0\) has finite index in \(G_m\).
Thus the filtrations are equal there.
Mark \(B_0\) by all its elements and use the same elements of \(A\) and their images as the other common list.
The projection \(G\to G_m\) sends elements of \(B_0\) to their original values, and any nonzero \(A\)-coordinate stays nonzero eventually by clearing its finite dyadic denominators.
These are the membership and equality hypotheses of the [second transfer in C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products).

For any finite list of such quotients, allowing repeated indices, the amalgam over the fixed \(B_0\) has the form
\[
          \Big(\mathop{*}_i A/m_i A\Big)\rtimes B_0 ,
\]
using labeled copies.
This follows in both directions from the common generators, the conjugation relations and the universal properties of the free product and the amalgam.
The simultaneous action on the finite factors has finite image \(\Pi\).
The amalgam embeds in
\[
           B_0\times
              \left(\Big(\mathop{*}_i A/m_i A\Big)\rtimes\Pi\right)
\]
by projecting to \(B_0\) and using the image of the action in the second coordinate.
Indeed the second homomorphism remains faithful on the free product kernel.
The group in parentheses is the amalgam of the finite groups \((A/m_i A)\rtimes\Pi\) over \(\Pi\), by the same presentation.
It is sofic by [Elek and Szabó, Theorem 1](../literature/pdf/ES10--arxiv-v2.pdf#page=2) for the finite common subgroup, as used in [C460](Yin_C_A0460_v1.md#where-the-convergence-hypotheses-hold).
The first factor is sofic by restriction and direct products.
Thus all approximating amalgams, pure and mixed, are sofic.
They converge on finite markings to the corresponding amalgams with all vertex groups \(G\) by the membership tests above and normal form in C460.
They have the required rank convergence by [C476](Yin_C_A0476_v1.md#statement) and the [sofic integral bound](../audits/literature/ES05/Yin_U001.md#es05-u001), with both indices independently tending to infinity for the mixed tests.
C460 proves equality for \(B_0\le G\).

For every edge other than \(x\) this applies with \(E_0=cE_{h,n}\), by the [direct summands in C577](Yin_C_A0577_v1.md#the-finite-actions) and the permutation of the basis under \(c\).
For \(x\) first use \(E_0=Rj\).
The remaining comparison is
\[
                         B'(2\mathbb Zj)\times W
                                      \ \le\ B'(Rj)\times W .
\]
The [second argument of C557, (9)](Yin_C_A0557_v1.md#passing-through-the-loops-with-direct-factors) applies in rank one.
Each finite subset of the larger group lies in \(B'(2^{-s}\mathbb Zj)\times W\) for some \(s\ge0\), where the smaller subgroup has finite index by the row and center coordinates.
Thus the action on its cosets has finite invariant tests for every finite subset, by taking the finite orbit of the identity coset under this intermediate group.
Every conjugate of the smaller subgroup is commensurable with it in a sufficiently large intermediate group.
[C417, part 3](Yin_C_A0417_v1.md#conclusions) therefore gives the comparison.
This proves (3) in full.

### Replacing the vertex groups

Restrict \(H\) first to a finitely generated subgroup containing the finitely many labels of a matrix under test.
Such \(H\) is countable and residually finite by finite three-adic reduction.
For each index take one approximating graph \(J_n'\), writing \(n\) and the vertex data separately in each factor.
The product of the vertex groups \(V_n'\) with \(H\) satisfies \(A\) in the sense of [C575](Yin_C_A0575_v1.md#statement).

Here is the verification also for different indices.
The base
\[
                         \prod_{\nu=1}^l(L'\times\Lambda_\nu')\times H
\]
is torsion-free, residually finite and has integral complex ranks by the [block diagonal argument of C558](Yin_C_A0558_v1.md#the-extra-rank-condition-in-the-halting-case).
The free polynomial rings in different coordinates may have different finite sets of variables.
Truncate each on its own word module as there and take the block diagonal sum with the other factors.
Each fixed finite list is eventually separated, giving integral ranks via [JZ19, Corollary 1.2(4)](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) and C476 on the residually finite images.

Use [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) on this sofic base as in [C557](Yin_C_A0557_v1.md#integral-ranks-of-the-vertex-powers).
For each factor represent \(N(D_n)\) on rational block sizes \(\operatorname{rk}_R D_n,3,1\) by upper unitriangular matrices with the row, column and center blocks in positions \(12,23,13\).
The diagonal representation has first block the finite permutation action of \(\Lambda'\), second block the three-dimensional action of \(L'\), and last block trivial.
Conjugation on the off-diagonal blocks is exactly the required action.
The direct sum detects every nonidentity element of the product of the kernels.
The filtration on each upper triangular representation has diagonal quotients of finite image or dimension at most three, satisfying the representation hypothesis of C428.
All other factors, including \(H\), can act trivially on that summand.
This proves the assertion for the product of vertices.

Replace these vertices by the corresponding graphs one factor at a time.
All graphs \(J_n'\) are torsion-free by their graph description in [C577](Yin_C_A0577_v1.md#the-kernel-of-the-permutation-action) and the same tree argument as in C576.
They and all the vertices are sofic by C577.
At each step the remaining factors including \(H\) therefore give an allowed \(W\) in (3).
The product graph is obtained by taking the direct product with \(W\) at each incidence and letting the loop letters commute with that factor.
This is the actual direct product by the relations in its graph presentation.
By the preceding step its vertex group has integral ranks, and each incident subgroup does as well by restriction.
Hence the edge regular closures are rank closed by [C417](Yin_C_A0417_v1.md#conclusions) in the finite denominator case.
Now (5) there gives equality of the additive nullity groups before and after the replacement, proving integrality after it.
This proves the assertion on every such mixed product of the approximating graphs with \(H\).

The homomorphisms of [C577](Yin_C_A0577_v1.md#statement) give marked convergence from these mixed products to the desired product on each fixed finite tuple.
Indeed each nonidentity in a finite list has a detecting factor, and eventual detection in that factor suffices.
All the approximants satisfy the integral determinant bound by soficity.
Thus [C476](Yin_C_A0476_v1.md#statement) again gives integral complex ranks in the limit.
The resulting product is itself sofic by C577 and direct products, and its integral determinant bound follows from the same sofic theorem.
This holds also for arbitrary \(H\) as in part 2 by restriction to the finite support subgroups just used.

## Current assessment

[Selected decision](#decision-reviewed-mixed-coloring-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:10 |
| status | open |
| reason | The uniform polynomial algorithm and mixed rank transfer on the halting inputs await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All word, length and detection assertions on unflagged inputs and all mixed products with the indicated additional factor on halting inputs. |
| argument | [Argument](#argument) | Whole proof, including (1)–(4), the countable subgroup reductions, both kinds of edge and the mixed limit. |
| dependency | [C576](Yin_C_A0576_v1.md#statement) | The actual marked group and finite quotient, edge bases, power normal forms and forced obstruction. |
| dependency | [C577](Yin_C_A0577_v1.md#statement) | Exact model, sofic graphs and congruence kernels, edge descriptions and marked convergence. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Extension by the finite image of the congruence quotient. |
| dependency | [C557](Yin_C_A0557_v1.md#passing-through-the-loops-with-direct-factors) | Filtrations for the full additive group and for the dyadic line, product graphs and [vertex representations](Yin_C_A0557_v1.md#integral-ranks-of-the-vertex-powers). |
| dependency | [C558](Yin_C_A0558_v1.md#the-extra-rank-condition-in-the-halting-case) | Truncated word representations at size seven with independent diagonal blocks and the three-adic factor. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Finite indices, the action comparison and graph theorem including rank closedness at integral ranks. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Product comparison over a trivial amenable subgroup with exact sofic coefficient group. |
| dependency | [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed subgroup comparison with all pure and mixed finite amalgams. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Marked rank convergence on groups with the integral determinant bound. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | The unipotent extension over the product with an extra factor. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) on the groups of matrices congruent to the identity modulo three. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 at the finite amenable edge, at the statement scope used in [C460](Yin_C_A0460_v1.md#where-the-convergence-hypotheses-hold). |
| support | [AJS09](../literature/pdf/AJS09.pdf#page=4) | The equal-label product and the sum of squares in Theorems 4–5 on printed pp. 28–29, with the direct calculation in (2). |
| support | [C575](Yin_C_A0575_v1.md#statement) | The two single-group conditions for the product question. |

### Decision reviewed-mixed-coloring-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:22 |
| status | proved |
| reason | The loop count bounds cyclic exponents and the equal-word recursion avoids expansion in the free algebra. Odd reductions of each direct summand preserve the fixed subgroup and make the required mixed amalgams sofic. This proves the incidence comparison and the integral ranks on the specified mixed products. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All word, length and detection assertions on unflagged inputs and all mixed products with the indicated additional factor on halting inputs. |
| argument | [Argument](#argument) | Whole proof, including (1)–(4), the countable subgroup reductions, both kinds of edge and the mixed limit. |
| dependency | [C576](Yin_C_A0576_v1.md#statement) | The actual marked group and finite quotient, edge bases, power normal forms and forced obstruction. |
| dependency | [C577](Yin_C_A0577_v1.md#statement) | Exact model, sofic graphs and congruence kernels, edge descriptions and marked convergence. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Extension by the finite image of the congruence quotient. |
| dependency | [C557](Yin_C_A0557_v1.md#passing-through-the-loops-with-direct-factors) | Filtrations for the full additive group and for the dyadic line, product graphs and [vertex representations](Yin_C_A0557_v1.md#integral-ranks-of-the-vertex-powers). |
| dependency | [C558](Yin_C_A0558_v1.md#the-extra-rank-condition-in-the-halting-case) | Truncated word representations at size seven with independent diagonal blocks and the three-adic factor. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Finite indices, the action comparison and graph theorem including rank closedness at integral ranks. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Product comparison over a trivial amenable subgroup with exact sofic coefficient group. |
| dependency | [C460](Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed subgroup comparison with all pure and mixed finite amalgams. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Marked rank convergence on groups with the integral determinant bound. |
| dependency | [C428](Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | The unipotent extension over the product with an extra factor. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Corollary 1.2(4) on the groups of matrices congruent to the identity modulo three. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 at the finite amenable edge, at the statement scope used in [C460](Yin_C_A0460_v1.md#where-the-convergence-hypotheses-hold). |
| support | [AJS09](../literature/pdf/AJS09.pdf#page=4) | The equal-label product and the sum of squares in Theorems 4–5 on printed pp. 28–29, with the direct calculation in (2). |
| support | [C575](Yin_C_A0575_v1.md#statement) | The two single-group conditions for the product question. |
| review | [Independent finding R523](../audits/reviews/Yin_R_A0523_v1.md#finding) | The full proof at its conditional scopes, including the uniform exponent, finite intersections of conjugates, rank limits and the extra matrix group. |
