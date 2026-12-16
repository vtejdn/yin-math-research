---
author: Yin
---

# Linear precision from a polynomial constraint on sums of finite sets

<a id="statement"></a>
## A small width in one set

Fix integers \(d,D\ge1\) and \(m\ge d(D-1)+1\) with \(m\ge D\).
For \(1\le p\le m\) take a nonempty finite set \(S_p\subset\mathbb C^d\).
A point of the grid of sums is
\[
                           x=x_0+\sum_{p=1}^m x_p,\qquad x_p\in S_p ,
\]
with fixed \(x_0\in\mathbb C^d\).
Let \(f\) be any nonzero complex polynomial of degree at most \(D\).
Suppose at every such point
\[
                         |f(x)|\le\epsilon\,\|df(x)\|,\qquad
                                              \epsilon\ge0 .           \tag{1}
\]
Here the differential is complex linear and uses the Euclidean operator norm.
Then for some \(p\) there is a complex linear functional \(a\) of norm one with
\[
                     \max_{v,w\in S_p}|a(v-w)|
                                              \le C_{d,D}\epsilon .    \tag{2}
\]
The estimate does not involve any bound on the sizes of the sets, their diameters, the coefficients of \(f\), or the conditioning of any interpolation matrix.

In particular take \(d=r^2\) with the Hilbert–Schmidt norm on \(r\)-square matrices, \(D=r\), and assume instead that every sum has least singular value at most \(\epsilon\).
Then (2) holds with \(C_{r^2,r}\).
Indeed use the determinant.
At an invertible sum its differential has norm \(|\det x|\|x^{-1}\|_{\rm HS}\), and (1) is automatic at a singular sum.
This retains the full exponent in a [marked star](Yin_C_F0442_v1.md#statement) test for the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
One can take many alternatives in just one set without asking for sums containing two alternatives from that set.

<a id="proof"></a>
## Disjoint bases for repeated differences

If any \(S_p-S_p\) fails to span, an annihilator gives (2).
Assume all these difference sets span.
Choose a grid point \(x\) maximizing \(|f(x)|\), fixing one representation by the \(x_p\), and put \(M=|f(x)|\).
Use the steps \(v\in S_p-x_p\), retaining their set indices.
Then \(M>0\).
In fact if \(M=0\), take \(k=\deg f\).
A nonzero constant is impossible.
For \(k\ge1\), the mixed difference at \(x\) using one step from each of any \(k\) distinct indices is zero and equals \(d^k f(x)\) on those steps by Taylor expansion.
All the step sets span and the differential is multilinear, so \(d^k f(x)=0\), contradicting the degree.

Choose \(D-1\) successive bases of \(d\) steps as follows, with the empty sequence for \(D=1\).
At each stage use distinct remaining indices and maximize the absolute determinant among choices using one step per selected index.
There are enough remaining indices, and a nonsingular choice exists since every one of the step sets spans.
Remove all indices used in the basis before making the next choice.
Any step from a later remaining index has coordinates of absolute value at most one in that basis.
Indeed replacement of any one basis vector by this step still uses distinct available indices at the stage in question, so this is Cramer's rule and maximality.

For \(1\le l\le D\) we claim
\[
                |d^l f(x)[v_1,\ldots,v_l]|\le C_{d,D,l}M              \tag{3}
\]
on steps from distinct indices still available after removing the first \(D-l\) bases.
Prove it in decreasing order of \(l\).
The mixed difference on those steps is bounded by \(2^l M\) because all the points involved belong to the grid.
Expanding the difference gives
\[
       \sum_{\substack{b_1,\ldots,b_l\ge1\\ h=\sum b_i\le D}}
         \frac{d^h f(x)[v_1^{[b_1]},\ldots,v_l^{[b_l]}]}
                                     {b_1!\cdots b_l!},
\]
where the bracketed powers denote repetitions of arguments.
The term for \(h=l\) is the left differential in (3).
This proves (3) when \(l=D\).
In any term with \(h>l\) retain one copy of each step.
Expand the remaining \(h-l\) copies using, one per copy, the bases numbered \(D-h+1,\ldots,D-l\).
All expansion coefficients have modulus at most one.
In each resulting term all \(h\) indices are distinct and available after the first \(D-h\) bases.
The bound at \(h\) applies, with at most \(d^{h-l}\) terms.
Summing proves (3) by induction.

If \(\epsilon=0\) the positive maximum is impossible, so the nonspanning case already covered is forced.
Otherwise \(df(x)\ne0\).
Take \(a=df(x)/\|df(x)\|\), and any one index remaining after the \(D-1\) bases.
By (3) at \(l=1\) and (1), \(|a(v)|\le C_{d,D,1}\epsilon\) for every step from that index.
Subtracting steps gives (2).

## Current assessment

[Selected decision](#decision-grid-reviewed)

## Assessment history

### Decision grid-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:21 |
| status | open |
| reason | Disjoint bases replace repeated increments without loss from small determinants. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Width of one set](#statement) | All finite sets and the square singular value consequence. |
| argument | [Mixed differences](#proof) | All cases including zero maximum and arbitrarily ill-conditioned steps. |
| dependency | [Marked star](Yin_C_F0442_v1.md#statement) | Related binary grid application only. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope only. |

### Decision grid-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:25 |
| status | proved |
| reason | Choosing a basis from distinct sets at each stage controls all repeated arguments in the difference formulas. Independent inspection confirmed the linear width and the determinant application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Width of one set](#statement) | All finite sets and the square singular value consequence. |
| argument | [Mixed differences](#proof) | All cases including zero maximum and arbitrarily ill-conditioned steps. |
| dependency | [Marked star](Yin_C_F0442_v1.md#statement) | Related binary grid application only. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope only. |
| review | [Independent review](../audits/reviews/Yin_R_F0500_v1.md#finding) | Complete deterministic statement, with no claim that a particular set is selected. |
