---
author: Yin
---
# Which regularly varying spectral tails can be prescribed by two periods?

One fixed positive integral word on solvable groups gives every decreasing tail of the form \(t^{-p}L(t)\) up to asymptotic equivalence, for arbitrary \(p>1\) and slowly varying \(L\).
The threshold for the spectral measure here is \(e^{-t}\).
The logarithmic determinant is constant throughout these examples.
For \(p=1\) there is an exact additional condition on the sizes of the tail on geometric intervals.
It comes from the number of binary strings of each probability in the construction.

This is my deduction for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
The construction and the converse use the same [mixture of periods in C1235](Yin_C_A1235_v1.md#statement).
A finite set of ratios of spectral counts asymptotically tests polynomial moments of the parameter of an interval, under conditioning on a small spectral value.
This determines the distribution of that parameter, and shows why a fixed finite number of large terms in the mixture cannot produce a smooth power tail.
For the different kernel in a mixture of wreath depths, see [C1232](Yin_C_A1232_v1.md#decision-reviewed-depth-recovery).

## Statement

### A criterion for one fixed word

Fix a dyadic \(q\in(0,1)\) and the two-period construction of [C1235 (2)–(4)](Yin_C_A1235_v1.md#statement).
Use the same interval selection, transfer matrix and scalar encoding throughout.
In particular \(l\) is the fixed register matrix size there, \(x\) is its integral word after placing the matrix in a corner and clearing denominators by \(b_{\rm int}\), and \(B=x^*x\).
Write
\[
  F_B(t)=\tau_G\mathbf1_{(0,e^{-t})}(B),\qquad
  r=q/2,\qquad
  \theta=\frac{\log 2}{\log(1/r)}\in(0,1).
\]
Let \(f:[1,\infty)\rightarrow(0,\infty)\) be eventually nonincreasing with
\[
                  f(ut)/f(t)\longrightarrow u^{-p}\quad(u>0),
                   \qquad 0<p<\infty .
\]
Put \(b_j=e^j f(e^j)\) for integers \(j\ge0\).
The following conditions are equivalent.

1. There is a period assignment, allowing infinite periods, for which \(F_B(t)\sim f(t)\).
2. There is such an assignment with all periods finite.
3. One has
   \[
        \lim_{u\downarrow0}u^\theta
                     \#\{j\ge0:b_j\ge u\}=0 .                         \tag{1}
   \]

The sufficiency statement uses a finitely generated solvable group of derived length at most six, with every finite subgroup in a normal elementary abelian \(2\)-subgroup.
In part 2, \(\tau_G\log B=2\log b_{\rm int}\).
Any countable list of targets satisfying (1) can be realized in the same group by varying the marking.
These are existence results, with no effectiveness assumed.
Necessity refers to the displayed family, without a claim about all solvable groups.

Condition (1) always holds for \(p>1\) and never for \(p<1\).
At \(p=1\), if \(q\) may be chosen, it is equivalent to
\[
                     \sum_{j\ge0} b_j^\gamma<\infty
                              \quad\text{for some }0<\gamma<1.        \tag{2}
\]
For example, with \(q=1/2\) and \(f(t)=C t^{-1}(\log t)^{-b}\) for large \(t\), \(C>0\), the criterion is \(b>2\).
Allowing \(q\) to vary gives exactly \(b>1\) for this example.
The same fixed word for \(q=1/2\) works for every \(p>1\), without a bound on \(p\) or any further hypothesis on the slowly varying factor.

### The observable interval parameter

For a string \(\omega\) use the probability \(\delta_\omega\) and mean \(\mu_\omega\) from C1235, and put
\[
       a_\omega=\frac{-\log(1-\delta_\omega)}{2\mu_\omega}.
\]
The sign and the factor two account for raising a singular value to its square.
Decompose the spectral law on the matrix corner into the interval traces of C1235, carrying the string label as well as a spectral value \(\lambda\).
The complement has spectral value \(b_{\rm int}^2\ge1\).
On the small spectrum set \(W=-\log\lambda\).
If \(F_B\) is as in part 1, then conditionally on \(W>t\),
\[
             (t a_\omega,W/t)\ \longrightarrow\
                   (Y,1+E/Y) \quad\text{in law},                     \tag{3}
\]
where \(Y\) has density \(y^{p-1}e^{-y}/\Gamma(p)\) on \(y>0\), and \(E\) is an independent exponential variable of mean one.
Here \(\Gamma(p)=\int_0^\infty y^{p-1}e^{-y}dy\).
In particular the conditional limit of \(W/t\) has survival function \(u^{-p}\) for \(u\ge1\).

## Argument

### Recovering a Laplace integral from the small spectrum

For positive \(a_\omega\) put
\[
  z_\omega=-\log a_\omega,\qquad
  v_\omega=2^{-l}(1-q)^2 r^{|\omega|}
                         \delta_\omega/a_\omega,\qquad
  \nu=\sum_{a_\omega>0}v_\omega\,\delta_{z_\omega}.
\]
Here the last symbol denotes a point mass.
Define
\[
    L(t)=\sum_{a_\omega>0}v_\omega a_\omega e^{-t a_\omega},
       \quad K(x)=e^{x-e^x},\qquad
    e^s L(e^s)=\int K(s-z)\,\nu(dz).                                  \tag{4}
\]
This is \(L(t)=2^{-l}D(t/2)\) in C1235.
The positive masses satisfy
\[
             c r^{|\omega|}\le v_\omega\le C r^{|\omega|},\qquad
              v_\omega/r^{|\omega|}
                 \longrightarrow c_*:=2^{1-l}(1-q)^2\mu_*             \tag{5}
\]
where the limit is for **both** finite periods tending to infinity and \(\mu_*\) is the limit in [C1234](Yin_C_A1234_v1.md#statement).
Indeed \(\mu_\omega\) stays between two positive bounds and \(0<\delta_\omega\le1/8\) here.
We use positive constants \(c,C\) which may change between estimates.

By [C1235 (4)](Yin_C_A1235_v1.md#statement),
\[
          L(t+C t^{2/3})-C e^{-c t^{1/3}}
             \le F_B(t)\le
          L(t-C t^{2/3})+C e^{-c t^{1/3}}.                            \tag{6}
\]
Both comparisons hold with the same errors after restriction to **any** collection of strings.
Indeed the proof there compares each interval matrix separately, and adds absolute error bounds over all intervals.
The scalar matrix units multiply every interval contribution by the same trace factor \(2^{-l}\).
This justifies the nonnegative decomposition used in (3), with mass on each interval equal to its trace weight times the summed spectral measure of that interval, including auxiliary registers.
Intervals with \(a_\omega=0\) contribute only to the error at the indicated depths.

For bounded \(x\), the limit \(f(e^{s+x})/f(e^s)\rightarrow e^{-px}\) is locally uniform in \(x\).
This follows by monotonicity on a finite mesh and continuity of the limit.
In particular \(f(t+o(t))\sim f(t)\) and \(f(t)=t^{-p+o(1)}\), the latter by telescoping the ratios at \(e^j\).
Consequently \(F_B(t)\sim f(t)\) is equivalent to \(L(t)\sim f(t)\).
One direction follows from (6) at \(t\), the other by applying it at \(t\pm C' t^{2/3}\) for a sufficiently large \(C'\) and using monotonicity of \(L\).
Whenever these equivalents hold, the difference between the restricted counts for \(F_B(t)\) and \(L(t)\) is \(o(f(t))\) uniformly over all restrictions, by bounding the change of a restricted Laplace integral by the change of the full integral in (6).


### Conditioning and the distribution of the rates

Suppose \(L(t)\sim f(t)\).
Take a string with probability \(v_\omega a_\omega e^{-t a_\omega}/L(t)\) on the positive rates.
For every integer \(k\ge0\),
\[
              \mathbb E e^{-k t a_\omega}
                 =\frac{L((1+k)t)}{L(t)}
                  \longrightarrow(1+k)^{-p}=\mathbb E e^{-kY}.
\]
The last equality follows by substitution in the gamma integral.
Polynomial approximation on \([0,1]\) gives weak convergence of \(e^{-t a_\omega}\) to \(e^{-Y}\), hence of \(t a_\omega\) to \(Y\), since neither endpoint has limiting mass.
For \(u\ge1\) multiply the probabilities by \(e^{-(u-1)t a_\omega}\) and sum over \(t a_\omega\) in an interval \(I\).
The restricted estimate following (6) at \(ut\), divided by \(F_B(t)\), now gives
\[
  \mathbb P(t a_\omega\in I,\ W/t>u\mid W>t)
        \longrightarrow\mathbb E[\mathbf1_I(Y)e^{-(u-1)Y}].
\]
This determines the joint convergence (3), including tightness by taking the two marginals.

Set \(b(s)=e^s f(e^s)\).
With \(t=e^s\), the variable \(z_\omega-s=-\log(t a_\omega)\) under the Laplace probabilities converges in law to \(-\log Y\).
Its measure is \(K(-y)\nu(s+dy)/(e^s L(e^s))\), while the limiting density is \(K(-y)e^{-(p-1)y}/\Gamma(p)\).
Dividing by \(K(-y)>0\) on compact sets gives, against every continuous compactly supported test,
\[
                 \frac{\nu(s+dy)}{b(s)}
                    \longrightarrow
                 h(y)\,dy,\qquad
                 h(y)=\frac{e^{-(p-1)y}}{\Gamma(p)} .                \tag{7}
\]

### How many small masses are needed?

In particular
\[
  \nu([j,j+1))\sim A b_j,\qquad A=\int_0^1 h(y)\,dy,\qquad
       \sup_{j\le z_\omega<j+1} v_\omega=o(b_j) .                    \tag{8}
\]
Indeed (7) holds on each half-open subinterval by continuous upper and lower bounds, since the endpoints have zero limiting mass.
Taking a finite partition into intervals of arbitrarily small limiting mass proves the last assertion, with empty supremum zero.
By (5) the measure \(\nu\) is finite since \(2r=q<1\), so \(\sum b_j<\infty\).

There are at most \(2^n\) strings at length \(n\), each positive mass between \(c r^n\) and \(C r^n\).
Consequently for small \(d>0\),
\[
              \sum_{0<v_\omega\le d} v_\omega
                   \le C\sum_{n:\ c r^n\le d}(2r)^n
                   \le C' d^{1-\theta}.                             \tag{9}
\]
For \(u\downarrow0\) the indices with \(u\le b_j<2u\) escape every finite set.
Given \(\epsilon>0\), for small enough \(u\) each such interval in (8) needs total mass at least \(Au/2\), all from terms of size at most \(\epsilon u\).
The disjoint intervals and (9) give
\[
           \limsup_{u\downarrow0}u^\theta
                     \#\{j:u\le b_j<2u\}\le C\epsilon^{1-\theta}.
\]
Letting \(\epsilon\downarrow0\) gives zero.
Summing the bound for bands starting at \(2^k u\) up to a fixed small cutoff costs at most \(\sum_{k\ge0}2^{-k\theta}\) times the supremum of the scaled band counts there.
The finitely many larger terms make a vanishing contribution as \(u\downarrow0\).
Taking the cutoff to zero proves (1).

### Placing the masses

Conversely assume (1).
In particular \(b_j\longrightarrow0\).
Classify the indices by
\[
             r^{m+1}<b_j\le r^m
\]
and write \(J_m\) for the number in this class.
Then \(J_m=o(2^m)\).
Choose nondecreasing nonnegative integers \(k_m\rightarrow\infty\) such that
\[
                       J_m 2^{-m}q^{-k_m}\longrightarrow0 .
\]
For instance, take successive cutoffs beyond which \(J_m2^{-m}\le q^{2k}\) and use \(k_m=k\) between the cutoffs for \(k,k+1\).

For every large enough class \(m\), use only strings of length \(n=m+k_m\).
These lengths are distinct for distinct classes.
For each index \(j\) in that class reserve
\[
                         N_j=\left\lfloor
                       \frac{A b_j}{c_* r^{m+k_m}}\right\rfloor
\]
strings.
These numbers tend to infinity uniformly in the class, and the total needed there is
\[
                 O(J_m r^{-k_m})=o(2^{m+k_m}).
\]
Thus all the reservations are possible, omitting only finitely many initial indices.

For the \(N_j\) strings choose the \(N_j\) midpoint quantiles \(y\) of the density \(h/A\) on \([0,1]\), that is, at cumulative probabilities \((i-1/2)/N_j\) for \(1\le i\le N_j\).
Use the tuning in [C1234](Yin_C_A1234_v1.md#statement) to arrange
\[
               \delta_\omega\sim 2\mu_*e^{-j-y}
\]
with both finite periods tending to infinity.
Apply that statement to the sequence of all targets in order of increasing \(j\), so the errors tend to zero uniformly within each index.
Then \(z_\omega=j+y+o(1)\), and \(v_\omega\sim c_*r^{m+k_m}\) by (5).
For all unused strings take the same finite pair \((1,1)\), which puts their total mass at one fixed point.

The terms assigned to \(j\), shifted by \(-j\) and divided by \(b_j\), now converge weakly to \(h(y)\,dy\) restricted to \([0,1]\).
This follows by midpoint sums, since the inverse distribution function is continuous, the locations have vanishing errors and \(N_j c_*r^n/b_j\rightarrow A\).
Their supports are contained in \([-1,2]\) for large \(j\).
It follows that (7) holds for all real \(s\rightarrow\infty\).
Indeed only boundedly many indices with \(j-s\) bounded affect a given compactly supported test, and the errors tend uniformly to zero over the required translates of that test by uniform continuity and the bounded normalized masses.
For each such index the multiplier \(b_j/b(s)\) is \(e^{-(p-1)(j-s)}+o(1)\) by the locally uniform limit above.
The translated limiting densities with these multipliers fit together on the adjacent unit intervals to give exactly \(h\).

### From the rate distribution to the full tail

For any \(0<\epsilon<p\), telescoping the ratios \(b_{j+1}/b_j\rightarrow e^{-(p-1)}\) and using the locally uniform limit over a unit shift gives
\[
                    \frac{b_j}{b(s)}\le
                     C_\epsilon e^{-(p-1)(j-s)+\epsilon|j-s|}
\]
for all large \(s\) and \(j\ge0\).
For \(j-s\) large positive, \(K(s-z)\le C e^{-(j-s)}\) on the terms assigned to \(j\).
For \(s-j\) large positive it decreases faster than any exponential in \(s-j\).
The total assigned mass at \(j\) is \(O(b_j)\), and the fixed point for the unused terms also contributes \(o(b(s))\) to (4).
The two summable bounds allow removal of a compact cutoff in (7).
We obtain
\[
           \frac{L(e^s)}{f(e^s)}
              \longrightarrow\int_{\mathbb R}K(-y)h(y)\,dy=1
\]
by the substitution \(u=e^{-y}\).
Equation (6) proves part 2, and part 2 implies part 1.
The determinant, group and countable realization assertions follow from C1235, applying the construction separately to each member of the list and using its index to select the marking.

Finally \(b_j=e^{-(p-1)j+o(j)}\) proves the assertions outside the borderline \(p=1\).
At that boundary (1) implies \(\sum b_j^\gamma<\infty\) for every \(\theta<\gamma<1\) by summing dyadic bands.
Conversely (2) implies (1) for any \(\theta>\gamma\) since the count at \(u\) is at most \(u^{-\gamma}\sum b_j^\gamma\).
Dyadic \(q\) near one gives such a \(\theta\).
For the stated logarithmic powers one simply counts the indices with \(Cj^{-b}\ge u\), which for \(b>0\) gives order \(u^{-1/b}\), while \(b\le0\) prevents decay.

## Current assessment

[Selected decision](#decision-reviewed-tail-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:15 |
| status | open |
| reason | The proposed equivalence uses the uniform period estimates twice, first to identify the rate distribution from the spectrum and then to place enough fine masses. The construction and the converse await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1), realization and determinant claims, (2), the examples and the conditional law (3). |
| argument | [Argument](#argument) | Uniform restricted comparisons, moment identification, recovery, both counting arguments and tail estimates (4)–(9). |
| dependency | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Two-period groups and intervals, (2)–(4) and the separate error bounds by string. |
| dependency | [C1234](Yin_C_A1234_v1.md#decision-reviewed-tunable-loss) | Probability and mean bounds, convergence of both means and tuning at the end of the statement. |
| support | [C1232](Yin_C_A1232_v1.md#decision-reviewed-depth-recovery) | Comparison only with the inverse problem for mixtures of wreath depths. |

### Decision reviewed-tail-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:20 |
| status | proved |
| reason | The error is uniform over the chosen strings. Each test polynomial needs finitely many ratios as in the introduction, while recovery uses the ratios for all integer orders. The resulting diffuse limit forces the small mass condition, and the quantile construction attains every allowed tail. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1), realization and determinant claims, (2), the examples and the conditional law (3). |
| argument | [Argument](#argument) | Uniform restricted comparisons, moment identification, recovery, both counting arguments and tail estimates (4)–(9). |
| dependency | [C1235](Yin_C_A1235_v1.md#decision-reviewed-coded-periods) | Two-period groups and intervals, (2)–(4) and the separate error bounds by string. |
| dependency | [C1234](Yin_C_A1234_v1.md#decision-reviewed-tunable-loss) | Probability and mean bounds, convergence of both means and tuning at the end of the statement. |
| support | [C1232](Yin_C_A1232_v1.md#decision-reviewed-depth-recovery) | Comparison only with the inverse problem for mixtures of wreath depths. |
| dependency | [VV16, Theorem 1](../literature/pdf/VV16--arxiv-v1.pdf#page=1) | Uniform polynomial approximation on the unit interval in the passage from moments to the rate distribution. |
| review | [R1187](../audits/reviews/Yin_R_A1187_v1.md#finding) | All three equivalent conditions, the simultaneous realization, borderlines and the conditioned law, including its polynomial tests. |
