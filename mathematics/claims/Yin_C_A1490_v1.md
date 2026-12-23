---
author: Yin
---
# A logarithmic coefficient bound is equivalent to linear loss with a bounded number of labeled edges

For simple cubic graphs one may ask for a linear lower bound on the logarithm when the number of edges carrying group elements stays bounded.
This question detects precisely the logarithmic height estimate on matrices with bounded support.
A failure can already be realized with one labeled edge per exceptional column, with integral entries in the relevant part of the ordinary inverse and with ordinary logarithms approaching the tree value.

I obtained the equivalence on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [ordinary column elimination](Yin_C_A1487_v1.md#statement) and [realization of prescribed inverse entries](Yin_C_A1489_v1.md#statement).
The support bound counts occupied positions and group elements, independently of the size of the integer coefficients.

## Statement

Use left convolution, regular traces summed on matrix diagonals, \(\mathcal P\) the logarithmic integral over positive singular values omitting the kernel and \(\|T\|_1\) the sum of absolute coefficients.
The following are equivalent.

1. For each \(n,s\ge1\) there is a finite \(C_{n,s}\) such that over all torsion-free groups
   \[
        \mathcal P(T)\ge-C_{n,s}\log(2+\|T\|_1)                    \tag{1}
   \]
   for integral \(n\)-square matrices with at most \(s\) occupied entry and label pairs.
2. For each \(k\ge1\) there is a finite \(C_k\) such that
   \[
                         \mathcal P(B)\ge-C_k N                   \tag{2}
   \]
   for all integral \(N\)-square matrices with at most three signed terms per row and per column, counting repetitions, and all but at most \(k\) columns ordinary integers, on torsion-free groups.
3. For each fixed \(k\ge1\), no sequence as follows has \(\mathcal P(B)/N\to-\infty\).
   Take simple connected cubic bipartite bases with \(N\to\infty\) vertices on each side, girth tending to infinity and invertible ordinary biadjacency \(C\) such that
   \[
                      N^{-1}\log|\det C|\to\tfrac12\log(4/3).
   \]
   Use the single finitely presented torsion-free group \(V_*\) of [C561](Yin_C_A0561_v1.md#the-two-universal-groups).
   Require the cover connected and its biadjacency \(B\) injective.
   In [C1488 (1)](Yin_C_A1488_v1.md#the-finite-matrix) use \(k\) distinguished columns with pairwise distinct \(3k\) incident rows and the following restrictions:
   \[
         W_{:,(b,1)}=e_b-v_b,\qquad
         W_{:,(b,2)}=v_b\in\mathbb Z^k,\qquad W_{:,(b,3)}=0 .
                                                                    \tag{3}
   \]
   Only the second edge in each triple may carry a nonidentity label.
   The base remains connected upon removal of all distinguished column vertices.

In particular it suffices to ask (2) just for the indicated connected injective covers with any prescribed minimum girth and (3), omitting the asymptotic conditions.
The matrix \(W\) in (3) may vary and its entries have no prescribed bound.
When these entries stay bounded, the distinct question of fixed-complexity bounds in A0006 already controls the logarithms by [C1488](Yin_C_A1488_v1.md#the-torsion-free-tests).
Assertion (1) implies such fixed-complexity bounds.
The proof gives no converse from fixed-complexity bounds alone.

## Argument

By [C1487 (3)–(4)](Yin_C_A1487_v1.md#consequences-at-fixed-column-count), assertion 1 gives assertion 2, using \(s=9k^2\) for the residual positive matrix and taking a maximum over the possible numbers of exceptional columns.
If none are exceptional the ordinary integer logarithm is nonnegative by the maximal minor calculation there.
Assertion 2 gives assertion 3.

### Injective failures with identity augmentation

Suppose assertion 1 fails.
We first show that for some fixed size and support bound there are injective \(T\) over \(V_*\) with identity augmentation and
\[
           -\mathcal P(T)/\log(2+\|T\|_1)\longrightarrow+\infty .    \tag{4}
\]
Here and below a single value \(\mathcal P=-\infty\) may be repeated.

If [A0004](../tasks/Yin_T_A0004_v2.md#contract) fails, [C1397, part 3](Yin_C_A1397_v1.md#statement) gives a single injective integral matrix with divergent negative logarithm on the universal finitely presented torsion-free group \(U\).
If A0004 holds, take a sequence violating (1) with the ratio tending to infinity.
For each matrix separately use one formal group letter per distinct label, keeping its integer coefficients and their positions.
By [C561 (2)](Yin_C_A0561_v1.md#statement) its logarithmic infimum over torsion-free markings is unchanged on \(V_*\).
Thus we may achieve ratios tending to infinity on \(V_*\), since the size is unchanged and the support and coefficient sum cannot increase.
Explicitly, for a ratio exceeding \(2j\) in the original group choose an evaluation below \(-j\log(2+\|T_{\rm old}\|_1)\).

In this second case the complex matrix ranks on \(V_*\) are integral.
Take an injective square submatrix of full rank as in [C1397](Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question).
It exists by retaining each column and then each row that increases rank, with all increments exactly one.
It has at most the original logarithm by singular value comparison with equal positive masses.
Rank zero could not give a negative logarithm.
This step also increases neither support nor coefficient sum.
Pass to a subsequence of fixed size.

In either case apply [C560 (1)](Yin_C_A0560_v1.md#statement) at \(t=2\).
The resulting matrices are injective of twice the size with identity augmentation.
The logarithm doubles up to an error \(O(\log(2+\|T_{\rm old}\|_1))\), and the new norm is bounded by a fixed polynomial in \(2+\|T_{\rm old}\|_1\).
The support bound remains fixed because [C560 (4)](Yin_C_A0560_v1.md#the-reducing-summands) uses a fixed matrix on a triangle lift and a fixed number of additions and products at this size.
The product group is finitely presented torsion-free, hence embeds into \(V_*\).
The regular trace law is unchanged by the right coset decomposition.
This proves (4).

### One variable edge per column

By the augmentation, write each of the new matrices as
\[
          T=I_n+X\Delta Y,\qquad
          \Delta=\operatorname{diag}(g_b-1)_{b=1}^k.
\]
For every nonidentity term \(a_b g_b\) in position \((i,j)\), use column \(a_b e_i\) in \(X\) and row \(e_j^*\) in \(Y\).
Append two further terms with the two generators of \(V_*\), taking both the corresponding columns and rows zero.
Use zero padding to keep \(k\) fixed, with identity labels if needed.
All entries of \(YX\) are integers bounded in absolute value by \(\|T\|_1\).
Set
\[
                         S=I_k+YX\Delta .
\]
The two eliminations of
\[
                      \begin{pmatrix} I_n&X\Delta\\-Y&I_k\end{pmatrix}
\]
leave \(T\) and \(S\) respectively with identity pivots.
Both are therefore injective, and \(\mathcal P(S)=\mathcal P(T)\) by multiplicativity for bounded square matrices and the determinant one of the block shears, as in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
This includes a zero ordinary determinant.

Take \(v_b\) in (3) to be column \(b\) of \(YX\).
The three vectors sum to \(e_b\), and using labels \((1,g_b,1)\) gives precisely \(S\) in C1488 (1).
By [C1489](Yin_C_A1489_v1.md#statement) there is a graph with these inverse entries and the required connectivity after deletion, of any minimum girth \(g\ge4\), with side size
\[
                  N_0\le C(k)e^{Ag}\log(2+\|T\|_1)                \tag{5}
\]
for an absolute \(A\).
The cover is connected because the generator labels were included.
By [C1488 (2)](Yin_C_A1488_v1.md#the-finite-matrix) the cover biadjacency is injective and its logarithm differs from the ordinary base logarithm by precisely \(\mathcal P(T)\).

### Making the base logarithm approach the tree value

We can keep all the inverse entries and add ordinary graphs at cost at most an exponential in \(g\) times the right side of (5).
Use ordinary components of side size \(s_g\) as in [C1485 (2)](Yin_C_A1485_v1.md#finite-graphs-approaching-the-tree-value) with minimum girth \(bg\) for a sufficiently large fixed integer \(b\).
They have \(s_g\le \exp(A' g)\) for a fixed \(A'\), with normalized logarithm tending to \(\lambda=\tfrac12\log(4/3)\).
For the [join of C1485](Yin_C_A1485_v1.md#joining-components-while-preserving-the-original-matrices), take \(b\) large enough that the added size \(d_g\) in each join is \(o(s_g)\), using the exponential upper bound on \(d_g\) and the tree ball lower bound on \(s_g\).
The correction in the ordinary logarithm is between zero and \(d_g\log3\).

Join
\[
                       J=\lceil g N_0/s_g\rceil
\]
such components successively, choosing edges away from the distinguished columns.
In the construction of C1489 one may take an internal edge of a last link and thereafter edges of added components.
The connectivity after removal of distinguished columns persists, since the paths replace edges by connected paths in what remains and the new blocks join these paths.
The exact elimination of the join restores old right sides supported on the old rows.
The same reasoning as in [C1488](Yin_C_A1488_v1.md#preserving-the-inverse-entries) keeps all entries in (3) fixed at their values for this \(T\).
The final graph has girth at least \(g\) and side size
\[
       N=N_0+J(s_g+d_g)\le C'(k)e^{A''g}\log(2+\|T\|_1)             \tag{6}
\]
with a fixed \(A''\).
Indeed \(Js_g\le gN_0+s_g\).
The original graph's fraction is at most \(1/g\), and all joining corrections together have total size \(o(Js_g)\).
The ordinary normalized logarithm therefore tends to \(\lambda\) as \(g\to\infty\), uniformly in the initial graph, since its ordinary logarithm is between zero and \(N_0\log3\).

For every successive integer \(g\) choose a matrix in (4) with ratio greater than \(g C'(k)e^{A''g}\).
Then by (6) and the same exact difference from C1488,
\[
                 \mathcal P(B)/N\le \log3-g .
\]
The side size tends to infinity by the girth condition.
This contradicts assertion 3 and completes the equivalence.
The girth here can increase arbitrarily slowly compared with \(\log N\), since (4) alone gives no power rate.

## Current assessment

[Selected decision](#decision-reviewed-height-and-size)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:04 |
| status | open |
| reason | The coefficient and support bounds, both rank cases, the prescribed inverse entries and the quantitative enlargement await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between the coefficient height estimate at fixed support and a linear logarithm bound at boundedly many exceptional columns, even testing only the indicated connected injective covers approaching the tree in the base. |
| argument | [Argument](#argument) | Pass to injective identity augmentation on a fixed group, put each label on one edge via an identity pivot, prescribe integer inverse entries and enlarge the ordinary part while retaining the loss. |
| dependency | [C1487](Yin_C_A1487_v1.md#decision-reviewed-ordinary-columns) | (3)–(4) for arbitrary sparse inputs with boundedly many exceptional columns. |
| dependency | [C1488](Yin_C_A1488_v1.md#decision-reviewed-fixed-inverse) | Exact difference from the ordinary logarithm and preservation of the specified entries under joining. |
| dependency | [C1489](Yin_C_A1489_v1.md#decision-initial) | Realization of any prescribed rational triples with logarithmic size bound for fixed girth and number of columns. |
| dependency | [C1485](Yin_C_A1485_v1.md#decision-reviewed-cubic-limits) | Ordinary components and joining with zero Schur correction. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Divergence if A0004 fails and submatrix comparison when ranks are integral. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal group and equality of infima for fixed word matrices. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the formula with a fixed auxiliary support. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and unit shears for the injective pivot identity. |

### Decision reviewed-height-and-size

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:08 |
| status | proved |
| reason | I accept the proof. The two identity pivots keep the logarithm on injective inputs and the variable edges remain disjoint. The girth may grow slowly since the height obstruction comes with no fixed power rate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between the coefficient height estimate at fixed support and a linear logarithm bound at boundedly many exceptional columns, even testing only the indicated connected injective covers approaching the tree in the base. |
| argument | [Argument](#argument) | Pass to injective identity augmentation on a fixed group, put each label on one edge via an identity pivot, prescribe integer inverse entries and enlarge the ordinary part while retaining the loss. |
| dependency | [C1487](Yin_C_A1487_v1.md#decision-reviewed-ordinary-columns) | (3)–(4) for arbitrary sparse inputs with boundedly many exceptional columns. |
| dependency | [C1488](Yin_C_A1488_v1.md#decision-reviewed-fixed-inverse) | Exact difference from the ordinary logarithm and preservation of the specified entries under joining. |
| dependency | [C1489](Yin_C_A1489_v1.md#decision-reviewed-inverse-realization) | Realization of any prescribed rational triples with logarithmic size bound for fixed girth and number of columns. |
| dependency | [C1485](Yin_C_A1485_v1.md#decision-reviewed-cubic-limits) | Ordinary components and joining with zero Schur correction. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Divergence if A0004 fails and submatrix comparison when ranks are integral. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal group and equality of infima for fixed word matrices. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Identity augmentation and the formula with a fixed auxiliary support. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and unit shears for the injective pivot identity. |
| review | [R1447](../audits/reviews/Yin_R_A1447_v1.md#finding) | Independent inspection of the three equivalent conditions, both rank alternatives, the full C1489 realization and the limiting argument. |
