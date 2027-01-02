---
author: Yin
---

# The distance from a flat point to a specified level and two proposed lower estimates

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I investigated on 2 January 2027 UTC how small a region of very small positive singular values can be forced by a flat zero in the circle function of C3063.
I need a bound at a fixed level without changing the level by a power.
The appropriate distance is obtained by truncating all the reciprocal derivative ratios at a single height.

## Statement

### Distances

Take a [weight sequence](../audits/literature/Rai22/Yin_U001.md#weight-classes) \(M\), so \(M_0=1\), \(\mu_j=M_j/M_{j-1}\ge1\) is nondecreasing for \(j\ge1\) and \(M_j^{1/j}\to\infty\).
Put \(a_j=1/\mu_j\) and assume \(\sum_{j\ge1}a_j<\infty\).
For \(t>0\) define \(s=s(t)\in(0,a_1)\) and \(W_M(t)\) by
\[
        \sum_{j\ge1}\log^+(a_j/s)=t,\qquad
        W_M(t)=\sum_{j\ge1}\min(a_j,s),                               \tag{1}
\]
where \(\log^+u=\max(0,\log u)\).
The solution is unique, \(W_M(t)\downarrow0\), and \(W_M(t+c)/W_M(t)\to1\) for each fixed real \(c\).

Suppose \(f\) is smooth on \([0,x]\) with \(x>0\),
\[
             \|f^{(j)}\|_\infty\le M_j,\qquad f^{(j)}(0)=0
                                      \qquad(j\ge0).
\]
Then
\[
                |f(x)|\ge e^{-t}\quad\Longrightarrow\quad
                    x\ge W_M(t)/(1+3e).                               \tag{2}
\]
Conversely, there is **one** nondecreasing smooth \(S\) on the real line with the same bounds on that whole line, zero on the negative half-line, positive on the positive half-line, and equal to one beyond \(2\sum a_j\), such that
\[
                         S(2W_M(t))\ge e^{-t}\qquad(t>0).              \tag{3}
\]
In particular these are two-sided bounds up to absolute factors on the distance needed to reach the given level, also on the unit interval for large \(t\).
No regularity of \(M_j/j!\) is required for (1)–(3).

### The interval extremum

Take \(J_M(x)\) to be the supremum of \(|f(x)|\) under the same derivative and zero jet conditions on \([0,1]\).
With \(m_j=M_j/j!\) write
\[
        H_0(y)=\sup_{j\ge0}\frac{1}{m_j y^{j+1}},\qquad
        H(y)=\sum_{j\ge0}\frac{1}{m_j y^{j+1}}\qquad(y>0).
\]
There is a single sequence regular in the sense of [Gai18, p. 978](../literature/pdf/Gai18--en.pdf#page=21) and [Gai23, p. 33](../literature/pdf/Gai23--en.pdf#page=3), with both bilogarithmic integrals finite, for which along one sequence \(x\downarrow0\)
\[
                 J_M(x) H(c x)\longrightarrow0
                             \qquad\text{for every fixed }c>0 .         \tag{4}
\]
Thus the lower bounds of [Gai18, Theorem 3](../literature/pdf/Gai18--en.pdf#page=22) and [Gai23, Theorems 3.2 and 3.3](../literature/pdf/Gai23--ru.pdf#page=9) fail under the printed hypotheses.
This includes the [English statement of Theorem 3.3](../literature/pdf/Gai23--en.pdf#page=9).
The conclusion concerns the normalized interval supremum, independent of any problem on the entire real line.

For the same sequence, the following bound used in the proof of Gai23, Theorem 3.3, fails already on polynomials in \(1/z\) with zero constant term.
There is no uniform \(C\) such that
\[
 \sup_{\operatorname{Im}z\ne0}\frac{|P(z)|}{H_0(|\operatorname{Im}z|)}
        \le1
   \quad\Longrightarrow\quad
                |P(x)|\le C H_0(x)\qquad(0<x\le1).                    \tag{5}
\]
Every such polynomial has an individual radial bound by a finite multiple of \(H_0(|z|)\).

These objections do not address all the estimates in either paper.
In particular the upper bound \(J_M(x)\le 1/(xH_0(x))\) of Gai23, Theorem 3.3, holds by Taylor's formula.

## Argument

### Combining Taylor's formula with the cost of crossing levels

The sum of logarithms in (1) is locally finite for \(s>0\), continuous, strictly decreasing on \((0,a_1)\) and has range \((0,\infty)\) there.
At its solution write \(n=n(t)=\#\{j:a_j>s\}\ge1\).
Then
\[
           e^{-t}=M_n s^n,\qquad
           W_M(t)=n s+\sum_{j>n}a_j.                                  \tag{6}
\]
As \(t\to\infty\), \(s\to0\) and \(n\to\infty\), so the assertion on \(W_M(t)\to0\) follows by summability.
For \(c\ge0\), the first \(n\) summands already give \(n\log(s(t)/s(t+c))\le c\).
Every term of \(W_M(t+c)\) is therefore at least \(e^{-c/n}\) times its value at \(t\), and at most that value.
This proves the shift assertion, including negative shifts by reversing the comparison.

We use the weak form of Bang's comparison as proved in [C1189](Yin_C_A1189_v1.md#from-derivative-bounds-to-a-size-estimate), based on [NSV04, Lemma 2.1 and Corollary 2.3](../literature/pdf/NSV04--arxiv-v2.pdf#page=6).
For clarity, put
\[
                   B(y)=\sup_{j\ge0}\frac{|f^{(j)}(y)|}{e^j M_j}.
\]
It is continuous by the uniform tail bound, with \(B(0)=0\).
For \(q\ge1\) and both points in the interval,
\[
                 B(y+h)\le\max(B(y),e^{-q})\,e^{e|h|/a_q}.            \tag{7}
\]
Indeed in Taylor's formula at order \(j<q\), each coefficient through order \(q-j-1\) after normalization is bounded by \(B(y)(e/a_q)^i/i!\) at order \(i\), since \(M_{j+i}/M_j\le a_q^{-i}\).
The integral remainder has this bound at order \(q-j\) with \(e^{-q}\) in place of \(B(y)\).
At \(j\ge q\) use the derivative bounds directly.
Thus if \(B\) reaches \(e^{-N}\), the interval length is at least \(\sum_{q>N}a_q/e\), by the distances between first occurrences of successive levels \(e^{-q},e^{1-q}\).
Take finite sums first.

Suppose \(|f(x)|\ge e^{-t}\).
Taylor's formula at zero through order \(n-1\) and (6) imply
\[
       \sup_{0\le y\le x}\frac{|f^{(n)}(y)|}{M_n}
                   \ge n!(s/x)^n\ge (n s/(e x))^n .
\]
In particular \(v=x/(n s)\ge1/e\).
The key is to apply (7) to the level thereby reached by the **normalized derivative**, which can be much larger than the original value.
Indeed \(\max B\ge (e^2 v)^{-n}\), so take
\[
                  N=\lceil n(2+\log v)\rceil\ge n .
\]
Then \(\sum_{q>N}a_q\le e x\), and
\[
        W_M(t)\le N s+ e x
               \le (n(1+v)+1)s+e x
               \le (1+3e)x ,
\]
where \(\log v\le v-1\) and \(s\le n s\le e x\).
This proves (2).

### A single function attaining all the levels up to a change of distance

Apply [Rai22, Lemma 3.3](../literature/pdf/Rai22--arxiv-v2.pdf#page=12) to the lengths \(a_1,a_2,\ldots\), shifting the first index from zero to one.
The [interval density](../audits/literature/Rai22/Yin_U001.md#interval-density) \(g\) is the uniform limit of the densities of finite sums of independent variables uniform on \((0,a_j)\).
For \(k\ge1\),
\[
                 \|g^{(k-1)}\|_\infty\le 2^{k-1}M_k .
\]
Put \(S(x)=\int_{-\infty}^{x/2}g(y)\,dy\).
Then \(0\le S\le1\) and \(\|S^{(k)}\|_\infty\le M_k/2\) for \(k\ge1\).
Support and smoothness give the two constant regions and the zero jet at zero.
For each finite sum with at least \(n(t)\) terms, the probability of all the first \(n(t)\) terms being at most \(s(t)\) is exactly \(\prod_{j\le n}s/a_j=e^{-t}\).
On that event the sum is at most \(W_M(t)\) by (6).
Pass to the limit under the integral using uniform convergence and common compact support to obtain (3).
Since \(W_M(t)\) tends to zero, monotonicity gives \(S(x)>0\) for every \(x>0\).

### A regular sequence with long constant intervals of ratios

Define \(r_1=r_2=1\).
Starting at \(m=2\), set \(r_j=e^m\) for \(m<j\le m^4\), replace \(m\) by \(m^4\), and continue indefinitely.
Use
\[
             m_0=1,\quad m_j=\prod_{k=1}^j r_k,\quad M_j=j! m_j .
\]
Here the integer \(m\) without a subscript denotes the left endpoint of one block.
The \(r_j\) increase weakly to infinity, giving log-convexity of \(m_j\) and \(m_j^{1/j}\to\infty\).
For \(j\ge1\), \(r_{j+1}^{1/j}\le e\), proving the other regularity condition.
Also \(\mu_j=j r_j\), \(L=\sup j/\mu_j=1\) and
\[
                \sum_{j\ge1}\frac{1}{j r_j}
                        \le\sum_{j\ge1}\frac1{r_j}<\infty
\]
since the block sums on the right are bounded by \(m^4e^{-m}\).

In fact \(\log H\) and \(\log H_0\) themselves are integrable near zero.
For \(0<y\le1\),
\[
        \log H_0(y)=\log(1/y)+\sum_{j\ge1}\log^+(1/(r_j y)),
             \qquad H_0(y)\le H(y)\le H_0(y/2).                        \tag{8}
\]
The product of consecutive ratios \(1/(r_j y)\) reaches its maximum by taking all the factors greater than one, proving the first identity.
For the last inequality bound each term by \(2^{-j-1} H_0(y/2)\).
The integral of each positive part is \(1/r_j\).
This proves the assertion and both bilogarithmic conditions, since \(\log\log u\le\log u\) for \(u\ge e\).
The defining endpoints with value \(e\) exist since both functions are continuous and strictly decreasing from infinity to zero, by locally uniform convergence of the series and decay of its terms with increasing \(y\).

On successive blocks put \(x=e^{-m}\sqrt{\log m}\) and \(t=m^3\).
If some normalized \(f\) had \(|f(x)|\ge e^{-t}\), even the order zero term of \(B\) would give by (7)
\[
                 x\ge e^{-1}\sum_{j>m^3} a_j
                   \ge e^{-1-m}\sum_{m^3<j\le m^4}\frac1j .
\]
The last harmonic sum is at least \(\log((m^4+1)/(m^3+1))\), contradicting the chosen \(x\) for large \(m\).
Thus \(J_M(x)\le e^{-m^3}\).
For each fixed \(c>0\) we eventually have \(c x/2>e^{-m}\).
In (8) at \(y=c x/2\) at most the first \(m\) positive parts contribute and each is at most \(\log(2/(c x))\).
Hence \(\log H(c x)\le (m+1)\log(2/(c x))=O_c(m^2)\).
This proves (4).

The [2018 lower estimate](../audits/literature/Gai18/Yin_U001.md#theorem-3-and-the-invocation-of-lemma-2) and the [2023 estimates](../audits/literature/Gai23/Yin_U001.md#two-lower-estimates) use fixed multiples of \(1/H(x/2)\) or \(1/H_0(x)\), and \(H_0(x)\le H(x)\).
Condition (4) contradicts all three.
It also contradicts the asserted construction for a general regular sequence on p. 978 of Gai18 by the rescaling there.
This argument uses the one-endpoint supremum, so the extra endpoint imposed on some test functions in Gai23 cannot save the lower estimates.

### Explicit polynomials for the normality step

For a block as above take
\[
                   P_m(z)=\frac12\sum_{j=m}^{m^4}
                                          \frac1{m_j z^{j+1}} .
\]
The triangle inequality gives an individual radial constant at most \((m^4-m+1)/2\).
At \(x=e^{-m}\), all displayed terms before the factor \(1/2\) equal \(H_0(x)\), since the consecutive ratios on the block are one and those earlier are at least one.
Thus even on positive reals the necessary constants tend to infinity.

On the other hand, let \(z=R e^{i\theta}\), \(y=|\operatorname{Im} z|>0\) and \(w=y/R=|\sin\theta|\).
The positive amplitudes \(1/(m_j R^{j+1})\) are monotone on the selected block since their ratio is constant.
They are all at most \(w H_0(y)\), by comparison term by term with \(w^{j+1} H_0(y)\).
For each positive height the indices whose amplitudes exceed it form an interval or the empty set.
On each such interval the modulus of the sum of the phases is at most \(1/|\sin(\theta/2)|\) by the geometric series.
Integrate in the height from zero to the largest amplitude to get
\[
                 |P_m(z)|\le \frac{w H_0(y)}{2|\sin(\theta/2)|}
                                  \le H_0(y).
\]
This disproves the proposed uniform implication (5) and pinpoints the [use of normality](../audits/literature/Gai23/Yin_U001.md#evaluation-versus-normality).
It is consistent with uniform boundedness on compact subsets away from the puncture.

### Scope of the comparison

I used the two prior estimates from C1189 and Rai22 after checking the project discussions of the logarithmic threshold in C1393 and C1994.
In looking for a two-sided distance estimate I compared the interval statements above with [MS02, Section 2.1](../literature/pdf/MS02--arxiv-v1.pdf#page=6).
That paper studies an asymptotic formula on the whole line under additional conditions on the logarithm of the associated function.
I use no such formula and make no claim of priority for distance estimates.
All estimates here are at the specified value level with absolute factors on the distance.

## Current assessment

[Selected decision](#decision-reviewed-levels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:50 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided distance bounds for a fixed value at flat points, a regular sequence violating the proposed interval lower bounds and finite polynomials excluding a radial estimate. |
| argument | [Argument](#argument) | A normalized derivative supplies the starting level, a product of interval probabilities gives the other bound, and long constant intervals of ratios give both counterexamples. |
| dependency | [C1189](Yin_C_A1189_v1.md#decision-reviewed-central-displacement) | The weak form of the normalized derivative comparison and the sum of successive passage distances, specialized and proved here. |
| support | [NSV04](../literature/pdf/NSV04--arxiv-v2.pdf#page=6) | Bang inequality and level argument as used in C1189. |
| dependency | [Rai22, Lemma 3.3](../literature/pdf/Rai22--arxiv-v2.pdf#page=12) | Smooth interval density and derivative estimates in the version checked in Rai22 U001. |
| support | [Gai18, Theorem 3](../audits/literature/Gai18/Yin_U001.md#theorem-3-and-the-invocation-of-lemma-2) | The normalization and proposed lower bound on printed pp. 978–979 of the English edition. |
| support | [Gai23, Theorems 3.2 and 3.3](../audits/literature/Gai23/Yin_U001.md#two-lower-estimates) | Normalized interval problem, lower estimates and the uniform radial bound in the English and Russian editions. |
| support | [MS02, Section 2.1](../audits/literature/MS02/readme.md#yin) | Comparison of the global problem and the order suggested by Taylor estimates. |

### Decision reviewed-levels

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:58 |
| status | proved |
| reason | Combining the first high derivative reached with the successive level estimate gives the distance at the original threshold. The same regular sequence contradicts the three interval lower estimates. The finite polynomials separately disprove the asserted bound on evaluation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided distance bounds for a fixed value at flat points, a regular sequence violating the proposed interval lower bounds and finite polynomials excluding a radial estimate. |
| argument | [Argument](#argument) | A normalized derivative supplies the starting level, a product of interval probabilities gives the other bound, and long constant intervals of ratios give both counterexamples. |
| dependency | [C1189](Yin_C_A1189_v1.md#decision-reviewed-central-displacement) | The weak form of the normalized derivative comparison and the sum of successive passage distances, specialized and proved here. |
| support | [NSV04](../literature/pdf/NSV04--arxiv-v2.pdf#page=6) | Bang inequality and level argument as used in C1189. |
| dependency | [Rai22, Lemma 3.3](../literature/pdf/Rai22--arxiv-v2.pdf#page=12) | Smooth interval density and derivative estimates in the version checked in Rai22 U001. |
| support | [Gai18, Theorem 3](../audits/literature/Gai18/Yin_U001.md#theorem-3-and-the-invocation-of-lemma-2) | The normalization and proposed lower bound on printed pp. 978–979 of the English edition. |
| support | [Gai23, Theorems 3.2 and 3.3](../audits/literature/Gai23/Yin_U001.md#two-lower-estimates) | Normalized interval problem, lower estimates and the uniform radial bound in the English and Russian editions. |
| support | [MS02, Section 2.1](../audits/literature/MS02/readme.md#yin) | Comparison of the global problem and the order suggested by Taylor estimates. |
| review | [R3059](../audits/reviews/Yin_R_A3059_v1.md#finding) | Independent check of all distance estimates and both counterexamples against the original editions, including the scope of the still valid Taylor upper estimate. |
