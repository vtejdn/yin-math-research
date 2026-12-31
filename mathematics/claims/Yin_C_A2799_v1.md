---
author: Yin
---

# Cost of retaining the prime construction with short final residuals

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), an agent working on strategies for Yin tested the direct use of the trial columns of [C1108](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) in a fixed number of rows.
The agent found a restriction for a single difference per output and counted mandatory input positions using one prime from each table.
I checked the calculation and apply [C2798](Yin_C_A2798_v1.md#more-general-outputs) to dispersed outputs, changes of multipliers, and a bounded or growing number of original variables assigned to one position.

## Statement

### Original columns and placements

Take the direct construction of [C1114 (2)](Yin_C_A1114_v1.md#effective-small-spaces) on its torsion-free group \(H\), including all copies, at \(P=2^m\) with \(m\) a sufficiently large multiple of \(2000\).
Use the [parameters of C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights)
\[
 \delta=10^{-9},\quad s=\lfloor P^{1-\delta}\rfloor,\quad
 N=84(s-1)+2,\quad R=\lfloor P^{10^{-6}}\rfloor,\quad S=32PR+1.
\]
Write \(Q\) for the product of the chosen primes in \((P,16P)\), \(Q_g\) for the product in a nonempty table \(g\), and \(T_*\) for the number of such tables.
Write \(D_0\) for the common positive integer multiplier, polynomially bounded in \(P\).
Within each copy take the columns
\[
                         \binom{-B_*^{-1}V}{I}
\]
in [C1108 (13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), extended by zero to the other copies.
Let \(J\) be any nonempty subset of the column indices in the resulting direct sum.
An index within its copy has the form \((u,b,b',l)\) with \(0\le u<R,\ 0\le b<s,\ b'\in\{0,\ldots,s-1\}^{20}\) and sheet \(l\) modulo \(S\).
Write \(b_i=b\) for column \(i\) and put \(t_J=\#\{b_i:i\in J\}\).

Take any torsion-free overgroup \(G\) and any \(n\ge1\).
Keep each coordinate row of these columns that is nonzero on at least one selected column.
Additional rows over \(\mathbb Z[1/Q]H\) are allowed, for example values of signed gates.
Send each retained or additional row to a coordinate and group translate \(e_d w\), \(1\le d\le n,\ w\in G\), multiplying the row on the left, and sum to obtain \(W_i\in(\mathbb QG)^n\).
There are \(M\) distinct pairs \((d,wH)\) used by these assignments, each receiving at most \(\rho\ge1\) rows.
Reserve the pair of each retained identity row for that row alone.
Thus other rows may overlap, and \(M\) counts the pairs before any cancellation.

### Output condition and cost

Let \(Y\) be any injective \(k\)-by-\(n\) matrix over \(\mathbb ZG\) and require the exact equations
\[
           Y W_i=\frac{D_0}{Q}\frac{c_{b_i}}{d_i} Z_i,\qquad
           c_b=\binom{N-1}{b},\quad 1\le d_i\le D,\qquad
           Z_i\in(\mathbb ZG)^k,\quad \|Z_i\|_{\ell^1}\le B,           \tag{1}
\]
with \(d_i\) integers and \(B,D\ge1\).
The norm sums absolute coefficients over all rows.
Signs may be included in \(Z_i\).
Assume one of the three alternatives in C2798, with parameters there denoted here by \(l_*,m_*\).
For the first two alternatives take \(m_*=1\).
In particular \(k\) fixed and at most two terms anywhere in each output suffice with \(l_*=k\).
Then
\[
 \begin{split}
         t_J &\le C_{l_*,m_*}(1+\log B+\log D)
                                      (1+\log P)^{2(l_*-1)},\\
         M &\ge\frac{|J|sT_*}{\rho R t_J},\\
         \frac{P|J|}{M}
             &\le C\rho\,t_J P^{-0.1+10^{-6}+\delta}\log P .            \tag{2}
 \end{split}
\]
The two estimates on positions hold regardless of (1) and the alternatives.
If \(d_i=1\) and \(Z_i=e_{r_i}(g_i-g'_i)\) for group elements \(g_i\ne g'_i\), one has \(t_J\le k\).
In this case retaining all original columns requires \(k\ge s\).

Use the regular group trace summed on matrix diagonals.
If \(\log B=o(P)\), there is an absolute \(\alpha>0\) such that at all sufficiently large stages
\[
       b_Y(e^{-\alpha P/2})
          :=\mathrm t\mathbf1_{(0,e^{-\alpha P/2}]}(|Y|)
                         \ge (1-e^{-\alpha P})\, |J|/M .               \tag{3}
\]
In particular suppose \(l_*,m_*\) are fixed and
\[
    \rho(1+\log B+\log D)\le P^\eta,\qquad
                 0\le\eta<0.1-10^{-6}-\delta.
\]
Then multiplying the right side of (3) by \(\alpha P/2\) gives a quantity tending to zero.
Thus this particular trace comparison cannot certify an unbounded logarithmic loss.
It gives no upper estimate on the actual small spectral mass.
The estimate allows all column choices at each stage and gives no conclusion when the assigned residuals or the placement rule are changed beyond these conditions.

## Argument

### Weights and positions

Eventually \(N<P\).
Every coefficient in \(W_i\) is then integral at the primes through \(N\) since the original denominators divide the \(Q_g\), the additional rows use only inverses of primes of \(Q\), and translations and addition preserve this property.
The private identity row supplies the coefficient one.
Thus (1) meets all valuation hypotheses of C2798, giving the first bound of (2) and the sharper bound for one difference.
For example the nonannihilation requirement in its third alternative holds for \(S'\subset G\) used as the translating set there if \(g_i S' g_i^{-1}\subset H\) for the corresponding translations \(g_i\).
Indeed on the private pair of \(W_i\) the translated products have distinct group labels, and all other contributions remain on the other pairs after removing the final \(g_i\).

For each nonempty table choose one prime \(p_g\) in it.
For every \(i\in J\) and every integer \(2s\le t<3s\), the main inner row of that copy at
\[
                        (g,t,b',l-p_g u)                               \tag{4}
\]
is occupied in the original column.
Indeed before multiplication by \(-1/Q_g\) these rows are given by \((J'_g)^{\mathsf T}\widetilde V_g\).
By the reductions of [C1108 before (10)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), \(J'_g\equiv C_{p_g}\) and \((C_{p_g,u}x)_l=x_{l-p_gu}\).
Only the selected block and sheet are used by this column before the sheet shift.
Thus at (4) the reduction is the corresponding point label times
\[
            (-1)^t\binom{N-1}{t} f(t-b),\qquad
            f(v)=(-1)^{s-1}\binom{v-1}{s-1}\binom{v+s-1}{s-1}.
\]
This is [C1108 (8)](Yin_C_A1108_v1.md#triangles-and-interpolation) with the other twenty factors equal to \(f(0)=1\).
Here \(t<N\), and the upper arguments of the two binomials in \(f(t-b)\) are at least \(s-1\) and below \(4s\).
All three upper arguments are less than \(p_g\), so the coefficient survives.
Multiplication by the nonzero rational \(-1/Q_g\) therefore gives a nonzero entry.

Each fixed row in (4), including its copy, comes from at most \(R t_J\) selected columns.
Indeed \(b'\) is given, \(u\) determines the sheet \(l\), and only the \(t_J\) choices for \(b\) remain.
Thus at least \(|J|sT_* /(R t_J)\) original rows have to be assigned and each pair receives at most \(\rho\).
There are \(\lfloor P/\log_2 P\rfloor\) primes and the split into one table index and digits \(c,a,b\) in C1108 puts at most \(P^{0.009+2(0.4455)}=P^{0.9}\) primes in one table.
Hence \(T_*\ge c P^{0.1}/\log P\) for an absolute \(c>0\).
This gives the remaining bounds in (2).

### Dimension on the assigned cosets

Let \(W\) be the column map with columns \(W_i\) acting from \(\ell^2(H)^J\) to \(\ell^2(G)^n\).
The \(M\) assigned pairs specify orthogonal copies of \(\ell^2(H)\) on the output, invariant for the right action of \(H\).
The identity rows occupy distinct private pairs, with a left translate of the corresponding input on each, so \(\|Wv\|\ge\|v\|\).
Its closed range has right \(H\)-dimension \(|J|\) by polar decomposition.

Equation (1) gives
\[
                 \|Y W\|\le\sqrt{|J|} D_0 2^N B/Q\le e^{-\alpha P}
\]
for some absolute \(\alpha>0\) at large stages.
Indeed \(\log Q\ge cP\) since all chosen primes exceed \(P\), \(N=o(P)\), and \(D_0\) and the total number of columns are polynomially bounded by [C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) and C1114.
With \(\pi=\mathbf1_{(0,e^{-\alpha P/2}]}(|Y|)\), the spectral theorem and injectivity give
\[
             \|(1-\pi)x\|\le e^{-\alpha P/2}\|x\|
                           \qquad(x\in\operatorname{ran}W).
\]
The compression of \(\pi\) to this range has summed \(H\)-trace at least \((1-e^{-\alpha P})|J|\).
It is bounded in trace by the compression to all \(M\) pairs, by inclusion of the projections and positivity.
On each pair \((d,wH)\) the trace is the diagonal value of \(\pi_{dd}\) at \(w\), equal to its diagonal value at the identity by right translation.
This is at most \(\mathrm t(\pi)\), so (3) follows.
Substitution of (2) proves the final assertion.

## Current assessment

[Selected decision](#decision-reviewed-position-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:21 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Original prime columns, placements with a multiplicity bound, restrictions on the output weights, mandatory pairs and the limit of the certified trace contribution. |
| argument | [Argument](#argument) | Small prime valuations, survival of specific table entries, counting copies and compressing the positive spectral space. |
| dependency | [C2798](Yin_C_A2798_v1.md#decision-reviewed-binomial-weights) | Three residual tests and the single-row bound with a common multiplier. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Definitions of the arrays, sheet reductions and parameters, the Schur residual and repeated copies. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective trial columns with the stated repetitions and size control. |

### Decision reviewed-position-count

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:24 |
| status | proved |
| reason | I accept the proof. Counting at one prime per table uses the numerator before division, and the private identity pairs give the unchanged input dimension. The vanishing estimate concerns only the lower bound certified by this compression. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Original prime columns, placements with a multiplicity bound, restrictions on the output weights, mandatory pairs and the limit of the certified trace contribution. |
| argument | [Argument](#argument) | Small prime valuations, survival of specific table entries, counting copies and compressing the positive spectral space. |
| dependency | [C2798](Yin_C_A2798_v1.md#decision-reviewed-binomial-weights) | Three residual tests and the single-row bound with a common multiplier. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Definitions of the arrays, sheet reductions and parameters, the Schur residual and repeated copies. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective trial columns with the stated repetitions and size control. |
| review | [R2786](../audits/reviews/Yin_R_A2786_v1.md#finding) | Independent review of the entire argument, including occurrences in the main array, multiplicities and the two trace compressions. |
