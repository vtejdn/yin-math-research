---
author: Yin
---
# A change from square zero to cube zero in two coefficient matrices

For integral end coefficients of the quadratic expression below, either square vanishing gives a sharp positive lower bound by [C1543](Yin_C_A1543_v1.md#statement).
Allowing both cubes to vanish already permits the whole torsion-free determinant problem and the complex rank problem.
This is so even with specified ranks of the powers and one prescribed determinant at commuting indeterminates.

I obtained the tests on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1544](Yin_C_A1544_v1.md#statement) for the group and matrix construction.

## Statement

Take two-generated torsion-free groups \(\Gamma=\langle x,y\rangle\) with an epimorphism to \(\mathbb Z^2\) sending \(x,y\) to its standard basis.
For even \(m>0\), \(n=6m\), take
\[
           L=A+I_n(x+2y)+B(x+y)(x+2y),
\]
where the constant matrices satisfy
\[
 \begin{split}
      A^3=B^3&=0,\qquad
      \operatorname{rank} A=\operatorname{rank} B=3m,\qquad
      \operatorname{rank} A^2=\operatorname{rank} B^2=m,\\
      \det(A+(a+2b)I_n+(a+b)(a+2b)B)&=(ab)^m(a+2b)^{4m}
 \end{split}                                                         \tag{1}
\]
over commuting indeterminates \(a,b\).
Use the regular trace summed on matrix diagonals, \(\nu\) for kernel dimension, and \(\mathcal P\) for the logarithm omitting zero singular values.

1. For complex \(A,B\), integrality of \(\nu(L)\) in this family is equivalent to integrality of all complex group matrix ranks on torsion-free groups.
   The same equivalence holds with finite presentation imposed on both sides.
2. For integral \(A,B\) with each entry of modulus at most three, the following properties on **injective** members of this family are equivalent, respectively, to the two determinant properties of A0006 on torsion-free groups.
   * Each has \(\mathcal P(L)>-\infty\).
   * For every fixed \(m\), the values of \(\mathcal P(L)\) are bounded below uniformly.

   The equivalences also hold with finite presentation on both sides.
   For the uniform question on all torsion-free groups, the tested pairs can even be restricted to pairs in a fixed finitely presented torsion-free group containing all finitely presented torsion-free groups, generating finitely presented subgroups with the stated epimorphism.
   This last restriction also suffices in both tests on the finitely presented class.

In the uniform question, an explicit bound at each \(m\) would give an explicit bound at each size and coefficient sum.
Each \(m\) uses only finitely many matrix patterns, since the entries are bounded integers.
The results give the exact extent of the obstruction to applying the square-zero estimate at the next exponent.
They do not supply a uniform bound or an individual example of divergence on a torsion-free group.

## Argument

### Passing to identity augmentation

Use any square matrix \(W\) of size \(k\) on a finitely generated torsion-free group \(G\).
In the general rank question one may first take the finitely generated support subgroup and a square Gram matrix, which has the same kernel as the original rectangular matrix.
For finite presentation keep the original group.
By [C560 (1)](Yin_C_A0560_v1.md#statement) at \(t=2\), on the product of \(G\) with the fixed lifted triangle group there is a matrix \(T\) of identity augmentation such that
\[
      \nu(T)=\nu(W),\qquad \mathcal P(T)=2\mathcal P(W)+e,\qquad
                       |e|\le80k\log(4(k+\|W\|_1)).
\]
Here \(\|W\|_1\) denotes the total absolute coefficient sum.
The new group is torsion-free and preserves finite presentation when required, since the second factor has the [finite presentation of C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation).
Apply C1544 with that product as \(H\).
It yields (1) with \(\nu(L)=\nu(W)\), proving the implication from the restricted test to all ranks.
The converse follows by inclusion.

For injective integral \(W\), C560 preserves integrality and injectivity and C1544 gives the entry bound and the exact equation
\[
                  \mathcal P(L)=2\mathcal P(W)+e+4m\log2 .           \tag{2}
\]
Thus individual finiteness for the indicated injective family gives finiteness on all injective integral matrices in the chosen torsion-free class.
By [C1397, part 1](Yin_C_A1397_v1.md#statement) with trivial finite subgroup it is enough to test injective Gram matrices there to get individual finiteness even for singular inputs.
For the finitely presented class we may work throughout inside the indicated universal group by embedding each finitely presented pair group and using right cosets.
Such a universal group exists by [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).

### Uniform sizes

Fix the universal finitely presented group \(U\).
Let \(W\) now be any injective integral matrix on \(U\) of size at most \(k\) and coefficient sum at most \(r\), with \(k,r\ge1\).
Let \(g\) be a fixed generating list length of the product of \(U\) and the lifted triangle group.
Put
\[
           q= 8\cdot 2^{64}(k+r)^2,\qquad
           M=2+(8(g+q)+6)q .
\]
By C560, \(\|T\|_1\le q\).
In C1544 use the fixed list augmented by all nonidentity elements in the support of \(T\), at most \(q\) further letters.
There are at most \(q\) signed occurrences with word length one in C1544 (3).
Thus \(m\le M\) by C1544 (4).
The pair group is finitely presented, hence embeds in \(U\).

Assume uniform lower bounds \(-F(m)\) in the restricted test on \(U\), taking \(F(m)\ge0\).
The restricted individual property then holds for all finitely presented torsion-free groups by the preceding argument.
It implies complex strong Atiyah on that class by C1397, part 1.
Thus C1397 (2) transfers the following bound from injective matrices on \(U\) to **all** square matrices on torsion-free groups with the same size and coefficient sum bounds.
By (2) the bound is
\[
         -\tfrac12\Big(\max_{\substack{2\le m\le M\\m\ {\rm even}}}F(m)
                        +80k\log(4(k+r))+4M\log2\Big).
\]
The coefficient norm on \(L\) itself is at most \(21n^2+3n\) since the two binomials have norms at most three and two in absolute coefficient sum.
Hence the unrestricted uniform bound gives the corresponding restricted one, also when both tests use finitely presented groups.
The individual converse is immediate as well.

## Current assessment

[Selected decision](#decision-reviewed-nilpotent-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:12 |
| status | open |
| reason | The distinctions between the two classes, the individual and uniform implications and the quantitative transfer await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalent tests for individual finiteness, uniform bounds, and complex rank integrality using the specified quadratic matrices with both end coefficients of index three. |
| argument | [Argument](#argument) | Normalize augmentation, apply the encoding, reduce the determinant questions to injective inputs and transfer the uniform bound through a universal group with explicit size control. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented universal torsion-free group. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the nullity, coefficient and logarithmic bounds at size multiplier two. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Tests on injective inputs, the rank implication and the identity of uniform infima. |
| support | [C1543](Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) | Comparison to the previous nilpotency exponent. |
| dependency | [C1544](Yin_C_A1544_v1.md#decision-initial) | Two-generator construction, two coefficients with cube zero, commuting determinant and quantitative bounds. |

### Decision reviewed-nilpotent-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:14 |
| status | proved |
| reason | I accept the equivalences after checking the scopes of the reductions and the coefficient bound. C1544 was accepted without mathematical change after R1503. The introductory comparison now specifies the integral scope of strict positivity checked in R1504, with the statement and argument unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalent tests for individual finiteness, uniform bounds, and complex rank integrality using the specified quadratic matrices with both end coefficients of index three. |
| argument | [Argument](#argument) | Normalize augmentation, apply the encoding, reduce the determinant questions to injective inputs and transfer the uniform bound through a universal group with explicit size control. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented universal torsion-free group. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the nullity, coefficient and logarithmic bounds at size multiplier two. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Tests on injective inputs, the rank implication and the identity of uniform infima. |
| support | [C1543](Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) | Comparison to the previous nilpotency exponent. |
| dependency | [C1544](Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Two-generator construction, two coefficients with cube zero, commuting determinant and quantitative bounds. |
| review | [R1504](../audits/reviews/Yin_R_A1504_v1.md#finding) | Independent inspection of the full statement and deduction assuming C1544, including the integral scope of the comparison. |
