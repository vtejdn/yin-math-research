---
author: Yin
---

# Exact integer contact at every denominator with a bounded inverse trace

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the last admissible integers in [C2567 (6)](Yin_C_A2567_v1.md#moving-to-the-last-admissible-integers).
For an additional obstruction at bounded trace excess one would need very close contact with the real endpoints and large logarithmic loss beyond all fixed inverse powers.
The first condition can hold with equality at every row even when the second integral tends to zero.

## Statement

Use the fixed finitely presented torsion-free group
\[
                        G=F(a,b)\times\langle z\rangle
\]
with \(F(a,b)\) free of rank two and \(z\) infinite cyclic.
Use left convolution, regular trace \(\tau\), its sum \(\mathrm t\) on matrix diagonals, and \(\mathcal P\) for the integral of the natural logarithm on strictly positive singular values.
Inverse traces of positive injective operators allow unbounded inverses.

There is one selfadjoint integral matrix template of order fifteen, evaluated at \(a,b,z,a^l,b^l\) to give \(Y_l\) for each integer \(l\ge1\).
Write \(t=(1,0,\ldots,0)\), and let
\[
                      N=2^{l+3}+1,\qquad c=1+2^{-l-3}.
\]
For every real \(\lambda\),
\[
                Y_l+\lambda t^*t\ge0
                    \quad\Longleftrightarrow\quad \lambda\ge1/N .    \tag{1}
\]
At equality the matrix \(S=Y_l+t^*t/N\) is injective, has zero spectral bottom, and satisfies
\[
           \mathrm t(S^{-1})\le C,\qquad
           \tau(t S^{-1}t^*)\le c,\qquad
           |\mathcal P(S)|\le C                                     \tag{2}
\]
for an absolute constant \(C\).
In particular \(\|(Y_l)_-\|\) is positive and at most \(1/N\).

For any fixed \(m\ge1\), use \(m\) identical rows \(t\) for \(T\) and **any** integer tuple \(n_i\ge2\) with \(\sum_i 1/n_i=1/N\).
For example take \(n_i=mN\), or split reciprocals repeatedly by
\(1/d=1/(d+1)+1/(d(d+1))\).
Then \(S=Y_l+T^*D^{-1}T\) for \(D=\operatorname{diag}(n_i)\), with every denominator exactly at its own last admissible real value holding all others fixed.
Thus \(q_i=n_i\) simultaneously in C2567 (6).
The order and coefficient sums of \(Y_l,T\) are bounded at fixed \(m\).
For \(B\) of [C2567 (1)](Yin_C_A2567_v1.md#exact-comparison-in-bounded-order), \(n_*=\min_i n_i\) and each \(p>0\),
\[
 \begin{split}
      \mathrm t(B^{-1})&\le (1+c)/N ,\\
      \int_{(0,n_*^{-p})}\log(n_*^{-p}/x)\,d\mu_B(x)
                     &\le (1+c)n_*^{-p}/N ,\\
      F=\mathcal P(S)+\sum_i\log n_i
                     &=\sum_i\log n_i+O(1).                          \tag{3}
 \end{split}
\]
Here \(\mu_B\) uses the summed trace.
The positive integral realization in C2567 gives the same \(F\) at bounded trace excess as in [C2568](Yin_C_A2568_v1.md#statement), even though its order tends to infinity.
This example rules out excluding the extra obstruction by an arithmetic separation from the simultaneous real endpoints alone.

## Argument

### Two free axes

First work on \(F(a,b)\).
Take a strictly positive bounded function \(A\) of \(a\), bounded away from zero, and let \(A'\) be the same function of \(b\).
For this calculation let \(c=\tau A\).
Then
\[
             H=A^{-1}+(A')^{-1}-1/c
                       \ \ge\ P_e/c,\qquad \tau(H^{-1})\le c,         \tag{4}
\]
where \(P_e\) is the rank one projection onto the identity word in the regular Hilbert space.
In particular \(H\) is positive and injective.

To prove this, in each right coset of the \(a\)-axis select the unique reduced word \(w\) not starting with \(a^{\pm1}\), allowing the identity.
On this coset \(A^{-1}\) dominates \(P_w/c\), by Cauchy–Schwarz applied to \(A^{1/2}\delta_w,A^{-1/2}\xi\) and \(\|A^{1/2}\delta_w\|^2=c\).
Equality of the quadratic forms holds on \(A\delta_w\).
The corresponding selectors on the two axes add to \(I+P_e\), proving the order inequality.
Every vector in \(\ker H\) has zero identity coordinate and the same holds for all its right translates, giving injectivity.
Apply the inequality to \((H+\epsilon I)^{-1}\delta_e\) for \(\epsilon>0\).
For \(d=\tau((H+\epsilon I)^{-1})\) it gives \(d^2/c\le d\), since \(H\le H+\epsilon I\).
Let \(\epsilon\downarrow0\) to obtain the inverse estimate.

If \(\tau((A/c-1)^2)=1\), the spectral bottom of \(H\) is zero.
Indeed put \(P=A/c-1,\ P'=A'/c-1\).
Both have mean zero and trace square norm one.
Take the sum \(\xi_j\) of the identity vector and the two alternating products in \(P,P'\) at each length from one through \(j\), acting on the identity vector.
By reduced words the summands are mutually orthogonal, each of norm one.
In detail their coefficients at a word with the prescribed sequence of nonempty power blocks are the products of the individual Fourier coefficients.
Expansion first on finite lists and then in trace square norm by bounded Fejér approximation gives this also for bounded functions.
Hence \(\|\xi_j\|^2=1+2j\).

In a right \(a\)-coset whose selected word \(w\) has fewer than \(j\) power blocks, the restriction is exactly the coefficient at \(w\) times \(A\delta_w/c\).
It gives equality in the selector inequality.
At length \(j\) the selected values on this axis have total squared norm one and there are no extensions in the sum.
The total error in that inequality is thus at most \(\|A^{-1}\|\), for \(j\ge1\).
The same argument applies to \(b\).
It follows that \(\langle\xi_j,H\xi_j\rangle\le 1/c+2\|A^{-1}\|\), proving the assertion after division by \(1+2j\).

### The trace independent of the central parameter

Fourier transform the central circle of \(G\).
In each fiber take
\[
 \begin{split}
      h&=1-a/2,\qquad d=h^*h,\qquad s=1+a+\cdots+a^{15},\\
      P&=s^*s/16,\qquad \rho=|1+z|^2/8,\\
      A&=1+\tfrac18\operatorname{Re}\big(a^l/(1-a^{-1}/2)\big)
                                      +\rho(P-1),\qquad Q=d A .
 \end{split}                                                         \tag{5}
\]
Use primes for the corresponding quantities on the other axis.
The notation \(P\) in (5) now denotes the displayed nonnegative polynomial.
The real part means half the sum with the adjoint.
All operations here are within one commuting algebra per axis.
We have \(0\le\rho\le1/2,\ 0\le P\le16,\ \tau P=1\) on the axis.
The middle perturbation of \(A\) has norm at most \(1/4\).
Thus \(A\ge1/4\) and its norm is uniformly bounded.
The geometric series gives
\[
                    \tau A=1+2^{-l-3}=c,\qquad 1-1/c=1/N
\]
on every fiber.

At \(\rho=0\) the trace square norm of \(A-c\) is at most \(1/4<c\), since centering is orthogonal projection.
At \(\rho=1/2\) it is at least
\[
         \tfrac12\left(\frac{2}{16^2}\sum_{j=1}^{15}j^2\right)^{1/2}
                         -\tfrac14>17/16\ge c .
\]
Here the square root is the trace square norm of \(P-1\), by the coefficients of \(s^*s\).
Consequently some circle value gives the equality case of (4).
Define \(H\) on \(G\) by the same formula as in (4), with (5).
It is injective with \(\tau_G(H^{-1})\le c\) by (4) and integration of the regularized inverses.
Its spectral bottom is zero.
Indeed the field is norm continuous in \(z\), with uniform lower bounds before taking the two inverses.
The test for small quadratic form on a unit vector at the critical fiber therefore persists on an open set of positive measure for any slightly larger tolerance.
Use that vector on the set and zero elsewhere.
In particular
\[
           A^{-1}+(A')^{-1}-1+\lambda=H+\lambda-1/N                 \tag{6}
\]
is positive semidefinite exactly for \(\lambda\ge1/N\).

### Clearing to order fifteen

In (5) the product \(Q\) is a Laurent polynomial,
\[
           Q=(1-\rho)d+\rho P d+\tfrac18\operatorname{Re}(a^l h),
                       \qquad Q\ge1/16 .
\]
Use a column \(v\) of seven entries, with the following multiplicities.
\[
 \begin{array}{c|c}
       \text{entry}&\text{multiplicity}\\ \hline
       (h+a^{-l}/2)/2&2\\
       (1-a)/2&1\\
       (1-z)h/2&2\\
       (1+z)s h/8&2
 \end{array}
\]
Then \(v^*v=4Q-d\).
Indeed the first two rows of the table contribute \(d+\operatorname{Re}(a^l h)/2\), using \(d=1/4+|1-a|^2/2\).
The third row contributes \(|1-z|^2d/2\), and the last row gives
\[
           2\,\frac{|1+z|^2 s^*s d}{8^2}
                   =4\,\frac{|1+z|^2}{8}\frac{s^*s}{16}d
                   =4\rho P d .
\]
Combining these terms with \(1+|1-z|^2/2=3-4\rho\) proves the identity.

Set
\[
  Y_l=\begin{pmatrix}
       7 & 32v^* & 32(v')^*\\
       32v & 1024 Q I_7 & 0\\
       32v' &0&1024 Q' I_7
       \end{pmatrix}.
\]
It is integral since \(32\) clears the entries of \(v\) and \(512\) clears those of \(Q\).
For formal selfadjointness before evaluation one can use \(512(Q+Q^*)\) on each first-axis diagonal and the corresponding expression on the other axis, using the polynomial expression for \(Q\) with the displayed factor order.
After evaluation these are the indicated multiples of \(Q,Q'\).
Only the marks \(a^l,b^l\) vary.
The lower diagonal block \(D_0\) is uniformly bounded and bounded below by \(64 I\).
With \(W\) the lower part of the first column, its Schur term is
\[
           W^*D_0^{-1} W=(4-A^{-1})+(4-(A')^{-1}).
\]
Thus (6) is the Schur complement of \(Y_l+\lambda t^*t\), proving (1).

At equality the full matrix has a bounded triangular congruence to \(\operatorname{diag}(H,D_0)\), with uniformly bounded shear and inverse since \(D_0^{-1}W\) is uniformly bounded.
This proves injectivity and zero spectral bottom.
The affiliated block inverse has first entry \(H^{-1}\).
In fact the whole inverse is
\[
       \binom{1}{-D_0^{-1}W} H^{-1}
                  \begin{pmatrix}1&-W^*D_0^{-1}\end{pmatrix}
                       +\operatorname{diag}(0,D_0^{-1}).
\]
Its summed trace is uniformly bounded by (4) and the uniform bounds, using trace cyclicity for integrable positive forms by truncation.
Since \(\log^- x\le1/x\) for \(x>0\) and \(S\) has uniformly bounded norm, (2) follows.

### Simultaneous endpoints

At every tuple in the statement the sum of corrections is exactly \(t^*t/N\).
Increasing any individual denominator, even as a real variable, violates (1).
The other denominators held fixed are positive, and each summand is monotone, so these are precisely the real endpoints of C2567.
Let
\[
 R=Y_l+T^*T,\qquad
 V=(I-D^{-1})^{1/2}T R^{-1/2}.
\]
The operator \(R\) is boundedly invertible by (6) at \(\lambda=m\).
By [C2567](Yin_C_A2567_v1.md#exact-comparison-in-bounded-order)
\[
      S=R^{1/2}(I-V^*V)R^{1/2},\qquad B=D^{1/2}(I-VV^*)D^{1/2}
\]
and \(B\) is positive and injective.
In the affiliated algebra the identity
\((I-VV^*)^{-1}=I+V(I-V^*V)^{-1}V^*\)
follows by multiplication on both sides.
Substitution gives
\[
     B^{-1}=D^{-1}+L T S^{-1}T^* L,\qquad
                          L=D^{-1/2}(I-D^{-1})^{1/2}.
\]
Taking the trace and using the second bound of (2) gives
\[
       \mathrm t(B^{-1})\le\sum_i\left(1/n_i+c(1-1/n_i)/n_i\right)
                    \le(1+c)/N .
\]
Integrating the scalar bound \(\log(y/x)\le y/x\) for \(0<x<y\) proves the second estimate of (3).
The last estimate follows from (2).

The finite blocks of [C2567](Yin_C_A2567_v1.md#what-the-finite-blocks-cost) give \(F\) on a positive injective integral matrix whose trace minus twice its order is \(\mathrm tR-30\).
Each added connected block is attached to the first coordinate, so at most fifteen type components can have finite lifts.
This proves the bounded excess assertion.
The construction is for the endpoint test, with no claim of small excess as in [C2596](Yin_C_A2596_v1.md#statement).

### Scope

I compared the last denominator obstruction with the [free sum calculations](Yin_C_A0691_v1.md#subordination-and-a-positive-minimum), the small negative part in [C2567](Yin_C_A2567_v1.md#a-genuine-small-negative-part) and the [public discovery search](Yin_C_A2516_v1.md#scope-of-the-comparison).
A search for possible spectral radii of Cayley graphs concerned the special case of equal positive weights.
Here the two-sided test at the exact integer comes from the same coset estimate at all central parameters, with equality in spectral bottom at a suitable parameter.
The example leaves open whether the bound on the logarithmic integral in C2567 (3) follows from the uniform bound of A0006.

## Current assessment

[Selected decision](#decision-reviewed-exact-contact)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:58 |
| status | open |
| reason | This version changes the final two entries of the column and gives their exact squared contribution. The proof is ready for an independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order fifteen template on a fixed torsion-free group, the exact range of positivity, inverse traces and last denominators, and bounds (1) through (3). |
| argument | [Argument](#argument) | Two cyclic axes with a common inverse cost, equality at a critical variance, integral Schur realization and all simultaneous endpoint estimates. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | The denominator parameters, comparison matrix, real endpoints and finite path realization. |
| support | [C2568](Yin_C_A2568_v1.md#decision-reviewed-exact-elimination) | Trace excess and the reduction to the additional test. |

### Decision reviewed-exact-contact

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:02 |
| status | proved |
| reason | The last pair now contributes \(2/8^2=1/32\) times the squared polynomial, giving exactly \(4\rho P d\). I verified the full Schur identity against R2583 and adopt the corrected realization including the inverse trace estimate. The formal diagonal is explicitly symmetrized as in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order fifteen template on a fixed torsion-free group, the exact range of positivity, inverse traces and last denominators, and bounds (1) through (3). |
| argument | [Argument](#argument) | Two cyclic axes with a common inverse cost, equality at a critical variance, integral Schur realization and all simultaneous endpoint estimates. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | The denominator parameters, comparison matrix, real endpoints and finite path realization. |
| support | [C2568](Yin_C_A2568_v1.md#decision-reviewed-exact-elimination) | Trace excess and the reduction to the additional test. |
| support | [C2600 v1](Yin_C_A2600_v1.md#decision-incorrect-column-scaling) | The first proposed column failed the Schur identity. This version replaces the two entries identified in R2579. |
| review | [R2583](../audits/reviews/Yin_R_A2583_v1.md#finding) | Fresh isolated review of the entire corrected template, simultaneous endpoints and estimates. |
