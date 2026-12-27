---
author: Yin
---

# A finite interval determines whether a matrix orbit stays within a label bound

Let \(X\) be a square complex group-ring matrix and let \(A\) be any rectangular matrix with the right number of columns.
Whether \(AX^n\) uses at most \(b\) distinct group labels for every \(n\ge0\) is determined by a finite initial segment.
Its length needs only \(b\), the size of \(X\) and its number of labels.
It is independent of the number of rows of \(A\).

I obtained this result for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It gives a finite test for the uniform determinant bound with a multiplier that need not commute.
The proof of finite determination itself needs neither injectivity nor integrality.
The past of two widely separated labels supplies two smaller nonvanishing trajectories even when the evolution can kill a row.

## Statement

Let \(G\) be any discrete group, \(b,k,s\) positive integers, \(X\in M_k(\mathbb CG)\) supported on at most \(s\) labels, and \(A\in M_{l,k}(\mathbb CG)\) with any \(l\ge1\).
Write \(Y_n=AX^n\) and count all labels after collecting over the entire matrix.
There is an explicit \(N=N(k,s,b)\) below such that
\[
            \boxed{\quad\max_{0\le n\le N}|\operatorname{supp}Y_n|\le b
             \quad\Longrightarrow\quad
                    \sup_{n\ge0}|\operatorname{supp}Y_n|\le b .\quad}  \tag{1}
\]
Under the hypothesis there is an expansion on a tail with period, starting time and number of terms bounded in terms of \(k,s,b\).
On each progression it has the form
\[
             Y_{t+r+pj}=\sum_i g_i^j B_i(j),\qquad
                  0\le r<p,\quad j\ge0,                             \tag{2}
\]
where the label sets for \(B_i(j)\) are fixed by inclusion, and the numerical coefficients are exponential polynomials with nonzero bases.
The lists may depend on \(r\).
In particular, for arbitrary \(A\), bounded support sizes at all times imply an expansion (2).
No hypothesis about interpolation between distant isolated times is used.

For injective \(X\in M_k(\mathbb ZG)\) and injective \(A\), (1) gives
\[
          \boxed{\qquad \mathcal P_G(X)\ \ge\
                     -k(b-1)\log\max(1,\|X\|).\qquad}                 \tag{3}
\]
Here the antecedent in (1) suffices and the norm is the regular operator norm.
The logarithm omits zero and uses the regular trace summed on the diagonal.
All the radius and stable-kernel conclusions of [C2043](Yin_C_A2043_v1.md#statement) hold for integral \(X\) under this antecedent and injectivity of \(A\) alone.
In particular the bound in C2043 (3) applies to the omitted logarithm when \(\ker X=\ker X^2\).

More generally for injective integral \(X\) one may use any \(a\ge0,\ q\ge1\) and **any** injective \(A\) for which
\[
          |\operatorname{supp} AX^{a+qn}|\le b
                        \qquad(0\le n\le N(k,s^q,b)).                \tag{4}
\]
Then (3) holds as written, with the original \(X\) and no factor \(q\) on the right.
The multiplier and the starting point can vary among tests.

## Argument

### Producing a bounded expansion from a shorter interval

We give all bounds recursively, with \(k,s\) fixed.
First choose \(L_b\ge1\) so that sparsity through time \(L_b\) gives (2) with
\[
                t\le L_b,\qquad 1\le p\le L_b,\qquad
       \text{at most } L_b \text{ moving labels on each progression}. \tag{5}
\]
Count the moving labels before collecting, each term being one \(g_i^j x_i\) times a numerical matrix.
Also require that, on each progression, all the numerical entries in this list are linear functionals of \(T^j v\) for a single invertible complex linear map \(T\) on a space of dimension at most \(L_b\).
A common recurrence with nonzero end coefficients gives the same conclusion by using functionals of the companion powers on a cyclic vector.
The latter description permits any number of rows of \(A\).
Conversely an invertible linear map gives exponential polynomials by the primary decomposition and the binomial theorem.

Allow \(b=0\) in this induction and put \(L_0=1\), since \(A=0\) then suffices.
Put \(u=L_{b-1}\), \(R=2bu\) and define
\[
 \begin{split}
       V&=(2s+1)^{R+1},\qquad H=2^{2V}(2s+1)^{2R+2},\\
       d&=kb,\qquad f_0=1,\qquad
       f_{j+1}=(H^{f_j}+1)f_j\quad(0\le j<d),\\
       L_b&=u+f_d+u^2+2u+2d+2 .                                    \tag{6}
 \end{split}
\]
For \(S=\operatorname{supp}X\), measure distance by the word length of \(x^{-1}y\) on \(S\cup S^{-1}\), with infinite distance outside the generated subgroup.
The ball of radius \(a\) has at most \((2s+1)^a\) elements, by allowing identity steps.
Every label reached in \(a\) steps from \(x\) has distance at most \(a\) from \(x\).

Suppose first that at some time \(u\le n\le u+f_d\) two occupied labels have distance greater than \(R\).
On the support at time \(n-u\) join labels at distance at most \(2u\).
At most \(b\) vertices occur.
During the next \(u\) steps the outputs of distinct components are disjoint at every time, since paths meeting at a label would put their starting vertices at distance at most \(2u\).
The final output of any one component has diameter at most
\[
                         2u+2u(b-1)=R.
\]
Thus at least two components have nonzero final output.
Split the matrix at time \(n-u\) into the restriction to one such component and the restriction to all the others.
Both parts stay nonzero throughout the \(u\) steps, since zero persists.
Their outputs are disjoint throughout, so each uses at most \(b-1\) labels through time \(u\).
This use of the preceding interval works also for singular \(X\).

Apply induction to the two parts.
For their sum take the later starting time and a common period, at most \(u^2\).
A shift and a positive integer rescaling of the index replace \(g^j x\) by \((g^a)^j g^c x\) for some \(a\ge1,\ c\ge0\), and similarly replace \(T^j v\) by \((T^a)^j T^c v\).
Thus the number of labels and the dimension in (5) are at most \(2u\) by addition and direct sum, and the starting time in the original sequence is at most \(n\).
This proves (5) in this case.

### Repeating a constrained evolution

In the remaining case every support from \(u\) through \(u+f_d\) has diameter at most \(R\).
An empty one gives the zero tail.
Otherwise at each time \(n\) in that interval choose an occupied label \(x_n\) and put \(P_n=x_n^{-1}\operatorname{supp}Y_n\).
Each \(P_n\) is contained in the ball of radius \(R\) and has size at most \(b\).
The label \(x_{n+1}\) comes from an occupied label at time \(n\) followed by a member of \(S\).
Thus \(z_n=x_n^{-1}x_{n+1}\) belongs to the ball of radius \(R+1\).

For each step record the triple \((P_n,z_n,P_{n+1})\).
There are at most \(H\) types by the ball counts.
A type specifies the partial linear map on rows
\[
                        w\longmapsto z_n^{-1}w X                    \tag{7}
\]
from the rows on \(P_n\) to those on \(P_{n+1}\), defined on exactly the subspace giving output there.
Each row space has dimension at most \(d\).
The actual rows of \(x_n^{-1}Y_n\) follow these maps.
A word of consecutive types determines the domain of rows satisfying all its constraints and the ordinary complex dimension of its output space, called its rank here.
Every word in this interval has positive rank because some row is nonzero at its end.
The rank of a longer word is at most that of any contiguous subword, since the maps are linear on the successive subspaces.

Suppose two disjoint identical words occur in order and the rank from the start of the first through the end of the second equals their common rank.
Both words have the same output space \(E\).
The map from the end of the first to the end of the second is defined on a subspace of \(E\) with image all of \(E\), by the rank equality.
It is therefore defined on all of \(E\) and invertible there.
In particular it can be repeated indefinitely, with the same intermediate linear constraints.
This reasoning never requires (7) to be injective outside the chosen subspace.

Such a pair must occur.
In its absence every word of length \(f_j\) has rank at most \(d-j\), by induction starting with \(j=0\).
Indeed divide a word of length \(f_{j+1}\) into \(H^{f_j}+1\) successive words of length \(f_j\).
Two are identical by counting.
The rank between and including these two is strictly smaller than their rank by the assumed absence of the pair.
The rank of the whole word is no larger.
At \(j=d\) this contradicts positivity.

Take \(t\) to be the end time of the first word and \(p\) the difference between the end times.
With \(x=x_t,\ z=x_t^{-1}x_{t+p}\), the repeated map on \(E\) is \(T_0 w=z^{-1}w X^p\).
For \(0\le r<p\),
\[
                  Y_{t+pj+r}
                       =x z^j \big(T_0^j(x^{-1}Y_t)\big) X^r,        \tag{8}
\]
where \(T_0\) acts row by row.
This is the actual future since it is obtained by right multiplication by \(X\).
The partial path through the first \(r\) steps after \(t\) gives a fixed support by inclusion of size at most \(b\) for the factor after \(xz^j\).
Indeed after multiplying on the left by the inverse of the corresponding relative label \(x_t^{-1}x_{t+r}\) it is supported in \(P_{t+r}\).
The moving factor is \((xzx^{-1})^j x\).
The span of the powers of \(T_0\) has dimension at most \(d\) by Cayley–Hamilton, and multiplication by \(T_0\) there is invertible.
The numerical entries in (8) after removing the moving factor are linear functions of those powers, with the initial rows and the extra \(X^r\) fixed.
Both end times are at most \(u+f_d\).
This completes (5) with (6).

### Returning to the original bound

The previous step might have produced more than \(b\) moving labels.
Put \(L=L_b\) and define
\[
         J=L^{b+1},\qquad B=(L^2+1)(J+1),\qquad
                  N(k,s,b)=L+L B^L .                                \tag{9}
\]
For one progression in (2), write all terms separately as \(g_i^j y_i\) times a numerical coefficient matrix.
Collect identical pairs \((g_i,y_i)\).
We show that a bound of \(b\) on the first \(B^a\) support sizes in this progression suffices forever, if there are at most \(a\) distinct directions \(g_i\).
The label and dimension bounds in (5) remain \(L\) throughout.
Induct from \(a=0\), when the list is empty.

If in the first \(B\) times two different pairs coincide twice, their directions satisfy \(g_i^c=g_l^c\) with \(1\le c<B\) by taking the quotient at the two times.
The directions were distinct, since equal directions and distinct right factors never meet.
Refine the progression into its \(c\) residues.
On each the new directions are \(g_i^c\), the label count cannot increase, and the same dimension bound holds by taking powers of \(T\).
The first \(B^a\) old times include at least \(B^{a-1}\) times starting at the beginning of each new progression.
Use induction, since the number of directions has decreased on every residue.

Otherwise the first \(B\) times contain at most \(L^2\) times with any coincidence, because there are at most \(L\) pairs and each pair of pairs meets at most once there.
Thus there are \(J\) consecutive times without coincidences.
At each such time at most \(b\) numerical coefficient matrices can be nonzero.
For any \(b+1\) distinct terms and any choice of one scalar entry in each, the product of these entries is zero on that interval.
As a function of \(j\) the product is a linear functional of
\[
                        (T^{\otimes(b+1)})^j v^{\otimes(b+1)} .
\]
This invertible system has dimension at most \(J\).
Its characteristic recurrence extends the zeros forward and backward to all \(j\ge0\).
Hence at every time at most \(b\) coefficient matrices are nonzero, as otherwise one could select a nonzero entry from each of \(b+1\) of them.
Later coincidences can only reduce the number of occupied labels.
This proves the induction.
By (5) and (9), the initial segment in (1) covers the time before \(t\) and at least \(B^L\) terms on each progression.
This proves (1).

### The determinant application

Use (1) and (2) to meet [both support hypotheses in C2043](Yin_C_A2043_v1.md#statement) with the second alternative there.
This gives all the assertions for injective \(A\), in particular (3) for injective integral \(X\).
For (4) apply this result to \(X^q\) and \(AX^a\), both injective.
The support size of \(X^q\) is at most \(s^q\).
The [Brown power formula](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals) gives \(\mathcal P_G(X^q)=q\mathcal P_G(X)\) by injectivity, and \(\|X^q\|\le\|X\|^q\).
Division by \(q\) gives exactly (3).

For a noncommuting multiplier take the [triangular example of C2040](Yin_C_A2040_v1.md#a-multiplier-that-hides-linearly-many-terms) on \(\mathbb Z^2\) with independent generators \(g,h\), and set
\[
           X=\begin{pmatrix}g&1\\0&h\end{pmatrix},\qquad
           A=\begin{pmatrix}g-h&1\\0&1\end{pmatrix}.
\]
Both are injective by torus Fourier transformation and \(AX=\operatorname{diag}(g,h)A\).
The upper right entries of \(AX\) and \(XA\) are \(g\) and \(g+1\), respectively.
The products \(AX^n\) have at most four labels for every \(n\), whereas \(X^n\) has \(n+2\) for \(n\ge1\).
The finite test gives no general existence assertion for a sparse multiplier, nor a statement about arbitrarily spaced isolated sparse times without a commutation hypothesis.

## Current assessment

[Selected decision](#decision-reviewed-finite-orbit-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:06 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite determination (1), expansion (2), and the applications (3) and (4) without a commutation hypothesis. |
| argument | [Argument](#argument) | Separation through preceding times, repetition by rank, the induction on directions and the return to the original label count with explicit constants. |
| dependency | [C2043](Yin_C_A2043_v1.md#decision-reviewed-uniform-multiplier-bound) | The alternative assuming a progression covered by moving labels, the radius bounds, the stable kernel and the logarithmic estimates. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Logarithm of powers for the injective test on an arithmetic progression. |
| support | [C2040](Yin_C_A2040_v1.md#a-multiplier-that-hides-linearly-many-terms) | Source of the triangular example. Its multiplier here is different. |

### Decision reviewed-finite-orbit-test

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:10 |
| status | proved |
| reason | I accept the proof after independent review. The previous interval gives genuine surviving parts in the separated case. The finite rank argument and the collision induction preserve the original count. I checked the separate R2010 coverage of C2043 for both alternatives and the uniform estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite determination (1), expansion (2), and the applications (3) and (4) without a commutation hypothesis. |
| argument | [Argument](#argument) | Separation through preceding times, repetition by rank, the induction on directions and the return to the original label count with explicit constants. |
| dependency | [C2043](Yin_C_A2043_v1.md#decision-reviewed-uniform-multiplier-bound) | The alternative assuming a progression covered by moving labels, the radius bounds, the stable kernel and the logarithmic estimates. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Logarithm of powers for the injective test on an arithmetic progression. |
| support | [C2040](Yin_C_A2040_v1.md#a-multiplier-that-hides-linearly-many-terms) | Source of the triangular example. Its multiplier here is different. |
| review | [R2011](../audits/reviews/Yin_R_A2011_v1.md#finding) | Independent verification of finite determination, the constants, the determinant conclusions and the example, with C2043 checked directly and its earlier review scope taken from its decision. |
