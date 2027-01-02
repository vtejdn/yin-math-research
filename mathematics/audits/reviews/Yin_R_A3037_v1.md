---
author: Yin
---

# Independent review of the finite tests for simultaneous specialization

## Finding

At 2027-01-02T07:11 UTC an isolated agent for Yin reviewed the entire statement and argument of [C3043 v1](../../claims/Yin_C_A3043_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract and the specified upstream inputs without prior verdicts, development discussion or author defenses.
The argument establishes (1)–(3) with the stated quantifiers.
I found no mathematical gap or missing direct source in this use of the fixed inputs.
I checked those inputs for applicability under the weaker hypotheses here, without reauditing the upstream theorems or their external sources in full.

### Existence at a complete table

The scalar inverse axiom gives a division ring only at the complete table.
Positive definiteness makes the Gram matrices of independent columns and independent rows invertible, so the displayed relative inverse of a rank factorization belongs to any adjoint-closed division subring containing the matrix.
Consequently the parameters and kernel words generate the required coefficient division ring \(A\), invariant under word conjugation.
Equal quotient labels differ by a kernel word, while distinct labels are independent over \(A\).
These facts give the crossed product and recover the full ring by division closure, without identifying lifts of equal labels.

The restriction argument of C1431 puts the chosen expressions over the subgroup \(S\) of their formal labels, even if some intermediate labels were outside \(S\).
For \(S\ne1\) the tuple signs give an ordered free abelian image \(\Gamma\) of positive rank.
Independence over expressions in \(A\) and degree zero words applies to all of \(D_{\ker\pi}\) by the same closure argument.
The box count of C1271 works for right multiples because left multiplication is right linear in right coefficient coordinates.
The ratio of the number of unknowns to the upper bound on the number of equations tends to two.
The left version on \(\ker\eta\) clears a relation between powers of a lift of degree one, leaving disjoint degree supports.
This verifies the cyclic fraction hypothesis of C1431 for \(\eta\pi\).

Right normalization shifts each denominator and its numerator together.
All normalized supports for all row bases are finite before choosing \(\eta\).
The separation argument of C1439 applies since a nonempty finite set of positive differences admits no nontrivial nonnegative integral relation.
Including zero among the compared degrees prevents any other retained degree from contributing to the constant term.
Thus for the nonnegative basis selected in C3041 the polynomial \(Bc\) has constant term \(B_0\) with the pivot identity intact.
Every row basis surviving in \(B_0\) lifts, since its pivot submatrix has invertible constant term and hence an inverse of nonnegative valuation.
Its normalized entries are the old normalized entries reduced at degree zero.
By C1431 a nonzero surviving entry has strictly smaller tree if a formal label had nonzero cyclic degree.
At least one such label occurs by generation and surjectivity, and losing the entry or its row basis also removes a positive summand.
This proves strict descent for the entire family, including when some spaces already have coefficients in \(A\).

### Transfer and simultaneous comparisons

The finite certificates test projections, full column identities and word and degree conditions directly.
Each successful certificate and each failure of a table axiom is determined by finitely many coordinates.
The diagonal argument of C1582 first gives a finite cover and then finitely many forbidden patterns sufficient for that cover.
Enumerating both finite choices together and checking all assignments therefore terminates without an effective bound on tree descent.
Only scalar inverse axioms used in that finite check require the second test.
On actual inputs the independence tests follow by making the finitely many coefficients bounded with one left affiliated unit and separating the Fourier supports over \(N\) or the degree kernel \(K\).
Here \(N\subseteq K\), so the coefficient operations and every test \(Y_j\) remain available in the preimage group.
There is no need to select a common epimorphism across different markings.

The projection equalities and full column identities give trace \(b_i\) and polar isometries, even for an empty sequence of steps.
Zero inputs contribute no columns.
Changing an isometry at a shared range acts on the concatenation by a block unitary, including for repeated indices.
For the polynomial \(L\) of concatenated tests, the bounded reduction in C3041 preserves both ranks and gives
\[
                  d\,r(L_0)\le (d+q)r(L)
\]
on \(d\) input heights for degree bound \(q\), by the triangular diagonal blocks and the compression of the full range projection.
Taking \(d\) arbitrarily large proves (1) without logarithmic assumptions or finite Fourier support of the tests.

The cost list ensures that the coefficients of each \(M_i\) lie in the logarithmic ring after removing the lift powers and combining equal degrees.
For \(Y_j\) over \(\mathscr L_N\), ring closure then gives the same membership for the coefficients of \(L\).
It also controls both logarithmic parts of the full column matrices, so their positive polar factors and inverses lie in the logarithmic ring.
When \(\lambda(L_0)\) is finite, the adjoint polar isometry of \(L_0\) compresses \(L\) to a square polynomial with constant term \(|L_0|\) invertible in that ring.
The split cyclic inequality of C513 and contraction on the left yield \(\lambda(L)\ge\lambda(L_0)\).
For \(\lambda(L_0)=-\infty\) the comparison is automatic.
Removing the right polar factors costs at most \(L_+(M_i)+L_-(M_{i,0})\) per occurrence by multiplicativity with the summed trace.
Summing over steps and occurrences gives (2) for the very same output, selected before the list, dimensions or test entries are given.
With no columns both logarithms are zero.

### Lengths and scope

C3033 (2) applies to every scalar test and every cost expression because they use the prescribed finite syntax.
An integral scalar rank is zero or one, so faithfulness and equality of the support traces give either the zero operator or a unit of the affiliated algebra.
Taking \(u\) strictly larger than each tuple's total formal word length makes the sum of its quotient lengths strictly less than \(R\).
The first nontrivial layer has a nontrivial projection to a free group, and a tuple reaching the terminal group uses C3033 (1) directly.
The pullback uses precisely its locally indicable kernel hypothesis.
Combining the finitely many constants and polynomial lists gives (3), omitting vanishing evaluations and allowing empty parameters.
This proves a finite family comparison.
The logarithm in (2) counts the whole input, so a specialized kernel can make that bound vacuous for the omitted-zero determinant in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
This review makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3043 v1 statement](../../claims/Yin_C_A3043_v1.md#statement) | All finite requirements, output quantifiers, (1)–(3) and pullback. |
| [Finding](#finding) | [C3043 v1 argument](../../claims/Yin_C_A3043_v1.md#argument) | Entire proof from complete tables to actual operators and lengths. |
| [Finding](#finding) | [C3041 v1 argument](../../claims/Yin_C_A3041_v1.md#argument) | All row bases, strict descent, coset independence and both one-step comparisons under the displayed finite hypotheses. |
| [Finding](#finding) | [C1431 v1 trees](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) | Formal label restriction and tree order. |
| [Finding](#finding) | [C1431 v1 homogeneous terms](../../claims/Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) | Cyclic hypothesis and strict decrease for degree zero. |
| [Finding](#finding) | [C1271 v1 fractions](../../claims/Yin_C_A1271_v1.md#the-algebra-at-a-nonterminal-tuple) | Two sides of the box count and cyclic independence. |
| [Finding](#finding) | [C1439 v1 separation](../../claims/Yin_C_A1439_v1.md#fractions-and-formal-identities-on-a-finite-list) | One integer direction preserving finitely many comparisons. |
| [Finding](#finding) | [C1582 v1 finite selection](../../claims/Yin_C_A1582_v1.md#finite-selection-using-the-kernel-alone) | Compactness and simultaneous enumeration of certificates and forbidden patterns. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ring units, multiplicativity and the square polynomial inequality (2). |
| [Finding](#finding) | [C3033 v1 finite sets](../../claims/Yin_C_A3033_v1.md#a-condition-on-finite-sets) | Length hypotheses, finite syntax, logarithmic costs and pullback. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and zero conventions only. |
