---
author: Yin
---

# Two free factors suffice for integral tests of complex rank convergence

[The product tests of C458](Yin_C_A0458_v1.md#statement) use spatial products of a number of tuples depending on the complex parameters.
For marked groups the following criterion uses just two free factors for **all** complex parameters together, without any restriction on the groups.
It is an equivalence.
For a group with algebraic minimal field the extra factor is unnecessary.
We also give a two-factor sufficient condition for spatial products when the limiting group is ICC.

## Statement

### Marked groups

Let \(G_i\to G\) be convergence of discrete groups with markings of a fixed finite length.
Use left convolution, canonical traces and sums on matrix diagonals.
Compare the ranks of the **same** rectangular word matrix on the indicated markings.
In each product list the two markings separately.
The following are equivalent.

1. For every fixed complex word matrix its ranks on \(G_i\) converge to its rank on \(G\).
2. The same holds for all word matrices with coefficients in the field \(F(G)\) of [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group).
3. For every fixed integral word matrix the ranks converge to the correct limit on
   \[
                         G_i*G\longrightarrow G*G .
   \]
4. For every fixed integral word matrix the ranks converge to the correct limit on
   \[
             G_i*G_j\longrightarrow G*G
                      \qquad(i<j,\ i\to\infty).                     \tag{1}
   \]
5. For each fixed rectangular shape and finite word support the rank discrepancy between \(G_i\) and \(G\) tends to zero **uniformly** over all complex coefficients.
   Equivalently one can require the uniform graph and slope comparisons of [C972](Yin_C_A0972_v1.md#a-pointwise-criterion) on the generators and their inverses.

If \(F(G)\) is algebraic over \(\mathbb Q\), convergence on \(G_i\to G\) of all fixed integral matrix ranks alone is equivalent to these conditions.
There is no field hypothesis on the approximating groups.
In general, if integral ranks converge on the original sequence but one fixed complex test fails, then \(F(G)\) contains a transcendental element.
In particular a transcendental singleton rank sublevel occurs on \(G*G\) for an integral pencil.

If the groups are torsion-free then so are the groups in the free product tests.
A common multiple of orders of all finite subgroups remains a common multiple.
Finite presentation is preserved on products of two finitely presented members.
For any class closed under binary free products, continuity of every integral word rank on the marked groups in that class at each marking length is equivalent to continuity of every complex word rank.
The class need not be closed under limits.

### Tracial tuples and spatial products

More generally take unitary tuples \(X_i\) in finite von Neumann algebras with faithful normal tracial states, converging in joint star moments to the tuple \(X\) of the marked generators of \(G\) with canonical trace.
Word matrices may use inverses, and ranks use the respective tracial states.
Conditions 1, 2 and 5 for \(X_i\to X\) remain equivalent and the assertion for \(F(G)\) algebraic still holds.

For any such \(G\), a sufficient test for these conclusions is convergence of **integral** ranks on the tuples consisting of \(X_i\) and a fixed copy of the marked \(G*G\), with the latter factor equipped with its canonical law.
Use either their spatial product or their tracial free product and the same convention at the limit.
For \(G\) ICC the fixed spatial factor can be reduced to just \(G\).
In that case convergence of integral ranks on \(X_i,X_j\) acting on distinct spatial factors as in (1), with limit two spatial copies of \(X\), also suffices.
We do not assert the converse for spatial products.

## Argument

### Domination at the limit

Let \(D\) denote the free group on the marking.
For a subfield \(k\subseteq\mathbb C\), consider the canonical rank \(r\) on \(\mathbb C D\) induced by the limiting tuple.
By [C1028](Yin_C_A1028_v1.md#the-case-of-complex-scalars), applied to \(R=kD\), this rank is maximal among extensions of \(r|_{kD}\) if \(F(G)\) is algebraic over \(k\).
Indeed the automorphisms fixing the algebraic closure of \(k\) in \(\mathbb C\) fix \(F(G)\), and [C1025, (1)](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) gives invariance.
Every complex matrix on \(G\) lifts to a word matrix since the tuple is a marking.

Every cluster point \(p\) of the ranks of \(X_i\) on \(\mathbb C D\) satisfies \(p\ge r\) on every matrix.
For a word matrix \(A\) with \(n\) inputs take \(c\) greater than the common squared norm bound from its coefficients.
At each tuple the rank is
\[
           \sup_{l\ge1}
               \left(n-{\rm t}\big((I-A^*A/c)^l\big)\right).
\]
Each fixed term converges by moments.
This gives lower semicontinuity and the asserted domination, as in [C458](Yin_C_A0458_v1.md#passing-to-fixed-copies).
The pointwise rank space is compact by the closed Sylvester axioms.
Thus if ranks converge on \(kD\), maximality forces all cluster points to equal \(r\) and gives convergence on \(\mathbb C D\).
Take \(k=F(G)\), or \(k=\mathbb Q\) under the algebraicity hypothesis, since integral ranks give rational ranks by clearing denominators.
Marked convergence gives the required moment convergence.
This proves the equivalence between 1 and 2, the algebraic assertion and the necessity of a transcendental field element in the indicated failure.
For the singleton conclusion use \(F(G)\subset R_{\mathbb Q}(G*G)\) for nontrivial \(G\) and the [singleton graph in C1024](Yin_C_A1024_v1.md#a-single-exceptional-point).
That construction for an actual scalar uses no factoriality.
Clearing rational denominators preserves the sublevel.
For the trivial group the field is rational.

On uniformly bounded letters the first comparison in [C972](Yin_C_A0972_v1.md#a-pointwise-criterion) of fixed affine slopes follows from moments by polynomial approximation on a bounded interval.
Together with fixed complex ranks, C972 gives uniform comparison of all ranks on fixed shapes, using adjoint letters throughout.
One can also list the finitely many words of the chosen support as the new bounded tuple, since each fixed affine rank on these words is a word matrix rank of the original tuple.
The converse is immediate, giving 5.

### A fixed scalar in the joint tests

We use the following elementary observation.
Suppose fixed integral ranks converge on a joint tuple consisting of a moving tuple and other letters, and that each required coefficient is given by a fixed rational star-regular expression in the joint tuple.
Suppose each expression has the **same scalar value** at every sufficiently late index and at the limit.
Then ranks on the moving tuple converge for all word matrices with those coefficients.
Indeed rational ranks converge, and the graph equations for each expression and their products with the moving words give a fixed system \(S\) and output row block \(C\).
By [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), the tested rank is
\[
                             r\binom{S}{C}-r(S)
\]
at every relevant tuple.
The relative inverses are represented by equations on the original letters and their adjoints.
This uses no independent convergence of the inverses.

For condition 3 assume \(G\ne\{1\}\) and fix a word \(w\) nontrivial in \(G\), hence eventually nontrivial in \(G_i\).
In \(G_i*G\) the fixed second factor and its conjugate by \(w(G_i)\) generate a copy of \(G*G\).
In an alternating product of nonidentity elements the conjugating syllables are separated by nonidentity syllables of the second factor.
The same is true at the limit.
By [C1025, (3)](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) and the field of a free product, every element of \(F(G)\) has a finite rational star-regular expression on this copy.
The expressions use fixed words, and their scalar outputs are unchanged by the actual subgroup inclusions.
Thus 3 gives 2.
For trivial \(G\), eventually every marked generator is the identity and the conclusions are immediate.

For the joint tracial test with \(G*G\) as fixed factor use its given letters directly.
The inclusions in both spatial and tracial free products preserve the traces, affiliated operations and relative inverses, so the same observation applies.
If \(G\) is trivial the integral tests on the moving tuple already suffice.
For ICC \(G\) one has \(F(G)=E_{\mathbb Q}(G)\cap\mathbb C\) by C1025.
In the fixed spatial factor \(G\), approximate each required scalar arbitrarily closely in rank by a rational star-regular expression.
Substituting those same expressions at every index and at the limit keeps all ranks within the sum of the coefficient errors counted with multiplicity, by the product and sum bounds.
Each substituted rank converges by the fixed graph formula, whose proof works also for a fixed nonscalar output.
Let the errors decrease to zero.
This proves the one-fixed-factor spatial test.

### Two distinct moving indices

In condition 4, for each fixed integral test let \(b\) be its rank at \(G*G\).
For \(i\) large enough its rank at \(G_i*G_j\) is at most \(b+\epsilon\) for every \(j>i\).
For this fixed \(i\), let \(j\to\infty\).
Free products respect marked convergence by reduced words, since a fixed finite reduction uses only finitely many factor equalities and inequalities.
Lower semicontinuity of rank gives the same upper bound at \(G_i*G\).
Lower semicontinuity again as \(i\to\infty\) gives 3.
For the spatial pairs use precisely the same argument, with moment convergence instead of marked convergence since mixed word traces factor across spatial coordinates.
This proves their sufficiency in the indicated ICC case.

Conversely, 1 implies 4.
Use [the two rows at a cut, C515, (10)](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms).
For efficiency the matrices in a word decomposition may be taken on the formal words, before any cancellations in the groups.
Splitting off products adds identity pivots and reduces the rank to that of a stack of two row blocks \(L_1,L_2\), each on its own marking.
Its nullity is
\[
           \max_p\big(\operatorname{Tr}p-r(L_1p)-r(L_2p)\big)
\]
over complex scalar projections in the input size.
By 5 each row rank converges uniformly in \(p\), since the words, sizes and supports are fixed.
The same is true of their sum when \(i,j\) both tend to infinity.
Thus the maxima converge with the same rank shifts, proving 4.
This step would not follow from unrestricted exchange of a pointwise limit and a maximum.

### Consequences for classes

The group properties asserted in the statement follow by the free product presentation and the finite subgroup argument of [C1025](Yin_C_A1025_v1.md#rank-preserving-automorphisms-before-identifying-their-field).
For a class closed under binary free products, any convergent sequence with its limit in the class gives a second such sequence by taking the free product with that fixed limit.
Apply condition 3 to obtain 1 if all integral word ranks are continuous.
The reverse implication is by restriction.
Sequential continuity suffices since the topology at fixed marking length is metrized by agreement on word balls.

## Current assessment

[Selected decision](#decision-reviewed-two-factor-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:56 |
| status | open |
| reason | Verify the free product equivalence and the spatial sufficient tests, especially which copy must be held fixed for the scalar substitutions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions 1–5, singleton consequence, preservation of group constraints and continuity on classes, and the precise one-sided spatial and tracial extensions. |
| argument | [Argument](#argument) | Maximality and moment semicontinuity, constant scalar expressions on a fixed subgroup, passage between distinct moving indices and uniform optimizer comparison. |
| dependency | [C1028](Yin_C_A1028_v1.md#the-case-of-complex-scalars) | Maximality from invariance over the algebraic closure, applied on the free word ring. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Minimal field, finite recovery on two copies and rank approximation on the single ICC group. |
| dependency | [C1024](Yin_C_A1024_v1.md#a-single-exceptional-point) | The actual singleton construction on the auxiliary free product. |
| dependency | [C972](Yin_C_A0972_v1.md#a-pointwise-criterion) | Uniform rank, graph and slope conclusions from fixed ranks and moments. |
| dependency | [C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Free product formula with two rows and scalar edge. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Finite equations for scalar and nonscalar auxiliary expressions. |
| support | [C458](Yin_C_A0458_v1.md#passing-to-fixed-copies) | Earlier spatial tests and passage to a fixed index by semicontinuity. |

### Decision reviewed-two-factor-tests

| Field | Value |
| --- | --- |
| date | 2026-12-20T21:01 |
| status | proved |
| reason | Maximality over the limiting field fixes every cluster rank. The stationary copy supplies its scalar expressions, and the uniform vertex estimate compares the optimizers for two moving groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions 1–5, singleton consequence, preservation of group constraints and continuity on classes, and the precise one-sided spatial and tracial extensions. |
| argument | [Argument](#argument) | Maximality and moment semicontinuity, constant scalar expressions on a fixed subgroup, passage between distinct moving indices and uniform optimizer comparison. |
| dependency | [C1028](Yin_C_A1028_v1.md#the-case-of-complex-scalars) | Maximality from invariance over the algebraic closure, applied on the free word ring. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Minimal field, finite recovery on two copies and rank approximation on the single ICC group. |
| dependency | [C1024](Yin_C_A1024_v1.md#a-single-exceptional-point) | The actual singleton construction on the auxiliary free product. |
| dependency | [C972](Yin_C_A0972_v1.md#a-pointwise-criterion) | Uniform rank, graph and slope conclusions from fixed ranks and moments. |
| dependency | [C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) | Free product formula with two rows and scalar edge. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Finite equations for scalar and nonscalar auxiliary expressions. |
| support | [C458](Yin_C_A0458_v1.md#passing-to-fixed-copies) | Earlier spatial tests and passage to a fixed index by semicontinuity. |
| review | [R988](../audits/reviews/Yin_R_A0988_v1.md#finding) | All five equivalent conditions, mixed-index quantifiers, tracial and ICC hypotheses, the distinct scope of spatial tests and passage to classes. |
