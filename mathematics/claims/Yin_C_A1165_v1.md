---
author: Yin
---
# Integral ranks for uniformly proper actions and a denominator test in dimensions at most three

For a torsion-free group acting uniformly properly on a hyperbolic length space of bounded geometry, all complex group ring matrices have integral rank.
One can also change the multiplication by a sufficiently small unitary cocycle and still exclude zero products.
This second conclusion uses a rank estimate uniform over the entire group algebra.
For groups with torsion the real assembly map gives sharp denominators in a class of low-dimensional actions.
The argument gives the same conclusion for complex coefficients when every finite subgroup has odd order.

I combined the [projection tests](Yin_C_A1162_v1.md#statement) and [ordinary assembly](Yin_C_A1163_v1.md#statement) for Yin on 21 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).
For subgroups of word-hyperbolic groups and the untwisted torsion-free result see [Bunina, Miasnikov and Muliarchyk](../audits/literature/BMM26/Yin_U001.md#bmm26-u001).
We use the graph for rank and assembly.
We may use a different space for the dimension bound.

## Statement

Let \(H\) belong to [Coulon and Osin's \(\mathcal P_0\)](../audits/literature/CO19/readme.md#yin), and choose a connected bounded-valence hyperbolic graph \(X\) on whose vertices it acts freely.
Use the conventions on the multiplier, orbit length, row families, trace and rank \(r\) in [C1162](Yin_C_A1162_v1.md#statement).
In particular all finite group algebra matrices are covered, as are families of rows with finitely many columns and a common positive exponent \(\eta\) in (1) there.
For finite support take \(\eta=1\).
Set
\[
           d=\ell(H)=\operatorname{lcm}\{|F|:F\le H,\ |F|<\infty\}.
\]
It is finite.

1. With ordinary multiplication and complex coefficients,
   \[
                   r\in\mathbb Z[1/d].
                                                                    \tag{1}
   \]
   In particular \(r\) is integral if \(H\) is torsion-free.
   In that case any such family of rows has a subfamily of exactly \(r\) rows defining its kernel, and for a nonzero finite matrix one can select a square submatrix of order \(r\) with zero kernel and dense range.

2. Suppose \(H\) is torsion-free.
   Fix \(b>0\).
   For a normalized multiplier \(\sigma\), write \(u=\sup_{g,h}|\sigma(g,h)-1|\).
   When \(u\) is sufficiently small, all twisted ranks \(r\le b\) satisfy
   \[
                       \operatorname{dist}(r,\mathbb Z)\le C u .      \tag{2}
   \]
   In particular for all sufficiently small \(u\), every nonzero scalar satisfying C1162 (1) has rank greater than \(1/2\).
   No two nonzero such scalars have zero product.
   The constants and thresholds use only \(b,\eta\) and upper bounds on hyperbolicity and valence, with \(b=1\) for the scalar assertion.
   One can first change the cocycle by a unitary coboundary.

   For any fixed bounded normalized integer two-cocycle \(c\) on \(H\), the algebra with multiplier \(\zeta^{c(g,h)}\) and finite support is a domain over \(\mathbb C\) for every root of unity \(\zeta\) of sufficiently large order.
   It is also a domain whenever \(\zeta\in\mathbb C^\times\) is transcendental over \(\mathbb Q\).
   These last statements concern algebraic products.

3. Suppose there is a model \(Y\) for \(\underline EH\) of dimension at most three.
   Require that for every two-cell stabilizer \(F\), complexification of real representations surject onto the complex representation group \(R_{\mathbb C}(F)\).
   For every three-cell stabilizer require that extension of complex representations to quaternionic ones surject onto \(R_{\mathbb H}(F)\).
   In particular both requirements hold when stabilizers of cells of dimension at least two are trivial.
   They also hold when each such stabilizer is an elementary abelian two-group.
   No further restrictions on edge or vertex stabilizers are needed.
   Then for ordinary multiplication,
   \[
       d r\in\mathbb Z\quad\text{for real entries},\qquad
       2d r\in\mathbb Z\quad\text{for complex entries}.             \tag{3}
   \]
   If \(d\) is odd, \(dr\in\mathbb Z\) for complex entries as well.
   This gives the exact complex rank denominator for all such \(H\) with odd \(d\).

   For example, take any of the branched cover groups \(H_W\) of [Kropholler and Vankov, Section 4](../audits/literature/KV23/readme.md#yin).
   For nonempty \(W\) one has \(d=p\), the branching prime.
   The same conclusions apply to every subgroup with its own \(d\).
   The argument leaves a possible factor of two for complex ranks when \(p=2\).

## Argument

### Assembly and ranks

For finiteness of \(d\), take a finite subgroup \(F\).
The orbit \(O\) of a vertex under \(F\) is finite.
The integer-valued function \(v\mapsto\max_{w\in O}d_X(v,w)\) has a minimum \(R\).
Any two minimizers \(x,y\) are at distance at most \(4\delta+2\), with the product convention for hyperbolicity in C1162.
In fact take a vertex \(m\) nearest their geodesic midpoint.
For each \(w\in O\) the product inequality at \(m\), with \((x|y)_m=0\), gives \(\min((x|w)_m,(y|w)_m)\le\delta\).
Consequently \(d_X(m,w)\le R-\lfloor d_X(x,y)/2\rfloor+2\delta\), proving the claim by minimality.
The orbit of any minimizer lies in this bounded ball.
Freeness bounds \(|F|\) by its cardinality, uniformly over \(F\).

The orbit length rapid decay estimate of [C1162 (5)](Yin_C_A1162_v1.md#summing-a-kernel-over-orbits) gives [C1163 (2)](Yin_C_A1163_v1.md#statement) by restricting the polynomially weighted estimate to balls.
The left action \(g\cdot x=xg^{-1}\) has the same length.
Thus the ordinary complex Baum–Connes assembly map is an isomorphism in all degrees.
By [BCM04, Theorem 6.3](../audits/literature/BCM04/Yin_U001.md#assembly-trace) the summed trace on the image in degree zero takes values in the subring of \(\mathbb Q\) generated by reciprocals of finite subgroup orders, namely \(\mathbb Z[1/d]\).
Use (2) of C1162 for the trivial multiplier.
This proves (1).

In the torsion-free case start with no rows and as long as the kernel is too large choose an original row acting nontrivially on it.
Each addition reduces the kernel dimension by a positive integer at most one by polar decomposition on that kernel.
After \(r\) choices the dimensions agree and the kernels agree by faithfulness.
The selected matrix has dense range.
For an original finite matrix apply the same procedure to the adjoint of the selected matrix.
The length is symmetric and the adjoint is still finite in matrix size, with the same exponent.
It has zero kernel.
Taking adjoints back gives the required columns.

### Near ordinary multiplication

By [C1162 (3)](Yin_C_A1162_v1.md#statement), the twisted rank is within \(C u\) of the trace of an ordinary projection.
This proves (2).
For \(b=1\), every positive scalar rank has a uniform positive lower bound by C1162.
Choosing \(Cu\) smaller than both this bound and \(1/2\) gives the scalar assertion since a nonzero coefficient family acts nontrivially at the identity.
The ranks of two scalars with zero product sum to at most one by containment of the image in the kernel.
A coboundary rescales individual basis elements by unit complex numbers and induces a trace-preserving isomorphism by a diagonal unitary.

For \(\zeta=e^{2\pi i/q}\) take \(u\le2\pi\|c\|_\infty/q\).
For a different primitive root of the same order, a zero product with finite supports would give one at this root.
Indeed extend the cyclotomic isomorphism to a field embedding of the finitely generated coefficient field into \(\mathbb C\) by choosing algebraically independent images of a transcendence basis and extending over the remaining finite extension.
The same reasoning sends any transcendental parameter to a transcendental unit complex number arbitrarily near \(1\).
No continuity in the coefficients under this field embedding is needed.

### Real assembly

Here we use the following established inputs at statement level.
For a discrete group, the complex assembly isomorphism in all degrees implies the real one by [Schick, Corollary 2.13](../audits/literature/Sch04/readme.md#yin), also [Lück and Reich, Proposition 103](../literature/pdf/LR05.pdf#page=61).
We use it with trivial real coefficients.
In the notation directly above that proposition on printed p. 763, the domain in degree zero is the equivariant homology of the proper classifying space for the theory with orbit value \(KO_j(C^*_{r,\mathbb R}(F))\) at \(H/F\).
The assembly map is induced by collapse to a point.
On an orbit with finite stabilizer this is induction along \(F\subset H\), hence the map of real group algebras on \(KO_0\).
See [LR05, Section 2.7](../literature/pdf/LR05.pdf#page=89) for the induction structure and [Hughes, Sections 2.4–2.5](../literature/pdf/Hug21--arxiv-v4.pdf#page=5) for the real orbit groups and the orbit category convention.
We use assembly from the family of finite subgroups.
The map from the trivial family into this domain is not needed.
These inputs concern the assembly map and the coefficient calculation, without a new inspection of their proofs.

For the \(j\)-skeleton of \(Y\) relative to the preceding one, the equivariant homology in degree zero is
\[
           \bigoplus_{\text{orbits of }j\text{-cells with stabilizer }F}
                        KO_{-j}(C^*_{r,\mathbb R}(F)).
\]
This follows by excision and suspension for the cell pairs.
The direct sum is valid also for infinitely many orbits, or one can use the directed union of finite collections of orbit cells and their faces.
In the [finite group table on p. 5](../audits/literature/Hug21/readme.md#yin), the three degrees \(-1,-2,-3\) are respectively
\[
            0,\qquad
            R_{\mathbb C}(F)/\operatorname{im}R_{\mathbb R}(F),\qquad
            R_{\mathbb H}(F)/\operatorname{im}R_{\mathbb C}(F).
\]
Here the maps are the scalar extensions in the statement.
They are surjective for elementary abelian two-groups since commuting involutions split into simultaneous sign spaces over each of the three scalar rings.
Under the assumptions in part 3 each positive skeleton has zero relative group in degree zero.
The exact sequences of pairs show that the zero-skeleton surjects in degree zero.
Using real assembly, every \(KO_0\) class over the reduced real algebra is therefore a sum of images of classes at finite stabilizers.

Complexify and take summed trace.
On a matrix projection over \(\mathbb R F\) this gives its ordinary linear rank in the complexified regular representation of \(F\), divided by \(|F|\), since all group-position diagonal entries agree.
Induction preserves this trace by evaluation at the identity.
Taking differences proves the bound \(1/d\) on the lattice of these traces, in the sense that all lie in \(d^{-1}\mathbb Z\).

For real input in C1162, the kernel and its orthogonal complement are invariant under entrywise conjugation.
We can take the projection produced there real.
To see this first restrict the compact convex Gram set to its conjugation-fixed part and obtain (7) there.
For a conjugation-fixed Gram, each resolvent test with a general Gram has the same value as for its conjugation average, since the trace of the product of two positive operators is real.
Thus all tests hold.
If the selected Gram is represented by rows \(M_c\), replace those rows by the positive square roots of the averages of \(M_c^*M_c\) and their conjugates.
These rows are real, and their translated Gram is the chosen one.
Hence the resulting range projection is real.
The distance cutoff, block singular value cutoff, choice of bases in the retained spaces and rounding can all be performed over the reals.
The final spectral projection is real by real continuous functional calculus on the separated spectrum.
This proves the first assertion of (3).

For a complex projection \(P\) furnished by (2) of C1162 in the untwisted case, write \(P=P_1+iP_2\) by coefficient conjugation.
Then
\[
                      \begin{pmatrix}P_1&-P_2\\P_2&P_1\end{pmatrix}
\]
is a real projection of twice its trace.
This proves the second assertion of (3).
If \(d\) is odd, (1) excludes the remaining factor two.
The least common denominator cannot drop below \(d\), by the projections averaging each finite subgroup.

### Branched covers

In the [construction on pp. 105–107 of KV23](../literature/pdf/KV23.pdf#page=5) we use the complete two-dimensional \(\mathrm{CAT}(0)\) cube complex \(Y_W\), and the free graph action in [Lemma 4.1](../literature/pdf/KV23.pdf#page=6).
The latter supplies the action for C1162.
The former is a model for proper actions, as follows.

The action on \(Y_W\) is free away from the branched vertices.
At a vertex over \(w\in W\) the stabilizer is the monodromy image of the fundamental group of the link.
Indeed the components above the punctured neighborhood correspond to cosets of this image in the deck group and completion adds one vertex per component.
The subgroup killed by the added disks contains the kernel defining the cyclic \(p\)-fold link cover, so the image has order at most \(p\) and is cyclic.
By [Lemma 4.2](../literature/pdf/KV23.pdf#page=7) its indicated generator is nontrivial, hence the order is \(p\).
I use the branched complex and these two lemmas as published inputs.
I checked the construction, including the link quotient and the graph description, without rechecking the construction of the underlying Morse function.

Finite subgroups have nonempty contractible fixed point sets.
In fact the maximum squared distance to a finite orbit has a unique minimizer, by the midpoint inequality and completeness.
That inequality makes a minimizing sequence Cauchy and shows uniqueness.
The minimizer is fixed and the fixed set is convex.
All stabilizers are finite, so no infinite subgroup fixes a point.
Use subdivision to take an equivariant CW structure without inversions.
No positive-dimensional open cell has a nontrivial stabilizer, and the same facts hold for every subgroup on restriction.
This verifies all the claimed hypotheses and computes \(d\) when \(W\ne\varnothing\).

## Current assessment

[Selected decision](#decision-reviewed-graph-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:52 |
| status | open |
| reason | The integral ranks, twisted domain assertion and application of real assembly need independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts including the uniform scope, domain assertion and branched cover groups. |
| argument | [Argument](#argument) | Assembly, perturbation and algebraic embeddings, cellular proof, real choices and stabilizers. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Projection construction, estimates, the Gram argument and rapid decay. |
| dependency | [C1163](Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Ordinary assembly on a graph with rapid decay. |
| dependency | [CO19](../audits/literature/CO19/readme.md#yin) | Description of the class by a graph action. |
| dependency | [BCM04](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Prime restriction on the image of ordinary assembly. |
| dependency | [Sch04](../audits/literature/Sch04/readme.md#yin) | Real assembly isomorphism from complex assembly. |
| dependency | [LR05](../literature/pdf/LR05.pdf#page=61) | Real equivariant homology and induction convention. |
| dependency | [Hug21](../audits/literature/Hug21/readme.md#yin) | Orbit values, grading and finite stabilizers. |
| dependency | [KV23](../literature/pdf/KV23.pdf#page=6) | Construction and Lemmas 4.1 and 4.2 on the graph and branched cover. |
| support | [BMM26](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) | Comparison with the untwisted result for subgroups of a hyperbolic group. |

### Decision reviewed-graph-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:00 |
| status | proved |
| reason | I accept all three parts after comparison with the independent checks of graph actions, assembly, representations, real projection tests and branched covers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts including the uniform scope, domain assertion and branched cover groups. |
| argument | [Argument](#argument) | Assembly, perturbation and algebraic embeddings, cellular proof, real choices and stabilizers. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Projection construction, estimates, the Gram argument and rapid decay. |
| dependency | [C1163](Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Ordinary assembly on a graph with rapid decay. |
| dependency | [CO19](../audits/literature/CO19/readme.md#yin) | Description of the class by a graph action. |
| dependency | [BCM04](../audits/literature/BCM04/Yin_U001.md#assembly-trace) | Prime restriction on the image of ordinary assembly. |
| dependency | [Sch04](../audits/literature/Sch04/readme.md#yin) | Real assembly isomorphism from complex assembly. |
| dependency | [LR05](../literature/pdf/LR05.pdf#page=61) | Real equivariant homology and induction convention. |
| dependency | [Hug21](../audits/literature/Hug21/readme.md#yin) | Orbit values, grading and finite stabilizers. |
| dependency | [KV23](../literature/pdf/KV23.pdf#page=6) | Construction and Lemmas 4.1 and 4.2 on the graph and branched cover. |
| support | [BMM26](../audits/literature/BMM26/Yin_U001.md#bmm26-u001) | Comparison with the untwisted result for subgroups of a hyperbolic group. |
| review | [R1116](../audits/reviews/Yin_R_A1116_v1.md#finding) | Ordinary ranks, uniform perturbation, algebraic twists, cellular conditions, the possible factor of two and the examples. |
