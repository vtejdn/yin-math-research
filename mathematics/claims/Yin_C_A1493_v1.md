---
author: Yin
---
# Optimal permutations for cyclic characters when no pair difference generates

I developed this argument on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In the [cyclic test of C1492](Yin_C_A1492_v1.md#statement) one can retain exactly the edges belonging to optimal permutations.
If no pair difference generates the cyclic image, a single permutation always suffices for a suitable choice of scores.
This includes the exceptional marking in order thirty where the three-interval construction is unnecessary.

## Statement

Use a torsion-free \(G=\langle x,y\rangle\), \(t_0=1,t_1=x,t_2=y\) distinct, and \(T=\sum_{i=0}^2 a_i t_i\) with all three complex coefficients nonzero.
Let \(q:G\to\mathbb Z/d\) be onto, with all three residues distinct.
Write \(\lambda(g)=e^{2\pi i q(g)/d}\).
Assume (2) of [C1492](Yin_C_A1492_v1.md#statement) for a normal \(N\le\ker q\) with \(G/N\) finite abelian.
We may change \(q\) by a unit multiple as there.
All ordinary logarithms \(\ell\) count a nonzero kernel as \(-\infty\), using the regular trace summed on matrix diagonals.

In the \(d\)-square matrix induced over \(H=\ker q\), give the edge in column \(j\) going to \(j+q(t_i)\) the score
\[
                       w_{ij}=\operatorname{Re}(v_i e^{2\pi i j/d})
\]
for arbitrary \(v_i\in\mathbb C\).
Retain only those edges occurring in some perfect matching of maximum total score, obtaining \(B\).
Then
\[
                         d\,\ell_G(T)\ \ge\ \ell_H(B).                  \tag{1}
\]
If a unique perfect matching maximizes the score, with \(m_i\) uses of label \(t_i\), this gives
\[
           \ell_G(T)\ \ge\ \frac{1}{d}\sum_i m_i\log|a_i|
                        \ \ge\ \log\min_i |a_i| .                     \tag{2}
\]

When **no difference** between the three residues generates \(\mathbb Z/d\), there is a choice of unit multiple and scores giving this uniqueness.

## Argument

### Retaining the union of the optimal matchings

Fix an optimal matching and temporarily index rows by their matched columns.
Use \(W_{kj}\) for the score at row \(k\), column \(j\) in these indices, only on existing edges.
In the directed graph with arrows \(j\to k\), give such an arrow length \(W_{kj}-W_{jj}\).
Every simple directed cycle has nonpositive total length by changing the matching along it.
A cycle of length sum zero uses only edges of optimal matchings.
Increase the lengths of arrows outside their union by a common small positive number, keeping every simple cycle nonpositive, possible by finiteness.
The maximum length \(p_k\) of a path ending at \(k\) from any vertex is finite, including paths of no edges, since repeated cycles can be removed.
Then
\[
                        W_{kj}-p_k\le W_{jj}-p_j
\]
with strict inequality outside the union.
Every optimal matching uses equality throughout by summation.

Subtract \(p_k\) from the row level of type \(k\) in the [score realization of C1492](Yin_C_A1492_v1.md#realizing-prescribed-scores), again taking the column level to be the maximum of the incident row levels.
Right translation by \(H\) still shifts levels by a common amount.
The [equal-level inequality of C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) thus retains precisely the stated edges.
As in C1492, subtract \(d\log t\) in the comparison with \(\log(1+tT^*T)\) and take the limit to obtain (1).
For a unique matching the retained permutation gives (2).

### Finding a unit multiplier

Translating the three residues together just permutes the rows, so this is allowed for the combinatorial construction.
At odd order, [the interval proof of C1492](Yin_C_A1492_v1.md#the-three-intervals) gives a unique matching by strict comparisons.
Suppose \(d\) is even and none of the differences generates.
The three greatest common divisors with \(d\) are pairwise coprime since the residues generate.
Exactly one is even, and the two odd ones are at least three.
Choose the larger odd one \(g\ge5\), and set \(o=d/g\).
Then \(o\) is even and divisible by the other odd one, so \(o\ge6\).
After translation write the residues as \(0,g u,b\), where \((u,o)=1\) and \((b,g)=1\).

Write \(\epsilon=1\) if \(4\mid o\) and \(\epsilon=2\) otherwise.
The integer \(o/2-\epsilon\) is a unit modulo \(o\).
Choose \(h_0u\equiv o/2-\epsilon\bmod o\).
The second residue after multiplication by \(h=h_0+o j\) is \(d/2-\epsilon g\).
It suffices to send \(b\) into \((d/2,d-\epsilon g)\) with \(h\) a unit.
Then all gaps are at most \(d/2\), so the three intervals give the required unique matching.

As in [the count in C1492](Yin_C_A1492_v1.md#rotating-the-residues-by-units-at-odd-order), the possible \(hb\) lie at spacing \(o\).
The interval has length \(L=g(1/2-\epsilon/o)\) in these steps and contains at least \(\lfloor L\rfloor\) consecutive indices since \(L\) is nonintegral by \((o/2-\epsilon,o)=1\) and \(g\) odd.
We must avoid one index class at each of the \(l\) primes dividing \(g\) but not \(o\).

For \(l\ge3\), inclusion-exclusion leaves at least
\[
           \lfloor L\rfloor\prod_p(1-1/p)-(2^l-1)>0 .
\]
Indeed \(L\ge g/6\) and \(g\prod_p(1-1/p)\ge2\cdot4\cdot6^{l-2}\) since the primes are distinct and odd.
For \(l=2\), three consecutive indices suffice, since each prime can exclude at most one.
Here \(g\ge15\), and if \(o=6\) then \(g\ge35\) since three is excluded from the primes.
Otherwise \(o\ge10\) and \(L\ge3g/10\), also sufficient.

For \(l\le1\) two consecutive indices suffice.
When \(o=6\) this leaves only \(g=5,7,11\) to check.
For \(o\ge10\) we need only consider \(g=5\), in which case the other odd divisor is three and \(6\mid o\).
Here \(L>2\) for \(o=12\) and \(o\ge24\), leaving \(o=18\).

### The small markings

Choose the origin from the pair with difference \(g u\) so that \(b\) has the other odd divisor as its greatest common divisor with \(d\).
If \(o=6\) this divisor is three.
We can send \(g u\) to \(5g\) and \(b\) to any \(3v\) with \(v\) a unit modulo \(2g\).
The two conditions on the multiplier are unit congruences modulo \(6\) and \(2g\), compatible by parity.
For \(g=7,11\) use \(3v=15,27\), respectively.
Both give gaps at most half the order.

If \(g=5,o=18\), send \(g u\) to \(35\), fixing the multiplier modulo \(18\).
The resulting \(hb\) modulo \(18\) is \(3\) or \(15\), since \((b,90)=3\).
Prescribe the value \(57\) or \(51\), respectively, modulo \(90\).
After division by three this gives a unit congruence on \(h\) modulo \(30\) compatible modulo six with the first one.
The three gaps are at most \(45\).

Finally if \(g=5,o=6\), take \(3v=9\).
From \(0,9,25\) subtract \(25\) and multiply by the unit \(13\) to obtain the set \(0,2,5\) modulo \(30\).
Give shift two score \(\sin(2\pi(j+1/2)/30)\), and give the other shifts zero.
To attain the sum of all positive scores one must use shift two precisely on columns \(0,\ldots,14\), occupying rows \(2,\ldots,16\).
Columns \(15,16\) must then use shift five, forcing \(20,21\) and then \(25,26\) to use it too.
Rows \(17,18,19\) force the identity on the same columns and then on the two successive triples obtained by adding five each time.
These assignments occupy all rows once, proving existence and uniqueness.

## Current assessment

[Selected decision](#decision-reviewed-optimal-permutations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:36 |
| status | open |
| reason | The optimality comparison and the no-generator arithmetic await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic comparison with all optimal edges and a unique maximizing permutation if no difference generates the cyclic image. |
| argument | [Argument](#argument) | Use row potentials to retain exactly optimal edges, then a cyclic gap count and explicit exceptional permutations. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Simultaneous eigencharacter, unit multiples, arbitrary score realization, trace, odd case and the three intervals. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Comparison after retaining edges joining sites at equal levels. |

### Decision reviewed-optimal-permutations

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:40 |
| status | proved |
| reason | I accept the proof. Perturbing the unused edges retains the whole optimal union. The arithmetic covers all non-generating differences, including the forced completion at order thirty. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic comparison with all optimal edges and a unique maximizing permutation if no difference generates the cyclic image. |
| argument | [Argument](#argument) | Use row potentials to retain exactly optimal edges, then a cyclic gap count and explicit exceptional permutations. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Simultaneous eigencharacter, unit multiples, arbitrary score realization, trace, odd case and the three intervals. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Comparison after retaining edges joining sites at equal levels. |
| review | [R1452](../audits/reviews/Yin_R_A1452_v1.md#finding) | Independent inspection of both inequalities, the unit count, all small markings and the cited comparisons. |
