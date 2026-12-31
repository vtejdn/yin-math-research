---
author: Yin
---

# Sparse relations after changing the order of a cyclic quotient

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), relations modulo a large power can be long solely because the corresponding cyclic group has large order.
The test in [C2810 (1)](Yin_C_A2810_v1.md#statement) allows a different difference for each row.
This lets us count just the support before repeating at the smaller period.

## Statement

Let \(\Lambda=\langle t\rangle_m\times\mathbb Z^b\) with \(t\) of order \(m\ge1\), \(b\ge0\), and set \(R=\mathbb Q[\Lambda]\).
Let \(X\) be an \(a\)-by-\(n\) matrix over \(R\), \(a,n\ge1\), with at most \(B\ge1\) nonzero group coefficients in each entry.
Assume that for each complex \(m\)-th root \(\chi\), the rank with \(t=\chi\) is the same at every assignment of the \(b\) free generators to nonzero elements of any extension field of \(\mathbb C\).
The rank can depend on \(\chi\).

For each divisor \(e\mid m\) put \(S_e(t)=\sum_{j=0}^{m/e-1}t^{je}\).
The row kernel of \(X\) over \(R\) is generated as an \(R\)-module by rows
\[
             S_e(t)T,\qquad
             T X\equiv0\pmod{1-t^e},\qquad
             \#\operatorname{supp}T\le a! B^{a-1}\,2^{a! B^a}.            \tag{1}
\]
Here \(T\in R^{1\times a}\) and the count includes the coordinate.
The bound is independent of \(m,b,n\), of the coefficients and of the exponents.
The geometric sum in (1) can have unbounded length.

## Argument

### Sparse annihilation on the finite cyclic group

Suppose \(q\) is a rational Laurent polynomial in one variable with at most \(K\) terms and \(q(\chi)=0\), where \(\chi\) has order \(e\).
Use the same multiplier for all such polynomials,
\[
                 f(t)=\prod_{\substack{\ell\ {\rm prime},\ \ell\mid e\\
                                              \ell\le K}}(1-t^{e/\ell}).
\]
We have \(f(\chi)\ne0\) and claim
\[
                            f(t)q(t)=0\pmod{1-t^e}.                     \tag{2}
\]
Indeed \(q\) vanishes at all primitive \(e\)-th roots by [Hungerford, V.8.3 (i), printed pp. 299–300](../literature/pdf/Hun74.pdf#page=325).
I accept this rational irreducibility input after checking the statement and the reduction argument on those pages as in [C2607](Yin_C_A2607_v1.md).
For a prime not dividing \(e\), the irreducible factor containing a primitive root also contains its power by that prime, since otherwise two factors would meet after reduction and \(t^e-1\) would have a repeated root.
Such powers give all the primitive roots.
This input is used over the rationals before holding any primary coordinates fixed.

Write each \(e\)-th root uniquely as a product of its prime power parts.
For each prime \(\ell>K\) dividing \(e\), successively allow its part to vary over **all** \(\ell^\nu\)-th roots, where \(\ell^\nu\) is the exact power dividing \(e\).
At that step fix the other parts, taking any of their choices for which vanishing is already known when this one part is primitive.
The resulting polynomial in the varying part has complex coefficients and at most \(K\) terms after reduction modulo \(t^{\ell^\nu}-1\).
It vanishes at all primitive \(\ell^\nu\)-th roots.
In degree below \(\ell^\nu\) this makes it a multiple of
\[
                     \sum_{j=0}^{\ell-1}t^{j\ell^{\nu-1}}
\]
with multiplier of degree below \(\ell^{\nu-1}\), by the quotient of the two consecutive power differences.
The translated blocks are disjoint, so a nonzero such polynomial has at least \(\ell\) terms.
This proves vanishing for the whole part.
In the end all remaining roots where vanishing is needed have primitive parts at the primes \(\ell\le K\) dividing \(e\).
Every other \(e\)-th root is killed by \(f\).
Since \(t^e-1\) has distinct roots, this proves (2), also when \(e=1\).

### Cofactors in each component

Work first over the component \(t=\chi\) of \(\mathbb C[\Lambda]\), with ring \(D=\mathbb C[\mathbb Z^b]\).
Let \(r\) be the rank over its fraction field.
If \(r=a\) the row kernel in this component is zero.
Otherwise use each choice of \(r+1\) row indices and \(r\) column indices of \(X\).
Take the row \(U\) of alternating \(r\)-row minors formed by deleting each chosen row in turn, zero elsewhere, formed over \(R\) before evaluating \(t\).
Its product with \(X\) vanishes in this component by the \((r+1)\)-row determinant expansion, including repeated columns.
For \(r=0\) the empty determinant gives the coordinate rows.

These specializations of \(U\) generate the row kernel over \(D\).
Indeed the \(r\)-row minors at \(\chi\) generate the unit ideal.
Otherwise they all vanish in a residue field at a maximal ideal, an extension field of \(\mathbb C\) with all Laurent variables nonzero, contradicting the rank assumption.
For any nonzero such minor \(\Delta\), multiply a kernel row by \(\Delta\).
For each row index outside the pivot rows, the corresponding cofactor relation on those pivot rows and that index has outside coefficient \(\pm\Delta\).
Subtracting their multiples leaves a relation supported on the pivot rows, hence zero by independence over the fraction field.
Combining the minors to get one proves generation.

There are at most \((r+1)! B^r\le a! B^{a-1}\) terms in \(U\), including the coordinate.
In each entry of \(U X\) use \(K=a! B^a\) as a term bound.
For each fixed free monomial the coefficient is a rational polynomial in \(t\) vanishing at \(\chi\), taking representatives of degrees below \(m\).
Apply (2) to all these polynomials at once, with \(e\) the order of \(\chi\).
Then \(T=f(t)U\) satisfies the congruence and support bound of (1) because \(f\) has at most \(2^K\) terms.
Thus \(S_e(t)T\) is a relation over \(R\), since \(S_e(t)(1-t^e)=0\).
At \(\chi\) it gives the desired cofactor multiplied by \((m/e)f(\chi)\ne0\).

Over \(\mathbb C\) the distinct linear factors of \(t^m-1\) give the direct product of these components, so the resulting rows generate the whole complex row kernel.
For any rational relation the expression using these rows involves finitely many monomials in the multiplying coefficients.
Equating their product sum to the given relation gives a consistent finite system over \(\mathbb Q\) with a complex solution, hence also with a rational solution by elimination.
This proves (1).

### Source check for the prime power step

The prime power computation agrees with the geometric sum on [p. 4 of Lam and Leung, arXiv v1](../literature/pdf/LL00--arxiv-v1.pdf#page=4).
There is an error in the last specialization in Theorem 2.2 of that edition and the [last equality for one prime in its proof](../literature/pdf/LL00--arxiv-v1.pdf#page=5).
For a cyclic group of order \(\ell^\nu\) with generator \(t\), the kernel over the integers at a primitive root is the **group ring** ideal of the displayed sum, by monic division and rational irreducibility.
Replacing that ideal by its integer multiples alone fails for \(\nu>1\).
Already at order four, \(1+t^2\) and \(t+t^3\) are independent in the integral group ring and both vanish at \(i\).
The prime power calculation above retains every translate with the required coefficient field.
The error does not affect the elementary divisibility of the number of summands proved separately in [C800](Yin_C_A0800_v1.md).
I inspected the statements and prime power argument on these two preprint pages, without a claim about the journal edition or a full audit of the paper.

## Current assessment

[Selected decision](#decision-reviewed-divisor-choice)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:40 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Support for row generators before repetition in every cyclic quotient at componentwise constant rank. |
| argument | [Argument](#argument) | Primary coordinates, scalar conjugacy, all cofactor relations, rational descent and the scoped check of the prime power statement. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=325) | Proposition V.8.3 (i), conjugacy at the primitive roots over the rationals. Inspected PDF pp. 325–326. |
| support | [LL00 arXiv v1](../literature/pdf/LL00--arxiv-v1.pdf#page=4) | Prime power calculation in Theorem 2.2. The specialization and last equality on the next page need the correction above. |
| support | [C800](Yin_C_A0800_v1.md#decision-reviewed-three-projections) | Distinct prime power use, where the direct counting proof remains applicable. |
| support | [C2810](Yin_C_A2810_v1.md#decision-reviewed-short-combinations) | Support measured before division by the selected difference. |

### Decision reviewed-divisor-choice

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:44 |
| status | proved |
| reason | I accept the proof. Only the bound before the geometric sum is uniform. Passing to the individual torsion components gives cofactor generators without assuming a common rank across components. R2801 confirms the precise failure of the prime power specialization on the two preprint pages, independent of the separate divisibility argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Support for row generators before repetition in every cyclic quotient at componentwise constant rank. |
| argument | [Argument](#argument) | Primary coordinates, scalar conjugacy, all cofactor relations, rational descent and the scoped check of the prime power statement. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=325) | Proposition V.8.3 (i), conjugacy at the primitive roots over the rationals. Inspected PDF pp. 325–326. |
| support | [LL00 arXiv v1](../literature/pdf/LL00--arxiv-v1.pdf#page=4) | Prime power calculation in Theorem 2.2. The specialization and last equality on the next page need the correction above. |
| support | [C800](Yin_C_A0800_v1.md#decision-reviewed-three-projections) | Distinct prime power use, where the direct counting proof remains applicable. |
| support | [C2810](Yin_C_A2810_v1.md#decision-reviewed-short-combinations) | Support measured before division by the selected difference. |
| review | [R2801](../audits/reviews/Yin_R_A2801_v1.md#finding) | Independent review of the entire statement and argument, including the selected Hungerford and Lam–Leung pages and the limited comparison with C800. |
