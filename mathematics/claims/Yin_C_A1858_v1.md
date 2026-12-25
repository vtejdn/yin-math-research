---
author: Yin
---

# One hundred and twenty distinct words modulo a common central power

The positive eight-cycle case of [C9 v9](Yin_C_A0009_v9.md#small-singular-values-at-the-other-positive-eight-cycle) admits either a logarithmic lower bound or many pairwise orthogonal translates over the central circle.
The latter alternative will allow the kernel to be tested against a whole family of short words simultaneously.

I obtained the result on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
I used [J18](../computations/programs/Yin_J_A0018/readme.md) for the finite group bounds, extending the path argument of [J17](../computations/programs/Yin_J_A0017/ball.py) to the quotient by the common power.

## Statement

Let \(G=\langle a,b\rangle\) be torsion-free with \(z=a^3=b^2\ne1\).
Write \(A,B\) for the images of \(a,b\) in \(\Gamma=G/\langle z\rangle\), where \(z\) is central.
If \(G/G''\) is infinite, then both operators \(1+a\pm b\) are injective with nonnegative ordinary logarithmic determinant.

If \(G/G''\) is finite, then the following 120 words are pairwise distinct in \(\Gamma\).

* Take \(A^i\), \(0\le i\le2\).
* Take \(A^i W A^j\), \(0\le i,j\le2\), for each
  \[
               W=B A^{s_1}B\cdots A^{s_{k-1}}B,
               \qquad 1\le k\le4,\qquad s_l\in\{1,2\},
  \]
  where \(W=B\) for \(k=1\).
  At \(k=4\) omit the two constant exponent strings.

## Argument

The labels \(1,a,b\) are distinct by the common power condition.
[C1495](Yin_C_A1495_v1.md#statement) gives the assertion for \(G/G''\) infinite, counting any nonzero kernel as logarithm \(-\infty\).

In the remaining case \(\Gamma\) is infinite.
Indeed, otherwise \(G\) has center of finite index and is abelian by the [torsion-free center argument](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications).
This contradicts finiteness of \(G/G''\), since \(z\) has infinite order.
Thus \(A,B\) have orders exactly three and two.

### A finite list of relations

Encode a cyclically alternating relation by the digits of
\[
                        A^{s_1}B\cdots A^{s_n}B=1 .
\]
Rotate the digits and allow simultaneous exchange of ones and twos by using \(a^{-1}\) and \(b^{-1}\) as generators, with common power \(z^{-1}\).
Inverting the relation induces reversal together with that exchange, up to rotation.
Hence we may use the least string under rotations, reversal and simultaneous exchange.

For lengths one through eight the [integer calculation](../computations/programs/Yin_J_A0018/main.py) leaves only
`111111`, `121212`, `1111111`, `11111111`, `11221122` and `12121212`.
The counts before exclusion were 1, 2, 2, 4, 4, 8, 9 and 18.
The upper bounds on group orders for the tested relations were at most 1, 6, 12, 24, 60, 48, 12 and 144, respectively.

Here is why the finite check suffices.
Form all reduced strings of at most thirteen letters in the alphabet \(A,A^2,B\), including the empty string.
Store left and right multiplication edges by each of the three letters whenever the reduced product stays in the list.
In each cyclic rotation of the expanded relation, equate the first \(n\) letters to the inverse of the last \(n\).
These two words have length at most eight.
Merge classes only on known equalities.
When two classes merge, two recorded edges with the same side and letter give another valid equality of their targets.
Keep one such edge whenever either class has it, and process also the new equalities.
Each edge thus remains valid on its entire class.
At termination the program checks that each class has all three right products represented.
Starting from the empty word, every group element therefore has a representative in the list and the number of classes bounds the order.

### Exceptional relations

For `121212` and `12121212`, the word is a power of \([A,B]\), using \([u,v]=uvu^{-1}v^{-1}\).
The lift \(g=[a,b]\) is inverted by conjugation by \(b\) since \(b^2\) is central.
If any positive power of \(g\) belongs to \(\langle z\rangle\), that power equals its own inverse, so \(g=1\) by torsion-freeness.
Then \(\Gamma\) is finite.
For `11221122` the same reasoning applies to \(g=[a,bab^{-1}]\), since \(b\) interchanges the two entries of this commutator by conjugation.
If \(g=1\) then \(A\) and \(BAB\) generate a finite abelian normal subgroup of \(\Gamma\) of index at most two, again impossible.

For `111111` put \(s=AB\), so \(s^6=1\), and write \(B=x s^3\).
Put \(x_j=s^j x s^{-j}\) with indices modulo six.
From \(B^2=A^3=1\) and \(A=sB=x_1s^4\) obtain
\[
             x_j x_{j+3}=1,\qquad
             x_{j+1}x_{j+5}x_{j+3}=1.
\]
At \(j=0,1\) the second equation gives \(x_1=x_0 x_2=x_2 x_0\).
Thus the \(x_j\) generate an abelian normal subgroup with cyclic quotient.
The infinite group \(\Gamma\) is then a metabelian quotient of \(G\), a contradiction.

### Distinctness

If two distinct listed words agree in \(\Gamma\), multiply the first by the inverse of the second.
Free reduction in the two finite factors gives a nonempty reduced word since the original reduced strings were different.
After cyclic reduction a single letter cannot be trivial.
An alternating cyclic relation has at most eight letters \(B\).
The only remaining possibilities have seven or eight and constant exponents.
Every cancellation of \(B\)'s removes two of them.
Thus for either possibility there was no cancellation of \(B\)'s and one of the original words had four such letters.
The three exponents strictly between them would have to be constant, which was excluded.
There are \(3+9(1+2+4+6)=120\) distinct words.

## Current assessment

[Selected decision](#decision-reviewed-central-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:19 |
| status | open |
| reason | The finite calculation and the deductions in the exceptional classes await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The metabelian case and separation modulo the central power. |
| argument | [Argument](#argument) | Bounded relation test, inversion of commutators, sixfold relation and cancellation count. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Infinite metabelian quotient for signed trinomials. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Only the elementary finite-index center argument for torsion-free groups. |
| dependency | [J18](../computations/programs/Yin_J_A0018/readme.md) | [Exact finite closure test](../computations/programs/Yin_J_A0018/main.py) on the 42 classes. |

### Decision reviewed-central-words

| Field | Value |
| --- | --- |
| date | 2026-12-25T04:23 |
| status | proved |
| reason | I accept both alternatives after checking the exact closure test, the lifted inversions and the two constant exponent obstructions against the independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The metabelian case and separation modulo the central power. |
| argument | [Argument](#argument) | Bounded relation test, inversion of commutators, sixfold relation and cancellation count. |
| dependency | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Infinite metabelian quotient for signed trinomials. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Only the elementary finite-index center argument for torsion-free groups. |
| dependency | [J18](../computations/programs/Yin_J_A0018/readme.md) | [Exact finite closure test](../computations/programs/Yin_J_A0018/main.py) on the 42 classes. |
| review | [R1821](../audits/reviews/Yin_R_A1821_v1.md#finding) | Independent inspection of both alternatives, the enumeration, all exceptions and distinctness. |
