---
author: Yin
---

# Two optimal circulations outside four cyclic markings

I obtained this finite argument on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It treats the remaining parity in the [cyclic row test of C1785](Yin_C_A1785_v1.md#statement).
A long enough interval of residues gives exactly two optimal circulations.
In one infinite family a different multiplier and two zero scores give the same conclusion.

## Statement

Let \(r,s\) be nonzero residues generating \(\mathbb Z/d\) with \(d\) even.
Suppose
\[
           k=\gcd(r,d)\le g=\gcd(s,d),\qquad h=d/g\text{ odd}.
\]
Take binary functions \(f,e\) on the residues, selecting arcs of shifts \(r,s\) respectively at their starting points.
They form a circulation if
\[
       (1-X^r)f+(1-X^s)e=0,\qquad (X^l f)(j)=f(j-l).
\]
Except possibly at
\[
             (d,k,g)=(6,1,2),\ (12,3,4),\ (30,5,6),\ (30,3,10),        \tag{1}
\]
we can multiply both shifts by a common unit modulo \(d\) and choose a score
\[
             \sum_j f(j)\operatorname{Re}(\gamma e^{2\pi i j/d})
\]
or the corresponding score on \(e\) such that exactly two circulations maximize the score.
They are exchanged by translating by \(d/2\) and taking both complements.

## Argument

We have \(g\) even, \(h\ge3\), \(\gcd(k,g)=1\) and \(k<g\).
Replacing either shift by its negative is harmless.
For instance changing \(r\) to \(-r\) and \(f\) to \(1-X^r f\) preserves the equation and commutes with the stated exchange.
It just changes the scored phase and sign when scoring that function.
The two shifts and their functions can also be interchanged when constructing a score.

### An interval with a unique completion

First suppose a unit multiplier gives
\[
            s=L=(d-g)/2,\qquad g\le r\le d-g .
\]
Write \(J_m\) for the indicator of \([0,m)\).
Then \(f=J_L\) has completion \(e=1-J_r\), by the identity
\[
                   (1-X^r)J_L=(1-X^L)J_r.
\]
It is unique since any two completions differ by a constant per class modulo \(g\), and \(1-J_r\) takes both values in each class.

Summing the circulation equation separately on the classes modulo \(g\) shows that the counts of \(f\) on the classes agree since \(r\) generates modulo \(g\).
In particular its size is a multiple of \(g\).
Center the scores at \((L-1)/2\), using \(\gamma=\exp(-2\pi i (L-1)/(2d))\).
For a set of size \(j\) the sum is at most \(\sin(\pi j/d)/\sin(\pi/d)\), since the top \(j\) scores are consecutive around the center and this is the modulus of their geometric sum.
Among multiples of \(g\) this bound is largest precisely at \(L,d-L\).
Both lengths are even since \(g\) is even and \(h\) odd.
For each there is exactly one centered interval of this length and it attains the bound with strict separation of included from excluded scores.
The two intervals are exchanged by the prescribed operation.
This operation preserves feasibility and the score, since translation reverses the signs and the scores sum to zero.
Thus the second interval also has a unique completion.

### Which multipliers work

Normalize \(s\) to \(L\) by a unit, possible since \(\gcd(L,d)=g\).
Indeed the required unit modulo \(h\) can be lifted by avoiding the other primes of \(d\).
Thereafter the possible values of \(r\) are exactly
\[
                 c+jh\pmod d,\qquad \gcd(c+jh,g)=1 ,
\]
where \(c\) is its residue modulo \(h\).
To see this, the multiplier must equal one modulo \(h\).
At each prime dividing \(g\) the current \(r\) and the desired one are units, and their quotient giving the change is already one modulo the part of \(h\) at that prime.
Use this quotient modulo the full prime power in \(d\), and one at all primes outside \(g\), by the Chinese remainder theorem.

Put \(m=\prod_{p\mid g,\ p\nmid h}p\), over primes, so \(m\) is even and squarefree.
The allowed \(j\) form a translate of the reduced residues modulo \(m\), since each such prime forbids exactly one class and primes of \(g\) dividing \(h\) forbid none.
Let \(B(m)\) be the largest circular gap between these residues, including the wrap around, with \(B(2)=2\).
A sufficient condition for the first construction is
\[
                            B(m)\le g(1-2/h) .                         \tag{2}
\]
Indeed the possible \(r\) have gaps at most \(h B(m)\) around the circle of length \(d\), and the closed interval \([g,d-g]\) has length \(d-2g\).

If \(g/m\ge3\), (2) follows from \(B(m)\le m\).
For \(m\ge6\), the four numbers \(1,m/2-2,m/2+2,m-1\) are units, with repetitions allowed, since \(m/2\) is odd.
Hence
\[
                        B(m)\le\max(4,m/2-3)\le2m/3.
\]
Thus \(g/m=2\) leaves only \(m=2,\ h=3\) to check, giving \(g=4\).

Suppose now that \(m=g\ge6\).
For \(h\ge5\) the displayed bound proves (2) unless \(g=6,\ h=5\), since for \(g=6\) and \(h\ge7\) the gap four suffices.
If \(h=3\) then \(3\nmid g\).
For \(g\ge14\) write \(n=g/2\) and use the integer among \((n-2)/3,(n+2)/3\) as an additional unit \(j\), together with \(g-j\).
It is odd and coprime to \(n\), since \(3j=n\pm2\).
Inserting it between \(1\) and \(n-2\) leaves both gaps at most \(2n/3\), and the middle gap four is at most \(2n/3\) as well.
This gives (2).
The remaining possibility here is \(g=10,\ h=3\).

For \((g,h)=(4,3),(6,5),(10,3)\), respectively, the following lists lie in \([g,d-g]\), are prime to \(g\), and cover every nonzero class modulo \(h\).
\[
                    (5,7),\qquad (7,11,13,19),\qquad(11,13).
\]
Thus these three cases only leave \(c=0\), when \(k=h\), exactly the last three entries in (1).

### The case of two classes

It remains to consider \(g=2\), so \(k=1\) and \(d=2h\).
If the first construction fails, after normalization and a possible sign change we have \(r=1,\ s=h-1\).
Exclude \(h=3\) as in (1).
For odd \(h\ge5\) let \(t\) be the odd one of \((h-1)/2,(h+1)/2\).
This is a unit modulo \(2h\).
Multiplying by \(t\) gives \(t,h-t\) since \(t\) is odd.
Interchange if needed, writing the new shifts as
\[
                     r=(h-1)/2,\qquad s=(h+1)/2 .
\]
In this paragraph we no longer require the initial ordering of the greatest common divisors.

Use the same centered scores for \(f\) with \(L=h-1\).
They are positive on \([0,L)\), zero at \(-1,L\) and negative otherwise.
The choice \(f=J_L\) has completion
\[
                         e=(X^{-s}+X^{-2s})J_r
\]
since \(L\equiv-2s\bmod d\).
The two intervals are disjoint because \(r<s\le d-r\).
In each class modulo \(\gcd(s,d)\), which is at most two, \(e\) takes both values.
Indeed \(r\ge2\) and when \(s\) is even the two intervals have the same counts per parity, each strictly between zero and \(h/2\).
Thus the completion is unique, as is the completion for the exchanged choice containing both zeros.

Any other optimum must use exactly one zero, hence be an interval of length \(h\).
If \(s\) is even, equal counts on the two parity classes preclude the odd length.
If \(s\) is odd, it generates modulo \(2h\) and \(r\) is even.
After translation the equation would force
\[
                        (1-X^s)e=-J_r+X^h J_r .
\]
The nonzero differences of a cyclic binary sequence must alternate in sign in the order of step \(s\).
Translation by \(h\) acts by half a turn in this order and interchanges the signs.
It shifts the \(2r\) nonzero entries by \(r\) positions in their cyclic list, which preserves alternating signs since \(r\) is even.
This contradiction proves that there are precisely two optimizers and finishes the argument.

## Current assessment

[Selected decision](#decision-reviewed-four-markings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:24 |
| status | open |
| reason | The multiplier classification and both uniqueness arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two maximizing circulations related by a complemented half turn outside four possible exceptions. |
| argument | [Argument](#argument) | Unique completion of a centered interval, a gap bound on the allowed multipliers and an alternation test at index two. |
| dependency | [C1785](Yin_C_A1785_v1.md#statement) | The remaining cyclic parity, with the finite proof here independent of that claim. |

### Decision reviewed-four-markings

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:27 |
| status | proved |
| reason | I accept the proof after checking the lifts of the multiplier, the gap argument and the two zero scores at index two. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two maximizing circulations related by a complemented half turn outside four possible exceptions. |
| argument | [Argument](#argument) | Unique completion of a centered interval, a gap bound on the allowed multipliers and an alternation test at index two. |
| dependency | [C1785](Yin_C_A1785_v1.md#statement) | The remaining cyclic parity, with the finite proof here independent of that claim. |
| review | [R1749](../audits/reviews/Yin_R_A1749_v1.md#finding) | Independent inspection of the full combinatorial classification including the Chinese remainder step and uniqueness outside the four listed cases. |
