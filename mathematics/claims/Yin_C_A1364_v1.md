---
author: Yin
---
# Unbounded idempotents and the cost of reading binary addresses on the circle

Two tests with disjoint exact kernels can have nearly the same kernel on a small spectral interval.
For one fixed rational expression on the infinite cyclic group, the supremum of the total logarithmic accuracy of inexact addresses of length \(m\) is \(2\log m+O(1)\) with the bounded tests in [C1362](Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix).
The lower bound needs no dependence of a test on previous answers.
In a second construction, allowing that dependence gives an infinite sum even when we charge the operator norm of the original unbounded residual on every assigned subspace.
The successive products of the gates can nevertheless vanish on these very addresses.

This project deduction was developed by a delegated researcher for Yin on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It tests the necessity of separation in the binary reading estimates.
The calculations below do not require those estimates.

## Statement

### A single rational operator

Let \(z\) generate the infinite cyclic group \(H\).
Use the Fourier representation of left convolution with \(z=e^{2\pi\mathrm i\theta}\), \(0\le\theta<1\), and the sum \(\mathrm t\) of the two diagonal group traces, given by integration of the ordinary matrix trace.
For \(n\ge1\) set
\[
 s_n=1-z^n,\qquad
 T_n=\begin{pmatrix}0&s_n^{-1}\\0&1\end{pmatrix},\qquad
 A_{n,a}=T_n-aI_2,\qquad
 D_{n,a}=I_2-(I_2+A_{n,a}^*A_{n,a})^{-1}
                  \quad (a=0,1).                                   \tag{1}
\]
The inverse of \(s_n\) is an actual affiliated inverse since \(s_n\) is nonzero almost everywhere.
Each \(T_n\) is an unbounded idempotent.
Only one group label \(z^n\) varies in a fixed expression.
The positive contractions \(D_{n,0},D_{n,1}\) have disjoint kernels, but their sum has no strictly positive scalar lower bound, even for one \(n\).

Consider a complete binary tree with words of common length \(m\ge1\), or infinite sequences for \(m=\infty\).
At each proper finite prefix \(v\) choose a positive integer \(n(v)\).
Reading bit \(a\) after \(v\) uses \(D_{n(v),a}\).
An address is exact if the intersection of the chosen kernels is nonzero.
Take a finite or countable family of readings \(j\) with inexact addresses \(b_j\), allowing repetitions.
Use positive nonzero weights \(h_j\in M_2(\mathcal N(H))\) with \(\sum_j h_j\le I_2\), and define
\[
 w_j=\mathrm t(h_j),\qquad
 u_j=\sup_{va\,\text{prefix of }b_j}
                         \frac{\mathrm t(h_j D_{n(v),a})}{w_j}.     \tag{2}
\]
For a projection \(h_j\) also write
\[
                e_j=\sup_{va\,\text{prefix of }b_j}
                                  \|A_{n(v),a}h_j\| ,               \tag{3}
\]
with value \(+\infty\) if any restriction is unbounded.
All projections used in the constructions have ranges in the domains of the required operators.

### Finite and infinite lengths

For finite \(m\), taking the supremum over trees and readings just specified gives
\[
                 \sup\sum_j w_j\log(1/u_j)=2\log m+O(1).            \tag{4}
\]
The lower bound up to the additive constant holds with the same operator at every prefix of a given depth and mutually orthogonal projections.

There is also one infinite tree and a sequence of mutually orthogonal projections \(h_i\), one for each address with its only one in position \(i\ge1\), such that
\[
  0<e_i<1,\qquad e_i\rightarrow0,\qquad
  \sum_i w_i\log(1/e_i)=\infty,\qquad
  \sum_i w_i\log(1/u_i)=\infty .                                    \tag{5}
\]
For a finite variant, at all sufficiently large \(m\) there is a family at length \(m+1\) of total weight bounded below by an absolute positive constant, with all \(e_i=O(1/\log m)\) and all \(u_i=O(1/(m\log^2m))\).
In (5) and its finite variant use \(T_1\) after the first one and place the varying powers on the all-zero path.

## Argument

### The two tests

Set \(s=s_n\), \(v_s=(1,s)^{\mathsf T}\), and let \(p_s\) be the orthogonal projection onto \(\mathbb C v_s\) at each point of the circle.
Let \(q\) be the second coordinate projection.
The nonzero squared singular value of either residual in (1) is \(1+|s|^{-2}\).
Their kernels are the first coordinate and \(\mathbb C v_s\), respectively.
It follows that
\[
 D_{n,0}=c_s q,\qquad D_{n,1}=c_s(I_2-p_s),\qquad
          c_s=\frac{1+|s|^2}{1+2|s|^2}\in[1/2,1].                 \tag{6}
\]
Thus the two kernels have zero intersection, and on the first coordinate the sum has quadratic form \(|s|^2/(1+2|s|^2)\).
This is arbitrarily small on sets of positive measure.
Unboundedness of \(T_n\) follows from the same small values of \(|s|\), and idempotence follows by multiplication.

### An upper bound for every tree

A zero answer forces the first coordinate for an exact reading.
A one answer forces the line \(\mathbb C v_s\).
These lines for two different integers coincide only on a null set, since two distinct powers of \(z\) agree at only finitely many points.
Thus an inexact reading first conflicts with its first answer at a definite position.
For an initial zero, the conflict is a one.
For an initial one, the conflict is a zero or a one with a different integer.
Until that position the path consists entirely of copies of the initial bit.
This gives at most \(3m\) choices for the first conflict, including the initial bit and the conflicting bit.
Each choice fixes both tests.

For the two conflicting tests their sum is bounded below by
\[
                           |1-z^l|^2 I_2/200                         \tag{7}
\]
for a fixed positive integer \(l\) depending on the pair.
Indeed for a zero and a one the determinant of their sum is the product of the two factors \(c_s\) from (6) times \(|s_n|^2/(1+|s_n|^2)\), with \(n\) the integer of the one.
For two ones it is that product times
\[
                   \frac{|s_n-s_{n'}|^2}
                   {(1+|s_n|^2)(1+|s_{n'}|^2)} .
\]
These formulas follow by taking the squared determinant of the two unit columns spanning the ranges of the rank-one projections.
Use \(l=n\) or \(l=|n-n'|\), respectively, the bounds \(|s_n|\le2\) and an upper bound of two on the larger eigenvalue.
This proves (7) and also shows that \(u_j>0\).

Fix a choice of first conflict and restrict to its readings with \(u_j\le x\), for \(0<x\le1\).
By (2) and (7), \(\mathrm t(h_j|1-z^l|^2)\le400x w_j\).
Hence at least half the weight of each reading lies on \(|1-z^l|^2\le800x\).
Here the weight on a set is the integral there of the matrix trace of \(h_j\).
For \(y\in[0,1]\) the chord estimate is
\[
               4\operatorname{dist}(y,\mathbb Z)
                 \le |1-e^{2\pi\mathrm i y}|
                 \le 2\pi\operatorname{dist}(y,\mathbb Z).
\]
Since \(z^l\) is Haar, the indicated set has measure at most \(\sqrt{800x}/2\).
The trace of the sum of the weights at each point is at most two.
Thus the total weight for this choice is at most \(C\sqrt x\) for an absolute \(C\), and the total \(W(x)\) for all readings with \(u_j\le x\) is at most \(3Cm\sqrt x\).

For every reading with a zero bit, (6) gives \(\mathrm t(h_j q)\le2x w_j\) when \(u_j\le x\).
The first coordinate has total weight at most one, and \(\sum_j w_j\le2\).
The only remaining possible address is the all-one word, with at most one choice of first conflict.
Consequently
\[
                 W(x)\le 1+4x+C\sqrt x .
\]
Integrate \(W(e^{-t})\) first up to \(2\log m\) using this bound and then to infinity using \(3Cm e^{-t/2}\).
The resulting estimate \(2\log m+O(1)\) proves the upper bound in (4).

### Independent finite observations of one phase

Choose powers of two \(L_i=2^{\ell_i}\), \(\ell_i\ge1\), indexed from \(i=0\).
Put \(a_0=0\), \(a_{i+1}=a_i+\ell_i\), \(n_i=2^{a_i}\), so \(n_0=1\).
With fractional part denoted by braces, set
\[
 B_i=\left\lfloor L_i\{n_i\theta\}\right\rfloor,\qquad
 X_i=\frac{\min(B_i,L_i-1-B_i)}{L_i},\qquad
 \delta_i=|s_{n_i}|.
\]
The integers \(B_i\) use disjoint consecutive blocks of binary digits of \(\theta\).
For any finite initial collection each prescribed string of blocks is a dyadic interval of length \(\prod_i L_i^{-1}\), up to null endpoints.
Thus the \(X_i\)'s are independent, with mass \(2/L_i\) at each of \(0,1/L_i,\ldots,1/2-1/L_i\).
The distance of \(n_i\theta\) to the nearest integer lies between \(X_i\) and \(X_i+1/L_i\).
In particular
\[
        4X_i\le\delta_i\le2\pi(X_i+1/L_i),\qquad
        \Pr(X_i>y)\le1-2y\quad(0\le y\le1/2).                      \tag{8}
\]
Only the rounded quantities need to be independent.

### Attaining the finite bound

Take \(m\ge2\) and use \(T_{n_i}\) in position \(i\), \(1\le i\le m\), independently of the prefix.
Choose all \(L_i\ge m\).
Partition the circle according to the least index \(i\) minimizing \(X_i\) among those positions.
On this set use the first coordinate projection as \(h_i\), extended by zero, and omit null sets.
Use the address with its only one at \(i\).
It is inexact and the other positions have zero error on \(h_i\).
By (6) and (8),
\[
 \sum_i w_i u_i\le 4\pi^2\,\mathbb E\left[\left(\min_{1\le i\le m}X_i+1/m\right)^2\right]
                  =O(m^{-2}).
\]
Indeed the minimum has upper tail at most \(e^{-2my}\) for \(y\ge0\), so its second moment is at most \(1/(2m^2)\).
Since \(\sum_i w_i=1\), convexity of \(-\log\) proves the lower bound in (4).
The original residual for the one bit in this construction has norm one on the first coordinate.
We next make even the original residuals small.

### A first occurrence with small operator errors

Use all positive indices for the infinite construction, or a subset \(I\) of \(1,\ldots,m\) for the finite variant.
In the infinite case write \(I=\mathbb N_{\ge1}\).
Choose numbers \(0<r_i\le1/8\) for \(i\in I\) satisfying
\[
                     \sum_{i\in I}r_i/i\le1/8 .                     \tag{9}
\]
In (8) choose \(L_i\ge2^{i+6}\) for every \(i\ge0\) used, and \(L_i\ge64i/r_i\) for \(i\in I\).
Define \(M_i=\min_{0\le j<i}X_j\), including the observation at \(n_0=1\).
At position \(i\in I\) declare a hit if
\[
  \frac1{8i}\le M_i\le\frac2i,\qquad
              \frac{r_i M_i}{2}\le X_i,\qquad
                   X_i+1/L_i\le r_i M_i .                           \tag{10}
\]
Use the event \(E_i\) that this hit is the first among indices in \(I\).
We claim
\[
                         \frac{r_i}{32i}\le\Pr(E_i)\le\frac{r_i}{i}.
                                                                         \tag{11}
\]

Condition on all earlier blocks.
When \(M_i\) lies in the prescribed interval, the conditional hit probability is
\[
 \frac2{L_i}\big(\lfloor L_i r_i M_i\rfloor
                     -\lceil L_i r_i M_i/2\rceil\big)_+ .
\]
Indeed a permitted integer \(L_i X_i\) starts at the displayed ceiling and is strictly below the displayed floor.
The range stays in the grid of (8) since \(r_i M_i\le1/16\).
This probability lies between \(r_i M_i-4/L_i\) and \(r_i M_i\), hence is at least \(r_i/(16i)\).
Outside the interval the probability is zero.
By independence and (8), \(\Pr(M_i>y)\le e^{-2iy}\) for \(y\ge0\), so \(\mathbb E M_i\le1/(2i)\).
In particular the unconditional hit probability is at most \(r_i/i\).

By the grid law and a union bound,
\[
   \Pr(M_i<1/(8i))\le 1/4+\sum_{j<i}2/L_j\le5/16,\qquad
                       \Pr(M_i>2/i)\le e^{-4}<1/16 .
\]
By (9) the probability of any preceding hit is at most \(1/8\).
Thus with probability at least \(1/2\) in the earlier blocks there is no preceding hit and \(M_i\) is in the prescribed interval.
The conditional lower bound gives (11).

At position \(i\) before any one occurs in the word, the tree uses \(T_{n_i}\).
After a one occurs it uses \(T_{n_0}=T_1\) at every remaining step.
In the finite variant also use \(T_1\) in the extra last position \(m+1\).
On \(E_i\) take the rank-one projection onto the line of \(v_{s_{n_i}}\) and extend it by zero to give \(h_i\).
The events are disjoint, so the projections are mutually orthogonal with \(w_i=\Pr(E_i)\).
The reading has its only one at \(i\).
Its one bit is exact on this range, while the subsequent zero requires the first coordinate, so the full address is inexact.

Put \(s=s_{n_i}\) on \(E_i\).
Every zero position uses \(T_{n_j}\) for some \(0\le j<i\).
By (8) and (10),
\[
    \delta_j\ge4 M_i,\qquad
            2r_i M_i\le |s|\le2\pi r_i M_i,\qquad
                  T_{n_j}v_s=(s/s_{n_j},s)^{\mathsf T}.
\]
Thus \(|s/s_{n_j}|\le\pi r_i/2\) and \(|s|\le\pi r_i\).
The restricted norm is at most \(4r_i\), including after the switch back to \(T_1\).
The one position has zero residual.
These are bounded restrictions on their full indicated subspaces, by pointwise multiplication and \(\|v_s\|\ge1\).
At least one zero is read, and \(s\ne0\) on \(E_i\), so \(0<e_i\le4r_i\).
Also (6) gives at every zero position a quadratic form on \(v_s/\|v_s\|\) between \(|s|^2/10\) and \(|s|^2\).
It follows that
\[
                  \frac{r_i^2}{160i^2}\le u_i
                                \le\frac{16\pi^2r_i^2}{i^2}.        \tag{12}
\]
In particular the normalization in (2) does not introduce any extra factor of the event probability.

### Choosing the accuracies

For the infinite tree set
\[
           r_i=\frac{1}{32(1+\log i)(1+\log(1+\log i))^2}.
\]
Condition (9) holds by integrating the decreasing summand, with the substitution \(y=1+\log(1+\log x)\).
The sum of \(r_i/i\) is at most \(2/32\).
In contrast
\[
                \sum_{i\ge1}\frac{r_i}{i}\log\frac1{4r_i}=\infty ,
\]
since the logarithm dominates \(1+\log(1+\log i)\), giving a divergent integral with the same substitution.
Together with (11) and \(e_i\le4r_i\) this proves the first divergence in (5).
For a projection, \(u_i\le e_i^2\) by (1), since \(D_{n,a}\) is bounded above in quadratic form by \(A_{n,a}^*A_{n,a}\).
This gives the second divergence.

For finite \(m\) take \(I=\{\lceil\sqrt m\rceil,\ldots,m\}\) and \(r_i=1/(32(1+\log m))\) there.
Now (9) follows from the harmonic sum bound, and (11) gives total weight bounded away from zero since \(\sum_{i\in I}1/i\) is asymptotic to \(\tfrac12\log m\).
The estimates for \(e_i\) and (12) give the stated finite variant.

## What the readings do not implement

The large errors in products are already visible in a two-step calculation.
For all \(n,l\) one has \(T_nT_l=T_n\), so \(T_n(I_2-T_l)=0\).
If a zero is implemented by \(I_2-T_l\) and then a one by \(T_n\), their chronological product annihilates the whole input.
In particular the prescribed paths for \(i>1\) in (5) disappear, despite the separate small residuals on the original input.
A circuit using these gates would need to control propagation of the residuals as well as their sizes at the input.

There is a separate restriction on the length at a prescribed depth.
Suppose inexact readings of total weight at least \(P^{-1+\eta}\) have weighted mean error in (2) at most \(e^{-cP}\), with fixed \(c,\eta>0\).
Convexity gives total logarithmic accuracy at least \(cP^\eta\), so (4) forces \(m\ge\exp(cP^\eta/2-O(1))\).
Thus even this unbounded expression cannot retain that weight at that accuracy with only polynomially many bits.
This tests the scale of [C1114, (6)](Yin_C_A1114_v1.md#one-group-and-all-scales) only for an implementation requiring such errors on its individual addresses.

The projections assigning the readings are measurable functions, and the number of powers tested in (4) grows with \(m\).
Neither construction gives a single integral matrix with divergent negative logarithmic integral.
In fact the cyclic group has integral ranks and the determinant sign bound.
For an integral Laurent matrix take a nonzero minor of generic rank, unless the matrix is zero.
It gives that rank almost everywhere, and the product of the positive singular values dominates the absolute value of the minor by the exterior power norm.
The minor has nonnegative mean logarithm by the [circle calculation used in C542](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices).
Thus (5) concerns a limitation of the address estimate and leaves the torsion-free determinant problem open.

## Current assessment

[Selected decision](#decision-reviewed-unbounded-readings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:17 |
| status | open |
| reason | The sharp finite estimate, the infinite construction with small errors on the assigned subspaces and the product obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The idempotents in (1), the error conventions, the sharp growth in (4), both divergences in (5) and the finite variant. |
| argument | [Argument](#argument) | First conflicting tests, independent rounded phases, the assigned projections, the first hit estimates and the original operator errors. |
| argument | [Limits](#what-the-readings-do-not-implement) | Vanishing of chronological paths, the length bound and the cyclic determinant comparison. |
| dependency | [C542](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | The integer Laurent minor and circle bound, used only for the final cyclic comparison. |
| support | [C1362](Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix) | The bounded tests of an unbounded reading and the separation hypothesis whose role is tested here. |
| support | [C1114](Yin_C_A1114_v1.md#one-group-and-all-scales) | The weight and depth under discussion in the length comparison. |

### Decision reviewed-unbounded-readings

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:40 |
| status | proved |
| reason | I accept the sharp logarithmic estimate and the construction using first hits. Their successive products can vanish despite the small individual errors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The idempotents in (1), the error conventions, the sharp growth in (4), both divergences in (5) and the finite variant. |
| argument | [Argument](#argument) | First conflicting tests, independent rounded phases, the assigned projections, the first hit estimates and the original operator errors. |
| argument | [Limits](#what-the-readings-do-not-implement) | Vanishing of chronological paths, the length bound and the cyclic determinant comparison. |
| dependency | [C542](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | The integer Laurent minor and circle bound, used only for the final cyclic comparison. |
| support | [C1362](Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix) | The bounded tests of an unbounded reading and the separation hypothesis whose role is tested here. |
| support | [C1114](Yin_C_A1114_v1.md#one-group-and-all-scales) | The weight and depth under discussion in the length comparison. |
| review | [R1320](../audits/reviews/Yin_R_A1320_v1.md#finding) | Finite upper and lower bounds, countable example, operator norm errors and chronological products. |
