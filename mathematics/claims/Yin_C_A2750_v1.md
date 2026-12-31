---
author: Yin
---

# Kernel vectors on cosets of amenable subgroups at a tracial limit

For A0006 v2 on S49, [C2749](Yin_C_A2749_v1.md#statement) retains certain rational kernel columns under integer rank hypotheses.
We give a test directly on square summable kernel vectors without either the rationality or rank requirements.
The coset subgroups may have arbitrary intersections.
They need not arise from a single amenable action as in [C811](Yin_C_A0811_v1.md#statement).

## Statement

### Trace and relation hypotheses

Let \(G\) be a discrete group on a finite marking and \(u_l\) unitary tuples of the same length in finite von Neumann algebras with faithful normal tracial states.
Use the regular probability trace on \(G\), left convolution, and the sum trace on matrices in all the algebras.
Take ranks of closed ranges.
Assume, for every word \(w\),
\[
   \tau_l(w(u_l))\longrightarrow\mathbf1_{\{w(G)=1\}},\qquad
   \operatorname{rk}(w(u_l)-I)\longrightarrow0
                                      \quad\text{if }w(G)=1 .         \tag{1}
\]
In particular convergent group markings with the indicated limit satisfy (1).

Let \(A\) be a fixed \(m\)-by-\(n\) complex word matrix.
Write \(A_G,A_l\) for the corresponding operators.
Let \(h\) be the dimension of the closed right invariant span of all vectors in \(\ker A_G\) whose coordinate supports are contained in finite unions of **left** cosets of amenable subgroups.
The supports are the ordinary group positions of the square summable vectors.
The subgroups and cosets may vary with the vector and coordinate.
Then
\[
          \boxed{\quad
             \operatorname{rk} A_G\ \le\ \liminf_l\operatorname{rk} A_l
                     \ \le\ \limsup_l\operatorname{rk} A_l\ \le\ n-h .
                    \quad}                                           \tag{2}
\]
The corresponding estimate using the adjoint kernel holds with the number of outputs \(m\).

In particular, if ranks on the sequence tend to \(n\), there is no nonzero vector of the indicated kind at the limit.
If the vectors span the whole kernel under right translations, ranks converge.
For integral word matrices on convergent torsion-free markings the latter condition implies bounded negative logarithmic integrals, with zero omitted, under [C2733, assertion 1](Yin_C_A2733_v1.md#marked-groups-and-low-mass).
This last implication requires that additional assumption.
Equation (2) does not require integer ranks, torsion-freeness or a common rank denominator on any subgroup.

### Simultaneous approximation

Use \(U_H,R_H,E_H\) as in C2747 for the affiliated algebra, the regular closure of \(\mathbb C H\), and its rank closure.
Identify square summable functions with affiliated elements in trace \(L^2\).
A fact used for (2) is the following approximation on any finite family of amenable subgroups closed under intersections.
For any finite lists of \(x\in\ell^2(H)\) on these subgroups and any \(\epsilon>0\), there are finitely many families of maps
\[
          P_H^i:\ell^2(H)\longrightarrow E_H,
              \qquad z_i\in U_G,
\]
with each family right \(\mathbb C H\)-linear on each subgroup and compatible under inclusions by extension by zero, such that
\[
            \operatorname{rk}\left(x-\sum_i z_i P_H^i(x)\right)
                                      <\epsilon                     \tag{3}
\]
on all the prescribed lists.
The left multipliers are shared by all the lists.
We impose no normalization on the maps.

## Argument

### Approximation on an entire finite family

Use [C2747](Yin_C_A2747_v1.md#the-module-criterion), so each \(E_H\) here is an injective right \(\mathbb C H\)-module.
The proof of (3) is by induction on the size of the family, starting with the empty family.
Remove one maximal member \(H\).
The remaining family is closed under intersections.
Let
\[
             W=\sum_{K<H}\ell^2(K)\mathbb C H\subseteq\ell^2(H),
\]
using just the other members of the family contained in \(H\).
For any compatible family on the remaining groups there is a prescribed map on \(W\) sending \(b g\) to \(P_K(b)g\) for \(b\in\ell^2(K), g\in H\).
This is well defined by [the partition argument in C2747](Yin_C_A2747_v1.md#compatibility-on-finite-families).
For a relation, restrict the finitely many translated functions to each part having the same list of contributing cosets.
Translation back by a representative gives a relation on the intersection subgroup, with all restricted functions still square summable.
Compatibility and right linearity therefore preserve this relation.
The prescribed map is right linear and extends to \(\ell^2(H)\) by injectivity.

Collect the requested functions at \(H\) as a row \(x\) of length \(d\).
If empty, just extend the maps given by induction.
Otherwise let \(q\) be the join of the range projections of all columns \(c\in(\mathbb C H)^d\) such that \(x c\in W\), and set \(\pi=I_d-q\).
Each finite join is \(B B^\dagger\) for the matrix of the corresponding columns, using the matrix relative inverse, and belongs to \(M_d(R_H)\).
Finite joins approximate \(q\) in rank by normality of the summed trace.
Thus \(q,\pi\in M_d(E_H)\), since the rank difference bounds the rank of each entry difference.

Each row \(r\) of \(\pi\) gives a map at \(H\) vanishing on \(W\) and sending the tuple \(x\) to \(r\).
Indeed the prescription
\[
                        w+x c\longmapsto r c
            \qquad(w\in W,\ c\in(\mathbb C H)^d)
\]
is consistent by the definition of \(q\), and extends by injectivity.
On every other group use the zero map.
This gives a compatible family since \(H\) was maximal.

Choose \(B\) as above so that \(p=B B^\dagger\) satisfies \(\mathrm t(q-p)<\epsilon/2\), using \(\mathrm t\) for the summed trace.
One can include the zero column.
Express the entries of \(xB\) as finite sums of translates of functions on the smaller subgroups.
Apply induction simultaneously to these finitely many functions and all the earlier lists on the remaining groups.
Use a tolerance smaller than \(\epsilon\) and than \(\epsilon/(2(N+1))\), where \(N\) counts the translated terms in these expressions.
Extend each resulting family to \(H\) as above.
Write \(y\) for the resulting approximation \(\sum_i z_i P_H^i(x)\) before correction.
Then
\[
                 \operatorname{rk}((x-y)B)<\epsilon/2
\]
by right linearity and subadditivity of rank on sums and concatenations.
Add the families for the rows of \(\pi\) with the entries of \(x-y\) as their respective left multipliers.
This changes only the approximation on \(H\).
The remaining error is \((x-y)q\), with rank at most
\[
             \operatorname{rk}((x-y)B B^\dagger)+\mathrm t(q-p)
                                          <\epsilon .
\]
This proves (3) since the rank of the row bounds the ranks of its entries.

### Carrying the subgroup rings to the sequence

Work in \(\mathcal Q\), the direct product of the affiliated algebras at the finite indices modulo the ideal of sequences with rank tending to zero.
Use distance given by the upper limit of rank distances.
For matrices, vanishing entrywise in this metric is equivalent to vanishing for the whole matrix by the bounds with entry ranks and their sum.
The space is complete.
Indeed take a subsequence of a Cauchy sequence, with successive distances less than \(2^{-j}\), and fix representatives.
Choose strictly increasing thresholds \(N_j\) such that at every index \(l\ge N_j\) the rank distance of representatives \(j,j+1\) is at most \(2^{-j}\).
At \(N_j\le l<N_{j+1}\) use representative \(j\), with arbitrary initial values.
Telescoping bounds its distance from the \(j\)-th class by \(\sum_{k\ge j}2^{-k}\).
This gives convergence, including for the original sequence.
Addition, multiplication and adjoint are continuous by the rank inequalities.

By (1), word lifts give a star homomorphism from \(\mathbb C G\) into \(\mathcal Q\).
Each polynomial matrix has lower limit of ranks at least its rank at \(G\).
Indeed the trace moments of the Gram matrices converge by (1), on a common compact spectral interval since the generators are unitary.
Thus the mass at zero is upper semicontinuous.
On an amenable subgroup \(H\) there is equality in the limit.
For any matrix there choose finitely many polynomial kernel columns with joint rank arbitrarily close to the nullity by [C1 v2 (3)](Yin_C_A0001_v2.md#rational-kernel-localization), working first in the subgroup of the finitely many labels.
Their equations hold modulo rank tending to zero by the homomorphism just obtained.
Their joint rank has the asserted lower limit bound.
Use the inequality
\[
             \operatorname{rk} Z\le \nu(A')+\operatorname{rk}(A' Z)      \tag{4}
\]
for each compatible product, with \(\nu\) denoting nullity.
It follows by intersecting the range module of \(Z\) with the kernel of \(A'\), or by restriction to the range projection and relative inversion.
This proves convergence of ranks on \(H\).

Consequently there are compatible isometric homomorphisms \(E_H\to\mathcal Q\) for the amenable subgroups here.
First evaluate regular expressions, using relative inverses at each index.
The graph systems of [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) are built by sums and compositions and the equations for the initial support and the least squares solution.
They give the graph after every substitution of the group letters by unitaries, provided the same word expressions are used everywhere in building the system and adjoints.
A matrix rank is the nullity of that system minus its nullity with output set to zero.
Both nullities converge by the result on \(H\).
This also applies to differences of expressions, so evaluation is well defined in \(\mathcal Q\), preserves operations and ranks, and agrees on common subgroup expressions.
Completeness then supplies the extension to the rank closures.
For every fixed matrix over one such \(E_H\), the ranks of representatives of its image converge to its rank by approximation by regular expressions and the triangle inequality for rank distances.

We also need the following one-sided assertion for different subgroups.
If the entries of a matrix \(Y\) are given as finite sums of right translates of entries in various \(E_H\), take the corresponding sum in \(\mathcal Q\) using this presentation.
For any representatives \(Y_l\) of the resulting matrix,
\[
                         \liminf_l\operatorname{rk} Y_l
                                      \ \ge\ \operatorname{rk}Y.       \tag{5}
\]
It suffices by entrywise rank approximation to prove this for \(R_H\) in place of \(E_H\), since the individual rank errors transfer and their total bounds the error for the matrix.

For each occurrence of a subgroup coefficient use a graph system for that regular expression over its own subgroup.
Feed its input the corresponding input coordinate multiplied on the left by the prescribed translating unitary, and sum the outputs as required for \(Y\).
Use separate auxiliary variables at every occurrence.
For the combined system with output unconstrained, the projection onto the input module is onto.
The kernel of this projection is the direct sum of the local graph systems' solution modules with input zero, since all the operations of translation and summation have their outputs prescribed by their inputs.
Thus its nullity is the input size plus a sum of local nullities, at the limit and after every substitution.
These numbers converge.
The combined system with output zero is still polynomial over the whole marking, so its nullity has upper limit at most the value at \(G\).
Taking the difference proves (5).
This argument does not require that the ranks of all matrices over the group generated by the subgroups converge.

### Keeping the dimension of the chosen solutions

Take finitely many kernel vectors as in the statement, using columns, and write \(X\) for the matrix of their adjoint rows as elements of trace \(L^2\).
They satisfy \(X A_G^*=0\), since multiplying square summable functions by group polynomials computes the Hilbert kernel equation entrywise.
Their entries are supported on finite unions of right cosets of amenable subgroups.
Their joint rank is the dimension of the closed right invariant span of the original columns.
Indeed for any bounded projection \(p\) on the output coordinates of \(X^*\) in the group von Neumann algebra, \(pX^*=X^*\) is equivalent by the trace square norm to fixing all the corresponding vectors.
Such a projection then fixes all their right translates.
The projection onto their closed invariant span itself belongs to that algebra by right invariance, so it is the range projection of \(X^*\).

Choose once and for all a splitting of each entry into its square summable parts on the prescribed cosets by assigning each position to one of them.
Close the resulting finite family of subgroups under intersections.
Apply (3) on the lists of functions after removing their right translates.
For each family \(P^i\), let \(Y_i\) be the matrix obtained by applying the maps to these parts and restoring the right translates.
With the approximation tolerances taken sufficiently small, \(\sum_i z_i Y_i\) differs from \(X\) by arbitrarily small matrix rank, with each \(z_i\) acting diagonally on the left.
Consequently the vertical stack \(Y\) of the \(Y_i\) has rank at least \(\operatorname{rk}X-\eta\) for any prescribed \(\eta>0\).

The chosen presentations satisfy \(Y_i A_G^*=0\), and their indicated images in \(\mathcal Q\) satisfy the same relation there.
Indeed the original equations on the functions were finite sums of translated parts, since the right coefficients are polynomials.
Partitioning the finitely many output cosets as in the proof of (3) gives a zero sum of square summable functions pulled back to each intersection subgroup.
There the maps are linear.
Compatibility, right linearity and multiplication by the translating labels reassemble these cancellations into the required equations.
The exact same finite identities hold in \(\mathcal Q\) by compatibility of its subgroup homomorphisms and the word relations.
No assertion of preservation of arbitrary relations between the different \(E_H\) is needed.

For representatives \(Y_l\) of the lifted stack we have \(\operatorname{rk}(Y_l A_l^*)\to0\).
Use (4) on \(A_l Y_l^*\) and (5) to obtain
\[
           \liminf_l \nu(A_l)\ge\operatorname{rk}Y
                                             \ge\operatorname{rk}X-\eta.
\]
Let \(\eta\) decrease to zero and take the supremum over finite families of vectors, which gives \(h\) by normality of the trace.
This proves (2).
For the additional assertion C2733 gives integer ranks on torsion-free groups, so convergence of ranks is eventual equality and the local bound there applies.

## Current assessment

[Selected decision](#decision-reviewed-coset-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bound at a tracial limit from arbitrary finite amenable coset covers of individual kernel vectors, and simultaneous approximation (3). |
| argument | [Argument](#argument) | Approximation by compatible module maps, passage of regular expressions and the lower rank limit, preservation of the specified solutions and their dimension. |
| dependency | [C2747](Yin_C_A2747_v1.md#decision-reviewed-amenable-cosets) | Injectivity into the rank closures and compatible extension through a finite partition. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Polynomial columns dense in group-ring kernels on the finitely generated amenable support subgroup. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Systems for the graphs of regular operations and relative inverses in finite tracial algebras. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local logarithm bound and integer ranks under the additional assumption. |
| support | [C2749](Yin_C_A2749_v1.md#decision-reviewed-fractions-at-the-limit) | Comparison with the rational kernel test. |
| support | [C811](Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) | Comparison with the transfer to stabilizers of an amenable action. |

### Decision reviewed-coset-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:48 |
| status | proved |
| reason | The independent review confirms simultaneous approximation on the chosen finite family and the lower limit for sums from different rank closures. Equation (2) requires the trace and relator tests only. The logarithm conclusion uses C2733 beyond those tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank bound at a tracial limit from arbitrary finite amenable coset covers of individual kernel vectors, and simultaneous approximation (3). |
| argument | [Argument](#argument) | Approximation by compatible module maps, passage of regular expressions and the lower rank limit, preservation of the specified solutions and their dimension. |
| dependency | [C2747](Yin_C_A2747_v1.md#decision-reviewed-amenable-cosets) | Injectivity into the rank closures and compatible extension through a finite partition. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Polynomial columns dense in group-ring kernels on the finitely generated amenable support subgroup. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Systems for the graphs of regular operations and relative inverses in finite tracial algebras. |
| dependency | [C2733](Yin_C_A2733_v1.md#decision-reviewed-local-low-mass) | Local logarithm bound and integer ranks under the additional assumption. |
| support | [C2749](Yin_C_A2749_v1.md#decision-reviewed-fractions-at-the-limit) | Comparison with the rational kernel test. |
| support | [C811](Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) | Comparison with the transfer to stabilizers of an amenable action. |
| review | [R2735](../audits/reviews/Yin_R_A2735_v1.md#finding) | Entire proof and both conclusions including arbitrary amenable cosets, rank closure and the passage to kernel dimension. |
