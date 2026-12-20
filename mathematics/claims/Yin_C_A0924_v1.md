---
author: Yin
---

# Disintegrating Sylvester ranks over a central algebra of functions

Suppose an algebra has central functions which localize on a compact metric space.
The ranks of all matrices then determine finite measures on the space.
Conditioning gives a Sylvester rank on the algebra of germs at almost every point.
Passage from a germ to its value can discard some of the rank even at a point mass.

## Statement

### Central functions

Let \(K\) be a nonempty compact metric space and \(D\subset C(K,\mathbb C)\) a unital complex subalgebra with cutoffs.
This means that for each compact \(C\subset O\) with \(O\) open there is a function in \(D\) with values in \([0,1]\), equal to one on a neighborhood of \(C\) and supported in \(O\).
Let \(A\) be any unital complex algebra with a unital homomorphism \(D\to Z(A)\).
Write \(f B\) using this homomorphism, which may have a kernel.

Use normalized Sylvester matrix ranks \(\rho\) on \(A\).
These vanish on zero matrices, give the unit rank one, are additive on block diagonals, are bounded above on products by the smaller factor rank, and give block upper triangular matrices at least the sum of their diagonal ranks.
There are unique finite regular Borel measures \(\mu_B\) for the finite rectangular matrices over \(A\) with
\[
      \mu_B(O)=\sup\{\rho(f B): f\in D,\quad
                                  \operatorname{supp}f\subset O\}
                    \quad(O\text{ open}),\qquad \mu=\mu_{1_A}.      \tag{1}
\]
They have total masses \(\rho(B)\), so \(\mu\) is a probability.
They are affine in \(\rho\) and continuous from pointwise convergence of ranks to weak convergence of measures.
For any Borel set \(E\) with \(\mu(E)>0\), \(B\mapsto\mu_B(E)/\mu(E)\) is a normalized Sylvester rank.

### Ranks on germs

Put
\[
       I_x=\{a\in A:f a=0\text{ for some } f\in D
                                      \text{ equal to one near }x\},
                   \qquad A_x=A/I_x .
\]
This is a two-sided ideal, using products of cutoffs for sums.
Let \(B_x\) denote the image of \(B\) in the quotient.
There are normalized Sylvester ranks \(\rho_x\) on \(A_x\) for \(x\) in one set of full \(\mu\)-measure such that
\[
                        \mu_B(E)=\int_E \rho_x(B_x)\,d\mu(x)       \tag{2}
\]
for all \(B,E\).
Measurability is in the completion of \(\mu\), separately for each \(B\).
The conditional values are unique almost everywhere for each fixed matrix.
No common exceptional set for equality of two versions on an uncountable list of matrices is asserted.
Conversely any probability and such a family of ranks give a normalized rank by integration, with precisely the measures (1).

A rank is extreme among all normalized Sylvester ranks on \(A\) exactly when it is pulled back from an extreme rank on a **single** \(A_x\).
That \(x\) is unique.
The quotient need not be the point evaluation of the functions.

### The commutative test

Suppose now \(A=D\) via the identity, and every function nonzero at \(x\) has an inverse as a germ at \(x\).
These hypotheses hold for continuous functions and for smooth functions on a compact real interval.
For every such rank,
\[
                 \rho(B)\ \ge\ \int_K\operatorname{rank}_{\mathbb C}
                                               B(x)\,d\mu(x).       \tag{3}
\]
The following are equivalent.

1. Equality holds for every rectangular matrix.
2. \(\rho(f)=\mu(\{x:f(x)\ne0\})\) for every \(f\in D\).
3. \(\rho\) on scalar elements is lower semicontinuous in the uniform norm.

The right hand side of (3) is the largest normalized Sylvester rank below \(\rho\) that is lower semicontinuous in the uniform norm at all matrix sizes.
It suffices to require this continuity property on scalars.
For \(C(K)\) compare [Hung and Li, Proposition 5.12](../literature/pdf/HL23--arxiv-v4.pdf#page=20), on the largest lower semicontinuous dimension function below a rank on a unital \(C^*\)-algebra.
Here the construction of the measure, the germ ranks and the proof of (3) use only the stated algebraic and cutoff assumptions.

## Argument

### Measures from cutoffs

Use \(\rho(C+D')\le\rho(C)+\rho(D')\) for matrices of equal shape by factoring the sum through the block diagonal.
For an \(m\)-by-\(n\) matrix \(B\) one has
\[
     \rho(f B)\le \min(m,n)\rho(f)
\]
by centrality and the two diagonal factorizations.
Whenever \(h=1\) on \(\operatorname{supp}f\), one has \(\rho(f B)\le\rho(h B)\).
Consequently one can take the supremum in (1) over cutoffs with values in \([0,1]\), using a common cutoff for any finite list of tests inside the same open set.

Denote the right side of (1) by \(m_B(O)\).
It is monotone, zero on the empty set and has value \(\rho(B)\) on \(K\).
For \(O\subset\bigcup_i O_i\) and \(f\) supported in \(O\), cover its compact support by finitely many compact subsets of the \(O_i\).
This follows by taking finitely many smaller balls with closures in members of the cover and grouping by index.
Choose a cutoff \(h_i\) for each of the resulting compact sets in its \(O_i\).
After numbering the selected indices, write
\[
                     f=\sum_i f h_i\prod_{j<i}(1-h_j).
\]
The residual product vanishes on the support of \(f\).
Subadditivity proves \(m_B(O)\le\sum_i m_B(O_i)\).

For disjoint open sets \(O_1,O_2\) take \(f_i\) supported in them.
The block diagonal with entries \(f_1B,f_2B\) factors through \((f_1+f_2)B\).
Indeed choose cutoffs equal to one on the respective supports and supported in the corresponding open sets.
Use them on the two block entries of a column and a row of scalar matrices on the two sides.
All off-diagonal terms vanish.
Thus the reverse bound holds for this union after taking the two suprema.

For completeness extend to all sets by the outer measure
\(m_B^*(E)=\inf_{O\supseteq E}m_B(O)\) over open sets.
Countable subadditivity follows by open approximation.
It agrees with \(m_B\) on opens, and each open set has its value approximated from below by compact sets.
Indeed \(\operatorname{supp}f\) has outer measure at least \(\rho(fB)\).
For a closed set \(C\), any set \(E\) and open \(O\supseteq E\), choose a compact \(J\subset O\setminus C\) of outer measure arbitrarily close to \(m_B(O\setminus C)\).
The closed sets \(C,J\) have disjoint open neighborhoods.
Intersect with \(O\) and use disjoint additivity there to get
\[
                 m_B(O)\ge m_B^*(E\cap C)+m_B^*(J).
\]
Taking the approximations proves the outer measure splitting criterion for \(C\).
The sets satisfying the criterion form a sigma algebra by successive splitting, using countable subadditivity for the reverse bound on disjoint unions.
The outer measure is countably additive there by the same argument.
This gives the Borel measure in (1), outer regular by construction and inner regular by complementation in a finite measure space.
Regularity also gives uniqueness.

The Sylvester inequalities hold for \(m_B(O)\) at each open set.
For products use \(f B C=(f B) C=B(f C)\), and for each block diagonal or block triangular comparison take a common cutoff approximating the two diagonal suprema.
The reverse block diagonal inequality follows by taking each term separately.
All these relations pass to Borel sets by outer approximation, using the same open superset for finitely many measures by intersection.
In particular \(0\le\mu_B\le\min(m,n)\mu\), and normalization on a positive set gives the asserted rank.

A common cutoff for two initial rank functions proves affinity on opens, hence on Borel sets.
For a net of ranks converging pointwise, (1) gives a lower limit bound on every open set and the total masses converge.
The same lower limit bound holds for the integral of each continuous nonnegative function by finite sums of indicators of open strict superlevel sets approximating it from below.
Subtract from a constant for the reverse bound.
This proves weak continuity.

### Conditional ranks

Choose refining finite Borel partitions of \(K\) of mesh tending to zero, obtained by finite covers by balls of decreasing radii followed by disjoint refinement.
Discard the union of the null cells, a single null set.
For each remaining \(x\) let \(C_j(x)\) be its cell at level \(j\).
Take one free ultrafilter on the positive integers and put
\[
            r_x(B)=\lim_\omega
                          \frac{\mu_B(C_j(x))}{\mu(C_j(x))}.
\]
Each value lies in \([0,\min(m,n)]\) and all the rank axioms survive the same ultralimit for every such \(x\).
If \(f a=0\) with \(f=1\) near \(x\), all tests on \(a\) supported inside that neighborhood have rank zero.
Thus the cell ratios are eventually zero and \(r_x(a)=0\).
A matrix of such entries has rank zero by subadditivity over entries.
The rank therefore descends to \(A_x\) by the sum inequality in both directions, giving \(\rho_x\).

For measurability fix \(B\).
Let \(b_j\) be the displayed cell ratio function at step \(j\), zero on null cells.
These are bounded and \(b_j\) averages to \(b_i\) on every cell at level \(i\le j\).
Consequently
\(\|b_j-b_i\|_2^2=\|b_j\|_2^2-\|b_i\|_2^2\), so they are Cauchy in \(L^2(\mu)\).
For \(\delta>0\), separate the first level \(h\) between \(i\) and \(j\) with \(|b_h-b_i|>\delta\).
Each first crossing event is a union of cells of level \(h\), up to a null set.
On each such cell the average of \(|b_j-b_i|^2\) is at least the squared difference at level \(h\).
It follows that
\[
      \delta^2 \mu\{\max_{i\le h\le j}|b_h-b_i|>\delta\}
                         \le\|b_j-b_i\|_2^2 .
\]
First send \(j\to\infty\), then \(i\to\infty\).
A tail oscillation larger than \(2\delta\) forces this crossing for every starting index, so the sequence converges almost everywhere.
Its ultralimit agrees with this limit there.
This proves completed measurability for the chosen \(B\).
Integrals on all the cells give the prescribed values of \(\mu_B\).
The cells generate the Borel sets since every open set is a countable union of cells contained in it.
The finite measures therefore agree on all Borel sets, proving (2) and uniqueness of the density for each \(B\).

Conversely, from a measurable family as stated take the integrals on every matrix.
The axioms hold by integration.
For a cutoff supported in \(O\), the rank of \(f B\) at \(x\) is at most that of \(B\) and zero off \(O\).
If \(f\) equals one near a compact subset of \(O\), it has germ one there.
Approximating \(O\) from inside gives the reverse bound for (1) with these integrals.
Here the integrands are bounded, and one may use the increasing closed sets at distance at least \(1/j\) from the complement of \(O\).
For \(O=K\) take the constant function.
This proves the converse for both measures.

If \(\mu\) is not concentrated at a point, disjoint open sets of positive measure around two support points give a Borel set with mass strictly between zero and one.
The ranks conditioned on that set and its complement are distinct by the converse, since their base probabilities are distinct.
They decompose the rank nontrivially.
For a point mass at \(x\), (2) gives the single rank at \(A_x\).
Every convex decomposition must keep that same point mass by affinity, hence is the pullback of a decomposition there, and every such decomposition pulls back.
This proves the extreme point assertion.

### Scalar tests and local elimination

For \(A=D\), a nonzero minor at \(x\) is invertible as a germ by hypothesis.
Using row and column permutations and then elimination on the largest such minor gives
\[
              \rho_x(B_x)=r+\rho_x(S_x),\qquad
                   r=\operatorname{rank}_{\mathbb C} B(x),
\]
with a residual matrix whose entries are signed minors of size \(r+1\) divided by that minor.
The identity follows by block triangular changes using the inverse of the pivot, and the entries follow by taking one extra row and column in the determinant formula.
For \(r=0\) the residual is \(B\) itself, and an empty residual has rank zero.
This proves (3).
Under the scalar equality, for each scalar function \(a\) the nonnegative excess of the point rank over \(1_{\{a\ne0\}}\) integrates to zero.
Use this fact on the finitely many minors of \(B\) at once.
Almost everywhere every residual entry has rank zero and so does their matrix.
This proves the matrix equality, which in turn includes the scalar one.

An integral of pointwise matrix ranks is lower semicontinuous in uniform norm, by openness of the conditions on nonzero minors and Fatou's lemma.
Conversely for any \(f\) take cutoffs \(h_j\) supported in \(\{f\ne0\}\) equal to one near \(\{|f|\ge1/j\}\).
Then \(h_j f\to f\) uniformly and \(\rho(h_j f)\le\mu(\{f\ne0\})\).
Scalar lower semicontinuity and (3) give the equality.
Pointwise rank integrals are normalized Sylvester ranks.
If another rank satisfying the scalar continuity condition is bounded above by \(\rho\), its probability has no larger value on any open set by (1).
The equal total masses and regularity force the probabilities to coincide, proving maximality.
For smooth functions on an interval, the required cutoffs exist by smooth bumps and finite covers, and multiplying a local reciprocal by a cutoff yields the inverse germ.
Continuous functions permit the same construction by ordinary distance cutoffs.

### A point with a nontrivial germ

Even on \(K=[0,1]\), for \(D=C(K)\) or \(D=C^\infty(K)\), take a free ultralimit of evaluation ranks at \(1/j\).
This gives a normalized rank by passage of the axioms to the limit.
It is integer valued and extreme.
For the present example one can see extremality directly.
Every scalar function, in particular any minor, whose evaluation vanishes on an ultrafilter set has rank zero, and every other scalar function has rank one.
Thus in any convex decomposition the scalar ranks agree, including on all minors.
To justify that this determines the matrix ranks here, a nonzero minor in the ultralimit of size \(r\) has determinant of rank one in each component.
The adjugate identity bounds the component matrix rank below by \(r\).
Since the original matrix rank is the size of its largest such minor, equality is forced in both components.
The case of rank zero follows from positivity.
The base probability is the point mass at zero by (1), while the identity coordinate has rank one despite its value zero there.
This example uses the distinction between evaluation at a point and a rank on germs.
See also [Hung and Li, Example 5.4](../literature/pdf/HL23--arxiv-v4.pdf#page=17) for a different rank on the interval with a nonzero rank falling to zero upon squaring.

## Current assessment

[Selected decision](#decision-reviewed-central-disintegration)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:29 |
| status | open |
| reason | Identify the geometry of arbitrary ranks over a central function algebra without a tracial realization or a countability condition on the algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All compact metric bases and the stated central cutoff algebras, matrix measures, completed coordinatewise disintegration and converse, extremality, commutative elimination and the scalar continuity criterion. |
| argument | [Argument](#argument) | Support cutoffs, metric outer measure argument, one common ultrafilter, cell estimates for individual measurability, local pivot reduction, and the extreme interval example. |
| dependency | [JZ19 U001](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Convention for normalized Sylvester ranks and matrix operations. |
| support | [HL23, Proposition 5.12](../literature/pdf/HL23--arxiv-v4.pdf#page=20) | Established lower semicontinuous envelope in the unital C-star setting. The argument here is direct for the stated central function algebras. |
| support | [HL23, Example 5.4](../literature/pdf/HL23--arxiv-v4.pdf#page=17) | Different interval example with a strict drop under squaring. |
| support | [C857](Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) | Comparison with scalar tests for ranks of holomorphic matrices. |

### Decision reviewed-central-disintegration

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:35 |
| status | proved |
| reason | Central cutoffs give local rank inequalities on all Borel sets. Refining cells and one ultrafilter preserve all rank axioms, while the convergence argument identifies the integral separately for each matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All compact metric bases and the stated central cutoff algebras, matrix measures, completed coordinatewise disintegration and converse, extremality, commutative elimination and the scalar continuity criterion. |
| argument | [Argument](#argument) | Support cutoffs, metric outer measure argument, one common ultrafilter, cell estimates for individual measurability, local pivot reduction, and the extreme interval example. |
| dependency | [JZ19 U001](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Convention for normalized Sylvester ranks and matrix operations. |
| support | [HL23, Proposition 5.12](../literature/pdf/HL23--arxiv-v4.pdf#page=20) | Established lower semicontinuous envelope in the unital C-star setting. The argument here is direct for the stated central function algebras. |
| support | [HL23, Example 5.4](../literature/pdf/HL23--arxiv-v4.pdf#page=17) | Different interval example with a strict drop under squaring. |
| support | [C857](Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) | Comparison with scalar tests for ranks of holomorphic matrices. |
| review | [R882](../audits/reviews/Yin_R_A0882_v1.md#finding) | Independent check of the conditional ranks, simultaneous and coordinatewise quantifiers, converse, extreme points and local elimination. |
