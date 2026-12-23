---
author: Yin
---

# Logarithmic losses of positive maps commuting up to a scalar

When two operators commute up to a scalar the [rectangle bound of C1328](Yin_C_A1328_v1.md#statement) forces their cumulative losses to have product at least linear in logarithmic depth.
For a pair of positive maps one can test the loss **after conditional expectation**.
In particular, when the maps are sums, the same lower bound on the product of losses must hold for every pair of injective terms, including terms in different ambient tracial algebras.

I developed this estimate on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It will allow comparison across a subgroup by using the squared norms of the parts of an operator with specified Fourier support.

## Statement

### Truncated losses

Use von Neumann algebras with faithful normal tracial states, with normalized traces for matrices.
For a positive linear map \(S\) between two such algebras with \(S(I)\le I\), define, for \(R>0\),
\[
 \begin{split}
      h_R(P)&=\tfrac12\tau\log(P+e^{-2R}I),\\
      c_R(S)&=\sup_{0\le P\le I}\{h_R(P)-h_R(S(P))\}.                 \tag{1}
 \end{split}
\]
Use the appropriate trace in each term.
Then \(0\le c_R(S)\le R+\tfrac12\log(1+e^{-2R})\), the cost decreases under increasing the map in positive order, and
\[
 \begin{split}
  c_R(T S)&\le c_R(T)+c_R(S),\\
  \lim_{R\to\infty} c_R(S)&=
      \tfrac12\sup_{P>0}\{\tau\log P-\tau\log S(P)\}.                \tag{2}
 \end{split}
\]
Composition is from right to left.
In the last line \(P\) ranges over bounded positive invertibles, and the logarithm on the output counts a kernel at minus infinity.
The supremum can be infinite.
Finiteness is positivity of the infimum of the ratio of the two determinants, the output determinant divided by the input determinant.

Let \(S,T\) now act on the same algebra and suppose
\[
        S T=e^{-2d}T S,\qquad d>0,\qquad c_R(S)+c_R(T)=o(R).
\]
Then
\[
             \liminf_{R\to\infty}
                    \frac{c_R(S)c_R(T)}{R}\ \ge\ d/4 .              \tag{3}
\]
In particular both suprema in (2) are infinite.

### A conditional comparison

Let \(i,j\) be trace-preserving normal unital embeddings of the domain and codomain into a finite tracial algebra \(\mathcal M\).
Take \(A\in L^2(\mathcal M)\), possibly unbounded.
Suppose \(S\) dominates the following form, for \(0\le P\le I\) in the domain and all bounded \(b\) in the codomain,
\[
          \tau(b^* S(P)b)\ \ge\
                      \|i(P)^{1/2} A j(b)\|_2^2 .                   \tag{4}
\]
Put
\[
            L_R(A)=\tau\min(R,(-\log|A|)_+)
\]
with value \(R\) on the kernel.
Then
\[
              c_R(S)\ \le\ L_R(A)+\tfrac12\log(1+e^{-2R}).         \tag{5}
\]
For bounded \(A\), (4) asks that \(j(S(P))\) dominate the trace-preserving conditional expectation of \(A^*i(P)A\) onto the image of \(j\).

In particular, suppose the scalar commutation in (3) holds and each map dominates at least one such form with an injective \(A\).
Then for **every** pair \(A,B\) of injective choices for \(S,T\), respectively,
\[
                  \liminf_{R\to\infty}
                         \frac{L_R(A)L_R(B)}{R}\ \ge\ d/4.           \tag{6}
\]
A positive scalar factor in front of either form can be absorbed into the corresponding operator.
Such a change costs at most the absolute logarithm of the scaling of the operator in (5).

## Argument

### Subadditivity and rectangles

The trace of the logarithm is increasing on positive invertibles.
For example integrate the trace derivative along the line segment as in [C1192 before (4)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
The derivative in direction \(H\) at \(M\) is \(\tau(M^{-1}H)\), obtained by differentiating the convergent logarithm series after a common scalar normalization along the segment.
This also gives the tangent upper bound, since the second derivative is
\(-\tau((M^{-1/2}HM^{-1/2})^2)\).
Testing at zero and using the range of \(h_R\) gives the assertions after (1).
The first line of (2) follows by inserting \(h_R(S(P))\).

For the second line take \(z=e^{-2R}\).
Since \(S(P+zI)\le S(P)+zI\), the supremum there, including its factor one half, bounds \(c_R(S)\) from above.
Conversely each strictly positive boundedly invertible input can be rescaled to a contraction without changing the unregularized difference.
For this fixed contraction the regularized difference converges to the unregularized one by scalar spectral integration, also for an infinite difference.
This proves the limit.

Now for positive integers \(n,m\) with \(dnm\ge R\),
\[
                S^n T^m(I)=e^{-2dnm}T^m S^n(I)\le e^{-2R}I .
\]
Using \(P=I\) for the composition and subadditivity gives
\[
                 R-\tfrac12\log 2\ \le\ n c_R(S)+m c_R(T).
\]
Put \(a=1+c_R(S)\), \(b=1+c_R(T)\).
Take \(n,m\) to be the ceilings of \(\sqrt{Rb/(da)},\sqrt{Ra/(db)}\), respectively.
The right side is at most \(2\sqrt{Rab/d}+a+b\).
Now \(a+b=o(R)\), so (3) follows after division by \(R\), since \(ab-c_R(S)c_R(T)=o(R)\).
The same hypothesis forces each cost to diverge.

### A dominated form

For fixed \(P\) write \(Q=i(P)\) and \(D=j(S(P))\).
Let \(A_n\) have the polar part of \(A\) and its modulus capped at \(n\), \(n\ge1\).
For \(V=D+zI\) the tangent bound above gives
\[
  \tau\log(A_n^* Q A_n+zI)
       \le \tau\log V+
                  \tau\big(V^{-1}(A_n^* Q A_n-D)\big).
\]
The limit of the final trace is nonpositive.
Indeed \(A_n\to A\) in trace square norm and (4) applies with \(j(b)=V^{-1/2}\).
On the left we may replace \(A_n\) by \(C=A_1\) for a lower bound.
To see this, pass to \(Q^{1/2}A_n A_n^* Q^{1/2}\), which has the same singular law as \(A_n^* Q A_n\) by polar decomposition of \(Q^{1/2}A_n\).
Now \(A_n A_n^*\ge CC^*\).
It follows that
\[
                          h_R(S(P))\ge h_R(C^*Q C).
\]

For the contraction \(C\), the difference \(h_R(Q)-h_R(C^*Q C)\) increases with \(Q\).
Indeed with \(E=I-CC^*\), twice the difference is
\[
          -\tau\log\big(I-E^{1/2}Q(Q+zI)^{-1}E^{1/2}\big).          \tag{7}
\]
As in [C1058 (3)](Yin_C_A1058_v1.md#argument), pass to \(Q^{1/2}CC^*Q^{1/2}+zI\) and remove the congruence by \((Q+zI)^{1/2}\) in its trace logarithm.
This congruence adds \(\tau\log(Q+zI)\) by the same trace derivative applied along the exponential of half the logarithm.
The two orders of the remaining Gram operator give (7).
Its argument is bounded below by \(z/(1+z)\) and \(Q(Q+zI)^{-1}=I-z(Q+zI)^{-1}\) increases in the positive order.
Inversion reverses the order on positive invertibles by congruence with an inverse square root.
Thus the greatest loss is obtained by taking \(Q=I\) in this comparison.
Since \(|C|=\min(|A|,1)\), we obtain
\[
 \begin{split}
      h_R(P)-h_R(S(P))
         &\le \tfrac12\log(1+z)-\tfrac12\tau\log(C^*C+zI)\\
         &\le \tfrac12\log(1+z)+L_R(A).
 \end{split}
\]
This proves (5).
For bounded \(A\), the expectation interpretation follows from its [trace pairing](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) and testing against the spectral projection for a negative part.
For injective choices \(L_R(A)=o(R)\) by bounded convergence after division by \(R\).
This gives the hypothesis in (3), and (5) for both forms gives (6).

## Current assessment

[Selected decision](#decision-reviewed-positive-maps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:08 |
| status | open |
| reason | The positive map loss and its estimates for all dominated injective forms await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), normalization, limit and every dominated form. |
| argument | [Argument](#argument) | Rectangle estimate and (7), truncation of the possibly unbounded coefficient, monotonicity and comparison. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Derivative and congruence for the trace logarithm on bounded positive invertibles. |
| dependency | [C1058](Yin_C_A1058_v1.md#argument) | Relative logarithm calculation in (3), given here for (7). |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace-preserving expectation and its trace pairing. |

### Decision reviewed-positive-maps

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:11 |
| status | proved |
| reason | I accept the proof of the truncated loss, its capacity limit and the product lower bound after arbitrary dominated injective terms are selected. The hypotheses on the maps and on the two forms remain essential to the application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), normalization, limit and every dominated form. |
| argument | [Argument](#argument) | Rectangle estimate and (7), truncation of the possibly unbounded coefficient, monotonicity and comparison. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Derivative and congruence for the trace logarithm on bounded positive invertibles. |
| dependency | [C1058](Yin_C_A1058_v1.md#argument) | Relative logarithm calculation in (3), given here for (7). |
| dependency | [AP18](../audits/literature/AP18/readme.md#expectation-as-orthogonal-projection) | Trace-preserving expectation and its trace pairing. |
| review | [R1285](../audits/reviews/Yin_R_A1285_v1.md#finding) | Independent check of all statements and proof steps, including the conditional comparison, normalized traces, unbounded terms and leading constant. |
