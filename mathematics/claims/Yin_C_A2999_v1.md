---
author: Yin
---

# A fixed distribution on two tensor positions detects differences of joint moments

On 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S found triples of cyclic conjugates with identical laws for every scalar linear combination and different fourth moments.
The proposal also distinguished the rates in [C2992](Yin_C_A2992_v1.md#the-rate-and-the-kernel) from the information in finite copies.
I checked the construction, changed the diagonal scale, and obtained an exact sum of squares with a fixed positive rational distribution.
This gives a quantitative difference on ordinary positive integral matrices of size eighteen.
The sum of squares uses a mixed comparison of two tuples, whereas [C2998](Yin_C_A2998_v1.md#centering-by-the-arithmetic-mean) uses each tuple separately.

## Statement

### A distance from three volumes

For two \(l\)-tuples \(K,L\) as in C2998, write \(X,Y\) for the corresponding normalized tuples with arithmetic mean the identity and \(\mu_X,\mu_Y\) for their word moments in the two tracial states.
Let \(\bar Y\) denote the tuple in the conjugate algebra with the conjugate trace.
Thus its word moments are the complex conjugates of those of \(Y\).
For \(0<s<l^{-2}\) use the distribution with uniform marginals
\[
            p_{ij}=\frac{l^{-2}-s\mathbf1_{\{i=j\}}}{1-ls}
                    \quad(1\le i,j\le l).
\]
With probability traces throughout, define
\[
  H_s(X,Y)=\frac14(\tau_X\otimes\bar\tau_Y)
                    \log\left(\sum_{i,j}p_{ij}X_i\otimes\bar Y_j\right).
\]
This is the mixed two-position volume per factor after centering as in C2998.
For tuples with real word moments \(H_s(X,X)=F_2(K,p)\).
Then
\[
 \begin{split}
 \mathcal D_s(X,Y)
    &:=4\{2H_s(X,Y)-H_s(X,X)-H_s(Y,Y)\}\\
    &=\sum_{d\ge1}\frac{s^d}{d}
                 \sum_{w\in[l]^d}|\mu_X(w)-\mu_Y(w)|^2 .
 \end{split}                                                         \tag{1}
\]
The right hand side converges with a tail bounded by \(4\sum_{d>D}(s l^2)^d/d\) after degree \(D\).
In particular its square root is a metric on the joint moment lists.
Convergence for any one such \(s\) is equivalent to convergence of all the word moments.

For tuples with real word moments put the equally weighted direct sum trace on \(K\oplus L\), taking direct sums at corresponding letters.
We have
\[
     F_2(K\oplus L,p)-\tfrac12\big(F_2(K,p)+F_2(L,p)\big)
                                      =\mathcal D_s(X,Y)/16.         \tag{2}
\]
For equal ordinary dimensions the direct sum trace is the ordinary normalized trace.

### A triple that separates two positions from one

Put
\[
   D=\operatorname{diag}(-20,0,20),\qquad
   E=\begin{pmatrix}0&a&b\\a&0&a\\b&a&0\end{pmatrix}
\]
and use \((a,b)=(5,49)\) for \(K\), \((35,1)\) for \(L\).
In each case take as the first letter
\[
               (100I+D)\oplus(100I+E)\oplus(100I-D-E)
\]
and as the next two letters its successive cyclic block permutations in the same direction.
These are strictly positive integral matrices.
The triples \(K\oplus K,\ L\oplus L,\ K\oplus L\) have size eighteen.
They have the same eigenvalue lists for every real linear combination of the letters.
In particular all tests of order one agree, as do the volumes on product distributions in every order.

For \(l=3,\ s=1/12\), the common two-position distribution above has diagonal entries \(1/27\) and off-diagonal entries \(4/27\).
It gives
\[
     F_2(K\oplus L,p)-\tfrac12\big(
              F_2(K\oplus K,p)+F_2(L\oplus L,p)\big)
                               \ge\frac1{10\,800\,000\,000}.           \tag{3}
\]
The same difference holds when measuring from the first letter.
Thus at least one of the first two triples differs from the third by at least the displayed amount at this distribution.
In particular the [binary identity of C2973 (1)](Yin_C_A2973_v1.md#conditional-weights) fails with three choices.

### Shared matrix coefficients

For a normalized tuple \(X\) and a positive matrix partition of unity \(W_i\in M_m(\mathbb C)\), put
\[
      B_W=\frac1l\sum_{i=1}^l W_i\otimes X_i,\qquad
                  B_W[n]=\frac1n\sum_{j=1}^n B_W^{(j)}
\]
as in [C2992](Yin_C_A2992_v1.md#repeated-copies), sharing the matrix indices.
The single-position function \(F_1(K,\cdot)\) determines every rate of [C2992 (2)–(3)](Yin_C_A2992_v1.md#the-rate-and-the-kernel) for these \(B_W\).
In particular those rates agree for all three examples.

For **any fixed** \(n\ge1\) the trace logarithms of \(B_W[n]\) for all sizes \(m\) and \(W_i\) arbitrarily close to \(I_m/l\) determine all joint moments of \(X\).
Here one uses the normalized matrix trace and the product trace of the \(n\) copies.
Real symmetric \(W_i\) suffice for tuples whose moments are real.
For moments through degree \(D\), sizes \(m\le D\) suffice.
This gives another way to distinguish the triples at finite \(n\), without passing to the exponential rate.

## Argument

### Squaring the moment differences

The argument of the logarithm in \(H_s\) is
\[
  \frac{I-sT}{1-ls},\qquad T=\sum_i X_i\otimes\bar Y_i,\qquad
                            0\le T\le l^2 I .
\]
Indeed \(\sum_i X_i=lI\) and \(\bar Y_i\le lI\).
For \(K,L\) before normalization, centering the mixed volume by the two positive congruences subtracts \((v(A_K)+v(A_L))/2\) by [C2998 (3)](Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments), with \(A_K,A_L\) the respective means and \(v=\tau\log/2\).
The trace of \(T^d\) is
\[
                     \sum_{w\in[l]^d}\mu_X(w)\overline{\mu_Y(w)} .
\]
This is real and is bounded by \(l^{2d}\), including for \(X=Y\).
In particular \(H_s\) is symmetric.
When all moments are real one may omit the conjugation on the second tuple in this calculation.
The absolutely convergent logarithm series cancels the scalar terms in (1) and gives the claimed squares and tail bound.
The metric assertions follow by viewing the square root as a weighted Hilbert space distance, using the common tail for convergence.
The normalized tuple for \(K\oplus L\) is \(X\oplus Y\).
Its two copies use four sectors of weight \(1/4\) each.
Thus (2) follows by expanding the four contributions.

### Matching scalar pencils and detecting the order

The norm of \(E\) is at most 70 by the absolute row sums, so each block of each triple is bounded below by \(10I\).
In both examples \(2a^2+b^2=2451\), \(a^2b=1225\), and direct expansion gives
\[
        \det(tI+xD+yE)=t^3-400tx^2-2451ty^2+2450y^3 .
\]
The two terms linear in \(x\) and quadratic in \(y\) cancel because the two adjacent entries of \(E\) agree.
Each block of a real linear combination has this form with common scalars, proving the eigenvalue assertion.
The mean is \(100I\) for each triple.
The product law assertion follows by tensor factorization and addition of the trace logarithms.

Use \(U=X_1,\ V=X_2\) and the analogous letters of \(Y\).
In the notation of [C2998 (6)](Yin_C_A2998_v1.md#determining-which-pairs-alternate) set
\[
  u=\tau(U^2V^2),\quad v_0=\tau(UVUV),\qquad g=u-v_0 .
\]
On each of the three blocks the commutator is up to sign \([D,E]/100^2\).
Therefore
\[
          g=\frac{20^2(2a^2+4b^2)}{3\cdot100^4},\qquad
                   g_K-g_L=\frac{6}{625}.
\]
The coefficient of \(x^2 y^2\) in \(\tau((xU+yV)^4)\) shows \(4u+2v_0\) agrees for both triples.
Among the six words with two occurrences of each letter, four have moment difference \((g_K-g_L)/3\) and two have difference \(-2(g_K-g_L)/3\).
Keeping just these nonnegative contributions to (1) in (2) gives
\[
         \frac1{16}\frac{s^4}{4}\frac43(6/625)^2
                                =\frac1{10\,800\,000\,000}.
\]
Duplicating a triple does not change its volumes, and the first letter volumes agree.
This proves (3).

### What the limiting rates retain

Since \(0<X_i\le lI\), \(B_W\) is a positive contraction.
Every scalar compression for a unit vector \(v\) has the form \(l^{-1}\sum_i p_i X_i\) with \(p_i=v^*W_i v\).
The line from the uniform distribution to \(p\) reads from \(2F_1\) the function
\[
              \tau\log\left(I+t\left(\sum_i p_i X_i-I\right)\right)
\]
for \(0\le t\le1\).
Its coefficients at zero give all moments of the scalar combination about the identity, determining its compactly supported law by polynomial approximation.
Thus the scalar laws entering C2992 agree whenever \(F_1\) agrees.
No uniform lower bound on the scalar combinations across different problems is needed to read the rates for a fixed input.

### Finite copies and ordered coefficients

Use \(Z_i=X_i-X_l\) for \(i<l\), and \(Z_i[n]=n^{-1}\sum_{h=1}^n Z_i^{(h)}\).
Perturb the first \(l-1\) weights by self-adjoint \(A_i\) and let the last weight absorb their sum.
Small changes preserve positivity, and
\[
                      l B_W[n]=I+\sum_{i<l} A_i\otimes Z_i[n].
\]
The scalar factor \(l\) changes the trace logarithm by a known constant.
We use the cyclic coefficients of [de la Salle, proof of Lemma 1.1, p. 270](../literature/pdf/dlS10--journal.pdf#page=6), also used for logarithms in [C832](Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil).

For a word \(w\) of length \(d\) in \(1,\ldots,l-1\), take \(m=d\).
For \(j=1,\ldots,d\) add to \(A_{w_j}\) the term \(z_j e_{j,j+1}+\bar z_j e_{j+1,j}\) in matrix units, with indices cyclic.
In the real Taylor series expressed in \(z_j,\bar z_j\), the coefficient of \(\prod_j z_j\) is
\[
                 \frac{(-1)^{d-1}}{d}\,
                         \tau^{\otimes n}\left(\prod_{j=1}^d Z_{w_j}[n]\right).
\]
Indeed only the \(d\)-th logarithm term contributes, and the forward edges must occur in cyclic order.
The \(d\) choices of starting point cancel the matrix trace divisor.
For real variables and \(d\ge3\), an order using each undirected edge once and returning to its start must follow the cycle in either direction.
The coefficient is the sum of the displayed one and its conjugate.
At \(d=2\) the two edge matrices both use \(e_{12}+e_{21}\), whose square is the identity, giving the same sum.
At \(d=1\) the real diagonal perturbation is \(2 z_1\), also giving that sum.
Thus real coefficients suffice when all the moments are real.

Finally expand the average in the ordered product.
For set partitions \(\pi\) of \(\{1,\ldots,d\}\), put \((n)_r=n(n-1)\cdots(n-r+1)\), zero for \(r>n\).
The result is
\[
  \tau^{\otimes n}\left(\prod_{j=1}^d Z_{w_j}[n]\right)
    = n^{-d}\sum_\pi (n)_{|\pi|}
                          \prod_{E\in\pi}\tau\left(\prod_{j\in E}^{\nearrow}
                                                            Z_{w_j}\right).
\]
The partition records equal tensor positions, so each block keeps the original order and the distinct blocks are assigned distinct positions.
The one-block term has coefficient \(n^{1-d}>0\), and all other terms use shorter moments.
Induction recovers all moments of the \(Z_i\).
The identity \(X_l=I-\sum_{i<l}Z_i/l\) then recovers the normalized tuple's moments at the same orders.

## Current assessment

[Selected decision](#decision-reviewed-two-position)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact distance using one fixed distribution, an integral example with an explicit positive difference and the information in finite copies compared to their exponential rates. |
| argument | [Argument](#argument) | Sum the tracial logarithm series over ordered words, apply the fourth moment contribution to two cyclic triples and undo the averaging at each finite number of copies by cyclic coefficients and set partitions. |
| dependency | [C2998](Yin_C_A2998_v1.md#statement) | Centered mixtures, positive congruences and fourth moments. |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Rates determined by the scalar compressions. |
| support | [C2973](Yin_C_A2973_v1.md#decision-reviewed-all-weights) | The binary comparison whose three-choice extension fails. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Previous use of cyclic coefficients for trace logarithms. |
| support | [de la Salle, Lemma 1.1](../literature/pdf/dlS10--journal.pdf#page=6) | Attribution for reading an ordered moment by cyclic matrix units. |

### Decision reviewed-two-position

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:50 |
| status | proved |
| reason | Expanding the mixed volume gives the exact weighted squares. The six fourth moments already give the displayed strict difference while all scalar pencils agree. At each finite number of copies the coefficient of the ordered moment remains nonzero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An exact distance using one fixed distribution, an integral example with an explicit positive difference and the information in finite copies compared to their exponential rates. |
| argument | [Argument](#argument) | Sum the tracial logarithm series over ordered words, apply the fourth moment contribution to two cyclic triples and undo the averaging at each finite number of copies by cyclic coefficients and set partitions. |
| dependency | [C2998](Yin_C_A2998_v1.md#decision-reviewed-tensor-order) | Centered mixtures, positive congruences and fourth moments. |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Rates determined by the scalar compressions. |
| support | [C2973](Yin_C_A2973_v1.md#decision-reviewed-all-weights) | The binary comparison whose three-choice extension fails. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Previous use of cyclic coefficients for trace logarithms. |
| support | [de la Salle, Lemma 1.1](../literature/pdf/dlS10--journal.pdf#page=6) | Attribution for reading an ordered moment by cyclic matrix units. |
| review | [R2992](../audits/reviews/Yin_R_A2992_v1.md#finding) | Independent review of the distribution, all constants and examples, rate data, reconstruction and de la Salle attribution. |
