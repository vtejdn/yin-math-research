---
author: Yin
---

# Finite tests for uniform logarithmic bounds

The [individual reduction in C513](Yin_C_A0513_v1.md#statement) tests injective matrices on finitely generated subgroups with finite abelianization.
The [effective uniform estimate in C514](Yin_C_A0514_v1.md#statement) deals with locally indicable groups, where the only such subgroup is trivial.
Here we allow arbitrary bounds on those subgroups and give a finite form of the reduction for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The bounds need only hold on the returned tests.
In particular, for the finite implication we cannot assume determinant class in advance even on the kernel of a cyclic quotient.

## Statement

Use left convolution and the sum of the group traces on matrix diagonals.
For a bounded matrix \(X\), write
\[
             \mathcal P_G(X)=\int_{(0,\infty)}\log u\,d\mu_{|X|}(u).
\]
Call the ranks integral if every rational group-ring matrix has integer rank in the regular representation.
Equivalently the division closure \(D_G=D_{\mathbb Q}(G)\) in the affiliated algebra is a division ring.
Indeed the scalar fraction calculation in [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) gives integral rank on the division closure, where nonzero scalars must then be units by [faithfulness and regularity](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures).
The converse follows by elimination.
Both properties pass to subgroups.

Fix a marking length \(d\).
A test consists of a finite tuple \(h\) of words on these letters and a square integral word matrix \(W\) of positive size on the tuple letters.
Let \(f(h,W)\) be any function with nonnegative integer values.
A marked group \(G=\langle s\rangle\) passes this test if
\[
   \left.
    \begin{array}{l}
      P=\langle h(s)\rangle\text{ has finite abelianization},\\
      W(h(s))\text{ is injective}
    \end{array}
   \right\}
   \quad\Longrightarrow\quad
             \mathcal P_P(W(h(s)))\ge -f(h,W).                                 \tag{1}
\]
A test here is a mathematical implication, with no decidability assumption on its hypotheses.

1. For any fixed rectangular rational word matrix \(X\) there are a finite list of tests and a nonnegative integer \(C\) such that every marking with integral ranks passing the listed tests satisfies
   \[
                             \mathcal P_G(X(s))\ge-C .                           \tag{2}
   \]
   The conclusion allows singular matrices.
   The list and \(C\) are computable from \(d,X\) with oracle access to \(f\).
   In particular the algorithm makes only finitely many queries and needs no group as input.

2. Consider the class of markings on which every finitely generated subgroup with finite abelianization has integral ranks and all tests (1) pass.
   On this class \(G\) itself has integral ranks.
   The class is compact in the marked topology.
   Zero tests of rational expressions using inverse-or-zero, and ranks of rational word matrices, are determined by finite word tests on this class.
   The corresponding decision tables are computable with the same oracle.

3. Suppose along a sequence of markings with integral ranks that \(\mathcal P_{G_i}(X(s_i))\to-\infty\).
   There are **one fixed tuple** \(h\), **one fixed integral square matrix** \(W\) and a subsequence on which
   \[
      P_i=\langle h(s_i)\rangle\text{ has finite abelianization},\qquad
      W(h(s_i))\text{ is injective},\qquad
      \mathcal P_{P_i}(W(h(s_i)))\longrightarrow-\infty .                      \tag{3}
   \]
   This also covers individual divergence by using a constant sequence.
   It requires no jump in rank and asserts no condition on the abelianization of a limit of the \(P_i\).

4. Suppose on every finitely generated subgroup \(P\) of \(G\) with finite abelianization the ranks are integral and every injective \(n\)-square integral matrix of total absolute coefficient sum at most \(b\) has logarithm at least \(-g(n,b)\), with \(g\) nonnegative integer-valued.
   There is a finite lower bound \(-F_g(n,b)\) for **all** such matrices over \(G\), now allowing singular matrices, uniformly over all groups satisfying these assumptions.
   One can compute \(F_g\) relative to \(g\).
   This covers a normal subgroup with integral ranks and these injective estimates whose quotient is locally indicable, since all the indicated \(P\)'s lie in the normal subgroup.
   The conclusion on logarithms also passes to overgroups of bounded finite index with a computable change of the bound.

No rate for the search or preservation of a particular growth rate of \(g\) is asserted.

## Argument

### The space of tables

Use the compact space of markings augmented by equality tables on all rational expressions as in [C514](Yin_C_A0514_v1.md#a-compact-space-of-zero-tests), starting with **all** marked groups.
Impose the normal subgroup axioms, the congruence and division ring axioms on the table, agreement on group word tests and domination of the regular rank by the table rank on all rational word matrices.
Write \(r\) for regular rank and \(q\) for table rank.
These are closed conditions given by computably enumerable forbidden finite patterns.
Indeed a table rank is read by finite elimination and the regular rank of a matrix \(A\) with \(n\) columns is
\[
           \sup_{j\ge1}\big[n-\operatorname{tr}(I-A^*A/c)^j\big]
\]
for rational \(c>\max(1,\|A\|^2)\) chosen from the formal coefficients.
Every moment uses just finitely many word tests.

Impose also (1) with **full table rank** in place of injectivity, and with the ordinary logarithm \(\ell_P\) counting zero in place of \(\mathcal P_P\).
This is still a closed condition.
Indeed finite abelianization is witnessed by finitely many tuple relators whose exponent vectors span the rational space on the tuple letters.
Full table rank is clopen.
For a square \(W\) of size \(n\) the ordinary logarithm is the decreasing limit
\[
      \ell_P(W)=\inf_{N\ge1}
          \left(\frac{n}{2}\log c-
               \frac12\sum_{j=1}^N\frac{\operatorname{tr}(I-W^*W/c)^j}{j}\right).
                                                                                \tag{4}
\]
Here \(c\) is chosen as above for \(W\).
This follows by monotone convergence for the scalar power series, including the value \(-\infty\) at zero.
All strict violations of the bound in (4) are enumerable with oracle \(f\), since \(\log c\) is computable, for example by the series at \(1-1/c\) with geometric tail bound.
Keep the label \((h,W)\) on each forbidden pattern used for this additional requirement.

On each finitely generated \(P\) of finite abelianization the ranks \(q,r\) coincide.
In fact a matrix of positive table rank \(b\) over \(\mathbb Q P\) has a full \(b\)-square minor over the table division ring.
Express the minor using tuple letters and clear denominators.
Condition (4) forces the resulting matrix to be injective, so \(r\ge b\).
The other inequality was imposed.
In particular the ranks on \(P\) are integral.

Apply [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) to \(r\le q\).
The cyclic extension property of \(r\) is [JZLA20, Proposition 3.11](../audits/literature/JZLA20/Yin_U001.md#hughes-free), using the cyclic quotient afforded by any finitely generated infinite abelianization as in [C513](Yin_C_A0513_v1.md#the-rank-reduction).
It follows that \(q=r\) everywhere and the marked group satisfies part 2's hypotheses.
Conversely under those hypotheses C814 with both ranks \(r\) gives integrality on \(G\), so the actual division ring supplies such a table.
It is unique by the [Schur calculation in C514](Yin_C_A0514_v1.md#a-compact-space-of-zero-tests), since group-ring matrix ranks determine which inverse inputs vanish, hence also equality tests on arbitrary expressions.

Write \(K_f\) for this compact space of pairs.
Its projection to markings is compact and its clopen table tests have complementary compact images.
The same finite window search as in C514 proves part 2.
Explicitly, for a binary table test subdivide the marking coordinates until on each cylinder at least one of the two values is impossible.
Emptiness is witnessed by finitely many forbidden patterns covering the corresponding cylinder in the product of the finite alphabets.
Enumerate these witnesses on all windows in parallel.
Uniqueness and compactness ensure termination.
Elimination reduces matrix ranks to finitely many such tests.

### A cyclic inequality with hypotheses only on leading terms

For this step take **any** group with integral ranks, without the tests (1).
Let \(H\) be a finitely generated subgroup, \(\chi:H\to\mathbb Z\) an epimorphism, \(J\) its kernel and \(t\) a lift of one.
Use the [cyclic fraction field of C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) inside \(D_J((t;\operatorname{Ad}_t))\).
For \(0\ne a\in D_H\) write \(v(a)\) for the lowest exponent and \(\operatorname{in}a\) for the whole lowest homogeneous term in \(D_H\).
For rational \(s>0\), the substitution \(t\mapsto st\) induces an automorphism \(\theta_s\) of \(D_H\) fixing \(D_J\), with inverse \(\theta_{1/s}\).

Let \(\beta\) be an expression with nonzero value \(b\), using only actual inverses of nonzero inputs.
Let \(\mathcal I\) list the output and all inverse inputs, counting the occurrences in the expression tree separately.
Write \(\mathscr L_H\) for the [ring of affiliated operators with integrable positive logarithm](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Assume just that for each \(a\in\mathcal I\) the leading coefficient \(d_a=(\operatorname{in}a)t^{-v(a)}\) and its inverse belong to \(\mathscr L_J\).
Then \(b,b^{-1}\in\mathscr L_H\), and for a computable integer \(M_\beta\) depending only on the syntax,
\[
                  \ell_H(b)\ \ge\
                     \sum_{a\in\mathcal I}\ell_H(\operatorname{in}a)-M_\beta .
                                                                                \tag{5}
\]

To verify this use \(R=D_J\cap\mathscr L_J\) and the ring \(S\) of [C513, (3)–(4)](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant).
It is generated from the skew polynomials over \(R\) by addition, multiplication and inversions with constant in \(R^\times\).
By the cancellation identity there, each nonzero \(a\in S t^{\mathbb Z}\) satisfies \(at^{-v(a)}\in S\).
If \(d_a\in R^\times\), the inverse of \(a\) belongs to \(S t^{\mathbb Z}\) as well.
Reading \(\beta\) from the leaves gives membership of every \(a\in\mathcal I\) and its inverse in this ring, which lies in \(\mathscr L_H\).
The same holds after rational scaling, since the operations defining \(S\) are preserved.

For each such \(a\) we have, along the positive rationals,
\[
       \ell_H(\theta_s a)
           = v(a)\log s+\ell_H(\operatorname{in}a)+o(1)
                                             \qquad(s\downarrow0).              \tag{6}
\]
In fact use the Schur realization of \(at^{-v(a)}\in S\) in C513 with polynomial blocks over \(R\).
The pivot and the full matrix both have constant matrices invertible over \(R\), since the constant Schur complement is \(d_a\).
For either polynomial \(B\), [C513, (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives \(\ell_H(\theta_s B)\ge\ell_J(B(0))\).
The fixed bounded left multiplier from that proof makes all coefficients bounded and has finite logarithm.
After multiplication the polynomial tends in norm to its constant, and the ordinary logarithm is upper semicontinuous as the infimum of the continuous regularized logarithms.
Cancel the multiplier by [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) to get convergence.
Subtract the two convergent logarithms by Schur elimination and restore the final power of \(t\).
This proves (6).

Now use the **group-ring** realization \(b=D-C L^{-1}E\) with full matrix \(U=\left(\begin{smallmatrix} L&E\\ C&D\end{smallmatrix}\right)\) as in [C514, (5)](Yin_C_A0514_v1.md#leading-terms-and-the-ordinary-logarithm).
By the same pivot recursion, starting with identity pivots, at every positive rational \(s\)
\[
                   \ell_H(\theta_s U)=\sum_{a\in\mathcal I}\ell_H(\theta_s a).
                                                                                \tag{7}
\]
Indeed sums and products join the pivots by block triangular matrices, and each inverse takes the preceding full matrix as its pivot.
The inverse inputs and their inverses belong to the logarithmic ring at these scales, so the eliminations have logarithm-zero shears and invertible pivots in that ring.

The regularized logarithm for \(U\) with \(t\) replaced by \(zt\) is radial and subharmonic on annuli as in [C514](Yin_C_A0514_v1.md#leading-terms-and-the-ordinary-logarithm), by the height character action and [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
Consequently it is convex in \(\log|z|\).
Use the chord inequality at the radii \(r,s,1\) with \(0<r<s<1\) and \(r,s\) rational, then decrease the regularization to zero.
All three limits are finite by (7).
Subtract the affine function of \(u=\log |z|\) given by
\[
               \sum_{a\in\mathcal I}\big(v(a)u+\ell_H(\operatorname{in}a)\big).
\]
By (6)–(7) the difference tends to zero at the left end along rational radii.
For fixed \(s\), letting \(r\downarrow0\) in the chord inequality bounds the difference at \(s\) above by the difference at \(1\).
Letting \(s\downarrow0\) proves \(\ell_H(U)\ge\sum_a\ell_H(\operatorname{in}a)\).
Subtract \(\ell_H(L)\), bounded above by
\(M_\beta=\lceil l\max(1,\sum|\text{formal coefficients of }L|)\rceil\) for pivot size \(l\), to obtain (5).
This argument requires no division assumption over \(\mathbb C\) and no global integrability assumption over \(\mathbb Q\).

### The two ways to bound an expression

We construct finite certificates on \(K_f\) as in [C514](Yin_C_A0514_v1.md#local-bounds-by-induction-on-the-least-tree).
A goal for an expression \(a\) on a clopen set of pairs requires nonvanishing, membership of \(a,a^{-1}\) in the logarithmic ring and a bound \(\ell_G(a)\ge-C_a\).
All clopen sets used in certificates are specified by finite Boolean conditions.
Allow finite covers of a goal, taking the largest loss.
An empty cover is allowed on an empty set.
Equality with a nonzero scalar times a word settles a leaf, since its logarithm is the logarithm of the scalar modulus.

At another node require on its whole domain \(a=\beta v\) with \(v=\lambda g\) a nonzero rational scalar times a group word, and \(\beta\) an expression on a tuple \(h\) of words generating \(H\).
Require the output \(b\) of \(\beta\) and all its inverse inputs to be nonzero.
Use the group-ring pivot \(L\), full matrix \(U\) and bound \(M_\beta\) from (7).
Provide **both** of the following estimates.

* Choose an integer \(m\ge1\) clearing the denominators of \(U\) and retain the test \((h,mU)\) at this node.
  If \(H\) has finite abelianization, the full matrix is injective by elimination over \(D_H\), so (1) gives
  \[
     \ell_G(a)\ge\log|\lambda|-f(h,mU)-(l+1)\log m-M_\beta .                    \tag{8}
  \]
  Indeed \(mU\) then has inverse over the logarithmic ring.
  The bottom right block of \(U^{-1}\) is \(b^{-1}\), but to justify subtracting the pivot logarithm we also retain the test \((h,mL)\) for \(l>0\).
  It gives the inverse of \(L\) in the logarithmic ring, since \(L\) too is injective.
  Thus \(b\) belongs to that ring, the Schur elimination is valid there, and the upper estimate on \(\ell_H(L)\) suffices for (8).
* Cover all nonzero ordered abelian quotients of \(H\) over the domain by finitely many clopen pieces in the [space of signs of C514](Yin_C_A0514_v1.md#orders-of-the-degrees).
  The signs order the exponent lattice modulo the zero-sign subgroup, kill every tuple relation and give at least one letter nonzero sign.
  On each piece, for every \(c\in\mathcal I\), provide equations
  \[
               Q_c c=P_c,\quad Q_c=\sum_i q_{ci}h_{ci},\quad
               P_c=\sum_j p_{cj}g_{cj} .                                        \tag{9}
  \]
  Both sums are nonempty, in strictly increasing order of degree, with \(h_{ci},g_{cj}\) tuple words.
  The nonzero coefficient expressions use words of sign zero.
  Require a child goal on a clopen set containing the projection of the piece for each expression
  \[
                           z_c=(q_{c1}h_{c1})^{-1}p_{c1}g_{c1}.
  \]
  For every actual **cyclic** quotient on this piece these are the leading homogeneous terms.
  The child conclusions put the leading coefficients and their inverses in the logarithmic ring of the kernel, since multiplying by a group unit preserves logarithmic integrability and subgroup inclusion preserves spectral laws.
  By (5) we have the required memberships and
  \[
                          \ell_G(a)\ge\log|\lambda|-M_\beta-\sum_c C_{z_c}.       \tag{10}
  \]

Take a worst bound from (8) and all the pieces of (10), with nonnegative integer losses, using \(1/|\lambda|\) and \(m\) as upper bounds for \(-\log|\lambda|\) and \(\log m\).
This accounts for finite abelianization at every node even if some groups in its domain have cyclic quotients.
For an infinite abelianization there exists a cyclic quotient, so one of (10) applies.
A sign fiber can be empty.
No test that a whole clopen set consists of groups of finite abelianization is needed.

### Existence and extraction of finite certificates

We justify existence locally at every point of \(K_f\) where the expression is nonzero.
Use induction on the least tree of its actual value.
Take a primitive minimizing \(\beta\) after stripping \(v\), and choose \(h\) generating the image of its source, precisely as in [C514](Yin_C_A0514_v1.md#local-bounds-by-induction-on-the-least-tree).
This uses the [source and tree rules](../audits/literature/JZLA20/Yin_U001.md#rational-complexity), including removal of zero subtrees.
Equality and nonvanishing persist on a clopen neighborhood.
One can use a scalar times a word when the source projects trivially.

For any sign order over this point, choose (9) as in [C514, (6)](Yin_C_A0514_v1.md#orders-of-the-degrees).
Indeed the ordered image is finitely generated free abelian.
Cosets are independent over the kernel division ring by bounded common clearing, and two nonzero finite sums admit common left multiples by the box dimension count there.
These arguments use only that \(D_G\) is a division ring.
One cyclic quotient killing the zero-sign subgroup realizes the finitely many strict comparisons in (9), by the convex separation argument there.
Thus \(z_c\) is a cyclic leading term at the fixed marking.
By the [strict bound of C513](Yin_C_A0513_v1.md#the-rank-reduction) for the primitive output, and [weak bound for the terms of the strictly smaller inverse inputs](Yin_C_A0513_v1.md#induction-for-logarithms), every \(z_c\) has strictly smaller least tree in \(G\) than \(a\).
No complexity bound on the displayed syntax of \(z_c\) is required.

The child goals now hold locally by induction.
Impose their neighborhoods and all checks on (9), using only finitely many signs and table entries.
Cover the compact fiber of orders by finitely many such pieces.
The projection of the uncovered closed set is compact, so after shrinking the neighborhood of the marking and its table these pieces cover all orders over it.
This works also for an empty fiber.
Adjoin the tests for (8).
This proves the induction.
Finite subcovers give certificates on arbitrary compact clopen domains of nonvanishing.

For a matrix use the finitely many clopen branches of elimination, as in [C514](Yin_C_A0514_v1.md#the-computation-and-the-matrix-bound).
On a branch of positive rank, take the square minor on the pivot rows and columns.
We need the elementary shears in the factorization of this minor to belong to the logarithmic ring.
For this purpose use the certificates on the successive scalar pivots **including membership of each pivot inverse**.
The elimination starts with bounded entries, so all remaining entries and the shear coefficients lie in the logarithmic ring inductively.
The minor logarithm is the sum of the pivot logarithms.
The [full rank minor comparison](Yin_C_A0513_v1.md#singular-matrices-and-the-group-consequences) bounds the full omitted-zero logarithm from below by this sum.
Rank zero gives logarithm zero.

Enumerate finite certificates and dovetail their checks as in C514.
All the conditions on the domains, equalities, nonvanishing, signs and coverings are verified by emptiness of closed failure sets in the space of tables or its enlargement by signs.
For example, a child must exclude any pair of a table and an order in the given piece lying above the complement of the child domain.
Each successful check has a finite witness by covering with forbidden cylinders.
The cost comparisons use the specified integer upper bounds.
The preceding existence argument ensures termination for the matrix branches with the bound allowed to vary.

Finally retain every label \((h,W)\) from (4) used in these **finite** emptiness witnesses, together with all tests at (8), including the pivot tests.
Take any actual marking of integral ranks passing just this finite list.
Its actual division table satisfies all the unconditional requirements and avoids each retained forbidden pattern, since full table rank there means actual injectivity.
Each finite covering verification is therefore valid at this table and all its admissible orders.
Soundness now follows by induction on the **finite certificate**, using (8) or (10) at each step and then the minor comparison.
This proves (2), without assuming that the new marking belongs to \(K_f\).

### The sequence and complexity consequences

If (3) failed, for each fixed \((h,W)\) there would be an integer \(f(h,W)\ge0\) such that the corresponding test passes eventually.
Otherwise one could choose strictly increasing indices with applicable tests and logarithms below \(-1,-2,\ldots\).
Choose such bounds on all tests, with no effectiveness requirement.
The finite list for (2) passes on a common tail, a contradiction.

For part 4 take \(f(h,W)=g(n,b)\) using the formal size and coefficient sum of \(W\).
The evaluated sum can only decrease.
Use part 1 on the finitely many \(n\)-square templates with at most \(b\) signed terms on fresh letters, one per occurrence.
Coincident letters are allowed in evaluations.
Include the zero matrix, and take the maximum loss.
All the hypotheses on subgroups hold in the support subgroup, and logarithms are unchanged there.
This gives \(F_g(n,b)\).
For index bounded by \(l\), [coset transfer](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) gives the new bound in absolute loss as
\[
                 \max_{1\le j\le l}\left\lceil F_g(jn,jb)/j\right\rceil .
\]
The normal subgroup assertion follows since a nontrivial finitely generated image in the indicated quotient would surject onto the integers.

## Current assessment

[Selected decision](#decision-reviewed-finite-logarithmic-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:08 |
| status | open |
| reason | The leading-term inequality with local integrability, the finite extraction and the consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four parts including the oracle algorithm, arbitrary integral-rank markings passing the returned list, and (3). |
| argument | [Argument](#argument) | Closed tables, leading terms, estimates (5)–(10), both types of tests, finite certificates and consequences. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Rank comparison for table and actual ranks, and the scalar fraction argument. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup and cyclic coordinates, strict and weak tree inequalities, the ring of proper expressions, Schur realizations and the minor comparison. |
| dependency | [C514](Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Table construction, pivot recursion, orders, finite comparison, least tree induction and finite search modified here at the base and in the logarithmic hypotheses. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Regular rank for cyclic extensions, [rank and closures](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), and the [source and tree rules](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) used in C513 and C514. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for affiliated operators. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity for the chord argument. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Coset matrix and trace normalization. |

### Decision reviewed-finite-logarithmic-tests

| Field | Value |
| --- | --- |
| date | 2026-12-16T18:13 |
| status | proved |
| reason | The cyclic estimate needs only integrability of specified leading terms and their inverses. Retaining the pivot tests and the finitely many labels used to verify covers gives the implication outside the compact space as well. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four parts including the oracle algorithm, arbitrary integral-rank markings passing the returned list, and (3). |
| argument | [Argument](#argument) | Closed tables, leading terms, estimates (5)–(10), both types of tests, finite certificates and consequences. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Rank comparison for table and actual ranks, and the scalar fraction argument. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup and cyclic coordinates, strict and weak tree inequalities, the ring of proper expressions, Schur realizations and the minor comparison. |
| dependency | [C514](Yin_C_A0514_v1.md#decision-reviewed-uniform-indicable) | Table construction, pivot recursion, orders, finite comparison, least tree induction and finite search modified here at the base and in the logarithmic hypotheses. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Regular rank for cyclic extensions, [rank and closures](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), and the [source and tree rules](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) used in C513 and C514. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for affiliated operators. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Subharmonicity for the chord argument. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Coset matrix and trace normalization. |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Proposition 1.21 and Theorem 1.22 for the finite intersection property and product compactness, as used in R769. |
| review | [R769](../audits/reviews/Yin_R_A0769_v1.md#finding) | All four assertions, local integrability at rational scales, soundness on arbitrary passing integral-rank markings, the finite oracle computation and the stated source boundaries. |
