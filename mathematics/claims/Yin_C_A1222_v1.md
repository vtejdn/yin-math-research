---
author: Yin
---
# Prescribing the logarithms of the smallest singular values of sparse invertible pencils

The negative logarithmic determinant on a torsion-free group can be concentrated at a prescribed depth.
More generally, on one finitely presented torsion-free group the decreasing list of rescaled negative logarithms can approximate **any** nonnegative decreasing integrable function.
The trace unit for the list is smaller than the matrix size.
The approximation holds in integral over the full list and all the matrices have bounded inverses in the regular representation.

I obtained this result for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the [sparse tests in S49](../strategies/Yin_S_A0049.md#current-question-and-mechanism).
The arithmetic construction is [C1108](Yin_C_A1108_v1.md#statement).
Two free copies replace its singular central difference by an invertible operator.
Connecting the outputs of successive copies controls the depths, and the total determinant controls all the auxiliary singular values.

## Statement

### A list measured in units of trace

Use left convolution, the summed trace \(\mathrm t\) on matrices and the integral
\(\mathcal P(B)=\mathrm t\log|B|\) for a boundedly invertible matrix.
For a positive integer \(D\), a real \(L>0\) and a boundedly invertible \(M\)-square matrix \(B\), let \(w_{B,L,D}\) on \(u>0\) be the decreasing rearrangement of \(L^{-1}\log^-|B|\) in trace units \(D\), extended by zero beyond \(M/D\).
In particular
\[
  |\{u:w_{B,L,D}(u)>a\}|
      =D^{-1}\mathrm t\mathbf1_{[0,e^{-aL})}(|B|) \qquad(a\ge0).
                                                                    \tag{1}
\]
Here \(\log^-s=\max(0,-\log s)\).
By decreasing we allow equality.

One can fix a two-generator torsion-free group \(J\) with no nontrivial finite-dimensional linear representations over any field.
One can require either finite presentability or decidability of the word problem.
In the first case one may take [the fixed group \(V_*\) of C561](Yin_C_A0561_v1.md#the-two-universal-groups).
For **any** finite generating list \(s_1,\ldots,s_b\) of the chosen group use pencils
\[
 \begin{split}
        B&=A+\sum_{j=1}^b s_j P_j,\qquad
        A\in\{0,1,-1\}^{M\times M},\\
        \det\left(A+\sum_{j=1}^b X_j P_j\right)
             &=\pm\prod_{j=1}^b X_j^{l_j},\qquad l_j\ge0,           \tag{2}
 \end{split}
\]
where the \(X_j\) commute and the \(P_j\) are disjoint diagonal projections with entries zero and one.
Require **at most three terms in each row and each column**, counting the labels separately, and a bounded inverse in the regular representation.
There is no uniform bound required on the inverses.

For every nonnegative decreasing \(f\in L^1(0,\infty)\) and every sufficiently large real \(L\) one can choose such a pencil and \(1\le D\le M\) with
\[
      M=L^{O(1)},\qquad M/D=O(L^{1-\eta}),\quad \eta=10^{-10},
      \qquad \|w_{B,L,D}-f\|_{L^1(0,\infty)}\rightarrow0.            \tag{3}
\]
Here the limit is as \(L\rightarrow\infty\), and constants may depend on the generating list and \(f\).
For a bounded step function of compact support with finitely many steps the error is \(O(L^{-\eta})\).

### Consequences

For the [logarithmic averages \(B_T\) of C1212](Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits), (3) gives
\[
 \begin{split}
  \frac{-\mathcal P(B)}{DL}&\rightarrow\int_0^\infty f(u)\,du,\\
  \frac{t}{D}\big(M-B_{tL}(B)\big)
      &=\int_0^\infty\min(t,f(u))\,du+o(1)
                          \qquad\text{uniformly in }t>0.             \tag{4}
 \end{split}
\]
For \(f\ne0\) this gives \(\mathcal P(B)/M\le -M^\gamma\) for some \(\gamma>0\) and arbitrarily large \(M\).
In particular even the sparse, boundedly invertible tests of (2) disprove a linear lower bound in the total coefficient norm.
The sizes grow.
The conclusion does not decide finiteness of the logarithmic integral for one arbitrary matrix on a torsion-free group.

## Argument

### An invertible output with a small pivot cost

Write \(\alpha=10^{-9}\).
Take the parameters and repetitions of [C1108, (2)](Yin_C_A1108_v1.md#parameters-and-the-split-weights) at sufficiently large \(P=2^m\) with \(m\) a multiple of \(2000\).
Use its \(Q\), with \(\ell=\log Q\asymp P\), and \(n\), the total number of outer positions, polynomially bounded in \(P\).
Grouping its copies, write the resulting square integer matrix as
\[
                 D_0\begin{pmatrix} B_*&V\\ U&Z\end{pmatrix}
\]
with a scalar \(1\le D_0=P^{O(1)}\).
Here \(B_*\) includes all the repetitions of the positive diagonal pivots \(Q_g\), and the last row and column blocks have size \(n\).
The [Schur identity (13) there](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) reads
\[
                  Z-U B_*^{-1}V=(1-\zeta)\Xi C/Q                   \tag{5}
\]
with \(\zeta\) a central group element of infinite order, \(\Xi\) a diagonal of group labels and \(C\) a diagonal of nonzero integers with \(\log\|C\|=O(P^{1-\alpha})\).
The ambient group \(G_P\) is finitely presented and torsion-free.
The [cost estimates there](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) give, with \(k\) the size of this matrix and \(s\) its signed circuit cost,
\[
 \begin{split}
        k+s &= O(n P^{1-\alpha}),\\
        \log\det(D_0 B_*)&=O(n P^{1-\alpha}).                       \tag{6}
 \end{split}
\]
For the second bound, per copy the main pivots cost \(m_0\ell\) with \(m_0/n_0=O(P^{20\alpha-10^{-6}})\).
The extra pivots cost \(O(SP^9\ell)\) with \(n_0=RSs^{21}\) in the parameter notation of C1108, where its \(s\) is \(\lfloor P^{1-\alpha}\rfloor\) and \(R\ge1\).
Thus the extra cost divided by \(n_0\) is \(O(P^{-11+21\alpha})\).
The additional cost of \(D_0\) is \(O(k\log P)\) with \(k=O(nP^{0.1})\).
This explains why the loss remains large even with two full sets of pivots.

Use two copies in the free product \(G_P*G_P\).
Take the same outer input for both, give them separate pivot inputs and keep both pivot outputs.
Premultiply the two outer outputs by \(\Xi_1^{-1},\Xi_2^{-1}\) respectively and add.
This uses just \(O(n)\) further signed gates.
In the resulting integral matrix
\[
                          \begin{pmatrix} B_0&V_0\\ U_0&Z_0\end{pmatrix}
\]
we have \(B_0=(D_0 B_*)\oplus(D_0 B_*)\), and (5) gives
\[
                  H=Z_0-U_0 B_0^{-1}V_0
                         =D_0(2-\zeta_1-\zeta_2) C/Q .              \tag{7}
\]
Each central letter commutes with the labels of its own copy.

The two letters generate a free group of rank two.
On its tree the adjacency operator has norm at most \(2\sqrt3\).
Indeed orient the edges away from the identity and bound twice the absolute product at parent and child by \(1/\sqrt3\) times the squared modulus at the parent plus \(\sqrt3\) times that at the child.
Summation gives \(2\sqrt3\) at each nonroot vertex and at most that at the root.
The same bound holds on all right cosets.
Hence the real part of \(2-\zeta_1-\zeta_2\) is at least \(2-\sqrt3\), giving a bounded inverse by the lower bound for both the operator and its adjoint.
Its norm is at most four.
Consequently \(H\) is invertible and
\[
  \log\|H\|\le -\ell+O(P^{1-\alpha}),\qquad
  \mathcal P(H)=-n\ell+O(nP^{1-\alpha}).                             \tag{8}
\]
For the lower bound all singular values are at least \((2-\sqrt3)/Q\).

### Connecting successive outputs

For an integer \(r\ge1\), use \(r\) copies of the block in (7) over the **same** group.
Use variables \(x_0,\ldots,x_{r-1}\) of width \(n\) and separate pivot variables \(y_1,\ldots,y_r\).
Take as rows
\[
 \begin{array}{ll}
    B_0 y_i+V_0 x_{i-1}                                  &1\le i\le r,\\
    U_0 y_i+Z_0 x_{i-1}-x_i                              &1\le i<r,\\
    U_0 y_r+Z_0 x_{r-1}.&
 \end{array}
\]
For the resulting square matrix, eliminating the first two sets in chronological order uses \(r\) pivots \(B_0\) and \(r-1\) pivots \(-I_n\).
The final output in \(x_0\) is \(H^r x_0\).
All pivots and this output are boundedly invertible.
By [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the [unit shear formula](../audits/literature/HS07/Yin_U001.md#block-trace-weights), the determinant logarithm is
\[
                  r\mathcal P(B_0)+r\mathcal P(H)
                       =-rn\ell+O(rnP^{1-\alpha}).                  \tag{9}
\]
There is a closed subspace of group dimension \(n\) where the output norm is at most \(\|H\|^r\) times the input norm.
Indeed impose zero in the first two sets of rows, solving successively from \(x_0\).
This bounded graph contains \(x_0\) as one coordinate, so projection onto it has a bounded inverse between the graph and the original \(n\) columns.
The dimensions agree by polar decomposition.

Use a separate variable for each signed circuit gate, with a defining row having the new variable with coefficient one, and impose the final outputs as rows.
When an input or a gate is used more than twice, use a binary tree of copies so that each variable is used at most twice after its definition.
There are \(O(rnP^{1-\alpha})\) wires, since every gate uses at most two signed translates and there are at most this many gates and final coordinates.
Use separate copies at repeated terms so each row and column has at most three terms, all signed labels or scalar units.
The new variables eliminate with unit triangular pivots.
The resulting sparse matrix \(A_r\) has size \(k_r=O(rnP^{1-\alpha})\), operator norm at most three by the row and column bounds, the same determinant logarithm (9) and a bounded inverse.
The small graph just described lifts by solving the defining equations.
The original coordinates remain part of the inputs, so its dimension and the upper bound \(\|H\|^r\) on the norm ratio persist.

### Identity augmentation and bounded multiplicity of labels

Apply [C560](Yin_C_A0560_v1.md#the-reducing-summands) at its parameter \(2\) to \(A_r\), using the direct product with its fixed torsion-free triangle lift \(\Gamma\).
This gives a positive integral matrix \(T_r\) of size \(2k_r\) with bounded inverse and augmentation the identity.
On a reducing summand the spectral law is exactly that of \(A_r^*A_r\), with its summed trace.
By [C560, (1)](Yin_C_A0560_v1.md#statement) its determinant logarithm differs from twice (9) by \(O(k_r\log(2k_r))\), since \(\|A_r\|_{\ell^1}\le3k_r\).
In particular
\[
  \begin{split}
      \mathcal P(T_r)&=-2rn\ell+
                       O(rnP^{1-\alpha}\log(2rP)),\\
      \mathrm t\mathbf1_{[0,\exp(-2r\ell+C_1 rP^{1-\alpha})]}(T_r)&\ge n
  \end{split}                                                           \tag{10}
\]
for a fixed \(C_1\).
The dimension bound follows by intersection of the small graph with the complementary spectral subspace for \(|A_r|\) and then squaring.
The displayed formula (4) of C560 also gives a linear bound \(O(k_r)\) for the total coefficient sum of \(T_r\).
Indeed the row and column sums of \(A_r\) are bounded and the tensor matrices there have fixed size and coefficients.
This bounds the row and column sums of every factor and of their fixed products.
The labels used in \(T_r\) are products of a bounded number of circuit labels, fixed letters and their inverses.

### One fixed pair of generators

We detail the length control since an embedding separately for each \(P\) would not suffice.
Take the free product of the groups \(G_P*G_P\) for the powers \(P\) used above and then its direct product with \(\Gamma\).
Call the result \(G\).
It is torsion-free and recursively presentable with a countable marking.
Use the effective construction of C1108 for a fixed sufficiently large starting exponent.
The word problems of its component groups are uniformly decidable by [C1114](Yin_C_A1114_v1.md#effective-small-spaces).
The fixed \(\Gamma\) also has decidable word problem.
Indeed its quotient by the displayed infinite cyclic center is the hyperbolic triangle group by the [lift in C560](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation).
That group acts faithfully by orientation preserving hyperbolic isometries, so is linear over the reals by the hyperboloid model.
A fixed finite set of matrices can be computed in its finitely generated coefficient field by fixing a transcendence basis over the rationals and a finite vector space basis with multiplication table over the rational function field.
This only requires the existence of a fixed algorithm for this group.
For a word trivial in the quotient, enumerate proofs equating it to powers of the central generator.
One must succeed and the power is unique.
Free product normal forms and the direct product test now give decidability for \(G\).

Enumerate a generating list \(g_i\) of \(G\) including the labels of each block (7) and its signed circuit.
Arrange that the indices of all labels used up through parameter \(P\) are polynomially bounded in \(P\).
Indeed the number of labels in the circuit description is polynomially bounded in \(P\), and we can include one more generator of an independent enumeration at each parameter.
No search for short representatives is needed.
All labels in that list are specified by finite words in their component presentations.
Allow repetitions and add the fixed generators of \(\Gamma\) first.

Use the [short code in C774](Yin_C_A0774_v1.md#counting-the-translations).
In \(G*F(a,b,c)\) enumerate all positive words \(w_i\) on \(a,b\), including the empty word, by length and then lexicographically.
Set \(u_i=w_i c w_i^{-1}\).
Adjoin a stable letter \(v\) with \(v^{-1}u_i v=g_i u_i\) for every \(i\).
The two lists are free by projection to \(F(a,b,c)\) and reduction between successive powers of \(c\).
By the [HNN normal form and tree argument](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) the base embeds and torsion-freeness persists.
The resulting group is generated by \(a,b,c,v\), since
\[
                        g_i=v^{-1}u_i v u_i^{-1}.
\]
Thus these labels have balanced words of length \(O(1+\log i)\), meaning zero exponent sum in each letter.

The same countable code preserves decidability.
In the free projection record the accumulated prefix in \(F(a,b)\) at each nonzero \(c\)-power of the reduced word, ignoring all \(c\)'s when accumulating the prefix.
Require each recorded prefix to be a positive word or empty and the final total prefix to be trivial.
This is exactly membership in the projected subgroup, with the corresponding list of powers of the \(u_i\) as rewriting.
Necessity follows by reduction in the free list, since different consecutive indices leave a nontrivial word between their powers of \(c\).
Sufficiency follows by multiplication.
Lift this unique rewriting to the list under consideration and compare with the original element using the base word problem.
Both subgroup tests and rewritings are therefore available for reduction past the stable letter.
The four-generator group is recursively presentable by substitution in its countable presentation.

Use [C561](Yin_C_A0561_v1.md#statement) on this four-generator group for the decidable version.
For the finitely presented version use its embedding in \(U\) and then in \(V_*\) as in [C561](Yin_C_A0561_v1.md#the-two-universal-groups).
In either case take the chosen finite generating list of the ambient group and substitute fixed words for the four generators.
Each balanced word remains balanced.
Every label of \(T_r\) consequently has a balanced word of length \(O(\log P)\), uniformly in \(r\).
The subgroup embedding preserves the regular spectral laws and norm bounds by right cosets.

Use the [sparse construction of C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) for all these words.
For clarity, copy inputs by binary trees, compute each signed term by a chain of equations and sum with binary additions.
A positive letter takes \(u\) to a fresh \(w\) by \(s_j u-w=0\), an inverse by \(s_jw-u=0\).
Use a fresh copy of the source before each such step.
No two letter positions share a row or column, so permutations put them on disjoint diagonals.
Repeated terms use separate leaves, and all final signs are handled by scalar terms.
The row and column bounds of three follow from at most two uses after definition and at most two terms computed at each gate.
Over the commuting Laurent ring the auxiliary pivots give a signed monomial with nonnegative exponents.
All balanced words become one and the final matrix becomes the augmentation of \(T_r\).
This proves (2).
Over the group the auxiliary pivots are signed unitaries.
Thus the resulting pencil \(B_r\) is boundedly invertible with the determinant logarithm in (10).
The spectral subspace in (10) again lifts to a graph with the same upper bound on the norm ratio.
In particular (10) holds with \(|B_r|\) in the second line.
The size is
\[
                          M_r=O(rnP^{1-\alpha}\log P).               \tag{11}
\]

### Prescribing all depths together

Given \(L\) large choose the largest permitted \(P\le\sqrt L\), so \(P\asymp\sqrt L\).
Use \(j=\lceil L\rceil,\ h=\lceil L^{1/4}\rceil\).
Approximate \(f\) on \((0,h)\) by its means \(a_i\) on successive intervals of length \(1/j\), \(1\le i\le hj\), using zero outside.
Call the resulting function \(f_L\).
It is decreasing and converges to \(f\) in \(L^1\) by density of continuous compactly supported functions and contractivity of averaging and restriction.
For the stated step functions the error is \(O_f(1/j)\).

Use
\[
           r_i=\max(1,\lceil a_i L/(2\ell)\rceil),\qquad
           B=\bigoplus_i B_{r_i},\qquad D=nj.
\]
Every \(r_i\) is polynomially bounded since \(a_i\le j\|f\|_1\), and
\[
          \sum_i r_i\le hj+\frac{jL}{2\ell}\|f\|_1=O_f(j L/P).
\]
The direct sum satisfies (2).
It has polynomial size \(M\ge D\), with
\[
                      M/D=O_f(L P^{-\alpha}\log P)
                                     =O_f(L^{1-\eta})                \tag{12}
\]
by (11).
By (10), (12) and \(\|B\|\le3\),
\[
 \left|\int w_{B,L,D}-\int f_L\right|
       \le \frac{2 h\ell}{L}
            +O_f(P^{-\alpha}\log L)+\frac{M\log3}{DL}
       =O_f(L^{-\eta}).                                              \tag{13}
\]
Here the first term bounds the rounding error and the last the positive logarithms.
For a lower bound on the list, each block supplies trace at least \(n\) at depth at least
\[
                    r_i(2\ell-C_1 P^{1-\alpha})/L .
\]
These depths are decreasing in \(i\) for large \(L\).
Thus the full decreasing list is at least \((1-O(P^{-\alpha}))f_L\) almost everywhere by counting the first \(i\) blocks on interval \(i\).
The integral of the negative part of \(w_{B,L,D}-f_L\) is \(O_f(P^{-\alpha})\).
Together with (13) this proves (3), including the step function rate.

The positive logarithm bound used in (13) gives the first assertion of (4).
For the second, the left side equals \(\int\min(t,w_{B,L,D})\) by (1), and the difference of the integrals is bounded by the \(L^1\) error independently of \(t\).
Finally if \(\int f>0\), (12) gives negative logarithmic loss per coordinate at least \(c_f L^\eta\).
The polynomial upper bound on \(M\) and \(M\ge j\) give the asserted power of the size.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-depths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:08 |
| status | open |
| reason | The proposed result tracks the singular subspaces and determinant through two free copies, a serial connection and fixed group embeddings. It requires review of both the power saving and the preservation of all the restrictions on the pencils. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers, the two group versions, pencil restrictions, full rearrangement, rates and consequences (1)–(4). |
| argument | [Argument](#argument) | Schur computation, free letters, graph subspaces, costs, encoding, fixed group choices and estimates through (13). |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Its (2), (13), final repetitions, pivot sizes and signed operation counts giving (5)–(6), including the effective construction. |
| dependency | [C1114](Yin_C_A1114_v1.md#effective-small-spaces) | Small graphs in the arithmetic construction and the uniform word problem argument for the input groups. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The triangle lift, equations (1) and (4) there at size two and the spectral summand, inverse and augmentation used in (10). |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal group and embeddings preserving torsion-freeness and the word problem in the specified cases, excluding all nontrivial linear representations. |
| dependency | [C774](Yin_C_A0774_v1.md#decision-reviewed-uniform-tests) | The short balanced code in the translation count, extended to a countable list here. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal form, embedding and conjugacy into the base for torsion elements. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Sparse implementation by balanced words, disjoint letter positions and commuting determinant. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic determinant of bounded invertible products with summed traces. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and diagonal sums under the same trace convention. |
| support | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Logarithmic average convention for (4). |

### Decision reviewed-prescribed-depths

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:25 |
| status | proved |
| reason | I accept both group versions, the power saving and control of the entire decreasing list. The review directly checked the required sparse construction in C781 and supplies the attribution for the tree estimate. The two fixed groups serve different additional requirements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers, the two group versions, pencil restrictions, full rearrangement, rates and consequences (1)–(4). |
| argument | [Argument](#argument) | Schur computation, free letters, graph subspaces, costs, encoding, fixed group choices and estimates through (13). |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Its (2), (13), final repetitions, pivot sizes and signed operation counts giving (5)–(6), including the effective construction. |
| dependency | [C1114](Yin_C_A1114_v1.md#effective-small-spaces) | Small graphs in the arithmetic construction and the uniform word problem argument for the input groups. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The triangle lift, equations (1) and (4) there at size two and the spectral summand, inverse and augmentation used in (10). |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal group and embeddings preserving torsion-freeness and the word problem in the specified cases, excluding all nontrivial linear representations. |
| dependency | [C774](Yin_C_A0774_v1.md#decision-reviewed-uniform-tests) | The short balanced code in the translation count, extended to a countable list here. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal form, embedding and conjugacy into the base for torsion elements. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Sparse implementation by balanced words, disjoint letter positions and commuting determinant. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic determinant of bounded invertible products with summed traces. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and diagonal sums under the same trace convention. |
| support | [C1212](Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Logarithmic average convention for (4). |
| review | [R1173](../audits/reviews/Yin_R_A1173_v1.md#finding) | Full proof and inputs, including the fixed labels, sparse linearization and sizes. The review includes the fixed initial proposal. |
