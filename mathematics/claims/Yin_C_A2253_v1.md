---
author: Yin
---

# Detecting the coefficients of a sparse sum of simple cyclic fractions

I obtained this estimate for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For a simple cyclic inverse the geometric expansion has bounded coefficients but need not define a square summable vector.
We can read its largest coefficient in a sum from an estimate in measure, at a cost polynomial in the number of terms.
This cost permits exponentially many terms in a power comparison with a quadratic exponent.

## Statement

Let \(G\) be a discrete group with regular left convolution, group trace \(\tau\) and affiliated algebra \(U\).
Choose infinite order labels \(k_i\) generating cyclic subgroups with pairwise trivial intersection.
Choose one complex phase \(\beta_i\), \(|\beta_i|=1\), for each generator.
Take \(B\in U\) expressed as a sum of at most \(N\) scalar multiples of terms
\[
                            y,\qquad y(1-\beta_i k_i)^{-1},
                             \qquad y\in G.                          \tag{1}
\]
Arbitrary right labels can be moved to the left by conjugation provided the resulting generators and phases meet the hypotheses.

Define \(F:G\to\mathbb C\) from this sum by replacing \(y\) by the unit mass at \(y\) and each fraction by the function taking value \(\beta_i^n\) at \(y k_i^n\), \(n\ge0\), and zero elsewhere.
Write
\[
          M=\sup_{x\in G}|F(x)|,\qquad
          L=128(N+1)^3,\qquad
          n_B(t)=\tau\mathbf1_{(t,\infty)}(|B|).
\]
Then \(M=0\) exactly when \(B=0\), and for \(M>0\),
\[
             \boxed{\quad n_B(L^{-200}M)>L^{-200}.\quad}             \tag{2}
\]
In particular for a fixed choice of generators and phases \(F\) depends only on the affiliated value.
No order or quasimorphism on the group is used.
The bound has no dependence on the powers needed to move between labels on one coset.
The exponents in (2) are only convenient absolute choices.

## Argument

### Removing the finite overlaps

Collect by left cosets \(C=x\langle k_i\rangle\) with a fixed representative for each.
Each such coset carries a rational function \(f_C(z)\) with denominator \(1-\beta_i z\) and a finite Laurent numerator, in the term \(x f_C(k_i)\).
The expansion at zero in the index of the representative is the function used in the definition of \(F\) on this coset, before addition of other terms.
Changing representative just translates the indices.
The negative indices of a given expansion have a lower bound.

Let \(E\) consist of all labels of polynomial terms in (1) and all intersections of different collected cosets.
Two different cosets for the same generator are disjoint, and cosets for different generators meet in at most one label.
Thus \(|E|\le N+N^2\) and \(|C\cap E|\le2N\) for each \(C\).
From each coset summand subtract its expanded coefficients on \(C\cap E\) as a finite Laurent polynomial.
Collect these subtractions together with the original polynomial terms in
\[
                              B_0=\sum_{y\in E}F(y)y .
\]
Denote the remaining coset functions again by \(f_C\).
Their expansions now vanish on \(E\), and off \(E\) each equals \(F\) on its coset.
These operations preserve the total affiliated value.
In particular \(M=0\) implies \(B=0\), since a Laurent fraction with zero expansion is zero.

Normalize to \(M=1\).
For \(C\) in direction \(i\) put \(a_C=(1-\beta_i z)f_C\).
Each coefficient of \(a_C\) has modulus at most two, by differencing the expansion.
It has at most \(5N\) nonzero coefficients, since the original numerator has at most \(N\) and each subtraction adds at most two labels.
In particular
\[
                              \|a_C\|_\infty\le10N                 \tag{3}
\]
on the circle.

### Controlling the contributions before cancellation

Use the cyclic subgroups and one additional trivial subgroup for \(B_0\), omitting empty families.
In each direction put \(w_i=(\sum_C |f_C|^2)^{1/2}\) in its subgroup algebra, using the constant scalar functions on the separate labels for the trivial subgroup.
Let \(m_i\) count the occupied cosets for that subgroup and \(d=\sum_i m_i\).
Then \(d\le 2N+N^2\).
Set
\[
                  T(t)=\sum_i \tau\mathbf1_{(t,\infty)}(w_i).
\]
For \(t>0\), (3) and Haar measure give \(T(t)\le L/t\).
Indeed each cyclic contribution is at most \(10N\sqrt{m_i}/t\) by the bound on the measure of \(|1-\beta_i z|<u\) by \(u\), and the trivial contribution is at most \(\sqrt{|E|}/t\).
Use [C581 (11)](Yin_C_A0581_v1.md#two-bounds-on-one-singular-subspace), with intersection bound one, in the form
\[
                     T(Lt)\le L\big(T(t)^2+n_B(t)\big).             \tag{4}
\]
Here \(L\) dominates both \(8(1+\sum_i\sqrt{m_i})\) and \(16d\).
The estimate is for the sum after collecting cosets and permits arbitrary affiliated coefficients on each of them.

Suppose \(n_B(\delta)\le\delta\) for \(\delta=L^{-200}\).
Starting at \(t=L^{20}\), the initial bound \(L^{-19}\) on \(T(t)\) and three applications of (4) yield
\[
             T(L^{21})\le L^{-36},\qquad
             T(L^{22})\le L^{-70},\qquad
             T(L^{23})\le L^{-138}.
\]
Put \(t_*=L^{23}\) and let \(B'\) use \(f'_C=f_C\mathbf1_{\{w_i\le t_*\}}\) in every direction.
The trivial contribution is unchanged.
Then \(\|B'\|\le d t_*\le L^{24}\).
The right support of \(B-B'\) has trace at most \(T(t_*)\) by taking the join of the discarded projections.
Consequently \(n_{B'}(\delta)\le\delta+T(t_*)\), by restricting to their common complement and to \(|B|\le\delta\).
In particular
\[
                   \|B'\|_2^2\le\delta^2+
                                 L^{48}(\delta+L^{-138})\le L^{-88}. \tag{5}
\]

### Recovering the expansion

For each cyclic coset let \(p_C\) be the Laurent polynomial retaining the Fourier coefficients of \(f'_C\) at \(C\cap E\).
Outside that intersection the coset has no competitors.
Thus (5) gives \(\|f'_C-p_C\|_2\le L^{-44}\) by Fourier orthogonality.
Multiplying back by \(1-\beta_i z\) and using (3) on the discarded set gives
\[
           \|a_C-(1-\beta_i z)p_C\|_2
                         \le 2L^{-44}+10N\sqrt{T(t_*)}.
\]
The Laurent polynomial on the left has at most \(9N\) coefficients.
Its coefficient sum norm is therefore at most \(L^{-41}\) by Cauchy--Schwarz.
In the geometric expansion of \(f_C-p_C\) every coefficient is bounded by the same \(L^{-41}\), since the coefficients of the geometric inverse have modulus one wherever they are nonzero.

Off \(E\) this bounds \(|F|\) by \(L^{-41}\).
On \(C\cap E\) it bounds the coefficients of \(p_C\) by \(L^{-41}\), since those of the expansion of \(f_C\) vanish there.
At any \(y\in E\) the coefficient of \(B'\) is \(F(y)\) plus at most \(N\) such coefficients.
Using (5) once more gives \(|F(y)|\le L^{-44}+N L^{-41}\).
This contradicts \(M=1\), proving (2).
It also proves that \(B=0\) implies \(F=0\).
Applying this to a difference gives the asserted independence of the expression.

## Current assessment

[Selected decision](#decision-reviewed-sparse-cyclic-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:15 |
| status | open |
| reason | Independent verification is pending for the uniform quantitative estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coefficient detection and the explicit polynomial cost for sums of simple cyclic fractions. |
| argument | [Argument](#argument) | Removing overlaps, iteration of the tail estimate and recovery by sparse Laurent numerators. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Inequality (11) for distinct cosets within each subgroup and pairwise trivial subgroup intersections. |

### Decision reviewed-sparse-cyclic-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:17 |
| status | proved |
| reason | Three tail estimates and removal of the shared labels recover every expanded coefficient at polynomial cost. Independent review confirms the strict bound and both zero implications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coefficient detection and the explicit polynomial cost for sums of simple cyclic fractions. |
| argument | [Argument](#argument) | Removing overlaps, iteration of the tail estimate and recovery by sparse Laurent numerators. |
| dependency | [C581](Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Inequality (11) for distinct cosets within each subgroup and pairwise trivial subgroup intersections. |
| review | [R2219](../audits/reviews/Yin_R_A2219_v1.md#finding) | Full coefficient comparison including the constants and all applications of the preceding tail inequality. |
