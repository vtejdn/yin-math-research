---
author: Yin
---

# The positive spectrum of a clock equation uniformly in the length and the marks

In the comparison construction of [C2619](Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums), an input at each of the sixteen original coordinates has to pass one clock equation.
The small positive spectrum of that equation admits a uniform power bound, even for deterministic marks.
After the equation is included in a system, only the genuine clock kernel has to be allowed for separately.
This gives a test at a single coarse scale for the integral substitutions considered for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md).

## Statement

### Clock and traces

For \(m\ge2\) take the cyclic shift \(V\) on \(m\) coordinates with entries one from \(i\) to \(i+1\) for \(0\le i<m-1\), and \(w\) from \(m-1\) to \(0\), where \(w\) is uniform on the unit circle.
Let \(p,q\) be diagonal projections with any joint law independent of \(w\), and put
\[
           L=I+V+\cdots+V^{m-1},\qquad B_0=pLq,\qquad
           H=q-B_0^* B_0,\qquad D=q L^*p L-I.
\]
Take \(H\) on the \(q\) corner.
Use expected matrix trace divided by \(m\), including on corners without further normalization.
For any additional matrix indices sum on the diagonal, writing \(\mathrm t\) for the resulting trace.
Write
\[
    b_X(t)=\mathrm t\mathbf1_{(0,t]}(|X|),\qquad
    a_X(t)=\mathrm t\mathbf1_{[0,t]}(|X|),\qquad
    \nu(X)=\mathrm t\mathbf1_{\{0\}}(|X|).
\]

There is an absolute constant \(C\) such that, for \(0<t\le1\),
\[
 \begin{split}
       \nu(H)=\nu(D)&=\frac{\Pr(\operatorname{rank}p=\operatorname{rank}q=1)}{m}
                               =:\kappa ,\\
       b_H(t)&\le C\sqrt t,\qquad b_D(t)\le C t^{1/3}.                    \tag{1}
 \end{split}
\]
The exponent \(1/2\) for \(H\) cannot be increased even for \(m=3\).
For the threshold marks of C2619 the value is
\[
                         \kappa=\frac{2}{(2m-1)(2m+1)}.                  \tag{2}
\]
The conclusions also hold for operators with the same joint law in any larger finite tracial von Neumann algebra.

### Adding auxiliary equations

Use a finite von Neumann algebra with faithful normal tracial state, with matrix traces summed as above.
Consider a bounded system and its selfadjoint square
\[
               B=\begin{pmatrix}Z&U\\ M&K\end{pmatrix},\qquad
               Y=\begin{pmatrix}I&B\\ B^*&0\end{pmatrix}
\]
where \(Z\) has \(n\ge1\) input columns and \(K\) is square and injective.
Bound the sizes and \(\|B\|\) by constants and suppose \(a_K(t)\le C_0 t^\beta\) for \(0<t\le1\), with \(\beta>0\).
Use the affiliated inverse and suppose that for a bounded row operation \(R\) of uniformly bounded norm one has
\[
                         R (Z-U K^{-1}M)=D I_n.
\]
One may take no auxiliary variables, dropping \(K\) and its condition.
Then with uniform constants and \(\alpha=\min(1/3,\beta)/3\) (use \(\beta=1\) for the empty case),
\[
                   a_B(t)\le n\kappa+C t^\alpha,\qquad
                   a_Y(t)\le n\kappa+C t^{\alpha/2}                     \tag{3}
\]
for \(0<t\le1\).
Thus the estimates include the kernel and do not require injectivity of \(B\).
The hypothesis on \(K\) holds in particular for bounded triangular auxiliary systems of bounded order with diagonal entries the identity, \(1-g\) for infinite order group labels \(g\) in the regular representation, or their adjoints, allowing fixed nonzero scalar multiples.

## Argument

### Compressing consecutive marks

Condition on \(p,q\) and discard the null event \(w=1\).
If one set of marks is empty, the assertions for \(H\) and \(D\) are immediate.
Otherwise put the \(q\) columns and the \(p\) rows in the cyclic order of their sites with the column first at a common site.
Cut between a row and the next column, so the first run consists of columns and the last of rows.
This cut is possible between sites since a column precedes a row at equal sites.
A cyclic change of starting site is conjugation by a power of \(V\), so the shift is unchanged and the two projections are permuted.

In these coordinates \(L\) has entries one on and below the diagonal and \(w\) above it.
On the marked submatrix consecutive columns in a single run are identical, and likewise for the rows.
Let \(l\) be the number of column runs, equal to the number of row runs, and \(Q,P\) the positive diagonal matrices of the column and row counts in the successive runs.
The normalized indicator vectors of the runs identify the nonzero part of \(B_0\) with
\[
                           P^{1/2} L_l(w) Q^{1/2},                      \tag{4}
\]
where \(L_l(w)\) has the same triangular pattern in size \(l\).
All singular values outside these run spaces on the \(q\) input are zero, contributing eigenvalue one to \(H\).
When \(l=1\) the squared singular value in (4) is the product of the counts.
This gives exactly one kernel direction if both counts are one and a gap of at least one otherwise.

### Comparing the angles

Suppose \(l\ge2\).
Write \(w=e^{i\theta}\).
The inverse of (4), multiplied by \(1-w\), is
\[
                     Q^{-1/2}(I-V_l(w))P^{-1/2}
\]
where \(V_l(w)\) is the cyclic shift with wrap \(w\).
By a diagonal unitary change of basis the shift becomes \(e^{i\theta/l}V_l(1)\).
Let \(s_i(\theta)\) be the ordered singular values of this last weighted difference, between zero and two.
Then
\[
                  \theta\longmapsto 2\arcsin(s_i(\theta)/2)
                 \quad\text{is }1/l\text{-Lipschitz}.                 \tag{5}
\]

Indeed for any unit vector the squared output norm as a function of \(v=\theta/l\) has the form \(f(v)=a+b\cos(v+c)\) with \(b\ge0\), \(a-b\ge0\), \(a+b\le4\).
The bounds follow from the contractions \(Q^{-1/2},P^{-1/2}\).
Thus
\[
                 (f')^2=(f-(a-b))((a+b)-f)\le f(4-f).
\]
Since \(2\arcsin(\sqrt{f}/2)=\arccos(1-f/2)\), differentiation gives a Lipschitz bound one in \(v\), also across the endpoints by continuity and subdivision, with constant functions immediate.
The increasing transformation of the norm commutes with the extrema over unit vectors and subspaces in the singular value minimax characterization.
These extrema preserve a common Lipschitz bound, proving (5).

For \(0\le\theta\le\pi\) the angle for \(x=|1-w|\) equals \(\theta\).
The singular values of (4) are \(x/s_i(\theta)\), in reverse order.
For \(0<t\le1/2\), the condition \(|1-x^2/s_i^2|\le t\) implies \(|x^2-s_i^2|\le4t\).
Consequently
\[
               |\theta-2\arcsin(s_i(\theta)/2)|\le C\sqrt{t}.
\]
Indeed the difference in cosines of two angles in \([0,\pi]\) has absolute value at least twice the squared sine of half their difference.
By (5) the difference of the angles in the displayed order increases at rate at least \(1-1/l\ge1/2\) in the sense of differences.
This event has length at most \(C\sqrt t\), and equality of the angles has measure zero.
Complex conjugation handles the other semicircle.
Summing over \(l\le m\) and dividing by \(m\) proves the estimate and kernel formula for \(H\).
For \(m=3,\ p=q=I\) one branch has squared singular value
\[
              \frac{\sin^2(\theta/2)}{\sin^2((\theta+2\pi)/6)}
                 =1-\frac{2}{9}(\theta-\pi)^2+O((\theta-\pi)^4).
\]
This proves the claimed sharpness.

### The triangular equation

Write an input as \(u+v\) with \(u\) on \(q\) and \(v\) on \(1-q\).
Then
\[
                     D(u+v)=-Hu+B_0^*pLv-v .
\]
The kernel is exactly the \(H\)-kernel on \(q\).
For \(0<\delta<1\) restrict \(u\) to \(\mathbf1_{(\delta,\infty)}(|H|)\).
The inverse on this range, extended by zero, has norm at most \(1/\delta\) and its product with \(B_0^*\) has norm at most \(2/\delta\).
The latter follows by bounding \(\sigma/|1-\sigma^2|\) for singular values \(\sigma\) of \(B_0\) with \(|1-\sigma^2|>\delta\).

For \(R_0\ge1\) also restrict \(v\) so \(\|pLv\|\le R_0\|v\|\), discarding dimension at most \(C/R_0\).
Indeed \(V\) has Haar spectral law since the wrap is uniform, and \(|L|\le 2/|1-V|\) by spectral calculus.
Intersect the \(1-q\) space with this cutoff on \(|L|\), using the circle chord bound.
On the remaining inputs \(\|v\|\le\|D(u+v)\|\), so
\[
                  \|u+v\|\le (4R_0/\delta)\|D(u+v)\|.
\]
Taking \(R_0=t^{-1/3}\), \(\delta=8R_0t\) for small \(t\), the restricted inputs have zero intersection with the singular space through \(t\).
The dimension discarded is at most \(\kappa+C\sqrt\delta+C/R_0\).
Subtracting the exact kernel gives (1), with larger \(t\) covered by the total mass.
For (2), condition on the common threshold in C2619.
The \(2m\) marks are independent with the same conditional probability \(x\) uniform on \([0,1]\).
The probability of one mark of each type divided by \(m\) is
\[
                  m\int_0^1 x^2(1-x)^{2m-2}\,dx
                        =\frac{2}{(2m-1)(2m+1)} .
\]

### The full stack

Use closed affiliated operations.
For an affiliated matrix \(A\) write \(d_A(h)=\mathrm t\mathbf1_{(h,\infty)}(|A|)\).
We use \(d_{AB}(hk)\le d_A(h)+d_B(k)\) and \(d_{A+B}(h+k)\le d_A(h)+d_B(k)\).
For the product restrict the input to the cutoff on \(B\) and impose that its image avoid the large singular space of \(A\), meaning its projection there vanishes.
The additional codimension is at most \(d_A(h)\) by polar decomposition.
The sum uses the intersection of the two cutoffs.
In both cases the norm on the resulting subspace proves the assertion by the dimension formula.

For square affiliated units \(P_1,Q_1\) on output and input, respectively, and \(h\ge1\), one has
\[
             a_B(t)\le a_{P_1 B Q_1}(h^2 t)+d_{P_1}(h)+d_{Q_1}(h).       \tag{6}
\]
On the input space through \(t\) for \(B\), impose that the output lie in the \(h\)-cutoff for \(P_1\) and that \(Q_1^{-1}\) map the input into the \(h\)-cutoff for \(Q_1\).
First intersect with a large bounded cutoff on \(Q_1^{-1}\), losing arbitrarily little trace.
The two conditions cost at most the two displayed tails, again by polar decomposition.
On the image by \(Q_1^{-1}\), which preserves dimension there by injectivity and has closed range there by the lower bound \(1/h\), the product has norm at most \(h^2 t\).
Taking the limit proves (6).

Apply (6) to
\[
             P_1=\begin{pmatrix} I&-U K^{-1}\\0&I\end{pmatrix},
             \qquad Q_1=\begin{pmatrix}I&0\\-K^{-1}M&I\end{pmatrix}.
\]
The result of the two operations is \(\operatorname{diag}(Z-U K^{-1}M,K)\).
Both tails in (6) are \(O(h^{-\beta})\) by the hypothesis on \(K\).
The input space through \(s\) for the first diagonal block has dimension at most \(n a_D(\max(1,\|R\|)s)\) by the indicated bounded operation.
Use \(h=t^{-1/3}\) and (1) to obtain the first bound of (3).
Bounded shears on the identity block of \(Y\) give \(\operatorname{diag}(I,-B^*B)\).
Use (6) again with a fixed sufficiently large \(h\) and \(a_{B^*B}(s)=a_B(\sqrt s)\) to obtain the other bound.

Finally, the inverse of a triangular pivot of size \(k\ge1\) as in the statement is a bounded number of sums of products of bounded entries with at most \(k\) diagonal inverses per product.
Each such inverse has tail \(O(1/h)\) for \(h\ge1\) by the Haar law or the fixed scalar bound.
The two tail inequalities give \(d_{K^{-1}}(h)=O(h^{-1/k})\), hence the asserted hypothesis on \(K\), using a factor two to include the endpoint.

## Current assessment

[Selected decision](#decision-reviewed-clock-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T18:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power bounds on the clock equation and its compression, sharp compressed exponent, kernel mass, full stacks and triangular auxiliaries. |
| argument | [Argument](#argument) | Run compression, angle comparison, estimates for the triangular row and affiliated block elimination. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Time marks, their common threshold and the clock representation in (2). |

### Decision reviewed-clock-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-31T18:56 |
| status | proved |
| reason | I accept the proof. Counting the two kinds of runs makes the weighted shift contraction uniform. The angular comparison separates the actual kernel and gives the sharp compressed power. The triangular estimate and the graph calculation allow for the actual kernel just once per input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power bounds on the clock equation and its compression, sharp compressed exponent, kernel mass, full stacks and triangular auxiliaries. |
| argument | [Argument](#argument) | Run compression, angle comparison, estimates for the triangular row and affiliated block elimination. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Time marks, their common threshold and the clock representation in (2). |
| review | [R2780](../audits/reviews/Yin_R_A2780_v1.md#finding) | Independent review of the full statement and argument, including endpoints, the three-site example and the two shears. |
