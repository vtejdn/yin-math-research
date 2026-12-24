---
author: Yin
---

# Counting nonperiodic orbits in the language of nonzero matrix products

Two-sided extension removes transient words from a coefficient family.
When the resulting number of words grows at most linearly, its slope counts the nonperiodic orbits exactly.
The number of these orbits, allowing infinity, can be tested by finite linear algebra for rational coefficients.

I obtained the count for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The input is the family of normalized coefficients, before any substitution of group elements.

## Statement

Let \(\mathbb F\) be a subfield of \(\mathbb C\), and take \(n,q\ge1\) and matrices \(M_1,\ldots,M_q\) on \(\mathbb F^n\).
Use \(M_w=M_{i_1}\cdots M_{i_k}\) for \(w=i_1\cdots i_k\), including the empty product \(I\).
Write \(b_k\) for the number of words of length \(k\) with \(M_w\ne0\).
Let \(X\) consist of all two-sided sequences on these \(q\) letters for which every finite window has nonzero product.
Let \(a_k\) count the length \(k\) words occurring in \(X\).

There is an invariant flag \(0\subseteq K\subseteq V\subseteq\mathbb F^n\) such that all length \(n\) products vanish on \(K\) and on \(\mathbb F^n/V\).
On \(V/K\) write the induced matrices as \(D_i\).
The words with \(D_w\ne0\) are exactly the words occurring in \(X\).
In particular for \(k\ge1\),
\[
                  a_k\le b_k,\qquad b_{k+2n}\le q^{2n}a_k .          \tag{1}
\]

Suppose \(\limsup b_k^{1/k}\le1\).
Every sequence in \(X\) is periodic of period at most \(n\) outside a finite interval, with possibly different patterns on its two sides.
Let \(m\) be the number of nonperiodic orbits under the shift, possibly infinite.
Then
\[
  \begin{cases}
       a_k=mk+O(1) &\text{if }m<\infty,\\
       a_k/k\longrightarrow\infty &\text{if }m=\infty .
  \end{cases}                                                       \tag{2}
\]
For rational coefficients the growth hypothesis and then \(m\), including the infinite alternative, are decidable.
In particular \(\liminf b_k/k<2\) implies the growth hypothesis and \(m\le1\).

## Argument

### Passing to two-sided words

Take \(V=\sum_{|w|=n}\operatorname{im}M_w\).
The analogous spaces for lengths \(0,1,\ldots\) decrease and stabilize by step \(n\), since each next space is the sum of the images of the preceding one under the letters.
Hence \(V=\sum_i M_iV\).
Inside \(V\) take \(K=\bigcap_{|w|=n}\ker(M_w|_V)\).
The kernels for increasing lengths form an increasing sequence which stabilizes by step \(n\), since each next space is the intersection of the inverse images of the previous space under the letters.
This gives the flag and the asserted vanishing.
The \(D_i\) have joint kernel zero and the sum of their images is the whole quotient.
Any nonzero product there can therefore be extended on either side by one letter preserving nonvanishing.
Repeated extension on alternating sides gives a member of \(X\), since every contiguous factor of a nonzero product is nonzero.
Conversely if \(D_w=0\), then \(M_w V\subseteq K\) and every \(M_uM_wM_v\) with \(|u|=|v|=n\) vanishes.
This proves the characterization and (1), including a zero quotient.

### Isolating nonperiodic patterns

By [C1712](Yin_C_A1712_v1.md#statement) there is a flag with diagonal cycles and zero lines.
Here we use the proof of conditions 1 to 2 also over \(\mathbb F\).
In that proof the orbit spans, nonzero products, bridge count, equality of extension counts and resulting direct sum use only linear algebra and word counts over the chosen field.
No lattice argument enters those steps.

Set \(L=n^2+2\).
In any word mark the starts of the length \(L\) windows which do not occur in any two-sided periodic sequence of period at most \(n\) on the alphabet.
Two such periodic sequences agreeing on \(L-1\) consecutive letters agree everywhere, since a common period is at most \(n^2\).
Consequently a consecutive string of unmarked length \(L\) windows follows a single periodic sequence.

There are at most \(B=(n-1)L\) marks in any word with nonzero product.
Indeed a nonzero path term for that product in the flag has at most \(n-1\) steps changing diagonal block, and within each diagonal block the successive letters are forced along a cycle whenever a step is possible.
Reading the path in reverse order of action gives the same periodicity bound for the word.
Each marked window has to include a changing step.
The bound carries over to every sequence in \(X\) by considering finite intervals.
It proves eventual periodicity on both sides.
Absence of marks is equivalent in \(X\) to periodicity, since any mark on a periodic sequence would recur infinitely often.

### Counting and testing

Fix any finite list of distinct nonperiodic orbits and one representative of each.
For each representative take the interval from the beginning of its first marked window through the end of its last, enlarged by \(L\) letters on each side.
For large \(k\) there are \(k-O(1)\) windows of length \(k\) containing this interval.
They are all distinct, including across representatives.
Their marks specify the relative position of the first mark, and the unmarked contexts on either side determine the two periodic tails uniquely.
On one representative at most \(k+O(1)\) distinct windows occur since windows disjoint from the enlarged interval are in the periodic tails.
There are only finitely many periodic sequences in \(X\).
These counts give (2), using arbitrarily large finite lists for the infinite case.

For an effective bound on the diameter of the set of marks put \(J=2L+n^2\).
If two consecutive marked starts in a representative have distance at least \(J\), the letters strictly between the two whole marked windows contain at least \(n\) complete repeats of a word of length at most \(n\).
Indeed the intervening unmarked windows give a periodic string there.
Take the subword from the first marked start to the end of the second marked window and write its nonzero quotient product as \(U A^n W\) for the repeated word matrix \(A\).
There are arbitrarily large \(l\) with \(U A^l W\ne0\).
The image of \(A^n\) is stable with \(A\) invertible there, so \(A^n W\) lies in the span of \(A^l W\) for \(l\) arbitrarily far out in the sense that any tail spans it, by the characteristic polynomial on the stable image.
Replacing the \(n\) repeats by those \(l\) repeats preserves the two marked windows.
Each new word extends to a member of \(X\) by nonvanishing on the quotient.
Unbounded separations of marks force infinitely many nonperiodic orbits.

It follows that in the finite case the mark diameter is at most \(P=(B+1)J\), taking diameter zero for at most one mark.
Conversely such a bound implies only finitely many nonperiodic orbits by the periodicity on both sides and the finite alphabet.
To decide if any two marks have separation greater than \(P\), enumerate the two marked words \(u,v\) of length \(L\) and ask whether \(D_uD_wD_v\ne0\) for some \(|w|\ge d=P+1-L\).
It suffices to check \(d\le |w|\le d+n-1\).
Indeed start with the sum of the images of \(D_yD_v\) over length \(d\) words \(y\).
Enlarging this subspace by its letter images until stable takes at most \(n-1\) strict increases when nonzero.
The resulting span tests whether any image escapes \(\ker D_u\).
This gives a finite test for \(m=\infty\).

Otherwise normalize a nonperiodic representative to have its first marked start at zero.
Enumerate quotient words on \([-P-L,2P+2L]\) with nonzero product having first marked start at zero in the displayed interval.
Every extension has all its marks in \([0,P]\), since an earlier mark outside the interval would exceed the diameter bound.
There is just one such two-sided extension because of the periodic contexts, so the count is exactly \(m\).
The growth hypothesis itself has the finite test of C1712 for rational coefficients.
Finally \(b_{k+l}\le b_k b_l\) by splitting words, so any subsequence with \(b_k=O(k)\) forces \(\limsup b_k^{1/k}\le1\) by division into fixed lengths and a remainder.
Now (1) and (2) give the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-orbit-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:51 |
| status | open |
| reason | The language classification, growth slope and termination of the finite test await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided quotient, linear slope, nonperiodic orbit count and finite test. |
| argument | [Argument](#argument) | Stabilization, periodic windows, separated marks and the finite-dimensional pumping argument. |
| dependency | [C1712](Yin_C_A1712_v1.md#decision-reviewed-coefficient-cycles) | Cycle flag and growth test, with the indicated field extension of the flag argument. |

### Decision reviewed-orbit-count

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:55 |
| status | proved |
| reason | Periodic contexts determine the two-sided extensions, and the stable image of a repeated word gives a finite bound on the separation to test. I accept the slope formula and decision procedure after R1675. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided quotient, linear slope, nonperiodic orbit count and finite test. |
| argument | [Argument](#argument) | Stabilization, periodic windows, separated marks and the finite-dimensional pumping argument. |
| dependency | [C1712](Yin_C_A1712_v1.md#decision-reviewed-coefficient-cycles) | Cycle flag and growth test, with the indicated field extension of the flag argument. |
| review | [R1675](../audits/reviews/Yin_R_A1675_v1.md#finding) | Independent inspection of the full quotient, field extension, slope count, examples and finite tests. |
