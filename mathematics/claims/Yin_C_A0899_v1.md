---
author: Yin
---

# Extending a division ring by a commuting field in the affiliated algebra

We isolate the step of [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) that used finitely many translates of a projection in a larger regular closure.
We can dispense with a bound on their number.
The key is the central polynomial test applied before making a finite algebraic extension.

## Statement

### Finite sets of coefficients

Let \(D\) be a unital division subring of \(U=L^0(\mathcal M)\) for a von Neumann algebra with a faithful normal tracial state.
Put \(F=Z(D)\).
Let \(K\) be a commutative subfield of \(U\) containing \(F\) and commuting with \(D\), with the same unit throughout.
There is no assumption on denominators of ranks in the ring they generate.

Suppose first \(K/F\) is finitely generated as a field extension.
Choose a finite transcendence basis \(t=(t_1,\ldots,t_b)\), possibly empty.
Let \(D(t)\) be the division ring of fractions of the polynomial ring in these central variables.
The actual multiplication and fraction maps give embeddings
\[
  D\otimes_F K\ \subseteq\
  Q(D,K)=D(t)\otimes_{F(t)}K
                      \ \subseteq\ U.                              \tag{1}
\]
The middle ring is simple Artinian with center \(K\), say \(M_h(L)\) with \(L\) a division ring, and
\[
                             h\mid[K:F(t)].                         \tag{2}
\]
Every element of the middle ring admits both a left and a right denominator in \(D[t]\setminus\{0\}\) with numerator in \(D\otimes_F K\).
This is the classical quotient ring of the left hand side.
It is also its actual division closure in \(U\), meaning closure under inverses of scalar elements invertible in \(U\).
On rectangular matrices over \(Q(D,K)\) the tracial rank with summed matrix trace is the rank after expansion over \(L\), divided by \(h\).

All the same conclusions apply with \(U\) replaced by \(e U e\) for any nonzero idempotent \(e\), using identity \(e\) and the original rank divided by the rank of \(e\).
For \(n\) by \(n\) blocks over such an extension with normalized block rank, the divisor in the rank formula is \(nh\).

### Arbitrary sets of coefficients

For any \(K\) as above, the actual division closure of \(D\otimes_F K\) is a directed union
\[
                   \bigcup_{F\subseteq K_0\subseteq K}
                                  Q(D,K_0)                          \tag{3}
\]
over finitely generated intermediate fields.
It is a simple von Neumann regular ring with center \(K\).
The integers \(h(K_0)\) divide one another along inclusions and determine the rank group
\(\bigcup_{K_0} h(K_0)^{-1}\mathbb Z\) with the normalization above.
If \(D\) and \(K\) are stable under adjoints in \(U\) with identity \(I\), the union is also the actual star-regular closure of their generated ring.

## Argument

### Transcendental variables stay free of kernels

For a single central variable \(s\) implemented by a member of a commuting field transcendental over the current center \(F\), every nonzero polynomial in \(F[s]\) evaluates to a unit.
Thus [C898](Yin_C_A0898_v1.md#one-variable) embeds \(D(s)\) by evaluation.
Its center is \(F(s)\).
Indeed for a central \(z\) in the fraction division ring the set
\[
                    \{u\in D[s]:zu\in D[s]\}
\]
is a nonzero two-sided ideal.
Its monic element \(p\) of least degree is central by commuting with constants and comparing degrees.
Both \(p\) and \(zp\) then belong to \(F[s]\), since commutation with constants forces all coefficients into \(F\).

Adjoin the \(t_i\) successively.
Each next variable commutes with the previously formed ring, including its inverses, and is transcendental over its center by the preceding calculation.
This gives a division ring inside \(U\) with center \(F(t)\).
It equals the fraction division ring of \(D[t]\).
Indeed \(D[t]\) is a domain by leading monomials and has common nonzero left and right multiples by the [degree count in C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators).
Thus its left and right fractions inside the iterated field form a division ring containing the generators, and conversely each successive fraction belongs to that ring.

### Algebraic extension and actual inverses

Multiplication maps \(D(t)\otimes_{F(t)}K\) into \(U\).
The tensor ring is simple by the minimal length proof of [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators).
In a nonzero ideal choose a nonzero tensor with the fewest terms, with second factors linearly independent over \(F(t)\).
Multiplying on the left by the inverse of the first coefficient makes it one.
Commuting with any element of \(D(t)\) shortens the expression, so all commutators vanish.
Thus all first factors are central and the ideal contains a unit.
The same commutation calculation identifies the center with \(K\).
Simplicity gives injectivity of the unital multiplication map, and also of \(D\otimes_F K\to U\) by the same reasoning over \(F\).
Consequently the natural map between the tensor rings is injective.

The middle ring has finite dimension \([K:F(t)]\) on the left over \(D(t)\).
For clarity, a simple ring \(A\) of such finite length is a matrix ring.
Take a minimal nonzero left ideal.
The sum of its right translates is the entire ring by simplicity.
Each nonzero translate is isomorphic to that ideal as a left module, so one obtains a finite direct sum decomposition into copies by successively adding translates outside the preceding sum.
Taking endomorphisms of the left regular module and then opposite rings gives \(A=M_h(L)\), where \(h\) is the number of copies and \(L\) is the opposite division ring of endomorphisms of one copy.
Their equal left dimensions over \(D(t)\) give (2).

Clear a common left or right denominator in \(D[t]\) on the finitely many first factors of any tensor in the middle ring.
This gives the two asserted fractional descriptions.
If an element of \(D\otimes_F K\) is singular in the matrix ring it has a nonzero right annihilator there, which can be multiplied on the right by a common denominator to give a nonzero right annihilator in the original ring.
The same argument works on the left.
Therefore exactly the regular elements, meaning non-zero-divisors on both sides, become units in the matrix ring.
Together with the two fraction descriptions this identifies the classical quotient.

Since a singular element of the matrix ring already has a nonzero annihilator there, it cannot become a unit in \(U\).
Thus the matrix ring is closed under the actual inversions.
It is generated using only such inversions from \(D\otimes_F K\), proving the claim about division closure and independence of the choice of transcendence basis.
The diagonal primitive idempotents give mutually isomorphic right summands of \(U\) with sum \(U\), hence each has dimension \(1/h\).
Invertible row and column changes over the matrix ring preserve dimensions and give the rank rule as in [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators).

For the idempotent version take \(p\) the orthogonal projection with \(pU=eU\).
Then \(pe=e\) and \(ep=p\).
The map \(a\mapsto ap\) on \(eUe\) has inverse \(b\mapsto be\) on \(pUp\), by restriction of the actions to the common module.
This identifies all matrix image dimensions, now normalized by the trace of \(p\).
The projection corner is the affiliated algebra of \(p\mathcal M p\), by extending spectral truncations by zero on the complement, so the preceding proof applies.
The extra factor \(n\) for a matrix block follows by the same dimension argument with \(nh\) equivalent diagonal idempotents.

### Union of the finite stages

Along a field inclusion the division closures are nested by their actual characterization.
Every finite expression occurs in a finitely generated field, proving (3).
A nonzero ideal in the union contains a nonzero element of a simple unital stage and hence the identity.
Each element \(x\) has an inner inverse \(y\) at its own stage, with \(xyx=x\), by matrix elimination, proving regularity.
A central element belongs to a stage and therefore to its center, while the entire field \(K\) commutes with all stages.
This proves the center assertion.
The primitive idempotent ranks of a smaller stage must occur in every larger one.
This gives divisibility and the rank group.

Under the stated star assumptions the union is closed under adjoints, by taking adjoints of the finite expressions with actual inverses.
A regular star subring closed under such inverses contains the orthogonal projections and inverses on supports by the [idempotent formula of C783](Yin_C_A0783_v1.md#translates-on-a-central-part).
Conversely an invertible element in the affiliated algebra has its inverse in any regular subring containing it with the same identity, since \(a b a=a\) forces \(b=a^{-1}\) for such \(a\).
This proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-commuting-field)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:57 |
| status | open |
| reason | Check the embedding of the actual fraction rings without a denominator bound after extending coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary commuting field extensions of the center, finite intermediate classical quotients with their indices, arbitrary idempotent corners, directed unions and actual regular closure. |
| argument | [Argument](#argument) | Iterated central variables and their centers, tensor simplicity, two-sided denominator clearing, finite length and the dimension formula on corners. |
| dependency | [C898](Yin_C_A0898_v1.md#one-variable) | Central polynomial test before any field extension of finite degree. |
| dependency | [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Elementary common multiples, minimal length and normalized rank only. |
| dependency | [C783](Yin_C_A0783_v1.md#translates-on-a-central-part) | Passing from regularity and adjoints to projections and inverses on supports. |
| support | [JL20](../audits/literature/JL20/readme.md#yin) | General uniqueness on simple left Noetherian rings and the polynomial restriction comparison. |

### Decision reviewed-commuting-field

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:01 |
| status | proved |
| reason | Transcendental variables yield actual fractions by central detection. A finite algebraic step then has a simple matrix algebra as actual division closure, and these stages are nested under further extensions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary commuting field extensions of the center, finite intermediate classical quotients with their indices, arbitrary idempotent corners, directed unions and actual regular closure. |
| argument | [Argument](#argument) | Iterated central variables and their centers, tensor simplicity, two-sided denominator clearing, finite length and the dimension formula on corners. |
| dependency | [C898](Yin_C_A0898_v1.md#one-variable) | Central polynomial test before any field extension of finite degree. |
| dependency | [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Elementary common multiples, minimal length and normalized rank only. |
| dependency | [C783](Yin_C_A0783_v1.md#translates-on-a-central-part) | Passing from regularity and adjoints to projections and inverses on supports. |
| support | [JL20](../audits/literature/JL20/readme.md#yin) | General uniqueness on simple left Noetherian rings and the polynomial restriction comparison. |
| support | [Hun74](../audits/literature/Hun74/readme.md#density-and-simple-artinian-rings) | Wedderburn–Artin, IX.1.14, for the locally proved matrix description. |
| review | [R856](../audits/reviews/Yin_R_A0856_v1.md#finding) | Independent verification of the full statement and inputs, including the central polynomial argument, both denominators, idempotent corners and the inner inverse identity made explicit before adjoint stability. |
