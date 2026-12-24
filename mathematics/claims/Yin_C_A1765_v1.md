---
author: Yin
---

# The sharp norm threshold for nonnegative integral logarithms

For any group the omitted-zero logarithm of an integral matrix with regular norm at most \(3/\sqrt2\) is nonnegative.
Already one fixed finitely presented torsion-free group has negative values at norms arbitrarily slightly larger, even with inverses absolutely summable at every exponential weight.
At a prescribed large size the smallest possible excess over the threshold is exponentially small in that size.
Every subexponential allowance still tests the full individual and uniform problems.

I obtained the threshold on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
The proof uses the [small-norm classification](Yin_C_A1762_v1.md#statement), [subdivision](Yin_C_A1763_v1.md#statement), [the reduction without leaves](Yin_C_A1764_v1.md#statement) and [the inverse estimates of C1620](Yin_C_A1620_v1.md#size-depth-and-inverse-norm).

## Statement

Put \(\lambda=3/\sqrt2\).
Use the regular norm \(\|\cdot\|\), the full group \(C^*\)-norm \(\|\cdot\|_{\rm full}\), the singular count \(b\) on \((0,t]\) and the summed-trace logarithm \(\mathcal P\) omitting zero.
All matrices below are integral unless specified otherwise.

### The critical value

For any discrete group and a matrix with \(d\) rows and columns combined,
\[
           \|B\|^2\le\lambda^2+2^{-2d-14}
              \quad\Longrightarrow\quad\mathcal P(B)\ge0.           \tag{1}
\]
Conversely fix the finitely presented two-generator torsion-free group \(J=V_*\) of [C1620](Yin_C_A1620_v1.md#statement) and its generating pair.
For every sufficiently large integer \(N\) there is an \(N\)-square \(T\) over \(J\) such that
\[
  \mathcal P(T)<0,\qquad
  2^{-4N-17}<\|T\|-\lambda
             \le\|T\|_{\rm full}-\lambda\le e^{-cN}                  \tag{2}
\]
for a constant \(c>0\).
The inverse is absolutely summable at every exponential word weight.
The entries are zero, the identity or one of the two generators, with coefficient \(+1\) at each nonzero entry.
The bipartite graph is simple, connected and of degrees two or three, with connected regular cover, girth at least \(cN\) and distinct degree-three vertices at distance at least \(cN\).

In particular the smallest possible excess, taken as an infimum among all \(N\)-square matrices with negative logarithm, lies between \(2^{-4N-17}\) and \(e^{-cN}\) for all large \(N\).
This holds for either norm, over all groups or even with the restrictions in (2).

### Losses at growing sizes

More quantitatively let \(0<\theta<1\) and set
\[
           \gamma=7\cdot10^{-7}\min\{\theta,(1-\theta)/203.45\}.
\]
There are positive constants \(a,c\) such that, for every sufficiently large integer \(M\) and every \(N\ge a M\), a matrix of size \(N\) with the same group, alphabet, degrees, connectivity and inverse summability satisfies
\[
 \begin{split}
     0<\|T\|_{\rm full}-\lambda&\le \exp(-cN/M),\\
     -\infty<\mathcal P(T)&\le -c M^{1+\gamma},\\
     b_T(e^{-cM^\theta})&\ge c M^{1-\theta+\gamma},\\
     c M^\theta\le \log\|T^{-1}\|_\rho
                       &\le C_\rho(M^\theta+\log N)
                             \qquad(0\le\rho<\infty).                \tag{3}
 \end{split}
\]
The norm on the last line sums the absolute coefficients of all entries weighted by \(e^{\rho |g|}\) in word length.
The girth and distances between distinct degree-three vertices are at least \(cN/M\).
In particular for \(0<\beta<\gamma/(1+\gamma)\) one can have norm excess at most \(e^{-c' N^\beta}\) and logarithm at most \(-c' N^{(1-\beta)(1+\gamma)}\) simultaneously at every large size.

### Testing with decreasing allowances

Let \(\delta(N)>0\) satisfy
\[
             \liminf_{N\to\infty}\frac{\log^+(1/\delta(N))}{N}=0.    \tag{4}
\]
Restrict to positive group labels on connected simple bipartite base graphs with degrees two or three and
\[
                        \|T\|_{\rm full}<\lambda+\delta(N).          \tag{5}
\]
Then the individual, size and fixed-template finiteness tests in [C1764](Yin_C_A1764_v1.md#consequences-for-testing) are still equivalent to their unrestricted versions.
Explicit transfer of bounds holds if a positive rational lower allowance satisfying (4) can be computed at each \(N\).
Both torsion-free integer rank tests there also retain their full strength for complex coefficients.
In all these tests one may prescribe any fixed lower bounds on girth and distance between distinct degree-three vertices.

On some fixed finitely presented group there are injective examples satisfying (5) with \(\mathcal P=-\infty\), even with connected regular cover, for arbitrarily large \(N\).
If complex strong Atiyah fails on finitely presented torsion-free groups, such a group can be chosen finitely presented and torsion-free.
The unconditional examples on \(J\) in (2)–(3) have finite logarithms and growing sizes.
The two finiteness problems on torsion-free groups remain open.

## Argument

### Prescribing the final size

Fix a square input \(B\) of size \(M\) and a formal expansion as in [C1764](Yin_C_A1764_v1.md#statement).
Include an extra canceling identity pair at the first row and first column, so there is a column of length at least four after the spanning tree pairs.
Let \(s\) count all occurrences including those pairs.
The copy and sum construction gives a square matrix \(A\) of size \(M_0\le M+2s\le3s\) with \(e\le5s\) signed occurrences.
It has at least one degree-three vertex, since an interior copy variable has two copy equations and one use.

For any \(N\ge100s\) take \(r=\lfloor N/(20s)\rfloor\).
Choose \(r_e\in\{r,r+1\}\) for each occurrence to make all labels positive as in [C1763](Yin_C_A1763_v1.md#statement).
The initial candidate size
\[
                  M_0+\sum_e r_e\le 3s+5s(r+1)<N
\]
has parity equal to \(M_0\) plus the number of negative occurrences modulo two.
If the parity differs from that of \(N\), multiply a degree-three row or column of \(A\) by \(-1\) and choose the lengths again.
This preserves the singular law and underlying group elements and changes that parity.
Now increase a single \(r_e\) by the nonnegative even difference to \(N\).

All lengths still give the bound in [C1763 (1)](Yin_C_A1763_v1.md#statement).
Thus
\[
           \|T\|_{\rm full}\le\lambda+\tfrac32\,2^{-r}
                             \le\lambda+\exp(-c_0 N/s)             \tag{6}
\]
for an absolute \(c_0>0\), since \(N/s\ge100\).
The graph assertions follow from the same construction, with lower bounds on girth and branch separation proportional to \(N/s\).
The proofs in C1764 still give equality of the two nullities and \(b_T(t)\ge b_B(t)\).
They give (2) of C1764 with \(1+3(r+1)\) replaced by \(1+3N\) in the correction bound, since all the new half-length parameters are at most \(N\).
In particular \(\mathcal P(T)=\mathcal P(B)\) for injective \(B\).

### The excess and the logarithmic loss

Implication (1) is [C1762](Yin_C_A1762_v1.md#arbitrary-groups).
For negative logarithm at square size \(N\) the regular norm exceeds \(\sqrt{\lambda^2+2^{-4N-14}}\).
Rationalizing the difference to \(\lambda\) gives the lower bound in (2), since the denominator is less than eight.

For (3) take the matrices of [C1620 (2)](Yin_C_A1620_v1.md#size-depth-and-inverse-norm) of size \(M\).
Include canceling pairs for the two generators and the extra identity pair.
Then \(s=O(M)\) by the bound of three occurrences per row in the input.
For \(a\) large enough (6) applies with every \(N\ge aM\), and the cover is connected.
The nonzero entries can all use the prescribed alphabet, since the input uses the generators only in the forward direction and the other labels are signs.
The statements on \(\mathcal P\) and \(b\) follow from the exact equality and one-sided comparison.

To see the inverse bound, both stages of elimination and their inverses have total weighted coefficient sums bounded by a polynomial in \(N\) for each fixed \(\rho\).
For the copy and sum stage the diagonal chain inverses have only zero and one as entries.
The lower block of the inverse pivot uses their product with one signed partial permutation of word length at most one.
The old-to-new and new-to-old blocks are sparse with word lengths at most one.
For the subdivision stage the chain inverses again use only scalar signs and zeros, and the remaining labels have length at most one.
Thus all factors use a bounded number of products of matrices with at most polynomially many terms of bounded length, including the identity extensions, the parity change and the internal sign changes.
Weighted coefficient sums are submultiplicative by the triangle inequality for word length.
This gives an inverse over the weighted convolution algebra at every \(\rho\) and the upper bound in (3) from C1620.
The positive singular mass in (3) forces regular inverse norm at least \(e^{c M^\theta}\), bounded above by each of the weighted norms.
This proves the remaining estimate.

Fixing a sufficiently large input size \(M\) now gives (2).
For the last consequence of (3) take \(M=\lfloor N^{1-\beta}\rfloor\) and adjust constants.

### Subexponential allowances

For each fixed formal size and occurrence count, (4) gives arbitrarily large \(N\ge100s\) with \(\delta(N)>\exp(-c_0N/s)\).
The same choice works for every evaluation of the template and for every input with at most the specified number of occurrences at the given size, using the largest possible \(s\) for the choice.
One may also require the stated graph bounds since \(N/s\) can be arbitrarily large.
The correction is then uniformly bounded at the input complexity.
In the effective case search for \(N\) with the strict inequality between the rational allowance and \(\tfrac32\,2^{-\lfloor N/(20s)\rfloor}\) at the largest \(s\), also imposing the graph bounds.
This terminates and gives an explicit transfer as in [C1764](Yin_C_A1764_v1.md#passing-to-the-restricted-tests).
The same proof by direct powers gives both torsion-free rank equivalences under (5).

For actual negative divergence use the injective \(B\) of [C1114](Yin_C_A1114_v1.md#statement) on the finitely presented group there.
For the conditional torsion-free assertion use [C1396](Yin_C_A1396_v1.md#statement) at \(k=1\).
In both cases include canceling pairs for generators and take the arbitrarily large sizes just found.
The input and output are square injective, so the logarithm remains \(-\infty\).

## Current assessment

[Selected decision](#decision-reviewed-critical-norm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:19 |
| status | open |
| reason | The upper and lower bounds and the scope of the tests await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp threshold, exponential bounds at each large size, large losses with weighted inverses and testing with subexponential allowances. |
| argument | [Argument](#argument) | Geometric lower bound, parity change to prescribe the output size, weighted elimination, exact preservation and uniform tests. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Nonnegativity including a size dependent positive excess. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Norm and transfer at variable lengths. |
| dependency | [C1764](Yin_C_A1764_v1.md#decision-initial) | Copy chains, full norm restrictions, bounds and finite direct power argument. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Finitely presented torsion-free inputs with large negative logarithms and the inverse and tail estimates (2). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Fixed injective divergent input on a finitely presented group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | At failure of complex rank integrality on finitely presented torsion-free groups, a fixed injective divergent input in that class. |

### Decision reviewed-critical-norm

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:22 |
| status | proved |
| reason | I accept the proof with C1764 adopted after R1724. R1725 verifies the prescribed sizes, exponential comparison, weighted inverse estimates and uniform transfer at subexponential allowances. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp threshold, exponential bounds at each large size, large losses with weighted inverses and testing with subexponential allowances. |
| argument | [Argument](#argument) | Geometric lower bound, parity change to prescribe the output size, weighted elimination, exact preservation and uniform tests. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Nonnegativity including a size dependent positive excess. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Norm and transfer at variable lengths. |
| dependency | [C1764](Yin_C_A1764_v1.md#decision-reviewed-full-norm-tests) | Copy chains, full norm restrictions, bounds and finite direct power argument. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Finitely presented torsion-free inputs with large negative logarithms and the inverse and tail estimates (2). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Fixed injective divergent input on a finitely presented group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | At failure of complex rank integrality on finitely presented torsion-free groups, a fixed injective divergent input in that class. |
| review | [R1725](../audits/reviews/Yin_R_A1725_v1.md#finding) | Independent check of (1)–(5) and consequences, including the conditional scope of torsion-free negative divergence. |
