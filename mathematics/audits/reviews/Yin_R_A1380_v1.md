---
author: Yin
---
# Two columns and diagonal pivots with amenable intersections

## Finding

At 2026-12-23T14:51 UTC I independently reviewed for Yin the full [C1424 v1 proposal through its initial decision](../../claims/Yin_C_A1424_v1.md#decision-initial) of 2026-12-23T14:47 UTC.
I was a separate agent outside proof development.
I received the fixed proposal, its mathematical prerequisites and the applicable rules, without development dialogue, defenses or prior findings on this submission.
I formed my findings before consulting the review records of the prerequisites at their invoked scopes.

The proof passes for the two stated classes, including the formal Ore variant, the complex estimates, the integral specialization and the approximation assertions.
Two phrases about the tests need the qualifications below, both supplied by the surrounding argument.
This finding concerns C1424 alone.

### Formal actions

For \(a,c\ne0\) the second input \(\eta\) is free and the first column forces the first input to be \(-\eta c a^{-1}\).
The second output is \(\eta S\), where \(S=d-ca^{-1}b\).
When all four entries are nonzero the two row tests apply respectively to
\[
Sb^{-1}=db^{-1}-ca^{-1},\qquad
-ac^{-1}Sd^{-1}=bd^{-1}-ac^{-1}.
\]
Translating numerator and denominator together on the right preserves each fraction and puts each denominator in the required group of left differences.
Through a common point \(u\) the two left cosets intersect in \(u(H_1\cap H_2)\), a right coset of a conjugate of the intersection.
This gives precisely the polynomial case of C1423, even when both individual groups are nonamenable.
All outside factors have increasing bijective leading maps.
With \(a,c\ne0\) and a zero in the second column, the surviving expression is either zero or a product of scalar units.

For (2) the forced inputs are \(-\eta w_i p_i^{-1}\).
The identity \(p_i^{-1}g=g(g^{-1}p_i g)^{-1}\) gives the claimed conjugation for each term in \(v_i\).
An inactive index contributes nothing, and \(d\) uses the trivial subgroup.
Distinct active pairs still require the intersection test when their subgroups coincide.
Empty sums and a single active pair cause no extra restriction.

Every nonempty subset of the common support has both a least and a greatest element.
An infinite common support would give a descending sequence by repeatedly removing the greatest element, contradicting the least-element property.
This proves finiteness of the opposite-order pairing.
Translation gives the adjoint rule, and substituting the two scalar inverse images gives it for inverses.
Reversal therefore pairs \(S\) with the Schur expression of \(A^\vee\), with \(L(a^\vee)=R(a)\).
The zero case follows by nondegeneracy.
In the other case the least output label \(m(y)\) for \(yS^\vee\) exceeds the largest input label \(x\) whenever \(y>m^{-1}(x)\).
At equality precisely one nonzero coefficient product survives.
This proves the leading rule for every input, so C1421 gives surjectivity as well as injectivity.
C1423 gives the same alternative for all orders, including their reversals.

### Affiliated evaluation

The finite identities and (6) of C1423 distinguish zero from a unit in the logarithmic ring.
The outside scalar factors are units by the scalar comparison of C1418 and the inverse criterion of HS07.
Conjugation in the group basis after taking the adjoint is linear and reverses products.
It preserves the division closure by stability of the group algebra and inversion, and preserves singular-value laws for square matrices by polar decomposition and invariance of the trace on projections.
Thus the transposed tests give the same analytic and formal alternatives.

Elimination leaves the pivot block and one scalar, so the scalar contributes precisely zero or one to rank.
If any entry of the two by two matrix vanishes, pivoting on any nonzero entry leaves at most one nonzero term in the Schur expression.
The zero matrix uses the empty minor.
In every case the chosen full-rank minor has inverse entries in \(D_G\cap\mathscr L_G\), since each scalar pivot belongs to this ring and has its inverse there.
Padding the inverse gives the inner inverse required in C1420.
Its positive matrix \(B_e\ge I\) for each idempotent has Schur complements bounded below by the identity, so the support projections and Moore–Penrose inverse stay in the same ring.
Summed traces, shears of logarithm zero and comparison after subtracting the common rank times \(\log t\) give the asserted lower bound also at deficient rank.

### Tests and approximation

Persistence of a zero identity requires preservation of the word and coefficient equalities in C1422 as well as nonvanishing of the inverted scalars.
Nonvanishing alone would fail already for the scalar Schur expression \(d-1\) at \(d=1\).
The stated local tests retain both kinds of information.
The inverse rules reverse algebraically before any specialization and require no conjugates of the coefficients.
The identities can be formed over the field generated by the coefficients in the group generated by the marked labels, since the intersection hypothesis persists there.

The two denominator terms per summand in C1423 (6) give only finitely many additional leading coefficients and scalar costs.
For example the second row test recovers \(\ell_G(S)\) by adding \(\ell_G(c)+\ell_G(d)-\ell_G(a)\) to the logarithm of the tested unit.
The equal-level lower estimate and the coefficient-sum upper estimate have the required signs.
Clearing numerical denominators then gives nonvanishing integer polynomial factors as in C1422.
Finite coverage of the orders permits their product after absorbing upper bounds for the extra factors in (3).

The finite generating lists in the last paragraph are for the two groups **before** each intersection.
The proof needs no finite generation of their intersection.
Paired words representing equal elements in the two lists give a finite witness whenever the derived word fails, including depth zero.
This works after collecting supports and taking the finite alternatives for the row, column or transpose.
Consequently the finite search and the test for conflicting ranks on two orders in C1422 apply.
For integral coefficients of total absolute sum at most \(B\) there are at most \(B\) collected nonzero terms and the nonzero polynomial value has modulus at least one, proving (4).

At deficient rank the pivot factorization has inner size \(r\) using only scalar inverse rules and the zero identity.
At full rank the upper rank bound is automatic.
The Moore–Penrose replacements give the kernel errors of C1422, with relator errors when identities hold only in the rank limit.
The chosen minor gives the opposite inequality.
All square matrices used in the moment estimate have finite ordinary logarithm at the limit, so the mass below \(N^{-1/2}\) is \(o(1/\log N)\) by integrability of the negative logarithm.
This gives the stated uniform rate for fixed input and the convergence variant in the faithful tracial representation of C1422.

### Source scope

I checked Bergman's final preprint, §9, p. 14, directly.
Question 12 uses \((x_1,x_2)=(a,c)\) and \((y_1,y_2)=(b,d)\), and the first expression of Question 13 is \(-ac^{-1}Sd^{-1}\) when all entries are nonzero.
The order convention is reversed as in C1421.
The citation identifies the question, and the proof covers it under (1).
The other cited inputs suffice at the scopes below.
I used the existing source inspections for the affiliated logarithms, Ore condition and rank inequalities without independently reviewing the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1424 statement](../../claims/Yin_C_A1424_v1.md#statement) | Both classes, transposed tests, formal Ore alternative, rank, inverses, supports, (3)–(4) and approximation. |
| [Finding](#finding) | [C1424 argument](../../claims/Yin_C_A1424_v1.md#argument) | Whole argument including (5), the opposite-order pairing, analytic transfer, degenerate cases and the finite tests with the qualifications above. |
| [Finding](#finding) | [C1423](../../claims/Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Polynomial numerators, pairwise Ore intersections, leading bijection, finite zero and leading identities, and estimate (6). |
| [Finding](#finding) | [C1421](../../claims/Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Right series action, scalar division, leading criterion, amenable Ore domains and two-column convention. |
| [Finding](#finding) | [C1422](../../claims/Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Order elimination, effective search, scalar inverse errors, tracial convention and both moment arguments. |
| [Finding](#finding) | [C1420](../../claims/Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank comparison, inner inverse, positivity, supports, Moore–Penrose inverse and two-order search. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Single scalar logarithm and equal-level comparison with the regularized limit. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, inversion, adjoints, matrix trace and multiplicativity. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Summed matrix trace and elementary shears. |
| [Finding](#finding) | [Ber19](../../literature/pdf/Ber19--berkeley.pdf#page=14) | Final preprint, §9, p. 14, Questions 12 and 13 and the equivalent expressions. |
