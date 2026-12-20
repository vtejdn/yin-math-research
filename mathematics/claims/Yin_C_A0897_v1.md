---
author: Yin
---

# Comparing factorial measures by polynomials without adjoints

For a commuting normal tuple, convergence of scalar functions in measure detects absolute continuity of the joint laws.
We obtain the comparison of the full factorial measures even for mutually noncommuting coordinates.
A version using two scales of the logarithmic derivative allows changes of metric with no moment bounds.

## Statement

### Two scalar observations

Consider two bounded \(d\)-tuples \(X,Y\), possibly in different von Neumann algebras with faithful normal tracial states and with \(d\) finite.
Use the respective trace \(\tau\) when observing a bounded element \(T\), and set
\[
  N_s(T)=\tau(1_{(s,\infty)}(|T|)),\qquad
  Q_s(T)=\tau\!\left(\frac{|T|^2}{s^2 I+|T|^2}\right)
        =1-\frac{d}{d\log s}\,\frac12\tau\log(s^2 I+|T|^2)
        \qquad(s>0).
\]
Use either \(D=N\) or \(D=Q\).
Throughout, \(p\) ranges over ordinary noncommutative polynomials with coefficients in \(\mathbb Q+i\mathbb Q\) in the \(d\) coordinates **without adjoints**.
For \(c\ge0\) put
\[
             d_c(X,Y)=
             \lim_{\epsilon\downarrow0}\sup_p
               \big(D_1(p(Y))-cD_\epsilon(p(X))\big).              \tag{1}
\]
The limit is decreasing and lies in \([0,1]\).

Say a tuple admits a normal realization if conjugating by a single affiliated unit makes every coordinate bounded normal, with no requirement of commutation between coordinates.
For such a tuple let \(\mu_X\) or \(\mu_Y\) denote the [factorial measure of its normal realization](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law).
Use the same marking of real and imaginary parts and a common bound for rescaling the two realizations.
The choice of realization makes no difference by [C870](Yin_C_A0870_v1.md#families-without-commutation).

### Exact comparison

Suppose both normal realizations exist.
For either observation,
\[
           d_c(X,Y)=\sup_{B}\big(\mu_Y(B)-c\mu_X(B)\big),           \tag{2}
\]
with \(B\) Borel in the common space of marked laws.
If all coordinates are already normal on both sides, the supremum in (1) equals (2) at **every** fixed \(0<\epsilon\le1\).
All equalities persist with arbitrary complex coefficients and also with the supremum extended to all square polynomial matrices of all sizes, using normalized matrix traces.

Thus \(d_1\) is total variation distance in the convention \(\sup_B|\mu_Y(B)-\mu_X(B)|\).
The decreasing limit of \(d_c\) as \(c\to\infty\) is the mass of the part of \(\mu_Y\) singular to \(\mu_X\).
The value \(d_c=0\) means precisely \(\mu_Y\le c\mu_X\).
For a commuting normal tuple the factorial measure is the ordinary joint spectral probability on scalar evaluations.
For two factorial normal realizations, \(d_1\) is zero or one according as their marked tracial star laws agree or differ.

### A target with no prior metric

Suppose only \(X\) admits a normal realization.
For either choice in (1) the following are equivalent.

1. \(\inf_{c\ge0}d_c(X,Y)=0\).
2. For every sequence \(p_j\), \(p_j(X)\to0\) in measure implies \(p_j(Y)\to0\) in measure.
3. \(Y\) admits a normal realization and \(\mu_Y\ll\mu_X\).

The same equivalence holds when allowing complex coefficients and when allowing arbitrary varying square matrix sizes with normalized traces in conditions 1 and 2.
In particular \(d_1(X,Y)=0\) alone is equivalent to existence of a normal realization of \(Y\) with the **same marked tracial star law** as the normal realization of \(X\).
The roles of the two marks in (1) need not be interchanged for this conclusion.

## Argument

### Recovering the bounded star algebra in measure

For a bounded tuple \(A\) with normal coordinates, let \(M=W^*(A)\).
In each individual spectral probability the conjugate coordinate can be approximated in measure by polynomials in the coordinate, by [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law).
Consequently the measure closure of the polynomial algebra without adjoints contains all the \(A_i^*\), by normal spectral calculus.
It contains the star algebra by continuity of addition and multiplication.
This algebra is dense in \(M\) in measure by [Kaplansky density](../audits/literature/AP18/Yin_U001.md#ap18-u001) on the trace vector and the \(L^2\) tail bound.
By truncation the measure closure is \(L^0(M)\).
Each polynomial can be rounded in its finitely many coefficients at the given tuple with arbitrarily small operator norm error.
Thus the countable family in the statement suffices for density as well.
This also applies to the direct sum of two tuples with normal coordinates.

### One central test in two representations

Write \(A,C\) for the two normal realizations when both exist.
Represent \(A\oplus C\) with the average of the two traces.
For every Borel \(B\) there is one central projection \(E\in W^*(A\oplus C)\) whose two components \(E_A,E_C\) have respective traces \(\mu_X(B),\mu_Y(B)\).

Indeed use the joint spectral projection of the real and imaginary parts of the center-valued traces of all words, with the common marking of [C849](Yin_C_A0849_v1.md#central-coordinates).
Each of these central coordinates restricts to the corresponding coordinate in both components.
To see this take the same heat iterations of C849 on the direct sum.
Each finite iterate acts componentwise and convergence in \(L^2\) for the average trace implies convergence for each component.
The two restrictions are normal star homomorphisms, so the spectral projections agree first on cylinder sets and then on all Borel sets by countable operations.
The joint coordinate laws in C849 give the required traces.

For any \(R>0\) there are therefore polynomials \(p_j\) with \(p_j(A)\to R E_A\) and \(p_j(C)\to R E_C\) in measure.
For either component \(E_0\) and \(0<s<R\), the corresponding \(N_s\) tends to \(\tau(E_0)\).
This follows from the rank cut inequality
\[
                  N_{s+t}(U+V)\le N_s(U)+N_t(V)
\]
in both directions with \(0<t<\min(s,R-s)\) as the error threshold.
Also
\[
                Q_s(T)=\int_0^\infty N_{s u}(T)
                               \frac{2u}{(1+u^2)^2}\,du             \tag{3}
\]
by integrating the scalar derivative against the tail.
For \(s u>R\) the tails in this approximation tend to zero by the same inequality.
Dominated convergence gives the limit \(R^2(s^2+R^2)^{-1}\tau(E_0)\) for \(Q_s\).
Formula (3) and the displayed logarithmic derivative follow by scalar spectral integration.

It follows for **any** \(a,b>0\) that
\[
          \sup_p\big(D_b(p(C))-cD_a(p(A))\big)
              \ \ge\ \sup_B(\mu_Y(B)-c\mu_X(B)).                     \tag{4}
\]
For \(Q\) let \(R\) tend to infinity after taking the approximation limit.
For \(N\) it suffices to choose \(R>\max(a,b)\).
When \(a\le b\), the reverse inequality follows by [C849, (2)](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law).
Indeed on each factorial law the observation at \(b\) is bounded by the observation at \(a\) for that same polynomial, and both are Borel with values in \([0,1]\).
The integral of any such common function against \(\mu_Y-c\mu_X\) is at most the right hand side of (4), by integrating its superlevel sets.
This upper bound includes all complex matrix polynomials with normalized trace.

### Similarities and the two scales

Let \(A=S X S^{-1}\), \(C=T Y T^{-1}\) and put
\[
     \eta_S(L)=N_L(S)+N_L(S^{-1}),\qquad
     \eta_T(L)=N_L(T)+N_L(T^{-1})
\]
using the same spectral tails for affiliated units.
Both errors tend to zero.
For either observation and \(L>1\) the [rank cuts](Yin_C_A0766_v1.md#families-of-affiliated-matrices) give
\[
         D_{sL^2}(p(A))-\eta_S(L)
               \le D_s(p(X))
               \le D_{s/L^2}(p(A))+\eta_S(L).
\]
In fact the two similarity factors are each cut at \(L\) in the product inequality for \(N\), once in each direction.
Formula (3) gives the result for \(Q\).
The normalized errors are unchanged for the ampliated similarity factors.
The same estimates hold on the other side.

For the upper bound in (1), use \(b=L^{-2}\) and \(a=\epsilon L^2\) in the normal comparison, with error at most \(\eta_T(L)+c\eta_S(L)\).
For fixed \(L\), \(a\le b\) once \(\epsilon\le L^{-4}\).
For the lower bound use (4) at \(b=L^2,\ a=\epsilon/L^2\) with the same error.
Letting \(\epsilon\) decrease and then \(L\) increase proves (2).
For the limit in \(c\), if \(\mu_Y=f\mu_X+\mu_\perp\) is its Lebesgue decomposition, the right side is
\(\mu_\perp(K)+\int_K(f-c)_+\,d\mu_X\) on the space \(K\) of marked laws, by taking a singular carrier together with \(\{f>c\}\).
The other assertions in the exact comparison follow from (2) and C849.

### Detecting existence of a normal realization

Convergence to zero in measure is equivalent to vanishing of either observation at every fixed scale, by (3) and \(N_s\le 2 Q_s\).
If \(p_j(X)\to0\), for each \(c,\epsilon\) the upper limit of \(D_1(p_j(Y))\) is bounded by the supremum in (1) at that \(\epsilon\).
Taking the two infima in condition 1 gives convergence at scale one.
Apply the same argument to integer multiples of the polynomials to get every scale, proving condition 2.
This works for any of the stated test families.
The scalar rational version of condition 2 implies its scalar complex version by rounding each polynomial with errors tending to zero at both bounded tuples.

Choose \(A=S X S^{-1}\) normal in each coordinate as above.
Convergence in measure at \(X\) agrees with that at \(A\), by the two fixed multiplications.
Thus \(p(A)\mapsto p(Y)\) is well defined by testing constant sequences, and gives a continuous unital algebra homomorphism in measure on a dense subalgebra of \(L^0(W^*(A))\).
Continuity follows from the sequence criterion since the topology is metrizable.
By [C896](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) the map after an affiliated similarity is the restriction of the extension of a normal unital star homomorphism.
In particular all \(Y_i\) become bounded normal.

If now \(\mu_X(B)=0\), the simultaneous approximants to \(E_A,E_C\) above have limit zero at \(A\).
Condition 2 and the fixed similarity force limit zero at \(C\).
Thus \(\mu_Y(B)=0\), proving condition 3.
Conversely condition 3 gives condition 1 for every stated version by the exact comparison.
Finally equality of the two factorial measures is equivalent to equality of the marked star laws by the barycenter and uniqueness statements of C849.
This finishes the one-sided test at \(c=1\).

## Current assessment

[Selected decision](#decision-reviewed-factorial-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:44 |
| status | open |
| reason | Check the recovery of the entire comparison of factorial measures, especially when only the source is assumed to have a normal realization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both scalar observations, the two-scale supremum, single-scale equality at normal coordinates, the absolute continuity criterion and recovery of the marked star law without adjoint tests. |
| argument | [Argument](#argument) | Separate polynomial approximation, simultaneous central projections, disintegration of tails, similarity bounds and the continuous extension to the affiliated algebra. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Center-valued coordinates, simultaneous heat limits, disintegration of singular laws and uniqueness. |
| dependency | [C870](Yin_C_A0870_v1.md#families-without-commutation) | Unitary uniqueness of simultaneous normal realizations. |
| dependency | [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | One-variable density without conjugates. |
| dependency | [C896](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) | Normal realization of a continuous map defined on a measure dense subalgebra. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and uniformity for normalized traces. |
| dependency | [AP18](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Strong density on the trace vector. |

### Decision reviewed-factorial-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:56 |
| status | proved |
| reason | The same central projection can be approximated simultaneously without adjoints. Comparing singular tails at separated scales controls the two similarity errors, and scalar continuity supplies a missing normal realization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both scalar observations, the two-scale supremum, single-scale equality at normal coordinates, the absolute continuity criterion and recovery of the marked star law without adjoint tests. |
| argument | [Argument](#argument) | Separate polynomial approximation, simultaneous central projections, disintegration of tails, similarity bounds and the continuous extension to the affiliated algebra. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Center-valued coordinates, simultaneous heat limits, disintegration of singular laws and uniqueness. |
| dependency | [C870](Yin_C_A0870_v1.md#families-without-commutation) | Unitary uniqueness of simultaneous normal realizations. |
| dependency | [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | One-variable density without conjugates. |
| dependency | [C896](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) | Normal realization of a continuous map defined on a measure dense subalgebra. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and uniformity for normalized traces. |
| dependency | [AP18](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Strong density on the trace vector. |
| review | [R854](../audits/reviews/Yin_R_A0854_v1.md#finding) | Independent verification of both observations, the common central test, one-sided existence, exact masses and all normalized matrix sizes. |
