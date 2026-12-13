---
author: Yin
---

# A nonsofic group satisfying the integral determinant bound on every finite direct power

The main agent for Yin assembled this argument on 13 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v1.md#contract), following [S19](../strategies/Yin_S_A0019.md#route).
It uses the computable finite constraints for a regular group trace, the construction of a presentation from local coloring rules and the recovery of point stabilizers from vector-valued colors.
The last two steps were developed with the research delegates for those constructions.
We use the undecidability theorem of Bowen, Chapman and Vidick for tailored games.
The particular passage between games and stabilizer tests is based on Bowen, Chapman, Lubotzky and Vidick.
We give its proof at the precision needed here.

## Statement

There is a finitely generated discrete group \(G\) which is **not sofic** and for which, for every \(l,k\ge1\) and every \(B\in M_k(\mathbb Z[G^l])\),
\[
            (\operatorname{Tr}_k\otimes\tau_{G^l})
                         \big(f(|\lambda_{G^l}(B)|)\big)\ge0,
       \qquad f(0)=0,\quad f(t)=\log t\quad(t>0).                    \tag{1}
\]
Here \(\tau\) is the group trace in the left regular representation, \(\operatorname{Tr}_k(I)=k\), and the integral may initially be interpreted with value \(-\infty\).
In particular exponentiating at \(l=1\) gives the bound one of Lück for all square integral matrices, including singular matrices.
One can require \(G\) to contain an involution and to have low word problem, meaning that its word problem has Turing jump of degree \(0'\).

More generally, suppose that a family of sets \(\mathcal K_d\) of \(d\)-marked groups contains all sofic markings and is effectively closed uniformly in \(d\).
Here this means that outside each set the markings are covered exactly by a computably enumerable union of finite patterns of word equalities and inequalities, uniformly in the number of generators.
Then the family contains a nonsofic marking.
In fact the set of pairs consisting of a finite presentation and a word killed by **all** its sofic quotients is not computably enumerable, even restricting the input to presentations with the square of that word imposed as a relator.

The proof is existential.
We do not identify a finite presentation of the group \(G\).
Its group trace takes values zero and one on words.
No conclusion for torsion-free groups is asserted.

## Argument

### A computable test of the action on a finite set

We first show that from any Turing machine \(M\) one can compute a test of the form [C494, (1)](Yin_C_A0494_v1.md#statement) with the following implications.

* If \(M\) halts on the empty input, an everywhere passing finite model exists, with every letter of square one and \(J\) central as a permutation.
* If \(M\) does not halt, the supremum of passing fractions over arbitrary nonempty finite permutation models is strictly below one.

We use [Bowen, Chapman and Vidick, BCV24, arXiv:2501.00173v1, Theorem 2.31, p. 20](../literature/pdf/BCV24.pdf#page=20).
This gives a computable tailored game from \(M\), with a perfect Z-aligned signed permutation strategy commuting along edges in the halting case, and synchronous quantum value below \(1/2\) otherwise.
We accept the theorem at statement level.
We checked the [strategy and value conventions on pp. 15–18](../literature/pdf/BCV24.pdf#page=15) and the [encoding in Definitions 2.39–2.48, pp. 25–27](../literature/pdf/BCV24.pdf#page=25).
The encoding gives access to all the finite data below.
In particular one can run the finitely branching tree of the bounded sampler until it terminates on every branch, list its positive-probability edges and run the prescribed length and constraint computations on every relevant input.
The resulting lists may be large.
Only computability is used.

The game has questions \(x\) with disjoint finite sets of bits \(S_x\), some of which are designated readable.
An edge \(xy\) of positive probability tests answers on \(S_x,S_y\).
Given the readable bits \(\gamma\) on that edge, the game prescribes a list of linear equations over \(\mathbb F_2\) on all those bits, with a formal extra bit \(J\) of value one.
Acceptance means that all the equations hold.
For a question with joint spectral projections \(P^x_a\) indexed by answers \(a\), the probability of answers \(a,b\) on \(xy\) is
\(\tau(P^x_a P^y_b)\) with normalized matrix trace.
The observables within each question are commuting self-adjoint unitaries, the bit value \(c\) corresponding to eigenvalue \((-1)^c\).
Commutation between questions is not required for this quantum value.
If both questions coincide the same measurement is used, and one may first combine repeated coefficients in the equations.

Use the letters \(B=\{J\}\sqcup\bigsqcup_x S_x\).
Following [BCLV24, Definition 7.1, p. 38](../literature/pdf/BCLV24.pdf#page=38), we require \(J\) to move the point and specify the remaining conditions by a finite list of alternatives for words fixing it.
For each assignment of readable bits at all questions, use the following loop list.

1. Include the squares of all letters, the commutators with \(J\) and all commutators within each question.
2. For each readable \(X\) include \(J^{\gamma(X)}X\).
3. For each positive-probability edge and each equation selected by the readable bits, write its coefficients as \(\alpha\) including \(\alpha(J)\).
   Include the word
   \[
                   J^{\alpha(J)}
                    \prod_{X\in S_x} X^{\alpha(X)}
                    \prod_{Y\in S_y} Y^{\alpha(Y)}.                 \tag{2}
   \]
   Use a fixed order in each product, listing a shared variable only once.

Take all these alternatives in (1) of C494.
We may discard any questions outside the sampled edges.
This test asks for a single alternative working simultaneously at the given point.
The readable assignment can depend on that point.

### From the perfect strategy to a passing action

In the halting case use the perfect strategy supplied by BCV24.
The observables are signed permutations on one finite orthonormal basis, and readable ones are diagonal.
Represent a signed permutation by its action on the positive and negative copies of the basis vectors, and use the sign flip for \(J\).
This is a faithful group action on the signed set by the group of signed permutations.
In particular all required squares and commutators hold globally, and \(J\) acts without fixed points.
At a signed point take the readable signs of the underlying basis vector.

At an edge the two measurement algebras commute.
All products of answer projections at that edge are therefore projections.
Those corresponding to losing answers have trace zero by perfect play and positive edge probability, hence are zero.
For an equation selected by the readable signs, (2) acts as the identity on the sum of the joint answer projections with those signs.
Indeed its eigenvalue is the sign of that parity equation, which is positive on every nonzero summand.
The given basis vector lies in the sum because the readable observables are diagonal.
Both signed copies are fixed.
This proves the first implication.

### Recovering a quantum strategy in the limit

For the second implication it suffices to show that passing fractions tending to one would give synchronous quantum value one.
This is the limiting implication of [BCLV24, Theorem 7.3, p. 39](../literature/pdf/BCLV24.pdf#page=39).
Here is a direct proof adapted to the simultaneous alternatives above.
All numbers of questions, variables and words stay fixed.

Write \(o(1)\) for a quantity tending to zero along a sequence of such finite models.
Take two disjoint copies if necessary so the number of points is even.
Outside a fraction \(o(1)\) the permutation \(J\) acts in two-cycles by the test.
Pair the remaining points arbitrarily and use the resulting fixed-point-free involution for \(J\).
These changes preserve all the finite tests away from a fraction \(o(1)\), by following the finitely many path prefixes.

For each question separately we can make the elementary abelian action on \(S_x\cup\{J\}\) exact and the readable permutations diagonal on the signed basis, with a further change on \(o(1)\) of the points.
Indeed for the finite vector space on these letters let \(\rho(c)\) be the permutation given by a fixed ordered product for \(c\).
The multiplication table
\[
                        \rho(c)\rho(d)v=\rho(c+d)v
\]
holds for all pairs at \(1-o(1)\) of the points simultaneously.
Each required equality follows from finitely many uses of the square and commutator tests, implemented at finitely many translates.
The set where the whole table holds is invariant under every \(\rho(e)\), by applying the table at \(v\) first to \(d,e\), then to \(c,d+e\) and comparing with \(c+d,e\).
Within it the requirement that each readable permutation sends \(v\) to \(v\) or \(Jv\) is also invariant by commutativity.
This further subset still occupies a fraction \(1-o(1)\).
Use the original action there and set every letter in \(S_x\) equal to the identity on the complement, retaining the already fixed \(J\).
Since only \(J\) is shared between distinct questions, the changes are compatible.
The passing fraction is still \(1-o(1)\).

In the antisymmetric space of the \(J\)-pairs, the normalized differences of the two point masses give a basis.
Each question now acts by commuting signed involutions, with all readable observables diagonal.
Take the resulting joint spectral measurements as the quantum strategy.
For a readable assignment on an edge, denote its two diagonal projections by \(P,Q\) and the products of the observables in the two questions in (2) by \(U,V\).
For a selected equation, the expected parity sign multiplied by the indicator of this readable assignment is
\[
         (-1)^{\alpha(J)}\tau(PUQV)
            =(-1)^{\alpha(J)}\tau(QP U V).                          \tag{3}
\]
The expectation follows by summing the answer probabilities with the signs, and the equality uses \(QV=VQ\) and traciality.
The trace is normalized on the antisymmetric space.
The probability of the readable assignment alone is \(\tau(QP)\).

The diagonal projection \(QP\) selects basis vectors with exactly the specified readable signs.
At every passing point the second test fixes the readable assignment uniquely because \(J\) is a free involution.
Thus on every selected pair containing a passing point the signed product in (3) fixes its difference vector, by (2) and commutation of all letters with \(J\).
The pairs with no passing point form a vanishing fraction.
The diagonal entries of a unitary have absolute value at most one, so (3) differs from \(\tau(QP)\) by \(o(1)\).
Half the difference between the assignment probability and its signed expectation is the probability of that assignment and a violated equation.
Summing over the fixed finite lists shows that the quantum strategy wins with probability \(1-o(1)\).
This contradicts the nonhalting conclusion of BCV24 and proves the second implication.

### The sofic radical is not computably enumerable

For any finite presentation \(F_d/\langle\!\langle R\rangle\!\rangle\) with distinguished word \(w\), call \((d,R,w)\) a member of the sofic radical if every sofic quotient kills \(w\).
Use the analogous definition for a family \(\mathcal K\) of marked groups, always with the images of the \(d\) generators in the given order.

Apply [C494](Yin_C_A0494_v1.md#decision-reviewed-binary-table) to the test computed above.
For clarity, the positive direction uses the signed involution to prescribe binary functions whose values at the two points of each pair differ by one fixed nonzero vector.
The converse uses [C493](Yin_C_A0493_v1.md#decision-reviewed-row-separation) on the approximate models at one sufficiently large vector length and increasing relator prefixes.
It recovers point stabilizers with errors tending to zero.
The computable family includes all the lengths and all the prefixes.
By [C492, part 1](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) we therefore have a computable sequence \((d_i,R_i,w_i)\) of finite inputs, depending on \(M\), such that
\[
 \begin{split}
   M\text{ halts}&\quad\Longrightarrow\quad
      \text{every }w_i\text{ survives in some sofic quotient
                           of its presentation},\\
   M\text{ never halts}&\quad\Longrightarrow\quad
      \text{some }w_i\text{ dies in every sofic quotient
                           of its presentation}.                    \tag{4}
 \end{split}
\]
Indeed if every word survived in some sofic quotient, every local rule in the sequence would have arbitrarily accurate finite models.
The test value would then be one.
The presentations impose \(w_i^2=1\), adding this redundant relator also in the trivial presentation case.

If the sofic radical were computably enumerable on these squared-word inputs, run the recognition procedures for all the inputs of (4) in parallel by dovetailing.
This would recognize nonhalting on the empty input.
Halting is itself recognizable by simulation.
A decision would follow by running the two procedures in parallel, contradicting the halting theorem.
Indeed deciding halting on the empty input would decide it on any input by hardcoding the input.
A program halting on code \(e\) exactly when the decision says that program \(e\) does not halt on \(e\) gives the diagonal contradiction at its own code.
This proves the assertion about the sofic radical.
There is no need to decide which input in the second line of (4) works, or even to know the gap below one for the test of a nonhalting machine.

### Effectively closed families

For any uniformly effectively closed family \(\mathcal K\) as in the statement, membership in its radical is computably enumerable.
This is the [finite inconsistency argument of C466](Yin_C_A0466_v1.md#effective-compactness-and-radicals).
Encode a normal subgroup \(N\) of \(F_d\) by its membership bits.
The normal subgroup axioms, \(R\subseteq N\), \(w\notin N\), and exclusion of every forbidden pattern of \(\mathcal K_d\) are a computably enumerable system of finite Boolean constraints.
There is no such marked quotient precisely if some finite subsystem is inconsistent, by compactness.
This can be detected by enumerating the constraints and testing finite truth tables.

The \(\mathcal K\) radical is contained in the sofic radical since all sofic markings belong to the family.
On the squared-word inputs the inclusion must be strict by (4).
Choose a triple \((d,R,w)\) in the difference, with \(w\) killed in all sofic quotients.
There is a normal subgroup \(N\) satisfying the preceding constraints, and \(G=F_d/N\) is in \(\mathcal K_d\).
It cannot be sofic because \(w\notin N\).
The image of \(w\) has order two.
This proves the general assertion.

### The determinant family and the regular trace

For \(\mathcal K_d\) use the marked groups all of whose positive finite direct powers satisfy (1).
Every finite direct power of a sofic group is sofic.
For the product of two group approximations, act on the Cartesian product by the two permutations separately.
The relative product errors are at most the sum of those in the factors, and a nonidentity tuple has fixed fraction tending to zero on at least one factor.
Iterating proves the assertion.
Thus the [Elek–Szabó theorem, ES05, Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001) gives inclusion of all sofic markings.

To check effective closedness, at power \(l\) use formal \(l\)-tuples of words.
Every square integral matrix on \(G^l\) lifts to a finite such matrix \(A\).
For \(G=F_d/N\) the trace on a tuple is
\[
                   \tau_{G^l}(g_1,\dots,g_l)
                                =\prod_{i=1}^l\mathbf1_N(g_i).
\]
This is the regular trace, independently of any finite model.
Take an integer \(M_0\ge1\) at least the square of the formal coefficient sum in absolute value.
The spectrum of \(A^*A\) lies in \([0,M_0]\) after evaluation on every marked group.
The [rational polynomials of C466, (2)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) for this interval vanish at zero and decrease pointwise to \(f\) there and on all its positive points.
Each test
\[
         (\operatorname{Tr}_k\otimes\tau_{G^l})(p_j(A^*A))\ge0
\]
is an exact rational comparison on finitely many membership bits.
By monotone convergence applied to the difference from the first polynomial, all these tests together say precisely that the trace of \(f(A^*A)\) is nonnegative.
It is twice the trace in (1), including at the kernel since \(f(0)=0\).
The upper part is finite by boundedness.
All \(l,k,A,j\) may be enumerated uniformly in \(d\), proving effective closedness and hence the existence claimed in (1).

Finally, the class of possible \(N\) for the chosen triple and this family is nonempty and effectively closed.
The [low basis argument of C466](Yin_C_A0466_v1.md#word-problem-degrees) applies to that very class.
At each stage use \(0'\) to test whether also requiring the next oracle computation on its own index never to halt leaves a nonempty class.
The extra requirement is effectively closed, since each halting computation queries only finitely many bits.
Keep the requirement whenever possible.
A common member exists by compactness and its jump is determined by the choices, hence computable in \(0'\).
Every jump computes \(0'\), as seen by machines ignoring their oracle.
This gives a low word problem without losing detection or the determinant inequalities.

### Dependence on earlier results

The input on undecidability is [BCV24, Theorem 2.31](../literature/pdf/BCV24.pdf#page=20), including effectiveness of the game description.
No independent audit of that full compression theorem is claimed.
The argument adapts [BCLV24, Definition 7.1 and Theorem 7.3](../literature/pdf/BCLV24.pdf#page=38) and proves the finite-test implications above.
The group constructions and the analytic input for recognizing (1) are those of C492–C494 and C466, with their stated source hypotheses.
In particular the comparison of components uses a sofic approximation of the auxiliary Kazhdan group after introducing an independent separating factor.
It does not assume the group \(G\) finally selected has a sofic approximation.
The proof gives no equality of determinants with limits of finite determinants.

## Current assessment

[Selected decision](#decision-reviewed-determinant-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:11 |
| status | open |
| reason | The argument and the entire chain from the game input to the group with its regular determinant inequalities await independent review against A0007. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonsofic marking with the integral determinant bound on every finite power, low word problem, involution and the more general effective obstruction. |
| argument | [Argument](#argument) | Whole proof including the test from a machine, the quantifiers for the sofic radical, membership bits, the value assigned to the kernel and the low basis argument. |
| dependency | [BCV24](../literature/pdf/BCV24.pdf#page=20) | Theorem 2.31 with the strategy, value and encoding definitions on pp. 15–18 and 25–27. |
| dependency | [C492](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Part 1 only, its finite presentations, detection and recovery of approximate colorings. |
| dependency | [C493](Yin_C_A0493_v1.md#decision-reviewed-row-separation) | Recovering a finite permutation model with prescribed loops and moved points using the auxiliary sofic approximations. |
| dependency | [C494](Yin_C_A0494_v1.md#decision-reviewed-binary-table) | Both implications for the computably enumerated coloring instances and the resulting finite presentations. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational polynomial tests, effective compactness and low basis construction applied to the family with all finite powers. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Inclusion of sofic groups for the omitted-zero determinant convention. |
| support | [BCLV24](../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 and Theorem 7.3 for the stabilizer test and comparison with the direct limiting proof above. |

### Decision reviewed-determinant-separation

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:28 |
| status | proved |
| reason | The sofic radical cannot be computably enumerable, while the regular determinant tests on all powers define a uniformly effectively closed family. The same chosen quotient fails soficity and satisfies all the inequalities, with an involution and low word problem. |

For the spectral cutoff in the argument use \(M_0\ge\max(1,(\sum_{i,j,g}|A_{ij,g}|)^2)\) as in C466.
The nonhalting estimate used from BCV24 is \(\operatorname{val}^*(G_M)\le1/2\).
The strict endpoint in the printed statement is unnecessary.
The [threshold check](../audits/literature/BCV24/Yin_U001.md#bcv24-u001) distinguishes the supremum from attainment and records the relevant estimates.

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonsofic marking with the integral determinant bound on every finite power, low word problem, involution and the more general effective obstruction. |
| argument | [Argument](#argument) | Whole proof including the test from a machine, the quantifiers for the sofic radical, membership bits, the value assigned to the kernel and the low basis argument. |
| dependency | [BCV24](../literature/pdf/BCV24.pdf#page=20) | Theorem 2.31 with the strategy, value and encoding definitions on pp. 15–18 and 25–27, using only the nonhalting bound at most one half. |
| dependency | [C492](Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Part 1 only, its finite presentations, detection and recovery of approximate colorings. |
| dependency | [C493](Yin_C_A0493_v1.md#decision-reviewed-row-separation) | Recovering a finite permutation model with prescribed loops and moved points using the auxiliary sofic approximations. |
| dependency | [C494](Yin_C_A0494_v1.md#decision-reviewed-binary-table) | Both implications for the computably enumerated coloring instances and the resulting finite presentations. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational polynomial tests with the square of the sum of absolute coefficients, effective compactness and low basis construction applied to the family with all finite powers. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Inclusion of sofic groups for the omitted-zero determinant convention. |
| support | [BCLV24](../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 and Theorem 7.3 for the stabilizer test and comparison with the direct limiting proof above. |
| support | [BCV24 source note](../audits/literature/BCV24/Yin_U001.md#bcv24-u001) | Effective game data and the weak nonhalting threshold sufficient here. |
| review | [Independent finding R437](../audits/reviews/Yin_R_A0437_v1.md#finding) | Whole argument and exact task contract, including all finite powers, the omission of zero, the effective family and the low basis step. |
| review | [Independent finding R440](../audits/reviews/Yin_R_A0440_v1.md#finding) | Separate whole-chain check of the game reduction, the algebraic and component constructions, the two quantifier directions, and the same regular group trace. |
