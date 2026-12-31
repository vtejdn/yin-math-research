---
author: Yin
---

# Lost ranks at all the augmented pivots and triangular outputs

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), [C506](Yin_C_A0506_v1.md#statement) bounds an augmented nullity at individual pivots.
For the arithmetic circuits the augmented rational Schur complement vanishes entirely.
The loss of rank **in addition** to this rational nullity restricts even triangular outputs with different diagonal blocks.
The inverse test in [C2814](Yin_C_A2814_v1.md#stable-changes-of-basis) separately allows an arbitrary auxiliary block with finite rational inverse when splitting into copies of the same matrix.

## Statement

### Arithmetic inputs

Use the full matrix \(X\) of [C1108](Yin_C_A1108_v1.md#statement) or [C2801](Yin_C_A2801_v1.md#statement), including all copies in its definition and the common positive multiplier \(D_0\).
Let \(l\) be the number of copies within \(X\).
There are \(n=l n_0\) outer inputs, with
\[
             d=20,\quad s=\lfloor P^{1-10^{-9}}\rfloor,\quad
             R=\lfloor P^{10^{-6}}\rfloor,\quad S=32PR+1,
             \qquad n_0=R S s^{d+1},\quad m_0=S N(16P)^d
\]
using the respective line length \(N\).
Let \(m_g\) be the width of table \(g\) with all correction rows.
For a matrix \(D\) integral at \(p\) after augmentation \(\epsilon\), write
\[
                \delta_p(D)=\operatorname{rk}_{\mathbb Q}\epsilon(D)
                         -\operatorname{rk}_{\mathbb F_p}
                                                (\epsilon(D)\bmod p).
\]
Put \(m_*=\max_g(m_g-m_0)\), and let
\[
                     \Delta=m_0-2 S s^{d+1}-m_* .
\]
Then \(\Delta=(1-o(1))m_0\).
At every sufficiently large stage and for every prime \(p\mid Q\),
\[
                                 \delta_p(X)\ge l\Delta .                 \tag{1}
\]
If \(p\nmid D_0\) we also have \(\delta_p(X)\le l(m_0+m_*)\).

### Triangular transformations

Start with \(u\ge1\) copies of \(X\) under arbitrary possibly different group homomorphisms to a common group, and any identity summands.
Take invertible rational group-ring changes of basis on the left and right.
Let \(\Pi\) here denote a set of primes dividing \(Q\) at which both changes and their inverses have integral **augmentation**.
Suppose the result is upper block triangular with square diagonal blocks \(D_i\) and denote the whole result by \(T\).
The \(D_i\) can be unrelated.
Define the excess at augmentation
\[
           \sigma=\operatorname{rk}_{\mathbb Q}\epsilon(T)
                         -\sum_i\operatorname{rk}_{\mathbb Q}\epsilon(D_i)
                 =\sum_i\dim_{\mathbb Q}\ker\epsilon(D_i)-un .
\]
Then \(\sigma\ge0\), and
\[
                     u l\Delta\le \sigma+\sum_i\delta_p(D_i)
                                \qquad(p\in\Pi).                  \tag{2}
\]
Among the diagonal blocks omit any with zero drop at all primes in \(\Pi\).
Suppose the rest, indexed by \(I\), are integral group matrices.
With the absolute sum of all coefficients and Euler's number \(\mathrm e\),
\[
            \boxed{\quad
            \sum_{i\in I}\|D_i\|_{\ell^1}\ge
             \mathrm e\,(u l\Delta-\sigma)_+
                                  \sum_{p\in\Pi}\log p .\quad}     \tag{3}
\]
If all the remaining blocks have uniformly bounded coefficient sum and \(\Pi\) is nonempty then \(\sigma\ge u l\Delta\) eventually.
For a block diagonal result with no excess, bounded blocks and the allowed zero-drop auxiliaries, the common denominator of the two changes and their inverses must therefore include every prime of \(Q\).

For integral invertible changes over the integral group ring and \(\sigma=o(u l m_0)\), (3) gives
\[
                   \sum_{i\in I}\|D_i\|_{\ell^1}
                         \ge c u n P^{1-10^{-6}+20\cdot10^{-9}}.         \tag{4}
\]
The assertions persist for the circuit linearizations with unit triangular auxiliary pivot.
They impose no individual determinant bound for a triangular factor.
A large drop can be carried by a separate rationally invertible block whose augmentation has no integral inverse at the prime.

## Argument

### At a single table

Work before multiplication by \(D_0\) in each copy.
Use the [pivot and sheet formulas in C1108](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) with the [modified weights when appropriate](Yin_C_A2801_v1.md#line-identities-and-integral-division).
At augmentation the Schur complement vanishes because \(\epsilon(1-\zeta)=0\).
Thus the rational nullity of the full \(X\) is \(n\), unchanged by the scalar.
At \(p\) let \(g\) be its unique table, so \(Q_g\) has valuation one and every other table pivot is invertible over \(\mathbb Z_{(p)}\).
Eliminating the other pivots there preserves the rank difference and leaves
\[
                        \begin{pmatrix}
                           Q_g I_{m_g}&V\\
                           U&U V/Q_g
                        \end{pmatrix},
                \qquad U=\epsilon(U_g),\quad V=\epsilon(V_g).
\]
Its rational rank is \(m_g\).
Its rank modulo \(p\) is exactly \(\operatorname{rk}_p V+\operatorname{rk}_p U\).
Indeed the first components of its image form the image of \(V\bmod p\).
For a lift \(x\) of an outer input with \(V x\equiv0\bmod p\), we have \(V x/Q_g\) integral at \(p\).
Thus on inputs with first output zero modulo \(p\) the second outputs lie in the image of \(U\bmod p\), and every such value occurs from an inner input.

Each of the two ranks is at most \(S s^{d+1}+(m_g-m_0)\).
For the main columns of \(U\), the map modulo \(p\) first stacks the same array of sheets into blocks \(\rho\in[R]\) by \(C_p\) with the common mask and scalar of C1108 (10) and the preceding reductions.
Then on each block and sheet it applies the same transposed grid array of (8), as the point labels all augment to one.
Thus it factors through applying that grid array just once per sheet, then repeating its output with the corresponding shifts.
The intermediate dimension is \(S s^{d+1}\).
For the main rows of \(V\), each block and sheet uses the same weighted grid array.
The ensuing \(C_p^{\mathsf T}\) sums the shifted arrays.
One may sum the shifted inputs first and then apply the weighted grid array once per sheet, again giving that intermediate dimension.
The deleted line corrections add at most \(m_g-m_0\) separate columns or rows.

This proves the lower bound \(m_g-2S s^{d+1}-2(m_g-m_0)\ge\Delta\) per copy.
A prime dividing \(D_0\) can only increase the drop, and otherwise the upper bound is \(m_g\) per copy.
Now \(m_*=O(SP^9)\), \(N\asymp s\), so \(m_*/m_0=o(1)\) and
\[
               \frac{S s^{d+1}}{m_0}
                   =\frac{s^{d+1}}{N(16P)^d}=O(P^{-20\cdot10^{-9}}).
\]
This proves (1).

### Charging the excess or the diagonal blocks

Augmentation is unchanged by the group homomorphisms.
As in [C506](Yin_C_A0506_v1.md#statement), changes invertible at augmentation over the local ring preserve both ranks, and identity summands contribute zero drop.
This also covers the circuit matrices by the [integral gate elimination](Yin_C_A2814_v1.md#the-two-normalizations).
Over any field a block upper triangular matrix has rank at least the sum of the diagonal ranks.
Indeed take nonsingular minors of maximal order in the diagonal blocks and combine their row and column selections to get a nonsingular triangular block minor.
Over \(\mathbb Q\) this gives \(\sigma\ge0\), with its nullity description by rational nullity of the input.
Over \(\mathbb F_p\) subtract the resulting lower bound from the rational rank of the whole matrix to obtain (2).

Choose a nonzero maximal-rank augmented minor of each integral block, with determinant \(a_i\), taking one for rank zero.
For each prime \(p\) its valuation is at least \(\delta_p(D_i)\).
In fact elimination in the square minor over \(\mathbb Z_{(p)}\) using unit pivots leaves a square divisible entrywise by \(p\) of order at least \(\delta_p(D_i)\).
These changes multiply the determinant only by units.
Hadamard bounds \(|a_i|\) by the product of the selected column sums of absolute values.
Their sum is at most \(\|D_i\|_{\ell^1}\).
Since \(\log x\le x/\mathrm e\) for \(x>0\), this proves
\[
           \sum_{p\in\Pi}\delta_p(D_i)\log p
               \le\log|a_i|\le \|D_i\|_{\ell^1}/\mathrm e .
\]
Summing and applying (2) gives (3).
For all sufficiently large \(P\) at bounded coefficient sum, the absolute value of each chosen minor is less than \(P\).
This gives the bounded-block conclusion, since a prime absent from the denominators of the four matrices is also absent after augmentation.

Finally under integral equivalence take every table prime in \(\Pi\).
Then \(\log Q\ge P\log2-\log P\), and
\[
                        m_0/n_0\asymp P^{20\cdot10^{-9}-10^{-6}} .
\]
This gives (4).

## Current assessment

[Selected decision](#decision-reviewed-augmented-losses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:57 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Augmented rank drops and the diagonal coefficient bound for arbitrary block triangular results. |
| argument | [Argument](#argument) | The residual single table, common sheet arrays, triangular minors and total prime divisibility. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Original widths, weights, shifts in the table factors and the vanishing augmented Schur complement. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | New line lengths and weights with unchanged table maps and correction estimates. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Unit triangular gate elimination for the same circuits. |
| support | [C506](Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination) | Comparison to the general modular nullity obstruction under integral basis changes. |

### Decision reviewed-augmented-losses

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:01 |
| status | proved |
| reason | I accept (1)–(4) with the prime sets used in the proof. In the denominator conclusion take every prime of Q absent from the four denominators, requiring zero drop of the omitted auxiliaries at every such prime. In (4) take all primes of Q and use I for that full set. An empty set in (2)–(3) does not give a denominator restriction by itself. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Augmented rank drops and the diagonal coefficient bound for arbitrary block triangular results. |
| argument | [Argument](#argument) | The residual single table, common sheet arrays, triangular minors and total prime divisibility. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Original widths, weights, shifts in the table factors and the vanishing augmented Schur complement. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | New line lengths and weights with unchanged table maps and correction estimates. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Unit triangular gate elimination for the same circuits. |
| support | [C506](Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination) | Comparison to the general modular nullity obstruction under integral basis changes. |
| review | [R2804](../audits/reviews/Yin_R_A2804_v1.md#finding) | Independent review of the rank formulas, shifts, diagonal and excess estimates, and the precise use of the prime sets. |
