---
author: Yin
---

# Square summability of rank losses from imposing commutation

I developed this project deduction for Yin on 28 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The rank comparison for a stable letter in [C1003](Yin_C_A1003_v1.md#several-transport-relations) has a common scale for all enlargements of the commuting algebra, obtained from [C1106](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections).
This controls both the total of the squared losses for subgroups meeting in the base and the losses possible outside any sufficiently large finite set of group elements.

## Statement

### One occurrence in an integral matrix

Let \(H\le G\) be groups.
For \(H\le K\le G\) put
\[
           G(K)=G*_{K}(K\times\langle y\rangle)
\]
with \(y\) an infinite cyclic generator.
Let \(A\) be any fixed rectangular matrix over \(\mathbb ZG\), and add \(y\) in one position to get \(A(y)\).
Use the group trace summed over the input coordinates for nullity \(\nu\).
Write
\[
         d_K=\nu_{G(K)}(A(y))-\nu_{G(H)}(A(y)).
\]
Then \(d_K\ge0\), and if \(K_i\) have pairwise intersection \(H\),
\[
                         \boxed{\quad \sum_i d_{K_i}^2\le 1/4 .\quad}        \tag{1}
\]
The bound is attained even by integral matrices.
More generally give \(K_i\) weights \(\lambda_i>0\) such that at each \(x\in G\setminus H\) the sum of the weights for \(K_i\) containing \(x\) is at most one.
Then (1) holds with summands \(\lambda_i d_{K_i}^2\).
Every sum over an arbitrary family is the supremum of its finite subsums.

For each \(\epsilon>0\) there is a nonnegative function \(m\) of finite support on \(G\setminus H\) with sum at most \(1/4\) such that **simultaneously** for all \(K\)
\[
                     d_K\le\epsilon+
                         \sqrt{\sum_{x\in K\setminus H}m(x)} .          \tag{2}
\]
For \(b\) occurrences of \(y\) or its inverse, allowing products and sums with fixed group-ring coefficients, replace \(1/4\) by \(b^2/4\) in both bounds.
In (1) and (2) one can use complex coefficients.

### A bound on the entire optimization curve

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, \(B\subset D_i\subset M\) unital von Neumann subalgebras, \(E_D\) trace-preserving conditional expectation onto \(D\).
Assume
\[
       \sum_i\lambda_i\|(E_{D_i}-E_B)x\|_2^2
                            \le\|x-E_B x\|_2^2\qquad (x\in M).        \tag{3}
\]
Choose \(r\ge2\) matrices \(Y_j\) of size \(a\times b\), \(0\le j<r\), over the affiliated ring of \(M\).
Set \(\tau_b=(\operatorname{Tr}_b\otimes\tau)/b\), using \(\operatorname{Tr}_b\) for the ordinary matrix trace, and use **summed** trace for \(\operatorname{rk}\) and \(\nu\).
Put
\[
   u(p)=b^{-1}\operatorname{rk}[Y_0p\ \cdots\ Y_{r-1}p],\quad w=u(1),
   \qquad h_D(t)=\sup_{p\in\operatorname{Proj}M_b(D)}\{t\tau_b(p)-u(p)\}.
\]
Write \(\Delta_i=h_{D_i}-h_B\), so \(\Delta_i\ge0\).
Let \(Z_B\) denote the positive operator with \(h_B(t)=\tau_b((t-Z_B)_+)\) from C1106 as identified below.
Then
\[
   \boxed{\quad 4\sum_i\lambda_i\|\Delta_i\|_\infty^2
      \le 2\sum_i\lambda_i\int_0^r\Delta_i(t)\,dt
      \le rw-\tau_b(Z_B^2)\le r^2/4 .\quad}                         \tag{4}
\]
In the reduced tracial graph with one vertex \(M\) and \(r-1\) stable letters \(y_j\) each commuting with \(D\), put \(T_D=Y_0+\sum_{1\le j<r}Y_jy_j\).
The nullity satisfies \(\nu(T_D)=b h_D(1)\).
In particular the weighted sum of the squared increases from \(B\) to \(D_i\) is at most \(b^2r^2/16\).

## Argument

### A common sequence of changes of coordinates

Let \(P\) be the initial projection of the row of blocks \([Y_0\ \cdots\ Y_{r-1}]\) and take
\[
   N=M_{rb}(M),\qquad \sigma=(\operatorname{Tr}_{rb}\otimes\tau)/b ,
   \qquad \Phi(x)=\operatorname{diag}(x,\ldots,x)
\]
on \(M_b(D)\).
The affiliated kernel of that row equals the kernel of \(P\), so \(u(p)\) is the \(\sigma\)-rank of \(P\Phi(p)\) and thus also of \(\Phi(p)P\).
Here \(\sigma\Phi=r\tau_b\).
For a bounded invertible \(c\in M_b(M)\) let \(P_c\) be the range projection of \(\Phi(c)P\) using the same diagonal convention, and let \(X_c\) be the sum of its diagonal blocks.
Then \(0\le X_c\le r\), \(\tau_b X_c=w\).
The trace adjoint of the restricted diagonal map takes \(P_c\) to \(E_D X_c\), with conditional expectations applied entrywise.

By [C1106, (1)–(4)](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) each \(D\) gives \(0\le Z_D\le r\) of mean \(w\) with
\[
    h_D(t)=\tau_b((t-Z_D)_+),\qquad
    \tau_b(\psi(Z_D))\le\tau_b(\psi(E_D X_c))
                 \quad(c\in M_b(D)^\times)                           \tag{5}
\]
for every continuous convex \(\psi\) on \([0,r]\).
For \(B\) one sequence \(c_n\in M_b(B)^\times\) gives convergence to equality for every such function, uniformly in \(t\) for \(\psi(s)=(t-s)_+\).
The formula for \(\nu(T_D)\) is [C1003, (4)](Yin_C_A1003_v1.md#several-transport-relations).

Fix a finite set of indices.
Use (5) with \(\psi(s)=s^2\), writing \(X=X_{c_n}\).
By (3) on the entries and orthogonality of nested conditional expectations,
\[
 \begin{split}
 \sum_i\lambda_i(\tau_b(Z_{D_i}^2)-\tau_b((E_B X)^2))
   &\le\sum_i\lambda_i\|(E_{D_i}-E_B)X\|_{2,\tau_b}^2\\
   &\le\tau_b(X^2)-\tau_b((E_B X)^2)
    \le rw-\tau_b((E_B X)^2).
 \end{split}
\]
Pass to the limit.
Since \(2\int_0^r(t-s)_+\,dt=(r-s)^2\) on \([0,r]\) and the means agree, this is the second inequality of (4).
The last follows from \(\tau_b(Z_B^2)\ge w^2\).

### From area to maximum loss

Let \(q_i,q_0\) be increasing quantiles on \((0,1)\) of the laws of \(Z_{D_i},Z_B\) respectively, obtained by taking the generalized inverse of each distribution function.
These have the indicated laws since the measure of the sublevel set at \(t\) is the distribution function at \(t\).
For either pair \(q,h\) one has
\[
           \int_0^s q(v)\,dv=\sup_t\{s t-h(t)\}.
\]
Indeed \(h(t)=\int_0^1(t-q(v))_+\,dv\) gives the upper bound on the right, with equality at \(t=q(s)\) for \(0<s<1\) and at \(0,r\) for the two endpoints.
Thus \(\int_0^s(q_i-q_0)\le0\) and the total integral is zero.
It follows that \(\int_0^1(q_i-q_0)q_0\ge0\), first using a nonnegative linear combination of final-interval indicators in place of the last \(q_0\), then approximating it by rounding down.
Consequently
\[
 \begin{split}
      \Delta_i(t)
       &\le\int_0^1(q_0-q_i)_+\,dv=\tfrac12\|q_i-q_0\|_1
             \le\tfrac12\|q_i-q_0\|_2,\\
      \|q_i-q_0\|_2^2
       &\le \tau_b(Z_{D_i}^2)-\tau_b(Z_B^2)=2\int_0^r\Delta_i(t)\,dt .
 \end{split}
\]
This proves (4).

### Groups and individual occurrences

Take \(M=L(G), B=L(H), D=L(K)\).
Fourier restriction is conditional expectation, giving (3) by the weight assumption.
The group construction realizes the reduced stable letter.
Indeed words in \(G\) have the original trace, and a word with stable letters and no pinch has trace zero by the amalgam normal form, combining adjacent powers separated only by elements of \(K\).
The trace identity extends from group coefficients to bounded coefficients by bounded strong approximation and subtracting the expectation at any required centered coefficient, as in the reduced graph description of [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).

In a general expression introduce a new variable for the output of each multiplication by \(y\) on a scalar coordinate.
For \(y^{-1}\) use the forward equation with input and output interchanged.
Fixed products and sums use their defining equations.
The assignments are unique in order of evaluation, so auxiliary elimination preserves nullity.
There are at most \(b\) distinct columns carrying \(y\), allowing padding by redundant zero inputs to use \(b\) such columns.
Equivalently one can always use fresh input and output variables for every occurrence.
Project the \(b\) columns off the range of all fixed columns, whose rank is independent of \(K\).
Rank adds under this projection by elimination over affiliated operators.
The remaining columns are \(Y_0+Y_1y\) with both coefficients over \(M\).
The nullity differences are precisely the changes for these columns.
This proves (1) by (4) with \(r=2\).

For (2), given \(\epsilon>0\), take \(n\) large so that (5) at \(B\) for \(t=1\) is within \(\epsilon/(2b)\) of equality.
For every \(D\) the upper bound in (5) uses this same \(X=X_{c_n}\).
The trace of a self-adjoint positive part is the supremum of its pairings with projections, by splitting into the positive and negative parts.
Hence
\[
        h_D(1)-h_B(1)\le\epsilon/(2b)
                      +\tfrac12\|(E_D-E_B)X\|_{2,\tau_b},
\]
since the difference of the expectations has mean zero and the trace of either part is half its trace norm.
Assign mass \(b^2\tau_b(\widehat X(x)^*\widehat X(x))/4\) at each \(x\notin H\), with Fourier coefficients viewed as scalar matrices.
The sum is at most \(b^2(2w-w^2)/4\le b^2/4\) by Parseval.
The sum over \(K\setminus H\) gives exactly the squared norm term after multiplication by \(b/2\) and squaring.
Truncate to a finite set with omitted sum at most \(\epsilon^2/4\), proving (2).

Finally let \(G\) have order two with generator \(z\), take \(H\) trivial, \(K=G\), \(p=(1+z)/2\).
Use the column with entries \(2p,2py\).
For the trivial base the only projections in the optimization are \(0,1\), and \(u(1)=1\), so the column is injective.
For \(K=G\) its kernel has trace \(1/2\) by commutation.
The integral system on two variables with outputs \(2p\xi,2p\eta,\eta-y\xi\) gives the same nullities.
Changing the sign of the last row gives the prescribed single occurrence and attains (1).

## Current assessment

[Selected decision](#decision-reviewed-commutation-losses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:39 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted square sum, sharp constant for one occurrence, finite Fourier bound and optimization curves. |
| argument | [Argument](#argument) | Common rescaling, area and quantile comparison, group realization, elimination, truncation and example. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Spectral laws, convex trace bounds and simultaneous approximation in (5). |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Common commutation rank formula (4) there. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced stable letter trace convention. |

### Decision reviewed-commutation-losses

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:42 |
| status | proved |
| reason | The rescaling in the smallest algebra works simultaneously for the enlarged algebras. The mean-zero estimate gives the sharp constant and the finite support bound. I accept the reviewed argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted square sum, sharp constant for one occurrence, finite Fourier bound and optimization curves. |
| argument | [Argument](#argument) | Common rescaling, area and quantile comparison, group realization, elimination, truncation and example. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Spectral laws, convex trace bounds and simultaneous approximation in (5). |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Common commutation rank formula (4) there. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced stable letter trace convention. |
| review | [R2153](../audits/reviews/Yin_R_A2153_v1.md#finding) | The curves, the weighted bound, the group assertions and the sharp example including the stated inputs at their uses. |
