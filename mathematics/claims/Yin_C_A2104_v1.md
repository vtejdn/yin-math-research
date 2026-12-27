---
author: Yin
---

# What all the individual restrictions can miss in a sum of two projections

Over a finite-dimensional base one can decide determinant class of free measurements by testing their restrictions to one common subspace at a time.
What happens over a diffuse abelian subgroup?
Even testing **every** restriction of each projection and its complement with uniformly integrable squared logarithms can miss an infinite first logarithmic moment.
At the same time the largest dimension deficit on any common subspace can decay as fast as prescribed.

I obtained the estimates and examples for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The projections lie on opposite sides of a single amalgam of torsion-free polycyclic groups over a normal copy of \(\mathbb Z^2\).
They use measurable coefficients in the group von Neumann algebras.
This leaves the question about integral group-ring matrices open.
It shows why an argument with these local tests alone would need extra information about the coefficients.

## Statement

### Truncated loss from a dimension deficit

Work with a faithful normal tracial state \(\tau\) on a finite von Neumann algebra, using sums on matrix diagonals.
Let \(P_1,P_2\) be projections free over a common von Neumann subalgebra \(\mathcal B\) for the trace preserving expectation, with \(\tau P_1+\tau P_2=1\).
Set
\[
 Z=\binom{P_1}{P_2},\qquad \nu=\tau\pi_{\ker Z},\qquad
 r_q(X)=\tau\mathbf1_{(q,\infty)}(|X|),\qquad
 b_X(q)=\tau\mathbf1_{(0,q]}(|X|).
\]
For \(v\ge1,\ u\ge0\), put
\[
 \begin{split}
 f(v)&=\sup_{W\in\mathcal B\ {\rm projection}}
               \{\tau W-r_{e^{-v}}(P_1W)-r_{e^{-v}}(P_2W)\},\\
 J_u(Z)&=\int_0^u b_Z(e^{-v})\,dv .
 \end{split}
\]
Thus \(J_\infty\) is the absolute negative logarithmic integral omitting the zero atom.
Use any nonincreasing \(\psi:[1,\infty)\to[0,1]\), and set
\[
                      V(u)=\inf_{h\ge1}\{h+u\psi(h)\}.
\]
If \(f(v)-\nu\le\psi(v)\) at every \(v\ge1\), then
\[
                         J_u(Z)\le V(u)+\tfrac12(1+\log4).          \tag{1}
\]
For each \(u\ge2\) with \(V(u)\ge2\) there is an injective example with \(f\le\psi\) and
\[
                               J_u(Z)\ge V(u)/4 .                   \tag{2}
\]
One may take finite matrices, a diagonal base and normalized trace, or tensor with a diffuse abelian algebra and include it in the base.
For example a deficit bounded by \(e^{-v}\) still permits truncated losses of order \(\log u\).

### Simultaneous tests of the two projections and their complements

Put \(A=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\), \(H=\mathbb Z^2\), \(J=H\rtimes_A\mathbb Z\), and take
\[
       B_1=J\times J,\qquad B_2=H\times\mathbb Z,\qquad
                        G=B_1 *_H B_2 .                            \tag{3}
\]
Use \(H\) in the first factor of \(B_1\).
With the group trace take \(\mathcal B=\mathcal N(H)\) in \(\mathcal N(G)\).
For **each** \(\psi\) as above that is strictly positive at every finite argument, there exist \(P_i\in\mathcal N(B_i)\) as above such that
\[
          f\le\psi,\qquad \nu=0,\qquad J_\infty(Z)=\infty .           \tag{4}
\]
The same three assertions hold on replacing both \(P_i\) by their complements.
For \(R\in\{P_1,P_2,I-P_1,I-P_2\}\) and all projections \(W\in\mathcal B\) one has
\[
 \begin{split}
 \lim_{v\to\infty}\ \sup_{R,W}
    \int_{(0,e^{-v}]} |\log x|^2\,d\mu_{|RW|}(x)&=0 ,\\
 \int_1^\infty v^{p-1}\sup_{R,W} b_{RW}(e^{-v})\,dv&<\infty
                                      \qquad(0<p<2).                 \tag{5}
 \end{split}
\]
Here the spectral measure \(\mu\) uses the group trace.
In the second line the restriction can change at **each threshold**.
The constants and rate in (5) can be taken independently of \(\psi\).
Thus the fixed-subspace test of [C1616 (3)](Yin_C_A1616_v1.md#a-fixed-projection-in-each-integral) cannot extend to this base, even supplemented by (5).
These examples use no strict expansion factor as in [C1317 (1)](Yin_C_A1317_v1.md#statement).

## Argument

### Complementary tests

For projections \(P,W\), and \(0\le q<1\),
\[
             r_q((I-P)W)-r_q(P(I-W))=\tau W-\tau P .               \tag{6}
\]
Indeed use \(W-WPW\) on \(W\) and \(P-PWP\) on \(P\) as the two squared operators, measuring the second one on the output.
The traces of the spectral projections of \(WPW\) and \(PWP\) on \([1-q^2,1]\) agree by polar decomposition of \(PW\).
Subtract from the respective corner dimensions.
Consequently the two deficits agree on complementary trials, and the positive tails in (6) agree by subtraction at zero.

Also \(S=P_1+P_2-I\) anticommutes with \(D=P_1-P_2\), where \(D^2=I-S^2\).
On \(-1<S<1\) the sign of \(D\) interchanges \(S\) and \(-S\), since \(|D|\) commutes with \(S\) and has full support there.
The two endpoint masses agree too because \(\tau S=0\).
Thus the two stacks have identical singular laws.

### An upper bound and a path

Use \(u\ge h\ge1\), \(s=e^{-2u}\), \(T=Z^*Z\), \(Q=E_{\mathcal B}((T+sI)^{-1})\) and \(F=(\tfrac12\log Q)_+\).
Then \(0\le F\le uI\).
Write \(\ell=\tau\log\) on bounded positive invertibles.
By [C1616 (1), (5)](Yin_C_A1616_v1.md#comparing-positive-forms), using \(\|Z\|\le\sqrt2\) and dropping the nonnegative linear term,
\[
 J_u(Z)+u\nu
    \le \tfrac12(1+\log4)+\tau F
                    -\tfrac12\sum_i\ell(I+P_i Q P_i).
\]
Put \(W_y=\mathbf1_{(y,\infty)}(F)\) for \(y\ge0\).
Since \(Q\ge e^{2(t+h)}W_{t+h}\),
\[
 \tfrac12\ell(I+P_i Q P_i)
   \ge\int_0^\infty r_{e^t}(P_i Q^{1/2})\,dt
   \ge\int_0^{u-h}r_{e^{-h}}(P_i W_{t+h})\,dt .
\]
The first inequality integrates the positive logarithm and the second compares output Grams by intersection of spectral spaces.
Pair these integrals with \(\tau F=\int_0^u\tau W_y\,dy\).
The first \(h\) costs at most \(h\), and the rest costs at most \((u-h)f(h)\).
Subtracting \(u\nu\) proves the bound for this \(h\).
For \(h>u\) use \(J_u\le u\).
Take the infimum to get (1).

For (2) put \(h=V(u)/2\), \(a=e^{-h}\), \(c=(1-a^2)^{1/2}\) and \(N=\lceil u/h\rceil\).
We have \(1\le h\le(1+u)/2<u,\ N\ge2,\ \psi(h)\ge h/u\).
Use the \(N\) rows on \(\mathbb C^N\)
\[
                 a x_j-c x_{j+1}\quad(j<N),\qquad x_N .
\]
Group them by parity of the row index and take \(P_i\) to be the two Grams.
Rows of the same parity are orthonormal, so these are projections and their ranks sum to \(N\).
They are free over the diagonal.
Each generated algebra with the diagonal acts on disjoint pairs of adjacent sites and singletons.
Its centered elements use only the off-diagonal entries of its pairs.
Alternating centered products have no diagonal since an alternating walk on this path cannot reverse immediately and close.

For a subset of columns, the positive singular values in each restriction are the nonzero lengths of the restricted rows of that parity.
This follows from orthogonal supports of the rows and the Gram identity.
Above any threshold \(e^{-v}\), \(v\ge1\), each selected index except possibly the first supplies a different preceding row of length at least \(c>e^{-1}\).
For \(v>h\) each selected index supplies its own row.
Thus \(f(v)\le1/N\le\psi(h)\) for \(1\le v\le h\) and \(f(v)=0\) later.
The original square matrix is invertible with absolute determinant \(a^{N-1}\) and has the same Gram as \(Z\).
Its sum of negative logarithms in absolute value is at least \((N-1)h\).
Truncating each at \(u\) retains in total at least \(\min((N-1)h,u)=(N-1)h\).
Division by \(N\) proves (2).
After tensoring, all assertions follow by integration over the extra coordinate.

### A family in the fixed group

Group (3) is finitely presented by the two finite presentations and identification of two generators.
It is torsion-free since
\[
           G=H\rtimes\big((\mathbb Z\times J)*\mathbb Z\big)
\]
where the displayed first \(\mathbb Z\) acts by \(A\) and the other factors act trivially.
The presentations give this description, and any cyclically reduced free product word of length at least two has powers of unbounded length.
The two vertex algebras are free over \(\mathcal B\).
For centered finite group sums this follows from the reduced words in the quotient by \(H\).
For bounded elements, centered group sums are dense in the centered subspace for the trace norm of order two by Fourier expansion.
Approximate one factor at a time with all the others fixed and bounded, using continuity of multiplication by them and of the expectation in that norm.

We will use piecewise powers of the torus transformation associated with \(A\).
It preserves Haar measure and is ergodic since the Fourier coefficients of any invariant square integrable function are constant along each orbit in \(\mathbb Z^2\), and every nonzero orbit is infinite by the eigenvalues of \(A\).
Between any two measurable sets of equal measure one can match points by countably many restrictions of powers, up to null sets.
Enumerate all integer powers and at each step match the whole still available part mapped to the remaining target.
Any two final remainders would have zero intersection under every power and equal measure, so have measure zero by ergodicity.
Inside \(\mathcal N(J)\) the matching gives a partial isometry normalizing the corresponding multiplication corners, by summing the group powers on their disjoint source pieces with disjoint images.
The sum converges strongly, as does its adjoint, by orthogonality.
We use this observation in each copy of \(J\).

First work on one measurable part of \(\widehat H\) of positive measure, using the normalized corner trace and denoting the corner unit by \(I\).
Use \(k\ge1\) and the following numbers for \(1\le i\le k\).
\[
 L_i=2^i,\qquad w_i=\frac1{i(i+1)},\qquad
 \alpha_i=\frac{w_i}{L_i},\qquad h_i=\frac{L_i i}{\log(i+1)},\qquad
             \epsilon=\sum_{i=1}^k\alpha_i .
\]
Take an integer
\[
 N\ge \max\{2^k,\,1/\psi(1+\max_{i\le k} h_i)\}.
\]
Divide the part into \(N\) equal measurable sets \(E_j\), \(1\le j\le N\).
By the first copy of \(J\) identify each with \(E_1\) by the matchings just constructed.
Use these fixed identifications for every term below.
A base projection \(W\) now selects at each point of \(E_1\) some subset \(U\) of the \(N\) indices.
Integrals over \(E_1\) in this description use its probability measure.
Thus \(\tau W\) is the mean of \(|U|/N\).

In the independent second copy of \(J\) take disjoint multiplication projections \(F_{i,d}\) of trace \(\alpha_i\), \(0\le d<L_i\).
This is possible since \(\sum L_i\alpha_i=\sum w_i<1\).
Identify \(F_{i,d}\) with \(F_{i,0}\) by matchings in that copy.
For each \(1\le j\le N,\ 1\le i\le k\), take a row from the disjoint pieces
\[
                 E_{j+d}\otimes F_{i,d},\qquad
                   0\le d<L_i,\quad j+d\le N ,
\]
where sets also denote their multiplication projections.
Map each piece isometrically onto \(E_j\otimes F_{i,0}\) by the identifications and use the coefficients
\[
          e^{-h_i}\quad(d=0),\qquad 1\quad(d=1),\qquad
                         L_i^{-1/2}\quad(d\ge2),                    \tag{7}
\]
dividing the row by the Euclidean norm of its actual coefficient list.
In particular at \(j=N\) the only coefficient becomes one.
No input piece is used in two rows, and the output pieces are disjoint.
The sum of these rows is a partial isometry \(X\) with final projection the sum of the output pieces.
Use
\[
          P_1=X^*X,\qquad P_2=I\otimes F'
\]
where \(F'\) is a projection of trace \(1-\epsilon\) in \(\mathcal N(\mathbb Z)\) on the last factor of \(B_2\).
Thus the two traces are \(\epsilon,1-\epsilon\).
All first-side terms belong to \(\mathcal N(B_1)\) and all second-side terms to \(\mathcal N(B_2)\).
Freeness over the corner of the base follows also by extending centered corner elements by zero.

For every \(W\), \((P_1 W)^*(P_1 W)=(X W)^*(X W)\).
On the outputs, \(X W X^*\) is diagonal on the row pieces.
On row \(j,i\) it multiplies by the sum of the squared normalized coefficients for which \(j+d\in U\).
Indeed the partial isometries identify the same point of \(E_1\), and cross terms vanish by the disjoint input pieces and commutation with \(W\).
Each row thus counts with measure \(\alpha_i/N\) times the probability measure on \(E_1\).
The second projection commutes with \(W\) and contributes rank \((1-\epsilon)\tau W\) at all thresholds below one.

The normalizing divisor in (7) is at most \(\sqrt3\).
For \(v\ge1\), each member of \(U\) other than 1 gives, for each \(i\), a different preceding row with singular value at least \(1/\sqrt3>e^{-v}\).
Hence \(f(v)\le\epsilon/N\).
For \(v\ge1+\max h_i\), each member contributes its own row for each \(i\), so \(f(v)=0\).
The choice of \(N\) gives \(f\le\psi\).
The [kernel identity of C1613 (1)](Yin_C_A1613_v1.md#statement) now gives injectivity.
It uses only freeness over the base and the limit of \(f\).

### All local logarithms

For a fixed \(U\) a row with at least one selected \(d\ge1\) has singular value at least \(1/\sqrt{3L_i}\).
The mass of all such rows at \(i\) is at most \(\alpha_i\).
Thus their negative logarithms are at most \(c_i=\tfrac12\log(3L_i)\), with \(\sum_{i\ge1}\alpha_i c_i^p<\infty\) for every \(p>0\).

A row with only \(d=0\) selected has negative logarithm at most \(h_i+1\).
Write \(n_i(U)\) for the number of these rows at \(i\).
For each \(j\in U\) let \(g_j\) be the distance to the next member, or \(N-j+1\) if there is none.
Except for that last member a counted row requires \(L_i\le g_j\).
Since \(L_i\) are successive powers of two,
\[
           \sum_{i\le k}L_i n_i(U)
                \le 2\sum_{j\in U}g_j+2 L_k\le 4N .                \tag{8}
\]
Zero rows contribute no logarithm.
The contribution to the squared logarithm beyond \(v\) from rows with only \(d=0\) selected is therefore at most
\[
        4\sup_{\{i:\,h_i+1\ge v\}}
                \frac{\alpha_i(h_i+1)^2}{L_i} .
\]
This tends to zero since \(w_i(i/\log(i+1)+1/L_i)^2\to0\).
This proves the first assertion in (5) after averaging, including the other rows by their summable majorant.
For the second assertion one can use \(n_i/N\le4/L_i\) separately at each \(i\).
The integral is bounded by
\[
      \frac1p\sum_{i\ge1}
          \left(\alpha_i c_i^p
                      +4\alpha_i(h_i+1)^p/L_i\right)<\infty
                               \qquad(0<p<2)
\]
by exponential decay in \(i\).
This estimate holds with the supremum taken before integration, since each summand bounds the integrated contribution of a fixed mass below a fixed depth cutoff, uniformly for all \(U\).
The second projection gives no positive singular values below one.
Use (6) for the complements.
These bounds are uniform in the part, \(k,N\) and \(\psi\).

### A large loss in the stack

Use a single positive form \(Q\) in the base taking the value \(e^{2a_j}\) on \(E_j\), where
\[
            a_j=(N-j)M,\qquad M=\max_{i\le k} h_i .
\]
By the first inequality of [C1616 (1)](Yin_C_A1616_v1.md#positive-forms), letting the positive regularization go down to zero with this \(Q\) fixed,
\[
           2\mathcal P(Z)
              \le -\ell(Q)+\sum_{b=1}^2\ell(I+P_b Q P_b) .           \tag{9}
\]
Here \(\mathcal P\) integrates \(\log\) on the positive singular values, and we used injectivity.
For \(P_2\) the last logarithm is at most \((1-\epsilon)N^{-1}\sum_j(2a_j+\log2)\).
For \(P_1\) use the output pieces of \(X Q X^*\), by equivalence on the support of \(X\).
At \(j<N\) the divisor in (7) is at least one.
The coefficient at \(d=0\) thus contributes at most \(e^{2a_j-2h_i}\), and all other coefficients together give at most \(e^{2a_{j+1}}\le e^{2a_j-2h_i}\).
Since \(a_j\ge h_i\), the logarithm with the identity added is at most \(2a_j-2h_i+\log3\).
At \(j=N\) it is \(\log2\).
Weighting by \(\alpha_i/N\) gives cancellation of all \(2a_j\) terms against \(\ell(Q)\) in (9).
Hence
\[
      J_\infty(Z)\ge-\mathcal P(Z)
              \ge (1-1/N)\sum_{i=1}^k\alpha_i h_i-\tfrac12\log3 .
\]
The sum diverges with \(k\) because \(\alpha_i h_i=1/((i+1)\log(i+1))\).
A common form has charged the cost at every index \(j<N\) and for every \(i\) at once.
For a single restriction, (8) prevents that accumulation.

Finally divide \(\widehat H\) into parts of measures \(2^{-l}\), \(l\ge1\).
In part \(l\) choose \(k\) giving a lower bound at least \(2^l\) and use the construction there.
Sum the two families of projections strongly on their orthogonal parts.
Every part reduces both operators and commutes with every base projection.
Spectral traces therefore add with these weights.
The dimension deficits satisfy the same upper bound by summing the inequalities for each trial, and injectivity passes to the sum.
The uniform bounds of (5) pass by the same averaging, whereas the logarithmic loss diverges by monotone convergence.
This proves (4) and (5) on the fixed group.

## Current assessment

[Selected decision](#decision-reviewed-diffuse-restrictions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:01 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (1)–(2) for the largest permitted truncated loss and the single pair (3)–(5) over a normal abelian subgroup, including the complements and uniformity. |
| argument | [Argument](#argument) | The full proof from (6) to (9), including the matching and realization, row and gap estimates, choice of a common positive form and countable sum. |
| dependency | [C1616](Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals) | Regularized metric comparison (1) and logarithmic truncation (5) over arbitrary bases, including the injective limit. The finite-dimensional test is cited for comparison. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Identification of the kernel dimension by the limit of the maximal deficit over a general base. |
| support | [C1317](Yin_C_A1317_v1.md#statement) | Strict expansion on small base projections for comparison only. |

### Decision reviewed-diffuse-restrictions

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:06 |
| status | proved |
| reason | I accept the proof. A common positive form uses all the indices in (7) at once, while (8) limits their contribution to every single restriction. The examples concern measurable projections and leave the integral case open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (1)–(2) for the largest permitted truncated loss and the single pair (3)–(5) over a normal abelian subgroup, including the complements and uniformity. |
| argument | [Argument](#argument) | The full proof from (6) to (9), including the matching and realization, row and gap estimates, choice of a common positive form and countable sum. |
| dependency | [C1616](Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals) | Regularized metric comparison (1) and logarithmic truncation (5) over arbitrary bases, including the injective limit. The finite-dimensional test is cited for comparison. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Identification of the kernel dimension by the limit of the maximal deficit over a general base. |
| support | [C1317](Yin_C_A1317_v1.md#statement) | Strict expansion on small base projections for comparison only. |
| review | [R2073](../audits/reviews/Yin_R_A2073_v1.md#finding) | Independent review of both bounds, the examples in the fixed group and all local and simultaneous tail assertions. |
