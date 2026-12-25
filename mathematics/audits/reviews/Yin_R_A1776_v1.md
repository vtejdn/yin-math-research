---
author: Yin
---

# Independent review of the common marked group and upper determinant estimate

## Finding

On 2026-12-25T00:36 UTC I independently checked the full statement and argument of [C1813 v1 as submitted](../../claims/Yin_C_A1813_v1.md#decision-initial), dated 2026-12-25T00:34 UTC.
I had no role in developing the proof.
I received the fixed proposal and inspected its mathematical inputs in isolation, without development discussions, defenses or prior findings on this submission.
The proof establishes both estimates, the rank assertions and the approximation of the unrestricted supremum.
I found no mathematical gap.

### A single quotient construction

The commutator test in C1810 identifies the kernels of the marked maps onto the finite quotients pairwise, so a single quotient of the free group works for the entire family.
The original abelian subgroup centralizes its core, giving the required index bound \(q\le k\) even though the test length uses \(k!\).
The signed counts on the \(pq-q+1\) edges outside the tree invert the map from the free abelian group on the displayed loops onto \(U_{\rm ab}\).
This argument keeps loops and parallel edges distinct and also works for \(q=1\).
With no generators the only group is trivial.

For \(p\ge1\) all integer vectors in the largest ball give tests of word length at most \(M\sqrt r\cdot R/(M\sqrt r)=R\).
Among the \(r+1\) nested inclusions of spans at least one is an equality.
Each signed generator carries the smaller generating list into the larger ball of the same lattice by the column bound, proving invariance of the common span.
Clearing denominators in a basis of short integral vectors and using saturation gives \(L_V\cap E=\mathbb Z^r\cap E\).
Rounding leaves an \(E\)-component of norm at most \(ra/2\), so a perpendicular component smaller than \(a\) would put the remainder inside the larger ball and hence in \(E\).
This checks the precise projection hypothesis of C1811.

The resulting normal subgroup lies in every marking kernel.
Any torsion element in the common group dies in a realization and therefore lies in the free abelian kernel over \(Q\).
Every relation of length at most \(a\) has traversal vector of norm at most \(a\) and belongs to the defining kernel.
The lower bound \(a/R\ge 1/(M\sqrt r B_0^{r+1})\) has a positive minimum over the bounded parameters.
Only finitely many quotient maps up to marked isomorphism, trees and short lists enter the construction for fixed \(R\).

### One vertex and the polynomial limit

In the deletion argument, intervening elements outside the neighbor subgroup give distinct consecutive cosets even for a noncomplete link.
Centering matrix entries therefore gives amalgamated freeness with the same law on the unchanged side.
For each fixed \(D+iQ'\) the congruence uses bounded base coefficients, since \(Q'\) is positive invertible.
They commute with the vertex group in the product with the neighbors, which supplies the independent tensor factor in C1811.
The coset permutations are common, and the entries from directed edge traversals have exponent length at most one.
The row count \(lq\) and trace factor \(1/q\) in C1811 (3) bound the increase from the common group to the realization by \(2l(\log 2)3^r/a\).
There is no bound required on the norms of the coefficients as the shift varies.
The real part of C1808 (1) averages differences in precisely this direction, so the bound survives free addition and then sums over the vertices.

The chain blocks in C1744 realize each monomial in its original order, independently of any free group hypothesis.
For \(s>0\) the pivot and complement are boundedly invertible.
Multiplicativity after normalizing the trace gives additivity of the summed logarithms, and each shear contributes zero by conjugacy to its inverse.
The two diagonal blocks in the square of the selfadjoint dilation have equal logarithmic traces by polar decomposition.
The limit is consequently \(4J_s(P)\), with a comparison constant independent of \(s\) because the pencil size stays fixed.
Division by the negative number \(\tfrac12\log s\) reverses the inequality near zero and yields a greater or equal kernel trace on the realization.
For each fixed evaluation the spectral integrands after division are uniformly bounded for \(0<s<1/2\) by boundedness of the operator.
At equal ranks the kernel terms cancel, and decreasing convergence on the positive spectrum allows \(-\infty\), including the implication when the common upper value is \(-\infty\).

### Rank equality and the maximum

I checked the finite graph, trivial action and polynomial case of [C1812 at its initial decision](../../claims/Yin_C_A1812_v1.md#decision-initial) directly, since this input was submitted as open.
Its common coset matrices use the coupling of C1811 on at most \(2ph\) labels with test length proportional to \(cR\).
Removing the common permutation averages the entry rank costs.
The rotating torus construction supplies normalized matrix units, and the centered reduced words in the auxiliary graph product give the regular trace on each embedded group.
Thus fixed letters agree exactly and telescoping gives a rank difference at most \(C_{p,k}b(P)/(cR)\), uniformly in the scalars.
For every finite direct product with repetitions the torsion-free virtually abelian hypothesis gives integral ranks by [C456 (3)](../../claims/Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) with trivial kernel.
Coset matrices over an abelian subgroup give finite logarithmic integrals by [C1807](../../claims/Yin_C_A1807_v1.md#reduction-to-connected-tori), since only finitely many abelian elements occur even for an infinitely generated fixed group.
[C1294, part 2](../../claims/Yin_C_A1294_v1.md#individual-groups) transfers both properties to the graph products.
The rank bound is strictly below one for sufficiently large \(R\), giving equality.
Each pattern has its own common product in the unrestricted class, even if it loses some longer relations of that pattern.
Taking the maximum over the finite list thus bounds the supremum from below, and (2) gives the other bound with the same uniform error.

### Sources and limits

The cited interfaces suffice at their stated scopes.
I checked the bounded invertible case against the FK52 source unit, the arbitrary base hypothesis against [BMS17, Theorem 2.2](../literature/BMS17/Yin_U001.md#operator-valued-transforms-and-subordination), and the root versus circle sign against [C468 (6)](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
The tree calculation proves the required abelianized basis directly by telescoping and counting.
I found no missing source input at this scope.
I relied on the recorded source inspections and established project results at use, without a new audit of the original papers or a full review of C1812.
The conclusion for C1813 gives no reverse comparison or effective evaluation procedure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1813 statement](../../claims/Yin_C_A1813_v1.md#statement) | All quantifiers, simultaneous choice, index and length bounds, (1), ranks, (2), finiteness and the supremum. |
| [Finding](#finding) | [C1813 argument](../../claims/Yin_C_A1813_v1.md#argument) | Entire equivariant construction, arbitrary links and shifts, affine reduction, limits and finite maximum. |
| [Finding](#finding) | [C1810](../../claims/Yin_C_A1810_v1.md#decision-reviewed-graph-markings) | Common marked quotient, coset trace, deletion freeness and determinant class at polynomial inputs. |
| [Finding](#finding) | [C1811](../../claims/Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) | Projection estimate, rank coupling and (3) for bounded coefficients in the neighbor algebra. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Real part under congruence and the signed upper estimate from (1) over a finite tracial base. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | The unit triangular polynomial border construction only. |
| [Finding](#finding) | [FK52 U1](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Product formula for bounded invertibles with matrix trace rescaling. |
| [Finding](#finding) | [C1812](../../claims/Yin_C_A1812_v1.md#decision-initial) | The proof of (1) and integer rank equality for polynomials on finite graphs with trivial action and torsion-free virtually abelian vertices. |
