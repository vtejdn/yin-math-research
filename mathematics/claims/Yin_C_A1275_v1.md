---
author: Yin
---

# Uniform bounds on mixed words from the factors and the fields of their limits

On 22 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C1026](Yin_C_A1026_v1.md#free-products) identified the coefficient field needed for individual determinant class.
Here the factors may vary independently.
I first compare the positive spectral mass near zero with finitely many tests at the vertices, including a comparison for one graph without rank assumptions.

## Statement

Use left convolution of discrete groups, group traces summed on matrix diagonals, regular ranks \(r\), positive singular mass \(b_X(t)=\mathrm t(\mathbf1_{(0,t]}(|X|))\) and logarithm \(\mathcal P\) omitting zero.
A test on a marked group is a fixed rectangular word matrix on the marking, including inverses.
The marking generates the group.
Use the field
\[
              F(J)=R_{\mathbb Q}(J*\mathbb F_2)\cap\mathbb C
\]
of [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), with the actual star-regular closure in the affiliated algebra and free group of rank two.
All composita and algebraic closures below are inside \(\mathbb C\).

### Comparison on graphs

Use a fixed finite connected graph of groups with finite edge groups, a fixed maximal tree and fixed words for the two embeddings of every edge group element.
The vertices may vary over a family of tuples of marked groups, with fixed finite marking lengths.
Include the stable letters off the tree in the marking of the fundamental group.
At each vertex consider the closure of its family in the marked topology.
The edge words are required to give injections throughout the family, so also on its closure.
Let \(K\) be any conjugation-stable field containing \(F(J)\) for every group \(J\) in these vertex closures.

Suppose that at each vertex the rank of each fixed test over \(K\) is locally constant on that vertex closure.
For every fixed test \(A\) over \(K\) on the fundamental group there are finitely many vertex tests \(B_j\) over \(K\), each on a single indicated vertex, and \(C\ge1,\gamma>0\) such that throughout the family
\[
         b_A(t)\le C t^\gamma+\sum_j b_{B_j}(C t^\gamma)
                                \qquad(0<t\le1).                          \tag{1}
\]
The rank of \(A\) is locally constant on the closure of the parameter tuples.
For a **single graph** the comparison applies without any rank condition, even on an infinite connected graph with finite edge groups and arbitrary vertex groups.
In that case take \(K\) containing all the vertex fields and use a finite group-ring matrix at the fundamental group and finite group-ring matrices at the vertices.

### Exact tests on free products

Let \(\mathcal F\) be a nonempty family of groups marked by \(d<\infty\) generators.
Use
\[
                K=\mathbb Q\big(F(J):J\in\overline{\mathcal F}\big).          \tag{2}
\]
Here the bar denotes marked closure.
Use the following properties separately, each required for every fixed test \(A\) over the indicated coefficients, uniformly in the groups being tested.
With \(p>0\) fixed, put
\[
              M_{p,A}(u)=\int_u^\infty p x^{p-1} b_A(e^{-x})\,dx .
\]

* Bounded \(p\)-th negative logarithmic moment means \(\sup M_{p,A}(0)<\infty\).
  At \(p=1\) this is exactly a uniform finite lower bound on \(\mathcal P(A)\).
* Uniform integrability of this moment means \(\sup M_{p,A}(u)\to0\) as \(u\to\infty\).
* A power bound means \(b_A(t)\le C_A t^{\alpha_A}\) for \(0<t\le1\) with \(C_A<\infty\), \(\alpha_A>0\).

For any one of these properties consider the conditions below.

1. For every fixed \(r\ge1\) the property holds over the integers on \(G_1*\cdots*G_r\) for independently chosen \(G_i\in\mathcal F\), with the separate markings and repetitions allowed.
2. It holds over \(K\) on the individual members of \(\mathcal F\).
3. It holds over the algebraic closure of \(K\) on those individual members.

Then \(1\Rightarrow2\Leftrightarrow3\) without rank assumptions.
All three are equivalent if
\[
              \{r_G(B):G\in\mathcal F\}\text{ is finite
                 for each fixed test }B\text{ over }K .                    \tag{3}
\]
In particular a common denominator for complex ranks suffices.
With (3), condition 2 also implies (1) for every fixed free product test over \(K\).
If all the limit fields are algebraic over \(\mathbb Q\), including those at the members themselves, one can replace condition 2 by integral tests on the individual members.
For a singleton family the equivalences require no added assumption since (3) is automatic.

In all these comparisons the number of factors and the formal word lists are fixed per test.
The bounds do not address arbitrary markings of the products by new generators of unbounded syllable length.

## Argument

### Elementary changes in a test

If \(A\) is multiplied on either side by bounded invertible matrices of bounded inverse norms, its positive singular mass at \(t\) is bounded by the previous one at a constant times \(t\), and conversely given the same bounds on the norms.
For a left multiplier use the order comparison for Grams on the common support as in [C516, (4)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
For a right multiplier take adjoints.
Adding identity summands can only increase the counted mass and gives no change below one.
All these operations have the usual rank shifts.

For \(E\) conjugation-stable, a fixed regular expression on a marking with coefficients in \(E\), allowing blocks, adjoints and relative inverses, has \(b_X(t)\le b_B(t)\) for a fixed word matrix \(B\) over \(E\).
Use [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), whose [graph equations](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) are independent of the evaluation.
The equations for a rectangular relative inverse also work with the same two block equations \(y=A^*w,\ A^*(Ay-x)=0\), as in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
They give the single-valued graph on affiliated columns, with arbitrary inputs and possibly nonunique auxiliary witnesses.
For \(E=\mathbb Q\) one may take \(B\) integral by clearing the equations before appending coordinate rows.

Let \(k\) be the algebraic closure of \(K\).
For a test over \(k\) replace the coefficients by multiplication matrices over \(K\) in a basis of a finite extension containing them.
By [the separable scalar extension calculation of C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms), the result is related by fixed invertible scalar changes on the two sides to the direct sum over all embeddings over \(K\).
Thus the original \(b\) is bounded by that of one \(K\)-test with a fixed change of threshold.
This part uses no rank hypothesis.
If \(F(J)\subseteq K\), all the conjugates have the same rank on \(J\) by [C1025, (1)](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), since each embedding extends to an automorphism of \(\mathbb C\) fixing \(K\).
Hence on the indicated vertex closures the rank of a \(k\)-test equals that of the \(K\)-test divided by the extension degree.
In particular it too is locally constant.

### Free sums along the family

The parameter closure of the vertex tuples is compact and metrizable.
Indeed one records the relators on each marking by their indicators on the countable free group, and being a normal subgroup is closed.
For a fixed word the tree amalgams and subsequent HNN extensions depend continuously in the marked topology on these parameters.
At each cut the normal form test uses only finitely many factor equalities, including the tests of membership in an edge copy by comparison with every element of that finite copy.
After a reduction the length subject to cancellation decreases.
Thus all decisions for a fixed word at the limit persist near that point.
This uses the [graph presentations and normal forms in C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms).
Consequently joint star moments with the finite base converge, since a word trace is just the indicator of equality to the identity.
At intermediate stages the field of each component group is contained in \(K\) by [C1025](Yin_C_A1025_v1.md#groups-and-fields).

Work over \(k\) first.
At each new cut assume the factor tests over \(k\) have locally constant ranks on the parameter closure and comparison (1) with tests over \(k\) at the vertices already used.
At a vertex this holds by the preceding scalar argument and the identity comparison.
For a fixed \(k\)-test \(A\) after the cut use [the bounded word splitting of C515](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms).
For an amalgam it produces two rows \(L_a\) over the two factor rings, free after forming their Grams over the input matrix amplification of the finite edge algebra.
More precisely the Grams belong to the two free amplified algebras.
For the HNN relation \(t C_2 t^{-1}=C_1\) use the two copies of \(A\) formed by replacing each entry \(x\) by \(x I_2\).
Use the old group \(J\), \(U=\operatorname{diag}(1,t^{-1})\), and the free pair
\[
           M_2(\mathcal N(J)),\qquad U M_2(\mathcal N(C_1))U^*,
       \qquad
           \mathcal B_0=\operatorname{diag}(\mathcal N(C_1),\mathcal N(C_2))
\]
from the same calculation.
Apply [C1274](Yin_C_A1274_v1.md#statement) with the state on these two coordinates obtained by dividing the summed trace by two, and restore the factor of two in any comparison for the doubled matrix.
Undo \(U\) in the second factor to obtain fixed finite group tests, using the specified edge identification.
These tests have fixed ranks and a positive gap above zero whenever they have nonzero spectrum.
The first factor uses ordinary matrices over \(J\) after expanding the two coordinates.
In either case every split is made on formal words, before evaluation, so the rows, identity shifts and a bound on all shear and inverse shear norms are fixed.

Fix a parameter point.
Choose the flag of C1274 with coefficients in \(k\) in the finite base, in group coordinates.
This is possible successively by [C515, (11)](Yin_C_A0515_v1.md#choosing-projections-over-the-given-field).
Specifically, with the current projection and the identity as endpoints, a trial maximizer in that interval can be replaced by a projection over \(k\) of the same trace with no smaller defect.
The argument for (11) uses only algebraic closedness, conjugation stability and invariance of the two rank functions under automorphisms fixing \(k\), all available by C1025 or finite regular matrices.
It requires no logarithmic hypothesis.
The trace is preserved, so an extension of least positive trace increment remains one.
The choice is made at the fixed point only.

The ranks of \(L_a W_j\) are locally constant there by the induction hypothesis, since they are fixed \(k\)-tests after the coordinate identifications.
Thus [C1274, (1)–(3)](Yin_C_A1274_v1.md#statement) applies on every sequence tending to that point, with the same flag at the limit.
It gives eventual equality of the rank after the cut, including the fixed shifts, hence local constancy.
It also gives in a neighborhood a comparison (1) with the \(D_{aj}\) of C1274 in place of the vertex tests.
Indeed for nonempty input take the fixed exponent \(1/(2l)\) by inverting the change of threshold in (3) there.
The shear and trace constants can be absorbed in \(C\), with repetitions of tests if needed, and on the rest of \((0,1]\) use the input dimension bound.
The empty input has no positive singular mass.
If no neighborhood and constant worked with these fixed tests and exponent, points at distance less than \(1/i\) failing the comparison with \(C=i\) would contradict its eventual validity along that sequence.

Each \(D_{aj}\) is a fixed regular expression over its factor with coefficients in \(k\), since the projection onto the closed image of \(Y\) is \(YY^\dagger\) with the relative inverse.
Use the graph equations above, followed by the induction hypothesis on the resulting word matrices.
In the finite HNN factor a fixed gap absorbs the term into the power bound.
The comparisons compose, since on sufficiently small \(t\) the substituted thresholds are at most one, and their exponents multiply.
One may decrease exponents, increase constants and concatenate the finite lists, using the input dimension bound for larger \(t\).
A finite subcover of the parameter closure gives (1) with \(k\)-tests at the vertices.
This proves the induction.
Finally change those tests to \(K\) by the fixed scalar extensions above.

For an arbitrary single graph take a connected finite subgraph containing the finitely many words and the required tree paths.
Restrict the vertex groups to the finitely generated subgroups containing the letters used and the images of their finitely many incident edge groups in that subgraph.
The same normal forms embed this smaller graph group, since membership in each retained edge image is unchanged.
The vertex fields can only shrink by C1025.
The right-coset decomposition preserves all regular spectral measures, both on the graph group and at the vertices.
Apply the finite result to this constant tuple.

### Tail conditions and marked limits

The moment formula integrates the nonnegative function
\[
 z\longmapsto
 \begin{cases}
       ((\log^-(z))^p-u^p)_+ & z>0,\\
       0 & z=0,
 \end{cases}
 \qquad \log^-(z)=\max\{0,-\log z\}
\]
against the singular measure, by integrating level sets.
In particular \(M_{p,A}(0)\) is the stated moment.
The difference between integrals over strict or closed upper endpoints of the level sets vanishes by integration in \(x\).
On \(\log^- z\ge 2u\), the integrand is at least \((1-2^{-p})(\log^- z)^p\).
Thus the vanishing condition is exactly uniform integrability at zero with the atom omitted.
Positive logarithmic parts are uniformly bounded on a fixed test by its coefficient norm and dimension.

All three properties are preserved by (1).
For large \(x\), \(C e^{-\gamma x}\le e^{-\gamma x/2}\).
Integrating then changes a moment tail by at most a fixed factor and a fixed rescaling of \(u\), apart from the exponentially decaying contribution of the power term.
On bounded \(x\)-intervals use the input dimension.
A power bound transfers directly by substitution.
The same reasoning applies to a fixed change of threshold and proves \(2\Leftrightarrow3\) by restriction of scalars.
It also proves the assertion about algebraic fields, using restriction to \(\mathbb Q\) and clearing ordinary denominators.

Each property passes to the marked closure for the same fixed tests.
Indeed the singular measures converge weakly by moments on a bounded interval.
The displayed function is nonnegative lower semicontinuous including at zero.
It can be approximated increasingly from below on that interval by continuous functions, giving the same upper bounds on its integrals at any limit.
For a power bound use the open interval \((0,t')\) for \(t'>t\), and then decrease \(t'\) to \(t\), using the dimension bound at \(t=1\).

Any of the three properties gives rank convergence at every limit for the tested word matrices.
In each case \(\sup b_A(t)\to0\) as \(t\downarrow0\).
For a bounded moment use \(b_A(e^{-x})\le x^{-p} M_{p,A}(0)\) for \(x>0\), and uniform integrability implies boundedness.
Approximating the indicator of zero by continuous functions supported near zero now gives convergence of nullities, including on the closure.
Thus under (3) and condition 2 the ranks over \(K\) are continuous with finite range on the closure and are locally constant there.
Apply (1) to the tree of the \(r\) factors with trivial edge groups.
It gives condition 1 and the asserted comparison.

### Supplying all the coefficients with fixed partners

Suppose condition 1 holds.
A finite free product of independently chosen members of \(\overline{\mathcal F}\) is a marked limit of such products from \(\mathcal F\), by the normal form argument above.
Hence condition 1 holds on the closure with the same bounds for each test.
If the family consists only of trivial groups then \(K=\mathbb Q\) by C1025 and clearing denominators gives condition 2.

Otherwise fix a \(K\)-test \(B\) on one member.
All its coefficients lie in the compositum of \(F(J)\) for a finite list of members of \(\overline{\mathcal F}\).
Take the free product \(H\) of that list, adding two copies of one nontrivial member.
By [C1025, (3) and the graph field formula](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), the coefficients lie in
\[
                          F(H)=R_{\mathbb Q}(H)\cap\mathbb C .
\]
Choose fixed rational regular expressions giving them there.
Their scalar values persist in \(G*H\) as \(G\) varies in \(\mathcal F\), by the trace-preserving subgroup inclusion, which preserves the affiliated operations and relative inverses.
The test \(B\) is therefore a fixed rational regular expression on \(G*H\).
Its singular measure is the one on \(G\).
Its \(b_B\) is bounded by the positive singular mass of one fixed integral test on the joint marking by the graph argument above.
The bound from condition 1 on the closure proves condition 2, without (3).

## Current assessment

[Selected decision](#decision-reviewed-uniform-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T14:29 |
| status | open |
| reason | The uniform comparison on graphs, its hypotheses on the ranks and the exact field test for free products await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparison (1), single arbitrary graph, fields of the limits in (2), and the three implications for the tail conditions with the stated use of (3). |
| argument | [Argument](#argument) | Moving cuts, local constants, compactness, graph expressions, moment tails and fixed partners from the closure. |
| dependency | [C1274](Yin_C_A1274_v1.md#decision-reviewed-free-cuts) | The fixed limiting flag, rank stabilization and singular mass estimate at one cut. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Graph normal forms, the free algebras for each cut, bounded word splitting and idempotent replacement in (11). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | The two graph bounds, comparison with a common support, and scalar restriction through separable extensions. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite systems for matrices and relative inverses in the affiliated algebra. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Rank invariance, field of the graph, actual regular scalars on a free product and subgroups. |

### Decision reviewed-uniform-products

| Field | Value |
| --- | --- |
| date | 2026-12-22T14:34 |
| status | proved |
| reason | The finite flags can be chosen over the algebraic closure and used locally at each cut. The closure supplies all needed scalar partners in the converse. R1226 verifies all three properties, retaining conjugation stability and the specified finite-range hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Comparison (1), single arbitrary graph, fields of the limits in (2), and the three implications for the tail conditions with the stated use of (3). |
| argument | [Argument](#argument) | Moving cuts, local constants, compactness, graph expressions, moment tails and fixed partners from the closure. |
| dependency | [C1274](Yin_C_A1274_v1.md#decision-reviewed-free-cuts) | The fixed limiting flag, rank stabilization and singular mass estimate at one cut. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Graph normal forms, the free algebras for each cut, bounded word splitting and idempotent replacement in (11). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | The two graph bounds, comparison with a common support, and scalar restriction through separable extensions. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite systems for matrices and relative inverses in the affiliated algebra. |
| dependency | [C1025](Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Rank invariance, field of the graph, actual regular scalars on a free product and subgroups. |
| review | [R1226](../audits/reviews/Yin_R_A1226_v1.md#finding) | All statements and uses of the named inputs, including the moving HNN cut, finite cover, moment bounds and realization of the fields of limits. |
