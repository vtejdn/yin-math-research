---
author: Yin
---

# Products over a common retract and enlarging it inside a free group

For A0006 v2 on S42, [C2702](Yin_C_A2702_v1.md#statement) supplies independent labels on cosets even for some nonamenable subgroups.
We use the label of the identity coset to make a common action respect the conjugations on all the kernels at once.
Tracking the same labels at the output permits iteration.

## Statement

### The product assumption

Use countable groups and countable graphs.
For \(H\le L\) write
\[
                        X(L,H)= B_L\times B_{L/H},                    \tag{1}
\]
where \(B_E=[0,1]^E\) with independent uniform labels and \((g x)_s=x_{g^{-1}s}\).
Use left translation on both index sets.
For a family of pairs \((L,H)\) require that on **every finite nonempty list** with repetitions the product of the separate orbit relations on (1) satisfies MDC.
Use the integral kernels and summed matrix trace of [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition).
A pair \((D,1)\) means just the ordinary Bernoulli condition in such a list, by splitting each uniform label into two independent ones.
Additional ordinary Bernoulli factors can thus be included.

### Operations on the pairs

One may adjoin all the outputs of the following operations on such a family retaining the same product assumption, including earlier entries.

1. Choose a nonempty countable simple graph with a pair \((L_i,H_i)\) from the family at each vertex.
   Require a retraction of \(L_i\) onto \(H_i\) with kernel \(N_i\).
   Take \((D,1)\) from the family, and let \(D\) act by graph automorphisms with finite vertex orbits.
   Use identical data \(L_i,H_i,N_i\) on each orbit.
   From \(i\) to \(d i\) transport a member of \(N_i\) by conjugation by \(h(d,i)\in H_i\), with
   \[
                         h(d e,i)=h(d,e i)\,h(e,i)
   \]
   under those identifications.
   For the graph product \(K\) of the \(N_i\), adjoin
   \[
                              (K\rtimes D,D).                         \tag{2}
   \]
   In particular with fixed vertices one can use arbitrary homomorphisms from \(D\) to the respective \(H_i\).
2. In particular for groups with a common retract \(H\), one can take their free product with these copies of \(H\) identified, keeping \(H\) as distinguished subgroup.
   Arbitrary choices of the isomorphisms with the common group are allowed.
   It suffices to have the pairs for the input groups with their retracted subgroups.
3. Given \((L,H)\) with a retraction onto \(H\), let \(H\) embed in a group \(D\) with \((D,1)\) available.
   If \(H\) has finite index in \(D\), adjoin
   \[
                                (L*_H D,D).                           \tag{3}
   \]
   The same holds for any embedding in a countable **free group** \(D\), without an index or finite generation requirement.
   Countable free groups as ordinary factors can always be added in the setting of C2702 starting from the ordinary class there.

In particular, start from groups in the class of [C2702](Yin_C_A2702_v1.md#statement) and take as \(L_i\) fundamental groups of graphs over amenable edges with vertex groups in the class.
For the required action input it suffices that each \(H_i\) meet every conjugate of every vertex group there in an amenable subgroup.
This includes the free groups on the stable letters off a maximal tree, where the retraction kills the vertex groups.
One may use the more general condition (1) of C2702 as well.

Every resulting group \(G\) in the first position of a pair has
\[
                            \mathcal P_G(T)\ge0
\]
on all finite integral group-ring matrices, with left convolution, regular trace summed on matrix diagonals and zero omitted.
This gives a common bound for both questions of A0006 on these groups.

## Argument

### Testing both labels

We give the finite model argument for a list of target pairs \((M,D)\), suppressing the entry index.
Include actual actions for unchanged entries.
Suppose each finite set of words in a generating alphabet with inverses has the following models with arbitrarily small errors.
The model is a standard probability space with an orbit relation and probability preserving transformations in its full group, using actual inverses.
The product of all model relations has MDC.
There is also a measurable map \(z\) to a standard Borel space.
Writing \(T_w\) for the model word and \([w]\) for its value, require the probabilities
\[
             \Pr\{T_w x=x\},\qquad \Pr\{z(T_w x)=z(x)\}                 \tag{4}
\]
to approximate the indicators of \([w]=1\) and \([w]\in D\), respectively.
Use the identity coset label as \(z\) on actual pair actions.
A group element outside \(D\) changes that label almost surely.

These tests imply MDC on the target product.
Indeed use the finite translation matrices and finite tables of bits in [C2694](Yin_C_A2694_v1.md#testing-the-product-of-actions), now with two independent types of labels.
An address \(sD\) read from a point at group position \(g\) requires the coordinate \(g^{-1}sD\) of the initial configuration.
Use the value of \(z\) at the endpoint of the model path for \(s^{-1}g\), using actual word compositions.
Use the full model point at that endpoint for the address \(s\) in the regular field.
For two paths \(w_1,w_2\), applying (4) to \(w_2 w_1^{-1}\) at the first endpoint gives the required equalities.
Indeed
\[
                    [w_1]^{-1}D=[w_2]^{-1}D
                   \quad\Longleftrightarrow\quad
                    [w_2][w_1]^{-1}\in D .
\]
The starting distribution at the first endpoint is unchanged.
The full point equalities use the analogous identity test, which also supplies the return indicators for traces.

For fixed Gram moments include all these paths for all reads and terms, and all their comparisons.
With probability arbitrarily near one all equalities are correct by a finite union bound.
Use long finite membership codes from separating families to distinguish the finitely many distinct points and distinct \(z\)-values, with arbitrarily small extra error by bounded convergence.
Use independent finite tables of fair bits indexed by the codes, separately for the two fields and for each entry.
For each fixed table the model matrix is an integral kernel matrix on the product relation, using the corresponding transformations and reads from their address paths.
The tested diagonal terms multiply coefficient values at the successive points with the return indicator.
On the success event the averages over the tables yield the true joint law of all the reads, including repeated coordinates.
On the remaining set the terms are uniformly bounded for fixed moments.

This gives convergence of averaged Gram moments at successive accuracies.
The operator bound depends only on the finite translation expressions and coefficient bounds.
Thus the averaged Gram measures converge weakly, and the logarithm with zero assigned at zero is upper semicontinuous and bounded above on the common bounded interval.
Nonnegativity passes to the limit and the singular logarithmic integral is half the Gram integral.
Truncating translations and then approximating their coefficient level sets by finite cylinder rectangles suffice as in C2694, by trace square convergence with common norm bounds at each of the two stages.
This proves the criterion.

### Fixed vertices in (2)

Use a finite graph first, with all vertices fixed by \(D\).
Take the product of the spaces \(X(L_i,H_i)\) and an ordinary Bernoulli shift of \(D\).
One can also use any essentially free action of \(D\) in the full group of an extra relation of a pair in the given family, for example restriction from the group supplying that factor.
Add a finite uniform tuple with alphabet size \(m\), with one private coordinate per vertex and one coordinate shared by each unordered pair of distinct nonadjacent vertices.
Take the finite full relation on the tuple.
Its product with the indicated original relations has MDC simultaneously in all blocks since finite full relations only give a normalized matrix amplification, as in [C2695](Yin_C_A2695_v1.md#applying-the-determinant-condition).

For each vertex \(i\) let \(P_i(x_i)\) be a uniform permutation of the set of possible values of its subtuple, obtained by partitioning the identity coset label in \(X(L_i,H_i)\) into equal intervals.
Let \(n\in N_i\) act on its own \(x_i\) by translation and update just this subtuple by
\[
                        P_i(n x_i) P_i(x_i)^{-1}.                     \tag{5}
\]
This action is exact by cancellation within the vertex.
Adjacent vertices use disjoint subtuples and separate spaces, so it defines an action of \(K\).
Let \(d\in D\) act by its given shift and by \(h(d,i)\) on each \(x_i\), leaving the finite tuple unchanged.
Each \(P_i\) is invariant under \(H_i\), so conjugating (5) gives exactly the rule for \(h(d,i)n h(d,i)^{-1}\).
We obtain a probability preserving action in the full group of the model relation.
Use the finite tuple as \(z\).

For a nonidentity \(k\in K\) take a nonempty reduced product of nontrivial syllables as in [C1812](Yin_C_A1812_v1.md#argument).
The position reached in each \(N_i\) is the product of its own syllables applied so far.
At distinct such positions \(u\) the permutations \(P_i(u x_i)\) are independent since the cosets \(u^{-1}H_i\) are distinct by \(N_i\cap H_i=1\).
Thus the exposure argument of [C2586](Yin_C_A2586_v1.md#exact-vertex-actions-and-separation-of-reduced-words) applies to (5).

Specifically, for a word of length \(l\) require every updated coordinate at each step to take a value never previously seen in that coordinate.
At a return to a vertex, the private coordinate could match only the last output there, and an intervening nonneighbor has changed a shared coordinate.
Thus the current subtuple is fresh for the revealed input and output pairs at that vertex in the calculation of (5).
For a subtuple of size \(d_i\) with \(M_i=m^{d_i}\) possible values, the source permutation preimage is uniform among still available arguments.
The destination uses a different permutation, since the current syllable is nontrivial.
With probability at most \(2l/(M_i-2l)\) the preimage is already exposed there.
Otherwise the new output is uniform on at least \(M_i-2l\) possibilities, of which at most \(d_i(l+1)M_i/m\) violate freshness.
These bounds, for large \(m\), give a total error tending to zero.
Success changes the tuple by the final private coordinate.

For an arbitrary element \(k d\), the action of \(d\) first preserves the full distribution and fixes the tuple.
Consequently the tuple changes with probability tending to one if \(k\ne1\), and stays fixed when \(k=1\).
A nontrivial \(d\) already moves almost every point on its own factor.
This supplies both tests (4).

### Permutations of vertices and finite index

For a finite graph let \(D_0\) be the kernel of the permutation action.
For \(M=K\rtimes D\) the subgroup \(M_0=K\rtimes D_0\) has finite index.
The set \(M/D\) restricts to \(M_0/D_0\) by transitivity of \(K\).
The regular field on \(M\) restricts to the regular Bernoulli action of \(M_0\) with finitely many independent streams, equivalent to the usual one.
Thus \(X(M,D)\) restricted to \(M_0\) is precisely the action just treated, up to measure preserving equivalence.
We use the original \(B_D\) restricted to \(D_0\) for the acting factor in that proof.

For completeness, MDC of any such product of restricted actions gives MDC of the product of the full actions.
Take their product groups \(J_0\le J\), of index \(q<\infty\), on the same product space.
For a translation term \(f u_g\) of the full action split the orbit coordinates as \(s_j h\), \(h\in J_0\), for representatives of the left cosets.
In block row \(j\), column \(l\) use the term
\[
                      (f\circ s_j)\,u_{s_j^{-1}g s_l}
                 \quad\text{if }s_j^{-1}g s_l\in J_0,
\]
and zero otherwise.
Indeed at \(s_j h x\) the input point is \(g^{-1}s_j h x\).
Thus all products and adjoints have the same block formula, and the original trace is the summed block trace divided by \(q\), by invariance of the measure.
This proves the sign for finite sums by the equality of Gram measures with that normalization, and hence for all kernels by the translation truncation in C2535.

A countable graph with finite vertex orbits uses just a finite invariant induced subgraph in any finite word test.
The induced product embeds by retraction, and membership of an element in \(D\) is unaffected.
One may therefore apply (4) using the actual pair actions of the finite cases, whose product assertion has just been established.
This proves (2).

### The common subgroup

For a common retract \(H\), identify each retracted subgroup with \(H\) using the prescribed isomorphism.
Each input is the semidirect product \(N_i\rtimes H\).
Taking the free product over \(H\) gives \((*_i N_i)\rtimes H\), since the presentations use only the kernel relations, the common group and its conjugations on the individual kernels.
These presentations give inverse maps by the identity on the listed groups.
Use the edgeless graph case of (2).
For the additional action of \(H\) in the model one may use the restriction to \(H\) on an extra copy of any input pair, essentially free by its regular labels.
This is available with all other factors by the repetitions assumption.

### Enlarging the common subgroup

Identify \(H\) with its image in \(D\) in (3).
Write \(N=\ker(L\to H)\).
Choose representatives \(r_s\in D\) of \(s\in D/H\), using the identity at \(H\).
Then
\[
             L*_H D \ \cong\ \left(*_{s\in D/H} N_s\right)\rtimes D,   \tag{6}
\]
where \(N_s\) is a copy of \(N\).
The action sends the copy at \(s\) to the copy at \(d s\) by conjugation by
\[
                           h(d,s)=r_{d s}^{-1} d r_s\in H .
\]
This satisfies the stated composition rule.
Indeed map \(N_s\) to \(r_s N r_s^{-1}\) and use the identity on \(D\).
In reverse map \(L=N\rtimes H\) to the group generated by \(N_H\) and \(H\) on the right, and keep \(D\).
The conjugation formula verifies the relations, and the compositions fix \(D\) and all the kernel copies.
When \(D/H\) is finite this proves (3) by (2).

Now let \(D\) be free and fix a basis.
For a finite test in (6) use letters of the copies \(N_s\) and of this basis, with inverses.
For each word, move all the basis letters to the right, applying the corresponding transports to the kernel letters.
Retain the sites of those letters and all sites and steps encountered in their successive transports.
The total site list is finite, and we may keep at least the site \(H\).
On this finite set each used positive basis letter has a partial permutation with prescribed \(H\)-values, reading inverse steps in reverse and inverting their labels.
Complete the partial permutation arbitrarily to a permutation, with the identity label at all new steps.
Use trivial choices on unused generators.
Assign the inverse steps by the inverse rule.
Since \(D\) is free, composing these steps gives an action with an \(H\)-valued map satisfying the composition rule for the entire group, by deletion of adjacent inverse letters.

Use (2) on this finite edgeless graph with that action.
On every test the final \(D\)-component is unchanged, and the transported kernel letters and their indices are exactly the original ones.
Thus the free product normal form preserves both the identity test and membership in the distinguished \(D\).
For a finite list take the actual actions of these finite-site pairs, whose product has MDC by (2).
They meet (4), proving the claim without any finiteness assumption on \(D/H\).

Finally, C2702 gives the required starting products for the stated graph-of-groups inputs.
The subgroup on the stable letters is free by killing the vertex groups, which gives a left inverse to the map from the abstract free group on those letters.
This retraction kills all conjugates of all vertex groups, so each such conjugate meets the subgroup trivially.
All output pairs have the original regular group trace on constant coefficients by essential freeness, giving the asserted sign.

## Current assessment

[Selected decision](#decision-reviewed-amalgam-retract)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous actions with coset labels, graph products of kernels, amalgams over common retracts and enlargement to a free or finite index overgroup. |
| argument | [Argument](#argument) | Two finite tests, permutation updates and coset reads, finite index amplification, semidirect product presentations and completion of the partial shifts. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Nontriviality and reduction on the finite graph product. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured kernels, translation truncations, summed traces and constant coefficients. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Permutation exposure on private and shared coordinates. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Finite table averages for product actions and approximation by bounded moments. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Finite relation amplification. |
| dependency | [C2702](Yin_C_A2702_v1.md#decision-reviewed-extra-labels) | Starting product actions with the extra coset labels and the condition at the vertex groups. |

### Decision reviewed-amalgam-retract

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:23 |
| status | proved |
| reason | The tuple records membership in the acting subgroup independently of the full point test. The two sets of reads therefore have the required joint laws. Finite index restriction preserves the coset field, and completion in a free group retains the tested transports. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous actions with coset labels, graph products of kernels, amalgams over common retracts and enlargement to a free or finite index overgroup. |
| argument | [Argument](#argument) | Two finite tests, permutation updates and coset reads, finite index amplification, semidirect product presentations and completion of the partial shifts. |
| dependency | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Nontriviality and reduction on the finite graph product. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured kernels, translation truncations, summed traces and constant coefficients. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Permutation exposure on private and shared coordinates. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Finite table averages for product actions and approximation by bounded moments. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Finite relation amplification. |
| dependency | [C2702](Yin_C_A2702_v1.md#decision-reviewed-extra-labels) | Starting product actions with the extra coset labels and the condition at the vertex groups. |
| review | [R2689](../audits/reviews/Yin_R_A2689_v1.md#finding) | Independent review of the entire statement and argument, including all mixed products, the finite permutation construction, common retracts and both overgroup cases. |
