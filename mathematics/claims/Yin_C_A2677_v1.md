---
author: Yin
---

# Integral matrix approximation forces approximate permutation actions with group labels

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), a finite tuple can pass every site rationality test and still admit no joint moment approximation by integral matrices over torsion-free groups, even with no bound on their order.
We identify exactly the group approximation property tested by these tuples.

## Statement

Take a finitely generated group \(\Delta\), a group \(A\) of order \(L<\infty\) acting on it by automorphisms, and \(G=\Delta\times\mathbb Z^A\) with the regular left permutation action on the abelian generators \(z_a\).
Use \(z=z_1\) at the identity of \(A\).
Let \(\mathcal T\) be the finite list (1) of [C2675](Yin_C_A2675_v1.md#statement) for any finite symmetric generating set of \(G\).
It consists of elementary symmetric polynomials in the \(z_a\), sums over \(A\) of coordinate monomials with exponents between zero and \(L-1\), and sums over \(A\) of \(g z^r\) on the generators for \(0\le r<L\).
Count repetitions in all sums.

Let \(D\) be either \(\mathbb Z\) or \(\mathbb Z[i]\), with unit group \(\mathcal U\).
For \(s\ge1\) and a group \(H\), use the monomial unitary group of matrices of order \(s\) with the single nonzero entry in each row and column in \(\mathcal U H\).
The distance is the fraction of different columns, counting the row index, phase and group label.
This metric is invariant on both sides by multiplication by monomial matrices.

The following conditions are equivalent.

1. The joint star moments of \(\mathcal T\) are limits of joint star moments of tuples in \(M_{s_p}(D H_p)\) for torsion-free groups \(H_p\) and arbitrary orders \(s_p\), using the regular trace on groups and normalized trace on matrices.
2. There are maps \(\sigma_p\) from \(G\) to such monomial groups over torsion-free groups, sending the identity to the identity, with
   \[
        d(\sigma_p(g)\sigma_p(h),\sigma_p(gh))\to0,\qquad
        \liminf_p d(\sigma_p(g),I)\ge\tfrac12\quad(g\ne1).            \tag{1}
   \]
   The first limit is required for every fixed \(g,h\).
3. Joint moment approximation as in 1 holds for all the group elements of \(G\) simultaneously.

In the direction 1 to 2 one may take orders \(Ls_p\) and the very same \(H_p\) on a subsequence.
In 3 one may take the group element approximants monomial.
The existence conditions are unchanged on passing between the two indicated coefficient rings.

Condition 1 implies that the intersection of the kernels of all homomorphisms from \(G\) into sofic groups is torsion-free.
Thus the finitely presented example of [C2674](Yin_C_A2674_v1.md#statement) fails 1 even over \(\mathbb Z[i]\).
In particular, for that fixed tuple there are a finite word length \(b\) and \(\epsilon>0\) such that **every** integral or Gaussian integral tuple of **any** order over **any** torsion-free group differs from the original in some star moment through length \(b\) by at least \(\epsilon\).
All site functions of [C2669](Yin_C_A2669_v1.md#statement) are rational on its full invariant ring.
Neither the length nor the gap is claimed to be effective.
This excludes a simultaneous approximation of the tuple, without giving a logarithmic lower bound or excluding individual spectral approximations.

## Argument

### Layers on a limiting graph

Assume 1.
By [C2675](Yin_C_A2675_v1.md#statement) we can include every orbit sum \(S(g)=\sum_{\alpha\in A}\alpha(g)\), retaining a subsequence of the orders and groups.
Trim and take a local limit with all these colors as in that proof.
On each approximating graph the vertex set is
\(I_p=\{1,\ldots,s_p\}\times H_p\), with simultaneous right translation by \(H_p\).
For a fixed color the row and column degrees are bounded independently of \(p\).
In the limit the component of a uniform root satisfies (2) of C2675 for all pairs of vertices.
The operators \(F(g)\) of the orbit sums come from a representation of \(G\) on a larger space by restriction of the sums to a common reducing subspace.

Use the kernel
\[
                     \langle v(g,i),v(h,j)\rangle=F(g^{-1}h)_{ij}
\]
on the component vertices.
It is positive by restriction of the Gram of the columns \((\alpha(g))_{\alpha\in A}\) in the larger representation.
The condition \(F(1)=L I\) holds.
Let \(P(a)\) denote the projection onto the span at \(a\in G\).
For the scaled projection \(L P(z^m)\), its pairing on the same pair of generators is the corresponding coefficient of
\(F(g^{-1}z^m)F(z^{-m}h)\).
The source difference from \(S(g^{-1}h)\) is
\[
           \sum_{\beta\ne1}
                 S\big(g^{-1}\beta(h)(z/z_\beta)^m\big).
\]
In each term the powers are powers of nonconstant central coordinate monomials, also after permuting the coordinates.
Absolute continuity in [C2675](Yin_C_A2675_v1.md#the-circle-measures-at-a-vertex) gives weak convergence to zero in both directions.
By density and the norm bound \(L\) this gives (3) of [C2676](Yin_C_A2676_v1.md#statement) with \(u=z\).

Consequently almost surely the supports of \(v(1,i)\) partition an orthonormal basis into parts of size \(L\), and the action of \(G\) permutes the basis up to phases in \(\mathcal U\).
Use the orientation in which \(v(1,i)\) has coefficient one on all its lines.
We will read this action from finite neighborhoods.
All comparisons in the following rules use just the displayed kernel entries, so the rules make sense on the approximating graphs without assuming they have such a basis.

### A finite comparison rule

Choose positive integers \(m,r,l\) successively.
For a vertex \(i\) use the \(j\)'s with \(F(z^m)_{ij}\ne0\) as slots, provided there are exactly \(L\) and every entry is a unit in \(D\).
Call such \(i\) valid.
At other vertices reserve \(L\) formal slots without making any proposals.
At a valid vertex the pair
\[
                           v(1,i),\quad v(z^m,j)                     \tag{2}
\]
describes a slot.
On the limiting graph it singles out one common basis line.
Indeed each nonzero pairing requires a common line and there are just \(L\) lines at the first vector, allocated disjointly in the second layer.
All lines are accounted for.
The condition is eventually satisfied as \(m\to\infty\) at each fixed vertex by C2676.

For \(g\in G\) send a slot represented by (2) to a proposed output slot as follows.
On the limit graph the desired line is the common line of
\[
                           v(g,i),\quad v(g z^m,j),                  \tag{3}
\]
by translation.
For any two displayed vectors and any comparison layer \(z^a\), test for a unique index \(k\) with both pairings against \(v(z^a,k)\) nonzero.
A test requiring such an index fails if it is absent or not unique.

1. Find this index for (3) at \(a=r\).
   List all valid output slots \((i',j')\) for which both \(v(1,i')\) and \(v(z^m,j')\) pair nontrivially with this \(v(z^r,k)\).
2. At \(a=l\) find the comparison index for (3) and separately for every listed pair.
   Require a unique candidate with the same index as (3).
   For the common index \(q\) propose this slot with phase
   \[
        \frac{\langle v(z^l,q),v(g,i)\rangle}
             {\langle v(z^l,q),v(1,i')\rangle}.                       \tag{4}
   \]
   Require this ratio to be in \(\mathcal U\).
   If a required test fails, make no proposal.

Each search is local.
For example the first list uses the neighbors of the comparison vertex for two fixed colors, followed by the slot test at those neighbors.
The degrees and numbers of tests are bounded for fixed parameters.
Only finitely many colors are needed for a fixed finite set of group elements.
In particular the rule is equivariant under right translation on every approximating graph.

To verify the rule in the limit, fix a valid input for which the desired line at the output belongs to a valid vertex \(i'\).
The partition ensures a unique corresponding \(j'\).
For all sufficiently large \(r\), the comparison in step 1 succeeds and includes this candidate, by the finite-list assertion of C2676 applied to both pairs.
Keep \(r\) fixed, so the entire finite list is fixed.
Next take \(l\) sufficiently large for all the candidate pairs and (3).
Their comparison indices now distinguish every distinct common line by the same assertion.
Only the desired pair remains.
The numerator and denominator of (4) have the same unit factor from the comparison layer, so (4) gives the coefficient of the transported oriented basis vector in the orientation at its destination.
Using a fresh layer for step 2 avoids having to bound the number of accidental coincidences between two moving lists.

### Transfer to monomial matrices

Use a finite symmetric set of elements containing the identity and including the products to be tested.
Keep a proposed arrow for \(g\) only when the rule for \(g^{-1}\) proposes the reverse arrow with inverse phase.
This is a local condition and yields a partial injection on the slots, since the reverse proposal is unique.
Take the identity map for the identity element.

At the root test that all its slots are valid and that the arrows needed to check the selected products on them are retained and compose correctly, with phases.
For each nonidentity \(g\) in the test also require
\[
           \Re F(g)_{oo}\ \ge\ L-2 b_g(o),                             \tag{5}
\]
where \(b_g(o)\) counts the root slots sent to a different slot or with phase different from one.
Here the full vertex is compared, including the group coordinate on the approximating graphs.
On the limiting graph (5) holds for the actual action.
Indeed \(\Re\langle v(1,o),v(g,o)\rangle\) receives one for each unchanged line with phase one, and at worst minus one for each remaining line.
All tests are invariant under renaming the slots.

The probability of success on the limiting graph can be made arbitrarily close to one.
For a given component first consider the finitely many actual lines at the root and their translates along the selected products and single moves, including all inverse checks.
Their identity layer vertices are a fixed finite set, independent of \(m\).
All are valid for every sufficiently large \(m\).
With such an \(m\), take \(r\) large enough for all the needed first comparisons and then \(l\) large enough for the resulting finite lists.
Every required arrow now agrees with the actual action and (5) holds.
Thus the iterated lower limit of success indicators, first in \(l\), then \(r\), then \(m\), is one almost surely.
Fatou's lemma in this order proves the assertion about probabilities.
For fixed parameters success is a finite neighborhood event, so the probability is also close to one on all sufficiently late approximating graphs.

On \(I_p\) the slots carry a free right action of \(H_p\), with \(Ls_p\) orbits.
Number the slots at each vertex over the identity group coordinate and carry the numbering by right translation.
Each partial injection is equivariant on a union of whole orbits.
Complete it by matching the remaining source and target orbits bijectively and equivariantly, with unit phases, which is possible since the orbit counts on the two sides agree.
The resulting map of basis vectors defines a monomial matrix over \(D H_p\) of order \(Ls_p\).
Indeed an arrow at a representative specifies the row orbit, left multiplier and phase of that whole column.
Reverse completions can be chosen compatibly for distinct inverse elements, though no condition on the completion is needed at a successful root.

Suppose the root fails with probability at most \(\delta\).
Each tested multiplication law has column error at most \(\delta\) since every slot at a successful root passes.
For a fixed \(g\ne1\) write \(B_g\) for a uniform bound on the absolute diagonal entries of its trimmed color.
The normalized trace of that color tends to \(\tau_G(S(g))=0\).
Averaging (5) and using the lower bound \(-B_g\) on failed roots gives
\[
   \Re\operatorname{tr}_p F_p(g)
       \ge L(1-\delta)-2L\,d(\sigma_p(g),I)-B_g\delta .
\]
Here \(F_p\) denotes the trimmed operators and the distance counts the identity-coordinate columns, so a change of group label is counted even when the row orbit stays the same.
Exhaust the countable group and its multiplication tests, take \(\delta\to0\), and choose successive sufficiently late indices on the subsequence.
Set untested values to the identity.
This proves (1) with the claimed orders.

### Converse and obstruction

Assume 2.
First replace each column by \(|\mathcal U|\) columns indexed by \(\mathcal U\), using multiplication by the old phase to permute those indices and retaining the group label.
This is a homomorphism on the monomial groups preserving the stated distances and using only positive unit coefficients.
The normalized regular trace of a resulting matrix is exactly the fraction of unchanged columns.
Its \(q\)-fold tensor power over \(H_p^q\) has trace the \(q\)-th power of that fraction, and tensoring increases the distance between two such matrices by at most a factor \(q\) by counting the union of the bad coordinates.
The new groups are torsion-free.

For any finite word tests choose \(q\) large so that \((2/3)^q\) is as small as desired.
For all sufficiently large \(p\) each nonidentity group product in the test has original distance from the identity at least \(1/3\).
Also the approximating matrices evaluated on the words differ from those of the group products by an arbitrarily small distance before taking the fixed tensor power.
This follows by (1), bi-invariance and the inverse test with the identity product.
Trace errors on the new matrices are at most the fraction of different columns.
Thus these words have traces approaching their regular traces by a diagonal choice of \(q,p\), proving 3 with integral entries.
Linear expansion of fixed group polynomials gives 1.
This also proves the assertion comparing the two coefficient rings.

Project the monomial groups in 2 to the groups of phase permutations, forgetting the labels in \(H_p\).
This gives a homomorphism from \(G\) into the metric ultraproduct of finite permutation groups along a nonprincipal ultrafilter, using the same extra phase indices as above.
Here two permutation sequences are identified when their normalized Hamming distance tends to zero along the ultrafilter.
Its countable image is sofic.
Indeed on any fixed finite list of elements in the image choose representatives, transfer the finitely many multiplication tests with small error and keep a positive minimum distance for the nonidentity elements.
Taking sufficiently large fixed Cartesian powers of these finite permutation actions drives the nonidentity fixed fractions to zero, with the errors first taken correspondingly small.
This is the finite permutation approximation definition of soficity.

The kernel has no nonidentity torsion.
If \(g\) in the kernel has finite order \(b\), then on a fraction tending to one along the ultrafilter its phase and permutation are trivial.
By (1) the \(b\)-th power is also the identity on a fraction tending to one.
On the intersection the label in \(H_p\) has \(b\)-th power one and so is one.
This contradicts separation unless \(g=1\).
The intersection of the kernels in the statement is contained in this kernel.

For the example of C2674, \(G\) contains a copy of the group \(J\) given by [C2590](Yin_C_A2590_v1.md#embedding) with cyclic input of order two.
All homomorphisms from \(G\) to a sofic group kill its involution by restriction, so the approximation is impossible.
If the asserted finite uniform separation failed one could approximate all words through length \(p\) within \(1/p\), giving exactly the excluded sequence.
The site tests follow from C2674.

## Current assessment

[Selected decision](#decision-reviewed-permutation-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:08 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between moment approximations of the finite tuple and the full group, via approximate permutation actions with group labels. Torsion in the sofic radical gives a finite uniform separation for the example. |
| argument | [Argument](#argument) | Local comparison using three layers, equivariant completion on free right orbits, the trace separation estimate, tensor powers and passage to the phase permutation groups. |
| dependency | [C2675](Yin_C_A2675_v1.md#decision-reviewed-local-extension) | Finite list, local limit of all sums on the same groups, mass transport and absolutely continuous coordinate spectral measures. |
| dependency | [C2676](Yin_C_A2676_v1.md#decision-reviewed-rooted-incidence) | Rooted incidence theorem, phase ratios and eventual comparison for each finite list. |
| dependency | [C2674](Yin_C_A2674_v1.md#decision-reviewed-permissible-orders) | Example with an involution in a subgroup with no nontrivial sofic images, and the site tests. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding with no nontrivial homomorphism to a sofic group. |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | Site functions and rationality in the example. |

### Decision reviewed-permutation-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:14 |
| status | proved |
| reason | The three successive comparisons and the inverse rule recover monomial matrices with the stated order and separation. The isolated review checked the two returns to moments and the uniform obstruction. The verification below supplies the requested attribution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between moment approximations of the finite tuple and the full group, via approximate permutation actions with group labels. Torsion in the sofic radical gives a finite uniform separation for the example. |
| argument | [Argument](#argument) | Local comparison using three layers, equivariant completion on free right orbits, the trace separation estimate, tensor powers and passage to the phase permutation groups. |
| dependency | [C2675](Yin_C_A2675_v1.md#decision-reviewed-local-extension) | Finite list, local limit of all sums on the same groups, mass transport and absolutely continuous coordinate spectral measures. |
| dependency | [C2676](Yin_C_A2676_v1.md#decision-reviewed-rooted-incidence) | Rooted incidence theorem, phase ratios and eventual comparison for each finite list. |
| dependency | [C2674](Yin_C_A2674_v1.md#decision-reviewed-permissible-orders) | Example with an involution in a subgroup with no nontrivial sofic images, and the site tests. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Embedding with no nontrivial homomorphism to a sofic group. |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | Site functions and rationality in the example. |
| support | [ES05, Theorem 1](../literature/pdf/ES05.pdf#page=9) | Attribution for the metric permutation ultraproduct characterization of soficity. The needed direction is proved in the argument. |
| review | [R2660](../audits/reviews/Yin_R_A2660_v1.md#finding) | Independent review of the entire equivalence, the sofic kernel and the example, with the established permutation characterization proved locally. |

For attribution I checked Elek and Szabó, [Definition 2.2](../literature/pdf/ES05.pdf#page=6), [Theorem 1](../literature/pdf/ES05.pdf#page=8) and the [permutation amplification](../literature/pdf/ES05.pdf#page=10) in arXiv:math/0408400v2 on 31 December 2026 UTC.
The proof of the direction from a metric embedding to soficity on pp. 9–10 selects simultaneous representatives on finite sets and then takes Cartesian powers as used here.
Their definition assumes that the degrees tend to infinity along the ultrafilter.
If instead they are bounded on an ultrafilter set, some degree is constant there and the image is finite.
This comparison does not rely on the simplicity assertion in the same source.
