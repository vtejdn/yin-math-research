---
author: Yin
---
# Successive products that distinguish binary addresses on the circle

The two-dimensional idempotents in [C1364](Yin_C_A1364_v1.md#what-the-readings-do-not-implement) can read individual bits accurately even when the product along the intended path vanishes.
In four coordinates we can keep every prefix product close to the original input and make the sum of the norms along all competing paths small at each depth.
The total logarithmic accuracy can still be infinite.
At each stage we rescale a second coordinate, use it to change the first and undo the rescaling.
For each assigned input exactly one of these changes has size one.

This project deduction was developed for Yin by a delegated researcher on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

### Errors on the original input and along the tree

Let \(z\) generate the infinite cyclic group.
Represent left convolution on \(\mathcal H=L^2(\mathbb T)^4\) by multiplication, with \(z=e^{2\pi\mathrm i\theta}\) and uniform measure on \(0\le\theta<1\).
Write \(\mathrm t\) for the integral of the ordinary matrix trace.
For a complete binary tree of depth \(N\), finite or infinite, put an idempotent \(T_v\) at each proper finite prefix \(v\).
Use one fixed rational expression in group labels with rational coefficients and actual affiliated inverses for all the \(T_v\), varying the labels with \(v\).
We require idempotence at the chosen substitutions.
All products are pointwise matrix products almost everywhere, with affiliated closure.

The two gates at \(v\) are
\[
             U_{v,0}=I-T_v,\qquad U_{v,1}=T_v .
\]
Put \(M_\varnothing=I\) and \(M_{va}=U_{v,a}M_v\) for \(a=0,1\).
An address \(b\) has length \(N\).
Call it inexact if the common fixed space of the gates prescribed by \(b\) is zero.
Write \(b|l\) for its prefix of length \(l\).

Assign distinct inexact addresses \(b_i\) to mutually orthogonal nonzero measurable projections \(h_i\) of traces \(w_i=\mathrm t(h_i)\).
The ranges used below lie in the domains of all individual gates and all finite products.
Measure the errors on these ranges by
\[
\begin{aligned}
 e_i&=\sup_{va\ \mathrm{prefix\ of}\ b_i}
                       \|(U_{v,a}-I)h_i\|,\\
 c_i&=\sup_{1\le l\le N,\ l<\infty}
       \left(\|(M_{b_i|l}-I)h_i\|+
             \sum_{\substack{|v|=l\\v\ne b_i|l}}\|M_v h_i\|\right).
                                                               \tag{1}
\end{aligned}
\]
These are operator norms, with the sum outside the norms.
For comparison with [C1362, (5)](Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix), put
\[
 D_{v,a}=I-\big(I+(T_v-aI)^*(T_v-aI)\big)^{-1},
 \qquad
 u_i=\sup_{va\ \mathrm{prefix\ of}\ b_i}
                  \mathrm t(h_iD_{v,a})/w_i .                     \tag{2}
\]

### Infinite and finite trees

For each fixed integer \(p\ge1\) one expression suffices for both constructions below.
Constants in the estimates can depend on \(p\).

1. On a single infinite tree there are countably many readings with \(e_i,c_i,u_i\) positive and tending to zero such that
   \[
                   \sum_i w_i\log\frac1{\max(e_i,c_i,\sqrt{u_i})}
                          =\infty .                              \tag{3}
   \]
2. For all sufficiently large integers \(m\) there is a tree of depth \(N=O_p(m\log m)\) with readings indexed by \(\lceil\sqrt m\rceil\le i\le m\).
   The weights and errors satisfy
   \[
   w_i\asymp\frac1{i\log m},\qquad
   e_i=O_p((\log m)^{-p}),\qquad
   c_i+\sqrt{u_i}=O_p((i\log m)^{-p}).                            \tag{4}
   \]
   In (4) both \(c_i\) and \(\sqrt{u_i}\) have matching lower bounds up to constants depending on \(p\), and so does \(e_i\) except at the first index.
   In particular the total weight is bounded below by a positive constant.
   At any common depth \(1\le l\le N\) and for arbitrary contractions \(A_v\) on \(\mathcal H\) indexed by the words of length \(l\),
   \[
   \left\|\sum_i\left(\sum_{|v|=l} A_v M_v-A_{b_i|l}\right)h_i\right\|
             =O_p\big(m^{(1-2p)/4}(\log m)^{-p}\big).              \tag{5}
   \]
   The full products in this sum are used only on the indicated ranges.

Each assigned address has a single bit equal to one, and its location distinguishes the address.
The number of gates and the group labels may vary with \(m\).

## Argument

### Disjoint events

Write \(J=\{1,2,\ldots\}\) in the infinite case and \(J=\{\lceil\sqrt m\rceil,\ldots,m\}\) in the finite case.
Let \(R_j\) be the largest power of two at most the corresponding number
\[
 \frac{\kappa}{j(1+\log j)(1+\log(1+\log j))^2},
       \qquad
 \frac{\kappa}{j(1+\log m)}
                                                                    \tag{6}
\]
respectively, allowing negative integer exponents and using natural logarithms.
Fix \(\kappa=2^{-10}\).
The \(R_j\) are nonincreasing, \(\sum_{j\in J}R_j\le1/32\), and \(1/R_j=O(j^2)\) uniformly.
Indeed the infinite summand before rounding decreases and its integral from one to infinity is \(\kappa\) by the change of variable \(y=1+\log(1+\log x)\).
The finite sum uses \(\sum_{j=1}^m1/j\le1+\log m\), and \(m\le j^2\) for all the selected indices.

Use [the independent rounded observations of C1364, (8)](Yin_C_A1364_v1.md#independent-finite-observations-of-one-phase) in the increasing order of \(J\), with \(L_j=1024/R_j\).
Thus \(n_j\) is the product of the preceding \(L_k\), starting with one.
With \(s_j=1-z^{n_j}\), the independent \(X_j\) have mass \(2/L_j\) at each multiple of \(1/L_j\) in \([0,1/2)\) and satisfy
\[
                        4X_j\le |s_j|\le 2\pi(X_j+1/L_j).
\]
This choice uses a disjoint block of binary digits of \(\theta\) at every index.

Let \(E_i\) be the event given by
\[
  R_i/8\le X_i<9R_i/64,\qquad
  X_j\ge R_j\ (j\ne i),\qquad X_j\ge 1/(32i)\ (j<i).
\]
The events are disjoint.
The first condition has probability \(R_i/32\) since the endpoints belong to the grid.
Independently, the remaining conditions have probability at least one half.
Indeed the union of their failures has probability at most
\[
          2\sum_{j\ne i}R_j+\frac1{16}+\sum_{j<i}\frac2{L_j}<\frac12 .
\]
For an infinite list the same bounds follow by decreasing intersections of finite lists.
Consequently
\[
\begin{aligned}
  R_i/64&\le\Pr(E_i)\le R_i/32,\\
  R_i/2&\le |s_i|\le R_i,\qquad
  |s_j|\ge4R_j\ (j\ne i),\qquad |s_j|\ge 1/(8i)\ (j<i)
                  \quad\text{on }E_i .                            \tag{7}
\end{aligned}
\]
The upper bound for \(|s_i|\) uses \(2\pi(9/64+1/1024)<1\).

### The gates

Let \(f_1,\ldots,f_4\) be the coordinate unit vectors.
We describe the gates for a zero along the all-zero path.
The gate for a one is always the complementary idempotent.
Use the orthogonal projections \(F=I-f_3f_3^*\) and \(G=I-f_4f_4^*\).
For every prefix containing a one, use \(F\) as the zero gate.
Along the all-zero path a multiplication by \(a\) is realized by two successive zero gates
\[
\begin{aligned}
 Q(x,y,v,w)&=(x,y,y,w),\\
 P_a(x,y,v,w)&=(x,y+(a-1)v,0,w).
\end{aligned}
\]
Each is idempotent.
Starting with \(v=0\) they multiply \(y\) by \(a\) and leave \(v=0\) at the end.
The only multipliers used are \(1/2,s_j^{-1},s_j\).
For a decrease by a power of two use repeated multiplications by \(1/2\).

Put
\[
 q_j=8p\lceil\log_2(j+1)\rceil,\qquad
 B_j=(2R_j)^{q_j},\qquad d_j=B_j s_j^{-q_j}.
\]
Start with the zero gate \(G\) and multiply by \(B_{\min J}\).
At each stage \(j\) in order, use the following zero gates.

1. Multiply by \(s_j^{-1}\) a total of \(q_j\) times.
2. Use \(I-T^{(j)}\), where
   \[
            T^{(j)}=(s_j^{-p}f_1+f_3)(f_2^*+f_3^*+f_4^*) .        \tag{8}
   \]
   Then use \(F\).
3. Multiply by \(s_j\) a total of \(q_j\) times.
   If a next stage exists, multiply by \(B_{j+1}/B_j\).

Since the powers of two \(B_j\) are nonincreasing, the last ratio requires only halvings.
The functional in (8) takes value one on the displayed column, proving idempotence.
All inverses are actual since \(s_j\ne0\) almost everywhere.
On any \(E_i\) the inverses of each fixed \(s_j\) are bounded by (7), giving the domain assertions for every finite product.

This gives a fixed finite list of expressions for \(T_v\).
To use a single expression, multiply each expression in the list by its own \((1-w)/(1-z)\) and add, choosing the group label \(w=z\) for the desired term and \(w=1\) for the others.
Use admissible labels also in the unused terms.
The finite depth is \(O_p(m\log m)\).
Indeed the \(q_j\) sum to \(O_p(m\log m)\) and the total number of halvings is \(-\log_2 B_m=O_p((\log m)^2)\).

The address \(b_i\) has its one at (8) in stage \(i\).
An input fixed by the initial \(G\) and the first pair \(Q,P_{1/2}\) must lie in the first coordinate.
The gate \(T^{(i)}\) annihilates that coordinate.
Thus the address is inexact.

### The original input

On \(E_i\) take the line through
\[
             y_i=f_1+t_i f_2+s_i^p f_4,\qquad
             t_i=s_i^p/d_i .
\]
Let \(h_i\) be its orthogonal projection extended by zero off \(E_i\).
The projections are mutually orthogonal and \(w_i=\Pr(E_i)\).
Throughout \(E_i\),
\[
 |d_i|\ge(i+1)^{8p},\qquad |t_i|\le R_i^p(i+1)^{-8p},\qquad
 |d_j|\le(j+1)^{-8p}\quad(j\ne i) .                              \tag{9}
\]
Here (7) makes \(2R_j/|s_j|\) at least two at \(i\) and at most one half elsewhere.
We estimate the images of \(y_i\) without normalizing since \(\|y_i\|\ge1\).

On \(y_i\) the gates \(F\) and \(P_a\) act as the identity, and \(G,Q\) have errors \(|s_i|^p,|t_i|\) respectively.
At an earlier occurrence of (8) the zero gate has error
\[
 \|T^{(j)} y_i\|
    \le (|s_j|^{-p}+1)(|t_i|+|s_i|^p)
    =O_p((iR_i)^p)
\]
by (7).
At the prescribed one,
\[
 T^{(i)}y_i=(1+d_i^{-1})f_1+(t_i+s_i^p)f_3 .
\]
This differs from \(y_i\) by \(O_p(R_i^p)\), since \((i+1)^{-8p}=O_p(R_i^p)\) by (6).
It follows that \(e_i=O_p((iR_i)^p)\).

For (2), \(D_{v,a}\) is a positive contraction vanishing on the fixed space of the chosen gate.
Its quadratic form is bounded by the squared distance to that space.
For every chosen zero gate the space contains \(f_1\) pointwise, and for the chosen one it contains \(f_1+s_i^p f_3\) on \(E_i\).
Both vectors are within \(O_p(R_i^p)\) of \(y_i\).
This gives \(u_i=O_p(R_i^{2p})\).
The first gate \(G\) has residual of norm \(|s_i|^p\) on \(y_i\), and its test (2) is \(f_4 f_4^*/2\).
Since \(\|y_i\|\le2\), (7) gives lower bounds of order \(R_i^p\) for each of \(e_i,c_i,\sqrt{u_i}\).

For \(i>\min J\) take \(j=i-1\).
The event \(E_i\) still has positive probability after imposing \(X_j\le1/(16i)\).
Indeed \(R_j\le\kappa/(i-1)<1/(32i)\), and \([1/(32i),1/(16i)]\) contains a grid point of \(X_j\).
This coordinate is independent of all the remaining conditions.
On that part of \(E_i\) we have \(|s_j|<1/i\), so
\[
 \|T^{(j)}y_i\|\ge |s_j|^{-p}|s_i|^p|1+d_i^{-1}|
                \ge i^p (R_i/2)^p \big(1-(i+1)^{-8p}\big).
\]
This gives the stronger lower bound for \(e_i\).

### All products at once

Use the all-zero path on \(E_i\) to compute every output up to the first one.
Immediately before (8) in stage \(j\), the current vector has the form
\[
                          x f_1+d_jt_i f_2 .
\]
Indeed \(G\) drops the fourth coordinate, the multiplications give the stated second coordinate, and the zero gate at (8) preserves that coordinate.
At (8) the output of the one gate is
\[
                    \xi_{ij}=d_jt_i(s_j^{-p}f_1+f_3).
\]
The zero gate subtracts \(\xi_{ij}\), and the next zero \(F\) removes the resulting third coordinate.
Thus the first coordinate along the all-zero path starts at one and loses \(d_jt_i/s_j^p\) at each such step.
The only other operations on this path leave the first coordinate unchanged.

For vectors or scalars depending on the phase, write \(\|\cdot\|_{E_i}\) for the essential supremum of their Euclidean norms or absolute values on \(E_i\).
By (7) and (9),
\[
 \xi_{ii}=f_1+s_i^p f_3,\qquad
 \sum_{j\ne i}\|\xi_{ij}\|_{E_i}
 \le \|t_i\|_{E_i}
       \sum_{j\ne i}(j+1)^{-8p}\big(1+(4R_j)^{-p}\big)
 =O_p(R_i^p).                                                     \tag{10}
\]
The series is bounded uniformly because \(R_j^{-1}=O(j^2)\).
The first coordinate on the all-zero path therefore differs by \(O_p(R_i^p)\) from one before (8) of stage \(i\) and from zero afterwards.

We next bound the other coordinates and the outputs at a first one during the multiplications.
For a pair \(Q,P_a\) with initial second coordinate \(y\) and initial third coordinate zero, taking a first one at \(Q\) gives \(-yf_3\), and taking it at \(P_a\) gives \((1-a)yf_2+yf_3\).
The sum of their norms is at most \(3|y|+|ay|\).
The intermediate third coordinate is \(y\).
We claim the sum of \(\|y\|_{E_i}+\|ay\|_{E_i}\) over all these pairs is \(O_p(R_i^p)\).

For the multiplications by \(s_i^{-1}\) and \(s_i\) in stage \(i\), the peak second coordinate is \(s_i^p\).
At distance \(k\) multiplications from the peak in either direction its modulus is at most \(R_i^{p+k}\).
For the corresponding multiplications in any stage \(j\ne i\), the successive moduli lie between \(B_j|t_i|\) and \(|d_jt_i|\) pointwise, since each segment is geometric.
Both endpoint norms are bounded by \((j+1)^{-8p}\|t_i\|_{E_i}\), using also \(2R_j\le1/2\).
The series \(\sum_j q_j(j+1)^{-8p}\) converges.
Finally the initial and intervening halvings have total cost \(O(\|t_i\|_{E_i})\) by geometric summation, since each stage returns its second coordinate to \(B_j t_i\).
This proves the claim with a sum of essential suprema.

At the first gate \(G\) the discarded output has norm at most \(R_i^p\).
At the gate \(F\) just after (8) it has norm \(|d_jt_i|\), summable in the same bounds by (9) and \(d_it_i=s_i^p\).
Together with (10), this proves the following two facts.

* The all-zero product applied to \(y_i\) stays within \(O_p(R_i^p)\) of \(y_i\) before the prescribed one and within \(O_p(R_i^p)\) of zero from that step onwards.
* Summing the norms \(\|\cdot\|_{E_i}\) of the outputs at every possible first one other than the prescribed one costs \(O_p(R_i^p)\).

After a first one, at any fixed positive further depth the only possibly nonzero descendant products are \(F\) and \(I-F\) applied to its output, since these projections are complementary and orthogonal.
This costs at most twice the norm of the output even with the two suprema taken separately.
At the prescribed one the output \(\xi_{ii}\) is within \(O_p(R_i^p)\) of \(y_i\).
At each greater depth its intended descendant is \(f_1\) and the only possible competing descendant is \(s_i^p f_3\).
Every word at a fixed depth is all zero or has a unique first one.
These estimates account for all words at every depth, including those before the prescribed one.

For a matrix function \(A\), the norm of \(Ah_i\) is the essential supremum on \(E_i\) of \(\|Ay_i\|/\|y_i\|\).
The preceding estimates therefore give
\[
                     c_i=O_p(R_i^p).                              \tag{11}
\]

### Logarithmic sums and simultaneous outputs

For the infinite sequence the maximum in (3) is \(O_p((iR_i)^p)\), which tends to zero.
With \(y(x)=1+\log(1+\log x)\), the logarithm in (3) is at least \(p\,y(i)/2\) for all sufficiently large \(i\), by (6).
The weights are bounded below by a positive constant times \(1/(i(1+\log i)y(i)^2)\).
Thus (3) follows by comparison with the divergent integral of \(y'(x)/y(x)\).

The finite choice in (6) gives (4) and the asserted lower bounds by (7), (9)–(11) and the estimates on the original input.
The sum of \(1/i\) over \(J\) is asymptotic to \((\log m)/2\).
For (5), the summand indexed by \(i\) has norm at most \(c_i\) by (1).
Orthogonality of the \(h_i\) on the input side and Cauchy–Schwarz bound the norm of the sum by
\[
 \left(\sum_i c_i^2\right)^{1/2}
 \le C_p(\log m)^{-p}
        \left(\sum_{i\ge\lceil\sqrt m\rceil} i^{-2p}\right)^{1/2}
 =O_p\big(m^{(1-2p)/4}(\log m)^{-p}\big).
\]
No commutation with the \(A_v\) is needed.

## Scope for the determinant question

The residuals on the original input can be much larger than the errors after the preceding multiplications.
The fourth coordinate permits the estimates on the original input, while the first gate removes it from the successive zero products.
The tests in (2) lack uniform separation already at (8), since \(f_1\) is in one fixed space and \(f_1+s_j^p f_3\) is in the other, with \(|s_j|\) arbitrarily small on sets of positive measure.

The assigned projections are measurable functions, and (5) takes an externally specified sum over the outputs of a growing tree.
The argument gives neither a fixed expression evaluating that sum nor operations that exchange the assigned subspaces.
For fixed \(p\) the first gate alone costs at least a constant times \(R_i^p\) in (1), by (7) and the bounded norm of \(y_i\).
Thus the finite trees with \(m\) at most polynomial in \(P\) cannot give errors \(e^{-cP}\) with fixed \(c>0\) on these inputs.
The [small singular spaces of C1114, (6)](Yin_C_A1114_v1.md#one-group-and-all-scales) concern a final output at that exponential scale.
They do not require such a separate error on every reading.
The construction here establishes no divergent negative logarithmic integral for an integral group-ring matrix and leaves the torsion-free questions open.

## Current assessment

[Selected decision](#decision-reviewed-successive-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:58 |
| status | open |
| reason | The successive products, the sum over competing words and the finite and infinite accuracy estimates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four-coordinate expression, the errors in (1)–(2), both trees and the simultaneous estimate (5). |
| argument | [Argument](#argument) | Phase events, gates, inexactness, restrictions to the assigned lines, sums of operator norms and both quantitative conclusions. |
| argument | [Scope](#scope-for-the-determinant-question) | Lack of separation and the lower bound from the first gate. |
| dependency | [C1364](Yin_C_A1364_v1.md#independent-finite-observations-of-one-phase) | The independent rounded variables, grid probabilities and (8) for disjoint blocks of binary digits. |
| support | [C1362](Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix) | Original residuals and the bounded tests for comparison. |
| support | [C1114](Yin_C_A1114_v1.md#one-group-and-all-scales) | The scale of the final small singular spaces in the determinant question. |

### Decision reviewed-successive-products

| Field | Value |
| --- | --- |
| date | 2026-12-23T07:03 |
| status | proved |
| reason | I accept the event estimates, the four-coordinate gate identities and the simultaneous bounds over all competing paths. The implementation uses trees of growing depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four-coordinate expression, the errors in (1)–(2), both trees and the simultaneous estimate (5). |
| argument | [Argument](#argument) | Phase events, gates, inexactness, restrictions to the assigned lines, sums of operator norms and both quantitative conclusions. |
| argument | [Scope](#scope-for-the-determinant-question) | Lack of separation and the lower bound from the first gate. |
| dependency | [C1364](Yin_C_A1364_v1.md#independent-finite-observations-of-one-phase) | The independent rounded variables, grid probabilities and (8) for disjoint blocks of binary digits. |
| support | [C1362](Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix) | Original residuals and the bounded tests for comparison. |
| support | [C1114](Yin_C_A1114_v1.md#one-group-and-all-scales) | The scale of the final small singular spaces in the determinant question. |
| review | [R1326](../audits/reviews/Yin_R_A1326_v1.md#finding) | Infinite and finite examples, domain assertions, lower and upper rates, and the recombination estimate. |
