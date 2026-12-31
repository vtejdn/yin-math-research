---
author: Yin
---

# Comparing marks by free actions on one probability space

For A0006 v2 on S49, [C2691](Yin_C_A2691_v1.md#statement) allows the position group to change in an iterated wreath product.
Its comparison of lamps uses an amenable position group to retain a single conjugation of group embeddings.
Here we compare by measurable transformations.
This allows both factors to change without any amenability condition on the positions.
One can also keep measurable coefficients given by the same observations of Bernoulli labels.

## Statement

### Comparing paired actions

Throughout use countable groups and standard probability spaces.
For two groups \(G_i\), \(i=0,1\), with paired marks \(s_i\), take essentially free probability preserving actions on the same \((X,\mu)\), with costs
\[
                        c_s=\mu\{x:s_0x\ne s_1x\}.                    \tag{1}
\]
The two actions need not commute.
The lists of marks can be finite or countable, and need not generate.

The following operations give such actions with the **same costs at each mark**.

* Given paired actions for \(A_i\) and for \(P_i\), take the restricted wreath products \(A_i\wr P_i\) for the left regular shifts, using the marks at the identity lamp and the pure shifts.
  Both factors may vary arbitrarily.
* On a countable simple graph use one pair of groups and actions at each vertex type and take the graph products.
  Allow a common countable group acting by type-preserving permutations of the vertices and take the corresponding semidirect products, acting by pure relabelling.
  Use the marks in each vertex group and identical marks in the acting group, with zero cost for the latter.

Hence any finite iteration preserves the separate costs, without a factor for the number of copies or depth.
Unchanged pairs of groups with the same marks admit zero costs.
All the finite-list upper bounds of [C2688 (2)](Yin_C_A2688_v1.md#a-list-of-lifted-positions) and [C2690 (3)](Yin_C_A2690_v1.md#metabelian-markings) are available for (1) with countable input groups.
In particular, at each changing leaf with identity agreement through length \(R\ge1\) on generating lists of size at most \(d\), \(d\ge1\), one metabelian side suffices for the bound \(O_d(R^{-1/(d+1)})\).
The unchanged leaves, position groups at the wreath operations and acting groups at graph products need no additional hypotheses.
This comparison does not require the group embeddings and unitary of C2691 (1).

### Ranks and local observations

The two regular group von Neumann algebras admit trace preserving normal embeddings into one finite tracial von Neumann algebra in which
\[
                        \operatorname{rk}(s_0-s_1)\le c_s .          \tag{2}
\]
Rank uses the range projection and the probability trace summed on matrix diagonals.
Use left convolution of group elements or kernels.
The expression and walk estimates in C2688 hold with these charges, in particular uniformly in the averaging time.
For instance the estimates at \(R\asymp 2^j/\sqrt j\) are summable for unitary templates of bounded expanded syntax and fixed \(d\) in the preceding leaf comparison.

More generally take the Bernoulli shifts of both groups with uniform labels in \([0,1]\), and use their measured algebras in the conventions of [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition).
In one finite tracial algebra the paired group translations still satisfy (2).
For paired scalar multiplication operators use the following additional rank charges.

Take a common deterministic measurable rule querying labels at a finite or countable list of formal words in the marks and inverses.
The next word, stopping decision and output may depend on the previously read labels.
Use the word values in the group of the respective side, so repeats use the same label.
Suppose the rule stops after finitely many queries almost surely on both sides and has essentially bounded scalar outputs \(f_i\).
Write
\[
               c(w)=\min\left(1,\sum_{s^{\pm1}\ {\rm in}\ w}c_s\right)
\]
counting occurrences.
Then
\[
          \operatorname{rk}(f_0-f_1)
                    \ \le\ \min_{i=0,1}\mathbb E_i
                              \sum_{w\ {\rm queried}} c(w) .          \tag{3}
\]
The expectation uses the queried list along a single run on side \(i\), counting repeated queries.
An infinite bound is allowed.
No agreement of the relation tables of the queried words is required.

For rectangular expressions use the total of the charges of the occurrences of translations and coefficient operators, multiplied individually by \(3^a\) at depth \(a\) of relative inverses as in C2688.
With this total \(C\), the rank of the difference and the uniform difference of the singular distribution functions are at most \(C\).
In particular, if both evaluated norms are at most \(K\ge1\), the integrals of \(\max(-T,\log t)\) on **positive** singular values differ by at most
\[
                              C(2T+\log K)\qquad(T\ge0).             \tag{4}
\]
The bound does not give comparison all the way to zero at a fixed positive cost.

## Argument

### Independent labels on the class of a root

For the common space of any two actions as in (1), write \(\mathcal R\) for the countable equivalence relation generated by both, the orbit relation of the free product action.
Use measurable versions on a conull invariant set, which suffices since the groups are countable.
Given a standard probability space \(Y\), above \(x\) place a family of labels
\[
                            (y_z)_{z\in[x]_{\mathcal R}}
\]
with product law from \(Y\).
This gives a standard probability space with the indicated conditional distributions.
Explicitly list the elements of the acting free product in a fixed order including the identity, enumerate their values at \(x\) omitting later repetitions and use independent labels in that order.
The choices of first occurrences are measurable by countably many equality tests.
One takes a countable product on the infinite classes and the respective finite products on the measurable sets of each finite class size.
When a group element moves the root from \(x\) to \(x'\), keep all the labels at their actual points of the unchanged class.
These maps are measurable since the two enumerations reindex one another measurably.
They preserve the probability by invariance of the base measure and the conditional product measures.
Successive moves compose because no actual label changes.

### Wreath products

Use this construction on the common space of the position groups \(P_i\) with \(Y\) the common space of the lamp groups \(A_i\).
Let \(P_i\) move just the root.
For the lamp at the identity of \(P_i\) apply the prescribed action of \(A_i\) just to \(y_x\), fixing the root and all other labels.
These maps are invertible and preserve the probability conditionally on the root.
Conjugation by a position \(p\) now acts at the label \(y_{p^{-1}x}\).
These positions are distinct almost surely as \(p\) varies on one side, by essential freeness.
Thus different lamps commute and the conjugation rule is the left shift, giving the required wreath action.
A nontrivial shift component moves the root almost surely.
A nonidentity lamp configuration with no shift moves at least one of the selected coordinates almost surely, by the conditional product law and essential freeness on \(Y\).
This proves essential freeness, including for finite groups and finite classes.

For paired shifts, the points upstairs agree precisely when the new roots agree, since the labels are unchanged.
For paired lamp marks, conditional on the root the common tested label has the law on \(Y\).
Thus the costs are exactly the original ones.

### Graph products

Use the product of the common probability spaces over the vertices.
At each type take integer codes \(l_n\), \(n\ge1\), on its probability space such that distinct points have different codes for all sufficiently large \(n\).
One can use the initial membership lists for a countable separating family on a standard Borel model.
Use the same codes at vertices of the same type.

Let \(D\) be the graph product of infinite cyclic groups at the vertices, with generators \(t_v\), extended by the specified acting group \(\Gamma\) by semidirect product.
Adjoin independent copies of the Bernoulli shift of \(D\) with nonatomic base, indexed by \(n\), independent also of the original product.
When a group element at vertex \(v\) moves \(x_v\) to \(y_v\), change only this original coordinate and act on copy \(n\) by
\[
                            t_v^{\,l_n(y_v)-l_n(x_v)} .
\]
This is probability preserving by first conditioning on the original coordinates and using the product of the measure preserving shifts.
Telescoping gives the group law at each vertex.
The maps commute across edges since the codes use separate coordinates and the corresponding powers commute in \(D\).
An element of \(\Gamma\) permutes the original coordinates and acts by its shift in \(D\) on every additional copy.
It gives exactly the semidirect relation by the choice of common codes.

For a nonidentity element take a reduced vertex word with a possible acting element, using the graph product normal form in C1812.
For almost every original input, each nonidentity syllable changes the current coordinate at its step since every preceding transformation on the original coordinates preserves measure.
Condition on such an input.
At all sufficiently large \(n\) every syllable then gives a nonzero power of the corresponding \(t_v\).
These powers are still in reduced vertex order, so the resulting action on that Bernoulli copy is by a nonidentity element of \(D\) if the vertex word is nonempty.
If the acting element is nonidentity the same conclusion follows from projection onto \(\Gamma\).
Such shifts have fixed set of measure zero.
This proves essential freeness by conditioning.
The disagreement at a vertex occurs exactly when the original coordinate changes differently on the two sides, and the acting elements agree.
This proves the claim on costs.

### The initial actions

Identical groups may use the identical Bernoulli shift.
For the finite lists in C2688, replace the quotients there by the countable images, which still contain the specified positions and all differences needed for the calculation.
Use its amalgam \(J\) and its action on the identified index set of quotient elements.
Take the resulting probability space of independent uniform coordinates on that set, times an independent Bernoulli shift of \(J\) with nonatomic base.
The latter ensures essential freeness.
Use the same minimum events \(P_f\) of C2688 on the first factor, extended to the full product.
If \(v_f^i\) are the chosen lifts, the sets \(v_f^i P_f\) partition the product up to null sets for each \(i\).
Define a probability preserving bijection \(T\) piecewise by
\[
                      T(v_f^0 y)=v_f^1 y\qquad (y\in P_f).
\]
Conjugate the first action by \(T\).
For a retained edge \(f\to g\) of mark \(s\), on \(y\in P_f\cap P_g\) one has
\[
        s_1 T(v_f^0 y)=v_g^1 b y=T(s_0 v_f^0 y)
\]
where the common label \(b\) fixes all coordinates of the first factor, preserving \(P_g\).
The agreement sets after transport are disjoint at different sources.
The intersection probabilities in C2688 therefore give exactly the claimed upper bounds.
The metabelian application there and in C2690 uses these weighted lists, or just cost at most one, available from actions on separate factors.
Composition along the tree of operations now gives the asserted bounds without accumulating errors.

### Common algebras and adaptive queries

Use the finite tracial von Neumann algebra of the countable probability preserving relation generated by the two actions, with the diagonal integral trace and the kernel convention of C2535.
The permutation kernel of a transformation sends the column at \(x\) to the column at its image.
For a group element other than the identity this kernel has zero trace by essential freeness on that side.
This gives the regular trace on each group algebra and hence the normal trace preserving embeddings, by identification of the trace Hilbert spaces on the group spans as in C1812.
For paired marks the two operators agree on the source projection of the set of agreement.
This gives (2).
The singular count, expression and walk arguments in C2688 use only common tracial realizations and rank bounds at the inputs.
They give the stated consequences for the regular laws.

For the measured assertion, first enlarge the original pair of actions by adding independent uniform labels on the class of each root as above, with both groups moving the root.
On each side the map to the Bernoulli space,
\[
                     (x,y)\longmapsto (y_{g^{-1}x})_{g\in G_i},
\]
is probability preserving, even conditionally on almost every \(x\), by distinctness of the positions.
It is equivariant since \(g^{-1}s_i x=(s_i^{-1}g)^{-1}x\).
Thus the translation kernels and pulled back multiplication operators have their Bernoulli crossed product law in the common relation of the enlarged space.
Indeed the covariance identity holds by equivariance, the trace of a multiplication operator is preserved, and all products of one multiplication operator and a nonidentity translation have zero trace.
This gives normal trace preserving embeddings on taking the generated finite von Neumann algebras, by the same trace Hilbert space argument.
The translation costs are unchanged.

The disagreement probability for a word is at most \(c(w)\) by telescoping the products on the measure space and using invariance, including for inverses.
The same bound works on inverse words.
On side \(i\) the entire transcript is independent of \(x\) since the conditional law of the whole Bernoulli configuration there is fixed.
If all the queried inverse words on that transcript send \(x\) to identical points on the two sides, each answer agrees, and induction gives identical transcripts and outputs.
For a fixed query index and fixed formal word, the probability of querying that word on side \(i\) and having unequal inverse images of \(x\) is at most the probability of that query times \(c(w)\), by this independence.
Summing gives (3) since the rank of a difference of multiplication operators is the measure where their values differ.
This proof does not assume independence between answers to repeated or coinciding words.

Apply the rank comparison of C2688 again to expressions with these additional inputs.
The variation of the clipped logarithm including zero on \([0,K]\) is \(T+\log K\).
The input masses agree, so the change in its integral is at most \(C(T+\log K)\).
Correcting for the difference of the kernel masses costs at most \(CT\), proving (4).

## Current assessment

[Selected decision](#decision-reviewed-free-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous disagreement probabilities under wreath and graph products, leaf applications, ranks and adaptive Bernoulli observables. |
| argument | [Argument](#argument) | Class labels, measurable conjugacy on pieces, graph words in the extra shifts, trace laws, query comparison and logarithmic cost. |
| dependency | [C2688](Yin_C_A2688_v1.md#decision-reviewed-common-minimum) | Matched list hypotheses, common index set and probability calculation, and the rank, spectral and unitary observation estimates. |
| dependency | [C2690](Yin_C_A2690_v1.md#decision-reviewed-flow-radius) | Uniform leaf rate via the weighted list. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Graph product normal forms and passage from regular traces to normal embeddings. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured relation and Bernoulli conventions, trace of translation kernels and crossed product. |
| support | [C2691](Yin_C_A2691_v1.md#decision-reviewed-wreath-cost) | Comparison only with the subgroup condition used in that wreath product recursion. |

### Decision reviewed-free-actions

| Field | Value |
| --- | --- |
| date | 2026-12-31T07:11 |
| status | proved |
| reason | The class labels preserve both wreath costs exactly. Integer codes and extra shifts preserve the graph relations and essential freeness. The transcript is independent of the root on each side, so its expected charge suffices for the measured comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous disagreement probabilities under wreath and graph products, leaf applications, ranks and adaptive Bernoulli observables. |
| argument | [Argument](#argument) | Class labels, measurable conjugacy on pieces, graph words in the extra shifts, trace laws, query comparison and logarithmic cost. |
| dependency | [C2688](Yin_C_A2688_v1.md#decision-reviewed-common-minimum) | Matched list hypotheses, common index set and probability calculation, and the rank, spectral and unitary observation estimates. |
| dependency | [C2690](Yin_C_A2690_v1.md#decision-reviewed-flow-radius) | Uniform leaf rate via the weighted list. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Graph product normal forms and passage from regular traces to normal embeddings. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured relation and Bernoulli conventions, trace of translation kernels and crossed product. |
| support | [C2691](Yin_C_A2691_v1.md#decision-reviewed-wreath-cost) | Comparison only with the subgroup condition used in that wreath product recursion. |
| review | [R2677](../audits/reviews/Yin_R_A2677_v1.md#finding) | Independent check of both actions, type-preserving graph automorphisms, leaf estimates, normal embeddings, adaptive readings and the clipped logarithm. |
