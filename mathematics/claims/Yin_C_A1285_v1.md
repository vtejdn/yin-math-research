---
author: Yin
---

# Uniform small spectrum in central free products from commuting copies

Replace a free product over a common central subgroup by finitely many copies of its vertices which commute across copies, with the same central subgroup identified throughout.
A finite number of tests in such groups controls the small positive singular spectrum of a fixed word matrix in the free product.
The list and change of threshold below are **uniform in all the vertex groups, markings and central identifications** subject to a rank hypothesis on the commuting copies.
There need be no bound common to the family on the rank denominators.
The central subgroup need not contain all elements of finite conjugacy class.

I developed this comparison on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[C1284](Yin_C_A1284_v1.md#statement) can use a single ambient group under hypotheses on the centers.
Here, instead of assuming scalar extension uniqueness at a vertex, we test an evaluation matrix on several commuting copies.
Compare the [coefficient calculation on direct powers in C496](Yin_C_A0496_v1.md#recovering-the-coordinates-on-powers).
The new issue is to retain independence when both the characters and the coefficients vary at the scale of the singular values.

## Statement

### Two products with the same identifications

Fix \(q\ge2\), finite list lengths \(d_a\) and a countable conjugation-stable subfield \(f\subseteq\mathbb C\).
The input groups \(J_a\) are countable, each with a list of \(d_a\) elements, not necessarily generating.
Identify a common subgroup \(H\) embedded centrally in all of them.
Use the groups
\[
 \begin{split}
       G&=*_{H,\,1\le a\le q}J_a,\\
       P_m&=\left(\prod_{1\le a\le q,\ 1\le b\le m}J_a^{(b)}\right)
              \Big/\left\{(h_{ab})\in H^{qm}:\prod_{a,b}h_{ab}=1\right\},
       \qquad P=\bigcup_{m\ge1}P_m .
 \end{split}                                                         \tag{1}
\]
Use fresh copies of the given lists in their respective positions, with words allowed to use the different positions separately.
All inclusions indicated are injective by the central quotient description and free product normal form.
Use the group traces summed on matrix diagonals.
Let \(d(m)\) be the least common denominator of all matrix ranks over \(fP_m\), infinity if none exists.
Assume
\[
                            \liminf_{m\to\infty} d(m)^{1/m}=1 .       \tag{2}
\]
For example a common denominator for all ranks on \(P\) suffices.
We can even replace (2) by the following condition.
In the representation of \(P\) at almost every character of \(H\), every scalar regular expression over \(fP\) has rank zero or one.
A regular expression uses finite matrices, sums, products, adjoints and relative inverses in the affiliated algebra, with the inverse zero off the closed range.

### Comparison

Write \(b_X(t)=\mathrm t\mathbf1_{(0,t]}(|X|)\).
For a fixed rectangular word matrix \(X\) over \(f\) in the \(q\) lists there are an integer \(m\ge1\), a finite list of word matrices \(Y\) over \(f\) on the \(qm\) lists and constants \(C\ge1,\gamma>0\) such that
\[
           \boxed{\quad b_{X(G)}(t)\le C t^\gamma+
                         C\sum_Y b_{Y(P_m)}(Ct^\gamma)
                               \qquad(0<t\le1).\quad}               \tag{3}
\]
They depend only on the fixed data, not on the input groups or their indicated embeddings and lists.
The comparison holds also in the fibers at almost every character of \(H\) for each input.
For \(f=\mathbb Q\) one may take integral tests \(Y\).

In particular, on any family satisfying the rank hypothesis, each of the following properties passes from the tests on \(P_m\) for every fixed \(m\) to the tests on \(G\).
Require the property uniformly for each fixed test, with separate bounds allowed for different tests and different \(m\).

* A finite upper bound on the \(p\)-th negative logarithmic moment on the positive singular values, for any fixed \(p>0\).
  At \(p=1\) this gives a uniform lower bound on the omitted-zero logarithmic determinant.
* Uniform integrability of that moment.
* A power bound \(b_X(t)\le C_X t^{\gamma_X}\) for \(0<t\le1\), with finite \(C_X\) and positive \(\gamma_X\).

In the torsion-free case suppose also \(J_a/H\) is torsion-free for every \(a\).
Then all groups in (1) are torsion-free.
Either (3) for integral tests works throughout this class, or the torsion-free individual determinant class assertion in A0006 already fails.
In particular without assuming (2), a failure of the uniform lower bound on these free products for a fixed integral template implies at least one of the following.

1. A fixed integral template has unbounded loss on the commuting groups \(P_m\) of the family for some fixed \(m\).
2. A finitely generated torsion-free group has an injective positive integral matrix of logarithmic determinant \(-\infty\).

This last alternative does not locate the matrix on a member of the family.
The theorem neither decides these alternatives nor controls unlimited syllable lengths in the word lists.

## Argument

### Independent copies at a character

Use [C1284, fibers and ranks](Yin_C_A1284_v1.md#fibers-and-ranks) for the section representation over \(\widehat H\), with Haar probability.
In \(G\) the vertices are free at a character.
In \(P\) the separate positions give the tensor product of the vertex representations at that character.
Indeed modulo \(H\) the commuting product is the restricted direct product of the quotients.
Choose sections by products of vertex sections.
The cocycle in a finite product is the product of the component cocycles since distinct positions commute.
The twisted regular representation on the quotient Hilbert space is consequently the tensor product with product trace.
Finite products give the required inclusions in the infinite one by the same vector trace.
Permutations of the copies of a given vertex act by trace preserving automorphisms fixing \(H\) and its character.
The free and commuting realizations restrict to exactly the same tracial laws on each one vertex.

Fix a scalar regular expression involving at most \(k\) copies of each vertex, with \(k\ge1\).
Let \(p\) be its right support and \(\rho(\chi)\) the trace of \(p\) at the character \(\chi\).
In \(P_{2kr}\) take disjoint placements of \(r\) copies of \(p\) and \(r\) of \(1-p\), translating the whole list of positions each time.
The product projection has trace
\[
                        \int(\rho(1-\rho))^r\le 4^{-r}.
\]
It is in the actual regular closure of \(fP_{2kr}\).
If the set \(0<\rho<1\) has positive measure this trace is positive for every \(r\).
By [C399 v4, dimension groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) its denominator divides \(d(2kr)\) whenever the latter is finite.
Thus \(d(m)\ge4^{\lfloor m/(2k)\rfloor}\) for \(m\ge 2k\) by subgroup inclusion, contrary to (2).
Countability gives the alternative rank hypothesis simultaneously on one conull set for each input.
Take there all the fiber identities and regular operations from the section representation as well.

At each retained character the scalar regular expressions form a division ring, since every nonzero scalar has rank one and hence an affiliated inverse.
In particular its matrices have integer ranks by elimination.
We also use this construction for a sequence of retained characters with possibly different inputs, as follows.

### The matrix on distinct copies

Take either one retained character or a sequence of them with a nonprincipal ultrafilter \(\omega\).
Use the scalar field of all complex numbers in the first case, the field \(\mathbb C_\omega\) of complex sequences modulo equality along \(\omega\) in the second.
In the product of the corresponding represented division rings, taken modulo equality along \(\omega\) in the sequence case, let \(D\) be the ring given by fixed scalar regular expressions on the listed markings in all copy positions with coefficients in \(f\).
It is a division ring as before, since a nonzero expression is invertible along \(\omega\).
This construction only uses the listed letters, even when the groups are larger.
Let \(K\) be the elements of \(D\) represented by scalar multiples of the identity, in the sequence case along \(\omega\).
This is a central field and is stable under conjugation.
For vertex \(a\), let \(D_a\) be the division subring of \(D\) generated by \(K\) and the marked letters of its first copy.
This subring is closed under adjoints by construction.
Its elements act in that single vertex position, since the extra generators from \(K\) are scalars.
Write \(x^{(i)}\) for the placement in copy \(i\) using a permutation.
It is independent of the permutation taking the first position to \(i\).

For every list \(x_1,\ldots,x_r\) in \(D_a\) linearly independent over \(K\), the square matrix
\[
                              M=(x_b^{(i)})_{i,b=1}^r                 \tag{4}
\]
is invertible over \(D\).
For \(r=1\) this is immediate.
Inductively assume its initial square of size \(r-1\) invertible.
If \(M\) were singular, there would be unique right coefficients \(c_1,\ldots,c_{r-1}\in D\) satisfying
\[
                      x_r^{(i)}=\sum_{b<r}x_b^{(i)}c_b
                                         \qquad(1\le i\le r).
\]
The first \(r-1\) rows determine the coefficients, so permutations fixing those positions preserve the \(c_b\).
Consequently the equations hold in every copy.
By uniqueness the \(c_b\) are now fixed by every finite permutation of the copies of every vertex, since the other vertices fix all rows as well.
Such a member of \(D\) is in \(K\).
In fact move the finite positions in a fixed expression to disjoint positions.
The two representatives agree along \(\omega\), or at the given character.
They are affiliated to separate tensor factors there, so they are scalar by taking bounded transforms and using product trace on the two equal transforms.
This proves the assertion and contradicts independence by the first row.
No commutative determinant of (4) has been used.

### Full scalar combinations and the rank of a matrix

With \(F=\mathbb C\) or \(\mathbb C_\omega\) as just specified, there is an ordinary rank on \(D_a\otimes_K F\) by evaluating coefficients and, for sequences, taking the ultralimit of the resulting ranks.
Here and below ordinary matrix ranks in the representations are the trace ranks.
Every nonzero member of this tensor product has rank one.
Write it as \(\sum_b x_b\otimes c_b\) on an independent list as in (4), with a nonzero coefficient vector.
Normalize one nonzero entry to one.
In the representation the column of products of \(M\) with this scalar vector has entries equal to the same scalar combination in separate positions.
The intersection of the right kernels of these entries has trace equal to the \(r\)-th power of the kernel trace of one of them, by product trace.
It is zero by invertibility of \(M\), along \(\omega\) in the sequence case.
This gives the assertion.

We record why a normalized Sylvester rank on \(D_a\otimes_K F\) taking value one on every nonzero element is unique and integral on matrices, for any field extension \(F/K\) admitting such a rank.
The ring is a domain by the Sylvester lower bound for products.
Two nonzero elements have a common nonzero right multiple by [the dimension argument of C496](Yin_C_A0496_v1.md#coordinate-fields-and-scalar-extension).
Indeed use the right \(D_a\)-spaces spanned by scalar monomials of degree at most \(n\) in the finite set of coefficients used by the two elements.
Their dimensions grow at most polynomially.
Left multiplication by each of the two elements is injective into the next space, so their images meet nontrivially at some \(n\).
The left version follows the same way.
One can therefore eliminate over the original ring.
To clear a nonzero entry below a nonzero pivot, multiply that row by a nonzero left multiplier and subtract a left multiple of the pivot row using a common left multiple.
For columns use the corresponding right operations.
Multiplication of one row or column by a nonzero element preserves rank by the product inequalities and full rank of that diagonal operation.
After elimination the rank is the number of nonzero pivots.
In particular the rank is invariant under transport by field automorphisms over \(K\), and such ranks agree on common scalar subextensions.

The single-character case proves in particular that every complex matrix of polynomials in the marked letters of **one vertex** has integral rank in the fiber.
The same is true with the evaluated coefficients of \(D_a\) and arbitrary complex scalars, by the same tensor argument.
For a fixed finite list of elements of the sequence version of \(D_a\), their representatives belong along \(\omega\) to the single-character version there.
Indeed expressions representing members of \(K\) are scalar there along \(\omega\), and all needed inverses agree by the division property.
This also gives ordinary integrality when using these representatives with arbitrary varying complex coefficients.

### A second rank at the exponential cutoffs

Split \(X\) into the free stack \(L\) of [C1284](Yin_C_A1284_v1.md#from-free-rows-to-ordinary-group-matrices).
The sizes, list words, added identities and bounds on the shears and their inverses are independent of every input, as they are chosen before evaluation.
It suffices to prove a comparison of the form (3) for that stack at the retained characters, by the same shear estimates.
The case with no inputs is trivial.

Suppose this comparison fails.
Enumerate all finite word matrices on the separate lists on the commuting products with coefficients in \(f\), allowing any finite number of copy positions.
A finite initial list uses some common finite \(m\).
As in [C1283](Yin_C_A1283_v1.md#if-there-is-no-comparison), take at step \(i\) an input, a retained character and a threshold \(t_i=e^{-T_i}\) violating the comparison for the first \(i\) tests with \(C=i,\gamma=1/i\).
Thus \(b_L(t_i)> i e^{-T_i/i}\), so \(T_i\to\infty\).
In this part use \(u=T_i/(2n+1)\), where \(n\ge1\) is the input size of the stack.

For every matrix \(Z\) of fixed regular expressions in the listed positions in \(P\), for each \(\epsilon>0\) the following two bounds hold eventually.
\[
       b_Z(e^{-\epsilon u})\le b_L(t_i)/i,\qquad
       \mathrm t\mathbf1_{[e^{\epsilon u},\infty)}(|Z|)\le b_L(t_i)/i .       \tag{5}
\]
Indeed [the graph comparison of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) bounds each left side by the positive small mass of one fixed word matrix at threshold \(e^{-\epsilon u}\), using the relative inverse for the second bound.
This uses just the finite systems in the given affiliated representation, hence works also in each fiber.
The threshold is eventually at most \(i e^{-T_i/i}\).
All singular masses of expressions using finitely many copies agree in every larger commuting product at that character.

Use the sequence construction above with these inputs.
Give nonzero scalar sequences the order \(v(c)=\lim_\omega -u^{-1}\log|c_i|\), allowing infinite limits.
Put \(v(0)=+\infty\).
Inside \(\mathbb C_\omega\) the subring of order at least zero modulo the ideal of strictly positive order is an algebraically closed field \(F_0\) by [C1283, the residue field calculation](Yin_C_A1283_v1.md#rank-over-the-residue-field).
Every nonzero member of \(K\) has value zero by (5) since a scalar has unit mass.
Thus the algebraic closure \(K'\) of \(K\) inside the algebraically closed field \(\mathbb C_\omega\) embeds by reduction in \(F_0\).
Indeed the root bound applied also to inverses gives order zero for all its nonzero elements.
Here \(\mathbb C_\omega\) is algebraically closed by choosing roots coordinatewise.
The field \(K'\) is preserved by conjugation because \(K\) is.

The rank \(r_0\) of [C1282 (1)](Yin_C_A1282_v1.md#ranks-at-the-given-scales) gives a normalized Sylvester rank on \(D_a\otimes_K F_0\), using representatives of nonnegative order.
This uses exactly the [truncation and triangular estimates of C1283](Yin_C_A1283_v1.md#rank-over-the-residue-field) with (5).
For a finite calculation the coefficients from \(D_a\) are fixed regular expressions whose large singular mass tends to zero at each positive exponential scale.
They respect algebraic equalities along \(\omega\), and \(K\) acts by the scalar representatives used to embed it in \(F_0\).
Thus the truncation, errors of positive order and the balancing relations have the required bounds.
It remains to show that this rank takes value one on every nonzero element.

Again write the element on \(r\) independent entries as in (4), normalizing one of the coefficients to one and using one as its representative.
Denote by \(Y\) the resulting combination in one copy at the current character.
For fixed \(\epsilon>0\) the \(r\) right spectral projections of its copies on \([0,e^{-\epsilon u}]\) commute.
Their product has trace
\[
                       \left(\mathrm t\mathbf1_{[0,e^{-\epsilon u}]}
                                           (|Y|)\right)^r .
\]
Multiply this subspace by the scalar column of representatives.
The map has lower bound one.
On its image the matrix (4) has norm at most \(\sqrt r\,e^{-\epsilon u}\) by the defining restrictions.
This reasoning applies to affiliated entries since each component of the product with the scalar column is the combination \(Y\) in its own position, acting boundedly on that projection.
The image therefore has trace at most the mass of \(|M|\) on \([0,e^{-\epsilon u/2}]\) along \(\omega\).
The matrix (4) is invertible there, and the remaining positive small mass tends to zero by (5).
Thus the displayed trace tends to zero.
This proves the full scalar rank assertion for \(F_0\).
The two ranks on the tensor products with \(\mathbb C_\omega\) and \(F_0\) consequently agree on \(D_a\otimes_K K'\), by elimination as above.

### The same flag at both ranks

Use (2) of [C1283](Yin_C_A1283_v1.md#scalar-extensions-and-a-flag) with ground field \(K\), algebraic closure \(K'\), and the row matrices over the respective \(D_a\).
The maximum of the defect over \(K'\) exists, since the rank values just obtained are integers in a fixed range.
Choose successively extensions of least dimension attaining that maximum, starting from zero, and append the full space if needed.
With \(h,l\) as in C1282 this gives \(l\le n\).
The same flag is valid over **both** larger fields.
Indeed the interval replacement of C1283 uses just invariance under coefficient automorphisms fixing \(K'\), equality on restriction and algebraic closedness.
These hold by the two full scalar rank assertions.
In more detail the rank constraints are closed by [C1022 (2)](Yin_C_A1022_v1.md#polynomial-sublevels), their defining equations descend by the invariant echelon bases, and a solution at either larger field gives one over \(K'\) by the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).

Represent the flag by orthogonal projections over \(K'\), using the conjugation on \(\mathbb C_\omega\).
A Gram matrix of a column basis is invertible by the ordinary Hilbert space criterion at the indices where that basis has full rank.
Thus the projection formulas make sense, and all their finite identities and scalar ranks hold along \(\omega\).
Reduction gives idempotents with the same ordinary dimensions over \(F_0\).
The ranks of the row images of these projections at the indices are integers by the single-character argument.
They therefore equal their ordinary ultralimit ranks along \(\omega\), as needed for the dimension equalities in C1282.

The [increment comparison of C1283 (4)](Yin_C_A1283_v1.md#moving-subspaces-on-an-increment) now verifies all the strict inequalities in C1282 (2).
Indeed every moving scalar projection on an increment has bounded entries, so reduces to an idempotent over \(F_0\) in the required interval after adding the previous member of the flag.
The component in the previous row image has rank at most its ordinary rank, the same rank as that over \(F_0\) on this flag.
Subtracting this bound from the new \(r_0\) gives the lower bound for the projected row.
Minimality and the stopping rule over \(F_0\) give the strict inequalities, including those on the first and appended blocks.
By [C1282 (3)](Yin_C_A1282_v1.md#the-stack), using \(l\le n\),
\[
                  b_L(t_i)\le e^{-u+o(u)}
                                   +\sum_{j\le h}\sum_a b_{D_{aj}}(e^{-u}).
                                                                    \tag{6}
\]
Here \(D_{aj}\) denotes a projected row as in that estimate.

Each such row is a fixed regular expression in the vertex letters and the projection coefficients from \(K'\) on an ultrafilter set.
Use the [return to the original tests of C1283](Yin_C_A1283_v1.md#returning-to-tests-over-the-given-fields).
First take the finite graph test, including the conjugates of the scalar entries.
Then use multiplication matrices over \(K\) in a basis of a finite extension in \(K'\).
The direct sum decomposition over that extension's embeddings, with the original test as one summand, is a finite collection of identities over \(K'\), hence holds on representatives along \(\omega\).
The change matrices and their inverses have norms \(e^{o(u)}\) or smaller because their entries lie in \(K'\).
The resulting test over \(D_a\) is represented by fixed regular expressions in the commuting product, including all \(K\)-coefficients.
Thus each term of the sum in (6) is bounded by \(b_Z(e^{-u/2})\) for such a test \(Z\), hence by \(b_L(t_i)/i\) by (5).
This is a contradiction since \(e^{-u+o(u)}=o(b_L(t_i))\) and the number of terms is fixed.
This proves the fiber estimate for \(L\) and hence for \(X\).

### Integration and the alternatives

Integration over the common central characters proves (3).
At \(f=\mathbb Q\) clearing the finitely many denominators just rescales the thresholds by fixed constants.
For the moment statements integrate against \(p x^{p-1}\) at \(t=e^{-x}\), starting at zero or at a cutoff tending to infinity.
The argument on the right becomes \(\gamma x-\log C\), an increasing affine change with the weights comparable at infinity.
This gives bounded moments and the vanishing of the uniform tail integrals, respectively.
For nonnegative logarithmic depths the latter is equivalent to uniform integrability of their \(p\)-th powers, since the mass term \(x^p b(e^{-x})\) is bounded by the integral starting at \(x/2\) divided by \(1-2^{-p}\).
Power bounds pass by composition.

Torsion-freeness of the vertices implies that of \(G\) by free product normal form.
For \(P_m\) the kernel \(H\) and the product of the vertex quotients are torsion-free under the last hypotheses.
Thus \(P\) is torsion-free too.
If (2) fails at \(f=\mathbb Q\) then some rational matrix on a finite commuting product has nonintegral rank.
Hence complex strong Atiyah fails on the torsion-free class and [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) supplies the indicated matrix.
Otherwise (3) and its uniform consequences apply.
The finitely many tests in (3) and the uniform bound on the positive logarithms of each fixed word matrix give the last implication.

## Current assessment

[Selected decision](#decision-reviewed-commuting-copies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:01 |
| status | open |
| reason | The uniform comparison via the matrix of distinct copies at ordinary and moving cutoffs awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both rank hypotheses, (3) in the fibers and after integration, the three uniform consequences and the torsion-free alternatives. |
| argument | [Argument](#argument) | Commuting copies and their scalar field, the two full scalar ranks, flag transfer, the finite test return and the alternatives. |
| dependency | [C1284](Yin_C_A1284_v1.md#decision-reviewed-central-small-spectrum) | Central section representations, free stack, group embeddings, shears and integrated spectral measures. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Denominator on products of support projections in the regular closure. |
| dependency | [C496](Yin_C_A0496_v1.md#coordinate-fields-and-scalar-extension) | Common left and right multiples in a domain spanned by scalar multiples of a division ring. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Ordinary tests on both tails of regular expressions in the commuting product. |
| dependency | [C1283](Yin_C_A1283_v1.md#argument) | Finite test contradiction, residue field and Sylvester inequalities, descent of trials, increment comparison and scalar basis change on the return to tests. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Zariski closed sublevels. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | A common trial over the algebraic closure. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Moving spectral estimate for the stack in the selected fibers. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free matrix conclusion if complex strong Atiyah fails. |

### Decision reviewed-commuting-copies

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:05 |
| status | proved |
| reason | R1236 checks the full scalar ranks for the two fields and exact integrality in the selected fibers. They make it possible to use the same flag with varying groups, and the graph tests in the commuting product keep finite lists throughout. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both rank hypotheses, (3) in the fibers and after integration, the three uniform consequences and the torsion-free alternatives. |
| argument | [Argument](#argument) | Commuting copies and their scalar field, the two full scalar ranks, flag transfer, the finite test return and the alternatives. |
| dependency | [C1284](Yin_C_A1284_v1.md#decision-reviewed-central-small-spectrum) | Central section representations, free stack, group embeddings, shears and integrated spectral measures. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Denominator on products of support projections in the regular closure. |
| dependency | [C496](Yin_C_A0496_v1.md#coordinate-fields-and-scalar-extension) | Common left and right multiples in a domain spanned by scalar multiples of a division ring. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Ordinary tests on both tails of regular expressions in the commuting product. |
| dependency | [C1283](Yin_C_A1283_v1.md#argument) | Finite test contradiction, residue field and Sylvester inequalities, descent of trials, increment comparison and scalar basis change on the return to tests. |
| dependency | [C1022](Yin_C_A1022_v1.md#polynomial-sublevels) | Zariski closed sublevels. |
| dependency | [The26b U002](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | A common trial over the algebraic closure. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Moving spectral estimate for the stack in the selected fibers. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free matrix conclusion if complex strong Atiyah fails. |
| review | [R1236](../audits/reviews/Yin_R_A1236_v1.md#finding) | Full statement including (3) at the characters, both rank hypotheses, the uniform transfers and the two torsion-free alternatives. |
