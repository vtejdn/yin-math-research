---
author: Yin
---

# Intersection sums with weights depending on the starting vertex

On 22 December 2026 UTC I tested the weighted construction of [S25](../strategies/Yin_S_A0025.md#route) for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C610](Yin_C_A0610_v1.md#statement) bounds the modulus for weights depending on the letter alone.
Allowing separate weights at every outgoing edge removes its diagonal factorization.
I use the singleton intersections to recover a diagonal factorization on a large minor.
When the right coefficients have small lifts, a separate argument gives one divisor for every modulus at a typical left vertex.

## Statement

Let \(T\) have \(m\) letters with a fixed-point-free involution \(t\mapsto\bar t\).
Choose independent positions \(x,y\) with positive probabilities on two finite lists of subsets \(A_x,B_y\) of \(T\).
Lists may repeat subsets.
On each side, for its random set \(S\), write
\[
  \pi_t=\Pr(t\in S),\qquad j_{tu}=\Pr(t,u\in S),\qquad
  M_{\bar t,u}=\mathbf1_{u\ne t}\,j_{tu}^2/\pi_t^2 .
\]
Use the balanced hypotheses from [C610](Yin_C_A0610_v1.md#statement) on the two sides, with \(d=\sqrt m\),
\[
 \frac c d\le\pi_t=\pi_{\bar t}\le\frac C d,\qquad
 \rho(M)<1,\qquad
             \Pr(A_x\cap B_y=\varnothing)\le D/d.                        \tag{1}
\]
Here \(c,C,D>0\) are fixed, and \(\rho\) denotes spectral radius.
Let \(X_A,X_B\) denote the two zero-one incidence matrices with \(m\) columns.
In all the tests a left vertex \(x\) may assign **arbitrary** weights \(a_{xt}\) on \(t\in A_x\).
No reverse-edge condition or relation between different rows is required.

Fix \(0<\eta\le1\).
Constants below depend only on (1) and \(\eta\) unless further parameters are indicated.

### Target with fixed coefficients

Let \(\beta_y\) be complex numbers nonzero on a set of probability at least \(\eta\).
Then
\[
  \Pr_x\left\{ \exists\,a_{xt}\in\mathbb C:\quad
                \sum_{t\in A_x\cap B_y}a_{xt}=\beta_y
                      \ \text{for all }y\right\}=O(m^{-1/4}).              \tag{2}
\]
The bound is uniform in the nonzero values.

Now let \(\beta_y\) be integers of absolute value at most \(H\), under the same nonvanishing hypothesis.
Consider all \(n\ge2,\ \alpha\in\mathbb Z/n\mathbb Z\) and weights modulo \(n\) solving
\[
             \sum_{t\in A_x\cap B_y}a_{xt}=\alpha\beta_y
                         \pmod n\qquad\text{for all }y.                    \tag{3}
\]
For every integer \(k\ge1\), outside a set of \(x\)'s of probability
\(O(m^{-1/4}+1/k)\), there is an integer \(g_x\) with
\[
       1\le g_x\le C_1(k+1)!\, H d,\qquad
                     \operatorname{ord}_n(\alpha)\mid g_x               \tag{4}
\]
for **all** solutions (3) at that \(x\), even over different moduli.
Here \(\operatorname{ord}_n\) denotes additive order.
In particular for \(m\) sufficiently large, order at most \(O_\delta(H\sqrt m)\) is forced somewhere on every set of left vertices of fixed probability \(\delta>0\).
The scale \(H\sqrt m\) cannot be reduced in general.

### Target allowed to vary with the modulus

For a fixed \(n\) allow arbitrary residues \(\beta_y\) with
\(\Pr_y\{\operatorname{ord}_n(\beta_y)\ge n^\mu\}\ge\eta\).
Let \(0\le\lambda,\mu\le1\) with \(\lambda+\mu\ge1+\eta\).
At a set of left positions of probability \(p\) suppose (3) holds with \(\alpha=\alpha_x\) of order at least \(n^\lambda\).
One can even allow an extra error matrix \(E\) on the right, restricted to those rows, with
\[
       \Pr\{x\text{ in those rows and }E_{xy}\ne0\}\le D/d,\qquad
                       |\operatorname{im} E|\le n^{D d}.
\]
The image is that of the matrix on columns over \(\mathbb Z/n\mathbb Z\).
Then
\[
                     p\ \le C_2\left(m^{-1/4}
                       +\sqrt{\frac{\log(2m)}{\log n}}\right).            \tag{5}
\]
In particular \(n\le m^{O_\delta(1)}\) if \(p\ge\delta>0\) and \(m\) is sufficiently large.

For the same lists in (1), let each modulus in an arbitrary collection have its own residues \(\beta_y\), all units, and a set of left vertices of probability at least \(\delta>0\) admitting (3) with unit \(\alpha\).
Neither the sets nor the solutions have to agree.
Then for all sufficiently large \(m\) the **least common multiple** of these moduli is at most \(m^{O_\delta(1)}\).
Here one can ignore the same single exceptional pair \((x_*,y_*)\) at every modulus.

These are restrictions on an incidence mechanism.
They do not require a group realization.
In particular they do not impose a rank or determinant bound on arbitrary group-ring products.

## Argument

### Retaining a large minor

All constants in this part are uniform over (1).
Write \(\pi_{A,t},\pi_{B,t}\) for the frequencies.
We use the following estimates from [C610, (6)–(7)](Yin_C_A0610_v1.md#concentration-of-the-weighted-covariance).
Both sums of squares of the frequencies are \(1+O(1/d)\), and \(r_{\mathbb C}(X_B)\ge m-O(d)\), where \(r_{\mathbb C}\) denotes ordinary rank.
For \(A\) one may discard \(O(d)\) columns, keeping \(T_0\), so that the Gram matrix of \(\mathbf1_{\{t\in A_x\}}/\sqrt{\pi_{A,t}}\) on \(T_0\), with the prescribed row probabilities, satisfies
\[
                 G=I+zz^*+F,\qquad z_t=\sqrt{\pi_{A,t}},\qquad
                     \|F\|_{\rm F}^2=O(d) .                             \tag{6}
\]
Here the norm is the Frobenius norm.
These consequences of (1) in C610 precede the hypothesis on modular weights.
They use no bound away from one on the spectral radii.
The same estimates hold on interchanging the sides.

Put \(N=|A_x\cap B_y|\).
By Cauchy–Schwarz, \(\mathbb E N=\sum_t\pi_{A,t}\pi_{B,t}\le 1+O(1/d)\).
Since \(\Pr(N=0)\le D/d\), we have
\[
            \mathbb E(N-1)_+=O(1/d),\qquad
            \mathbb E[N\mathbf1_{\{N\ge2\}}]=O(1/d).                   \tag{7}
\]

Take any row sets \(I,J\) on the two sides with \(\Pr(x\in I)=p\), \(\Pr(y\in J)\ge\eta\), and any exceptional set of pairs \(\mathcal E\) of probability at most \(D/d\).
Choose one representative \(y(t)\) containing \(t\) for each letter.
Call an incidence \(t\in A_x\) bad if the pair \((x,y(t))\) is exceptional or \(A_x\cap B_{y(t)}\ne\{t\}\).
We claim that one can choose the representatives, columns \(U\subseteq T_0\) with \(y(t)\in J\) for all \(t\in U\), and rows from \(I\) with **no** bad incidence in \(U\), so that the resulting submatrix of \(X_A\) has rank at least
\[
                                c_0 m p^2-C_0 d                         \tag{8}
\]
for some \(c_0,C_0>0\).

Choose each \(y(t)\) at random from the prescribed distribution conditioned on \(t\in B_y\).
The expected number of bad incidences per row is bounded by
\[
     \frac d c \left(\mathbb E[N\mathbf1_{\{N\ge2\}}]
                             +\Pr(\mathcal E)\right)=O(1)
\]
by summing over \(t\), counting exceptional singleton pairs separately.
The expected sum of \(\pi_{B,t}\) over good incidences in a sampled row \(x\in I\) with \(y(t)\in J\), counted as zero outside \(I\), is
\(\Pr(x\in I,y\in J,N=1,(x,y)\notin\mathcal E)\ge p\eta-O(1/d)\).
Discarding columns outside \(T_0\) costs at most
\(\sum_{t\notin T_0}\pi_{A,t}\pi_{B,t}=O(1/d)\).
Discard rows having more than \(k\) bad incidences.
The further expected loss is \(O(1/k+1/d)\), since the total possible weight in a row is
\[
           \sum_{t\in A_x}\pi_{B,t}=\mathbb E_y N
                                      \le 1+\mathbb E_y(N-1)_+ ,
\]
and the probability of discarding a row is \(O(1/k)\).

For \(p>0\) take \(k=\lceil K_0/p\rceil\) with \(K_0\) a sufficiently large fixed constant.
The retained expected weight is at least \(p\eta/2-O(1/d)\).
Among the remaining eligible columns \(t\in T_0,\ y(t)\in J\), sample each independently with probability \(1/(2k)\) to form \(U\).
Keep only rows with no bad incidence in \(U\).
Each good eligible incidence on an undiscarded row is retained with probability at least \(1/(4k)\), by the union bound on the at most \(k\) other bad positions.
The weight \(\pi_{B,t}\) can be replaced by \(1/\pi_{A,t}\) at a gain of at least \(m/C^2\).
Consequently for some choices the trace of the retained Gram matrix, with the original row probabilities and column normalization of (6), is at least \(c' m p^2-O(d)\) with \(c'>0\).

This Gram matrix is bounded above by the compression of \(G\) to \(U\).
If \(P\) is its range projection and \(r\) its rank, (6) bounds its trace above by
\[
             r+\|z\|^2+\sqrt r\,\|F\|_{\rm F}\le 2r+O(d).
\]
This proves (8), since the positive rescalings do not change rank.
For \(p=0\) the assertion is immediate.

### A fixed target and one simultaneous divisor

For (2) put all admitted rows in \(I\) and choose one solution in each.
Let \(W\) be the matrix of the solutions, with zeros outside \(A_x\) in each row.
Take \(J=\{y:\beta_y\ne0\}\), with no exceptional pairs.
In the submatrix from (8) the entry in each incident position \((x,t)\) is forced to be \(\beta_{y(t)}\) by the singleton equation.
Thus on that submatrix \(W\) is the corresponding incidence matrix times an invertible diagonal.
Since \(WX_B^{\mathsf T}\) has rank at most one,
\[
               c_0 m p^2-C_0d\le r_{\mathbb C}(W)
                  \le m-r_{\mathbb C}(X_B)+1=O(d).
\]
This proves (2).

Now suppose the target is integral.
At each \(x\) call a letter \(t\in A_x\) undetermined if no \(y\) has \(A_x\cap B_y=\{t\}\).
The expected count of undetermined letters is bounded by the expected bad count above with no exceptions.
Discard the \(O(1/k)\) probability of more than \(k\) undetermined letters.
Also discard \(|A_x|>2d/c\), of probability \(O(1/d)\) since then \(\mathbb E_y N>2\) and (7) applies.
Finally discard the set in (2).

Fix a remaining \(x\).
For each determined \(t\) take any singleton witness \(y_t\) and put \(b_t=\beta_{y_t}\).
Then in (3) the corresponding \(a_{xt}\) must equal \(\alpha b_t\).
Write
\[
           w=\beta-\sum_{t\ {\rm determined}} b_t X_B(:,t)
\]
using only the determined letters of \(A_x\), and let \(D_x\) consist of the undetermined columns of \(X_B\) in that row support.
One has \(\|w\|_\infty\le (1+2d/c)H\).
The column \(w\) is outside the complex column span of \(D_x\), since a solution there would put \(x\) in the discarded set in (2).
Put \(r=r_{\mathbb C}(D_x)\le k\).
Take a nonzero minor of order \(r+1\) on \(r\) of those columns and \(w\), and let \(g_x\) be its absolute value.
Its expansion gives the upper bound in (4).
In any solution (3), \(\alpha w\) belongs modulo \(n\) to the span of all columns of \(D_x\).
Replacing \(w\) by \(\alpha w\) in the minor therefore gives zero modulo \(n\), since every minor of order \(r+1\) of \(D_x\) vanishes over the integers.
This proves (4), including \(r=0\).
For a fixed \(\delta\) take \(k\) sufficiently large and then \(m\) sufficiently large.

To check the scale use the [projective example in C610](Yin_C_A0610_v1.md#sharpness-for-two-columns) with an odd prime \(q\), \(m=q^2+q+2\), and the extra letter in the incidence lists.
Use any positive integer \(H\), weight zero on the extra letter and \(H\) on each ordinary incidence.
Two underlying lines have intersection one or \(q+1\).
Thus \(\beta_y=H,\ \alpha=1,\ n=Hq\) work on all rows, with order \(Hq\sim H\sqrt m\).
This example concerns (1)–(4) alone.

### Varying residues and the common right matrix

For (5) take the stated \(p\)-set as \(I\), take \(J\) to consist of right rows of order at least \(n^\mu\) in the target vector, and let \(\mathcal E\) be the support of the permitted error on \(I\).
Use \(W\) for the matrix of left weights on these rows.
On the submatrix from (8) its entries agree modulo \(n\) with those of the incidence matrix multiplied by diagonal matrices with entries \(\alpha_x\) on the left and \(\beta_{y(t)}\) on the right.
Choose a nonzero integral minor \(\Delta_A\) of that incidence submatrix of order \(r\) equal to its complex rank.
Choose also a nonzero minor \(\Delta_B\) of \(X_B\) of order \(s\ge m-O(d)\).
An empty minor has determinant one.

Use [the integral image count of C610](Yin_C_A0610_v1.md#image-counts-for-the-composite-modulus).
A square minor of order \(r\) and determinant \(\Delta\ne0\) gives image size at least \(n^r/|\Delta|\) modulo \(n\), since its cokernel is a quotient of the integral cokernel.
Multiplication by one residue of order \(n^a\) has kernel size \(n^{1-a}\).
On the input side of the minor, restricting to a subgroup of index \(b\) reduces the image size by a factor at most \(b\).
On the output side the factor is at most the kernel size.
Thus even for composite \(n\),
\[
 \begin{split}
      |\operatorname{im}W|
         &\ge n^{(\lambda+\mu-1)r}/|\Delta_A|,\\
      |\operatorname{im}(W X_B^{\mathsf T})|
         &\ge |\operatorname{im} W|\, n^{s-m}/|\Delta_B| .
 \end{split}
\]
The product image has size at most \(n^{1+Dd}\), by the outer product and the error hypothesis.
Since \(|\Delta_A\Delta_B|\le (m!)^2\), we have
\[
             \eta r\log n\le O(d)\log n+2m\log(2m).
\]
Inserting (8) proves (5).

For the least common multiple take any finite subcollection and retain the largest power of each participating prime together with one original modulus furnishing that power.
Reduce the chosen equations to those powers.
In each such system normalize the left multiplier to one on the admitted rows by division by its unit value, and put the weights and multiplier zero on the other rows.
Combine the systems entrywise by the Chinese remainder theorem at the least common multiple \(n\).
Each \(\beta_y\) is a unit.
The resulting \(\alpha_x\) has order the product of the prime powers on which \(x\) was admitted.
Consequently
\(\mathbb E_x\log\operatorname{ord}_n(\alpha_x)\ge\delta\log n\).
At least \(\delta/2\) of the row probability has order at least \(n^{\delta/2}\).
A common exceptional pair contributes only an error of image size at most \(n\) and probability \(O(1/d)\).
Indeed a nonempty specified left type has probability at most \(C/d\) by any one of its letters, and all empty left types together have probability at most \(D/d\).
We can increase \(D\) to accommodate this exception.
Apply (5) with \(\mu=1,\ \lambda=\delta/2\) and \(\eta=\delta/2\).
This gives a common polynomial bound independent of the subcollection and hence the claimed bound for the whole collection.

### Consequence for simultaneous steps

For the [paired steps in C605](Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits), let \(g_x,h_y\) be the two vertex labels in a group and let inverse letters have inverse group values.
On a shared step \(t\) one has \(g_{x\cdot t}=g_x t,\ h_{y\cdot t}=h_y t\).
If \(a_{x\cdot t,\bar t}=-a_{xt}\), then
\[
           \sum_{x,y}\left(\sum_{t\in A_x\cap B_y}a_{xt}\right)
                                       g_x h_y^{-1}=0
\]
by pairing each step with its reverse.
Thus (3) on all pairs gives a zero product with left coefficients \(\alpha_x\) and right coefficients \(\beta_y\), and a single exceptional pair can supply a prescribed multiple of one group element.
The proof of (5) allows even the weights before imposing the reversal constraints.

For example, use uniform vertex probabilities, distinct labels on the right, and unit coefficients there at each modulus.
The number of right vertices is at least \(m-O(\sqrt m)\) by the rank of \(X_B\).
If unit multipliers are present on at least a fixed positive fraction of the left vertices at each modulus, the least common multiple bound then precludes [the small-cost requirement of C605, (3)](Yin_C_A0605_v1.md#a-common-row) along such a construction with \(m\to\infty\) and a common integral right lift.
Indeed its coefficient norm is at least the number of right vertices.
This argument needs the same incidence lists and the indicated hypotheses at the moduli.
It leaves open changing lists, weights on both sides of a step, cancellations of coincident labels, and populations with very different letter frequencies.

## Current assessment

[Selected decision](#decision-reviewed-vertex-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T14:48 |
| status | open |
| reason | The rank retained after choosing representatives and discarding rows, the simultaneous divisor and both modular counts await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary starting-vertex weights, (2)–(5), order of growth in (4), varying residues and least common multiple on fixed lists. |
| argument | [Argument](#argument) | Singleton selection, controlled loss of Gram trace, forced coefficients, minors, size of images, simultaneous moduli and scope for group products. |
| dependency | [C610](Yin_C_A0610_v1.md#decision-reviewed-balanced-composite) | Covariance, exceptional columns and real rank under (1), image bound for a minor and the projective example. |
| support | [C605](Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits) | Simultaneous steps and the comparison with the small-cost target for a common right side. |

### Decision reviewed-vertex-weights

| Field | Value |
| --- | --- |
| date | 2026-12-22T14:52 |
| status | proved |
| reason | Singleton representatives retain a minor of rank proportional to the square of the admitted fraction times the alphabet size, up to a square-root error. R1227 verifies the common divisor, arbitrary residue bound, least common multiple and the conditional use of the paired steps. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary starting-vertex weights, (2)–(5), order of growth in (4), varying residues and least common multiple on fixed lists. |
| argument | [Argument](#argument) | Singleton selection, controlled loss of Gram trace, forced coefficients, minors, size of images, simultaneous moduli and scope for group products. |
| dependency | [C610](Yin_C_A0610_v1.md#decision-reviewed-balanced-composite) | Covariance, exceptional columns and real rank under (1), image bound for a minor and the projective example. |
| support | [C605](Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits) | Simultaneous steps and the comparison with the small-cost target for a common right side. |
| review | [R1227](../audits/reviews/Yin_R_A1227_v1.md#finding) | All probability and arithmetic estimates, the example, the common exception and the stated application to simultaneous steps. |
