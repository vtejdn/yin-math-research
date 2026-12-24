---
author: Yin
---

# Computing determinant ranges on iterated free and central products

An expression with relative inverses can be discontinuous at a loss of rank.
A weight depending on the coefficients gives a uniform modulus even across these changes.
On each fixed weight cutoff one can approximate the entire range of the omitted-zero logarithm by a finite list using cyclic groups at all abelian nodes.

I derived the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
They extend the [central calculation of C1747](Yin_C_A1747_v1.md#statement) using the [two sparse matrices of C1753](Yin_C_A1753_v1.md#exact-difference).

## Statement

Fix a tree and an expression \(X\) as in [C1754](Yin_C_A1754_v1.md#statement).
Use \(g\) for the collection of independent abelian markings, \(a\) for the complex scalar slots, and \(P(a,g)=\mathcal P(X(a,g))\) for the omitted-zero logarithm with summed trace on the defined domain.
Write \(g\sim_L g'\) for agreement on all the relation questions of C1754 (1) through an integer \(L\) at each node.

There are a weight \(h\) of the form in C1754 (2), a positive rational \(\delta\) and positive integers \(C,L_0\), all computable from the fixed data, such that for \(g\sim_L g'\), \(L\ge L_0\), and both evaluations defined,
\[
      |P(a,g)-P(a',g')|\le
           C\min(h(a),h(a'))^{-1}\big(L^{-\delta}+\|a-a'\|^\delta\big).
                                                                          \tag{1}
\]
This requires no equality of ranks at different coefficients.
At identical coefficients the rank and domain answers coincide and for Gaussian integers the weight factor is \(1+\|a\|^2\).

Allow any finite additional Boolean restrictions on the markings and coefficients using short relation answers and the domain, equality and rank tests of C1754 on a fixed list of expressions.
Include the tests for these restrictions when computing the weight and \(L_0\).
The following assertions hold with or without the restrictions.

* For fixed \(a\), the range on all admissible \(g\) is countable and compact.
* On \(h(a)\ge\eta>0\), allowing both \(a\) and \(g\) to vary, the range is compact.
* In both cases one may restrict every abelian node to cyclic groups, including the trivial group, to get a dense subset of the range.
  For fixed algebraic coefficients or for a positive rational cutoff in the variable case, with algebraic constants in any additional tests, one can decide emptiness.
  If nonempty one can approximate both extrema to arbitrary absolute accuracy and compute a finite list of admissible samples with algebraic coefficients and cyclic nodes whose values approximate the entire range to that accuracy.

## Argument

### Reducing all logarithms to bounded matrices

As in C1754 replace ordinary inverses by relative inverses and decide the original domain separately.
The modified expression is defined everywhere.
Use [C1753 (1)](Yin_C_A1753_v1.md#exact-difference) to express twice its logarithm as the difference for two bounded matrices \(B_y,B_x\).
Their entries are single signed letters, slots or their adjoints, signed units or zeros.
They have finite logarithms by [C1754 (2)](Yin_C_A1754_v1.md#statement).
For either matrix \(B\), enlarge the bound \(L_0\) to preserve its rank under changes of markings at fixed coefficients.
Enlarge the list defining \(h\) by the weight polynomials for these matrices and by integral real polynomials whose signs determine all required domain and test answers on each of the finitely many parts.
For the latter use [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) to remove algebraic constants specified by equations and isolating intervals, then clear denominators.
All fixed scalar data to be evaluated arbitrarily can be included as slots.

With computable constants common to both matrices take
\[
  \|B(a,g)\|\le M_a=D(1+\|a\|),\qquad
  \|B(a,g)-B(a',g)\|\le D\|a-a'\|,\qquad
  b_{B(a,g)}(t)\le A h(a)^{-1}t^\beta
\]
where \(D\ge1\), \(b_B(t)=\mu_{|B|}((0,t])\), \(0<\beta\le1\) rational.
The last bound holds for every \(t>0\) by enlarging \(A\) to dominate the input width \(n\).
The absolute logarithmic integral off zero is at most \(A'(1+|\log h(a)|)\).

### Changing the marking

When \(g\sim_L g'\), all word equations of length at most \(L\) in the final marking have identical answers.
In a central step one removes the new letters and checks their total exponents, each at most \(L\) in absolute value.
In a free step combine consecutive words in one factor and delete trivial blocks until reduced.
Every test is on at most the initial number of letters and the same deletions work on both sides by induction.
Thus \(B(a,g)^*B(a,g)\) and its counterpart have identical trace moments through \(N=\lfloor L/2\rfloor\), since each entry of \(B\) has word length at most one.
Assume \(L_0\ge2\).

Use \(\alpha=\beta/2\).
After scaling \(B\) by \(M_a^{-1}\), its positive singular count is bounded by
\[
           \min(n,A h(a)^{-1}M_a^\beta t^\beta)
                         \le C_1 h(a)^{-1}t^\alpha .
\]
Indeed the geometric mean bounds the minimum and \(M_a\le 2D h(a)^{-1/2}\).
Apply the equal-kernel estimate of [C1755 (2)](Yin_C_A1755_v1.md#statement) in both directions with \(k=1\).
Scaling back adds the same rank times \(\log M_a\) on both sides.
This gives a bound \(C_2 h(a)^{-1} L^{-\alpha}\) on the difference of the logarithms.

### Changing the scalar slots

Keep one marking and put \(w=\min(h(a),h(a'))\), \(d=D\|a-a'\|\).
For \(d\ge1\) the absolute integral bounds suffice for (1), and for \(d=0\) the change is zero.
Suppose \(0<d<1\).
Write \(B,B'\) for the two bounded matrices, and \(r_t\) for the trace count strictly above \(t\).
The norm bound gives \(r_{t+d}(B)\le r_t(B')\) for all \(t\ge0\), and conversely with the matrices interchanged, by [C1750](Yin_C_A1750_v1.md#a-lower-semicontinuous-bound-from-the-tails).

If ranks differ, they differ by at least one.
Applying the comparison at zero to the higher rank gives \(1\le A w^{-1}d^\beta\).
Therefore the absolute integral bounds give a difference at most
\[
              2A'(1+|\log w|)\le C_3 w^{-1/2}
                                         \le C_4 w^{-1}d^\alpha .
\]
If ranks agree, couple the positive singular distributions by their decreasing quantiles on the interval of their common mass \(r\).
Explicitly the functions \(s_B(u)=\inf\{t\ge0:r_t(B)\le u\}\), \(0<u<r\), have these distributions by right continuity and differ by at most \(d\) by the same comparison.
They are strictly positive there.
For either distribution the integral of
\(\log s_B-\log\max(d,s_B)\) in absolute value is at most \(A w^{-1}d^\beta/\beta\) by integration of \(b_B\) through \(d\).
The clipped logarithms differ pointwise by at most \(d^\alpha(s_B^{-\alpha}+s_{B'}^{-\alpha})\).
Indeed the clipped arguments still differ by at most \(d\), so use \(\log(1+u)\le u\le u^\alpha\) for \(0\le u\le1\) at the smaller clipped argument.
For either distribution the integral of the negative power is at most
\(n+\alpha A w^{-1}/(\beta-\alpha)\) by integration through one.
This proves the coefficient bound.

Use the two comparisons successively on the modified expression, which permits the intermediate evaluation even if a side constraint fails there.
Taking the difference of the two graph logarithms gives (1) with \(\delta=\alpha\).

### Compactness and approximation

The full relation set at a node is a subgroup of \(\mathbb Z^p\) closed under taking roots, and every such subgroup arises by taking the quotient.
Closure under subtraction and under roots persists under pointwise limits of the answers.
Hence the space of markings up to these answers is compact by diagonal subsequence extraction.
It is countable since every such subgroup is the intersection of its rational span with \(\mathbb Z^p\), and the span has a finite rational basis.
The same assertions hold for the finite product over nodes.
All finite patterns that occur can be realized by cyclic nodes by [C1754](Yin_C_A1754_v1.md#polynomial-lists-and-markings).

For the coefficient cutoff, \(h\ge\eta\) bounds the norm and for each test in the weight forces value zero or absolute value at least \(\eta\).
This gives a compact set on which all the required signs are locally constant.
Therefore the domain and restrictions cut out a closed subset in the product with the markings.
At fixed coefficients these conditions are already closed in the marking space.
Continuity by (1), with arbitrarily large \(L\) on identical markings, proves the asserted compactness, countability for fixed coefficients and density by cyclic markings.

For the effective versions take a common positive lower bound on \(h\) from the cutoff or by algebraic evaluation.
Choose \(L\ge L_0\) large and a rational box mesh small enough that (1) bounds variation by less than half the desired accuracy within each box and relation pattern.
There are only finitely many boxes needed on the bounded coefficient set and the realizable patterns can be enumerated as in C1754.
Check all scalar constraints by real elimination and choose an algebraic sample whenever possible.
For instance one can enumerate tuples of real algebraic coordinates after deciding nonemptiness, since real elimination with algebraic constants gives the same existence answer over the real algebraic numbers.
Use one cyclic realization per pattern.

To evaluate each sample use the two bounded matrices scaled by \(M_a\).
Their ranks are known and their Gram moments are computable by expansion using the word tests above, since all abelian exponents in the cyclic samples are known.
Apply [C1755 (1)](Yin_C_A1755_v1.md#statement) with the explicit scaled bound to obtain the prescribed precision after adding back the rank times \(\log M_a\) and taking the half difference.
Ordinary logarithms of positive algebraic numbers are computable, for example by the convergent series for \(2\operatorname{arctanh}((M_a-1)/(M_a+1))\) with geometric tail bound.
Using the remaining half of the accuracy for this numerical step proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-iterated-extrema)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:41 |
| status | open |
| reason | The weighted modulus across rank changes and the effective range assertions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted modulus, compact ranges, cyclic samples and effective extrema with constraints. |
| argument | [Argument](#argument) | Sparse difference, equal moments, quantile and rank comparisons, compactness and numerical evaluation. |
| dependency | [C1754](Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Domain and rank tests, cyclic representatives, uniform powers and absolute logarithms. |
| dependency | [C1753](Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Exact difference for a pair of sparse bounded matrices. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial approximation with known kernel and matching moment bound. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Norm perturbation of upper singular counts. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective real elimination with algebraic data. |

### Decision reviewed-iterated-extrema

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:43 |
| status | proved |
| reason | I accept the proof after R1716 verified the common modulus through rank changes, compactness and sampling under the stated constraints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted modulus, compact ranges, cyclic samples and effective extrema with constraints. |
| argument | [Argument](#argument) | Sparse difference, equal moments, quantile and rank comparisons, compactness and numerical evaluation. |
| dependency | [C1754](Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Domain and rank tests, cyclic representatives, uniform powers and absolute logarithms. |
| dependency | [C1753](Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Exact difference for a pair of sparse bounded matrices. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial approximation with known kernel and matching moment bound. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Norm perturbation of upper singular counts. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective real elimination with algebraic data. |
| review | [R1716](../audits/reviews/Yin_R_A1716_v1.md#finding) | Independent inspection of both comparisons, exact graph reduction, constrained sampling and approximation of the range. |
