---
author: Yin
---

# Five columns per part and two triangles of directions

This gives a finite geometric exclusion for [A0002](../tasks/Yin_T_A0002_v2.md#contract).
A repeated direction among five unit vectors of sum zero constrains a transitive set of at most seven directions.
In the six-point case we also use the multiplicities of the directions on the rows.

## Statement

Under the hypotheses of [C827](Yin_C_A0827_v1.md#statement), the column parts cannot have size \(t=n-m=5\).
Thus the exclusion assumes a normalized inclusion-minimal complex zero product in a torsion-free amenable group, pair fibers, \(\mu_A+\mu_B=0\), unequal sizes \(m<n\) and completeness on the rows.

## Argument

### Small transitive sets

Suppose \(t=5\).
By [C818, (1) and (3)](Yin_C_A0818_v1.md#statement), \(k=n/t\) is an integer from two to four and \(m=(k-1)t\le15\).
Take the lists \(X,P,Y,D\) in the transitive finite set \(\Omega\) of unit vectors from [C819](Yin_C_A0819_v1.md#statement).
Every \(X\) value occurs at least twice and \(X\) exhausts \(\Omega\), so \(v=|\Omega|\le7\).
The vectors in \(\Omega\) sum to zero without weights, by averaging the zero sum of \(X\) over the finite permutation image.
In particular \(v\ge2\).
The five \(D\) entries in each part sum to zero, and by [C827](Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) some part has a repetition.

If \(v\) is prime, the action contains a \(v\)-cycle by [Cauchy's theorem, Hungerford II.5.2, p. 93](../literature/pdf/Hun74.pdf#page=119).
We use J. H. McKay's proof there.
Indeed the order of the permutation image is divisible by \(v\) by transitivity.
Among the \(v\)-tuples of group elements with product one, cyclic rotation preserves the product-one condition and all nonfixed orbits have size \(v\).
The total is divisible by \(v\) since the first \(v-1\) elements can be chosen freely.
Thus there is a constant tuple other than that of the identity, giving an element of order \(v\), necessarily a full cycle.
Index the vectors in cycle order by \(z_0,\ldots,z_{v-1}\).
Any integral relation \(\sum c_i z_i=0\) has constant coefficients.
In fact the cycle is induced by a linear operator \(T\) on their span, and both \(\sum c_i T^i\) and \(1+T+\cdots+T^{v-1}\) kill \(z_0\).
As in [Hungerford III.6, Exercise 10, p. 166](../literature/pdf/Hun74.pdf#page=192) on [Eisenstein's criterion](../literature/pdf/Hun74.pdf#page=190), the second polynomial is irreducible over the rationals, since shifting the variable by one gives a monic polynomial with all lower coefficients divisible by \(v\) and constant term \(v\), by the binomial formula.
Indeed a nontrivial monic factorization over the rationals would be integral by [Gauss's lemma and its consequences, III.6.11–13](../literature/pdf/Hun74.pdf#page=188), and modulo the prime both factors would reduce to positive powers of the variable, forcing the square of the prime to divide the constant term.
Thus the two polynomials [cannot be coprime](../literature/pdf/Hun74.pdf#page=185), as \(z_0\ne0\), proving the assertion.
A length-five relation with nonnegative counts and a repetition is impossible.

If \(v=4\), the Gram entries on opposite pairs of edges are equal by comparing the squared norms of complementary sums.
The Gram matrix therefore has as eigenvectors the three sign vectors with two entries of each sign up to overall sign, and the constant vector.
The last has eigenvalue zero and one of the first three has nonzero eigenvalue by the trace.
Any count vector giving a zero sum belongs to the Gram kernel and is orthogonal to this sign vector, which requires an even total.

### The six directions

We must have \(v=6\), hence \(m=15,\ n=20,\ k=4\).
After removing two copies of each direction from \(X\), the remaining three entries sum to zero.
They are distinct and form an equilateral triangle \(T\) with mutual inner products \(-1/2\).
Its complement \(L\) also sums to zero and forms another such triangle.
These are the only zero-sum triples from the six directions, since any triple with zero sum contains two distinct points of one triangle and its third point is then forced.
In particular all acting permutations preserve the partition into the two triangles, possibly interchanging them.
The values in \(T\) occur three times each in \(X\) and those in \(L\) twice each.

In fact \(L=-T\).
Take the repeated direction \(z\) of a column part and name its triangle \(C\), with other triangle \(E\).
The three remaining entries of the part sum to \(-2z\).
None can equal \(z\), since two unit vectors cannot cancel \(3z\).
If all three are in \(E\), their sum has norm zero, \(\sqrt3\) or three by the possible multiplicities.
If exactly one is in \(C\), say \(u\), then the other two sum to \(-2z-u\) of norm \(\sqrt3\), whereas two entries of \(E\) sum to a vector of norm one or two.
If at least two are in \(C\), two such entries cannot be equal since \(2z+2u\) has norm two.
They must be the other two vertices of \(C\), forcing the last entry to be \(-z\).
Thus there is an antipodal pair, so by transitivity every point has its negative in the other triangle.

Let \(a,b\) be the numbers of entries of \(Y\) in \(T,L\) respectively.
For \(T=\{u_1,u_2,u_3\}\), the three counts of \(u_i\) minus the respective counts of \(-u_i\) are equal because \(Y\) sums to zero and the only relation on \(T\) up to scale is its sum.
Thus \(3\mid a-b\) and \(a+b=20\).
Consequently either \(a=b=10\), or the larger is at least thirteen.

For a fixed row \(i\), the number of its cells whose mate row has value in \(L\) is one of \(a,b\).
Indeed \(X_h=U_iY_j\) for the mate row \(h\), and \(U_i\) permutes the triangles.
There are six target rows in \(L\), each met at most twice by [C818](Yin_C_A0818_v1.md#statement).
Therefore this number is at most twelve in every row.
It must be constant over all rows, since either \(a=b\) or only the smaller count can occur.
Its average is \(6n/m=8\) by the bijection taking cells to their mates.
But eight is neither count since its complement twelve differs by four.
This contradiction proves the exclusion.

## Current assessment

[Selected decision](#decision-reviewed-five-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:44 |
| status | open |
| reason | The small transitive sets, forced antipodes and row counts await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of column parts of size five. |
| argument | [Argument](#argument) | All cardinalities, the geometry of the two triangles and the contradiction from the total number of mates. |
| dependency | [C827](Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) | A repeated direction in some column part. |
| dependency | [C819](Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | The transitive action, sums, repetition in the row list and mate identities. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Parameter bounds and row multiplicities at four parts. |

### Decision reviewed-five-columns

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:50 |
| status | proved |
| reason | The transitive sets of prime size and of size four fail the zero-sum count. At six points the antipodal triangles make the row totals impossible. Independent review verifies the argument and the algebra references, whose exact locators are included here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exclusion of column parts of size five. |
| argument | [Argument](#argument) | All cardinalities, the geometry of the two triangles and the contradiction from the total number of mates. |
| dependency | [C827](Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) | A repeated direction in some column part. |
| dependency | [C819](Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) | The transitive action, sums, repetition in the row list and mate identities. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | Parameter bounds and row multiplicities at four parts. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=185) | III.6.4 for the polynomial ideal over a field and [III.6.11–13](../literature/pdf/Hun74.pdf#page=188) for the factorization over the integers. |
| support | [Hun74](../literature/pdf/Hun74.pdf#page=119) | McKay's proof in II.5.2 and the application of [III.6.15](../literature/pdf/Hun74.pdf#page=190) in [Exercise 10](../literature/pdf/Hun74.pdf#page=192). |
| review | [R783](../audits/reviews/Yin_R_A0783_v1.md#finding) | Entire proof and the exact Hungerford statements and applications in the small transitive sets. |
