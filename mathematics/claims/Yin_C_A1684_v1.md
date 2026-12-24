---
author: Yin
---

# Selecting a column in a spectral subspace with free generators

Suppose a positive contraction over a reduced group algebra has a spectral subspace of summed trace strictly larger than one.
Under this hypothesis one can put a column of a unitary in its support after adjoining finitely many free generators.
The initial test column is universal in each size and the two polar decompositions have uniform lower bounds.
All operations preserve real coefficients.

I developed this construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
I considered the [stable rank one theorem of Dykema, Haagerup and Rørdam](https://arxiv.org/abs/funct-an/9608001) for the completion step.
I consulted the abstract and bibliographic data only.
The polar construction below proves the required completion directly.

## Statement

Let \(G\) be a discrete group with canonical trace \(\tau\), write \(A(G)=C_r^*(G)\), and let \(\operatorname{Tr}\) denote the sum of the diagonal traces over the group von Neumann algebra.
Use \(m\ge2\) and a free group \(F\) of rank \(m(m+1)/2\).
There is a unitary \(V\in M_m(\mathbb R F)\), depending only on \(m\), with first column \(v\) such that **every** projection \(E\in M_m(LG)\) with \(\operatorname{Tr}E\ge1+\beta\), \(0<\beta\le1\), satisfies
\[
        v^*Ev\ge cI,\qquad c=\left(\sqrt{1+\beta/m}-1\right)^2       \tag{1}
\]
over \(L(G*F)\).

Suppose \(0\le h\le I\) in \(M_m(A(G))\) and \(E=\mathbf1_{[\sigma,1]}(h)\) satisfies this trace bound for some \(0<\sigma\le1\).
There is a unitary in \(M_m(A(G*F))\) whose first column has range in \(\operatorname{supp}h\).
It can be constructed from \(V,h\) by arithmetic, adjoints and two inverse square roots on positive contractions bounded below by \(\sigma^2 c^2 I\).
If \(h\) lies in the norm closure of matrices with real group ring coefficients, the unitary belongs to the corresponding real form.

## Argument

### Making all diagonal traces equal

In size \(m\), apply the following fixed conjugations to an arbitrary matrix \(E\) over \(LG\).
For a pair of coordinates first conjugate by a diagonal unitary with a single fresh free generator at the first of the two coordinates and ones elsewhere.
The two off-diagonal entries in that pair now have zero trace by the free product normal form.
Indeed the previous algebra is supported in the previous subgroup, orthogonal in trace to its translate by that letter.
Diagonal traces have not changed.
Now conjugate by a real plane rotation with squared cosine \(t\), obtaining the two diagonal traces
\[
                    tx+(1-t)y,\qquad (1-t)x+ty
\]
from the old traces \(x,y\).
In this way any prescribed sequence of pairwise averages with complementary weights is implemented exactly.

Proceed through prefixes of lengths \(k=2,\ldots,m\).
Suppose the first \(k-1\) traces all equal \(x\) and the next is \(y\).
For \(r=0,\ldots,k-2\), mix the untouched coordinate \(r+1\) with coordinate \(k\) using \(1-t=1/(k-r)\).
Just before that step the latter coordinate has trace \(x+(k-r)(y-x)/k\), so the former is set to \(x+(y-x)/k\).
At the end the last coordinate also has this trace.
The total of \(m(m-1)/2\) steps therefore gives a fixed unitary \(O\) over the real group ring with all diagonal traces of \(E'=O^* E O\) equal to \(e=\operatorname{Tr}E/m\).

### Freeness of the column projection

With \(m\) more fresh free generators let \(D=\operatorname{diag}(u_1,\ldots,u_m)\).
Write \(\xi=m^{-1/2}(1,\ldots,1)^{\mathsf T}\), \(p=\xi\xi^*\).
For \(E\) a projection, \(E'\) and \(DpD^*\) are free under \(\operatorname{Tr}/m\).

To see this consider an alternating product of \(E'-eI\) and \(D(p-m^{-1}I)D^*\) of even length.
Expansion of its trace gives cyclic words alternating entries \(a_{ij}\) of \(E'-eI\) and scalar multiples of \(u_j u_k^{-1}\) with \(j\ne k\).
Split each \(a_{ij}\) into its trace and a centered entry.
A nonzero scalar part requires \(i\ne j\).
Thus wherever an entry is replaced by a scalar, the neighboring letters \(u_i^{-1},u_j\) do not cancel.
All resulting runs of new letters are nonempty reduced words.
If every entry is replaced, the trace vanishes by this fact alone.
Otherwise the centered entries belong to the previous subgroup algebra and alternate cyclically with these nontrivial words, giving trace zero by the free product normal form.
This calculation extends from centered finite sums to centered von Neumann algebra entries one at a time by trace \(L^2\) approximation, since with all other factors fixed the trace functional is \(L^2\)-continuous.
Odd products reduce by cycling and expanding the square of a centered projection as a scalar plus a multiple of that centered projection, with length one immediate.
This suffices since the centered algebras of the two projections are spanned by those centered elements.

Take a real orthogonal matrix \(J\) with first column \(\xi\).
Then \(V=ODJ\) has first column \(v=OD\xi\) and \(Q=vv^*\) is free from \(E\).
For \(E,I-Q\) the sum of normalized traces is at least \(1+\beta/m\).
By [C1342 (6)](Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections), \(E+I-Q\ge cI\).
Compression by \(v\) proves (1).

### Completing a column in the support

Put \(B=v^*h^2v\) and \(z=hvB^{-1/2}\).
We have
\[
           I\ge B\ge\sigma^2 cI,\qquad v^*hv\ge\sigma cI.
\]
Thus \(z^*z=I\) and \(v^*z=(v^*hv)B^{-1/2}\) has inverse of norm at most \(1/(\sigma c)\).
The projection \(q=zz^*\) is under \(\operatorname{supp}h\).
With \(d=\sigma^2c^2\) one has \(QqQ\ge dQ\) and \(qQq\ge dq\).
Also \(\|(I-Q)q\|^2\le1-d\) and \(\|(I-q)Q\|^2\le1-d\).
For \(C=qQ+(I-q)(I-Q)\) the two diagonal blocks of \(C^*C\) relative to \(Q\) therefore give \(dI\le C^*C\le I\), and interchanging \(q,Q\) gives the same bounds on \(CC^*\).
The polar unitary \(W=C(C^*C)^{-1/2}\) intertwines \(Q\) and \(q\) since \(CQ=qC\) and \(C^*C\) commutes with \(Q\).
Consequently \(WV\) is as required.
The inverse square roots belong to the reduced algebra by continuous functional calculus and preserve its real form by real polynomial approximation.

## Current assessment

[Selected decision](#decision-reviewed-free-column)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:23 |
| status | open |
| reason | The simultaneous choice, freeness calculation and quantitative completion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed column free from each prescribed projection in the sense of its range projection, a uniform lower bound for compression, and unitary completion inside the support of a positive contraction. |
| argument | [Argument](#argument) | Equalize diagonal traces by a fixed sequence of rotations and free letters, use the lower bound for a sum of free projections and compute the gaps for the two polar decompositions. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) for the bottom of a sum of free projections. |

### Decision reviewed-free-column

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:28 |
| status | proved |
| reason | I accept the proof after checking the simultaneous choice of rotations, the reduced words and both polar gaps. The last polar unitary is [Kato's formula as recorded by Simon](../audits/literature/Sim17/readme.md#yin), as identified in R1644. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed column free from each prescribed projection in the sense of its range projection, a uniform lower bound for compression, and unitary completion inside the support of a positive contraction. |
| argument | [Argument](#argument) | Equalize diagonal traces by a fixed sequence of rotations and free letters, use the lower bound for a sum of free projections and compute the gaps for the two polar decompositions. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) for the bottom of a sum of free projections. |
| review | [R1644](../audits/reviews/Yin_R_A1644_v1.md#finding) | Full inspection including the absolute gaps, the free projection input and attribution of the formula for nearby projections. |
