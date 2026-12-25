---
author: Yin
---

# Exact and transient inverse square coefficients on a fixed torsion-free group

For a fixed family of injective matrices we separate an arithmetic question about individual tail coefficients from a uniform decay question after a single depth test.
The first is equivalent to complex strong Atiyah for finitely presented torsion-free groups.
Under this assertion, the second is equivalent to complete deletion of the local test in the regular closure question.
The matrices have a known determinant in both tests.

I obtained the tests on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the conjugacy orbit of C413](Yin_C_A0413_v1.md#statement), [the alternative of C447](Yin_C_A0447_v1.md#statement) and [the moment test of C1851](Yin_C_A1851_v1.md#statement).

## Statement

Write \(\mathsf A,\mathsf A_{\rm fp},\mathsf R\) as in C447 for complex strong Atiyah on all torsion-free groups, its restriction to finitely presented groups and complete deletion, respectively.
Take the fixed group \(U\) of C413 with its universality property and form \(U\times\mathcal B\) with the metabelian factor of C1851.
This group is finitely presented and torsion-free.
For a triple of integral \(n\)-by-\(n\) matrices use \(D,M_i,\mu_i\) as in [C413 (1)](Yin_C_A0413_v1.md#the-spectral-test), so
\[
  M_i=A_0+b A_1+s^{-i}b s^i A_2,\qquad
  \mu_i=\text{spectral measure of }M_i^*M_i/D .
\]
Use only positive odd \(i\), and set with \(x,V\) the lamp and shift in \(\mathcal B\)
\[
 \begin{split}
   Z_i&=2D I_n-(2D I_n-M_i^*M_i)(1-x)V,\qquad
   W_i=(-\log(|Z_i|/(2D)))_+,\\
   Q_i(t)&=\frac{2t^2}{v}{\rm Tr}\,\mathbf1_{[0,2D e^{-t}]}(|Z_i|),
   \qquad
   L_i(t)=\frac{{\rm Tr}\big[(W_i\wedge t)^2\big]}{v\log t},\qquad
   v=\pi^2/12,\quad t>1 .
 \end{split}
\]
The trace sums the diagonal group traces.
Every \(Z_i\) is injective with \({\rm Tr}\log|Z_i|=n\log(2D)\).

### Individual limits

The limits \(Q_i(\infty),L_i(\infty)\) exist and agree.
The assertion \(\mathsf A_{\rm fp}\) holds exactly when they are integers for every triple and index.
If it fails, one triple has actual limits dense in \([0,1]\).

### A cutoff followed by uniform decay

For a fixed triple and \(0<c<1\), put
\[
  I(T,c)=\{i: Q_i(T)\le c\},\qquad
  H_P(T,t,c)=\sup_{i\in I(T,c)} P_i(t)
       \quad(P=Q\text{ or }L),
\]
with empty supremum zero.
Then
\[
   \limsup_{T\to\infty}\limsup_{t\to\infty} H_P(T,t,c)\le c.         \tag{1}
\]

* If \(\mathsf A\) holds, then for every triple, every such \(c\) and every sufficiently large fixed \(T\),
  \[
               \lim_{t\to\infty}H_P(T,t,c)=0.                       \tag{2}
  \]
* If \(\mathsf A\) fails, a single triple satisfies
  \[
       \liminf_{T\to\infty}\liminf_{t\to\infty}H_P(T,t,c)=c            \tag{3}
  \]
  simultaneously for both statistics and every \(0<c<1\).
  The triple may have all the additional restrictions in the spectral test of C413.

Consequently, under \(\mathsf A_{\rm fp}\), complete deletion \(\mathsf R\) is equivalent to strict inequality in (1) for every triple at just one fixed \(c\) and one statistic.
In that setting for each triple and sufficiently large \(T\) every selected index has zero individual limit, even if (3) holds.
When (3) holds with \(\mathsf A_{\rm fp}\), for each \(c\) and all sufficiently large fixed \(T\), the selected \(M_i\) are injective and
\[
  \sup_{i\in I(T,c)}{\rm Tr}\,W_i^2=\infty,\qquad
  \inf_{i\in I(T,c)}\mathcal P_U(M_i)=-\infty .                       \tag{4}
\]
Here \(\mathcal P\) omits zero as in C1851.

## Argument

By C1851 the stated injectivity and log determinant hold and \(Q_i(\infty)=\mu_i(\{0\})\).
Also for \(t\ge2\)
\[
      L_i(t)=\frac{1}{\log t}\int_2^t Q_i(s)\,\frac{ds}{s}
                   + O(n/\log t) .                                  \tag{5}
\]
Indeed integrate the spectral tail of \(W_i\) against \(2s\,ds\), bounding the initial part by \(4n\).
The average preserves each limit.
Universality of \(U\) and trace preservation on subgroups give equivalence of \(\mathsf A_{\rm fp}\) to complex strong Atiyah on \(U\).
A failure on \(U\) yields the dense actual nullities by [C413](Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail).
This proves all individual assertions.

For a measure \(\rho\) of mass \(n\) on \([0,1]\), put
\[
  q_\rho(t)=\frac{2}{v}\int\Psi(tu/2)\,d\rho(u)
\]
with \(\Psi\) as in [C1849](Yin_C_A1849_v1.md#statement).
This continuous functional of \(\rho\) in the weak topology decreases in \(t\) to \(\rho(\{0\})\).
By [C1850 (5)](Yin_C_A1850_v1.md#disintegrating-the-profile) there is a bound \(e(t)=C n\sqrt{\log t/t}\), independent of \(i\), such that
\[
             |Q_i(t)-q_{\mu_i}(t)|\le e(t),\qquad t\ge2.              \tag{6}
\]
Thus on \(I(T,c)\), for \(t\ge T\ge2\) one has \(Q_i(t)\le c+e(T)+e(t)\).
This proves (1) for \(Q\), and (5) gives the same bound on the inner upper limit for \(L\) since all \(Q_i\) are bounded uniformly on \([2,\infty)\).

Suppose \(\mathsf A\) holds and take \(T\) so large that \(c+e(T)<1\).
Every weak limit \(\rho\) of a sequence of selected measures has \(q_\rho(T)\le c+e(T)\).
Its atom at zero is integral.
Indeed take a subsequence on which each word relation on the marked pairs \(b,s^{-i}b s^i\) stabilizes, by diagonal selection.
The eventual relations form a normal subgroup of the free group with torsion-free quotient by the torsion-free rule on powers.
All moments converge to those on this quotient since each moment tests finitely many relations.
Polynomial approximation identifies the measures, and \(\mathsf A\) applies on the quotient.
Thus the atom is zero.

If the convergence in (2) fails for \(Q\), take selected indices \(i_j\) and depths \(t_j\to\infty\) with \(Q_{i_j}(t_j)\ge\delta>0\).
Pass to a weak limit \(\rho\) using the same subsequence construction.
At every fixed \(s\ge2\), (6) and monotonicity give \(q_\rho(s)\ge\delta\).
This contradicts the vanishing atom.
The uniform convergence for \(L\) follows from (5) by bounding the initial integral uniformly and the integrand at large depths by an arbitrarily small constant.

Now suppose \(\mathsf A\) fails.
Take the single restricted triple of C413 whose weak limit measures have all atom sizes in \([0,1]\).
For any \(0<r<c\), fix a subsequence with limit measure \(\rho\) of atom size \(r\).
For every sufficiently large \(T\), \(q_\rho(T)+e(T)<c\), so all sufficiently late indices of the subsequence are selected, with starting index allowed to depend on \(T\).
For every \(t\ge2\) it follows that
\[
           H_Q(T,t,c)\ge q_\rho(t)-e(t)\ge r-e(t).
\]
For \(L\) take the same subsequence in the lower bound (5) with \(Q_i(s)\) replaced by \(q_{\mu_i}(s)-e(s)\), keeping \(t\) fixed.
Dominated convergence gives the lower bound
\[
           H_L(T,t,c)\ge
             \frac{1}{\log t}\int_2^t (r-e(s))\,\frac{ds}{s} .
\]
Here the initial contribution is nonnegative.
Taking the two lower limits gives at least \(r\) for each statistic.
Letting \(r\uparrow c\) and applying (1) proves (3).

Finally [C447 (1)](Yin_C_A0447_v1.md#statement) gives the equivalence under \(\mathsf A_{\rm fp}\).
In this case when \(c+e(T)<1\), every selected measure has atom at most \(c+e(T)\), hence zero by individual integrality.
The individual limits vanish and all selected \(M_i\) are injective.
Under (3) the inner lower limit for \(L\) is at least \(c/2\) for all sufficiently large \(T\), forcing the first assertion of (4) since \(v\log t\to\infty\).
The second follows from [C1851 (2)](Yin_C_A1851_v1.md#statement) at the common \(D\) with zero kernel corrections.

## Current assessment

[Selected decision](#decision-reviewed-transient-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:31 |
| status | open |
| reason | The two limits in the uniform test and the three Task interfaces await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual integrality and the sharp alternatives for uniform decay of the two statistics on the selected indices. |
| argument | [Argument](#argument) | Compare with a continuous decreasing functional, pass to marked limits and average at fixed depths. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality, density of individual nullities and the restricted triple realizing all limiting masses. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Equivalence (1) under the finitely presented assertion. |
| dependency | [C1851](Yin_C_A1851_v1.md#decision-reviewed-uniform-moments) | Injectivity, determinant, individual coefficient and moment comparison. |
| dependency | [C1850](Yin_C_A1850_v1.md#decision-reviewed-log-recovery) | Uniform profile in (5) at parameter one half. |
| support | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Definition of the continuous decreasing profile. |

### Decision reviewed-transient-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:34 |
| status | proved |
| reason | I accept the proof. A fixed depth tests a continuous profile within a vanishing uniform error. This permits the selected subsequence to depend on that depth and still bounds the full integral through each later depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual integrality and the sharp alternatives for uniform decay of the two statistics on the selected indices. |
| argument | [Argument](#argument) | Compare with a continuous decreasing functional, pass to marked limits and average at fixed depths. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality, density of individual nullities and the restricted triple realizing all limiting masses. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Equivalence (1) under the finitely presented assertion. |
| dependency | [C1851](Yin_C_A1851_v1.md#decision-reviewed-uniform-moments) | Injectivity, determinant, individual coefficient and moment comparison. |
| dependency | [C1850](Yin_C_A1850_v1.md#decision-reviewed-log-recovery) | Uniform profile in (5) at parameter one half. |
| support | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Definition of the continuous decreasing profile. |
| review | [R1815](../audits/reviews/Yin_R_A1815_v1.md#finding) | Independent inspection of the limits, sharp alternatives and applications to integrality and complete deletion. |
