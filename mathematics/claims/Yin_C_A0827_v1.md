---
author: Yin
---

# Repetition in a column part forced by counting quotients of triples

In the unequal pair case of [A0002](../tasks/Yin_T_A0002_v2.md#contract), transporting directions in [C826](Yin_C_A0826_v1.md#statement) leaves a possible family of triangles.
We compare the number of double row edges with the overlap of two triples under left translation.
The two upper bounds, within a triple and between different triples, cannot both be attained.

## Statement

In a torsion-free amenable group consider a normalized inclusion-minimal complex zero product with every product occurring twice.
Suppose \(\mu_A+\mu_B=0\) in [C795](Yin_C_A0795_v1.md#statement), the sizes are \(m<n\), and every pair of distinct rows occurs on mates.
Use the directions of [C801](Yin_C_A0801_v1.md#statement).
Then in some column part two distinct columns have equal \(D\) directions.
In particular \(t=n-m\ge4\).
The conclusion holds for every choice of the action and directions satisfying the conditions used in C826.
No global minimum of the support sizes is required.

## Argument

### The multiplicity of a row pair

Suppose that in every part the \(D\) values are distinct.
By [C826](Yin_C_A0826_v1.md#statement), \(n=3t,\ m=2t,\ t=3b\) for an integer \(b\ge2\).
There are \(t\) values of \(X\), with two rows each.
There are \(b\) triangles \(C\) of colors \(s\) of \(Y\).
For each \(C\) write \(T_C\) for the triple of \(D\) values assigned to that triangle, so the \(T_C\) partition the \(t\) values of \(D\).
By [C826, (6)](Yin_C_A0826_v1.md#the-induced-graph-on-colors) the column labels are precisely
\[
                  b_{s,d}=u_s^{-1}q_d
                  \qquad(s\in C,\ d\in T_C)
\]
over all triangles, with \(Y=s,\ D=d\).
Write \(Q_C=\{q_d:d\in T_C\}\).
The three elements of each \(Q_C\) are distinct.
For each \(d\), its three columns occupy different parts.

Let \(r_{ih}\) count the cells in row \(i\) whose mate is in row \(h\).
For each row \(i\) and each \(X\) value \(z\ne X_i\), exactly three cells have mate row of color \(z\), namely the cells at the columns with
\[
                             s=U_i^{-1}z,\qquad U_i=\rho(a_i).
\]
This is [C826, (4) and the mate identity](Yin_C_A0826_v1.md#counting-in-a-fixed-direction).
Since both rows of color \(z\) occur, one has multiplicity two and the other one.
Thus the number of **ordered** pairs of mated cells with distinct row colors and with \(r_{ih}=2\) is
\[
                                  2m(t-1)=4t(t-1).                              \tag{1}
\]
Their column directions \(d,e\) are distinct by [C826, (2)](Yin_C_A0826_v1.md#counting-in-a-fixed-direction), which also gives the converse for any mate pair with \(d\ne e\).

For triangles \(C,E\), possibly equal, put
\[
   M_{CE}(g)=\#\{(d,e)\in T_C\times T_E:q_d q_e^{-1}=g\}.
\]
Fix \(d\in T_C,\ e\in T_E,\ d\ne e\).
There are six ordered choices \(s\in C,\ s'\in E\) for which the columns \((s,d),(s',e)\) are in different parts.
Each choice gives exactly one ordered mate pair, say in rows \(i,h\), by [C818](Yin_C_A0818_v1.md#statement).
Then
\[
           a_i u_s^{-1}q_d=a_h u_{s'}^{-1}q_e,\qquad
                           r_{ih}=M_{CE}(q_d q_e^{-1}).                          \tag{2}
\]
Indeed every mate pair on these ordered rows must use the same \(s=U_i^{-1}X_h,\ s'=U_h^{-1}X_i\).
Conversely every representation of that quotient gives an equality on the same rows with those same two colors.
The cells are different since \(i\ne h\), and each product occurs exactly twice, so these are all mate pairs.
This proves (2), even without imposing a part condition on the representations on its right.

In particular \(M_{CE}(q_d q_e^{-1})\le2\) for \(d\ne e\).
Let \(N_{CE}\) count the ordered pairs \((d,e)\in T_C\times T_E\) with \(d\ne e\) and \(M_{CE}(q_d q_e^{-1})=2\).
Counting (1) by the six choices per such pair gives
\[
                   \sum_{C,E}N_{CE}=\frac{2t(t-1)}3=6b^2-2b.                    \tag{3}
\]

### Overlaps of two triples

Call a triple a progression if it has the form \(\{q,qg,qg^2\}\) for \(g\ne1\).
For a triple \(Q_C\) let
\[
      f_C(h)=\#\{(d,d')\in T_C^2:q_d^{-1}q_{d'}=h\}\qquad(h\ne1).
\]
It has sum six.
If some value is at least two, right multiplication by \(h\) sends two elements of the triple into the triple.
There is no directed cycle by torsion-freeness and all indegrees and outdegrees are at most one.
Therefore these two arrows form a path, giving a progression with step \(h\).
For a progression with step \(g\) the values of \(f_C\) are two at \(g^{\pm1}\), one at \(g^{\pm2}\) and zero otherwise.

Within a single triple \(N_{CC}\) is zero unless the triple is a progression.
Indeed two different representations of a nonidentity quotient \(q_d q_e^{-1}=q_{d'}q_{e'}^{-1}\) give
\[
                           q_d^{-1}q_{d'}=q_e^{-1}q_{e'}\ne1 ,
\]
with \(d\ne e\).
For a progression the left quotients are conjugates by \(q\) of the step powers, so \(N_{CC}=4\).

For \(C\ne E\) the bound \(M_{CE}\le2\) holds for every quotient.
Counting an ordered representation together with a different representation of the same quotient as above gives
\[
                             N_{CE}=\sum_{h\ne1} f_C(h) f_E(h).                  \tag{4}
\]
In fact an ordered representation has exactly one other choice when its multiplicity is two and none otherwise.
If either triple is not a progression, (4) is at most six.

If both are progressions, write their steps \(g,h\).
They cannot agree up to inversion since the triples would be left translates of each other, giving a quotient of multiplicity three.
Among the two inverse pairs \(\{g,g^{-1}\},\{g^2,g^{-2}\}\) and the analogous two for \(h\), there can be at most one common pair.
Otherwise \(g=h^{\pm2}\) and \(h=g^{\pm2}\), contradicting infinite order.
A common pair thus contributes at most four to (4), since the two steps cannot agree up to inversion.
This reasoning does not assume uniqueness of square roots.

Consequently the sum in (3) is at most \(4b+6b(b-1)=6b^2-2b\).
Equality requires every triple to be a progression and every ordered pair of different triples to contribute six.
The latter contributions would then be at most four, impossible since \(b\ge2\).
This proves the repetition assertion.
The lower bound on \(t\) follows also from [C826](Yin_C_A0826_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-triple-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:35 |
| status | open |
| reason | The quotient multiplicity identity and the two overlap counts await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Forced repetition in a column part and the lower bound on its size. |
| argument | [Argument](#argument) | The ordered mate count, the equality of multiplicities, the triple estimates and their incompatible equality cases. |
| dependency | [C826](Yin_C_A0826_v1.md#decision-reviewed-transported-direction) | The triangle structure, lower bound on the number of triangles, factorization of column labels and direction identities. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | One mate per cross pair of columns. |
| dependency | [C801](Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | The direction lists at equality. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | The two centered maxima at equality. |

### Decision reviewed-triple-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-16T19:39 |
| status | proved |
| reason | The ordered cell pairs count all representations of each quotient. Equality would require every triple to be a progression while distinct progressions would have too few common steps. The independent review verifies the count including shared elements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Forced repetition in a column part and the lower bound on its size. |
| argument | [Argument](#argument) | The ordered mate count, the equality of multiplicities, the triple estimates and their incompatible equality cases. |
| dependency | [C826](Yin_C_A0826_v1.md#decision-reviewed-transported-direction) | The triangle structure, lower bound on the number of triangles, factorization of column labels and direction identities. |
| dependency | [C818](Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) | One mate per cross pair of columns. |
| dependency | [C801](Yin_C_A0801_v1.md#decision-reviewed-affine-descent) | The direction lists at equality. |
| dependency | [C795](Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) | The two centered maxima at equality. |
| review | [R781](../audits/reviews/Yin_R_A0781_v1.md#finding) | Entire statement and argument including the ordered quotient counts, the bounds for progression triples and the source scope. |
